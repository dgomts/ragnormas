"""Embeddings locais via Ollama, para trechos e perguntas.

O mesmo servidor Ollama roda o LLM e o modelo de embeddings, na GPU do Mac
(Metal): o Python fica leve e a máquina não precisa manter dois motores na
memória. Os vetores dos trechos ficam em cache pelo hash do texto: trocar um
documento só recalcula o que mudou.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from rag.llm import OLLAMA_EMBED_URL, ErroLLM

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "index" / "cache_embeddings.sqlite"


@dataclass(frozen=True)
class Modelo:
    nome: str  # nome no Ollama
    prefixo_doc: str  # recebe {titulo} e {texto}
    prefixo_pergunta: str  # recebe {texto}


MODELOS = {
    # 2.048 tokens de entrada: cobre o maior trecho (2.400 caracteres) inteiro.
    # Prefixos recomendados pelo Google para busca.
    "embeddinggemma": Modelo(
        "embeddinggemma:300m",
        "title: {titulo} | text: {texto}",
        "task: search result | query: {texto}",
    ),
}
PADRAO = "embeddinggemma"


def texto_do_trecho(t: dict) -> tuple[str, str]:
    """Título e corpo usados no embedding: documento, referência e caminho
    entram junto, para "Ouvidoria" casar com o artigo da Seção da Ouvidoria."""
    titulo = f"{t['titulo_doc']}, {t['ref']}"
    corpo = " › ".join(t["caminho"]) + "\n" + t["texto"] if t["caminho"] else t["texto"]
    return titulo, corpo


class Embedder:
    def __init__(self, chave: str = PADRAO):
        self.modelo = MODELOS[chave]
        self.chave = chave

    def _calcular(self, textos: list[str]) -> np.ndarray:
        corpo = json.dumps({"model": self.modelo.nome, "input": textos}).encode()
        pedido = urllib.request.Request(f"{OLLAMA_EMBED_URL}/api/embed", data=corpo,
                                        headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(pedido, timeout=600) as r:
                vetores = np.array(json.load(r)["embeddings"], dtype=np.float32)
        except urllib.error.URLError as e:
            raise ErroLLM(f"Ollama não respondeu em {OLLAMA_EMBED_URL} ({e}). Rode: ollama serve") from e
        return vetores / np.linalg.norm(vetores, axis=1, keepdims=True)

    def pergunta(self, texto: str) -> np.ndarray:
        return self._calcular([self.modelo.prefixo_pergunta.format(texto=texto)])[0]

    def trechos(self, trechos: list[dict], progresso=None) -> np.ndarray:
        entradas = [self.modelo.prefixo_doc.format(titulo=a, texto=b)
                    for a, b in map(texto_do_trecho, trechos)]
        hashes = [hashlib.sha256(e.encode()).hexdigest() for e in entradas]

        CACHE.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(CACHE) as db:
            db.execute("CREATE TABLE IF NOT EXISTS vetor (modelo TEXT, hash TEXT, v BLOB, "
                       "PRIMARY KEY (modelo, hash))")
            guardados = {}
            for i in range(0, len(hashes), 500):
                lote = hashes[i:i + 500]
                marcas = ",".join("?" * len(lote))
                guardados.update(db.execute(
                    f"SELECT hash, v FROM vetor WHERE modelo = ? AND hash IN ({marcas})",
                    [self.modelo.nome, *lote]))

            faltam = sorted({h for h in hashes if h not in guardados})
            if progresso:
                progresso(f"embeddings: {len(hashes) - len(faltam)} em cache, {len(faltam)} a calcular")
            por_hash = dict(zip(hashes, entradas))
            for i in range(0, len(faltam), 32):
                lote = faltam[i:i + 32]
                vetores = self._calcular([por_hash[h] for h in lote])
                db.executemany("INSERT OR REPLACE INTO vetor VALUES (?, ?, ?)",
                               [(self.modelo.nome, h, v.tobytes()) for h, v in zip(lote, vetores)])
                db.commit()
                guardados.update((h, v.tobytes()) for h, v in zip(lote, vetores))
                if progresso and (i // 32) % 5 == 0:
                    progresso(f"  {min(i + 32, len(faltam))}/{len(faltam)}")

        return np.stack([np.frombuffer(guardados[h], dtype=np.float32) for h in hashes])
