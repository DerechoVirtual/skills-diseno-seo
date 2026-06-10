"""
3 variaciones de la PORTADA del carrusel "¿Está la IA sustituyendo a los abogados?"
SIN CARLOS, máxima dramatismo, subtítulo 'TE CUENTO LA VERDAD'.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
OUTPUT_DIR = ROOT / "outputs/2026-05-07-sustituyendo-abogados"

GEN_URL = "https://api.openai.com/v1/images/generations"
SIZE = "1024x1024"
QUALITY = "low"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def _curl_run(args: list[str]) -> bytes:
    t0 = time.time()
    try:
        r = subprocess.run(args, capture_output=True, timeout=400)
    except subprocess.TimeoutExpired:
        sys.exit("ERROR: curl timeout 400s")
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok] {time.time()-t0:.1f}s")
    return r.stdout


def generate(prompt: str, key: str) -> str:
    payload = json.dumps({"model": MODEL, "prompt": prompt[:4000], "size": SIZE, "quality": QUALITY, "n": 1})
    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        f.write(payload); body_path = f.name
    try:
        out = _curl_run(["curl", "-s", "-X", "POST", GEN_URL,
                         "-H", f"Authorization: Bearer {key}",
                         "-H", "Content-Type: application/json",
                         "--data", f"@{body_path}", "--max-time", "300"])
    finally:
        os.unlink(body_path)
    data = json.loads(out.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /generations: {data['error']}")
    return data["data"][0]["b64_json"]


REGLAS = (
    " REGLAS: SIN PERSONAS HUMANAS — ni Carlos ni nadie. Texto siempre en español sin erratas. "
    "Despacho de abogados al fondo en bokeh suave (libros jurídicos, balanza, lámpara). "
    "Calidad fotográfica editorial cinematográfica premium estilo poster de película thriller, fondo navy con gradients ricos y vignette. "
    "MÁXIMA RIQUEZA VISUAL EXAGERADA y DRAMÁTICA. Sin watermarks."
)


# Bloque de texto compartido por las 3 variaciones
TEXTO_TITULO = (
    " Tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, varias líneas: "
    "'¿ESTÁ LA IA / SUSTITUYENDO / EL TRABAJO DE LOS / ABOGADOS?' "
    "(la palabra 'SUSTITUYENDO' destacada en color rojo brillante #DC2626 GIGANTE). "
    "Debajo del titular, en una franja roja redondeada con texto blanco bold mayúsculas, perfectamente legible: "
    "'TE CUENTO LA VERDAD'. "
    "Esquina inferior pequeño en blanco: '@derechovirtual1'. "
)


SLIDES = {
    # Variación A — Robot/IA reemplazando abogado humano
    "01a": {
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro #050E1F a #1A2845 con vignette potente, rayos rojos de alerta atravesando el aire, niebla densa, partículas de polvo y código binario flotando. "
            "Visual potente: a la izquierda, una silueta humana con TOGA NEGRA de abogado (sin rostro visible — solo silueta) DESINTEGRÁNDOSE en píxeles y partículas doradas que se desvanecen hacia la derecha. "
            "A la derecha, emergiendo de los píxeles, una FIGURA ROBÓTICA / CYBORG metálica con líneas luminosas azules, circuitos visibles, ojos LED brillantes, sosteniendo en una mano una balanza de la justicia y en la otra un mazo de juez. "
            "Atmósfera apocalíptica de reemplazo cinematográfico estilo Blade Runner. Halo rojo de alerta sobre la figura robótica. " + TEXTO_TITULO + REGLAS
        ),
    },
    # Variación B — Despacho vacío post-despidos
    "01b": {
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Visual potente: un DESPACHO DE ABOGADOS moderno y elegante en PENUMBRA, completamente VACÍO. "
            "Largos escritorios con monitores apagados, sillas ergonómicas vacías giradas en distintos ángulos, papeles legales dispersos por el suelo, una taza de café abandonada, archivadores con cajones abiertos. "
            "Luz tenue lateral entrando desde una ventana grande con persianas entreabiertas, proyectando sombras dramáticas alargadas en el suelo. Polvo en suspensión visible en los haces de luz. "
            "En primer plano una BALANZA DE LA JUSTICIA dorada CAÍDA en el suelo. Atmósfera de 'abandonado tras los despidos masivos'. Tonos azules grisáceos y dorados cálidos contrastando. Sin personas. " + TEXTO_TITULO + REGLAS
        ),
    },
    # Variación C — Balanza IA vs humanos
    "01c": {
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Visual potente: una BALANZA DE LA JUSTICIA GIGANTE metálica dorada en el centro de la composición, con dos platillos. "
            "En el platillo IZQUIERDO, varios iconos pequeños de figuras humanas con maletín y toga (representando abogados humanos), en color blanco/dorado tenue. "
            "En el platillo DERECHO, un MICROCHIP / CEREBRO IA brillando intensamente con líneas de circuitos azules y partículas digitales irradiando — pesa MUCHÍSIMO más que el lado humano, HUNDIENDO dramáticamente el platillo derecho hasta el suelo, mientras el platillo izquierdo se eleva inclinado. "
            "Iluminación cinematográfica con haces de luz dorada y rayos rojos de alerta atravesando el aire, niebla densa al fondo. Fondo navy oscuro dramático. " + TEXTO_TITULO + REGLAS
        ),
    },
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--variant", required=True, choices=["01a", "01b", "01c"])
    args = p.parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / f"slide-{args.variant}.png"
    cfg = SLIDES[args.variant]
    key = api_key()
    print(f"[variant {args.variant}] prompt={len(cfg['prompt'])} chars")
    b64 = generate(cfg["prompt"], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
