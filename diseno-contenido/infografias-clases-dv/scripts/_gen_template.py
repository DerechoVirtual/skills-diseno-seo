"""
Plantilla canónica del generador de infografías.
Copiar a la carpeta de output, rellenar PROMPTS y JOBS, ejecutar.

Uso:
1. cd <output_dir>
2. cp <skill>/scripts/_gen_template.py _gen.py
3. Editar _gen.py: rellenar los 3 prompts y la lista JOBS
4. python _gen.py

Genera N infografías en paralelo (max_workers=3) y al final maqueta el PDF con img2pdf.
"""
import os, sys, base64, requests, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

# ============ CONFIG ============
API_KEY = os.environ.get("OPENAI_API_KEY") or "sk-proj-..."  # leer de env o pegar aquí
ENDPOINT = "https://api.openai.com/v1/images/edits"
MODEL = "gpt-image-2"
SIZE = "1536x1024"        # 3:2 standard
QUALITY = "medium"        # NUNCA "high"
WORK = Path(__file__).parent

# Paths a las referencias (de la skill)
SKILL = Path(r"C:\Users\carlo\.claude\skills\infografias-clases-dv")
LOGO = SKILL / "assets" / "logo_dv.png"
LEXI_DIR = SKILL / "assets" / "lexi"
REF_ESTILO = SKILL / "assets" / "examples" / "inspiracion_original" / "pagina1_preambulo.png"

LEXI_POSES = {
    "saluda":   LEXI_DIR / "lexi_pose_saluda.png",
    "idea":     LEXI_DIR / "lexi_pose_idea.png",
    "estudia":  LEXI_DIR / "lexi_pose_estudia.png",
    "frontal":  LEXI_DIR / "lexi_pose_frontal.png",
}

# ============ PROMPTS ============
# Plantilla en references/prompt_template.md de la skill.
PROMPT_1 = """A landscape educational infographic in Spanish, 2:1 ratio, professional academic design.

CRITICAL TYPOGRAPHY RULE: ALL Spanish text MUST include correct accent marks and diacritics (tildes). Render with full accents: <PALABRAS>. ZERO spelling errors. ZERO missing diacritics.

BACKGROUND: Use a SOFT WARM BEIGE / CREAM background with subtle brown undertones (like aged parchment, around #EFE5D7 to #E8DCC4). Do NOT use pure white.

LAYOUT (3-column): TOP-LEFT number+title, LEFT COLUMN (RECUERDA + TEN CUIDADO), CENTER (illustration + Lexi), RIGHT COLUMN (MNEMOTÉCNICA).

LEXI THE OWL MASCOT (reference image #3): cartoon brown owl with round glasses and feather quill. <DESCRIBIR POSE Y DÓNDE COLOCARLA>. Same style as reference image #3.

BRANDING: Derecho Virtual logo (reference image #1) at bottom-right, small and clean.

CONTENT:
THEME COLOR: <HEX>
TOP-LEFT: <Color> circle with white "1", title "<TÍTULO>"
RECUERDA (N bullets): <bullets>
TEN CUIDADO (N bullets): <avisos>
CENTER ILLUSTRATION: <metáfora>. Caption: "<CAPTION>"
MNEMOTÉCNICA: <Color> ribbon "<PALABRA>" + breakdown + lightbulb hook "<frase>".
"""

PROMPT_2 = """..."""  # análogo
PROMPT_3 = """..."""  # análogo

# ============ JOBS ============
JOBS = [
    ("infografia_1_<topic>.png", PROMPT_1, "<label 1>", "saluda"),
    ("infografia_2_<topic>.png", PROMPT_2, "<label 2>", "idea"),
    ("infografia_3_<topic>.png", PROMPT_3, "<label 3>", "estudia"),
]

# ============ GENERATOR ============
def generate(filename, prompt, label, lexi_key, retries=3):
    out = WORK / filename
    lexi_path = LEXI_POSES[lexi_key]
    print(f"[{label}] Lanzando ({len(prompt)} chars) — pose Lexi: {lexi_key}")
    for attempt in range(1, retries + 1):
        try:
            with open(LOGO, "rb") as a, open(REF_ESTILO, "rb") as b, open(lexi_path, "rb") as c:
                files = [
                    ("image[]", ("logo_dv.png",    a.read(), "image/png")),
                    ("image[]", ("ref_estilo.png", b.read(), "image/png")),
                    ("image[]", ("lexi.png",       c.read(), "image/png")),
                ]
            r = requests.post(
                ENDPOINT,
                headers={"Authorization": f"Bearer {API_KEY}"},
                data={"model": MODEL, "prompt": prompt, "size": SIZE, "quality": QUALITY, "n": "1"},
                files=files,
                timeout=300,
            )
            if r.status_code != 200:
                print(f"[{label}] HTTP {r.status_code} attempt {attempt}: {r.text[:400]}")
                if attempt < retries:
                    time.sleep(5 * attempt); continue
                return False
            b64 = r.json()["data"][0]["b64_json"]
            out.write_bytes(base64.b64decode(b64))
            print(f"[{label}] OK -> {out.name} ({out.stat().st_size//1024} KB)")
            return True
        except Exception as e:
            print(f"[{label}] Exception attempt {attempt}: {e}")
            if attempt < retries:
                time.sleep(5 * attempt)
            else:
                return False
    return False

def assemble_pdf(png_filenames, output_pdf):
    """Combinar PNGs en PDF SIN PÉRDIDA usando img2pdf."""
    import img2pdf
    pngs = [str(WORK / p) for p in png_filenames]
    out = WORK / output_pdf
    with open(out, "wb") as f:
        f.write(img2pdf.convert(pngs))
    # Validación
    total_png = sum(Path(p).stat().st_size for p in pngs)
    total_pdf = out.stat().st_size
    ratio = total_pdf / total_png
    print(f"\nPDF: {output_pdf} ({total_pdf//1024} KB)")
    print(f"Validación calidad: ratio PDF/PNG = {ratio:.3f} (esperado >= 0.95)")
    if ratio < 0.95:
        print("⚠️  ALERTA: posible recompresión. Revisar.")
    else:
        print("✓ Sin pérdida de calidad.")

if __name__ == "__main__":
    print(f"Endpoint: {ENDPOINT}")
    print(f"Model: {MODEL}, size {SIZE}, quality {QUALITY}")
    print(f"Output: {WORK}\n")

    results = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(generate, f, p, l, lexi): l for f, p, l, lexi in JOBS}
        for fut in as_completed(futures):
            label = futures[fut]
            results[label] = fut.result()

    print("\n=== RESULTADOS ===")
    for label, ok in results.items():
        print(f"  {label}: {'OK' if ok else 'FAIL'}")

    if all(results.values()):
        # Maquetar PDF
        png_names = [j[0] for j in JOBS]
        pdf_name = "<Asignatura>_<Tema>_<Clase>_Infografias.pdf"
        assemble_pdf(png_names, pdf_name)
        sys.exit(0)
    else:
        print("\nFallaron generaciones. PDF no maquetado.")
        sys.exit(1)
