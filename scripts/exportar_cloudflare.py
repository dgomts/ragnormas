"""Exporta o perfil `publico` para a versão na Cloudflare (pasta cloudflare/).

Gera, a partir do índice e dos arquivos escritos à mão:

  cloudflare/public/index.html          a mesma página da versão local
  cloudflare/public/dados/*.json        folhas, temas, prontas e documentos
  cloudflare/public/dados/vetores.bin   embeddings float32 (linha i = rowid i + 1)
  cloudflare/src/gerado/prompts.json    prompts e esquemas de rag.answer (uma fonte só)
  cloudflare/seed.sql                   tabelas do D1: trechos, FTS5 e contador de uso

Só entra o perfil publico: as NBRs nunca vão para a nuvem.

Uso: .venv/bin/python scripts/exportar_cloudflare.py
"""

from __future__ import annotations

import json
import shutil
import sqlite3
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import answer  # noqa: E402
from rag.web import App  # noqa: E402

CF = ROOT / "cloudflare"
PUBLICO = CF / "public"
DADOS = PUBLICO / "dados"
GERADO = CF / "src" / "gerado"
INDICE = ROOT / "data" / "index" / "publico"


def sql_texto(v) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def main() -> int:
    meta = json.loads((INDICE / "meta.json").read_text())
    perfis = {r[0] for r in sqlite3.connect(INDICE / "indice.sqlite").execute("SELECT DISTINCT perfil FROM trecho")}
    if perfis != {"publico"}:
        raise SystemExit(f"o índice publico tem trechos de outro perfil: {perfis}")

    DADOS.mkdir(parents=True, exist_ok=True)
    GERADO.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "web" / "index.html", PUBLICO / "index.html")

    app = App("publico")
    escrever = lambda nome, dados: (DADOS / nome).write_text(json.dumps(dados, ensure_ascii=False))
    escrever("folhas.json", app.lista_folhas())
    escrever("temas.json", app.temas())
    escrever("prontas.json", app.prontas())
    escrever("docs.json", {"docs": app.docs, "trechos": meta["trechos"], "modelo_embeddings": meta["modelo_nome"]})

    vetores = np.load(INDICE / "vetores.npy").astype("<f4")
    (DADOS / "vetores.bin").write_bytes(vetores.tobytes())

    (GERADO / "prompts.json").write_text(json.dumps({
        "sistema_reescrita": answer.SISTEMA_REESCRITA,
        "esquema_reescrita": answer.ESQUEMA_REESCRITA,
        "sistema_resposta": answer.sistema_resposta(),
        "esquema_resposta": answer.ESQUEMA_RESPOSTA,
        "sem_resposta": answer.SEM_RESPOSTA,
        "tipos_ponto": list(answer.TIPOS_PONTO),
        "max_pontos": answer.MAX_PONTOS,
        "k_padrao": answer.K_PADRAO,
        "dimensao": int(vetores.shape[1]),
        "trechos": int(vetores.shape[0]),
    }, ensure_ascii=False, indent=1))

    db = sqlite3.connect(INDICE / "indice.sqlite")
    colunas = [c[1] for c in db.execute("PRAGMA table_info(trecho)")]
    linhas = [
        "DROP TABLE IF EXISTS trecho_fts;",
        "DROP TABLE IF EXISTS trecho;",
        "CREATE TABLE trecho (rowid INTEGER PRIMARY KEY, id TEXT UNIQUE, doc TEXT, ref TEXT, "
        "caminho TEXT, texto TEXT, pagina_inicio INT, pagina_fim INT, titulo_doc TEXT, edicao TEXT, "
        "vigente INT, nota TEXT, perfil TEXT);",
        "CREATE VIRTUAL TABLE trecho_fts USING fts5(cabecalho, texto, tokenize = 'unicode61 remove_diacritics 2');",
        "CREATE TABLE IF NOT EXISTS uso (dia TEXT, chave TEXT, n INTEGER, PRIMARY KEY (dia, chave));",
    ]
    for r in db.execute(f"SELECT {', '.join(colunas)} FROM trecho ORDER BY rowid"):
        linhas.append(f"INSERT INTO trecho VALUES ({', '.join(map(sql_texto, r))});")
    for r in db.execute("SELECT rowid, cabecalho, texto FROM trecho_fts ORDER BY rowid"):
        linhas.append(f"INSERT INTO trecho_fts (rowid, cabecalho, texto) VALUES ({', '.join(map(sql_texto, r))});")
    (CF / "seed.sql").write_text("\n".join(linhas) + "\n", encoding="utf-8")

    print(f"{meta['trechos']} trechos, vetores {vetores.shape}, "
          f"{len(app.lista_folhas()['folhas'])} folhas -> {CF.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
