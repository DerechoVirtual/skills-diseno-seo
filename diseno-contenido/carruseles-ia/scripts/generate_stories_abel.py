"""
4 stories del carrusel Abel (sábado 23/05). Cada story conectada con la anterior.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
ABEL = ROOT / "assets/abel.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-23-stories-abel"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1536"
QUALITY = "medium"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}", "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE}", "-F", f"quality={QUALITY}", "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "400"])
    t0 = time.time()
    r = subprocess.run(args, capture_output=True, timeout=450)
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok {time.time()-t0:.1f}s]")
    data = json.loads(r.stdout.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {json.dumps(data['error'])[:600]}")
    return data["data"][0]["b64_json"]


ESTILO = (
    " ESTILO: Story Instagram VERTICAL 9:16. Fondo crema-pergamino #F5EBD8 con textura papel envejecido premium, "
    "halos dorados suaves, partículas doradas finas, vignette marrón en bordes. "
    "Composición vertical con TERCIO INFERIOR LIMPIO para stickers de Instagram. "
    "Tipografía sans-serif Black ULTRA-BOLD, perfectamente legible en español sin erratas. "
    "Colores acento: marrón oscuro #3E2723, dorado #C9A227, rojo #C0392B, verde #2E7D32. "
    "Logo Derecho Virtual pequeño esquina inferior derecha + handle '@derechovirtualoficial'. Sin watermarks."
)

ABEL_DESC = (
    " ABEL GENDE (primera imagen adjunta — chico joven 26 años, pelo castaño oscuro corto, traje azul marino oscuro, "
    "camisa azul claro, corbata burdeos/granate, expresión amable y profesional). "
    "Cara IDÉNTICA a la referencia. Estilo cinematográfico fotorrealista premium."
)


SLIDES = {
    # STORY 1 — HOOK ABEL
    1: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "STORY 1 vertical 9:16. Fondo crema-pergamino con halos dorados intensos, partículas. "
            "Abel central (cintura para arriba) ligeramente sonriente, mirando hacia adelante con expresión amable. "

            "Encima de Abel, banner pequeño dorado con texto navy bold: 'HISTORIA REAL'. "

            "Debajo de Abel, jerarquía de texto centrado: "
            "(1) Pequeño marrón: 'Soy Abel Gende y' "
            "(2) GIGANTE marrón oscuro ultra-bold mayúsculas: 'APROBÉ 7 DE 8' "
            "(3) Mediano dorado: 'asignaturas estudiando' "
            "(4) Mediano marrón bold: 'la SEMANA de antes' "

            "Más abajo, bloque dorado pequeño: '👇 Mira hasta el final.' "

            "Decoración alrededor: diploma enrollado, medalla dorada, libros con sello 'APROBADO'. "
            "Tercio inferior limpio."
            + ABEL_DESC + ESTILO
        ),
    },
    # STORY 2 — LA TÉCNICA
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 2 vertical 9:16. Fondo crema-pergamino. SIN PERSONAJES. "
            "Arriba: banner pequeño marrón con texto blanco: 'Conectando con la anterior...'. "

            "Centro: tarjeta pergamino con borde dorado mostrando comparación visual: "

            "Columna izquierda header rojo '❌ MAYORÍA': "
            "'Empolla Tema 1 → Tema 6. Llega al examen con 14 temas SIN tocar.' "

            "Columna derecha header verde '✅ MI TÉCNICA': "
            "'Estudio SOLO los 4 temas que SÉ que caen. Apruebo.' "

            "Debajo, banner dorado redondeado con texto navy bold centrado: "
            "'PENAL: 4 temas de 25 → APROBADO.' "

            "Más abajo texto pequeño marrón: 'Sigue 👇' "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 3 — MANUAL + PRECIO
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 3 vertical 9:16. Fondo crema-pergamino con halos dorados. SIN PERSONAJES. "
            "Arriba: banner marrón con texto blanco bold: '¿Cómo hago YO esto?'. "

            "Centro superior: PILA de 5-7 manuales 3D dorados en abanico con títulos 'PENAL', 'CIVIL', 'TRIBUTARIO', 'MERCANTIL', 'LABORAL', glow dorado intenso. "

            "Debajo, banner DORADO GIGANTE con texto navy ultra-bold: "
            "'9,90 € por asignatura' "

            "Comparativa pequeña debajo: "
            "'🍻 1 noche fiesta = 30-40€   |   📚 1 manual DV = 9,90€' "

            "Más abajo bloque ROJO pequeño: '⏰ Solo hasta DOMINGO 24/05'. "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 4 — CTA enlace (hueco abajo)
    4: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 4 vertical 9:16 CTA visual SIN KEYWORD. Fondo crema-pergamino con halos dorados RADIANTES INTENSOS, "
            "partículas doradas brillantes, rayos de luz cinematográficos. "

            "Centro superior: PILA de varios MANUALES 3D dorados flotantes formando abanico (5-7 libros visibles), "
            "glow dorado intenso, sombras suaves. "

            "Encima de los manuales, banner ROJO redondeado con texto blanco bold MAYÚSCULAS: '⏰ HASTA DOMINGO 24/05'. "

            "Debajo de los manuales, jerarquía vertical de texto centrado: "
            "(1) Mediano marrón oscuro bold: 'TODOS los manuales DV' "
            "(2) Pequeño marrón: 'Desde 9,90€. Solo lo que cae en el examen.' "
            "(3) GIGANTE marrón ultra-bold mayúsculas: 'TOCA EL ENLACE 👇' "
            "(4) FLECHA gigante dorada apuntando hacia ABAJO con halo brillante. "

            "TERCIO INFERIOR DEL SLIDE COMPLETAMENTE LIMPIO — para que Carlos pegue sticker de ENLACE desde la app. "

            "Esquina inferior derecha pequeñísimo: logo DV + '@derechovirtualoficial'. "

            "PROHIBIDO incluir 'MANUAL en comentarios', 'comenta', 'palabra clave'. NO es CTA keyword, es CTA sticker enlace."
            + ESTILO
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
    b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
