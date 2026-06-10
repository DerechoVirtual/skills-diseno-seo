"""
Carrusel DV - 'Cómo aprobar Procesal Civil estudiando la semana de antes'.
15 slides estilo infografía educativa Lexi + pergamino + bloques estructurados.
Portada (slide 1) destaca más visualmente que el resto.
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

OUTPUT_DIR = ROOT / "outputs/2026-05-19-procesal-civil-aprueba"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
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


ESTILO_BASE = (
    " ESTILO CANÓNICO Derecho Virtual: "
    "fondo crema-pergamino #F5EBD8 con textura sutil de papel envejecido y sombras suaves marrones. "
    "Layout de infografía educativa estructurada en bloques claros. "
    "El búho LEXI (primera imagen adjunta — cartoon premium estilo Pixar/Disney, plumas marrones doradas, ojos grandes, lentes redondas, pluma de oca) "
    "RECORTADO e integrado en la composición. "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada con 'DERECHO VIRTUAL') pequeño en la esquina inferior derecha. "
    "Tipografía sans-serif limpia, ultra-legible, en español sin erratas. "
    "Colores de acento: marrón oscuro #3E2723 para títulos, dorado #C9A227, rojo #C0392B para alertas ('TEN CUIDADO', '❌'), verde #2E7D32 para confirmaciones ('RECUERDA', '✅'). "
    "Bloques con borde redondeado, sombra suave. "
    "Iconos jurídicos como decoración (balanza, mazo, códigos LEC, columna). "
    "NUNCA texto en otro idioma. NUNCA pixel art ni dibujo infantil — siempre premium editorial. Sin watermarks."
)


SLIDES = {
    # ====== PORTADA — SIN LEXI, TÍTULO PROTAGONISTA ABSOLUTO ======
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica MUY DRAMÁTICA estilo poster jurídico premium para Instagram cuadrado. "
            "PROHIBIDO incluir personajes, búhos, mascotas, ni cualquier ser vivo. SIN LEXI. SIN PERSONAS. Solo tipografía + elementos jurídicos decorativos. "

            "Fondo crema-pergamino #F5EBD8 con TEXTURA RICA de papel envejecido vintage premium, halos dorados radiantes desde el centro irradiando luz cálida, "
            "partículas doradas brillantes flotando, vignette suave marrón en los bordes, rayos de luz cinematográficos cruzando la composición. "

            "Composición CENTRADA en el TÍTULO como protagonista absoluto, ocupando el 70% del slide. Elementos decorativos jurídicos flanqueando el título: "
            "dos COLUMNAS JÓNICAS doradas a izquierda y derecha enmarcando el slide, BALANZA DE LA JUSTICIA dorada gigante difuminada al fondo central con glow, "
            "TOMOS DE LA LEC abiertos flotando con glow dorado a los lados, MAZO de juez en una esquina, pluma de oca y tintero antiguo, "
            "sellos lacrados rojos, pergaminos enrollados con cinta dorada — todo en composición sofisticada estilo poster editorial premium. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada en varias líneas: "
            "Línea 1 (mediano marrón oscuro #3E2723): 'CÓMO APROBAR' "
            "Línea 2 (GIGANTE ABSOLUTO con efecto oro pulido y relieve, texto en dorado #C9A227 con sombra profunda marrón): 'DERECHO PROCESAL' — esta línea debe ser la PROTAGONISTA visual, dominar la portada. "
            "Línea 3 (mediano-pequeño marrón oscuro): 'estudiando la semana de antes' "

            "Debajo, bloque dorado redondeado con texto navy bold: '✅ Lo que SÍ cae · ❌ Lo que es PURA paja'. "

            "Esquina superior izquierda: badge dorado circular grande con texto 'PROCESAL CIVIL' (girado o no, legible). "
            "Esquina inferior derecha: logo Derecho Virtual (única imagen adjunta — columna jónica dorada) pequeño y handle '@derechovirtualoficial'. "
            + ESTILO_BASE
            + " REGLA CARDINAL DE ESTA PORTADA: SIN PERSONAJES, sin búho, sin humanos. El título 'DERECHO PROCESAL' es el ÚNICO protagonista."
        ),
    },
    2: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 2 — DOLOR. Fondo crema-pergamino. Lexi a la izquierda con expresión preocupada/cansada, sosteniendo un tomo de LEC enorme con cara de agobio. "
            "Detrás de Lexi: una PILA de tomos jurídicos apilados, un reloj de pared marcando casi medianoche, papeles desordenados, una taza de café. "

            "A la derecha, bloque rojo redondeado grande con título blanco bold mayúsculas: 'EL ERROR DE LA MAYORÍA'. "
            "Debajo del título, texto sans-serif en marrón oscuro, varias líneas: "
            "'La mayoría de estudiantes intenta empollar TODO el temario en 7 días.' "
            "'Resultado: el día del examen llegan con 5 temas mal cosidos, 30 a medias y un suspenso seguro.' "

            "Abajo, bloque dorado pequeño con texto navy bold: 'Hay un atajo. Te lo enseño 👇'. "
            + ESTILO_BASE
        ),
    },
    3: {
        "refs": [LEXI_IDEA, DV_LOGO],
        "prompt": (
            "SLIDE 3 — PROMESA. Fondo crema-pergamino. Lexi en el centro-izquierda con cara de tener una idea brillante, dedo levantado, bombilla amarilla flotando encima con glow dorado. "

            "A la derecha, PIZARRA / panel dividido en 2 columnas verticales con borde dorado: "
            "COLUMNA IZQUIERDA con borde verde y header verde: '✅ ALTO RENDIMIENTO — 7 BLOQUES NÚCLEO' "
            "(lista con iconos check: Competencia · Ord vs Verbal · Alegaciones+MASC · Prueba · Recursos · Ejecución · Procesos Especiales). "
            "COLUMNA DERECHA con borde rojo y header rojo: '❌ PURA PAJA — 5 BLOQUES BAJO RENDIMIENTO' "
            "(lista con cruces: Principios generales · Cuestiones prejudiciales · Acumulación procesos · Sucesión procesal · Modos anormales). "

            "Abajo centrado, texto bold: 'Vamos uno por uno — TODO en pizarra 👇'. "
            + ESTILO_BASE
        ),
    },
    # ====== 7 BLOQUES NÚCLEO ======
    4: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 4 — BLOQUE 1. Fondo crema-pergamino. Badge circular dorado GIGANTE arriba izquierda con número '1' en marrón bold. "
            "Título grande en marrón oscuro a la derecha del badge: 'COMPETENCIA Y DECLINATORIA'. "
            "Pequeño badge verde junto al título: 'ALTO RENDIMIENTO'. "

            "Centro de la imagen: panel/pizarra blanca con sombra y borde dorado, conteniendo 3 sub-bloques verticales con bullet point dorado al inicio: "

            "(A) Sub-bloque con header verde 'FUEROS IMPERATIVOS (Art. 52 LEC)' y texto: 'Acciones reales sobre inmuebles. NO admiten sumisión expresa ni tácita. Pacto en contra = NULO.' "

            "(B) Sub-bloque con header rojo '⚠️ DECLINATORIA (Art. 63 LEC)' y texto: 'Mecanismo EXCLUSIVO del demandado. Plazo: 10 PRIMEROS días desde citación. SUSPENDE el plazo de contestación.' "

            "(C) Sub-bloque con header dorado 'COMPETENCIA OBJETIVA (LO 1/2025 + RDL 6/2023)' y texto: 'Prevalece MATERIA sobre cuantía. Umbral juicio verbal: hasta 15.000 €.' "

            "Lexi pequeño en la esquina inferior izquierda con cara atenta sosteniendo libro 'LEC'. "
            "Iconos decorativos: balanza dorada, columna jurídica, mazo. "
            + ESTILO_BASE
        ),
    },
    5: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 5 — BLOQUE 2. Fondo crema-pergamino. Badge circular dorado GIGANTE arriba izquierda con número '2'. "
            "Título marrón oscuro: 'ORDINARIO vs VERBAL'. Badge verde 'ALTO RENDIMIENTO'. "

            "Centro: pizarra blanca dividida en 3 sub-bloques: "

            "(A) Sub-bloque con header rojo 'JUICIO ORDINARIO' y bullets: '• Cuantía > 15.000 € o incalculable.   • Demanda completa.   • Abogado + procurador OBLIGATORIO.' "

            "(B) Sub-bloque con header verde 'JUICIO VERBAL' y bullets: '• Cuantía ≤ 15.000 € o materias tasadas (desahucio, propiedad horizontal dineraria, división cosa común).   • Plazo de contestación: 10 DÍAS.' "

            "(C) Sub-bloque con header dorado '⭐ EXCEPCIÓN POSTULACIÓN' y texto: 'Reclamaciones ≤ 2.000 € → SIN abogado ni procurador.' "

            "Lexi inferior izquierda señalando los bloques con la pluma. "
            "Iconos: balanza pequeña vs balanza grande, billete de 15000€, taza café. "
            + ESTILO_BASE
        ),
    },
    6: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 6 — BLOQUE 3. Fondo crema-pergamino. Badge circular dorado '3'. Título: 'ALEGACIONES + MASC'. Badge verde 'ALTO RENDIMIENTO'. "

            "Centro: pizarra dividida en 3 sub-bloques: "

            "(A) Sub-bloque header verde 'REQUISITOS DEMANDA (Arts. 399 y 437 LEC)' y bullets: '• Subjetivos + objetivos.   • LO 1/2025: documento acreditando intento MASC o declaración responsable de imposibilidad → SIN MASC = INADMISIÓN.   • Datos contacto electrónicos demandante.' "

            "(B) Sub-bloque header rojo 'REBELDÍA' y bullets: '• Precluye derecho a oponer excepciones procesales.   • ⚠️ NO equivale a allanamiento.' "

            "(C) Sub-bloque header dorado 'RECONVENCIÓN' y bullets: '• En el MISMO escrito de contestación.   • Requiere CONEXIÓN entre pretensiones.' "

            "Lexi inferior izquierda con un sello rojo de 'INADMITIDO' en la garra. "
            "Iconos: documento con sello, balanza, candado abierto. "
            + ESTILO_BASE
        ),
    },
    7: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 7 — BLOQUE 4. Fondo crema-pergamino. Badge circular dorado '4'. Título: 'LA PRUEBA'. Badge verde 'ALTO RENDIMIENTO'. "

            "Centro: pizarra dividida en 3 sub-bloques: "

            "(A) Sub-bloque header verde 'DOCUMENTAL' y bullets: '• Aporte PRECLUSIVO con demanda/contestación.   • Públicos (escrituras): pleno valor — copia simple/digital.   • Privados: pleno valor si NO impugnados.   • Impugnación temeraria → costas + multa 120-600 €.' "

            "(B) Sub-bloque header rojo 'PERICIAL (RDL 6/2023)' y bullets: '• Dictámenes anunciados en escritos rectores.   • Aporte en 30 DÍAS desde demanda/contestación.   • Control: tacha (perito parte) / recusación (judicial).' "

            "(C) Sub-bloque header dorado 'TESTIFICAL + RECONOCIMIENTO JUDICIAL' y texto: 'Valoración por reglas de SANA CRÍTICA.' "

            "Lexi inferior izquierda con lupa examinando un documento. "
            "Iconos: escritura notarial, perito con maleta, lupa. "
            + ESTILO_BASE
        ),
    },
    8: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 8 — BLOQUE 5. Fondo crema-pergamino. Badge circular dorado '5'. Título: 'SISTEMA DE RECURSOS'. Badge verde 'ALTO RENDIMIENTO'. "

            "Centro: pizarra dividida en 3 sub-bloques: "

            "(A) Sub-bloque header verde 'APELACIÓN (RDL 6/2023)' y bullets: '• Directamente ante la AUDIENCIA PROVINCIAL.   • Elude juzgado de instancia (agilización).   • Costas: principio de VENCIMIENTO OBJETIVO.' "

            "(B) Sub-bloque header rojo 'CASACIÓN' y bullets: '• Sala de lo Civil del TRIBUNAL SUPREMO.   • Tras fijar fecha de fallo: ❌ NO cabe desistimiento del recurso.' "

            "(C) Sub-bloque header dorado 'COSA JUZGADA' y bullets: '• FORMAL: inimpugnable en el mismo proceso.   • MATERIAL: impide nuevos procesos sobre la misma controversia.' "

            "Lexi inferior izquierda con peluca de juez y mazo. "
            "Iconos: edificio Audiencia Provincial, mazo gigante, sello 'FIRME'. "
            + ESTILO_BASE
        ),
    },
    9: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 9 — BLOQUE 6. Fondo crema-pergamino. Badge circular dorado '6'. Título: 'EJECUCIÓN + CAUTELARES'. Badge verde 'ALTO RENDIMIENTO'. "

            "Centro: pizarra dividida en 3 sub-bloques: "

            "(A) Sub-bloque header verde 'PRINCIPIO IUDEX A QUO' y texto: 'Ejecuta el MISMO tribunal que conoció en 1ª instancia.' "

            "(B) Sub-bloque header rojo 'EJECUCIÓN PROVISIONAL' y texto: 'Acatamiento VOLUNTARIO en 20 días → SIN costas.' "

            "(C) Sub-bloque header dorado 'CAUTELARES EN ABUSIVIDAD (RDL 6/2023)' y bullets: '• Tribunal puede imponer cautelares AUTÓNOMAS.   • SIN requerir caución.   • Al suspender por cuestión prejudicial civil (Art. 43 LEC).   • Protección efectiva del consumidor.' "

            "Lexi inferior izquierda con candado dorado en una garra y un cartel 'EMBARGADO' en la otra. "
            "Iconos: candado, sello rojo 'CAUTELAR', escudo del consumidor. "
            + ESTILO_BASE
        ),
    },
    10: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 10 — BLOQUE 7. Fondo crema-pergamino. Badge circular dorado '7'. Título: 'PROCESOS ESPECIALES'. Badge verde 'ALTO RENDIMIENTO'. "

            "Centro: pizarra dividida en 2 sub-bloques grandes: "

            "(A) Sub-bloque header verde 'MONITORIO' y bullets: '• Reclamación rápida de deudas.   • Postulación NO obligatoria en petición inicial.   • Uso masivo en la práctica.' "

            "(B) Sub-bloque header dorado 'PROCEDIMIENTO TESTIGO (Art. 438 bis LEC — RDL 6/2023)' y bullets: '• Para litigiosidad MASIVA (condiciones generales contratación).   • Suspende demandas IDÉNTICAS.   • Hasta resolver un caso testigo.   • La sentencia firme EXTIENDE efectos a procesos pausados.' "

            "Lexi inferior izquierda con un megáfono y una pila de demandas idénticas. "
            "Iconos: billetes que vuelan, pila de demandas con flecha. "
            + ESTILO_BASE
        ),
    },
    # ====== BISAGRA a PAJA ======
    11: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 11 — BISAGRA. Fondo crema-pergamino. Lexi central con expresión de complicidad, agitando con la garra un montón de tomos polvorientos como rechazándolos. "
            "Bloque rojo gigante centrado con texto blanco bold mayúsculas: 'AHORA LA PAJA'. "
            "Debajo, texto marrón oscuro: '5 bloques que JAMÁS deberías memorizar al 100%. Te roban horas y casi nunca dan puntos 👇'. "
            "Decoración: papelera con tomos saliendo, cruz roja gigante translúcida al fondo, reloj de arena vacío. "
            + ESTILO_BASE
        ),
    },
    # ====== 5 BLOQUES PAJA ======
    12: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 12 — PAJA 1+2. Fondo crema-pergamino. Badges circulares rojos GIGANTES con número '1' y '2' al inicio de cada bloque. "
            "Título centrado rojo: 'BLOQUES BAJO RENDIMIENTO'. "

            "Centro: pizarra dividida en 2 sub-bloques grandes: "

            "(A) Sub-bloque header rojo 'PAJA 1 — TEORÍA GENERAL DEL PROCESO' y texto: 'Principios: dispositivo · aportación parte · preclusión · impulso · contradicción · igualdad de armas. Definición puramente dogmática. ❌ Casi nunca da puntos.' "

            "(B) Sub-bloque header rojo 'PAJA 2 — CUESTIONES PREJUDICIALES (Arts. 40-43 LEC)' con sub-bloque dorado interior '⚠️ ÚNICO TIP CLAVE': 'PENAL → SIEMPRE suspende civil (devolutivo y suspensivo). No penal → solo si las partes acuerdan o ley lo exige. Europea → obligatoria si se plantea de oficio. El resto: paja.' "

            "Lexi inferior izquierda mirando con cara de aburrimiento un tocho gordo. "
            "Iconos: papelera dorada con paja saliendo, reloj de arena lento. "
            + ESTILO_BASE
        ),
    },
    13: {
        "refs": [LEXI_FRONTAL, DV_LOGO],
        "prompt": (
            "SLIDE 13 — PAJA 3+4+5. Fondo crema-pergamino. Badges circulares rojos '3', '4', '5'. Título rojo: 'MÁS BLOQUES PARA SALTARSE'. "

            "Centro: pizarra dividida en 3 sub-bloques: "

            "(A) Sub-bloque header rojo 'PAJA 3 — ACUMULACIÓN DE PROCESOS (Arts. 79-98 LEC)' y bullets: '• Antigüedad: tribunal más antiguo asume competencia.   • Por fecha de presentación.   • NO suspende salvo pendencia de sentencia.   • Relevancia en test = MÍNIMA.' "

            "(B) Sub-bloque header rojo 'PAJA 4 — SUCESIÓN PROCESAL (Arts. 16-17 LEC)' y bullets: '• Mortis causa o inter vivos.   • Si transmisión perjudica gravemente otra parte → NO procede sucesión.' "

            "(C) Sub-bloque header rojo 'PAJA 5 — MODOS ANORMALES DE TERMINACIÓN' y bullets: '• Renuncia (derecho material) = sentencia absolutoria + cosa juzgada.   • Desistimiento (procedimiento) = permite reinterponer.   • Caducidad: 2 años 1ª instancia, 1 año 2ª/extraordinarios.' "

            "Lexi inferior izquierda con cara de 'next' tirando los tomos a una caja de cartón. "
            "Iconos: caja de cartón, libros con flecha hacia papelera. "
            + ESTILO_BASE
        ),
    },
    # ====== PROMESA PRODUCTO + CTA ======
    14: {
        "refs": [LEXI_ESTUDIA, DV_LOGO],
        "prompt": (
            "SLIDE 14 — PROMESA PRODUCTO. Fondo crema-pergamino con halos dorados radiantes muy intensos. "
            "Lexi central sosteniendo con orgullo un MANUAL gigante brillante con título visible 'MANUAL DE PROCESAL CIVIL — DERECHO VIRTUAL', el manual emite glow dorado intenso, partículas doradas, rayos de luz cinematográficos. "

            "Encima del manual, banner dorado redondeado con texto navy bold mayúsculas GIGANTE: 'TODO EN 3 HORAS'. "
            "Debajo del manual, texto marrón oscuro: 'Imagina ver TODO lo que cae en Procesal Civil — y el resto de asignaturas — resumido en 3 HORAS. Sin paja. Solo lo que da puntos.' "

            "Iconos: reloj marcando 3:00 con halo, cohete subiendo, medalla de aprobado, libro abierto con check. "
            + ESTILO_BASE
        ),
    },
    15: {
        "refs": [LEXI_SALUDA, DV_LOGO],
        "prompt": (
            "SLIDE 15 — CTA FINAL. Fondo crema-pergamino con vignette cálido. Lexi central-izquierda señalando claramente con la pluma hacia ABAJO (zona de comentarios). "

            "A la derecha, jerarquía vertical de texto: "
            "(1) Pequeño marrón: '¿Quieres acceder a la vista previa GRATIS?' "
            "(2) Mediano marrón bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold mayúsculas: 'MANUAL' "
            "(4) Mediano marrón: 'en los comentarios y te paso el acceso.' "

            "Decoración: flecha dorada gigante apuntando hacia abajo desde 'MANUAL' hacia el espacio del comentario, partículas doradas, halo. "

            "Esquina inferior derecha logo Derecho Virtual y handle '@derechovirtualoficial'. "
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
