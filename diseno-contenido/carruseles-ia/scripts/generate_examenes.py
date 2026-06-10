"""
Carrusel DV "Exámenes de derecho: ¿cómo sobrevivir a la semana más dura?" — viernes 22/05/2026.
10 slides narrativos con Lucía y Marcos (consistencia con carrusel Tributario).
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
INBOX = Path(r"C:/Users/carlo/OneDrive/Documentos/antigravity/skills/OneDrive_1_21-5-2026")
CAP1 = INBOX / "Captura de pantalla 2026-05-21 191636.png"
CAP2 = INBOX / "Captura de pantalla 2026-05-21 191648.png"
CAP3 = INBOX / "Captura de pantalla 2026-05-21 191659.png"

OUTPUT_DIR = ROOT / "outputs/2026-05-22-examenes-derecho"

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
    "Iconos jurídicos como decoración (balanza, columna jónica, libros, mazo, reloj, calculadora). "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño en la esquina inferior derecha + handle '@derechovirtualoficial'. "
    "NUNCA texto en otro idioma. NUNCA pixel art ni dibujo infantil — siempre premium editorial. Sin watermarks."
)

PERSONAJES = (
    " PERSONAJES (cartoon premium estilo Disney/Pixar 3D, MISMO LOOK CONSISTENTE en todos los slides): "
    "LUCÍA — chica universitaria 22 años, pelo castaño claro a media melena con ondas suaves, gafas redondas finas color marrón, "
    "sudadera burgundy de facultad de Derecho con cuello redondo, expresión expresiva. "
    "MARCOS — chico universitario 23 años, pelo castaño oscuro corto bien peinado, sin gafas, camisa azul claro con suéter beige encima, "
    "expresión amable y didáctica, postura segura. "
    "Ambos con piel cálida natural, look universitario español contemporáneo. Render premium 3D cartoon como Pixar."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA SIN PERSONAJES, BRUTAL =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica MUY DRAMÁTICA estilo poster de catástrofe universitaria para Instagram cuadrado. "
            "PROHIBIDO incluir personajes, búhos, mascotas, ni cualquier ser vivo. Solo tipografía + elementos decorativos catastróficos. "

            "Fondo crema-pergamino oscurecido con textura RICA, halos rojos y dorados dramáticos, vignette MUY potente marrón en los bordes, "
            "rayos de luz cinematográficos rojizos, partículas doradas + cenizas + papeles volando. Ambiente apocalíptico universitario. "

            "Composición CENTRADA en el TÍTULO. Elementos decorativos: PILA GIGANTE de tomos LEC/LIRPF/Código Civil/Código Penal/Mercantil cayendo en cascada, "
            "RELOJ DESPERTADOR rojo gigante con manecillas vibrando marcando casi medianoche, calendario con la SEMANA marcada en rojo, "
            "calculadora rota, café derramado, papeles arrugados, exclamaciones rojas '!!' en aire. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (mediano rojo intenso): 'EXÁMENES DE DERECHO:' "
            "Línea 2 (GIGANTE marrón oscuro #3E2723 con relieve dramático y sombra profunda): '¿CÓMO SOBREVIVIR' "
            "Línea 3 (GIGANTE dorado #C9A227 con efecto oro pulido brillante): 'A LA SEMANA MÁS DURA DEL AÑO?' "

            "Debajo, bloque rojo redondeado con texto blanco bold: '🔥 Mercantil · Laboral · Tributario · Civil... ¡TODO!'. "

            "Esquina superior izquierda: badge ROJO circular con texto blanco GIRADO 'URGENTE 22/05'. "
            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) y handle '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 2 — APOCALIPSIS + LUCÍA =====
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 2 cómic narrativo dramático. Fondo crema-pergamino con halos rojos y vignette potente, atmósfera apocalíptica suave. "
            "Composición: a la IZQUIERDA un cielo dramático con nubes oscuras, rayos, partículas, periódicos volando con titulares 'EL MUNDO SE ACABA'. "
            "A la DERECHA Lucía sentada en su mesa de estudio rodeada de UNA MONTAÑA enorme de tomos jurídicos (Mercantil, Laboral, Tributario, Civil, Penal apilados peligrosamente alto), "
            "cara de PÁNICO ABSOLUTO con ojos abiertos como platos, agarrándose la cabeza con ambas manos, pelo despeinado. "

            "Encima de la composición, banner negro con texto blanco bold mayúsculas: 'DICEN QUE EL MUNDO SE ESTÁ ACABANDO...' "

            "Bocadillo gigante de Lucía (cómic premium, borde rojo): "
            "'Pero para mí no hay NADA PEOR que enfrentarme a todos los EXÁMENES FINALES esta semana: MERCANTIL, LABORAL, TRIBUTARIO... "
            "Joder, si es que NO SÉ NI POR DÓNDE EMPEZAR. ¡VOY A SUSPENDER!' "

            "Decoración: reloj corriendo, café derramado, papeles volando, manchas de tinta. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 3 — LLEGA MARCOS =====
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 3 cómic narrativo. Fondo crema-pergamino. Composición split: "
            "A la IZQUIERDA Marcos llega con mochila al hombro, sonrisa amable y relajada, postura tranquila y confiada. "
            "A la DERECHA Lucía con cara de agobio extremo entre los libros, ojos enrojecidos, melena despeinada. "

            "Bocadillo Marcos (sonriente, izquierda): '¿Qué tal? ¿Cómo llevas los EXÁMENES?' "

            "Bocadillo Lucía (desesperada, derecha): 'FATAL. Me ha pillado el toro y apenas he estudiado. NO LLEGO.' "

            "Decoración: tomos jurídicos cayendo, post-its de colores con materias, reloj de pared, balanza al fondo difuminada. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 4 — SORPRESA =====
    4: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 4 cómic narrativo. Fondo crema-pergamino con halos dorados suaves. "
            "Composición: A la IZQUIERDA Marcos con expresión confiada, gesto de OK con la mano, sonrisa cómplice. "
            "A la DERECHA Lucía con cara de SHOCK absoluto, boca abierta, ojos como platos, signos de exclamación '!' flotando alrededor. "

            "Bocadillo Marcos (relajado): 'Yo empecé a estudiar la semana pasada, pero ya llevo TODO bien preparado.' "

            "Bocadillo Lucía (sorprendida, con icono ❓): 'ESPERA... ¿CÓMO has conseguido eso? ¡Si tenemos los mismos exámenes!' "

            "Decoración: chispas doradas alrededor de Marcos (símbolo de éxito), Lucía rodeada de signos '?' suaves. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 5 — LA REVELACIÓN =====
    5: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 5 cómic narrativo. Fondo crema-pergamino. Composición: "
            "A la IZQUIERDA Marcos sosteniendo un MANUAL ABIERTO con halo dorado brillante intenso (book glow), expresión orgullosa y didáctica. "
            "A la DERECHA Lucía con cara de curiosidad e incredulidad, ceja levantada, dedo en la barbilla. "

            "Bocadillo Marcos (señalando el manual): 'Me he preparado con los MANUALES DE DERECHO VIRTUAL.' "

            "Bocadillo Lucía (escéptica): '¿Manuales de Derecho Virtual? ¿Qué es eso? Yo llevo años con manuales de 500 PÁGINAS que no me sirven para NADA.' "

            "Encima del bocadillo Marcos, sub-bloque dorado pequeño con texto navy bold: '✅ Solo lo que CAE en el examen.' "

            "Decoración: chispas doradas, partículas brillantes alrededor del manual, balanza al fondo. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 6 — VALOR REAL: MUESTRAS DEL MANUAL =====
    6: {
        "refs": [CAP1, CAP2, CAP3, DV_LOGO],
        "prompt": (
            "SLIDE 6 — VALOR REAL. Fondo crema-pergamino. SIN PERSONAJES (excepto Marcos pequeño abajo izquierda). "
            "Título superior marrón oscuro bold: 'Así son los MANUALES de Derecho Virtual:'. "

            "Centro: 3 mockups de páginas del manual integradas como tarjetas con marco dorado y sombra premium, "
            "usando las 3 primeras imágenes adjuntas como contenido visible dentro de cada mockup. "
            "Las 3 tarjetas formando un abanico ligero o composición horizontal, perfectamente legibles, "
            "etiquetadas con headers: 'Tablas claras', 'Esquemas visuales', 'Ejemplos con artículos'. "

            "Debajo, banner dorado redondeado grande con texto navy bold: "
            "'No te dan TODO el temario. Te dan SOLO lo que cae en el examen, explicado con tablas, esquemas y casos.' "

            "Esquina inferior izquierda: Marcos pequeño con pulgar arriba sonriendo. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 7 — ASIGNATURAS DISPONIBLES =====
    7: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 7 — Asignaturas disponibles. Fondo crema-pergamino. SIN PERSONAJES. "
            "Título grande marrón oscuro: '+10 ASIGNATURAS preparadas'. Subtítulo dorado: 'TODO lo que cae en cada examen'. "

            "Centro: GRID 3x4 de tarjetas pergamino con borde dorado y sombra, cada tarjeta con un icono temático y nombre de asignatura en marrón bold: "
            "📚 DERECHO CIVIL "
            "⚖️ DERECHO PENAL "
            "📊 DERECHO TRIBUTARIO "
            "💼 DERECHO MERCANTIL "
            "👷 DERECHO LABORAL "
            "🏛️ DERECHO CONSTITUCIONAL "
            "📋 DERECHO ADMINISTRATIVO "
            "📜 DERECHO PROCESAL "
            "🌍 DERECHO INTERNACIONAL "
            "🏠 DERECHOS REALES "
            "📑 OBLIGACIONES Y CONTRATOS "
            "🎓 TEORÍA DEL DERECHO "

            "Debajo, bloque dorado con texto navy bold: '+ tablas + esquemas + casos resueltos + cuadros recapitulativos.' "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 8 — PRECIO (la trampa de la chica) =====
    8: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 8 cómic narrativo. Fondo crema-pergamino con halos dorados. "
            "Composición: A la IZQUIERDA Lucía con expresión preocupada, agarrándose la cartera, billetes saliendo simbólicamente. "
            "A la DERECHA Marcos relajado con un manual en la mano, sonriendo, haciendo gesto de 'tranquila'. "

            "Bocadillo Lucía (preocupada): 'Pero un manual así... seguro que cuesta 50, 70€... No tengo tanto dinero.' "

            "Bocadillo Marcos (relajado): 'Que NO, tonta. Están casi tirados.' "

            "En el CENTRO inferior, banner DORADO GIGANTE con texto navy ULTRA-BOLD: "
            "'DESDE MENOS DE 10 €' "

            "Debajo del banner, pequeño texto marrón: 'por todo el material de la asignatura'. "

            "Decoración: monedas de 1€ y 2€ flotando con brillo, NO billetes grandes. Etiqueta de precio '✅ ECONÓMICO' verde. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 9 — URGENCIA DOMINGO =====
    9: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 9 — URGENCIA. Fondo crema-pergamino con halos ROJOS intensos, partículas, alarma visual. "
            "Composición central dramática: RELOJ GIGANTE de cuenta regresiva en el centro, manecillas vibrando, fondo con calendario marcando el DOMINGO 24/05 en círculo rojo. "

            "Encima, banner ROJO redondeado GIGANTE con texto blanco ultra-bold mayúsculas: "
            "'⚠️ SOLO HASTA EL DOMINGO 24/05' "

            "Debajo del reloj, texto marrón oscuro bold centrado: "
            "'Después de esta fecha NO podrás apuntarte hasta el próximo curso. Si tienes el examen esta semana, es AHORA o NUNCA.' "

            "A los lados del reloj: iconos de exclamación rojos, reloj de arena vaciándose, fuego símbolo urgencia. "

            "Esquina inferior izquierda: Lucía pequeña con cara seria asintiendo. "
            "Esquina inferior derecha: Marcos pequeño señalando el reloj. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 10 — CTA MANUAL =====
    10: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA FINAL. Fondo crema-pergamino con halos dorados radiantes muy intensos, partículas doradas brillantes, vignette cálido. "
            "Composición: Marcos a la izquierda y Lucía a la derecha, ambos sonriendo y señalando claramente HACIA ABAJO (zona de comentarios). "

            "En el CENTRO, jerarquía vertical de texto: "
            "(1) Pequeño marrón oscuro arriba: '¿Quieres aprobar TODOS los exámenes esta semana?' "
            "(2) Mediano marrón bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'MANUAL' "
            "(4) Mediano marrón oscuro: 'en los comentarios y te paso TODA la info + muestra GRATIS.' "
            "(5) Pequeño rojo bold: '⏰ Solo hasta el DOMINGO 24/05.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque MANUAL, con halo brillante. "

            "Esquina inferior derecha: logo Derecho Virtual y handle '@derechovirtualoficial'. "

            "Decoración: medalla 'CURSO VALIDADO', '+15.000 APROBADOS' como sello dorado. "
            + PERSONAJES + ESTILO_BASE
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
