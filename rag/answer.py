"""Responde perguntas sobre as normas com citação verificada, usando LLM local.

Fluxo:
  1. (opcional) o LLM lista termos técnicos da norma para a pergunta: "cortar
     a luz" vira "suspensão do fornecimento, inadimplemento...";
  2. busca híbrida com a pergunta original e a reescrita;
  3. o LLM recebe os trechos numerados e devolve, em JSON, primeiro as frases
     literais que sustentam a resposta e depois a resposta com marcadores [n];
  4. o código confere se cada frase citada existe mesmo no trecho: citação que
     não bate fica marcada como não verificada.

Uso: .venv/bin/python -m rag.answer "pergunta" [--perfil publico] [-k 6]
       [--sem-reescrita] [--raciocinio] [--publico engenheiro|tecnico|eletricista]
"""

from __future__ import annotations

import argparse
import re
import sys
import time
import unicodedata
from dataclasses import asdict, dataclass, field
from difflib import SequenceMatcher

from rag.llm import MODELO_PADRAO, ErroLLM, gerar_json
from rag.retrieve import Buscador

K_PADRAO = 6
SEM_RESPOSTA = "Não encontrei a resposta nas normas indexadas."

# ------------------------------------------------------------- prompts

SISTEMA_REESCRITA = """Você ajuda a buscar perguntas de leigos nas normas do setor \
elétrico brasileiro (REN ANEEL nº 1.000/2021 e PRODIST Módulo 8). Liste de 3 a 6 termos \
técnicos que essas normas usam para o assunto da pergunta. Não responda à pergunta.

Exemplos:
Pergunta: A distribuidora pode cortar a luz no fim de semana?
Termos: ["suspensão do fornecimento", "inadimplemento", "sextas-feiras", "sábados", "domingos", "feriados"]

Pergunta: Quanto tempo a empresa tem para religar minha luz?
Termos: ["religação", "prazo de religação", "religação de urgência", "religação normal"]

Pergunta: Meu relógio de luz está marcando errado, o que faço?
Termos: ["medidor", "sistema de medição", "inspeção", "aferição", "faturamento"]

Pergunta: A energia caiu várias vezes este mês, tenho direito a algo?
Termos: ["interrupção do fornecimento", "indicadores de continuidade", "DIC", "FIC", "compensação"]"""

ESQUEMA_REESCRITA = {
    "type": "object",
    "properties": {"termos": {"type": "array", "items": {"type": "string"}}},
    "required": ["termos"],
}

# Público: muda a linguagem e o detalhe, nunca os valores nem as citações.
PUBLICOS = {
    "engenheiro": ("engenheiros eletricistas",
                   "técnica e precisa. Use os termos da norma, diga o dispositivo (artigo, inciso, "
                   "parágrafo ou item) no texto e mantenha as condições completas."),
    "tecnico": ("técnicos em eletrotécnica",
                "técnica e direta. Priorize prazos, procedimentos e condições, sem explicar o óbvio."),
    "eletricista": ("eletricistas",
                    "simples, de conversa de obra. Frases curtas, sem juridiquês. Na primeira vez, "
                    "explique siglas e termos da norma em poucas palavras, usando o que os trechos "
                    "dizem. Os números continuam exatos."),
}
PUBLICO_PADRAO = "tecnico"
TIPOS_PONTO = ("exige", "valor", "passo", "atencao")
MAX_PONTOS = 6


def sistema_resposta(publico: str = PUBLICO_PADRAO) -> str:
    quem, estilo = PUBLICOS[publico]
    return f"""Você ajuda {quem} a aplicar as normas do setor elétrico brasileiro, \
usando SOMENTE os trechos numerados fornecidos.

Preencha o JSON nesta ordem:
1. "citacoes": copie dos trechos, palavra por palavra, as frases que sustentam a resposta, \
com o número do trecho de onde saíram. Não resuma nem altere a frase.
2. "encontrou": false se nenhum trecho responde à pergunta.
3. "resposta": a conclusão direta, em no máximo 2 frases. Se a pergunta for de sim ou não, \
comece por "Sim" ou "Não". Termine cada afirmação com o número do trecho entre colchetes, \
por exemplo [2].
4. "pontos": de 0 a {MAX_PONTOS} itens que ajudam a aplicar a norma no trabalho, cada um com "tipo" e "texto":
   - "exige": o que a norma obriga, permite ou proíbe;
   - "valor": prazo, limite ou número, copiado exatamente como está no trecho;
   - "passo": o que fazer, em ordem, quando o trecho traz um procedimento;
   - "atencao": exceção, vedação, condição ou edição desatualizada.
   Cada ponto termina com o número do trecho entre colchetes. Não repita a resposta e não \
invente passo ou valor que os trechos não trazem.
5. Se nenhum trecho responde à pergunta: "encontrou" = false, "citacoes" e "pontos" vazios e \
"resposta" = "{SEM_RESPOSTA}"
6. Se um trecho usado estiver marcado como EDIÇÃO DESATUALIZADA, inclua um ponto "atencao" \
avisando isso.
7. Não use conhecimento de fora dos trechos.

Linguagem: {estilo}"""


SISTEMA_RESPOSTA = sistema_resposta()  # compatibilidade: público padrão

ESQUEMA_RESPOSTA = {
    "type": "object",
    "properties": {
        "citacoes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"trecho": {"type": "integer"}, "citacao": {"type": "string"}},
                "required": ["trecho", "citacao"],
            },
        },
        "encontrou": {"type": "boolean"},
        "resposta": {"type": "string"},
        "pontos": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"tipo": {"type": "string", "enum": list(TIPOS_PONTO)},
                               "texto": {"type": "string"}},
                "required": ["tipo", "texto"],
            },
        },
    },
    "required": ["citacoes", "encontrou", "resposta", "pontos"],
}


def formatar_trechos(trechos: list[dict]) -> str:
    blocos = []
    for n, t in enumerate(trechos, start=1):
        paginas = (f"p. {t['pagina_inicio']}" if t["pagina_inicio"] == t["pagina_fim"]
                   else f"pp. {t['pagina_inicio']}-{t['pagina_fim']}")
        cabecalho = f"[{n}] {t['titulo_doc']}, {t['ref']} ({paginas})"
        if t["caminho"]:
            cabecalho += "\nLocalização: " + " › ".join(t["caminho"])
        if not t["vigente"]:
            cabecalho += f"\nEDIÇÃO DESATUALIZADA: {t['nota']}"
        blocos.append(f"{cabecalho}\n{t['texto']}")
    return "\n\n".join(blocos)


# -------------------------------------------------------- verificação


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^\w%§º°≤≥<>=,]+", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def citacao_confere(citacao: str, texto: str, minimo: float = 0.9) -> bool:
    """A frase citada está no trecho? Aceita diferença de acento, pontuação e
    espaço, e até 10% de diferença (o modelo às vezes troca um conectivo)."""
    c, t = normalizar(citacao), normalizar(texto)
    if len(c) < 8:
        return False
    if c in t:
        return True
    bloco = SequenceMatcher(None, t, c, autojunk=False).find_longest_match(0, len(t), 0, len(c))
    if bloco.size / len(c) >= minimo:
        return True
    # A frase pode juntar dois pedaços: soma dos blocos casados, na ordem.
    casados = sum(b.size for b in SequenceMatcher(None, t, c, autojunk=False).get_matching_blocks())
    return casados / len(c) >= minimo


RECUSA = re.compile(
    r"nao encontrei|nao (?:ha|existe|existem) (?:informac|mencao|dados)"
    r"|nao (?:contem|contém|mencionam?|especificam?|trazem|tratam|abordam)"
    r"|nao (?:consta|constam|esta|estao) (?:nos|nas|presentes)|sem informac")


def parece_recusa(resposta: str) -> bool:
    """O modelo às vezes recusa com outras palavras ("os trechos não contêm
    informações sobre...") e ainda marca encontrou = true."""
    return bool(RECUSA.search(normalizar(resposta)))


# --------------------------------------------------------------- fluxo


@dataclass
class Citacao:
    n: int
    doc: str
    titulo_doc: str
    ref: str
    pagina: int
    citacao: str
    verificada: bool


@dataclass
class Resposta:
    pergunta: str
    resposta: str
    encontrou: bool
    citacoes: list[Citacao]
    consulta_reescrita: str | None
    trechos: list[dict]  # na ordem em que foram numerados no prompt
    modelo: str
    tempos: dict[str, float] = field(default_factory=dict)
    tokens: dict[str, int] = field(default_factory=dict)
    avisos: list[str] = field(default_factory=list)
    # {"tipo", "texto", "fontes": [n...]}; fontes vazias = ponto sem trecho de origem
    pontos: list[dict] = field(default_factory=list)
    publico: str = PUBLICO_PADRAO

    def como_dict(self) -> dict:
        d = asdict(self)
        d["trechos"] = [{"id": t["id"], "ref": t["ref"]} for t in self.trechos]
        return d


class Respondedor:
    def __init__(self, perfil: str = "publico", modelo: str = MODELO_PADRAO,
                 k: int = K_PADRAO, reescrever: bool = True, raciocinio: bool = False,
                 publico: str = PUBLICO_PADRAO):
        if publico not in PUBLICOS:
            raise ValueError(f"público desconhecido: {publico} (use {', '.join(PUBLICOS)})")
        self.buscador = Buscador(perfil)
        self.modelo, self.k = modelo, k
        self.reescrever, self.raciocinio = reescrever, raciocinio
        self.publico = publico

    def responder(self, pergunta: str) -> Resposta:
        tempos: dict[str, float] = {}
        tokens = {"entrada": 0, "saida": 0}
        avisos: list[str] = []

        reescrita = None
        if self.reescrever:
            try:
                s = gerar_json(SISTEMA_REESCRITA, f"Pergunta: {pergunta}\nTermos:",
                               ESQUEMA_REESCRITA, self.modelo, 128)
                termos = [t.strip() for t in s.dados.get("termos", []) if t.strip()]
                reescrita = ", ".join(termos[:6]) or None
                tempos["reescrita"] = s.segundos
                tokens["entrada"] += s.tokens_entrada
                tokens["saida"] += s.tokens_saida
            except ErroLLM as e:  # a busca segue só com a pergunta original
                avisos.append(f"reescrita falhou: {e}")

        inicio = time.time()
        trechos, usuario = self.preparar(pergunta, reescrita)
        tempos["busca"] = time.time() - inicio

        s = gerar_json(sistema_resposta(self.publico), usuario, ESQUEMA_RESPOSTA, self.modelo,
                       max_tokens=1536, raciocinio=self.raciocinio)
        tempos["geracao"] = s.segundos
        tokens["entrada"] += s.tokens_entrada
        tokens["saida"] += s.tokens_saida
        return montar_resposta(pergunta, s.dados, trechos, reescrita, self.modelo,
                               tempos, tokens, avisos, self.publico)

    def preparar(self, pergunta: str, reescrita: str | None) -> tuple[list[dict], str]:
        """Busca e monta a mensagem do usuário. Separado para que o eval possa
        exportar o prompt e receber a resposta de outro gerador."""
        resultados = self.buscador.buscar(pergunta, k=self.k,
                                          extras=[reescrita] if reescrita else None)
        trechos = [r.trecho for r in resultados]
        # A pergunta vai antes e depois dos trechos (modelo pequeno perde o foco
        # em contexto longo), junto com os termos da norma: sem eles, o modelo
        # não liga "cortar a luz" a "suspensão do fornecimento".
        termos = f"\nEm termos da norma, a pergunta trata de: {reescrita}" if reescrita else ""
        usuario = (f"Pergunta: {pergunta}{termos}\n\nTrechos:\n\n{formatar_trechos(trechos)}"
                   f"\n\nPergunta (repetida): {pergunta}{termos}")
        return trechos, usuario


def montar_resposta(pergunta: str, dados: dict, trechos: list[dict], reescrita: str | None,
                    modelo: str, tempos: dict[str, float], tokens: dict[str, int],
                    avisos: list[str], publico: str = PUBLICO_PADRAO) -> Resposta:
    """Verifica as citações do JSON gerado e aplica as regras de recusa."""
    citacoes: list[Citacao] = []
    for c in dados.get("citacoes", []):
        n = c.get("trecho")
        if not isinstance(n, int) or not 1 <= n <= len(trechos):
            avisos.append(f"citação aponta para trecho inexistente: {n}")
            continue
        t = trechos[n - 1]
        citacoes.append(Citacao(n, t["doc"], t["titulo_doc"], t["ref"], t["pagina_inicio"],
                                c.get("citacao", ""), citacao_confere(c.get("citacao", ""), t["texto"])))

    texto = dados.get("resposta", "").strip()
    encontrou = bool(dados.get("encontrou")) and bool(citacoes) and not parece_recusa(texto)
    if not encontrou:
        citacoes = []
        if not parece_recusa(texto):
            texto = SEM_RESPOSTA
    pontos: list[dict] = []
    if encontrou:
        for p in dados.get("pontos", []) or []:
            tipo, ptexto = p.get("tipo"), str(p.get("texto", "")).strip()
            if tipo not in TIPOS_PONTO or not ptexto:
                avisos.append(f"ponto descartado (tipo {tipo!r} ou texto vazio)")
                continue
            fontes = sorted({int(n) for n in re.findall(r"\[(\d+)\]", ptexto)
                             if 1 <= int(n) <= len(trechos)})
            pontos.append({"tipo": tipo, "texto": ptexto, "fontes": fontes})
        if len(pontos) > MAX_PONTOS:
            avisos.append(f"{len(pontos)} pontos; mantidos os {MAX_PONTOS} primeiros")
            pontos = pontos[:MAX_PONTOS]
        if sem := sum(not p["fontes"] for p in pontos):
            avisos.append(f"{sem} ponto(s) sem número de trecho")

    marcados = {int(n) for n in re.findall(r"\[(\d+)\]", " ".join([texto] + [p["texto"] for p in pontos]))}
    if fora := sorted(n for n in marcados if not 1 <= n <= len(trechos)):
        avisos.append(f"resposta marca trechos inexistentes: {fora}")
    if encontrou and not any(c.verificada for c in citacoes):
        avisos.append("nenhuma citação confere com o texto dos trechos")

    tempos["total"] = sum(tempos.values())
    return Resposta(pergunta, texto, encontrou, citacoes, reescrita, trechos, modelo,
                    tempos, tokens, avisos, pontos, publico)


def imprimir(r: Resposta) -> None:
    if r.consulta_reescrita:
        print(f"(termos da norma usados na busca: {r.consulta_reescrita})\n")
    print(r.resposta)
    rotulos = {"exige": "exige", "valor": "valor", "passo": "passo", "atencao": "atenção"}
    for pt in r.pontos:
        print(f"  - {rotulos[pt['tipo']]}: {pt['texto']}{'' if pt['fontes'] else '  (SEM FONTE)'}")
    if r.citacoes:
        print("\nFontes:")
        for c in r.citacoes:
            marca = "ok" if c.verificada else "NÃO CONFERE"
            print(f"  [{c.n}] {c.titulo_doc}, {c.ref}, p. {c.pagina}  ({marca})")
            print(f"       \"{c.citacao[:200]}\"")
    for a in r.avisos:
        print(f"aviso: {a}")
    t = r.tempos
    print(f"\n{r.modelo} | {t['total']:.1f}s (reescrita {t.get('reescrita', 0):.1f}s, "
          f"busca {t['busca']:.1f}s, geração {t['geracao']:.1f}s) | "
          f"tokens {r.tokens['entrada']} entrada, {r.tokens['saida']} saída | custo R$ 0")


def main() -> int:
    ap = argparse.ArgumentParser(description="Pergunta às normas com citação verificada")
    ap.add_argument("pergunta")
    ap.add_argument("--perfil", default="publico", choices=("publico", "local"))
    ap.add_argument("--modelo", default=MODELO_PADRAO)
    ap.add_argument("-k", type=int, default=K_PADRAO)
    ap.add_argument("--sem-reescrita", action="store_true")
    ap.add_argument("--publico", default=PUBLICO_PADRAO, choices=tuple(PUBLICOS))
    ap.add_argument("--raciocinio", action="store_true",
                    help="Qwen3 pensa antes de responder: acerta mais, leva minutos")
    args = ap.parse_args()
    try:
        r = Respondedor(args.perfil, args.modelo, args.k, not args.sem_reescrita,
                        args.raciocinio, args.publico).responder(args.pergunta)
    except ErroLLM as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    imprimir(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
