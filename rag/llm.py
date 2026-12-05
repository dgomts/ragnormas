"""Cliente mínimo do Ollama (LLM local, sem custo por uso).

Fala com a API HTTP do Ollama usando só a biblioteca padrão. A saída é JSON
forçado por esquema, para a resposta e as citações virem estruturadas.

Endereços (variáveis de ambiente):
  OLLAMA_URL        LLM; padrão http://localhost:11434. Para usar outra máquina
                    da rede: OLLAMA_URL=http://192.168.x.x:11434 (lá, o Ollama
                    sobe com OLLAMA_HOST=0.0.0.0 ollama serve)
  OLLAMA_EMBED_URL  embeddings; padrão = OLLAMA_URL. Permite deixar os
                    embeddings (leves) aqui e o LLM grande na outra máquina
  RAG_MODELO        modelo do LLM; padrão qwen3:4b
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_EMBED_URL = os.environ.get("OLLAMA_EMBED_URL", OLLAMA_URL).rstrip("/")
MODELO_PADRAO = os.environ.get("RAG_MODELO", "qwen3:4b")
KEEP_ALIVE = os.environ.get("RAG_KEEP_ALIVE", "2m")
# 8k tokens: cabe a pergunta, o prompt e ~6 trechos de até 650 tokens. Mais que
# isso pesa na RAM de uma máquina de 8 GB.
CONTEXTO = 8192


class ErroLLM(RuntimeError):
    pass


@dataclass
class Saida:
    dados: dict
    tokens_entrada: int
    tokens_saida: int
    segundos: float


def gerar_json(sistema: str, usuario: str, esquema: dict, modelo: str = MODELO_PADRAO,
               max_tokens: int = 1024, raciocinio: bool = False) -> Saida:
    """`raciocinio`: deixa o Qwen3 pensar antes de responder. Acerta mais em
    perguntas que exigem ligar termos, mas leva minutos numa máquina de 8 GB."""
    if raciocinio:
        max_tokens = max(max_tokens, 8000)  # o raciocínio também conta no limite
    corpo = {
        "model": modelo,
        "messages": [{"role": "system", "content": sistema},
                     {"role": "user", "content": usuario}],
        "format": esquema,
        "stream": False,
        "think": raciocinio,
        "keep_alive": KEEP_ALIVE,
        "options": {"temperature": 0, "num_ctx": CONTEXTO, "num_predict": max_tokens},
    }
    pedido = urllib.request.Request(f"{OLLAMA_URL}/api/chat", data=json.dumps(corpo).encode(),
                                    headers={"Content-Type": "application/json"})
    inicio = time.time()
    try:
        with urllib.request.urlopen(pedido, timeout=1800) as r:
            resposta = json.load(r)
    except urllib.error.URLError as e:
        raise ErroLLM(f"Ollama não respondeu em {OLLAMA_URL} ({e}). Rode: ollama serve") from e

    texto = resposta.get("message", {}).get("content", "")
    try:
        dados = json.loads(texto)
    except json.JSONDecodeError as e:
        motivo = resposta.get("done_reason")
        raise ErroLLM(f"saída não é JSON válido (done_reason={motivo}): {texto[:200]!r}") from e
    return Saida(dados, resposta.get("prompt_eval_count", 0), resposta.get("eval_count", 0),
                 time.time() - inicio)
