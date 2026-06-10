"""
Stories Instagram 9:16 del carrusel "Claude in Word" — 15 historias.
Story 1 = ABRO DEBATE 4 cajas. Stories 2-14 = recompose vertical. Story 15 = CTA enlace grupo WhatsApp IA Para Abogados.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
ORIG = ROOT / "outputs/2026-05-09-claude-word"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-09-stories-claude-word"

GEN_URL = "https://api.openai.com/v1/images/generations"
EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1536"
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


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}", "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE}", "-F", f"quality={QUALITY}", "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "350"])
    out = _curl_run(args)
    data = json.loads(out.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {data['error']}")
    return data["data"][0]["b64_json"]


REGLAS = (
    " REGLAS: texto siempre en español sin erratas; si aparece persona = Carlos Rivero según referencia (cara IDÉNTICA, apellido Rivero NO Ramírez) — NUNCA otra persona; despacho de abogados español al fondo en bokeh suave (libros jurídicos, balanza dorada, lámpara); calidad cinematográfica premium estilo Forbes; máxima riqueza visual exagerada; sin watermarks."
)


def recompose(slide_id: int) -> str:
    return (
        f"Toma la imagen adjunta (slide cuadrado del carrusel original sobre 'Claude in Word — nueva integración') "
        f"y RECOMPÓNLA en formato historia de Instagram VERTICAL 9:16 (1024x1536). "
        f"Mantén EXACTAMENTE EL MISMO CONTENIDO: textos literales en español, elementos visuales (mockups de Word, logos Claude/Word, capturas, partículas doradas), estilo, colores, calidad. "
        f"Solo cambia la COMPOSICIÓN: redistribuye verticalmente — texto principal arriba, elementos visuales en el centro, deja el TERCIO INFERIOR limpio para stickers de Instagram. "
        f"Calidad cinematográfica idéntica al original." + REGLAS
    )


SLIDES = {
    # Story 1 — ABRO DEBATE
    1: {
        "refs": [],
        "prompt": (
            "Historia de Instagram VERTICAL 9:16 (1024x1536). Escena cinematográfica fotorrealista premium estilo Forbes. "
            "Fondo navy oscuro #0A1628 con gradient dramático y vignette potente, partículas doradas finas, halo cálido naranja al fondo evocando Claude, siluetas sutiles de documentos de Word volando al fondo. Despacho de abogados en bokeh. "
            "SIN PERSONAS HUMANAS. "

            "En la PARTE SUPERIOR de la story, badge horizontal rojo redondeado grande con texto blanco bold mayúsculas: 'ABRO DEBATE'. "

            "Debajo, en tipografía sans-serif Black ultra-bold blanca centrada GIGANTE en varias líneas, texto literal: "
            "'¿QUÉ TE PARECE LO MÁS POTENTE DE CLAUDE EN WORD?' "
            "(la palabra 'CLAUDE' en color naranja Claude #D97757 y 'WORD' en azul Word #2B579A). "

            "En el CENTRO-INFERIOR, una cuadrícula 2x2 de 4 CAJAS RECTANGULARES estilo encuesta de Instagram, "
            "todas con borde dorado fino redondeado, fondo semi-transparente blanco al 10%, claramente VACÍAS por dentro. "
            "Cada caja con un número grande dorado en la esquina superior izquierda: '1', '2', '3', '4'. "
            "Las cajas están vacías para que se rellenen con stickers en Instagram. "

            "Abajo del todo, pequeño en blanco centrado: '@derechovirtual1'." + REGLAS
        ),
    },
    2:  {"refs": [ORIG / "slide-02.png"], "prompt": recompose(2)},
    3:  {"refs": [ORIG / "slide-03.png"], "prompt": recompose(3)},
    4:  {"refs": [ORIG / "slide-04.png"], "prompt": recompose(4)},
    5:  {"refs": [ORIG / "slide-05.png"], "prompt": recompose(5)},
    6:  {"refs": [ORIG / "slide-06.png"], "prompt": recompose(6)},
    7:  {"refs": [ORIG / "slide-07.png"], "prompt": recompose(7)},
    8:  {"refs": [ORIG / "slide-08.png"], "prompt": recompose(8)},
    9:  {"refs": [ORIG / "slide-09.png"], "prompt": recompose(9)},
    10: {"refs": [ORIG / "slide-10.png"], "prompt": recompose(10)},
    11: {"refs": [ORIG / "slide-11.png"], "prompt": recompose(11)},
    12: {"refs": [ORIG / "slide-12.png"], "prompt": recompose(12)},
    13: {"refs": [ORIG / "slide-13.png"], "prompt": recompose(13)},
    14: {"refs": [ORIG / "slide-14.png"], "prompt": recompose(14)},
    # Story 15 — CTA ENLACE GRUPO WHATSAPP
    15: {
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Historia de Instagram VERTICAL 9:16 (1024x1536) CTA evento. "
            "Fondo gradient verde WhatsApp #075E54 a #128C7E con halos dorados radiantes, partículas doradas finas y rayos de luz que evocan una invitación premium a un grupo exclusivo. "

            "Carlos Rivero (primera imagen adjunta — hombre joven moreno traje azul navy, cara IDÉNTICA a la referencia, apellido Rivero) "
            "RECORTADO del fondo e integrado en la composición vertical en la PARTE SUPERIOR-IZQUIERDA, expresión confiada e invitadora con ligera sonrisa, "
            "una mano apuntando claramente hacia ABAJO (gesto de 'mira el enlace de abajo'). "

            "A la derecha y debajo de Carlos, jerarquía vertical de texto perfectamente legible en español, centrada en el tercio medio-alto de la story: "
            "(1) Pequeño en blanco arriba: '¿Quieres dominar la IA en tu despacho?'. "
            "(2) GIGANTE en blanco bold mayúsculas en varias líneas: 'ÚNETE A NUESTRO / GRUPO DE WHATSAPP'. "
            "(3) Mediano en dorado #E8B85E mayúsculas bold: 'IA PARA ABOGADOS'. "
            "(4) Línea separadora dorada fina horizontal. "
            "(5) Pequeño en blanco: 'Contenido exclusivo · Casos reales · Comunidad activa'. "
            "(6) GIGANTE en blanco bold mayúsculas: 'TOCA EL ENLACE'. "
            "(7) FLECHA gigante dorada apuntando claramente HACIA ABAJO (símbolo ↓ enorme con halo), sugiriendo el sticker de enlace de WhatsApp que Carlos pegará en Instagram debajo. "

            "Dejar el TERCIO INFERIOR de la story relativamente limpio para que entre el sticker de enlace de WhatsApp encima — sin texto crítico ahí, solo el gradient y partículas. "

            "En la esquina inferior, integrar pequeño el logo de Derecho Virtual (segunda imagen adjunta) y el handle blanco '@derechovirtual1'. "

            "PROHIBIDO incluir 'CONFERENCIA' ni 'comenta' ni 'comentarios'." + REGLAS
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
