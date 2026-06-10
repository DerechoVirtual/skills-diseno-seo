"""
Carrusel DV "Cómo aprobé 7 de 8 asignaturas estudiando la semana de antes — historia real de Abel".
Sábado 23/05/2026. 10 slides. Abel Gende como protagonista (foto en assets/abel.jpg).
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
ABEL = ROOT / "assets/abel.jpg"
INBOX = Path(r"C:/Users/carlo/OneDrive/Documentos/antigravity/skills/OneDrive_1_21-5-2026")
CAP1 = INBOX / "Captura de pantalla 2026-05-21 191636.png"
CAP2 = INBOX / "Captura de pantalla 2026-05-21 191648.png"
CAP3 = INBOX / "Captura de pantalla 2026-05-21 191659.png"

OUTPUT_DIR = ROOT / "outputs/2026-05-23-abel-7de8"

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
    "Layout de infografía educativa estructurada en bloques claros. "
    "Tipografía sans-serif limpia, ultra-legible, en español sin erratas. "
    "Colores de acento: marrón oscuro #3E2723 para títulos, dorado #C9A227, rojo #C0392B para alertas, verde #2E7D32 para confirmaciones. "
    "Bloques con borde redondeado, sombra suave. "
    "Iconos jurídicos (balanza, columna jónica, libros, mazo, calculadora). "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño en la esquina inferior derecha + handle '@derechovirtualoficial'. "
    "NUNCA texto en otro idioma. NUNCA pixel art ni dibujo infantil — siempre premium editorial. Sin watermarks."
)

ABEL_DESC = (
    " ABEL GENDE (la primera imagen adjunta — chico joven 26 años, pelo castaño oscuro corto y bien peinado, "
    "ligeramente sonriente, ojos claros, expresión amable y segura, traje azul marino oscuro de calidad con camisa azul claro y corbata color BURDEOS/GRANATE). "
    "RECORTADO e integrado en la composición. Estilo cinematográfico fotorrealista premium editorial. "
    "MANTÉN LA CARA IDÉNTICA a la referencia adjunta en TODOS los slides — mismo Abel siempre."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA SIN ABEL =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA estilo poster historia real para Instagram cuadrado. "
            "PROHIBIDO incluir personajes o personas. Solo tipografía + elementos decorativos. "

            "Fondo crema-pergamino con textura RICA, halos dorados radiantes desde el centro, partículas doradas, vignette suave marrón, rayos cinematográficos. "

            "Composición CENTRADA en el TÍTULO. Elementos decorativos: PILA gigante de manuales con sello 'APROBADO' verde, "
            "diploma enrollado con lazo dorado, medalla de honor flotante, balanza de la justicia, reloj de arena dorado, calendario con la semana marcada en rojo. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (pequeño marrón): 'ASÍ ES COMO CONSEGUÍ' "
            "Línea 2 (GIGANTE marrón oscuro #3E2723 con relieve dramático): 'APROBAR' "
            "Línea 3 (GIGANTE dorado #C9A227 con efecto oro pulido brillante): '7 DE 8 ASIGNATURAS' "
            "Línea 4 (mediano marrón): 'de DERECHO estudiando' "
            "Línea 5 (mediano marrón bold): 'LA SEMANA DE ANTES' "

            "Debajo, bloque rojo redondeado con texto blanco bold mayúsculas: '⚖️ HISTORIA REAL'. "

            "Esquina superior izquierda: badge dorado circular con texto navy 'TESTIMONIO'. "
            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) y handle '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 2 — PRESENTACIÓN ABEL =====
    2: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 2 — Presentación. Fondo crema-pergamino. "
            "Composición: a la IZQUIERDA Abel Gende (foto adjunta — chico joven traje azul marino, camisa azul, corbata burdeos) recortado e integrado tres cuartos, "
            "expresión amable y profesional, postura segura. "

            "A la DERECHA, jerarquía vertical de texto: "
            "(1) Pequeño marrón: 'Hola, soy' "
            "(2) GIGANTE marrón oscuro ultra-bold: 'ABEL GENDE' "
            "(3) Mediano dorado: 'Abogado en ejercicio' "
            "(4) Texto marrón en bloque pergamino con borde dorado: "
            "'Ahora soy abogado, pero cuando estaba en la Facultad de Derecho... me daban por TODOS LADOS.' "

            "Decoración: diploma enrollado, balanza dorada al fondo difuminada, columna jónica. "
            + ABEL_DESC + ESTILO_BASE
        ),
    },
    # ===== SLIDE 3 — SITUACIÓN LÍMITE =====
    3: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 3 — Situación límite. Fondo crema-pergamino con halos rojos suaves. "
            "Composición: A la IZQUIERDA Abel pensativo, mirada nostálgica, mano en la barbilla, look reflexivo. "
            "A la DERECHA: gran banner dramático con calendario marcando 'SEMANA DE RECUPERACIONES' en rojo, "
            "y debajo, lista visual de 7 cajas con asignaturas tachadas: Civil ❌ Penal ❌ Mercantil ❌ Laboral ❌ Tributario ❌ Procesal ❌ Constitucional ❌. "

            "Texto principal centrado debajo, marrón bold: "
            "'Llegué a la semana antes de las recuperaciones SIN HABER TOCADO 7 ASIGNATURAS en todo el año.' "

            "Bloque rojo aviso pequeño: '⚠️ 7 asignaturas. 7 días. CERO estudio previo.' "

            "Debajo, banner verde redondeado con texto blanco bold: '✅ Y aún así, APROBÉ TODAS.' "

            "Decoración: reloj arena casi vacío, café derramado, papeles arrugados. "
            + ABEL_DESC + ESTILO_BASE
        ),
    },
    # ===== SLIDE 4 — LA PREGUNTA =====
    4: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 4 — Bisagra. Fondo crema-pergamino con halos dorados. "
            "Abel central con expresión amable mirando hacia adelante, una mano abierta como invitando, "
            "ligero gesto cómplice 'voy a contarte el secreto'. "

            "Texto centrado encima/al lado de Abel: "
            "(1) Pequeño marrón: '¿Quieres saber CÓMO lo conseguí?' "
            "(2) GIGANTE marrón oscuro: 'Sigue leyendo.' "

            "Debajo, banner dorado redondeado con texto navy bold: "
            "'Pero primero, vamos a ver lo que NO hay que hacer.' "

            "Decoración: chispas doradas, signos '?' suaves flotando, ratio dramático cinematográfico. "
            + ABEL_DESC + ESTILO_BASE
        ),
    },
    # ===== SLIDE 5 — EL ERROR DE LA MAYORÍA =====
    5: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 5 — El error de la mayoría. Fondo crema-pergamino. SIN PERSONAJES. "
            "Título superior banner rojo grande con texto blanco bold mayúsculas: '❌ EL ERROR DE LA MAYORÍA'. "

            "Centro: ilustración esquemática educativa estilo infografía premium con flecha hacia abajo (gradiente de progreso): "
            "Lista vertical de 20 temas numerados (Tema 1, Tema 2, ..., Tema 20), pero solo los 6 primeros marcados con ✅ verde y los 14 últimos con ❌ rojo tachado: "
            "'Tema 1 ✅ · Tema 2 ✅ · Tema 3 ✅ · Tema 4 ✅ · Tema 5 ✅ · Tema 6 ✅ · Tema 7 ❌ · ... · Tema 20 ❌' "

            "Debajo, bloque marrón con texto blanco: "
            "'La mayoría empieza por el Tema 1, se agobia, y solo cubre los 6-7 primeros temas. Los otros 13-14 NI LOS TOCA.' "

            "Bloque rojo aviso: 'Resultado: 6/20 dominados, 14/20 a ciegas → suspenso casi garantizado.' "
            "Decoración: reloj corriendo, libro cerrado con polvo, cara triste icon. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 6 — LA TÉCNICA DE ABEL =====
    6: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 6 — La técnica de Abel. Fondo crema-pergamino con halos dorados intensos. "
            "Composición: A la IZQUIERDA Abel con expresión confiada y sonrisa cómplice, gesto OK con la mano, dedo levantado tipo 'el truco'. "

            "A la DERECHA: panel pergamino con borde dorado mostrando: "
            "Header verde grande: '✅ MI TÉCNICA' "
            "Texto marrón bold: 'Estudiar SOLO los temas que YO SABÍA que iban a caer en el examen.' "

            "Debajo, ejemplo destacado en tarjeta dorada: "
            "'📊 DERECHO PENAL: estudié 4 temas de 25. APROBÉ.' "

            "Más abajo bloque dorado pequeño: "
            "'No estudié más. Estudié MEJOR.' "

            "Decoración: medalla dorada de aprobado, diana con flecha en el centro (símbolo precisión), chispas. "
            + ABEL_DESC + ESTILO_BASE
        ),
    },
    # ===== SLIDE 7 — CÓMO REPLICARLO TÚ =====
    7: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 7 — Cómo replicarlo tú. Fondo crema-pergamino con halos dorados. "
            "Composición: A la IZQUIERDA Abel sosteniendo un MANUAL ABIERTO con halo dorado brillante intenso, expresión orgullosa. "

            "A la DERECHA, texto en jerarquía: "
            "(1) Pequeño marrón: '¿Y cómo puedes hacer tú LO MISMO?' "
            "(2) GIGANTE marrón ultra-bold: 'Con los MANUALES de' "
            "(3) GIGANTE dorado: 'DERECHO VIRTUAL.' "
            "(4) Banner dorado pequeño bajo: 'Te damos SOLO lo que cae en el examen.' "

            "Decoración: chispas doradas alrededor del manual, columna jónica dorada al fondo, partículas. "
            + ABEL_DESC + ESTILO_BASE
        ),
    },
    # ===== SLIDE 8 — QUÉ INCLUYE (MOCKUPS) =====
    8: {
        "refs": [CAP1, CAP2, CAP3, DV_LOGO],
        "prompt": (
            "SLIDE 8 — Qué incluye. Fondo crema-pergamino. SIN PERSONAJES. "
            "Título superior marrón oscuro bold: 'Así son los MANUALES por dentro:'. "

            "Centro: 3 mockups de páginas del manual integradas como tarjetas con marco dorado y sombra premium, "
            "usando las 3 primeras imágenes adjuntas como contenido visible dentro de cada mockup. "
            "Cada tarjeta etiquetada con header pequeño: 'Tablas claras', 'Esquemas visuales', 'Casos resueltos'. "

            "Debajo, banner dorado redondeado grande con texto navy bold: "
            "'Penal · Civil · Tributario · Mercantil · Laboral · y +10 asignaturas más.' "

            "Más abajo, sub-banner verde: '✅ Solo lo que CAE. Sin paja.' "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 9 — COMPARATIVA PRECIO =====
    9: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 9 — Comparativa precio. Fondo crema-pergamino. SIN PERSONAJES. "
            "Título centrado superior marrón oscuro bold: 'COMPARA TÚ MISMO:'. "

            "Centro: 2 columnas comparativas tipo balanza con sombras y bordes dorados. "

            "Columna IZQUIERDA con header rojo '🍻 1 noche de fiesta': "
            "Texto marrón gigante: '30 — 40 €'. "
            "Pequeño debajo: 'y al día siguiente, resaca y SIN APROBAR.' "

            "Columna DERECHA con header verde '📚 1 MANUAL DV': "
            "Texto dorado GIGANTE ULTRA-BOLD: '9,90 €'. "
            "Pequeño debajo: 'TODO lo que cae en el examen.' "

            "Debajo, bloque dorado central grande con texto navy ultra-bold: "
            "'TÚ DECIDES qué te conviene más.' "

            "Decoración: emoji cerveza tachada vs libro brillante, símbolos €, balanza dorada al fondo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 10 — CTA MANUAL + URGENCIA =====
    10: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA FINAL. Fondo crema-pergamino con halos dorados radiantes muy intensos, partículas doradas brillantes, vignette cálido. "
            "Abel a la izquierda sonriente, señalando claramente HACIA ABAJO (zona de comentarios) con el dedo. "

            "A la DERECHA, jerarquía vertical de texto: "
            "(1) Pequeño marrón: '¿Quieres aprobar tú también?' "
            "(2) Mediano marrón bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'MANUAL' "
            "(4) Mediano marrón: 'en los comentarios y te paso TODA la info + muestra GRATIS.' "
            "(5) Pequeño rojo bold: '⏰ Solo hasta el DOMINGO 24/05.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque MANUAL, con halo brillante. "

            "Sello pequeño 'TESTIMONIO REAL · ABEL GENDE' junto a Abel. "
            "Esquina inferior derecha: logo Derecho Virtual y handle. "
            + ABEL_DESC + ESTILO_BASE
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
