"""Divide os Markdown de data/md/ em trechos pela estrutura da norma.

Resoluções (estrutura "artigos") viram um trecho por artigo, com seus
parágrafos e incisos; no texto compilado, a redação revogada (riscada) sai e
artigo revogado vira "Art. N. Revogado.". Normas e procedimentos (estrutura
"itens") viram trechos de 1.200 a 2.400 caracteres dentro de cada capítulo,
quebrando de preferência no começo de um item de 2 níveis (ex.: 5.3).

Trecho grande demais é dividido e cada parte repete o contexto (caput,
parágrafo, inciso, cabeçalho de tabela). Cada trecho guarda documento,
referência, caminho da hierarquia e páginas, para o RAG citar a fonte.

Uso: .venv/bin/python -m rag.chunk
Saída: data/chunks/<id>.jsonl
"""

from __future__ import annotations

import json
import re
import statistics
import sys
import tomllib
from dataclasses import asdict, dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_DIR = ROOT / "data" / "md"
OUT_DIR = ROOT / "data" / "chunks"
CORPUS = ROOT / "corpus.toml"

# ~600 tokens em português: cabe na janela dos modelos de embedding e ainda
# comporta um artigo médio inteiro.
MAX_CHARS = 2400

PAGINA = re.compile(r"^<!-- pagina: (\d+) -->$")
RISCADO = re.compile(r"~~(.*?)~~")
ART_RISCADO = re.compile(r"^A(?:rt|r|t)\.?\s*\d+\s*[º°]?(?:-[A-Z])?")
DISPOSITIVO = re.compile(r"^(?:§\s*\d+\s*º?|Parágrafo único\.?|[IVXLC]+(?:-[A-Z])?\s*[-–]|[a-z]\))")
MARCA_REVOGADO = re.compile(r"⟦(.+?)⟧")

TAGS = re.compile(r"</?(?:u|mark|sup|sub|b|i|em|strong)>|<!--.*?-->")


@dataclass
class Linha:
    texto: str
    pagina: int
    titulo: int = 0  # nível do título Markdown (# = 1); 0 se não for título


@dataclass
class Unidade:
    """Pedaço indivisível na primeira passada: um parágrafo, inciso ou item."""

    rotulo: str
    linhas: list[Linha]
    contexto: list[Linha] = field(default_factory=list)  # repetido se a parte começar aqui
    inicio: bool = False  # bom ponto para começar uma parte nova


@dataclass
class Trecho:
    id: str
    doc: str
    ref: str
    caminho: list[str]
    texto: str
    pagina_inicio: int
    pagina_fim: int
    titulo_doc: str
    edicao: str
    vigente: bool
    nota: str
    perfil: str


# ---------------------------------------------------------------- leitura


def tirar_riscado(t: str) -> str:
    """Remove a redação revogada, mas guarda o rótulo do dispositivo.

    Artigo riscado vira a marca ⟦Art. N⟧, resolvida em `resolver_revogados`
    (o artigo pode ter ganhado nova redação mais adiante). Inciso, parágrafo
    ou alínea riscado com "(Revogado..." na mesma linha fica só com o rótulo.
    """
    revogado = re.search(r"\(Revogad", RISCADO.sub("", t))

    def troca(m: re.Match) -> str:
        dentro = m.group(1).strip().lstrip("> ")
        if a := ART_RISCADO.match(dentro):
            return f"⟦{a.group(0)}⟧ "
        if revogado and (d := DISPOSITIVO.match(dentro)):
            return d.group(0) + " "
        return ""

    return RISCADO.sub(troca, t)


def limpar_linha(bruta: str) -> tuple[str, int]:
    titulo = len(bruta) - len(bruta.lstrip("#")) if bruta.startswith("#") else 0
    t = bruta.lstrip("#").lstrip().removeprefix(">").replace("<br>", " ")
    # Texto riscado é redação revogada (texto compilado): fica de fora; a nota
    # "(Revogado pela ...)" que vem depois permanece. Em tabela o risco pode
    # atravessar colunas, então a linha inteira sai.
    if "~~" in t and t.lstrip().startswith("|"):
        return "", 0
    if "~~" in t:
        t = tirar_riscado(t)
    t = TAGS.sub("", t).replace("**", "")
    t = re.sub(r"\s+", " ", t).strip()
    return t, titulo


def ler(arquivo: str, ruido: list[str]) -> list[Linha]:
    """Lê o Markdown e devolve as linhas não vazias, cada uma com sua página."""
    padroes = [re.compile(p) for p in ruido]
    linhas: list[Linha] = []
    pagina = 0
    for bruta in (MD_DIR / f"{arquivo}.md").read_text(encoding="utf-8").splitlines():
        if m := PAGINA.match(bruta.strip()):
            pagina = int(m.group(1))
            continue
        if pagina == 0:  # cabeçalho gerado pelo pdf_to_md
            continue
        texto, titulo = limpar_linha(bruta)
        if not texto or any(p.search(texto) for p in padroes):
            continue
        # Separador de tabela cujo cabeçalho foi descartado como ruído.
        if eh_separador(Linha(texto, 0)) and not (linhas and eh_tabela(linhas[-1])):
            continue
        linhas.append(Linha(texto, pagina, titulo))
    return linhas


# ---------------------------------------------------------- empacotamento


def tamanho(linhas: list[Linha]) -> int:
    return sum(len(l.texto) + 1 for l in linhas)


def eh_tabela(l: Linha) -> bool:
    return l.texto.startswith("|")


def eh_separador(l: Linha) -> bool:
    return bool(re.fullmatch(r"\|[\s|:-]+\|", l.texto))


def quebrar(u: Unidade, limite: int) -> list[Unidade]:
    """Divide uma unidade grande linha a linha; linhas de tabela levam o cabeçalho."""
    if tamanho(u.linhas) <= limite:
        return [u]
    abertura = u.contexto + u.linhas[:1]
    partes: list[Unidade] = [Unidade(u.rotulo, u.linhas[:1], u.contexto, u.inicio)]
    cabecalho: list[Linha] = []
    for i, l in enumerate(u.linhas[1:], start=1):
        anterior = u.linhas[i - 1]
        if eh_tabela(l) and not eh_tabela(anterior):
            cabecalho = [l]
        elif eh_separador(l) and len(cabecalho) == 1:
            cabecalho.append(l)
        elif not eh_tabela(l):
            cabecalho = []
        contexto = abertura + (cabecalho if eh_tabela(l) and l not in cabecalho else [])
        partes.append(Unidade(u.rotulo, [l], contexto))
    return partes


def empacotar(unidades: list[Unidade], limite: int, minimo: int | None = None) -> list[list[Unidade]]:
    """Agrupa unidades consecutivas em partes de até `limite` caracteres.

    Com `minimo`, a parte também fecha numa unidade marcada como `inicio`
    quando já tem pelo menos `minimo` caracteres.
    """
    miudas = [p for u in unidades for p in quebrar(u, limite)]
    partes: list[list[Unidade]] = []
    atual: list[Unidade] = []
    usado = 0
    for u in miudas:
        t = tamanho(u.linhas)
        cheia = usado + t + tamanho(u.contexto) > limite
        if atual and (cheia or (minimo is not None and u.inicio and usado >= minimo)):
            partes.append(atual)
            atual, usado = [], 0
        atual.append(u)
        usado += t
    if atual:
        partes.append(atual)
    return partes


def renderizar(parte: list[Unidade], fixo: list[Linha] | None = None) -> list[Linha]:
    linhas = [l for u in parte for l in u.linhas]
    presentes = {id(l) for l in linhas} | {id(l) for l in fixo or []}
    contexto = [l for l in parte[0].contexto if id(l) not in presentes]
    return (fixo or []) + contexto + linhas


def faixa(rotulos: list[str]) -> str:
    unicos = list(dict.fromkeys(r for r in rotulos if r))
    if not unicos:
        return ""
    if len(unicos) == 1:
        return unicos[0]
    primeiro, ultimo = unicos[0], unicos[-1]
    plurais = {"inciso": "incisos", "alínea": "alíneas", "§": "§§", "Cláusula": "Cláusulas"}
    tipo = primeiro.split(" ")[0]
    if tipo in plurais and ultimo.split(" ")[0] == tipo:
        return f"{plurais[tipo]} {primeiro.split(' ', 1)[1]} a {ultimo.split(' ', 1)[1]}"
    return f"{primeiro} a {ultimo}"


# ------------------------------------------------------ estrutura: artigos

# "Ar." e "At." aparecem por erro de digitação no texto oficial da REN 1.000.
ART = re.compile(r"^A(?:rt|r|t)\.?\s*(\d+)\s*[º°]?\s*(?:-\s*([A-Z])\b)?\s*\.?\s*(.*)$")
HIER = re.compile(r"^(TÍTULO|CAPÍTULO|SEÇÃO|SUBSEÇÃO)\s+([IVXLC]+)\b\s*[-–]?\s*(.*)$", re.I)
ANEXO = re.compile(r"^ANEXO\s+([IVXLC]+)\b\s*[-–]?\s*(.*)$")
NIVEIS = {"TÍTULO": 0, "CAPÍTULO": 1, "SEÇÃO": 2, "SUBSEÇÃO": 3}

PARAGRAFO = re.compile(r"^(§\s*\d+\s*º?|Parágrafo único)")
INCISO = re.compile(r"^([IVXLC]+(?:-[A-Z])?)\s*[-–]\s")
ALINEA = re.compile(r"^([a-z])\)\s")


# Início de artigo ou de divisão colado no meio da linha (texto compilado):
# "...usuários. Art. 18. A distribuidora..." e "DA CONEXÃO Seção I Das...".
# Exige maiúscula depois, para não cortar referências como "da Seção IX do".
COLADO = re.compile(
    r"\s+(?=A(?:rt|r|t)\.\s*\d+\s*[º°]?(?:-[A-Z])?\s*\.?\s+[A-ZÀ-Ú])"
    r"|\s+(?=(?:TÍTULO|CAPÍTULO|SEÇÃO|Seção|SUBSEÇÃO|Subseção)\s+[IVXLC]+\b\s*[-–]?\s*[A-ZÀ-Ú])"
    # incisos, parágrafos e alíneas grudados depois de ; : . ou )
    r"|(?<=[;:.)])\s+(?=[IVXLC]+(?:-[A-Z])?\s*[-–]\s)"
    r"|(?<=[;:.)])\s+(?=§\s*\d+|Parágrafo único)"
    r"|(?<=[;:])\s+(?=[a-z]\)\s)"
)


def separar_colados(linhas: list[Linha]) -> list[Linha]:
    saida: list[Linha] = []
    for l in linhas:
        if eh_tabela(l):
            saida.append(l)
            continue
        pedacos = [p for p in COLADO.split(l.texto) if p.strip()]
        saida.extend(Linha(p.strip(), l.pagina, l.titulo if i == 0 else 0)
                     for i, p in enumerate(pedacos))
    return saida


def resolver_revogados(linhas: list[Linha]) -> list[Linha]:
    """⟦Art. N⟧ vira "Art. N. Revogado." se o artigo não reaparece com nova
    redação; senão a marca some (era só a redação antiga)."""
    def rotulo(texto: str) -> str | None:
        m = ART.match(texto)
        return rotulo_artigo(int(m.group(1)), m.group(2)) if m else None

    vigentes = {r for l in linhas if (r := rotulo(l.texto))}
    saida: list[Linha] = []
    for l in linhas:
        if "⟦" not in l.texto:
            saida.append(l)
            continue
        def troca(m: re.Match) -> str:
            r = rotulo(m.group(1))
            return "" if r is None or r in vigentes else f"{r}. Revogado. "
        texto = MARCA_REVOGADO.sub(troca, l.texto).strip()
        if texto:
            saida.append(Linha(texto, l.pagina, l.titulo))
    return saida


def nome_legivel(nome: str) -> str:
    nome = nome.strip(" -–")
    return nome.capitalize() if nome.isupper() else nome


def rotulo_artigo(num: int, letra: str | None) -> str:
    return f"Art. {num}{'º' if num < 10 else ''}{'-' + letra if letra else ''}"


def unidades_do_artigo(linhas: list[Linha]) -> list[Unidade]:
    """Caput, parágrafos, incisos e alíneas; incisos levam o § a que pertencem."""
    unidades = [Unidade("caput", [linhas[0]])]
    paragrafo: Linha | None = None
    inciso: tuple[str, Linha] | None = None
    for l in linhas[1:]:
        if m := PARAGRAFO.match(l.texto):
            rotulo = re.sub(r"\s+", " ", m.group(1)).replace("§", "§ ").replace("  ", " ")
            paragrafo, inciso = l, None
            unidades.append(Unidade(rotulo, [l]))
        elif m := INCISO.match(l.texto):
            inciso = (f"inciso {m.group(1)}", l)
            unidades.append(Unidade(inciso[0], [l], [paragrafo] if paragrafo else []))
        elif (m := ALINEA.match(l.texto)) and inciso:
            # A alínea responde pelo inciso: a referência fica "inciso XXX".
            contexto = [x for x in (paragrafo, inciso[1]) if x]
            unidades.append(Unidade(inciso[0], [l], contexto))
        else:
            unidades[-1].linhas.append(l)
    return unidades


def trechos_artigos(linhas: list[Linha], doc: dict) -> list[dict]:
    blocos: list[dict] = []  # {rotulo, id, caminho, linhas, tipo}
    hierarquia: list[str | None] = [None] * 4
    pendente: int | None = None  # nível aguardando o nome na linha seguinte
    ultimo_art = 0
    atual = {"tipo": "preambulo", "rotulo": "Ementa e preâmbulo", "id": "preambulo",
             "caminho": [], "linhas": []}

    def fechar() -> None:
        if atual["linhas"]:
            blocos.append(dict(atual))

    # Separa antes, para achar todos os artigos vigentes, e depois de novo,
    # porque "Art. N. Revogado." pode ter ficado no meio de uma linha.
    for l in separar_colados(resolver_revogados(separar_colados(linhas))):
        t = l.texto
        if pendente is not None:
            nivel, pendente = pendente, None
            if not (ART.match(t) or HIER.match(t) or ANEXO.match(t)) and len(t) < 150:
                if nivel == -1:  # nome do anexo
                    atual["caminho"] = [f"{atual['rotulo']} – {nome_legivel(t)}"]
                else:
                    hierarquia[nivel] = f"{hierarquia[nivel]} – {nome_legivel(t)}"
                continue
        if t == "SUMÁRIO":
            break
        if (m := HIER.match(t)) and atual["tipo"] != "anexo":
            nivel = NIVEIS[m.group(1).upper()]
            hierarquia[nivel] = f"{m.group(1).capitalize()} {m.group(2)}"
            hierarquia[nivel + 1:] = [None] * (3 - nivel)
            if m.group(3):
                hierarquia[nivel] += f" – {nome_legivel(m.group(3))}"
            else:
                pendente = nivel
            continue
        if m := ANEXO.match(t):
            fechar()
            rotulo = f"Anexo {m.group(1)}"
            nome = nome_legivel(m.group(2))
            atual = {"tipo": "anexo", "rotulo": rotulo, "id": f"anexo-{m.group(1).lower()}",
                     "caminho": [f"{rotulo} – {nome}" if nome else rotulo], "linhas": []}
            if not nome:
                pendente = -1
            continue
        m = ART.match(t)
        if m and atual["tipo"] != "anexo" and int(m.group(1)) >= ultimo_art:
            fechar()
            num, letra = int(m.group(1)), m.group(2)
            ultimo_art = num
            atual = {"tipo": "artigo", "rotulo": rotulo_artigo(num, letra),
                     "id": f"art-{num}{'-' + letra.lower() if letra else ''}",
                     "caminho": [h for h in hierarquia if h], "linhas": []}
        atual["linhas"].append(l)
    fechar()

    trechos: list[dict] = []
    for b in blocos:
        if b["tipo"] == "artigo":
            unidades = unidades_do_artigo(b["linhas"])
            # O caput se repete em cada parte; se for longo, só a primeira linha.
            n = len(unidades[0].linhas) if tamanho(unidades[0].linhas) <= 500 else 1
            caput = unidades[0].linhas[:n]
            corpo = [Unidade(unidades[0].rotulo, unidades[0].linhas[n:])] + unidades[1:]
            corpo = [u for u in corpo if u.linhas]
            partes = empacotar(corpo, MAX_CHARS - tamanho(caput)) if corpo else [[]]
            for i, parte in enumerate(partes, start=1):
                rotulos = (["caput"] if i == 1 else []) + [u.rotulo for u in parte]
                ref = b["rotulo"] if len(partes) == 1 else f"{b['rotulo']} ({faixa(rotulos)})"
                texto = renderizar(parte, caput) if parte else caput
                sufixo = f"-p{i}" if len(partes) > 1 else ""
                trechos.append(montar(doc, b["id"] + sufixo, ref, b["caminho"], texto))
        else:
            # Anexos e preâmbulo: divide pelas cláusulas (títulos ## em diante).
            unidades: list[Unidade] = []
            for l in b["linhas"]:
                if not unidades or (l.titulo >= 2 and len(l.texto) < 150):
                    clausula = l.texto.split(":")[0] if l.texto.startswith("CLÁUSULA") else ""
                    unidades.append(Unidade(clausula, []))
                unidades[-1].linhas.append(l)
            partes = empacotar(unidades, MAX_CHARS)
            for i, parte in enumerate(partes, start=1):
                sub = faixa([u.rotulo.capitalize() for u in parte])
                ref = f"{b['rotulo']}, {sub}" if sub and b["tipo"] == "anexo" else b["rotulo"]
                sufixo = f"-p{i}" if len(partes) > 1 else ""
                trechos.append(montar(doc, b["id"] + sufixo, ref, b["caminho"], renderizar(parte)))
    return trechos


# -------------------------------------------------------- estrutura: itens

ITEM = re.compile(r"^([1-9]\d?(?:\.[1-9]\d?)*)\.?\s+(\S.*)$")
SECAO = re.compile(r"^SEÇÃO\s+(\d+(?:\.\d+)*)\s*[–-]\s*(.+)$", re.I)
TITULO_CURTO = re.compile(r"^[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^.:;]{2,90}$")
LINHA_LISTA = re.compile(r"^\|\s*(\d+(?:\.\d+)*|[a-z]\)|[ivx]+\.)\s*\|(.*)\|$")
SUMARIO = re.compile(r"\.{4,}\s*\d*\s*$")
ANEXO_ITENS = re.compile(r"^ANEXO\s+([IVXLC]+|[A-Z])\b\s*[:–-]?\s*(.*)$", re.I)


def normalizar_itens(linhas: list[Linha]) -> list[Linha]:
    """Desfaz listas que viraram tabela, tira marcadores e linhas de sumário."""
    saida: list[Linha] = []
    descartou = False
    for l in linhas:
        t = re.sub(r"^(?:-\s+)+", "", l.texto)
        if SUMARIO.search(t):
            descartou = True
            continue
        if m := LINHA_LISTA.match(t):
            t = f"{m.group(1)} {m.group(2).replace('|', ' ').strip()}"
            descartou = True
        elif eh_separador(Linha(t, 0)) and descartou:
            continue
        else:
            descartou = False
        saida.append(Linha(t, l.pagina, l.titulo))
    return saida


def item_valido(num: str, resto: str) -> bool:
    if "." in num:
        return not resto[0].isdigit()
    return bool(TITULO_CURTO.match(resto)) and len(resto) <= 60  # 1 nível: só título curto


def sequencia_ok(num: str, anterior: int) -> bool:
    """Capítulo novo só se vier logo depois do anterior (aceita pular um, caso o
    título tenha se perdido na conversão). Barra linhas de tabela numeradas."""
    capitulo = int(num.split(".")[0])
    if "." in num:
        return capitulo <= anterior + 2
    return anterior < capitulo <= anterior + 2


def trechos_itens(linhas: list[Linha], doc: dict, quebra: int = 2) -> list[dict]:
    """Um capítulo (item de 1 nível) é dividido em partes de 1.200 a 2.400
    caracteres, quebrando de preferência no começo de um item de `quebra` níveis."""
    linhas = normalizar_itens(linhas)
    # Até a última linha que casa com `inicio_itens` (capa, sumário) nada é
    # item: o sumário repete os títulos e pode até repetir a própria marca.
    comeco = 0
    if doc.get("inicio_itens"):
        marca = re.compile(doc["inicio_itens"])
        comeco = max((i for i, l in enumerate(linhas) if marca.search(l.texto)), default=0)
    secao = ""
    capitulo_anterior = 0
    titulos: dict[tuple[str, str], str] = {}
    familias: list[dict] = []  # {secao, capitulo, unidades}
    atual = {"secao": "", "capitulo": "", "unidades": []}

    def nova(secao: str, capitulo: str) -> dict:
        familias.append(atual)
        return {"secao": secao, "capitulo": capitulo, "unidades": []}

    for i, l in enumerate(linhas):
        corpo = i >= comeco
        if corpo and (m := SECAO.match(l.texto)):
            secao = f"Seção {m.group(1)}"
            titulos[(secao, "")] = f"{secao} – {nome_legivel(m.group(2))}"
            atual = nova(secao, "")
            atual["unidades"].append(Unidade("", [l]))
            capitulo_anterior = 0
            continue
        if corpo and len(l.texto) < 150 and (m := ANEXO_ITENS.match(l.texto)):
            rotulo = f"Anexo {m.group(1).upper()}"
            titulos[(secao, rotulo)] = f"{rotulo} – {nome_legivel(m.group(2))}" if m.group(2) else rotulo
            atual = nova(secao, rotulo)
            atual["unidades"].append(Unidade(rotulo, [l], inicio=True))
            capitulo_anterior = 99  # dentro do anexo, linhas numeradas são texto
            continue
        m = ITEM.match(l.texto)
        if m and corpo and item_valido(m.group(1), m.group(2)) and \
                sequencia_ok(m.group(1), capitulo_anterior):
            num, resto = m.group(1), m.group(2)
            if TITULO_CURTO.match(resto) and len(resto) < 90:
                titulos[(secao, num)] = f"{num} {nome_legivel(resto)}"
            capitulo = num.split(".")[0]
            capitulo_anterior = max(capitulo_anterior, int(capitulo))
            if capitulo != atual["capitulo"] or secao != atual["secao"]:
                atual = nova(secao, capitulo)
            atual["unidades"].append(Unidade(num, [l], inicio=num.count(".") < quebra))
        elif atual["unidades"]:
            atual["unidades"][-1].linhas.append(l)
        else:
            atual["unidades"].append(Unidade("", [l]))
    familias.append(atual)

    def caminho_de(secao: str, num: str) -> list[str]:
        partes = num.split(".")[:quebra] if num else []
        chaves = [""] + [".".join(partes[:k]) for k in range(1, len(partes) + 1)]
        return [titulos[(secao, c)] for c in chaves if (secao, c) in titulos]

    trechos: list[dict] = []
    for f in familias:
        unidades = [u for u in f["unidades"] if u.linhas]
        # Só títulos, sem texto: eles já aparecem no caminho dos itens seguintes.
        if not unidades or all(len(u.linhas) == 1 and (f["secao"], u.rotulo) in titulos
                               for u in unidades):
            continue
        for parte in empacotar(unidades, MAX_CHARS, minimo=MAX_CHARS // 2):
            itens = faixa([u.rotulo for u in parte])
            primeiro = next((u.rotulo for u in parte if u.rotulo), "")
            if not itens:
                ref = f"{f['secao']}, abertura" if f["secao"] else "Apresentação"
            elif itens.startswith("Anexo"):
                ref = f"{f['secao']}, {itens}" if f["secao"] else itens
            else:
                rotulo = "itens" if " a " in itens else "item"
                ref = f"{f['secao']}, {rotulo} {itens}" if f["secao"] else f"{rotulo} {itens}"
            base = re.sub(r"[^\w.]+", "-", f"{f['secao']}-{primeiro or 'abertura'}".lower()).strip("-")
            trechos.append(montar(doc, base, ref, caminho_de(f["secao"], primeiro), renderizar(parte)))
    return trechos


# ------------------------------------------------------------------ saída


def montar(doc: dict, sufixo_id: str, ref: str, caminho: list[str], linhas: list[Linha]) -> dict:
    paginas = [l.pagina for l in linhas]
    return asdict(Trecho(
        id=f"{doc['id']}:{sufixo_id}",
        doc=doc["id"],
        ref=ref,
        caminho=caminho,
        texto="\n".join(l.texto for l in linhas),
        pagina_inicio=min(paginas),
        pagina_fim=max(paginas),
        titulo_doc=doc["titulo"],
        edicao=doc["edicao"],
        vigente=doc["vigente"],
        nota=doc.get("nota", ""),
        perfil=doc["perfil"],
    ))


def ids_unicos(trechos: list[dict]) -> None:
    vistos: dict[str, int] = {}
    for t in trechos:
        n = vistos.get(t["id"], 0)
        vistos[t["id"]] = n + 1
        if n:
            t["id"] = f"{t['id']}-{n + 1}"


def carregar_corpus() -> list[dict]:
    return tomllib.loads(CORPUS.read_text(encoding="utf-8"))["doc"]


def processar(doc: dict) -> list[dict]:
    linhas = ler(doc["arquivo"], doc.get("ruido", []))
    if doc["estrutura"] == "artigos":
        trechos = trechos_artigos(linhas, doc)
    elif doc["estrutura"] == "itens":
        trechos = trechos_itens(linhas, doc)
    else:
        raise ValueError(f"estrutura desconhecida: {doc['estrutura']}")
    ids_unicos(trechos)
    return trechos


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for doc in carregar_corpus():
        if not (MD_DIR / f"{doc['arquivo']}.md").exists():
            print(f"{doc['id']}: {doc['arquivo']}.md não encontrado, pulando", file=sys.stderr)
            continue
        trechos = processar(doc)
        destino = OUT_DIR / f"{doc['id']}.jsonl"
        with destino.open("w", encoding="utf-8") as f:
            for t in trechos:
                f.write(json.dumps(t, ensure_ascii=False) + "\n")
        tamanhos = [len(t["texto"]) for t in trechos]
        grandes = sum(1 for n in tamanhos if n > MAX_CHARS)
        print(f"{doc['id']}: {len(trechos)} trechos, mediana {statistics.median(tamanhos):.0f} "
              f"caracteres, máx. {max(tamanhos)}, acima do limite {grandes}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
