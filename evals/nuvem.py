"""Roda os evals contra a versão na Cloudflare (ou o `wrangler dev`), com a
mesma pontuação de evals/run.py.

O Worker precisa de PERMITIR_TROCA_MODELO e de limites altos (no .dev.vars)
para aceitar o campo "modelo" e não barrar a bateria.

Uso: .venv/bin/python -m evals.nuvem --modelo qwen3-30b [--url http://127.0.0.1:8787] [--ids q01,q02] [--limite 20]
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from types import SimpleNamespace

from evals.run import carregar_perguntas, pontuar, salvar


def como_resposta(d: dict) -> SimpleNamespace:
    """O JSON da API no formato que pontuar() espera (o de rag.answer.Resposta)."""
    r = SimpleNamespace(**d)
    r.citacoes = [SimpleNamespace(**c) for c in d["citacoes"]]
    r.consulta_reescrita = d.get("termos")
    r.como_dict = lambda: {**d, "trechos": [{"id": t["id"], "ref": t["ref"]} for t in d["trechos"]],
                           "consulta_reescrita": d.get("termos")}
    return r


def perguntar(url: str, pergunta: str, modelo: str) -> dict:
    corpo = json.dumps({"pergunta": pergunta, "modelo": modelo}).encode()
    pedido = urllib.request.Request(f"{url}/api/perguntar", data=corpo, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(pedido, timeout=300) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(json.load(e).get("erro", f"HTTP {e.code}")) from e


def main() -> int:
    ap = argparse.ArgumentParser(description="Evals contra o Worker da Cloudflare")
    ap.add_argument("--url", default="http://127.0.0.1:8787")
    ap.add_argument("--modelo", required=True)
    ap.add_argument("--ids")
    ap.add_argument("--limite", type=int)
    args = ap.parse_args()

    perguntas = carregar_perguntas("publico", args.ids)[:args.limite]
    config = {"nome": f"nuvem-{args.modelo.replace('.', '-')}", "data": datetime.now().isoformat(timespec="seconds"),
              "modelo": args.modelo, "k": 6, "reescrita": True, "raciocinio": False, "perfil": "publico",
              "url": args.url}
    linhas, inicio = [], time.time()
    for i, q in enumerate(perguntas, 1):
        try:
            r = como_resposta(perguntar(args.url, q["pergunta"], args.modelo))
        except (RuntimeError, urllib.error.URLError, TimeoutError) as e:
            print(f"[{i}/{len(perguntas)}] {q['id']} ERRO: {e}", file=sys.stderr, flush=True)
            if "cota" in str(e).lower() or "acabaram" in str(e).lower():
                break
            continue
        linha = {"id": q["id"], "tipo": q["tipo"], "tema": q.get("tema", "geral"), "pergunta": q["pergunta"],
                 "refs": q["refs"], "resposta_esperada": q["resposta_esperada"],
                 "conclusao_esperada": q["conclusao"], "nota": pontuar(q, r), "resposta": r.como_dict()}
        linhas.append(linha)
        n = linha["nota"]
        print(f"[{i}/{len(perguntas)}] {'ok ' if n['acertou'] else 'ERR'} {q['id']} rec={n['posicao']} "
              f"{r.tempos['total']:.0f}s tok={r.tokens['entrada']}+{r.tokens['saida']}  {q['pergunta'][:60]}", flush=True)
    if not linhas:
        return 1
    salvar(config, linhas, inicio)
    return 0


if __name__ == "__main__":
    sys.exit(main())
