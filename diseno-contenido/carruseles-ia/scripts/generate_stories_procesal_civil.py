"""
4 stories 9:16 directas al grano del carrusel 'Cómo aprobar Procesal Civil'.
Mismo estilo pergamino + Lexi. NO se publican automáticamente — se guardan para revisión.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
LEXI_DIR = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/lexi")
LEXI_FRONTAL = LEXI_DIR / "lexi_pose_frontal.png"
LEXI_IDEA    = LEXI_DIR / "lexi_pose_idea.png"
LEXI_SALUDA  = LEXI_DIR / "lexi_pose_saluda.png"
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")

OUTPUT_DIR = ROOT / "outputs/2026-05-19-stories-procesal-civil"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1536"   # 9:16 (la skill habitualmente usa 1024x1536 que se aproxima 2:3 pero IG stories acepta)
QUALITY = "medium"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def _curl_run(args: list[str]) -> bytes:
    t0 = time.time()
    r = subprocess.run(args, capture_output=True, timeout=450)
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok {time.time()-t0:.1f}s]")
    return r.stdout


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}", "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE}", "-F", f"quality={QUALITY}", "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "400"])
    out = _curl_run(args)
    data = json.loads(out.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {json.dumps(data['error'])[:600]}")
    return data["data"][0]["b64_json"]


ESTILO = (
    " ESTILO: Story Instagram VERTICAL 9:16. Fondo crema-pergamino #F5EBD8 con textura papel envejecido premium, "
    "halos dorados suaves, partículas doradas finas, vignette marrón en bordes. "
    "Composición vertical con espacio amplio para que respire — dejar el TERCIO INFERIOR limpio para que entren stickers de Instagram. "
    "Tipografía sans-serif Black ULTRA-BOLD, perfectamente legible en español sin erratas. "
    "Colores acento: marrón oscuro #3E2723, dorado #C9A227, rojo #C0392B, verde #2E7D32. "
    "Logo Derecho Virtual (última imagen — columna jónica) pequeño en esquina inferior derecha + handle blanco '@derechovirtualoficial'. "
    "Iconografía jurídica decorativa (balanza, columnas, mazo, LEC) según contexto. Sin watermarks."
)


SLIDES = {
    # ====== STORY 1 — HOOK BRUTAL ======
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 1 vertical 9:16. Fondo crema-pergamino con halos dorados intensos desde el centro, partículas doradas, "
            "balanza de justicia dorada gigante al fondo con glow, columna jónica difuminada, tomos LEC flotando. "
            "SIN PERSONAJES. Centro del slide, tipografía gigante en varias líneas centradas: "
            "Línea 1 (pequeño marrón): '¿ESTUDIAS DERECHO?' "
            "Línea 2 (GIGANTE marrón ultra-bold mayúsculas con sombra): 'APRUEBA' "
            "Línea 3 (GIGANTE dorado #C9A227 ultra-bold relieve oro): 'PROCESAL CIVIL' "
            "Línea 4 (mediano marrón): 'estudiando solo la semana de antes' "
            "Debajo, bloque dorado redondeado con texto navy: '✅ El método de los 7 BLOQUES'. "
            "Sin texto en el tercio inferior — ahí va sticker en IG."
            + ESTILO
        ),
    },
    # ====== STORY 2 — LOS 7 BLOQUES NÚCLEO ======
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 2 vertical 9:16. Fondo crema-pergamino. "
            "Arriba: banner VERDE redondeado grande con texto blanco bold mayúsculas centrado: '✅ LO QUE SÍ CAE'. "
            "Debajo, subtítulo marrón: '7 BLOQUES = 80% del examen'. "
            "Centro: tarjeta pergamino con sombra y borde dorado, mostrando una LISTA vertical numerada perfectamente legible, "
            "cada item con badge dorado circular pequeño con número, texto marrón oscuro a la derecha: "
            "1️⃣ Competencia + Declinatoria (Arts. 52, 63 LEC) "
            "2️⃣ Ordinario vs Verbal (umbral 15.000 €) "
            "3️⃣ Alegaciones + MASC (LO 1/2025) "
            "4️⃣ La Prueba (documental, pericial 30 días) "
            "5️⃣ Recursos (apelación directa a AP) "
            "6️⃣ Ejecución + Cautelares (Art. 43 LEC) "
            "7️⃣ Procesos Especiales (Monitorio + 438 bis) "
            "Decoración: balanza dorada lateral, sello rojo 'CLAVE'. "
            "Tercio inferior limpio para stickers."
            + ESTILO
        ),
    },
    # ====== STORY 3 — LA PAJA ======
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 3 vertical 9:16. Fondo crema-pergamino. "
            "Arriba: banner ROJO redondeado grande con texto blanco bold mayúsculas centrado: '❌ PURA PAJA'. "
            "Debajo, subtítulo marrón: '5 bloques que NO darán puntos'. "
            "Centro: tarjeta pergamino con sombra y borde rojo, lista vertical con badge rojo circular y CRUZ X grande, texto marrón oscuro: "
            "❌ Teoría general del proceso "
            "❌ Cuestiones prejudiciales (excepto: penal SIEMPRE suspende) "
            "❌ Acumulación de procesos "
            "❌ Sucesión procesal "
            "❌ Modos anormales de terminación "
            "Decoración: papelera dorada con tomos cayendo, reloj de arena vacío, cruz roja translúcida al fondo. "
            "Abajo bloque dorado pequeño con texto navy bold: 'Te lo cuento todo en el post 👇'. "
            "Tercio inferior limpio para stickers."
            + ESTILO
        ),
    },
    # ====== STORY 4 — CTA MANUAL ======
    4: {
        "refs": [DV_LOGO],
        "prompt": (
            "STORY 4 vertical 9:16 CTA. Fondo crema-pergamino con halos dorados RADIANTES INTENSOS desde el centro, partículas doradas brillantes, "
            "rayos de luz cinematográficos. Centro de la composición: MANUAL gigante físico flotante 3D estilo packaging premium con título visible en la cubierta "
            "'MANUAL DE PROCESAL CIVIL — DERECHO VIRTUAL', el libro emite glow dorado intenso. "
            "Encima del manual, banner dorado redondeado grande con texto navy bold mayúsculas: 'TODO EN 3 HORAS'. "
            "Debajo del manual, jerarquía vertical de texto centrado: "
            "(1) Mediano marrón oscuro: '¿Quieres la vista previa GRATIS?' "
            "(2) Mediano marrón bold mayúsculas: 'COMENTA LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold mayúsculas: 'MANUAL' "
            "(4) Pequeño marrón: 'en el post de IG y te paso el acceso.' "
            "Flecha gigante dorada apuntando hacia ABAJO desde el bloque MANUAL hacia el espacio inferior del slide. "
            "Tercio inferior limpio."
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
