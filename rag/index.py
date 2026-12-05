"""Monta os índices de busca a partir de data/chunks/.

Um índice por perfil: `publico` (só documentos da ANEEL, vai para a
demonstração) e `local` (todos, inclusive as NBRs). Cada índice tem:

  indice.sqlite  trechos + tabela FTS5 (BM25, sem distinguir acentos)
  vetores.npy    embeddings normalizados, linha i = trecho de rowid i + 1
  meta.json      modelo, quantidade de trechos e documentos

Uso: .venv/bin/python -m rag.index [--perfil publico|local] [--modelo embeddinggemma]
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np

from rag.chunk import carregar_corpus
from rag.embeddings import MODELOS, PADRAO, Embedder

ROOT = Path(__file__).resolve().parent.parent
CHUNKS_DIR = ROOT / "data" / "chunks"
INDEX_DIR = ROOT / "data" / "index"
PERFIS = ("publico", "local")


def carregar_trechos(perfil: str) -> list[dict]:
    """`publico` só leva documentos marcados como públicos; `local` leva todos."""
    trechos: list[dict] = []
    for doc in carregar_corpus():
        if perfil == "publico" and doc["perfil"] != "publico":
            continue
        arquivo = CHUNKS_DIR / f"{doc['id']}.jsonl"
        if not arquivo.exists():
            print(f"  {doc['id']}: sem trechos (rode rag.chunk), pulando", file=sys.stderr)
            continue
        with arquivo.open(encoding="utf-8") as f:
            trechos.extend(json.loads(linha) for linha in f)
    return trechos


def gravar_sqlite(destino: Path, trechos: list[dict]) -> None:
    destino.unlink(missing_ok=True)
    with sqlite3.connect(destino) as db:
        db.executescript("""
            CREATE TABLE trecho (
                rowid INTEGER PRIMARY KEY, id TEXT UNIQUE, doc TEXT, ref TEXT,
                caminho TEXT, texto TEXT, pagina_inicio INT, pagina_fim INT,
                titulo_doc TEXT, edicao TEXT, vigente INT, nota TEXT, perfil TEXT
            );
            -- cabecalho (documento, referência, caminho) pesa mais que o texto
            -- na busca: ver rag.retrieve.
            CREATE VIRTUAL TABLE trecho_fts USING fts5(
                cabecalho, texto, tokenize = 'unicode61 remove_diacritics 2'
            );
        """)
        for rowid, t in enumerate(trechos, start=1):
            db.execute(
                "INSERT INTO trecho VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (rowid, t["id"], t["doc"], t["ref"], json.dumps(t["caminho"], ensure_ascii=False),
                 t["texto"], t["pagina_inicio"], t["pagina_fim"], t["titulo_doc"], t["edicao"],
                 int(t["vigente"]), t["nota"], t["perfil"]))
            cabecalho = f"{t['titulo_doc']} {t['ref']} {' '.join(t['caminho'])}"
            db.execute("INSERT INTO trecho_fts (rowid, cabecalho, texto) VALUES (?,?,?)",
                       (rowid, cabecalho, t["texto"]))


def montar(perfil: str, embedder: Embedder) -> None:
    inicio = time.time()
    print(f"[{perfil}]")
    trechos = carregar_trechos(perfil)
    if not trechos:
        print("  nenhum trecho", file=sys.stderr)
        return
    destino = INDEX_DIR / perfil
    destino.mkdir(parents=True, exist_ok=True)

    vetores = embedder.trechos(trechos, progresso=lambda m: print(f"  {m}", flush=True))
    gravar_sqlite(destino / "indice.sqlite", trechos)
    np.save(destino / "vetores.npy", vetores)

    docs: dict[str, int] = {}
    for t in trechos:
        docs[t["doc"]] = docs.get(t["doc"], 0) + 1
    meta = {"modelo": embedder.chave, "modelo_nome": embedder.modelo.nome,
            "dimensao": int(vetores.shape[1]), "trechos": len(trechos), "documentos": docs,
            "criado_em": datetime.now().isoformat(timespec="seconds")}
    (destino / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    print(f"  {len(trechos)} trechos, {docs}, {time.time() - inicio:.0f}s")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--perfil", choices=PERFIS, help="padrão: os dois")
    ap.add_argument("--modelo", choices=sorted(MODELOS), default=PADRAO)
    args = ap.parse_args()

    embedder = Embedder(args.modelo)
    for perfil in [args.perfil] if args.perfil else PERFIS:
        montar(perfil, embedder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
