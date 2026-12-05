"""Gera prontas.json: perguntas já respondidas para a página abrir na hora,
sem esperar o LLM.

As respostas vêm de uma pasta de evals/externo (contexto.json + respostas.jsonl,
escritas no formato de trabalho). Cada uma é reconstruída com montar_resposta,
que reconfere as citações no texto dos trechos: entra só a resposta com todas
as citações conferidas, sem avisos e com todo ponto ligado a um trecho.

Uso: .venv/bin/python -m rag.prontas [--pasta evals/externo/claude-trabalho]
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from evals.run import carregar_perguntas
from rag.answer import PUBLICO_PADRAO, montar_resposta
from rag.retrieve import Buscador

ROOT = Path(__file__).resolve().parent.parent
SAIDA = ROOT / "prontas.json"
# Mostradas primeiro, na abertura da página.
DESTAQUES = ["q42", "q48", "q36", "q45", "q32", "q24"]


def gerar(pasta: Path, autor: str) -> tuple[list[dict], list[str]]:
    ctx = json.loads((pasta / "contexto.json").read_text())
    respostas = {r["id"]: r for r in map(json.loads, (pasta / "respostas.jsonl").read_text().splitlines()) if r}
    perguntas = {q["id"]: q for q in carregar_perguntas(ctx["perfil"])}
    buscador = Buscador(ctx["perfil"])
    publico = ctx.get("publico", PUBLICO_PADRAO)
    prontas, recusadas = [], []
    for qid, c in ctx["perguntas"].items():
        if qid not in respostas:
            continue
        q = perguntas[qid]
        trechos = [buscador.trecho_por_id(t) for t in c["trechos"]]
        r = montar_resposta(q["pergunta"], respostas[qid], trechos, c["termos"], autor,
                            {"total": 0.0}, {"entrada": 0, "saida": 0}, [], publico)
        problemas = []
        if not r.encontrou:
            problemas.append("sem resposta")
        if r.avisos:
            problemas.extend(r.avisos)
        if any(not ci.verificada for ci in r.citacoes):
            problemas.append("citação que não confere")
        if any(not p["fontes"] for p in r.pontos):
            problemas.append("ponto sem trecho")
        if problemas:
            recusadas.append(f"{qid}: {'; '.join(problemas)}")
            continue
        prontas.append({
            "id": qid, "tema": q.get("tema"), "pergunta": q["pergunta"], "publico": r.publico,
            "resposta": r.resposta, "encontrou": r.encontrou, "pontos": r.pontos,
            "citacoes": [asdict(ci) for ci in r.citacoes], "termos": r.consulta_reescrita,
            "trechos": [t["id"] for t in trechos], "autor": autor,
        })
    ordem = {qid: i for i, qid in enumerate(DESTAQUES)}
    prontas.sort(key=lambda p: (ordem.get(p["id"], len(ordem)), p["id"]))
    for p in prontas:
        p["destaque"] = p["id"] in ordem
    return prontas, recusadas


def main() -> int:
    ap = argparse.ArgumentParser(description="Gera prontas.json com respostas conferidas")
    ap.add_argument("--pasta", default="evals/externo/claude-trabalho")
    ap.add_argument("--autor", default="Claude, a partir dos trechos")
    args = ap.parse_args()
    prontas, recusadas = gerar(Path(args.pasta), args.autor)
    SAIDA.write_text(json.dumps({"perguntas": prontas}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for r in recusadas:
        print(f"fora: {r}", file=sys.stderr)
    print(f"{len(prontas)} respostas -> {SAIDA.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
