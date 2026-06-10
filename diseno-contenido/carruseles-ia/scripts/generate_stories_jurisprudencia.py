"""
Adaptación del carrusel "Cómo evitar que la IA se invente jurisprudencia" a HISTORIAS de Instagram 9:16.

Estrategia:
- Cada story toma como referencia el slide cuadrado original (outputs/2026-05-05-jurisprudencia/slide-NN.png)
  y se recompone vertical 9:16 con gpt-image-2 image-to-image.
- Slide 1 SE REHACE desde cero: pasa de portada a "ABRO DEBATE" con 4 cajas 2x2 para encuesta IG.
- Slides 2-10: misma idea, mismo contenido, recompuesto 9:16.
- Slide 11: en lugar de "Comenta CONFERENCIA", "TOCA EL ENLACE" con flecha hacia abajo (Carlos pega sticker link en IG).

Tamaño: 1088x1920 (9:16 múltiplo de 16). Si la API no lo acepta en /edits, fallback a 1024x1536.
"""
from __future__ import annotations
import argparse, base64, json, mimetypes, os, subprocess, sys, tempfile, time, uuid
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
ORIG = ROOT / "outputs/2026-05-05-jurisprudencia"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-06-stories-jurisprudencia"

GEN_URL = "https://api.openai.com/v1/images/generations"
EDIT_URL = "https://api.openai.com/v1/images/edits"

# Intentamos 1088x1920 primero; si falla, fallback a 1024x1536
SIZE_PRIMARY = "1024x1536"  # 2:3 vertical, nativo y seguro de gpt-image-2
QUALITY = "low"  # temporal: cola de medium saturada 2026-05-06
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k:
        sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def _curl_run(args: list[str]) -> bytes:
    """Ejecuta curl, devuelve stdout. Sale con error si falla."""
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
    """Sin referencias — /v1/images/generations vía curl."""
    payload = json.dumps({"model": MODEL, "prompt": prompt[:4000], "size": SIZE_PRIMARY,
                          "quality": QUALITY, "n": 1})
    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        f.write(payload)
        body_path = f.name
    try:
        out = _curl_run(["curl", "-s", "-X", "POST", GEN_URL,
                         "-H", f"Authorization: Bearer {key}",
                         "-H", "Content-Type: application/json",
                         "--data", f"@{body_path}",
                         "--max-time", "300"])
    finally:
        os.unlink(body_path)
    data = json.loads(out.decode("utf-8"))
    if "error" in data:
        sys.exit(f"ERROR /generations: {data['error']}")
    return data["data"][0]["b64_json"]


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    """Con referencias — /v1/images/edits multipart vía curl."""
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}",
            "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE_PRIMARY}",
            "-F", f"quality={QUALITY}",
            "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "350"])
    out = _curl_run(args)
    data = json.loads(out.decode("utf-8"))
    if "error" in data:
        sys.exit(f"ERROR /edits: {data['error']}")
    return data["data"][0]["b64_json"]


REGLAS = (
    " REGLAS DE ORO obligatorias: "
    "(1) Texto siempre en ESPAÑOL, prohibido inglés, sin erratas ortográficas. "
    "(2) Si aparece persona, debe ser Carlos Rivero según referencia (cara IDÉNTICA, traje azul navy). NUNCA otra persona. Si el slide no menciona a Carlos, NO incluir personas. Apellido: Rivero (jamás Ramírez). "
    "(3) Detalles sutiles de despacho de abogados español al fondo (estanterías con libros jurídicos en cuero, balanza de la justicia, lámpara cálida) en bokeh suave, nunca protagonistas. "
    "(4) Calidad fotográfica editorial premium estilo Forbes, fondo navy #0A1628 con gradients ricos, partículas finas, profundidad cinematográfica. "
    "(5) Sin watermarks añadidos, sin texto extra que no esté en estas instrucciones."
)


def recompose_prompt(slide_id: int) -> str:
    """Prompt para slides 2-10: recomposición 9:16 manteniendo contenido."""
    return (
        f"Toma la imagen adjunta (slide cuadrado del carrusel original sobre 'Cómo evitar que la IA se invente jurisprudencia') "
        f"y RECOMPÓNLA en formato historia de Instagram VERTICAL 9:16 (1024x1536). "
        f"Mantén EXACTAMENTE EL MISMO CONTENIDO: los mismos textos literales en español, los mismos elementos visuales "
        f"(Carlos si aparece, logos, capturas de pantalla, fondos), mismo estilo cinematográfico premium navy, mismos acentos dorados. "
        f"Solo cambia la COMPOSICIÓN: redistribuye verticalmente — texto principal arriba, elementos visuales en el centro, "
        f"y deja el TERCIO INFERIOR más limpio (sin texto importante) para que después se peguen stickers en Instagram. "
        f"Calidad cinematográfica idéntica al original." + REGLAS
    )


SLIDES = {
    # SLIDE 1 — REINVENTADO: ABRO DEBATE con 4 cajas
    1: {
        "refs": [],
        "prompt": (
            "Historia de Instagram VERTICAL 9:16 (1024x1536), escena cinematográfica fotorrealista premium estilo Forbes. "
            "Fondo navy oscuro #0A1628 con gradient dramático y vignette, partículas doradas finas, "
            "detalles de despacho de abogados español difuminados al fondo (estantería con libros jurídicos en cuero, "
            "balanza de la justicia metálica dorada, lámpara cálida) en bokeh suave. "
            "SIN PERSONAS HUMANAS en la imagen — ni Carlos ni nadie. "

            "En la PARTE SUPERIOR de la story, badge horizontal rojo redondeado grande con texto blanco bold mayúsculas: 'ABRO DEBATE'. "

            "Debajo, en tipografía sans-serif Black ultra-bold blanca centrada gigante en varias líneas, texto literal exacto: "
            "'¿LA IA SE INVENTA LA JURISPRUDENCIA?' "
            "(la palabra 'JURISPRUDENCIA' destacada en color dorado #E8B85E). "

            "En el CENTRO-INFERIOR, una cuadrícula 2x2 de 4 CAJAS RECTANGULARES estilo encuesta de Instagram, "
            "todas con borde dorado fino redondeado, fondo semi-transparente blanco al 10%, claramente VACÍAS por dentro. "
            "Cada caja con un número grande dorado destacado en la esquina superior izquierda: '1', '2', '3', '4'. "
            "Las cajas están deliberadamente vacías para que Carlos las rellene con stickers de texto en Instagram. "

            "Abajo del todo, pequeño en blanco centrado: '@derechovirtual1'. "
            "Texto siempre en español, sin errores ortográficos. Sin watermarks." + REGLAS
        ),
    },
    2:  {"refs": [ORIG / "slide-02.png"], "prompt": recompose_prompt(2)},
    3:  {"refs": [ORIG / "slide-03.png"], "prompt": recompose_prompt(3)},
    4:  {"refs": [ORIG / "slide-04.png", CARLOS], "prompt": recompose_prompt(4) + " Si aparece Carlos, usar la segunda imagen adjunta como referencia de su rostro."},
    5:  {"refs": [ORIG / "slide-05.png", CARLOS], "prompt": recompose_prompt(5) + " Si aparece Carlos, usar la segunda imagen adjunta como referencia."},
    6:  {"refs": [ORIG / "slide-06.png"], "prompt": recompose_prompt(6)},
    7:  {"refs": [ORIG / "slide-07.png"], "prompt": recompose_prompt(7)},
    8:  {"refs": [ORIG / "slide-08.png"], "prompt": recompose_prompt(8)},
    9:  {"refs": [ORIG / "slide-09.png"], "prompt": recompose_prompt(9)},
    10: {"refs": [ORIG / "slide-10.png"], "prompt": recompose_prompt(10)},
    # SLIDE 11 — CTA REINVENTADO con TOCA EL ENLACE
    11: {
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Historia de Instagram VERTICAL 9:16 (1024x1536) CTA evento. "
            "Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz que evocan un evento premium en directo. "
            "Detalles sutiles de despacho de abogados al fondo difuminados en bokeh. "

            "Carlos Rivero (primera imagen adjunta — hombre joven moreno con traje azul navy, cara y peinado IDÉNTICOS a la referencia) "
            "RECORTADO del fondo e integrado en la composición vertical, expresión confiada e invitadora, "
            "una mano apuntando claramente hacia ABAJO (gesto de 'mira el enlace de abajo'). "

            "Encima/al lado de Carlos, jerarquía vertical de texto perfectamente legible en español: "
            "(1) Pequeño en blanco arriba: '¿Quieres aprender a hacerlo?'. "
            "(2) GIGANTE en dorado #E8B85E mayúsculas: '12 DE MAYO'. "
            "(3) Mediano en blanco: '19:00 · CLASE GRATIS EN DIRECTO'. "
            "(4) Línea separadora dorada fina horizontal. "
            "(5) Mediano blanco bold mayúsculas: 'TOCA EL ENLACE'. "
            "(6) FLECHA gigante dorada apuntando claramente HACIA ABAJO (símbolo ↓ enorme), sugiriendo que abajo Carlos pegará un sticker de enlace en Instagram. "

            "En la esquina inferior, integrar pequeño el logo de Derecho Virtual (segunda imagen adjunta) y el handle blanco '@derechovirtual1'. "

            "PROHIBIDO incluir 'CONFERENCIA' ni 'comenta' ni 'comentarios' — eso ya no aplica. "
            "Texto siempre en español, sin errores. Sin watermarks." + REGLAS
        ),
    },
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--slide-id", type=int, required=True)
    args = p.parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / f"story-{args.slide_id:02d}.png"
    cfg = SLIDES[args.slide_id]
    key = api_key()
    print(f"[story {args.slide_id}] prompt={len(cfg['prompt'])} chars, refs={len(cfg['refs'])}")
    if cfg["refs"]:
        b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    else:
        b64 = generate(cfg["prompt"], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
