"""
Carrusel DV PROMO GUÍA Abogacía — especialidad LABORAL.
10 slides: portada MORADA + Lexi + 5 pizarras (pilares laborales) + CTA GUÍA.
Datos reales del PDF PROMO ABOGACÍA LABORAL. NUNCA palabra 'opositor' (regla Carlos).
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

OUTPUT_DIR = ROOT / "outputs/2026-05-28-guia-laboral"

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


# Estilo interior: crema-pergamino con acentos MORADOS (especialidad laboral)
ESTILO_BASE = (
    " ESTILO CANÓNICO Derecho Virtual: "
    "fondo crema-pergamino #F5EBD8 con textura sutil de papel envejecido y sombras suaves. "
    "Layout de infografía educativa estructurada en bloques densos. "
    "El búho LEXI (primera imagen adjunta — cartoon premium estilo Pixar/Disney, plumas marrones doradas, ojos grandes, lentes redondas) "
    "RECORTADO e integrado en la composición. "
    "Tipografía sans-serif limpia, ultra-legible, en español sin erratas. "
    "Colores de acento de la ESPECIALIDAD LABORAL: MORADO/PÚRPURA #7B1FA2 para títulos y banners principales, "
    "marrón oscuro #3E2723 para texto, dorado #C9A227 para detalles, rojo #C0392B para alertas, verde #2E7D32 para confirmaciones. "
    "Bloques con borde redondeado morado, sombra suave. "
    "Iconografía LABORAL como decoración (casco de obra, balanza, contrato de trabajo, engranajes, reloj, símbolo de sindicato). "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño esquina inferior derecha + handle '@derechovirtualoficial'. "
    "NUNCA texto en otro idioma. PROHIBIDA la palabra 'opositor' u 'oposición' (son ABOGADOS, no opositores). Sin watermarks. Premium editorial."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA MORADA =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA para Instagram cuadrado. SIN PERSONAJES. "
            "FONDO MORADO/PÚRPURA intenso #6A1B9A a #4A148C con gradients ricos, halos morados y dorados radiantes desde el centro, "
            "partículas doradas brillantes, vignette potente, rayos de luz cinematográficos. Textura premium. "

            "Elementos decorativos laborales dorados al fondo difuminado: balanza de la justicia, casco de obra, contrato de trabajo, engranajes, columnas jónicas. "

            "Banner superior dorado pequeño con texto morado bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada, texto BLANCO con glow: "
            "Línea 1 (mediano blanco): 'GUÍA · EXAMEN DE ABOGACÍA' "
            "Línea 2 (GIGANTE blanco con relieve y glow dorado): 'PARTE LABORAL' "
            "Línea 3 (mediano dorado #FFD700 bold): 'Lo que te van a preguntar el 2 de julio' "
            "Línea 4 (banner blanco redondeado con texto morado bold): '🔥 Estas 5 preguntas decidieron el APTO el año pasado' "

            "Esquina superior izquierda: badge dorado circular con texto morado 'LABORAL'. "
            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) + '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 2 — LEXI: EL PROBLEMA =====
    2: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 2 cómic narrativo. Fondo crema-pergamino con halos morados suaves. "
            "Lexi a la IZQUIERDA con expresión relajada-confiada al principio que se torna preocupada, con un casco de obra pequeño de decoración al lado y un contrato laboral. "

            "A la DERECHA, banner MORADO #7B1FA2 con texto blanco bold: '⚠️ EL ERROR DE CONFIARSE'. "

            "Debajo, tarjeta pergamino con borde morado y texto marrón oscuro: "
            "'La mayoría de futuros abogados eligen la especialidad de LABORAL porque dicen que es la más fácil. Y se confían.' "

            "Bloque morado claro pequeño: 'Resultado: llegan a la semana antes del examen del 2 de julio… y no saben ni qué tienen que estudiar.' "

            "Decoración: reloj corriendo, papeles, casco de obra. NUNCA la palabra opositor. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 3 — LEXI: LA SOLUCIÓN =====
    3: {
        "refs": [LEXI_IDEA, DV_LOGO],
        "prompt": (
            "SLIDE 3 cómic narrativo. Fondo crema-pergamino con halos dorados-morados intensos. "
            "Lexi a la IZQUIERDA con cara de idea brillante, dedo en alto, bombilla amarilla flotante con glow. "

            "A la DERECHA, banner verde con texto blanco bold: '✅ LA SOLUCIÓN'. "

            "Debajo, tarjeta pergamino con borde morado y texto marrón oscuro: "
            "'Hemos analizado los exámenes de Laboral de los últimos años (2021-2025) y hemos hecho una GUÍA con lo que MÁS se repite.' "

            "Bloque MORADO redondeado GIGANTE debajo con texto blanco bold mayúsculas: "
            "'5 PILARES que CAEN sí o sí' "

            "Pequeño debajo: 'Te los enseño ahora — gratis. Lee y guarda el post.' "

            "Decoración: gráfico de barras ascendente, libros ET y LRJS, partículas. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 4 — PILAR 1: CADUCIDAD DESPIDO =====
    4: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 4 — PILAR 1. Fondo crema-pergamino. "
            "Badge circular MORADO GIGANTE arriba izquierda con número '1' blanco. "
            "Título grande marrón oscuro: 'PLAZO DE CADUCIDAD POR DESPIDO'. "
            "Sub-título morado bold: 'Art. 59.3 ET · Art. 103 LRJS'. "

            "Centro: pizarra blanca con sombra y borde morado, 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE': "
            "'La acción contra el despido CADUCA a los 20 DÍAS HÁBILES siguientes al despido. No cuentan sábados, domingos ni festivos.' "

            "(B) Header morado '🔴 CAYÓ EN 2022, 2023 y 2024': "
            "'La papeleta de conciliación SUSPENDE el plazo.' "

            "(C) Header rojo '⚠️ LA TRAMPA': "
            "'Es CADUCIDAD, no prescripción (no se interrumpe, se suspende). No confundir con el plazo de 1 AÑO para reclamar cantidad.' "

            "Lexi pequeño esquina inferior izquierda con reloj en la garra. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 5 — PILAR 2: MODIFICACIÓN SUSTANCIAL =====
    5: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 5 — PILAR 2. Fondo crema-pergamino. "
            "Badge circular MORADO GIGANTE con número '2'. "
            "Título grande marrón oscuro: 'MODIFICACIÓN SUSTANCIAL DE CONDICIONES'. "
            "Sub-título morado bold: 'Art. 41 ET'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE': "
            "'Si el trabajador resulta perjudicado, puede rescindir su contrato y percibir 20 DÍAS de salario por año de servicio, con un MÁXIMO de 9 MESES.' "

            "(B) Header morado '🔴 CAYÓ TODAS LAS CONVOCATORIAS (2021-2025)': "
            "'Indemnización: 20 días/año. Tope: 9 mensualidades.' "

            "(C) Header rojo '⚠️ LA TRAMPA': "
            "'No confundir con el TRASLADO ni con el despido objetivo (esos también son 20 días/año pero con tope distinto).' "

            "Lexi pequeño con contrato y balanza. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 6 — PILAR 3: SALARIO EN ESPECIE =====
    6: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 6 — PILAR 3. Fondo crema-pergamino. "
            "Badge circular MORADO GIGANTE con número '3'. "
            "Título grande marrón oscuro: 'SALARIO EN ESPECIE'. "
            "Sub-título morado bold: 'Art. 26.1 ET'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE': "
            "'El salario en especie NO puede superar el 30% de las percepciones salariales del trabajador, ni minorar la cuantía íntegra en dinero del SMI.' "

            "(B) Header morado '🔴 CAYÓ EN 2021, 2022 y 2023': "
            "'El trabajador siempre debe recibir dinero líquido suficiente.' "

            "(C) Header dorado '💡 EJEMPLO': "
            "'Cobras 2.000€. Coche + casa de empresa NO pueden valer más de 600€ (el 30%). Si valen 1.000€, es ilegal.' "

            "Lexi pequeño con monedas y una casa pequeña. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 7 — PILAR 4: RECARGO DE PRESTACIONES =====
    7: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 7 — PILAR 4. Fondo crema-pergamino. "
            "Badge circular MORADO GIGANTE con número '4'. "
            "Título grande marrón oscuro: 'RECARGO DE PRESTACIONES'. "
            "Sub-título morado bold: 'Art. 164 LGSS · Falta de medidas de seguridad'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE': "
            "'Las prestaciones por accidente de trabajo se aumentan de un 30% a un 50% cuando la lesión se produce por incumplimiento de medidas de seguridad.' "

            "(B) Header morado '🔴 CAYÓ TODAS LAS CONVOCATORIAS (2021-2025)': "
            "'Recargo del 30% al 50% sobre TODAS las prestaciones.' "

            "(C) Header rojo '⚠️ CRÍTICO': "
            "'Este recargo NO se puede ASEGURAR. Lo paga el empresario de su bolsillo, obligatoriamente (responsabilidad directa). Ningún seguro lo cubre.' "

            "Lexi pequeño con casco de obra y señal de peligro. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 8 — PILAR 5: COMPETENCIA TERRITORIAL =====
    8: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 8 — PILAR 5. Fondo crema-pergamino. "
            "Badge circular MORADO GIGANTE con número '5'. "
            "Título grande marrón oscuro: 'COMPETENCIA TERRITORIAL'. "
            "Sub-título morado bold: 'Art. 10 LRJS · Elección del trabajador'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE': "
            "'La competencia territorial corresponde al juzgado del LUGAR DE PRESTACIÓN de servicios O al del DOMICILIO DEL DEMANDADO, a ELECCIÓN del demandante (el trabajador).' "

            "(B) Header morado '🔴 CAYÓ EN 2021, 2022, 2023 y 2024': "
            "'El trabajador ELIGE el juzgado. No tiene que ir a la sede social de la empresa.' "

            "(C) Header dorado '💡 EJEMPLO': "
            "'Empresa de Barcelona, trabajador presta servicios en Sevilla. Puede demandar en Sevilla (donde trabaja) o en Barcelona (sede). Elige él.' "

            "Lexi pequeño con mapa de España y un mazo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 9 — HAY 9 MÁS =====
    9: {
        "refs": [LEXI_ESTUDIA, DV_LOGO],
        "prompt": (
            "SLIDE 9 — Hay más. Fondo crema-pergamino con halos morados-dorados intensos. "
            "Lexi a la IZQUIERDA sosteniendo una guía/libro grueso con halo dorado brillante, expresión cómplice. "

            "A la DERECHA, banner MORADO #7B1FA2 GIGANTE con texto blanco bold mayúsculas: '⚠️ PERO ATENCIÓN'. "

            "Debajo, tarjeta pergamino con borde morado y texto marrón oscuro grande: "
            "'Estos son solo 5 de los pilares. Pero hay OTROS 9 TEMAS MÁS que también te van a preguntar el 2 de julio: "
            "FOGASA y sus topes, monitorio laboral (novedad 2025), representación unitaria, prescripción de cantidad, indemnización por despido improcedente…' "

            "Bloque dorado pequeño con texto morado bold: 'Te los explicamos TODOS en la guía completa.' "

            "Decoración: pila de fichas/temas con números, partículas doradas. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 10 — CTA GUÍA =====
    10: {
        "refs": [LEXI_SALUDA, DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA FINAL. Fondo MORADO/PÚRPURA #6A1B9A a #4A148C con halos dorados RADIANTES MUY INTENSOS, partículas doradas brillantes, vignette. "
            "Lexi a la IZQUIERDA con sonrisa amable señalando claramente HACIA ABAJO (zona de comentarios), gesto invitador. "

            "A la DERECHA, jerarquía vertical de texto BLANCO con glow: "
            "(1) Pequeño blanco arriba: '¿Quieres los 14 temas completos de LABORAL que caen el 2 de julio?' "
            "(2) Mediano blanco bold mayúsculas: 'COMENTA LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto morado bold ULTRA-GRANDE: 'GUÍA' "
            "(4) Mediano blanco: 'en los comentarios y te damos TODA la información de la guía detallada.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque GUÍA con halo brillante. "

            "Esquina inferior derecha: logo Derecho Virtual + handle '@derechovirtualoficial'. "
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
