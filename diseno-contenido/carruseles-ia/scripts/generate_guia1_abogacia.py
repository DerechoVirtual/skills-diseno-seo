"""
Carrusel DV PROMO 1ª GUÍA del Examen de Acceso a la Abogacía.
10 slides con Lexi + 5 pizarras densas con preguntas REALES de exámenes 2022-2025.
Estilo crema-pergamino + Lexi (igual que carrusel Procesal Civil).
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
GUIA_P1 = ROOT / "assets/guia_abogacia_p1.png"
GUIA_P4 = ROOT / "assets/guia_abogacia_p4.png"
GUIA_P9 = ROOT / "assets/guia_abogacia_p9.png"
GUIA_P12 = ROOT / "assets/guia_abogacia_p12.png"

OUTPUT_DIR = ROOT / "outputs/2026-05-22-promo-guia1-abogacia"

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
    " ESTILO CANÓNICO Derecho Virtual: "
    "fondo crema-pergamino #F5EBD8 con textura sutil de papel envejecido y sombras suaves marrones. "
    "Layout de infografía educativa estructurada en bloques densos. "
    "El búho LEXI (primera imagen adjunta — cartoon premium estilo Pixar/Disney, plumas marrones doradas, ojos grandes, lentes redondas, pluma de oca) "
    "RECORTADO e integrado en la composición. "
    "Tipografía sans-serif limpia, ultra-legible, en español sin erratas. "
    "Colores de acento: marrón oscuro #3E2723 para títulos, dorado #C9A227, rojo #C0392B para alertas, verde #2E7D32 para confirmaciones, azul oficial #1B3D7A institucional. "
    "Bloques con borde redondeado, sombra suave. "
    "Iconografía jurídica como decoración (balanza, columna jónica, libros, mazo, sello). "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño en la esquina inferior derecha + handle '@derechovirtualoficial'. "
    "NUNCA texto en otro idioma. NUNCA pixel art ni dibujo infantil — siempre premium editorial. Sin watermarks."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA OFICIAL =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA institucional para Instagram cuadrado. SIN PERSONAJES. "
            "Fondo crema-pergamino oficial con textura RICA tipo papel envejecido premium, halos dorados radiantes desde el centro, "
            "partículas doradas brillantes, vignette suave marrón en bordes, rayos cinematográficos. "

            "Composición CENTRADA. Elementos decorativos institucionales jurídicos: ESCUDO ESPAÑA estilizado dorado al fondo difuminado, "
            "BALANZA DE LA JUSTICIA dorada gigante con halo, columnas jónicas a los lados, sello lacrado rojo OFICIAL, "
            "tomos del Código Deontológico EGAE flotando con glow, plumas y tintero, calendario con fecha 2/07 marcada. "

            "Banner superior dorado pequeño con texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (pequeño marrón): 'LO QUE CAE EL' "
            "Línea 2 (GIGANTE marrón oscuro #3E2723 con relieve dramático): '2 DE JULIO' "
            "Línea 3 (mediano dorado #C9A227 bold): 'EXAMEN DE ACCESO A LA ABOGACÍA' "
            "Línea 4 (banner rojo redondeado pequeño con texto blanco bold): '🔥 SPOILER: las preguntas se REPITEN' "
            "Línea 5 (pequeño marrón): 'Parte General · 5 conceptos que CAEN SÍ O SÍ' "

            "Esquina superior izquierda: badge dorado circular con texto navy 'GUÍA 1/7'. "
            "Esquina inferior derecha: logo Derecho Virtual y handle '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 2 — LEXI EXPLICA EL PROBLEMA =====
    2: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 2 cómic narrativo. Fondo crema-pergamino. "
            "Lexi a la IZQUIERDA con expresión seria y reflexiva, sosteniendo un VADEMÉCUM GIGANTE muy grueso (900 páginas con marca '900 PÁGS' visible) con cara de agobio. "
            "A la DERECHA, banner rojo con texto blanco bold: '❌ EL PROBLEMA'. "

            "Debajo, tarjeta pergamino con borde dorado y texto marrón oscuro detallado: "
            "'La mayoría de opositores estudian el VADEMÉCUM ENTERO (900 páginas). "
            "Repasan TODO igual de bien y llegan al examen del 2 de julio PERDIDOS. "
            "No tienen ni idea de qué cae y qué no cae.' "

            "Bloque rojo aviso pequeño debajo: '⚠️ Resultado: suspenso casi garantizado.' "

            "Decoración: papeles arrugados, reloj corriendo, tomos polvorientos. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 3 — LEXI REVELA EL SPOILER =====
    3: {
        "refs": [LEXI_IDEA, DV_LOGO],
        "prompt": (
            "SLIDE 3 cómic narrativo. Fondo crema-pergamino con halos dorados intensos. "
            "Lexi a la IZQUIERDA con cara cómplice y dedo en alto (gesto 'mira esto'), bombilla amarilla encima con glow dorado, sonrisa de listillo. "

            "A la DERECHA, banner verde con texto blanco bold ULTRA-BOLD: '✅ LA REALIDAD'. "

            "Debajo, tarjeta pergamino con borde dorado y texto marrón oscuro: "
            "'Año tras año se REPITEN las MISMAS preguntas. Cambia el nombre del abogado, pero la situación es IDÉNTICA.' "

            "Bloque dorado redondeado GIGANTE debajo con texto navy bold mayúsculas: "
            "'5 ARTÍCULOS que CAEN SÍ O SÍ el 2/07' "

            "Pequeño debajo: 'Te los enseño ahora — gratis. Lee esto y guarda el post.' "

            "Decoración: partículas doradas, chispas, libro EGAE con marcas. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 4 — TEMA 1: ABOGADO CONTRARIO COMO TESTIGO =====
    4: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 4 — TEMA 1. Fondo crema-pergamino. "
            "Badge circular dorado GIGANTE arriba izquierda con número '1'. "
            "Título grande marrón oscuro a la derecha del badge: 'ABOGADO CONTRARIO COMO TESTIGO'. "
            "Sub-título dorado bold: 'Art. 59.2.E EGAE · Art. 13.4 CDAE'. "

            "Centro: pizarra blanca con sombra y borde dorado, 3 sub-bloques verticales: "

            "(A) Sub-bloque header verde '⚖️ QUÉ DICE LA NORMA': "
            "'PROHIBIDO pedir la declaración testifical del abogado de la parte contraria, ni de otros profesionales que hayan tenido implicación en el asunto.' "

            "(B) Sub-bloque header rojo '🔴 CAYÓ EN 2024 (1ª convocatoria)': "
            "'Andrea, profesional de la abogacía, ¿debe acceder a solicitar la declaración testifical del abogado contrario? RESPUESTA: NO. Abstenerse SIEMPRE.' "

            "(C) Sub-bloque header dorado '🎯 PUEDE CAER 2026': "
            "'Variante con abogado fallecido y socios que le acompañaron. SIGUE prohibido. Cliente NO puede obligarte.' "

            "Lexi pequeño en esquina inferior izquierda con cara de 'apunta esto' señalando la pizarra. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 5 — TEMA 2: CONFIDENCIALIDAD COMUNICACIONES =====
    5: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 5 — TEMA 2. Fondo crema-pergamino. "
            "Badge circular dorado GIGANTE con número '2'. "
            "Título grande marrón oscuro: 'CONFIDENCIALIDAD ENTRE ABOGADOS'. "
            "Sub-título dorado: 'Art. 23 EGAE'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE LA NORMA': "
            "'Las comunicaciones entre abogados NO podrán ser facilitadas al cliente, ni aportadas a Tribunales, ni utilizadas en cualquier otro ámbito, SALVO autorización expresa del remitente.' "

            "(B) Header rojo '🔴 CAYÓ 2 VECES': "
            "'• 2022 (1ª conv): Matías quiere aportar emails de negociación con Patricia → NO. "
            "• 2025 (1ª conv): Juez exige a Juan documentación del MASC previo → NO debe aportarla.' "

            "(C) Header dorado '🎯 PUEDE CAER 2026': "
            "'Variante con cliente que EXIGE aportar emails. RESPUESTA: cliente NO tiene poder de disposición sobre el secreto.' "

            "Lexi pequeño esquina inferior izquierda con candado en la garra. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 6 — TEMA 3: CONFLICTO DE INTERESES =====
    6: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 6 — TEMA 3. Fondo crema-pergamino. "
            "Badge circular dorado GIGANTE con número '3'. "
            "Título grande marrón oscuro: 'CONFLICTO DE INTERESES'. "
            "Sub-título dorado: 'Art. 51 EGAE'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE LA NORMA': "
            "'Cuando surja conflicto entre 2 clientes, DEJAR de actuar para AMBOS, salvo autorización expresa POR ESCRITO de los dos para defender a uno.' "

            "(B) Header rojo '🔴 CAYÓ 2 VECES': "
            "'• 2023 (2ª conv): Gerard defiende varios acreedores y dos entran en disputa → debe abstenerse. "
            "• 2025 (1ª conv): Carlos detecta vinculación con cliente antiguo de hace +5 años → abstenerse para no vulnerar secreto.' "

            "(C) Header dorado '🎯 PUEDE CAER 2026': "
            "'El truco: el conflicto puede ser actual o de un cliente PASADO. Lealtad indivisible. Si hay duda → abstenerse.' "

            "Lexi pequeño con balanza en la garra. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 7 — TEMA 4: PUBLICIDAD =====
    7: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 7 — TEMA 4. Fondo crema-pergamino. "
            "Badge circular dorado GIGANTE con número '4'. "
            "Título grande marrón oscuro: 'PUBLICIDAD'. "
            "Sub-título dorado: 'Arts. 20.2.C y 20.2.D EGAE'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE LA NORMA': "
            "'• Art. 20.2.C: PROHIBIDO ofrecer servicios a víctimas de CATÁSTROFES o calamidades públicas. "
            "• Art. 20.2.D: PROHIBIDO prometer resultados que no dependan exclusivamente del abogado.' "

            "(B) Header rojo '🔴 CAYÓ EN 2022 + 2025': "
            "'Casos de publicidad ilegal: oferta directa a familiares de accidentados, anuncios con \"garantizamos ganar tu caso\".' "

            "(C) Header dorado '🎯 PUEDE CAER 2026': "
            "'Variante MODERNA: mensajes directos en redes sociales a víctimas, anuncios con porcentajes de éxito. Sigue PROHIBIDO.' "

            "Lexi pequeño con micrófono tachado en la garra. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 8 — TEMA 5: INSOSTENIBILIDAD =====
    8: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 8 — TEMA 5. Fondo crema-pergamino. "
            "Badge circular dorado GIGANTE con número '5'. "
            "Título grande marrón oscuro: 'INSOSTENIBILIDAD DE LA PRETENSIÓN'. "
            "Sub-título dorado: 'Art. 32 LAJG (Ley Asistencia Jurídica Gratuita)'. "

            "Centro: pizarra con 3 sub-bloques: "

            "(A) Header verde '⚖️ QUÉ DICE LA NORMA': "
            "'El abogado designado de oficio que considere INSOSTENIBLE la pretensión debe comunicarlo a la Comisión de Asistencia Jurídica Gratuita en el plazo establecido.' "

            "(B) Header rojo BOLD GRANDE '🔴 CAYÓ 3 VECES SEGUIDAS': "
            "'• 2023 (1ª conv) "
            "• 2023 (2ª conv) "
            "• 2025 (1ª conv) "
            "Es el ARTÍCULO más recurrente del bloque LAJG.' "

            "(C) Header dorado '🎯 PUEDE CAER 2026 (probabilidad 90%)': "
            "'Variante: cliente exige seguir adelante. El abogado de oficio SIEMPRE debe comunicarlo a la Comisión.' "

            "Lexi pequeño con sello de 'CAE SEGURO'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 9 — LA GUÍA COMPLETA =====
    9: {
        "refs": [LEXI_ESTUDIA, GUIA_P1, DV_LOGO],
        "prompt": (
            "SLIDE 9 — La guía completa. Fondo crema-pergamino con halos dorados intensos. "
            "Lexi a la IZQUIERDA sosteniendo con orgullo un libro abierto con halo dorado brillante, partículas doradas. "

            "A la DERECHA: mockup grande con marco dorado y sombra premium, integrado, mostrando la 2ª imagen adjunta (la portada de la guía) — perfectamente legible. "
            "Etiqueta encima del mockup: 'GUÍA · Examen de Abogacía 2026'. "

            "Debajo, banner dorado redondeado con texto navy bold: "
            "'9 TEMAS desarrollados con artículos EGAE + CDAE + LAJG. Preguntas REALES de 2022-2025.' "

            "Bloque verde pequeño: '✅ Recíbelo GRATIS.' "

            "Decoración: partículas doradas, sello pequeño 'GRATIS', balanza al fondo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 10 — CTA GUÍA =====
    10: {
        "refs": [LEXI_SALUDA, DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA FINAL. Fondo crema-pergamino con halos dorados RADIANTES MUY INTENSOS, partículas doradas brillantes, vignette cálido. "
            "Lexi a la IZQUIERDA con sonrisa amable señalando claramente HACIA ABAJO (zona de comentarios), gesto invitador. "

            "A la DERECHA, jerarquía vertical de texto: "
            "(1) Pequeño marrón arriba: '¿Quieres acceder a estas y a MUCHAS más preguntas que van a caer el 2 de julio?' "
            "(2) Mediano marrón bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'GUÍA' "
            "(4) Mediano marrón: 'en los comentarios y te mando la GUÍA DETALLADA con todo lo que van a preguntar el 2 de julio.' "
            "(5) Pequeño rojo bold: '⏰ Solo quedan 41 días para el examen.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque GUÍA con halo brillante. "

            "Esquina inferior derecha: logo Derecho Virtual + handle. "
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
