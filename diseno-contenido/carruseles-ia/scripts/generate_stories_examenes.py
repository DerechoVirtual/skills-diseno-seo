"""
4 stories 9:16 del carrusel 'Exámenes de derecho' (viernes 22/05).
Cada story conectada con la anterior. Story 4 = CTA enlace con hueco abajo.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
OUTPUT_DIR = ROOT / "outputs/2026-05-22-stories-examenes"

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
    "Composición vertical con espacio amplio — TERCIO INFERIOR LIMPIO para stickers de Instagram. "
    "Tipografía sans-serif Black ULTRA-BOLD, perfectamente legible en español sin erratas. "
    "Colores acento: marrón oscuro #3E2723, dorado #C9A227, rojo #C0392B, verde #2E7D32. "
    "Logo Derecho Virtual (última imagen — columna jónica) pequeño en esquina inferior derecha + handle '@derechovirtualoficial'. "
    "Iconografía universitaria de derecho (libros, balanza, mazo, columna, calculadora). Sin watermarks."
)


SLIDES = {
    # ===== STORY 1 — HOOK URGENCIA =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 1 vertical 9:16. Fondo crema-pergamino con halos ROJOS y dorados intensos desde el centro, partículas, "
            "PILA GIGANTE de tomos jurídicos al fondo difuminada (Mercantil, Laboral, Tributario, Civil, Penal apilados), "
            "RELOJ rojo en una esquina marcando casi medianoche, calendario con fechas en rojo. SIN PERSONAJES. "

            "Centro del slide, tipografía gigante en varias líneas centradas: "
            "Línea 1 (mediano rojo intenso): 'EXÁMENES DE DERECHO' "
            "Línea 2 (pequeño marrón): 'La semana más dura del año:' "
            "Línea 3 (GIGANTE marrón ultra-bold mayúsculas con sombra dramática): '¿CÓMO SOBREVIVES?' "

            "Debajo, bloque rojo redondeado con texto blanco bold: '🔥 Mercantil · Laboral · Tributario · Civil...'. "
            "Más abajo bloque dorado pequeño: '👉 Mira esta historia hasta el final'. "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # ===== STORY 2 — EL ATAJO REVELADO (continúa story 1) =====
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 2 vertical 9:16. Fondo crema-pergamino con halos dorados suaves. SIN PERSONAJES. "
            "Arriba: banner pequeño marrón con texto blanco: 'Conectando con la story anterior...'. "

            "Centro: tarjeta pergamino con sombra y borde dorado mostrando un comparativo visual: "

            "Columna izquierda con header rojo '❌ LO QUE HACE LA MAYORÍA': "
            "'Empolla 500 páginas de manuales propios, llega al examen con todo a medias, suspende.' "

            "Columna derecha con header verde '✅ EL ATAJO': "
            "'Estudia solo lo que CAE en el examen — explicado con tablas, esquemas y casos resueltos.' "

            "Debajo, bloque dorado redondeado con texto navy bold centrado: "
            "'Y se hace en 3 HORAS por asignatura.' "

            "Más abajo, texto pequeño marrón: 'Sigue 👇' "

            "Decoración: 2 libros pequeños comparados (uno gordo despeinado, otro limpio con marca dorada). "
            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # ===== STORY 3 — ASIGNATURAS + PRECIO (continúa story 2) =====
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 3 vertical 9:16. Fondo crema-pergamino. SIN PERSONAJES. "
            "Arriba: banner pequeño marrón con texto blanco: '¿Qué asignaturas?'. "

            "Centro: GRID 2x6 vertical de tarjetas pergamino pequeñas con borde dorado, cada una con icono y nombre: "
            "📚 Civil   ⚖️ Penal "
            "📊 Tributario   💼 Mercantil "
            "👷 Laboral   🏛️ Constitucional "
            "📋 Administrativo   📜 Procesal "
            "🌍 Internacional   🏠 Reales "
            "📑 Contratos   🎓 Teoría "

            "Debajo del grid, banner DORADO GIGANTE con texto navy ultra-bold: "
            "'DESDE MENOS DE 10 €' "

            "Más abajo texto pequeño marrón: 'por todo el material de la asignatura.' "

            "Y debajo, bloque ROJO pequeño con texto blanco bold: "
            "'⏰ Solo hasta DOMINGO 24/05.' "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # ===== STORY 4 — CTA VISUAL SIN KEYWORD (hueco abajo) =====
    4: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 4 vertical 9:16 CTA visual SIN KEYWORD. Fondo crema-pergamino con halos dorados RADIANTES INTENSOS desde el centro, "
            "partículas doradas brillantes, rayos de luz cinematográficos. "

            "Centro superior (50% superior del slide): PILA de varios MANUALES 3D dorados flotantes formando un abanico (5-7 libros visibles con títulos: 'TRIBUTARIO', 'CIVIL', 'MERCANTIL', 'PENAL', 'LABORAL'), "
            "todos con logo Derecho Virtual dorado en lomo, glow dorado intenso, sombras suaves. "

            "Encima de los manuales, banner ROJO redondeado con texto blanco bold MAYÚSCULAS: '⏰ HASTA DOMINGO 24/05'. "

            "Debajo de los manuales, jerarquía vertical de texto centrado: "
            "(1) Mediano marrón oscuro bold: 'TODOS los manuales DV' "
            "(2) Pequeño marrón: 'Desde MENOS DE 10€. Solo lo que cae en el examen.' "
            "(3) GIGANTE marrón ultra-bold mayúsculas: 'TOCA EL ENLACE 👇' "
            "(4) FLECHA gigante dorada apuntando hacia ABAJO (símbolo ↓ enorme con halo brillante). "

            "TERCIO INFERIOR DEL SLIDE COMPLETAMENTE LIMPIO — sin texto, sin elementos, solo el gradient/fondo, para que Carlos pegue el sticker de ENLACE encima desde la app. "

            "Esquina inferior derecha pequeñísimo: logo Derecho Virtual + '@derechovirtualoficial'. "

            "PROHIBIDO incluir las palabras 'MANUAL en comentarios', 'comenta', 'comentarios', 'palabra clave'. NO es CTA keyword, es CTA sticker enlace."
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
