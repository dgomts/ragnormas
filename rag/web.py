"""Página local de consulta às normas: busca com trechos e, opcionalmente,
resposta do LLM com citações verificadas.

Só a biblioteca padrão. Escuta apenas em 127.0.0.1.

  GET  /              a página (web/index.html)
  GET  /api/status    perfil, documentos e se o LLM está disponível
  GET  /api/folhas    folhas de consulta (folhas/*.md) com os números conferidos
  GET  /api/prontas   perguntas já respondidas, com citações conferidas (prontas.json)
  GET  /api/temas     temas de trabalho (temas.toml): mapa e fluxos, com os dispositivos do índice
  POST /api/trechos   {"ids": [...]} -> texto completo dos trechos
  POST /api/buscar    {"pergunta", "termos"?, "k"?} -> trechos, sem LLM
  POST /api/perguntar {"pergunta", "raciocinio"?, "k"?, "publico"?} -> resposta, pontos e citações

O modo busca usa só o modelo de embeddings (~670 MB). O modo resposta carrega
o LLM (qwen3:4b: ~3,5 GB), que o Ollama descarrega após RAG_KEEP_ALIVE.

Uso: .venv/bin/python -m rag.web [--porta 8765] [--perfil publico]
"""

from __future__ import annotations

import argparse
import json
import sys
import threading
import time
import tomllib
import urllib.error
import urllib.request
from urllib.parse import urlsplit
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from rag.answer import K_PADRAO, PUBLICO_PADRAO, PUBLICOS, Respondedor
from rag.folhas import Folhas
from rag.llm import MODELO_PADRAO, OLLAMA_URL, ErroLLM

ROOT = Path(__file__).resolve().parent.parent
PAGINA = ROOT / "web" / "index.html"
TEMAS = ROOT / "temas.toml"
PRONTAS = ROOT / "prontas.json"
MAX_IDS = 12
MAX_PERGUNTA = 500
MAX_CORPO = 8 * 1024

CAMPOS_TRECHO = ("id", "doc", "titulo_doc", "edicao", "ref", "pagina_inicio", "pagina_fim",
                 "caminho", "vigente", "nota", "texto")


def trecho_publico(t: dict, origens: dict | None = None) -> dict:
    d = {c: t.get(c) for c in CAMPOS_TRECHO}
    if origens is not None:
        d["origens"] = origens
    return d


def estado_llm() -> dict:
    """O Ollama responde e tem o modelo? Não carrega o modelo."""
    try:
        with urllib.request.urlopen(f"{OLLAMA_URL}/api/tags", timeout=2) as r:
            nomes = {m["name"] for m in json.load(r).get("models", [])}
    except (urllib.error.URLError, TimeoutError, ValueError):
        return {"disponivel": False, "modelo": MODELO_PADRAO, "erro": f"Ollama fora do ar em {OLLAMA_URL}"}
    if MODELO_PADRAO not in nomes:
        return {"disponivel": False, "modelo": MODELO_PADRAO,
                "erro": f"modelo {MODELO_PADRAO} não está no Ollama ({OLLAMA_URL})"}
    return {"disponivel": True, "modelo": MODELO_PADRAO, "erro": None}


class App:
    def __init__(self, perfil: str):
        self.perfil = perfil
        self.rag = Respondedor(perfil)
        # Uma conexão SQLite e um LLM local: um pedido por vez.
        self.trava = threading.Lock()
        db = self.rag.buscador.db
        self.folhas = Folhas(db)
        self.docs = [dict(r) for r in db.execute(
            "SELECT titulo_doc, edicao, vigente, nota, COUNT(*) AS trechos "
            "FROM trecho GROUP BY doc ORDER BY MIN(rowid)")]

    def ids_de(self, ref: str) -> list[str]:
        """'ren1000:art-301' -> o artigo inteiro (art-301-p1, art-301-p2...)."""
        return [r[0] for r in self.rag.buscador.db.execute(
            "SELECT id FROM trecho WHERE id = ? OR id LIKE ? ORDER BY rowid", (ref, f"{ref}-p%"))]

    def temas(self) -> dict:
        """Relido a cada pedido: editar temas.toml não exige reiniciar."""
        dados = tomllib.loads(TEMAS.read_text(encoding="utf-8"))
        db = self.rag.buscador.db
        with self.trava:
            for tema in dados.get("tema", []):
                itens = [i for g in tema.get("grupo", []) for i in g.get("item", [])]
                itens += [e for f in tema.get("fluxo", []) for e in f.get("etapa", [])]
                for item in itens:
                    ids = [i for ref in item["refs"] for i in self.ids_de(ref)]
                    item["trechos"] = [dict(r) for r in (db.execute(
                        "SELECT id, ref, titulo_doc, pagina_inicio, pagina_fim, vigente FROM trecho "
                        f"WHERE id IN ({','.join('?' * len(ids))}) ORDER BY rowid", ids) if ids else [])]
                    item["faltando"] = [ref for ref in item["refs"] if not self.ids_de(ref)]
                for fluxo in tema.get("fluxo", []):
                    fluxo["gatilho_trechos"] = [i for ref in fluxo.get("gatilhos", []) for i in self.ids_de(ref)]
        return dados

    def lista_folhas(self) -> dict:
        """Relidas a cada pedido: editar um .md não exige reiniciar."""
        with self.trava:
            return {"folhas": self.folhas.listar()}

    def prontas(self) -> dict:
        """Perguntas já respondidas (prontas.json, gerado por rag.prontas)."""
        if not PRONTAS.exists():
            return {"perguntas": []}
        return json.loads(PRONTAS.read_text(encoding="utf-8"))

    def trechos(self, ids: list[str]) -> dict:
        with self.trava:
            achados = []
            for i in ids[:MAX_IDS]:
                try:
                    achados.append(trecho_publico(self.rag.buscador.trecho_por_id(i)))
                except KeyError:
                    continue
        return {"trechos": achados}

    def status(self) -> dict:
        return {"perfil": self.perfil, "docs": self.docs, "llm": estado_llm(), "k": K_PADRAO,
                "publicos": list(PUBLICOS), "publico": PUBLICO_PADRAO}

    def buscar(self, pergunta: str, termos: str | None, k: int) -> dict:
        inicio = time.time()
        with self.trava:
            res = self.rag.buscador.buscar(pergunta, k=k, extras=[termos] if termos else None)
        return {"trechos": [trecho_publico(r.trecho, r.origens) for r in res],
                "segundos": round(time.time() - inicio, 2)}

    def perguntar(self, pergunta: str, raciocinio: bool, k: int, publico: str) -> dict:
        with self.trava:
            self.rag.k, self.rag.raciocinio, self.rag.publico = k, raciocinio, publico
            r = self.rag.responder(pergunta)
        return {"resposta": r.resposta, "encontrou": r.encontrou, "modelo": r.modelo,
                "publico": r.publico, "pontos": r.pontos,
                "termos": r.consulta_reescrita, "avisos": r.avisos, "tempos": r.tempos,
                "tokens": r.tokens,
                "citacoes": [{"n": c.n, "ref": c.ref, "titulo_doc": c.titulo_doc,
                              "pagina": c.pagina, "citacao": c.citacao, "verificada": c.verificada}
                             for c in r.citacoes],
                "trechos": [trecho_publico(t) for t in r.trechos]}


def criar_handler(app: App):
    class Handler(BaseHTTPRequestHandler):
        server_version = "rag-normas"

        def log_message(self, fmt, *args):  # só erros e pedidos à API
            if self.path.startswith("/api/"):
                sys.stderr.write(f"{self.command} {self.path} {args[1] if len(args) > 1 else ''}\n")

        def _json(self, dados: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
            corpo = json.dumps(dados, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(corpo)

        def _erro(self, status: HTTPStatus, mensagem: str) -> None:
            self._json({"erro": mensagem}, status)

        def do_GET(self) -> None:
            caminho = urlsplit(self.path).path  # /?tema=tarifa abre a página
            if caminho in ("/", "/index.html"):
                corpo = PAGINA.read_bytes()
                self.send_response(HTTPStatus.OK)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(corpo)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(corpo)
            elif caminho == "/api/status":
                self._json(app.status())
            elif caminho == "/api/folhas":
                try:
                    self._json(app.lista_folhas())
                except (OSError, ValueError, KeyError) as e:
                    self._erro(HTTPStatus.INTERNAL_SERVER_ERROR, f"folha inválida: {e}")
            elif caminho == "/api/prontas":
                try:
                    self._json(app.prontas())
                except (OSError, json.JSONDecodeError) as e:
                    self._erro(HTTPStatus.INTERNAL_SERVER_ERROR, f"prontas.json inválido: {e}")
            elif caminho == "/api/temas":
                try:
                    self._json(app.temas())
                except (OSError, tomllib.TOMLDecodeError, KeyError) as e:
                    self._erro(HTTPStatus.INTERNAL_SERVER_ERROR, f"temas.toml inválido: {e}")
            else:
                self._erro(HTTPStatus.NOT_FOUND, "não encontrado")

        def do_POST(self) -> None:
            tamanho = int(self.headers.get("Content-Length") or 0)
            if tamanho > MAX_CORPO:
                return self._erro(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, "pedido grande demais")
            try:
                dados = json.loads(self.rfile.read(tamanho) or b"{}")
            except json.JSONDecodeError:
                return self._erro(HTTPStatus.BAD_REQUEST, "JSON inválido")
            if not isinstance(dados, dict):
                return self._erro(HTTPStatus.BAD_REQUEST, "JSON inválido")
            if self.path == "/api/trechos":
                ids = dados.get("ids")
                if not isinstance(ids, list) or not all(isinstance(i, str) for i in ids):
                    return self._erro(HTTPStatus.BAD_REQUEST, "ids deve ser uma lista de textos")
                return self._json(app.trechos(ids))

            pergunta = str(dados.get("pergunta", "")).strip()
            if not pergunta:
                return self._erro(HTTPStatus.BAD_REQUEST, "escreva uma pergunta")
            if len(pergunta) > MAX_PERGUNTA:
                return self._erro(HTTPStatus.BAD_REQUEST, f"pergunta com mais de {MAX_PERGUNTA} caracteres")
            try:
                k = min(max(int(dados.get("k", K_PADRAO)), 1), 20)
            except (TypeError, ValueError):
                return self._erro(HTTPStatus.BAD_REQUEST, "k inválido")

            try:
                if self.path == "/api/buscar":
                    termos = str(dados.get("termos") or "").strip()[:MAX_PERGUNTA] or None
                    self._json(app.buscar(pergunta, termos, k))
                elif self.path == "/api/perguntar":
                    publico = str(dados.get("publico") or PUBLICO_PADRAO)
                    if publico not in PUBLICOS:
                        return self._erro(HTTPStatus.BAD_REQUEST, f"público inválido: use {', '.join(PUBLICOS)}")
                    self._json(app.perguntar(pergunta, bool(dados.get("raciocinio")), k, publico))
                else:
                    self._erro(HTTPStatus.NOT_FOUND, "não encontrado")
            except ErroLLM as e:
                self._erro(HTTPStatus.SERVICE_UNAVAILABLE, str(e))
            except Exception as e:  # noqa: BLE001 - devolve o erro à página em vez de derrubar a conexão
                sys.stderr.write(f"erro em {self.path}: {e!r}\n")
                self._erro(HTTPStatus.INTERNAL_SERVER_ERROR, f"erro interno: {type(e).__name__}")

    return Handler


def main() -> int:
    ap = argparse.ArgumentParser(description="Página local de consulta às normas")
    ap.add_argument("--porta", type=int, default=8765)
    ap.add_argument("--perfil", default="publico", choices=("publico", "local"))
    args = ap.parse_args()
    app = App(args.perfil)
    servidor = ThreadingHTTPServer(("127.0.0.1", args.porta), criar_handler(app))
    print(f"rag-normas em http://127.0.0.1:{args.porta}  (perfil {args.perfil}; Ctrl+C para sair)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
