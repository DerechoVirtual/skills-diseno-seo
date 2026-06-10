"""
4 stories 9:16 del carrusel Promo Guía 1 Abogacía. Cada story conecta con la anterior.
Story 4 = CTA GUÍA con hueco abajo para sticker enlace.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
LEXI_DIR = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/lexi")
LEXI_FRONTAL = LEXI_DIR / "lexi_pose_frontal.png"
LEXI_IDEA = LEXI_DIR / "lexi_pose_idea.png"
LEXI_SALUDA = LEXI_DIR / "lexi_pose_saluda.png"
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
GUIA_P1 = ROOT / "assets/guia_abogacia_p1.png"
OUTPUT_DIR = ROOT / "outputs/2026-05-22-stories-promo-guia1"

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
    "halos dorados suaves, partículas doradas finas, vignette marrón. "
    "Composición vertical con TERCIO INFERIOR LIMPIO para stickers de Instagram. "
    "Tipografía sans-serif Black ULTRA-BOLD, ultra-legible en español sin erratas. "
    "Colores acento: marrón oscuro #3E2723, dorado #C9A227, rojo #C0392B, verde #2E7D32. "
    "Logo Derecho Virtual pequeño esquina inferior derecha + handle '@derechovirtualoficial'. Sin watermarks."
)


SLIDES = {
    # STORY 1 — HOOK SPOILER
    1: {
        "refs": [LEXI_IDEA, DV_LOGO],
        "prompt": (
            "STORY 1 vertical 9:16. Fondo crema-pergamino con halos dorados intensos, balanza dorada gigante difuminada al fondo, "
            "columnas jónicas, sello rojo lacrado. Lexi (búho jurista — primera imagen adjunta) central, dedo arriba, sonrisa cómplice, bombilla amarilla flotante. "

            "Banner superior pequeño dorado con texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "

            "Centro tipografía gigante centrada (debajo de Lexi): "
            "Línea 1 (pequeño marrón): 'EXAMEN ACCESO ABOGACÍA 2/07' "
            "Línea 2 (GIGANTE marrón ultra-bold mayúsculas): 'SPOILER' "
            "Línea 3 (banner rojo pequeño con texto blanco bold): 'Las preguntas se REPITEN' "
            "Línea 4 (mediano marrón): '5 artículos que CAEN sí o sí 👇' "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 2 — LOS 5 TEMAS
    2: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "STORY 2 vertical 9:16. Fondo crema-pergamino. Banner superior marrón pequeño: 'Conectando con la story anterior...'. "
            "Lexi a la derecha pequeño con cara seria señalando los items. "

            "Título grande marrón centrado bold: '🎯 LOS 5 QUE CAEN'. "

            "Centro: tarjeta pergamino con borde dorado, lista numerada con badges dorados circulares: "
            "1️⃣ Abogado contrario como TESTIGO (Art. 59.2.E EGAE) — cayó 2024 "
            "2️⃣ CONFIDENCIALIDAD entre abogados (Art. 23 EGAE) — cayó 2022 y 2025 "
            "3️⃣ Conflicto de INTERESES (Art. 51 EGAE) — cayó 2023 y 2025 "
            "4️⃣ PUBLICIDAD: víctimas + promesas (Arts. 20.2.C y D) — cayó 2022 y 2025 "
            "5️⃣ INSOSTENIBILIDAD de pretensión (Art. 32 LAJG) — cayó 3 VECES SEGUIDAS "

            "Debajo bloque dorado pequeño con texto navy bold: '👇 Sigue 👇' "
            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 3 — LA GUÍA POR DENTRO (mockup)
    3: {
        "refs": [GUIA_P1, DV_LOGO],
        "prompt": (
            "STORY 3 vertical 9:16. Fondo crema-pergamino con halos dorados. SIN PERSONAJES. "
            "Banner superior marrón: 'Así es la guía por dentro:'. "

            "Centro: mockup grande con marco dorado, sombra premium, mostrando la PRIMERA imagen adjunta (portada de la guía 'Examen de Abogacía PARTE GENERAL (I) Artículos Clave') — integrada y legible. "

            "Debajo del mockup, banner dorado con texto navy bold: "
            "'9 TEMAS · Artículos EGAE/CDAE/LAJG · Preguntas reales 2022-2025.' "

            "Más abajo lista con checks verdes pequeños: "
            "✅ Análisis pedagógico profundo "
            "✅ Trampas habituales del examen "
            "✅ Pregunta simulacro inédita "

            "Bloque rojo pequeño: '🎁 100% GRATIS'. "

            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # STORY 4 — CTA enlace (hueco abajo)
    4: {
        "refs": [LEXI_SALUDA, DV_LOGO],
        "prompt": (
            "STORY 4 vertical 9:16 CTA SIN keyword. Fondo crema-pergamino con halos dorados RADIANTES MUY INTENSOS, partículas doradas brillantes. "
            "Lexi (búho jurista — primera imagen adjunta) en la mitad superior, sonriente, gestionando con la garra hacia abajo. "

            "Encima de Lexi, banner ROJO pequeño con texto blanco bold mayúsculas: '⏰ EXAMEN: 2 JULIO 2026'. "

            "Debajo de Lexi, jerarquía vertical de texto centrado: "
            "(1) Mediano marrón oscuro bold: '🎁 GUÍA GRATIS' "
            "(2) Pequeño marrón: '9 temas · Artículos clave · Preguntas reales' "
            "(3) GIGANTE marrón ultra-bold mayúsculas: 'TOCA EL ENLACE 👇' "
            "(4) FLECHA gigante dorada apuntando hacia ABAJO con halo brillante. "

            "TERCIO INFERIOR COMPLETAMENTE LIMPIO para sticker de enlace. "

            "Esquina inferior derecha pequeñísimo: logo Derecho Virtual + '@derechovirtualoficial'. "

            "PROHIBIDO 'comenta', 'comentarios', 'palabra clave', 'GUÍA en comentarios'. Es CTA sticker enlace."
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
