"""Busca híbrida: BM25 (FTS5) + vetores + referências explícitas, fundidos por
Reciprocal Rank Fusion.

- BM25 acerta siglas e números ("DRP", "10 dias úteis", "subgrupo A4").
- Vetores acertam paráfrase ("cortar a luz" ~ "suspensão do fornecimento").
- Referência explícita ("art. 421", "item 2.3", "Anexo IV") entra direto: quem
  cita o artigo quer aquele artigo.

Uso: .venv/bin/python -m rag.retrieve "pergunta" [--perfil publico|local] [-k 8]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from rag.embeddings import Embedder

ROOT = Path(__file__).resolve().parent.parent
INDEX_DIR = ROOT / "data" / "index"

RRF_K = int(os.environ.get("RAG_RRF_K", 10))  # quanto menor, mais pesa o 1º lugar; 60 (o usual) deixava em 8º um trecho que era 1º em 3 de 5 buscas (evals 2026-12-05)
CANDIDATOS = 30  # quantos resultados cada busca contribui para a fusão
PESO_CABECALHO = 2.0  # bm25: documento, referência e caminho pesam o dobro do texto

PALAVRAS_VAZIAS = set("""
a à ao aos as às o os um uma uns umas de da das do dos dum duma em na nas no nos
num numa por pela pelas pelo pelos para pra com sem sob sobre entre até após
e ou mas se que qual quais quando como onde quem cujo cuja é são ser sido está
estão foi há ter tem têm deve devem pode podem posso qual quanto quantos quanta
meu minha seu sua seus suas isso isto esse essa este esta aquele aquela não sim
mais menos muito já ainda também lá cá eu você ele ela eles elas nós vocês
""".split())

REF_ARTIGO = re.compile(r"\bart(?:igo)?s?\.?\s*(\d+)\s*[º°o]?(?:\s*-\s*([A-Za-z])\b)?", re.I)
REF_ITEM = re.compile(r"\bite(?:m|ns)\s+(\d+(?:\.\d+)+)", re.I)
REF_ANEXO = re.compile(r"\banexo\s+([IVXLC]+|[A-Z])\b", re.I)


def termo_fts(palavra: str) -> str:
    """Prefixo no lugar da raiz: o FTS5 não tem stemmer para português, então
    "suspender" vira suspen* (casa com "suspensão") e "sábado" vira sába*
    (casa com "sábados"). Números e palavras curtas ficam exatos."""
    if palavra.isdigit() or len(palavra) < 5:
        return f'"{palavra}"'
    return f'"{palavra[:max(4, len(palavra) - 3)]}"*'


@dataclass
class Resultado:
    trecho: dict
    score: float
    origens: dict[str, int] = field(default_factory=dict)  # busca → posição (1 = primeiro)


class Buscador:
    def __init__(self, perfil: str = "publico", embedder: Embedder | None = None):
        pasta = INDEX_DIR / perfil
        if not (pasta / "meta.json").exists():
            raise FileNotFoundError(f"índice {perfil} não encontrado: rode python -m rag.index")
        self.meta = json.loads((pasta / "meta.json").read_text())
        self.db = sqlite3.connect(pasta / "indice.sqlite", check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.vetores = np.load(pasta / "vetores.npy")
        self._embedder = embedder

    @property
    def embedder(self) -> Embedder:
        if self._embedder is None:
            self._embedder = Embedder(self.meta["modelo"])
        elif self._embedder.chave != self.meta["modelo"]:
            raise ValueError(f"índice usa {self.meta['modelo']}, embedder é {self._embedder.chave}")
        return self._embedder

    # ------------------------------------------------------------ buscas

    def bm25(self, pergunta: str, n: int = CANDIDATOS) -> list[int]:
        termos = [t for t in re.findall(r"[\wº°§]+", pergunta.lower())
                  if t.isdigit() or (t not in PALAVRAS_VAZIAS and len(t) > 1)]
        if not termos:
            return []
        consulta = " OR ".join(dict.fromkeys(map(termo_fts, termos)))
        linhas = self.db.execute(
            "SELECT rowid FROM trecho_fts WHERE trecho_fts MATCH ? "
            "ORDER BY bm25(trecho_fts, ?, 1.0) LIMIT ?",
            (consulta, PESO_CABECALHO, n))
        return [r[0] for r in linhas]

    def vetorial(self, pergunta: str, n: int = CANDIDATOS) -> list[int]:
        scores = self.vetores @ self.embedder.pergunta(pergunta)
        melhores = np.argsort(-scores)[:n]
        return [int(i) + 1 for i in melhores]  # rowid = posição + 1

    def referencias(self, pergunta: str) -> list[int]:
        """Trechos citados pela referência: artigo (todas as partes), item, anexo."""
        filtros: list[tuple[str, tuple]] = []
        for num, letra in REF_ARTIGO.findall(pergunta):
            sufixo = f"art-{num}" + (f"-{letra.lower()}" if letra else "")
            filtros.append(("id LIKE ? OR id LIKE ?", (f"%:{sufixo}", f"%:{sufixo}-p%")))
        for num in REF_ITEM.findall(pergunta):
            filtros.append(("ref LIKE ? OR ref LIKE ?", (f"%item {num}", f"%itens {num} a %")))
        for num in REF_ANEXO.findall(pergunta):
            filtros.append(("ref LIKE ?", (f"%Anexo {num.upper()}%",)))
        rowids: list[int] = []
        for where, args in filtros:
            rowids += [r[0] for r in self.db.execute(
                f"SELECT rowid FROM trecho WHERE {where} ORDER BY rowid LIMIT 6", args)]
        return list(dict.fromkeys(rowids))

    # ------------------------------------------------------------- fusão

    def buscar(self, pergunta: str, k: int = 8, docs: list[str] | None = None,
               extras: list[str] | None = None) -> list[Resultado]:
        """`extras`: outras formulações da pergunta (ex.: reescrita em termos da
        norma); cada uma roda BM25 e vetores e entra na mesma fusão."""
        listas = {"referencia": self.referencias(pergunta),
                  "bm25": self.bm25(pergunta), "vetor": self.vetorial(pergunta)}
        for i, extra in enumerate(extras or [], start=1):
            listas[f"bm25_extra{i}"] = self.bm25(extra)
            listas[f"vetor_extra{i}"] = self.vetorial(extra)
        scores: dict[int, float] = {}
        origens: dict[int, dict[str, int]] = {}
        for nome, rowids in listas.items():
            peso = 2.0 if nome == "referencia" else 1.0
            for pos, rowid in enumerate(rowids, start=1):
                scores[rowid] = scores.get(rowid, 0.0) + peso / (RRF_K + pos)
                origens.setdefault(rowid, {})[nome] = pos

        resultados: list[Resultado] = []
        for rowid in sorted(scores, key=scores.get, reverse=True):
            trecho = self.trecho(rowid)
            if docs and trecho["doc"] not in docs:
                continue
            resultados.append(Resultado(trecho, scores[rowid], origens[rowid]))
            if len(resultados) == k:
                break
        return resultados

    def trecho_por_id(self, trecho_id: str) -> dict:
        linha = self.db.execute("SELECT rowid FROM trecho WHERE id = ?", (trecho_id,)).fetchone()
        if linha is None:
            raise KeyError(f"trecho {trecho_id} não está no índice (reindexou?)")
        return self.trecho(linha[0])

    def trecho(self, rowid: int) -> dict:
        r = dict(self.db.execute("SELECT * FROM trecho WHERE rowid = ?", (rowid,)).fetchone())
        r["caminho"] = json.loads(r["caminho"])
        r["vigente"] = bool(r["vigente"])
        return r


def main() -> int:
    ap = argparse.ArgumentParser(description="Busca híbrida nos índices")
    ap.add_argument("pergunta")
    ap.add_argument("--perfil", default="publico", choices=("publico", "local"))
    ap.add_argument("-k", type=int, default=8)
    args = ap.parse_args()

    for i, r in enumerate(Buscador(args.perfil).buscar(args.pergunta, args.k), start=1):
        t = r.trecho
        origens = " ".join(f"{k}#{v}" for k, v in r.origens.items())
        print(f"{i}. {t['titulo_doc']}, {t['ref']} (p. {t['pagina_inicio']})  [{origens}]")
        print(f"   {t['texto'][:160].replace(chr(10), ' / ')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
