"""Roda o gabarito (evals/perguntas.jsonl) contra o RAG e mede acerto.

Pontuação determinística, sem juiz LLM (um modelo local de 4B julgando outro
não seria confiável):

  recuperação  o trecho esperado está entre os k enviados ao modelo?
  acerto       valores esperados presentes na resposta, conclusão sim/não
               correta e, nas perguntas sem resposta no corpus, recusa
  citação      o modelo citou o trecho esperado com frase que confere?
  verificadas  % das frases citadas que existem de fato no trecho
  operação     tempo por pergunta e tokens (custo: zero, modelo local)

Uso: .venv/bin/python -m evals.run [--ids q01,q05] [--limite 5] [--raciocinio]
     [--sem-reescrita] [-k 6] [--modelo qwen3:4b] [--nome rotulo]
     .venv/bin/python -m evals.run --so-busca   (só recuperação, sem LLM:
     usa apenas os embeddings, ~600 MB de RAM)
Saída: evals/resultados/<data>-<rotulo>.json e .md
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import time
import unicodedata
from datetime import datetime
from pathlib import Path

from rag.answer import K_PADRAO, PUBLICO_PADRAO, PUBLICOS, Respondedor
from rag.llm import MODELO_PADRAO, ErroLLM
from rag import retrieve
from rag.retrieve import Buscador

ROOT = Path(__file__).resolve().parent.parent
PERGUNTAS = ROOT / "evals" / "perguntas.jsonl"
RESULTADOS = ROOT / "evals" / "resultados"


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", texto)


def casa_ref(trecho_id: str, refs: list[str]) -> bool:
    return any(trecho_id == r or trecho_id.startswith(r + "-") for r in refs)


def conclusao_da(resposta: str) -> str | None:
    """'nao' se a primeira frase nega (não, vedado, proibido); 'sim' se afirma."""
    primeira = normalizar(re.split(r"(?<=[.!?])\s", resposta.strip(), maxsplit=1)[0])
    if re.search(r"\b(nao|vedad[ao]|proibid[ao]|nunca)\b", primeira):
        return "nao"
    if re.match(r"\s*sim\b", primeira):
        return "sim"
    return None


def pontuar(q: dict, r) -> dict:
    ids = [t["id"] for t in r.trechos]
    pos = next((i for i, t in enumerate(ids, 1) if casa_ref(t, q["refs"])), None)
    # Os valores podem estar na resposta ou nos pontos do formato de trabalho.
    texto = normalizar(" ".join([r.resposta] + [p["texto"] for p in r.pontos]))
    faltam = [alts[0] for alts in q["valores"]
              if not any(normalizar(a) in texto for a in alts)]
    conclusao = conclusao_da(r.resposta) if q["conclusao"] else None
    citou_certo = any(c.verificada and casa_ref(ids[c.n - 1], q["refs"]) for c in r.citacoes)

    if q["tipo"] == "sem_resposta":
        acertou = not r.encontrou
    else:
        acertou = (r.encontrou and not faltam
                   and (q["conclusao"] is None or conclusao == q["conclusao"]))
    return {
        "recuperou": pos is not None if q["refs"] else None,
        "posicao": pos,
        "acertou": acertou,
        "valores_faltando": faltam,
        "conclusao": conclusao,
        "citou_certo": citou_certo if q["refs"] else None,
        "citacoes": len(r.citacoes),
        "citacoes_verificadas": sum(c.verificada for c in r.citacoes),
        # formato de trabalho: resposta curta e todo ponto com trecho de origem
        "frases_resposta": contar_frases(r.resposta),
        "pontos": len(r.pontos),
        "pontos_sem_fonte": sum(not p["fontes"] for p in r.pontos),
    }


# "Art. 220", "arts. 134", "inc. II": o ponto da abreviação não fecha frase.
ABREVIACOES = re.compile(r"\b(arts?|incs?|al|par|n|nº|p|pág|fl|cf|ex|obs|rev|res|sr|sra)\.", re.I)


def contar_frases(texto: str) -> int:
    limpo = ABREVIACOES.sub(lambda m: m.group(1), re.sub(r"\s*\[\d+\]", "", texto)).strip()
    return len([f for f in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý0-9])", limpo) if f])


def resumir(linhas: list[dict]) -> dict:
    def taxa(chave: str, filtro=lambda l: True) -> float | None:
        vals = [l["nota"][chave] for l in linhas if filtro(l) and l["nota"].get(chave) is not None]
        return round(100 * sum(vals) / len(vals), 1) if vals else None

    com_ref = [l for l in linhas if l["refs"]]
    recip = [1 / l["nota"]["posicao"] if l["nota"]["posicao"] else 0 for l in com_ref]
    tempos = sorted(l["resposta"]["tempos"]["total"] for l in linhas)
    cit = sum(l["nota"]["citacoes"] for l in linhas)
    tipos = sorted({l["tipo"] for l in linhas})
    return {
        "perguntas": len(linhas),
        "acerto_%": taxa("acertou"),
        "recuperacao_%": taxa("recuperou"),
        "mrr": round(statistics.mean(recip), 3) if recip else None,
        "citacao_certa_%": taxa("citou_certo"),
        "citacoes_verificadas_%": round(100 * sum(l["nota"]["citacoes_verificadas"] for l in linhas) / cit, 1) if cit else None,
        "resposta_curta_%": round(100 * sum(l["nota"].get("frases_resposta", 0) <= 2 for l in linhas) / len(linhas), 1),
        "pontos_medios": round(statistics.mean(l["nota"].get("pontos", 0) for l in linhas), 1),
        "pontos_com_fonte_%": (round(100 * (1 - sum(l["nota"].get("pontos_sem_fonte", 0) for l in linhas)
                                            / tot), 1) if (tot := sum(l["nota"].get("pontos", 0) for l in linhas)) else None),
        "tempo_medio_s": round(statistics.mean(tempos), 1),
        "tempo_p95_s": round(tempos[min(len(tempos) - 1, int(0.95 * len(tempos)))], 1),
        "tokens_medios": round(statistics.mean(l["resposta"]["tokens"]["entrada"] + l["resposta"]["tokens"]["saida"] for l in linhas)),
        "por_tipo": {t: {"n": sum(l["tipo"] == t for l in linhas),
                         "acerto_%": taxa("acertou", lambda l, t=t: l["tipo"] == t),
                         "recuperacao_%": taxa("recuperou", lambda l, t=t: l["tipo"] == t)}
                     for t in tipos},
        "por_tema": {t: {"n": sum(l.get("tema", "geral") == t for l in linhas),
                         "acerto_%": taxa("acertou", lambda l, t=t: l.get("tema", "geral") == t)}
                     for t in sorted({l.get("tema", "geral") for l in linhas})},
    }


def relatorio_md(config: dict, resumo: dict, linhas: list[dict]) -> str:
    fmt = lambda v: "—" if v is None else v
    md = [f"# Eval {config['nome']} — {config['data']}", "",
          f"Modelo `{config['modelo']}`, k = {config['k']}, reescrita: {config['reescrita']}, "
          f"raciocínio: {config['raciocinio']}, perfil `{config['perfil']}`, público `{config.get('publico', '—')}`. "
          "Custo: R$ 0 (local).", "",
          "| Métrica | Valor |", "|---|---|"]
    for chave in ("perguntas", "acerto_%", "recuperacao_%", "mrr", "citacao_certa_%",
                  "citacoes_verificadas_%", "resposta_curta_%", "pontos_medios", "pontos_com_fonte_%",
                  "tempo_medio_s", "tempo_p95_s", "tokens_medios"):
        md.append(f"| {chave} | {fmt(resumo[chave])} |")
    md += ["", "| Tipo | n | Acerto % | Recuperação % |", "|---|---|---|---|"]
    for t, v in resumo["por_tipo"].items():
        md.append(f"| {t} | {v['n']} | {fmt(v['acerto_%'])} | {fmt(v['recuperacao_%'])} |")
    md += ["", "## Erros", ""]
    for l in linhas:
        n = l["nota"]
        if n["acertou"]:
            continue
        motivos = []
        if n["recuperou"] is False:
            motivos.append("trecho esperado não recuperado")
        if n["valores_faltando"]:
            motivos.append(f"faltou {n['valores_faltando']}")
        if l["conclusao_esperada"] and n["conclusao"] != l["conclusao_esperada"]:
            motivos.append(f"conclusão {n['conclusao']} (esperada {l['conclusao_esperada']})")
        if l["tipo"] == "sem_resposta":
            motivos.append("deveria recusar")
        if not l["resposta"]["encontrou"] and l["tipo"] != "sem_resposta":
            motivos.append("recusou")
        md += [f"**{l['id']}** ({l['tipo']}) {l['pergunta']}  ",
               f"Motivo: {'; '.join(motivos) or '—'}  ",
               f"Esperado: {l['resposta_esperada']}  ",
               f"Resposta: {l['resposta']['resposta'][:400]}", ""]
    md += ["## Respostas no formato de trabalho", ""]
    rotulo = {"exige": "exige", "valor": "valor", "passo": "passo", "atencao": "atenção"}
    for l in linhas:
        r = l["resposta"]
        md += [f"**{l['id']}** {l['pergunta']}  ", f"{r['resposta']}"]
        md += [f"- *{rotulo[p['tipo']]}*: {p['texto']}{'' if p['fontes'] else ' **(sem fonte)**'}" for p in r.get("pontos", [])]
        md.append("")
    return "\n".join(md)


CORTES = (3, 6, 10, 20)  # recall@k medido nesses cortes


def avaliar_busca(perguntas: list[dict], perfil: str, k: int, termos: dict | None = None) -> int:
    """Só a busca híbrida, sem LLM. Sem `termos` ({id: "termo, termo"}), fica de
    fora a extração de termos da norma e as perguntas coloquiais pioram."""
    buscador = Buscador(perfil)
    linhas, inicio = [], time.time()
    com_ref = [q for q in perguntas if q["refs"]]
    for i, q in enumerate(com_ref, 1):
        extra = (termos or {}).get(q["id"])
        res = buscador.buscar(q["pergunta"], k=max(CORTES), extras=[extra] if extra else None)
        ids = [r.trecho["id"] for r in res]
        pos = next((j for j, t in enumerate(ids, 1) if casa_ref(t, q["refs"])), None)
        linhas.append({"id": q["id"], "tipo": q["tipo"], "tema": q.get("tema", "geral"),
                       "pergunta": q["pergunta"], "refs": q["refs"], "posicao": pos, "top": ids[:k]})
        print(f"[{i}/{len(com_ref)}] {'ok ' if pos and pos <= k else 'ERR'} {q['id']} "
              f"pos={pos}  {q['pergunta'][:70]}", flush=True)

    def recall(c: int, ls=linhas) -> float:
        return round(100 * sum(1 for l in ls if l["posicao"] and l["posicao"] <= c) / len(ls), 1)

    tipos = sorted({l["tipo"] for l in linhas})
    resumo = {"perguntas": len(linhas),
              **{f"recall@{c}_%": recall(c) for c in CORTES},
              f"mrr@{max(CORTES)}": round(statistics.mean(1 / l["posicao"] if l["posicao"] else 0
                                                          for l in linhas), 3),
              "por_tipo": {t: {"n": sum(l["tipo"] == t for l in linhas),
                               f"recall@{k}_%": recall(k, [l for l in linhas if l["tipo"] == t])}
                           for t in tipos},
              "por_tema": {t: {"n": sum(l["tema"] == t for l in linhas),
                               f"recall@{k}_%": recall(k, [l for l in linhas if l["tema"] == t]),
                               "mrr": round(statistics.mean(1 / l["posicao"] if l["posicao"] else 0
                                                            for l in linhas if l["tema"] == t), 3)}
                           for t in sorted({l["tema"] for l in linhas})}}
    data = datetime.now().isoformat(timespec="seconds")
    nome = f"busca-k{k}{'-termos' if termos else ''}-rrf{retrieve.RRF_K}"
    md = [f"# Eval de busca ({nome}) — {data}", "",
          f"Perfil `{perfil}`, sem LLM, {'com termos da norma de arquivo' if termos else 'sem termos da norma'}, "
          f"RRF k = {retrieve.RRF_K}; "
          f"k = {k} é o número de trechos enviados ao modelo.", "",
          "| Métrica | Valor |", "|---|---|"]
    md += [f"| {c} | {v} |" for c, v in resumo.items() if not c.startswith("por_")]
    md += ["", f"| Tema | n | Recall@{k} % | MRR |", "|---|---|---|---|"]
    md += [f"| {t} | {v['n']} | {v[f'recall@{k}_%']} | {v['mrr']} |" for t, v in resumo["por_tema"].items()]
    md += ["", f"| Tipo | n | Recall@{k} % |", "|---|---|---|"]
    md += [f"| {t} | {v['n']} | {v[f'recall@{k}_%']} |" for t, v in resumo["por_tipo"].items()]
    md += ["", f"## Fora dos {k} primeiros", ""]
    for l in linhas:
        if not (l["posicao"] and l["posicao"] <= k):
            md += [f"**{l['id']}** ({l['tipo']}) {l['pergunta']}  ",
                   f"Esperado: {', '.join(l['refs'])}; posição: {l['posicao'] or f'> {max(CORTES)}'}  ",
                   f"Veio: {', '.join(l['top'])}", ""]
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    base = RESULTADOS / f"{data[:16].replace(':', '')}-{nome}"
    base.with_suffix(".json").write_text(json.dumps(
        {"config": {"nome": nome, "data": data, "perfil": perfil, "k": k},
         "resumo": resumo, "linhas": linhas}, ensure_ascii=False, indent=2))
    base.with_suffix(".md").write_text("\n".join(md))
    print(f"\n{json.dumps(resumo, ensure_ascii=False, indent=2)}")
    print(f"\n{len(linhas)} perguntas em {time.time() - inicio:.0f} s -> {base}.md")
    return 0


def carregar_perguntas(perfil: str = "publico", ids: str | None = None) -> list[dict]:
    perguntas = [json.loads(l) for l in PERGUNTAS.read_text(encoding="utf-8").splitlines() if l.strip()]
    perguntas = [q for q in perguntas if q["perfil"] == perfil or perfil == "local"]
    if ids:
        alvo = set(ids.split(","))
        perguntas = [q for q in perguntas if q["id"] in alvo]
    return perguntas


def main() -> int:
    ap = argparse.ArgumentParser(description="Roda os evals do RAG")
    ap.add_argument("--ids", help="ex.: q01,q05")
    ap.add_argument("--limite", type=int)
    ap.add_argument("--perfil", default="publico")
    ap.add_argument("--modelo", default=MODELO_PADRAO)
    ap.add_argument("-k", type=int, default=K_PADRAO)
    ap.add_argument("--sem-reescrita", action="store_true")
    ap.add_argument("--raciocinio", action="store_true")
    ap.add_argument("--publico", default=PUBLICO_PADRAO, choices=tuple(PUBLICOS))
    ap.add_argument("--nome", help="rótulo da execução")
    ap.add_argument("--so-busca", action="store_true", help="mede só a recuperação, sem LLM")
    ap.add_argument("--termos", help="com --so-busca: JSON {id: termos da norma} no lugar do LLM")
    args = ap.parse_args()

    perguntas = carregar_perguntas(args.perfil, args.ids)
    if args.limite:
        perguntas = perguntas[:args.limite]
    if args.so_busca:
        termos = json.loads(Path(args.termos).read_text()) if args.termos else None
        return avaliar_busca(perguntas, args.perfil, args.k, termos)

    config = {
        "nome": args.nome or f"{args.modelo.replace(':', '-')}{'-raciocinio' if args.raciocinio else ''}"
                             f"{'-sem-reescrita' if args.sem_reescrita else ''}-k{args.k}",
        "data": datetime.now().isoformat(timespec="seconds"), "modelo": args.modelo, "k": args.k,
        "reescrita": not args.sem_reescrita, "raciocinio": args.raciocinio, "perfil": args.perfil,
        "publico": args.publico,
    }
    rag = Respondedor(args.perfil, args.modelo, args.k, not args.sem_reescrita, args.raciocinio,
                     args.publico)

    linhas: list[dict] = []
    inicio = time.time()
    for i, q in enumerate(perguntas, 1):
        try:
            r = rag.responder(q["pergunta"])
        except ErroLLM as e:
            print(f"[{i}/{len(perguntas)}] {q['id']} ERRO: {e}", file=sys.stderr)
            continue
        linhas.append(linha_resultado(q, r))
        nota = linhas[-1]["nota"]
        marca = "ok " if nota["acertou"] else "ERR"
        print(f"[{i}/{len(perguntas)}] {marca} {q['id']} rec={nota['posicao']} "
              f"{r.tempos['total']:.0f}s  {q['pergunta'][:70]}", flush=True)

    if not linhas:
        return 1
    salvar(config, linhas, inicio)
    return 0


def linha_resultado(q: dict, r) -> dict:
    return {"id": q["id"], "tipo": q["tipo"], "tema": q.get("tema", "geral"), "pergunta": q["pergunta"], "refs": q["refs"],
            "resposta_esperada": q["resposta_esperada"],
            "conclusao_esperada": q["conclusao"], "nota": pontuar(q, r), "resposta": r.como_dict()}


def salvar(config: dict, linhas: list[dict], inicio: float) -> Path:
    resumo = resumir(linhas)
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    base = RESULTADOS / f"{config['data'][:16].replace(':', '')}-{config['nome']}"
    base.with_suffix(".json").write_text(json.dumps(
        {"config": config, "resumo": resumo, "linhas": linhas}, ensure_ascii=False, indent=2))
    base.with_suffix(".md").write_text(relatorio_md(config, resumo, linhas))
    print(f"\n{json.dumps(resumo, ensure_ascii=False, indent=2)}")
    print(f"\n{len(linhas)} perguntas em {(time.time() - inicio) / 60:.1f} min -> {base}.md")
    return base


if __name__ == "__main__":
    sys.exit(main())
