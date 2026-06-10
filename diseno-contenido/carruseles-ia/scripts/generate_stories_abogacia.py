"""
4 stories del carrusel Abogacía (lunes 25/05). Cada story conectada con la anterior.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
UNED_LOGO = ROOT / "assets/uned_logo.png"
DV_MOCKUP = ROOT / "assets/dv_abogacia_mockup.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-25-stories-abogacia"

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
    " ESTILO: Story Instagram VERTICAL 9:16. Fondo crema-pergamino #F5EBD8 con textura papel envejecido premium tipo oficial, "
    "halos dorados suaves, partículas doradas finas, vignette marrón. "
    "Composición vertical con TERCIO INFERIOR LIMPIO para stickers de Instagram. "
    "Tipografía sans-serif Black ULTRA-BOLD, ultra-legible en español sin erratas. "
    "Colores acento: marrón oscuro #3E2723, dorado #C9A227, rojo #C0392B, verde #2E7D32, azul oficial #1B3D7A. "
    "Logo Derecho Virtual pequeño esquina inferior derecha + handle '@derechovirtualoficial'. Sin watermarks."
)


SLIDES = {
    # STORY 1 — HOOK FECHA
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 1 vertical 9:16. Fondo crema-pergamino oficial con halos dorados intensos, balanza dorada gigante difuminada al fondo, "
            "ESCUDO de España estilizado al fondo difuminado, columnas jónicas a los lados, sello lacrado rojo. SIN PERSONAJES. "

            "Banner superior azul oficial #1B3D7A con texto blanco bold pequeño: 'OFICIAL · MINISTERIO DE JUSTICIA'. "

            "Centro tipografía gigante centrada: "
            "Línea 1 (pequeño marrón): 'OPOSITOR DE LA' "
            "Línea 2 (GIGANTE marrón ultra-bold mayúsculas con sombra): 'ABOGACÍA' "
            "Línea 3 (banner dorado redondeado): '⚖️ 2 DE JULIO 2026' "
            "Línea 4 (mediano marrón bold): 'Online · 9:00h · UNED' "

            "Debajo bloque rojo pequeño: '⏰ 38 días para el examen'. "
            "Más abajo bloque dorado pequeño: '👇 Mira esta historia hasta el final'. "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 2 — FECHAS CLAVE
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 2 vertical 9:16. Fondo crema-pergamino. SIN PERSONAJES. "
            "Banner superior marrón pequeño: 'Conectando con la story anterior...'. "
            "Título grande marrón centrado bold: '📅 LAS 5 FECHAS QUE NO PUEDES OLVIDAR'. "

            "Centro: timeline vertical con 5 bloques pergamino con borde dorado: "
            "🔑 '25 jun - 1 jul: solicitud código acceso' "
            "🧪 '26 jun: examen demo oficial' "
            "🎯 '29-30 jun: mock libre (familiarízate)' "
            "⚖️ (banner rojo GIGANTE): '2 JULIO 2026 — EXAMEN REAL' "
            "📥 '3 jul: descarga examen + certificado' "

            "Debajo bloque dorado pequeño con texto navy bold: '👉 Sigue 👇' "
            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 3 — TIPS RESUMEN
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 3 vertical 9:16. Fondo crema-pergamino con halos dorados. SIN PERSONAJES. "
            "Banner superior marrón: '¿Cómo APRUEBO?'. "
            "Título grande marrón centrado bold mayúsculas: '🔥 3 TIPS QUE TE SALVAN'. "

            "Centro: 3 tarjetas pergamino verticales con borde dorado, cada una con número grande y texto: "

            "1️⃣ Banner rojo: 'NO empolles el vademécum' "
            "Texto pequeño marrón: 'El 80% del examen sale del 20% del temario. Foco: Deontología (15-20%) + Procesal + Asistencia jurídica gratuita.' "

            "2️⃣ Banner verde: 'TESTS, TESTS, TESTS' "
            "Texto pequeño marrón: 'Mínimo 1.500-2.000 preguntas antes del 2 julio. Los exámenes 2018-2025 son ORO.' "

            "3️⃣ Banner dorado: 'Solo lo que CAE' "
            "Texto pequeño marrón: 'Últimas 2 semanas = simulacros + repaso de fallos. CERO temario nuevo.' "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 4 — CTA enlace
    4: {
        "refs": [DV_MOCKUP, DV_LOGO],
        "prompt": (
            "STORY 4 vertical 9:16 CTA visual SIN KEYWORD. Fondo crema-pergamino con halos dorados RADIANTES INTENSOS, "
            "partículas doradas brillantes, rayos de luz cinematográficos. "

            "Centro superior: mockup de la PRIMERA imagen adjunta (formación DV Examen Abogacía con libros y pantallas) integrado con marco dorado, glow dorado intenso, sombras suaves. "

            "Encima del mockup, banner ROJO redondeado con texto blanco bold MAYÚSCULAS: '⏰ EXAMEN: 2 JULIO 2026'. "

            "Debajo del mockup, jerarquía vertical de texto centrado: "
            "(1) Mediano marrón oscuro bold: 'FORMACIÓN COMPLETA' "
            "(2) Pequeño marrón: '+3.000 tests · Esquemas · Simulacros · Tutorías' "
            "(3) GIGANTE marrón ultra-bold mayúsculas: 'TOCA EL ENLACE 👇' "
            "(4) FLECHA gigante dorada hacia ABAJO con halo brillante. "

            "TERCIO INFERIOR COMPLETAMENTE LIMPIO para sticker de enlace. "

            "Esquina inferior derecha pequeñísimo: logo Derecho Virtual + '@derechovirtualoficial'. "

            "PROHIBIDO 'comenta', 'comentarios', 'palabra clave'. Es CTA sticker enlace."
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
