"""Folhas de consulta rápida (folhas/*.md) com os números conferidos na norma.

Uma folha é Markdown simples, no espírito de uma coleção de cheatsheets:

    ---
    titulo: Modalidade tarifária
    intro: Quem pode cada modalidade, quando mudar e os prazos.
    categoria: Tarifa
    doc: ren1000                  # documento padrão das referências curtas
    ordem: 1
    aviso: (opcional) texto de alerta no topo da folha
    ---

    ## Quem pode o quê {.cols-3}       seção; .cols-1 a .cols-4 (padrão 3)
    ### Grupo A {.span-2 .alerta}      cartão; .span-2, .span-3, .full, .alerta
    | Conexão | Modalidade | Fonte |    tabela; a última célula traz as
    |---|---|---|                       referências (art-220, prodist_m8:...)
    | 69 kV ou mais | azul | art-220 |
    - item de lista {art-155}          referências entre chaves no fim
    1. passo numerado {art-155}
    > nota {art-155}
    texto solto {art-155}
    @fluxo modalidade                  embute um fluxo do temas.toml
    @perguntas tarifa                  embute as perguntas prontas do tema

Cada linha com referência passa por um verificador: todo número escrito na
linha (90, 112,5, 0,92, 23h30) tem de aparecer no texto dos trechos citados.
Se a norma mudar e o número sumir, a linha aparece como "não confere".
Números depois de "Art."/"arts." são números de artigo e não são conferidos.

Uso: .venv/bin/python -m rag.folhas [--perfil publico]   (relatório de verificação)
"""

from __future__ import annotations

import argparse
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PASTA = ROOT / "folhas"

ATRIBUTOS = re.compile(r"\s*\{((?:\s*\.[\w-]+)+)\s*\}\s*$")
REFS_FIM = re.compile(r"\s*\{([^{}]+)\}\s*$")
REF_TOKEN = re.compile(r"^(?:\w+:)?(?:art|anexo|seção|secao)-[\w.\-]+$")
NUMERO = re.compile(r"\d+(?:[.,]\d+)*")
NUM_ARTIGO = re.compile(r"(?:\b(?:arts?|inc|incisos?)\.?|§+)\s*\d+(?:[.,]\d+)*(?:\s*(?:,|e|a|ao)\s*\d+(?:[.,]\d+)*)*", re.I)


def _slug(texto: str) -> str:
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def _classes(texto: str) -> tuple[str, list[str]]:
    m = ATRIBUTOS.search(texto)
    if not m:
        return texto.strip(), []
    return texto[:m.start()].strip(), [c.lstrip(".") for c in m.group(1).split()]


def _refs_de(celula: str) -> list[str] | None:
    """'art-219, art-220' -> lista; None se a célula não é só de referências."""
    toks = [t.strip() for t in celula.split(",") if t.strip()]
    return toks if toks and all(REF_TOKEN.match(t) for t in toks) else None


def _texto_e_refs(linha: str) -> tuple[str, list[str]]:
    m = REFS_FIM.search(linha)
    if m and (refs := _refs_de(m.group(1))):
        return linha[:m.start()].rstrip(), refs
    return linha.strip(), []


def _celulas(linha: str) -> list[str]:
    s = linha.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def numeros(texto: str) -> list[str]:
    """Números a conferir: tira marcação e números de artigo, parágrafo e inciso."""
    limpo = re.sub(r"[*`]", "", NUM_ARTIGO.sub(" ", texto))
    return [n.rstrip(".,") for n in NUMERO.findall(limpo)]


def confere(nums: list[str], texto_norma: str) -> list[str]:
    """Números que NÃO aparecem no texto da norma (vazio = confere)."""
    alvo = texto_norma.replace(" ", " ")
    return [n for n in dict.fromkeys(nums)
            if not re.search(rf"(?<![\d]){re.escape(n)}(?![\d])", alvo)]


def ler_markdown(texto: str) -> dict:
    """Markdown da folha -> estrutura (sem resolver referências)."""
    meta: dict[str, str] = {}
    linhas = texto.splitlines()
    i = 0
    if linhas and linhas[0].strip() == "---":
        i = 1
        while i < len(linhas) and linhas[i].strip() != "---":
            if ":" in linhas[i] and not linhas[i].lstrip().startswith("#"):
                k, v = linhas[i].split(":", 1)
                meta[k.strip()] = v.split(" #")[0].strip()
            i += 1
        i += 1
    secoes: list[dict] = []
    cartao: dict | None = None

    def garantir_cartao() -> dict:
        nonlocal cartao
        if not secoes:
            secoes.append({"titulo": "", "id": "inicio", "cols": 3, "cartoes": []})
        if cartao is None:
            cartao = {"titulo": "", "classes": [], "blocos": []}
            secoes[-1]["cartoes"].append(cartao)
        return cartao

    while i < len(linhas):
        bruta = linhas[i]
        s = bruta.strip()
        i += 1
        if not s or s.startswith("<!--"):
            continue
        if s.startswith("## "):
            titulo, cls = _classes(s[3:])
            cols = next((int(c[5:]) for c in cls if re.fullmatch(r"cols-[1-4]", c)), 3)
            secoes.append({"titulo": titulo, "id": _slug(titulo), "cols": cols, "cartoes": []})
            cartao = None
        elif s.startswith("### "):
            titulo, cls = _classes(s[4:])
            if not secoes:
                secoes.append({"titulo": "", "id": "inicio", "cols": 3, "cartoes": []})
            cartao = {"titulo": titulo, "classes": cls, "blocos": []}
            secoes[-1]["cartoes"].append(cartao)
        elif s.startswith("|"):
            tabela = [s]
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                tabela.append(linhas[i].strip())
                i += 1
            cab = None
            if len(tabela) > 1 and re.fullmatch(r"\|?(\s*:?-{2,}:?\s*\|)+\s*:?-*:?\s*\|?", tabela[1]):
                cab = _celulas(tabela[0])
                tabela = tabela[2:]
            linhas_t = []
            for t in tabela:
                cel = _celulas(t)
                refs = _refs_de(cel[-1]) if len(cel) > 1 else None
                linhas_t.append({"celulas": cel[:-1] if refs else cel, "refs": refs or []})
            if cab and any(lt["refs"] for lt in linhas_t) and len(cab) > len(linhas_t[0]["celulas"]):
                cab = cab[:-1]  # a coluna de referências vira o chip do artigo
            garantir_cartao()["blocos"].append({"tipo": "tabela", "cabecalho": cab, "linhas": linhas_t})
        elif re.match(r"^[-*] ", s) or re.match(r"^\d+\. ", s):
            ordenada = bool(re.match(r"^\d+\. ", s))
            itens = []
            atual = s
            while True:
                txt, refs = _texto_e_refs(re.sub(r"^(?:[-*]|\d+\.) ", "", atual))
                itens.append({"texto": txt, "refs": refs})
                if i < len(linhas) and (re.match(r"^\s*[-*] ", linhas[i]) if not ordenada else re.match(r"^\s*\d+\. ", linhas[i])):
                    atual = linhas[i].strip()
                    i += 1
                else:
                    break
            garantir_cartao()["blocos"].append({"tipo": "passos" if ordenada else "lista", "itens": itens})
        elif s.startswith(">"):
            txt, refs = _texto_e_refs(s.lstrip("> ").strip())
            garantir_cartao()["blocos"].append({"tipo": "nota", "texto": txt, "refs": refs})
        elif s.startswith("@fluxo "):
            garantir_cartao()["blocos"].append({"tipo": "fluxo", "id": s.split(None, 1)[1].strip()})
        elif s.startswith("@perguntas "):
            garantir_cartao()["blocos"].append({"tipo": "perguntas", "tema": s.split(None, 1)[1].strip()})
        else:
            txt, refs = _texto_e_refs(s)
            garantir_cartao()["blocos"].append({"tipo": "texto", "texto": txt, "refs": refs})
    return {"meta": meta, "secoes": secoes}


class Folhas:
    """Lê as folhas e resolve as referências no índice (SQLite do Buscador)."""

    def __init__(self, db: sqlite3.Connection, pasta: Path = PASTA):
        self.db = db
        self.pasta = pasta

    def _ids(self, ref: str) -> list[str]:
        return [r[0] for r in self.db.execute(
            "SELECT id FROM trecho WHERE id = ? OR id LIKE ? ORDER BY rowid", (ref, f"{ref}-p%"))]

    def _resolver(self, refs: list[str], doc: str, cache: dict) -> list[dict]:
        saida = []
        for r in refs:
            completa = r if ":" in r else f"{doc}:{r}"
            if completa not in cache:
                ids = self._ids(completa)
                linhas = [dict(x) for x in self.db.execute(
                    f"SELECT id, doc, ref, titulo_doc, vigente, texto FROM trecho WHERE id IN ({','.join('?' * len(ids))}) "
                    "ORDER BY rowid", ids)] if ids else []
                cache[completa] = {
                    "ref": completa,
                    "rotulo": re.sub(r"\s*\(.*\)\s*$", "", linhas[0]["ref"]) if linhas else r,
                    "doc": linhas[0]["doc"] if linhas else completa.split(":")[0],
                    "titulo_doc": linhas[0]["titulo_doc"] if linhas else None,
                    "vigente": all(x["vigente"] for x in linhas) if linhas else None,
                    "ids": ids,
                    "_texto": "\n".join(x["texto"] for x in linhas),
                }
            saida.append(cache[completa])
        return saida

    def _verificar(self, item: dict, textos: list[str], cache: dict, doc: str, estat: dict, onde: str) -> None:
        refs = self._resolver(item.pop("refs", []), doc, cache)
        item["refs"] = [{k: v for k, v in r.items() if k != "_texto"} for r in refs]
        if not refs:
            item["estado"] = "sem-fonte"
            if any(numeros(t) for t in textos):  # número sem artigo é o que não pode
                estat["falhas"].append(f"{onde}: número sem artigo de origem")
            return
        faltando_ref = [r["ref"] for r in refs if not r["ids"]]
        nums = [n for t in textos for n in numeros(t)]
        faltam = confere(nums, "\n".join(r["_texto"] for r in refs))
        estat["linhas"] += 1
        if faltando_ref:
            item["estado"] = "sem-indice"
            estat["falhas"].append(f"{onde}: referência fora do índice {faltando_ref}")
        elif faltam:
            item["estado"] = "nao-confere"
            item["faltam"] = faltam
            estat["falhas"].append(f"{onde}: {', '.join(faltam)} não está em {', '.join(r['rotulo'] for r in refs)}")
        else:
            item["estado"] = "confere"
            estat["conferem"] += 1
        if any(r["vigente"] is False for r in refs):
            item["desatualizada"] = True

    def ler(self, slug: str) -> dict:
        caminho = self.pasta / f"{slug}.md"
        if not re.fullmatch(r"[a-z0-9-]+", slug) or not caminho.exists():
            raise KeyError(slug)
        bruto = ler_markdown(caminho.read_text(encoding="utf-8"))
        meta = bruto["meta"]
        doc = meta.get("doc", "ren1000")
        cache: dict = {}
        estat = {"linhas": 0, "conferem": 0, "falhas": []}
        for sec in bruto["secoes"]:
            for car in sec["cartoes"]:
                for bl in car["blocos"]:
                    onde = f"{sec['titulo']} › {car['titulo']}".strip(" ›")
                    if bl["tipo"] == "tabela":
                        for ln in bl["linhas"]:
                            self._verificar(ln, ln["celulas"], cache, doc, estat, f"{onde} › {ln['celulas'][0]}")
                    elif bl["tipo"] in ("lista", "passos"):
                        for it in bl["itens"]:
                            self._verificar(it, [it["texto"]], cache, doc, estat, f"{onde} › {it['texto'][:40]}")
                    elif bl["tipo"] in ("nota", "texto"):
                        self._verificar(bl, [bl["texto"]], cache, doc, estat, f"{onde} › {bl['texto'][:40]}")
        docs = {}
        for r in cache.values():
            if r["titulo_doc"]:
                docs.setdefault(r["doc"], {"doc": r["doc"], "titulo": r["titulo_doc"], "vigente": True})
                docs[r["doc"]]["vigente"] &= bool(r["vigente"])
        return {
            "slug": slug,
            "titulo": meta.get("titulo", slug),
            "intro": meta.get("intro", ""),
            "categoria": meta.get("categoria", ""),
            "aviso": meta.get("aviso"),
            "ordem": int(meta.get("ordem", 99)),
            "docs": list(docs.values()),
            "secoes": bruto["secoes"],
            "verificacao": estat,
        }

    def listar(self) -> list[dict]:
        folhas = []
        for c in sorted(self.pasta.glob("*.md")):
            f = self.ler(c.stem)
            folhas.append(f)
        return sorted(folhas, key=lambda f: (f["ordem"], f["titulo"]))


def main() -> int:
    from rag.retrieve import Buscador

    ap = argparse.ArgumentParser(description="Confere os números das folhas contra o texto da norma")
    ap.add_argument("--perfil", default="publico")
    args = ap.parse_args()
    folhas = Folhas(Buscador(args.perfil).db).listar()
    erro = False
    for f in folhas:
        v = f["verificacao"]
        print(f"{f['slug']}: {v['conferem']}/{v['linhas']} linhas conferem")
        for falha in v["falhas"]:
            erro = True
            print(f"  ✗ {falha}")
    return 1 if erro else 0


if __name__ == "__main__":
    sys.exit(main())
