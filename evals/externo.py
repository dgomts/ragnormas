"""Eval com um gerador externo no lugar do LLM local, sem gastar RAM.

Serve para medir o teto de qualidade (ex.: o Claude respondendo no chat do
Claude Code) e testar prompt, verificação e gabarito antes de ter máquina para
um modelo maior. As respostas passam pela mesma verificação de citações e pela
mesma pontuação de evals/run.py.

  1. exportar: busca os trechos de cada pergunta e grava o prompt completo
     (sistema + usuário) e os ids dos trechos, na ordem numerada.
       .venv/bin/python -m evals.externo exportar --pasta evals/externo/claude \
           [--termos termos.json] [--ids q01,q05] [-k 6]
     termos.json (opcional) = {"q05": "suspensão do fornecimento, ..."}: o papel
     da etapa de extração de termos da norma, feita pelo mesmo gerador.
  2. o gerador escreve <pasta>/respostas.jsonl, uma linha por pergunta:
       {"id": "q01", "citacoes": [{"trecho": 1, "citacao": "..."}],
        "encontrou": true, "resposta": "... [1]",
        "pontos": [{"tipo": "valor", "texto": "... [1]"}]}
  3. pontuar:
       .venv/bin/python -m evals.externo pontuar --pasta evals/externo/claude --nome claude
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

from evals.run import carregar_perguntas, linha_resultado, salvar
from rag.answer import K_PADRAO, PUBLICO_PADRAO, PUBLICOS, Respondedor, montar_resposta, sistema_resposta
from rag.retrieve import Buscador


def exportar(args) -> int:
    pasta = Path(args.pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    termos = json.loads(Path(args.termos).read_text()) if args.termos else {}
    rag = Respondedor(args.perfil, k=args.k, reescrever=False, publico=args.publico)
    contexto, md = {}, [f"# Sistema\n\n{sistema_resposta(args.publico)}\n"]
    for q in carregar_perguntas(args.perfil, args.ids):
        trechos, usuario = rag.preparar(q["pergunta"], termos.get(q["id"]))
        contexto[q["id"]] = {"termos": termos.get(q["id"]), "trechos": [t["id"] for t in trechos]}
        md.append(f"# {q['id']}\n\n{usuario}\n")
    (pasta / "contexto.json").write_text(json.dumps(
        {"perfil": args.perfil, "k": args.k, "publico": args.publico, "perguntas": contexto}, ensure_ascii=False, indent=2))
    (pasta / "prompts.md").write_text("\n".join(md))
    print(f"{len(contexto)} prompts -> {pasta / 'prompts.md'}")
    return 0


def pontuar(args) -> int:
    pasta = Path(args.pasta)
    ctx = json.loads((pasta / "contexto.json").read_text())
    respostas = {r["id"]: r for r in map(json.loads,
                 (pasta / "respostas.jsonl").read_text().splitlines()) if r}
    buscador = Buscador(ctx["perfil"])
    perguntas = {q["id"]: q for q in carregar_perguntas(ctx["perfil"])}
    linhas, inicio = [], time.time()
    for qid, c in ctx["perguntas"].items():
        if qid not in respostas:
            print(f"{qid}: sem resposta, fica de fora", file=sys.stderr)
            continue
        q = perguntas[qid]
        trechos = [buscador.trecho_por_id(t) for t in c["trechos"]]
        r = montar_resposta(q["pergunta"], respostas[qid], trechos, c["termos"], args.nome,
                            {"total": 0.0}, {"entrada": 0, "saida": 0}, [],
                            ctx.get("publico", PUBLICO_PADRAO))
        linhas.append(linha_resultado(q, r))
        n = linhas[-1]["nota"]
        print(f"{'ok ' if n['acertou'] else 'ERR'} {qid} {q['pergunta'][:70]}")
    config = {"nome": args.nome, "data": datetime.now().isoformat(timespec="seconds"),
              "modelo": args.nome, "k": ctx["k"], "reescrita": any(c["termos"] for c in ctx["perguntas"].values()),
              "raciocinio": None, "perfil": ctx["perfil"], "publico": ctx.get("publico", PUBLICO_PADRAO)}
    salvar(config, linhas, inicio)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Eval com gerador externo")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("exportar")
    e.add_argument("--pasta", required=True)
    e.add_argument("--termos")
    e.add_argument("--ids")
    e.add_argument("--perfil", default="publico")
    e.add_argument("-k", type=int, default=K_PADRAO)
    e.add_argument("--publico", default=PUBLICO_PADRAO, choices=tuple(PUBLICOS))
    p = sub.add_parser("pontuar")
    p.add_argument("--pasta", required=True)
    p.add_argument("--nome", required=True)
    args = ap.parse_args()
    return exportar(args) if args.cmd == "exportar" else pontuar(args)


if __name__ == "__main__":
    sys.exit(main())
