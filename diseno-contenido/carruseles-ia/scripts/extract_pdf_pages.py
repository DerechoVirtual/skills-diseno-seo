"""Extrae texto de páginas concretas de un PDF para análisis."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from pdfplumber import open as open_pdf

PDF = sys.argv[1]
PAGES = sys.argv[2] if len(sys.argv) > 2 else None  # "1-5" o "10,12,15"

if PAGES and "-" in PAGES:
    a, b = PAGES.split("-")
    page_idx = list(range(int(a) - 1, int(b)))
elif PAGES:
    page_idx = [int(p) - 1 for p in PAGES.split(",")]
else:
    page_idx = None

with open_pdf(PDF) as pdf:
    total = len(pdf.pages)
    print(f"[PDF] total páginas: {total}", file=sys.stderr)
    indices = page_idx if page_idx is not None else list(range(total))
    for i in indices:
        if 0 <= i < total:
            text = pdf.pages[i].extract_text() or ""
            print(f"\n========== PÁGINA {i+1} ==========")
            print(text)
