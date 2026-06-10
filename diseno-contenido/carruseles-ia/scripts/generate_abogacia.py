"""
Carrusel DV "Examen Abogacía 2/07/2026" — 10 slides institucional + 3 tips + formación DV + CTA.
Programar para lunes 25/05/2026 14:00 Madrid.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
UNED_LOGO = ROOT / "assets/uned_logo.png"
DV_MOCKUP = ROOT / "assets/dv_abogacia_mockup.jpg"

OUTPUT_DIR = ROOT / "outputs/2026-05-25-abogacia"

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
    " ESTILO CANÓNICO Derecho Virtual con TONO INSTITUCIONAL OFICIAL: "
    "fondo crema-pergamino #F5EBD8 con textura sutil de papel envejecido y sombras suaves marrones. "
    "Layout de infografía educativa estructurada en bloques densos con MUCHO texto. "
    "Tipografía sans-serif limpia, ultra-legible, en español sin erratas. Texto denso pero claramente legible. "
    "Colores de acento: marrón oscuro #3E2723 para títulos, dorado #C9A227, rojo #C0392B para alertas, verde #2E7D32 para confirmaciones, azul oficial #1B3D7A para elementos institucionales. "
    "Bloques con borde redondeado, sombra suave. "
    "Iconografía oficial: escudo de España estilizado, balanza dorada, columna jónica, mazo, plumas oficiales, sellos. "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño en la esquina inferior derecha + handle '@derechovirtualoficial'. "
    "NUNCA texto en otro idioma. Sin watermarks. Aspecto premium editorial INSTITUCIONAL."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA OFICIAL =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica INSTITUCIONAL OFICIAL para Instagram cuadrado. SIN PERSONAJES. "
            "Fondo crema-pergamino con textura RICA tipo papel oficial, halos dorados radiantes, partículas doradas finas, vignette suave marrón. "

            "Composición CENTRADA. Elementos decorativos institucionales: ESCUDO DE ESPAÑA estilizado (corona + cuarteles + pilares de Hércules) dorado al fondo difuminado, "
            "BALANZA DE LA JUSTICIA dorada gigante con halo, COLUMNAS JÓNICAS doradas a los lados, sello lacrado rojo oficial, pluma de oca y tintero, "
            "papeles enrollados con cintas doradas, mazo de juez. "

            "Banda superior horizontal pequeña azul oficial #1B3D7A con texto blanco bold: "
            "'OFICIAL · MINISTERIO DE JUSTICIA · GOBIERNO DE ESPAÑA'. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (mediano marrón): 'EXAMEN DE' "
            "Línea 2 (GIGANTE marrón oscuro #3E2723 con relieve dramático): 'ABOGACÍA 2026' "
            "Línea 3 (banner dorado con texto navy bold): '⚖️ 2 DE JULIO · 9:00h · ONLINE (UNED)' "
            "Línea 4 (mediano marrón): 'Todo lo que necesitas saber + 3 tips para aprobar.' "

            "Esquina superior izquierda: badge azul circular con texto blanco bold: 'Orden PJC/298/2026'. "
            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) y handle '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 2 — FUENTE OFICIAL + LISTAS DEFINITIVAS =====
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 2 — Fuente oficial. Fondo crema-pergamino oficial. SIN PERSONAJES. "
            "Encabezado superior banner azul oficial #1B3D7A con texto blanco bold: '📜 FUENTE OFICIAL'. "

            "Centro: tarjeta pergamino con borde dorado y sombra, contenido denso en marrón oscuro perfectamente legible: "

            "Línea principal bold marrón: 'Resolución de la Dirección General para la Eficiencia del Servicio Público de Justicia' "
            "Sub-línea: 'firmada por Verónica Ollé Sesé, publicada el 22/05/2026.' "

            "Bloque dorado pequeño con icono ⚖️: 'Convocatoria: Orden PJC/298/2026, de 24 de marzo.' "

            "Bloque verde con check ✅: 'Las LISTAS DEFINITIVAS de admitidos y excluidos ya están publicadas en mjusticia.gob.es' "

            "Bloque rojo de aviso ⚠️: 'Si NO subsanaste el error en plazo → te tienen por DESISTIDO. No te presentas al examen.' "

            "Bloque marrón inferior pequeño 📨: 'Recurso de alzada: 1 mes desde la publicación, ante la Secretaría General para la Innovación.' "

            "Decoración lateral: escudo España pequeño, sello oficial rojo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 3 — CALENDARIO COMPLETO =====
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 3 — Calendario. Fondo crema-pergamino. SIN PERSONAJES. "
            "Título grande marrón oscuro centrado bold mayúsculas: '📅 TUS 5 FECHAS CRÍTICAS'. "

            "Centro: pizarra blanca con sombra y borde dorado, conteniendo 5 BLOQUES verticales perfectamente legibles, cada uno con icono, fecha destacada y texto descriptivo: "

            "(1) 🔑 BLOQUE 1 — '25 jun → 1 jul: SOLICITUD DEL CÓDIGO DE ACCESO' "
            "Texto pequeño: 'Entra en entrada.aulavirtualexamenes.es, mete tu email del Ministerio, pulsa Solicitar código. Te llega por mail. CONSÉRVALO — sin él NO entras el día D.' "

            "(2) 🧪 BLOQUE 2 — '26 jun: EXAMEN DEMO OFICIAL' "
            "Texto pequeño: 'Mismo horario que el real (9:00-12:15h). Practica con la plataforma.' "

            "(3) 🎯 BLOQUE 3 — '29 y 30 jun (hasta 20:00h): FASE MOCK' "
            "Texto pequeño: 'Acceso LIBRE al examen de prueba. Cuantas veces quieras. Para familiarizarte. NO se corrige.' "

            "(4) ⚖️ BLOQUE 4 — '2 JULIO 2026: EXAMEN REAL' (destacado en dorado/rojo bold GIGANTE) "

            "(5) 📥 BLOQUE 5 — '3 jul: Descarga de tu examen + certificado de realización' "

            "Decoración: calendario al fondo difuminado con la semana marcada en rojo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 4 — EL DÍA DEL EXAMEN MINUTO A MINUTO =====
    4: {
        "refs": [UNED_LOGO, DV_LOGO],
        "prompt": (
            "SLIDE 4 — Día del examen. Fondo crema-pergamino. SIN PERSONAJES. "
            "Encabezado banner azul oficial con texto blanco bold: '⏰ DÍA 2 DE JULIO — MINUTO A MINUTO'. "

            "Centro: timeline vertical con 5 bloques horizontales conectados por línea dorada vertical: "

            "🕘 BLOQUE 1: '9:00h peninsular → llamamiento ÚNICO. No llegues tarde. Si no estás conectado, fuera.' "

            "📝 BLOQUE 2 (banner verde): '9:00 - 11:00h · 1ª PARTE — Materias Comunes' "
            "Sub-texto: 'Deontología · Asistencia jurídica gratuita · Plazos procesales · Ética profesional. ~50 preguntas tipo test.' "

            "⏸️ BLOQUE 3 (banner marrón): '11:00 - 11:15h · 15 minutos de DESCANSO' "

            "📝 BLOQUE 4 (banner verde): '11:15 - 12:15h · 2ª PARTE — Materias Específicas' "
            "Sub-texto: '25 preguntas de tu rama elegida (Civil-Mercantil / Penal / Laboral / Administrativo).' "

            "🎓 BLOQUE 5 (banner dorado, con logo UNED — primera imagen adjunta — integrado al lado): 'Plataforma: AVEX de la UNED. 📷 Webcam ACTIVA todo el examen (obligatorio).' "

            "Decoración: reloj de pared a la derecha, sello rojo 'OBLIGATORIO' en la mención de webcam. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 5 — REQUISITOS TÉCNICOS =====
    5: {
        "refs": [UNED_LOGO, DV_LOGO],
        "prompt": (
            "SLIDE 5 — Requisitos técnicos. Fondo crema-pergamino. SIN PERSONAJES. "
            "Título grande marrón oscuro bold mayúsculas: '💻 REQUISITOS TÉCNICOS'. "
            "Sub-título azul oficial: 'Lo que necesitas para no quedarte fuera el día del examen.' "

            "Centro: GRID 2x2 de tarjetas pergamino con borde dorado y sombra, cada una con icono y texto: "

            "Tarjeta 1 (verde ✅): 'CUALQUIER DISPOSITIVO con internet (PC, portátil, tablet).' "
            "Tarjeta 2 (rojo ⚠️): 'WEBCAM OBLIGATORIA activa durante TODA la prueba.' "
            "Tarjeta 3 (verde ✅): 'CONEXIÓN ESTABLE. Si se cae internet → reconectas con tu código.' "
            "Tarjeta 4 (banner dorado con logo UNED — primera imagen adjunta — integrado): 'Plataforma AVEX — Aula Virtual de Exámenes UNED.' "

            "Debajo, bloque azul oficial con texto blanco bold: "
            "'⚠️ PRE-REQUISITO IMPRESCINDIBLE: tener tu código de acceso (solicítalo del 25 jun al 1 jul).' "

            "Bloque dorado inferior con texto navy bold: "
            "'💡 RECOMENDACIÓN: prueba la plataforma el 26 jun (demo) y 29-30 jun (mock). Si vas a hacer el examen desde un sitio nuevo, conéctate antes desde ahí.' "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 6 — TIP 1: NO EMPOLLES EL VADEMECUM =====
    6: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 6 — TIP 1. Fondo crema-pergamino. SIN PERSONAJES. "
            "Encabezado banner rojo bold con texto blanco mayúsculas: '❌ TIP 1 — EL ERROR DE LA MAYORÍA'. "

            "A la izquierda: pizarra con texto detallado marrón oscuro bold: "
            "'Pasa todos los años. Coges el vademécum oficial (~900 páginas), empiezas por el Tema 1, y a las 6 semanas vas por el bloque 4 de 12. "
            "Llegas al examen con el 30% del temario y rezando para que te toquen tus temas. Y casi nunca te tocan. Resultado: suspenso.' "

            "A la derecha: pizarra verde con header '✅ LA VERDAD': "
            "Texto bold: 'El 80% del examen sale del 20% del temario.' "

            "Debajo, lista de bloques que CAEN SÍ O SÍ con porcentajes destacados: "
            "• Deontología y ética profesional = 15-20% del examen (cae siempre) "
            "• Procesal civil + procesal penal + procesal laboral ≈ 30% más "
            "• Asistencia jurídica gratuita: 4-6 preguntas garantizadas "

            "Bloque dorado pequeño con texto navy bold: "
            "'Si te enfocas SOLO en estos bloques + tu materia específica, ya tienes el 60-70% del examen dominado.' "

            "Decoración: balanza al fondo, calculadora con %, libro abierto con marcas. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 7 — TIP 2: TESTS =====
    7: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 7 — TIP 2. Fondo crema-pergamino. SIN PERSONAJES. "
            "Encabezado banner verde bold con texto blanco mayúsculas: '🎯 TIP 2 — TESTS, TESTS Y MÁS TESTS'. "

            "Centro: pizarra densa con bloques: "

            "Bloque 1 marrón: 'El examen es 100% tipo TEST. 75 preguntas comunes + 25 específicas.' "

            "Bloque 2 dorado: 'Cada test bien hecho = entrenamiento real. No vale leerse el manual y pensar que lo sabes. Si no lo has practicado en formato pregunta, NO lo dominas.' "

            "Bloque 3 rojo gigante destacado: "
            "'📊 Lo mínimo viable antes del 2 de julio: 1.500 - 2.000 preguntas resueltas.' "

            "Bloque 4 verde con icono 💡: 'PISTA DE ORO: los exámenes oficiales de 2018-2025 están públicos. Las preguntas se REPITEN en patrón. Algunos enunciados son LITERALES de años anteriores con 1 palabra cambiada.' "

            "Bloque 5 dorado calendario: "
            "'📅 ESTRUCTURA TU MES:' "
            "• Primeras 3 semanas → TESTS POR TEMA (consolidar) "
            "• Última semana → SIMULACROS CRONOMETRADOS completos "

            "Decoración: pila de exámenes con check verde, cronómetro. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 8 — TIP 3: SOLO LO QUE CAE =====
    8: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 8 — TIP 3. Fondo crema-pergamino. SIN PERSONAJES. "
            "Encabezado banner dorado bold con texto navy mayúsculas: '🔥 TIP 3 — REPASA SOLO LO QUE SABES QUE CAE'. "

            "Centro: pizarra con bloques densos: "

            "Bloque 1 destacado con número 60% gigante: 'El 60% de las preguntas vienen siempre de los mismos 8-10 bloques. El resto se reparte entre cosas raras que ni vale la pena estudiar.' "

            "Bloque 2 verde con header bold: '✅ ÚLTIMAS 2 SEMANAS — cero temario nuevo. SOLO:' "
            "Lista: "
            "• Simulacros cronometrados completos (1-2 por día) "
            "• Repaso de FALLOS en cuaderno propio "
            "• Deontología a cuchara (es lo que más cae y lo que más cuesta) "

            "Bloque 3 marrón: "
            "'🌙 EL DÍA ANTERIOR: dormir 8 horas. Cero alcohol. Cero amigos pidiendo cervezas. Repaso ligero del cuaderno de fallos y a la cama.' "

            "Bloque 4 rojo aviso bold: "
            "'🚫 NO sirve: leer el vademécum a 3 días del examen. Has llegado tarde si haces eso.' "

            "Decoración: cuaderno con anotaciones, reloj corriendo, X roja sobre vademécum gordo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 9 — FORMACIÓN DV =====
    9: {
        "refs": [DV_MOCKUP, DV_LOGO],
        "prompt": (
            "SLIDE 9 — Formación DV. Fondo crema-pergamino con halos dorados intensos. SIN PERSONAJES. "
            "Título grande marrón oscuro bold mayúsculas: '📚 FORMACIÓN DV — ACCESO A LA ABOGACÍA'. "
            "Sub-título dorado: 'Esto es lo que aplicamos en Derecho Virtual para el examen del 2 de julio.' "

            "A la IZQUIERDA: mockup integrado mostrando la primera imagen adjunta (la captura de la formación DV con libros y pantallas) — marco dorado, brillo, sombra premium. "

            "A la DERECHA: lista vertical de 6 elementos con icono verde de check y texto marrón bold: "
            "✅ TODO el vademécum sintetizado en esquemas (sin paja, solo lo que cae) "
            "✅ +3.000 preguntas tipo test de exámenes oficiales 2018-2025 "
            "✅ Simulacros cronometrados con corrección automática "
            "✅ Estadística personal de tus fallos por bloque "
            "✅ Tutorías de dudas y resolución de casos "
            "✅ Acceso a la plataforma desde HOY hasta el examen "

            "Debajo, sello dorado con texto navy bold: '+15.000 abogados APROBADOS respaldan el método.' "

            "Decoración: medalla de aprobado, partículas doradas, balanza al fondo. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 10 — CTA ABOGACÍA =====
    10: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA FINAL. Fondo crema-pergamino con halos dorados radiantes muy intensos, partículas doradas brillantes, vignette cálido, ambiente premium. "
            "SIN PERSONAJES. "

            "Centro de la composición, jerarquía vertical de texto: "
            "(1) Pequeño marrón arriba: '¿Quieres aprobar el examen del 2 de julio?' "
            "(2) Mediano marrón bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'ABOGACÍA' "
            "(4) Mediano marrón: 'en los comentarios y te pasamos:' "

            "Lista debajo con checks verdes: "
            "✅ TODA la información de la formación "
            "✅ Acceso a una PRUEBA GRATUITA de la plataforma "

            "Reloj con cuenta regresiva pequeño con texto rojo bold: "
            "'⏰ Solo quedan 38 DÍAS para el examen.' "

            "Bloque marrón pequeño abajo: "
            "'El momento de empezar es AHORA. No la semana antes.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque ABOGACÍA con halo brillante. "

            "Esquina inferior derecha: logo Derecho Virtual y handle '@derechovirtualoficial'. "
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
