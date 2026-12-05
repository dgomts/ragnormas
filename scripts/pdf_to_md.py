"""Converte os PDFs de data/pdf/ em Markdown (data/md/), uma marca por página.

As marcas `<!-- pagina: N -->` permitem que o RAG cite a página de origem.
Uso: .venv/bin/python scripts/pdf_to_md.py
"""

import re
import sys
from pathlib import Path

import pymupdf4llm

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "data" / "pdf"
MD_DIR = ROOT / "data" / "md"

# Linhas que se repetem em toda página e só poluem o índice: dados pessoais,
# marca d'água da ABNT e cabeçalhos/rodapés de material de aula.
REMOVER = [
    re.compile(r"^.*CPF:.*$", re.MULTILINE),
    re.compile(r"^.*[\w.+-]+@[\w-]+\.[\w.]+.*$", re.MULTILINE),
    re.compile(r"^\s*#el[ée]tricaéopoder\s*$", re.MULTILINE | re.IGNORECASE),
    re.compile(r"^\s*(Proi|bida|a|repr|odu|ção|tota|l ou|parc|ial)\s*$", re.MULTILINE),
    re.compile(r"<!-- Start of picture text -->\s*Proibida a reprodução total ou parcial(<br>)?\s*<!-- End of picture text -->"),
    re.compile(r"^\s*<u>Glossário de termos técnicos</u>\s*$", re.MULTILINE),
    # Links da edição comentada: "<u>(comentário 5.3.3.2.G)comentário 5.3.3.2.G)</u>"
    re.compile(r"<u>\(comentário [^<]*</u>"),
    # Marca de classificação de cópia interna de empresa ("Uso Interno ...").
    re.compile(r"^\s*Uso Interno [A-Z]{2,10}\s*$", re.MULTILINE),
    # Cabeçalho e rodapé de página impressa pelo navegador: data e hora,
    # título da aba, endereço e contador "1/191".
    re.compile(r"^\s*\d{2}/\d{2}/\d{4}, \d{2}:\d{2}\s*$", re.MULTILINE),
    re.compile(r"^.* - Leis\.org\s*$", re.MULTILINE),
    re.compile(r"\d{2}/\d{2}/\d{4}, \d{2}:\d{2} [^\n]*? - Leis\.org "),
    re.compile(r"^\s*https?://\S+\s*$", re.MULTILINE),
    re.compile(r"^\s*\d+/\d+\s*$", re.MULTILINE),
]

# Artefatos de formatação: "§ ~~2~~<sup><u>o</u></sup>" vira "§ 2º".
SUBSTITUIR = [
    (re.compile(r"~~([^~\n]{1,3})~~"), r"\1"),
    (re.compile(r"<sup>(?:<u>)?o(?:</u>)?</sup>"), "º"),
    # Ligaduras "fi" e "fl" separadas: "edif i cações" vira "edificações".
    (re.compile(r"(?<=[^\W\d_])f ([il]) (?=[^\W\d_])"), r"f\1"),
]

# Fonte Symbol: o PDF grava os glifos na área de uso privado (U+F020 a U+F0FF,
# código = 0xF000 + posição na codificação Symbol). Sem esta tradução,
# "0,95TR ≤ TL ≤ 1,05TR" vira "0,95TRTL1,05TR". As peças de colchetes e
# parênteses grandes das fórmulas viram um único caractere ou somem.
SYMBOL = {
    0x28: "(", 0x29: ")", 0x2B: "+", 0x2D: "−", 0x3C: "<", 0x3D: "=", 0x3E: ">",
    0x44: "Δ", 0x46: "Φ", 0x57: "Ω", 0x5B: "[", 0x5D: "]",
    0x61: "α", 0x62: "β", 0x64: "δ", 0x66: "φ", 0x6D: "μ", 0x70: "π", 0x77: "ω",
    0xA3: "≤", 0xA5: "∞", 0xAE: "→", 0xB0: "°", 0xB1: "±", 0xB3: "≥", 0xB4: "×",
    0xB9: "≠", 0xBB: "≈", 0xD6: "√", 0xD7: "·", 0xE5: "Σ",
    0xE6: "(", 0xE7: "", 0xE8: "", 0xE9: "[", 0xEA: "", 0xEB: "",
    0xF6: ")", 0xF7: "", 0xF8: "", 0xF9: "]", 0xFA: "", 0xFB: "",
}
TRADUZ_SYMBOL = {0xF000 + k: v for k, v in SYMBOL.items()}
USO_PRIVADO = re.compile(r"[-]")


def limpar(texto: str) -> str:
    for padrao in REMOVER:
        texto = padrao.sub("", texto)
    for padrao, troca in SUBSTITUIR:
        texto = padrao.sub(troca, texto)
    texto = texto.translate(TRADUZ_SYMBOL)
    return re.sub(r"\n{3,}", "\n\n", texto).strip()


def converter(pdf: Path) -> Path:
    paginas = pymupdf4llm.to_markdown(str(pdf), page_chunks=True, show_progress=False)
    partes = [f"# {pdf.stem}\n\nFonte: {pdf.name}\n"]
    for i, pagina in enumerate(paginas, start=1):
        corpo = limpar(pagina["text"])
        if corpo:
            partes.append(f"<!-- pagina: {i} -->\n\n{corpo}\n")
    destino = MD_DIR / f"{pdf.stem}.md"
    destino.write_text("\n".join(partes), encoding="utf-8")
    return destino


def main() -> int:
    MD_DIR.mkdir(parents=True, exist_ok=True)
    pdfs = sorted(PDF_DIR.glob("*.pdf"))
    if not pdfs:
        print(f"Nenhum PDF em {PDF_DIR}", file=sys.stderr)
        return 1
    for pdf in pdfs:
        destino = converter(pdf)
        texto = destino.read_text(encoding="utf-8")
        print(f"{pdf.name} -> {destino.name} ({len(texto.split())} palavras)")
        if sobras := sorted({f"U+{ord(c):04X}" for c in USO_PRIVADO.findall(texto)}):
            print(f"  aviso: símbolos sem tradução, completar SYMBOL: {', '.join(sobras)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
