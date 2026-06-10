"""
4 stories 9:16 del carrusel 'Cómo aprobar Derecho Tributario'.
Story 1 = hook. Story 2 = los 4 bloques. Story 3 = trampa típica.
Story 4 = CTA visual SIN keyword, tercio inferior limpio para sticker de ENLACE (no MANUAL).
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
OUTPUT_DIR = ROOT / "outputs/2026-05-21-stories-tributario"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1536"   # 9:16 vertical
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
    "Composición vertical con espacio amplio — TERCIO INFERIOR LIMPIO para que entren stickers de Instagram. "
    "Tipografía sans-serif Black ULTRA-BOLD, perfectamente legible en español sin erratas. "
    "Colores acento: marrón oscuro #3E2723, dorado #C9A227, rojo #C0392B, verde #2E7D32. "
    "Logo Derecho Virtual (última imagen — columna jónica) pequeño en esquina inferior derecha + handle blanco '@derechovirtualoficial'. "
    "Iconografía tributaria decorativa (calculadora, balanza, %, monedas, formulario IRPF). Sin watermarks."
)


SLIDES = {
    # ===== STORY 1 — HOOK BRUTAL =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 1 vertical 9:16. Fondo crema-pergamino con halos dorados intensos desde el centro, partículas doradas, "
            "BALANZA dorada gigante al fondo con glow, calculadora vintage difuminada, formulario IRPF flotando con halo, monedas apiladas con brillo, "
            "columnas jónicas a los lados, tomos de LIRPF flotando. SIN PERSONAJES. "

            "Centro del slide, tipografía gigante en varias líneas centradas: "
            "Línea 1 (pequeño marrón): '¿ESTUDIAS DERECHO?' "
            "Línea 2 (GIGANTE marrón ultra-bold mayúsculas con sombra): 'APRUEBA' "
            "Línea 3 (GIGANTE dorado #C9A227 ultra-bold relieve oro): 'TRIBUTARIO' "
            "Línea 4 (mediano marrón ENTRE COMILLAS, estilo manuscrito sutil): '\"sin tener ni puta idea de números\"' "

            "Debajo, bloque dorado redondeado con texto navy: '✅ Los 4 BLOQUES que CAEN siempre'. "
            "Sin texto en el tercio inferior — ahí va sticker en IG."
            + ESTILO
        ),
    },
    # ===== STORY 2 — LOS 4 BLOQUES =====
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 2 vertical 9:16. Fondo crema-pergamino. "
            "Arriba: banner VERDE redondeado grande con texto blanco bold mayúsculas centrado: '✅ LO QUE SÍ CAE'. "
            "Debajo, subtítulo marrón: '4 BLOQUES = 60% del examen'. "

            "Centro: tarjeta pergamino con sombra y borde dorado, mostrando LISTA vertical numerada perfectamente legible, "
            "cada item con badge dorado circular grande con número, texto marrón oscuro a la derecha: "
            "1️⃣ Renta General vs Ahorro (Art. 45-46 LIRPF) "
            "2️⃣ Cuota Líquida — el cálculo paso a paso "
            "3️⃣ Ganancias NO justificadas (Art. 39 LIRPF) "
            "4️⃣ Rentas en Especie (Art. 43 LIRPF) "

            "Cada item con icono pequeño temático a su lado: tabla, calculadora, lupa, casa+coche. "
            "Decoración lateral: balanza dorada al fondo difuminada, sello rojo 'CLAVE'. "
            "Tercio inferior limpio para stickers."
            + ESTILO
        ),
    },
    # ===== STORY 3 — TRAMPA TÍPICA =====
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 3 vertical 9:16. Fondo crema-pergamino. "
            "Arriba: banner ROJO redondeado grande con texto blanco bold mayúsculas centrado: '⚠️ TRAMPA TÍPICA'. "
            "Debajo, subtítulo marrón bold: 'Cuota Íntegra ≠ Cuota Líquida'. "

            "Centro: tarjeta pergamino con sombra y borde dorado, dividida en 2 sub-bloques verticales: "

            "(A) Sub-bloque header rojo 'CUOTA ÍNTEGRA': "
            "'Resultado de aplicar la escala progresiva (estatal + autonómica) a la base liquidable.' "
            "Icono: ❌ "

            "(B) Sub-bloque header verde 'CUOTA LÍQUIDA': "
            "'YA tiene aplicada la deducción del MÍNIMO personal y familiar (Art. 57-60 LIRPF).' "
            "Icono: ✅ "

            "Debajo, bloque dorado pequeño con texto navy bold: "
            "'💡 Si el caso te pide CUOTA LÍQUIDA y te paras en la íntegra → mal.' "

            "Decoración: calculadora dorada al fondo difuminada, %, sellos. "
            "Tercio inferior limpio."
            + ESTILO
        ),
    },
    # ===== STORY 4 — CTA VISUAL SIN KEYWORD =====
    # Hueco abajo limpio para sticker de ENLACE
    4: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 4 vertical 9:16 CTA visual SIN KEYWORD. Fondo crema-pergamino con halos dorados RADIANTES INTENSOS desde el centro, "
            "partículas doradas brillantes, rayos de luz cinematográficos. "

            "Centro superior (50% superior del slide): MANUAL gigante físico 3D estilo packaging premium flotante con título visible 'MANUAL DE DERECHO TRIBUTARIO — DERECHO VIRTUAL', "
            "el libro emite glow dorado intenso, sombra suave. "

            "Encima del manual, banner dorado redondeado con texto navy bold MAYÚSCULAS: 'TODO EN 3 HORAS'. "

            "Debajo del manual, jerarquía vertical de texto centrado: "
            "(1) Mediano marrón oscuro bold: 'El MANUAL completo' "
            "(2) Pequeño marrón: 'Con tablas, esquemas y casos resueltos' "
            "(3) GIGANTE marrón ultra-bold mayúsculas: 'TOCA EL ENLACE 👇' "
            "(4) FLECHA gigante dorada apuntando hacia ABAJO (símbolo ↓ enorme con halo brillante), sugiriendo el sticker de enlace de Instagram que Carlos pegará al publicar. "

            "TERCIO INFERIOR DEL SLIDE COMPLETAMENTE LIMPIO — sin texto, sin elementos visuales, solo el gradient/fondo, para que Carlos pegue el sticker de ENLACE encima desde la app móvil de Instagram. "

            "Esquina inferior derecha pequeñísimo: logo Derecho Virtual (imagen adjunta) y '@derechovirtualoficial'. "

            "PROHIBIDO incluir las palabras 'MANUAL en comentarios', 'comenta', 'comentarios', 'palabra clave', 'CONFERENCIA'. NO es un CTA de keyword, es un CTA de sticker de enlace."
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
