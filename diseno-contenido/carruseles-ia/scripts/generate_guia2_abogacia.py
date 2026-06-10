"""
Carrusel DV PROMO GUÍA 2 Abogacía (deontología/LAJG). 10 slides: Lexi + 5 pizarras + CTA GUÍA.
Datos reales de PROMO ABOGACÍA GENERAL 2. NUNCA palabra 'opositor'.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
LEXI_DIR = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/lexi")
LEXI_FRONTAL = LEXI_DIR / "lexi_pose_frontal.png"
LEXI_ESTUDIA = LEXI_DIR / "lexi_pose_estudia.png"
LEXI_IDEA   = LEXI_DIR / "lexi_pose_idea.png"
LEXI_SALUDA = LEXI_DIR / "lexi_pose_saluda.png"
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")

OUTPUT_DIR = ROOT / "outputs/2026-05-29-guia2-abogacia"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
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


ESTILO_BASE = (
    " ESTILO CANÓNICO Derecho Virtual: fondo crema-pergamino #F5EBD8 con textura papel envejecido y sombras suaves. "
    "Infografía educativa estructurada en bloques densos. "
    "El búho LEXI (primera imagen adjunta — cartoon premium estilo Pixar, plumas marrones doradas, ojos grandes, lentes redondas, pluma de oca) RECORTADO e integrado. "
    "Tipografía sans-serif limpia ultra-legible en español sin erratas. "
    "Acentos: marrón oscuro #3E2723 títulos, dorado #C9A227, rojo #C0392B alertas, verde #2E7D32 confirmaciones, azul oficial #1B3D7A. "
    "Bloques borde redondeado, sombra suave. Iconografía jurídica (balanza, columna jónica, libros, mazo, sello). "
    "Logo Derecho Virtual (última imagen adjunta) pequeño esquina inferior derecha + '@derechovirtualoficial'. "
    "PROHIBIDA la palabra 'opositor' u 'oposición' (son ABOGADOS). Sin watermarks. Premium editorial."
)


SLIDES = {
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA institucional para Instagram cuadrado. SIN PERSONAJES. "
            "Fondo crema-pergamino oficial con textura RICA, halos dorados radiantes, partículas doradas, vignette, rayos cinematográficos. "
            "Decoración: escudo de España estilizado dorado difuminado, balanza de justicia dorada gigante, columnas jónicas, sello lacrado rojo, tomos del Código Deontológico flotando, calendario con '2 JUL' marcado. "

            "Banner superior dorado pequeño con texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (mediano marrón): 'EXAMEN DE ABOGACÍA' "
            "Línea 2 (GIGANTE marrón oscuro #3E2723 con relieve y glow dorado): '5 PUNTOS CLAVE' "
            "Línea 3 (mediano dorado #C9A227 bold): 'que decidirán tu APTO el próximo 2 de julio' "

            "Esquina superior izquierda: badge dorado circular con texto navy 'GUÍA 2'. "
            "Esquina inferior derecha: logo Derecho Virtual + '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    2: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 2 cómic. Fondo crema-pergamino. Lexi (búho jurista) a la IZQUIERDA con expresión seria y didáctica, gesto de señalar con la pluma. "
            "A la DERECHA, tarjeta pergamino con borde dorado y texto marrón oscuro grande: "
            "'Si suspendes el examen de Abogacía, NO es por estudiar poco. Es por no tener ni idea de lo que te van a PREGUNTAR.' "

            "Debajo, bloque dorado redondeado con texto navy bold: "
            "'Por eso hoy te traigo 5 preguntas que han caído en los últimos años… y que te van a volver a preguntar.' "

            "Pequeño abajo: 'Léelas y guarda el post 👇'. "
            "Decoración: balanza al fondo, libros EGAE/LAJG. "
            + ESTILO_BASE
        ),
    },
    # PILAR 1 — Reintegro costas mejor fortuna
    3: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 3 — PUNTO 1. Fondo crema-pergamino. Badge circular dorado GIGANTE '1'. "
            "Título marrón: 'REINTEGRO DE COSTAS POR MEJOR FORTUNA'. Sub-título dorado: 'Art. 36.3 LAJG'. "

            "Pizarra blanca borde dorado, 3 sub-bloques: "
            "(A) Header verde '⚖️ QUÉ DICE': 'El beneficiario de justicia gratuita condenado en costas DEBE pagarlas si viene a MEJOR FORTUNA dentro de los 3 AÑOS siguientes a la terminación del proceso.' "
            "(B) Header morado '🔴 CAYÓ EN 2021 y 2024': 'La justicia gratuita NO es un regalo definitivo: es una exención CONDICIONADA temporalmente.' "
            "(C) Header rojo '⚠️ LA TRAMPA': 'Son EXACTAMENTE 3 años. A los 3 años y 1 día, ya no paga. Se presume mejor fortuna si los ingresos superan el DOBLE del IPREM.' "

            "Lexi pequeño esquina inferior izquierda con monedas. "
            + ESTILO_BASE
        ),
    },
    # PILAR 2 — Designación provisional urgencia
    4: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 4 — PUNTO 2. Fondo crema-pergamino. Badge circular dorado GIGANTE '2'. "
            "Título marrón: 'DESIGNACIÓN PROVISIONAL POR URGENCIA'. Sub-título dorado: 'Art. 21 LAJG'. "

            "Pizarra blanca borde dorado, 3 sub-bloques: "
            "(A) Header verde '⚖️ QUÉ DICE': 'Si por la urgencia del caso es preciso asegurar de forma INMEDIATA el derecho de defensa, el órgano judicial requiere a los Colegios el nombramiento PROVISIONAL de abogado y procurador.' "
            "(B) Header morado '🔴 CAYÓ EN 2025 (2ª convocatoria)': 'Los plazos procesales son perentorios y no esperan a la burocracia administrativa.' "
            "(C) Header dorado '💡 CLAVE': 'Protección INMEDIATA del derecho de defensa, antes de tramitar el expediente completo de justicia gratuita.' "

            "Lexi pequeño con reloj de urgencia. "
            + ESTILO_BASE
        ),
    },
    # PILAR 3 — Excusa de la defensa
    5: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 5 — PUNTO 3. Fondo crema-pergamino. Badge circular dorado GIGANTE '3'. "
            "Título marrón: 'EXCUSA DE LA DEFENSA DE OFICIO'. Sub-título dorado: 'Art. 31 LAJG'. "

            "Pizarra blanca borde dorado, 3 sub-bloques: "
            "(A) Header verde '⚖️ QUÉ DICE': 'SÓLO en el orden PENAL pueden los abogados designados de oficio EXCUSARSE de la defensa. Debe concurrir un motivo personal y justo, apreciado por los Decanos.' "
            "(B) Header morado '🔴 CAYÓ EN 2021 y 2022': 'En el resto de órdenes (civil, laboral…) NO cabe excusarse libremente.' "
            "(C) Header rojo '⚠️ LA TRAMPA': 'La clave es ORDEN PENAL + motivo justo + decisión del Decano. Fuera del penal, el abogado de oficio NO puede negarse a la defensa.' "

            "Lexi pequeño con toga. "
            + ESTILO_BASE
        ),
    },
    # PILAR 4 — Contenido material AJG (art 6.3)
    6: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 6 — PUNTO 4. Fondo crema-pergamino. Badge circular dorado GIGANTE '4'. "
            "Título marrón: 'CONTENIDO DEL DERECHO A JUSTICIA GRATUITA'. Sub-título dorado: 'Art. 6 LAJG'. "

            "Pizarra blanca borde dorado, 3 sub-bloques: "
            "(A) Header verde '⚖️ QUÉ INCLUYE': 'Defensa y representación gratuitas por abogado y procurador, asistencia pericial gratuita, copias y testimonios gratuitos, reducción del 80% en aranceles notariales y registrales.' "
            "(B) Header morado '🔴 CAYÓ VARIAS CONVOCATORIAS': 'Pregunta clásica sobre QUÉ cubre exactamente el derecho.' "
            "(C) Header dorado '💡 CLAVE': 'No solo es abogado de oficio: incluye peritos, copias, y reducciones arancelarias. Memoriza el catálogo completo.' "

            "Lexi pequeño con lista/checklist. "
            + ESTILO_BASE
        ),
    },
    # PILAR 5 — Costas en allanamiento (art 395 LEC)
    7: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 7 — PUNTO 5. Fondo crema-pergamino. Badge circular dorado GIGANTE '5'. "
            "Título marrón: 'COSTAS EN EL ALLANAMIENTO'. Sub-título dorado: 'Art. 395 LEC'. "

            "Pizarra blanca borde dorado, 3 sub-bloques: "
            "(A) Header verde '⚖️ QUÉ DICE': 'Si el demandado se ALLANA a la demanda ANTES de contestarla, NO procede imposición de costas, salvo que el tribunal aprecie MALA FE.' "
            "(B) Header morado '🔴 PREGUNTA RECURRENTE': 'Se presume mala fe si antes de la demanda hubo requerimiento fehaciente y justificado, o se inició procedimiento de mediación o se dirigió solicitud de conciliación.' "
            "(C) Header rojo '⚠️ LA TRAMPA': 'Allanamiento ANTES de contestar = sin costas. Allanamiento DESPUÉS o con mala fe = SÍ costas.' "

            "Lexi pequeño con mazo. "
            + ESTILO_BASE
        ),
    },
    # 8 — recap hay más
    8: {
        "refs": [LEXI_ESTUDIA, DV_LOGO],
        "prompt": (
            "SLIDE 8 — Hay más. Fondo crema-pergamino con halos dorados intensos. "
            "Lexi a la IZQUIERDA sosteniendo una guía/libro grueso con halo dorado brillante, expresión cómplice. "
            "A la DERECHA, banner dorado GIGANTE con texto navy bold mayúsculas: '⚠️ PERO HAY MÁS'. "
            "Debajo, tarjeta pergamino con borde dorado y texto marrón oscuro: "
            "'Estas son solo 5 preguntas. Pero en la guía completa te cuento TODAS las que van a caer el 2 de julio: deontología, justicia gratuita, honorarios, venia, secreto profesional, publicidad y más.' "
            "Bloque dorado pequeño con texto navy bold: 'Todo explicado con artículos y preguntas reales 2021-2025.' "
            "Decoración: pila de fichas numeradas, partículas. "
            + ESTILO_BASE
        ),
    },
    # 9 — la guía
    9: {
        "refs": [LEXI_IDEA, DV_LOGO],
        "prompt": (
            "SLIDE 9 — La guía. Fondo crema-pergamino con halos dorados. Lexi a la izquierda con bombilla y libro abierto con glow dorado. "
            "A la derecha, lista vertical con checks verdes y texto marrón bold: "
            "✅ Artículos clave EGAE, CDAE y LAJG "
            "✅ Preguntas REALES de exámenes 2021-2025 "
            "✅ Análisis pedagógico + trampas habituales "
            "✅ Preguntas simulacro inéditas "
            "Debajo, banner dorado con texto navy bold: 'Es 100% GRATIS.' "
            "Decoración: medalla, sello GRATIS, partículas. "
            + ESTILO_BASE
        ),
    },
    # 10 — CTA GUÍA
    10: {
        "refs": [LEXI_SALUDA, DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA. Fondo crema-pergamino con halos dorados RADIANTES MUY INTENSOS, partículas doradas. "
            "Lexi a la IZQUIERDA con sonrisa amable señalando claramente HACIA ABAJO (a los comentarios). "
            "A la DERECHA, jerarquía de texto: "
            "(1) Pequeño marrón: '¿Quieres TODAS las preguntas que caen el 2 de julio?' "
            "(2) Mediano marrón bold mayúsculas: 'COMENTA LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'GUÍA' "
            "(4) Mediano marrón: 'en los comentarios y te paso la guía detallada con todo.' "
            "FLECHA dorada GIGANTE hacia abajo desde el bloque GUÍA con halo brillante. "
            "Esquina inferior derecha: logo Derecho Virtual + '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--slide-id", type=int, required=True)
    args = p.parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / f"slide-{args.slide_id:02d}.png"
    cfg = SLIDES[args.slide_id]
    key = api_key()
    print(f"[slide {args.slide_id}] prompt={len(cfg['prompt'])} chars, refs={len(cfg['refs'])}")
    b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
