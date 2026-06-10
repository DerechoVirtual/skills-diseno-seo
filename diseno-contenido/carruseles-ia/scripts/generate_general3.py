"""
Carrusel DV GUÍA Abogacía — GENERAL 3 (LO 1/2025: MASC + Tribunales de Instancia).
10 slides Lexi + pizarras DENSAS. Datos reales PROMO ABOGACÍA GENERAL 3. NUNCA 'opositor'.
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

OUTPUT_DIR = ROOT / "outputs/2026-06-03-guia-general3"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"; QUALITY = "medium"; MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def edit_with_refs(prompt, refs, key):
    args = ["curl","-s","-X","POST",EDIT_URL,"-H",f"Authorization: Bearer {key}",
            "-F",f"model={MODEL}","-F",f"prompt={prompt[:4000]}","-F",f"size={SIZE}","-F",f"quality={QUALITY}","-F","n=1"]
    for p in refs: args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time","400"])
    t0=time.time(); r=subprocess.run(args,capture_output=True,timeout=450)
    if r.returncode!=0: sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:400]}")
    print(f"[ok {time.time()-t0:.1f}s]")
    data=json.loads(r.stdout.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {json.dumps(data['error'])[:500]}")
    return data["data"][0]["b64_json"]


ESTILO = (
    " ESTILO CANÓNICO Derecho Virtual: fondo crema-pergamino #F5EBD8 textura papel, infografía educativa DENSA en bloques. "
    "Búho LEXI (primera imagen adjunta — cartoon Pixar, plumas marrones, lentes redondas, pluma de oca) integrado. "
    "Tipografía sans-serif limpia ULTRA-LEGIBLE en español sin erratas, texto denso pero claro. "
    "Acentos: marrón oscuro #3E2723 títulos, dorado #C9A227, rojo #C0392B alertas, verde #2E7D32 confirmaciones, azul oficial #1B3D7A. "
    "Bloques borde redondeado sombra suave. Iconografía jurídica (balanza, columna jónica, apretón de manos/acuerdo, libros LEC, sello). "
    "Logo Derecho Virtual (última imagen adjunta) esquina inferior derecha + '@derechovirtualoficial'. "
    "PROHIBIDA palabra 'opositor'/'oposición' (son ABOGADOS). Sin watermarks. Premium editorial."
)


SLIDES = {
    1: {"refs":[DV_LOGO], "prompt":(
        "PORTADA cinematográfica DRAMÁTICA institucional para Instagram cuadrado. SIN PERSONAJES. "
        "Fondo crema-pergamino con halos dorados, vignette, partículas, rayos. Decoración: balanza dorada gigante, apretón de manos (acuerdo/MASC), columnas jónicas, libros LEC, sello rojo, calendario '2 JUL'. "
        "Banner superior dorado pequeño texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "
        "Tipografía Black ULTRA-BOLD MAYÚSCULAS centrada: "
        "Línea1 (mediano marrón): 'EXAMEN DE ABOGACÍA' "
        "Línea2 (GIGANTE marrón #3E2723 relieve+glow): '5 PREGUNTAS QUE NO TE ESPERAS' "
        "Línea3 (mediano dorado bold): 'y que caen el 2 de julio · Reforma LO 1/2025' "
        "Badge sup-izq dorado: 'GENERAL III'. Esquina inf-der logo DV + '@derechovirtualoficial'. " + ESTILO)},

    2: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 2 cómic. Fondo crema-pergamino. Lexi (búho) IZQUIERDA serio didáctico, pluma señalando. "
        "DERECHA tarjeta pergamino borde dorado texto marrón grande: "
        "'La LO 1/2025 ha cambiado las reglas del juego. Y el examen del 2 de julio va CARGADO de preguntas sobre la reforma.' "
        "Debajo bloque dorado texto navy bold: 'Estas 5 son las que más sorprenden a los que no se han actualizado. Léelas y guarda el post 👇'. "
        "Decoración: libro LO 1/2025, balanza. " + ESTILO)},

    # PILAR 1 — MASC requisito de procedibilidad
    3: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 3 — PUNTO 1. Fondo crema-pergamino. Badge circular dorado GIGANTE '1'. "
        "Título marrón: 'EL MASC COMO REQUISITO DE PROCEDIBILIDAD'. Sub-título dorado: 'Art. 14.1 LO 1/2025 · LA GRAN REVOLUCIÓN'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'Antes podías demandar directamente. Ahora, para que te ADMITAN la demanda en el orden civil, debes acreditar haber INTENTADO negociar antes (MASC: Medios Adecuados de Solución de Controversias).' "
        "(B) header dorado '📊 NO HACE FALTA ACUERDO': 'Solo hay que INTENTARLO de buena fe. No exige llegar a acuerdo, solo acreditar el intento.' "
        "(C) header rojo '⚠️ CONSECUENCIA SI NO LO ACREDITAS': 'No te desestiman la demanda por el fondo: NO te la admiten a trámite. Es un defecto procesal subsanable; el LAJ te inadmite hasta que lo arregles.' "
        "(D) header marrón '💡 EJEMPLO': 'Cliente quiere demandar al vecino por ruidos. Sin adjuntar prueba del intento de negociación → inadmitida hasta subsanar.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 2 — Excepciones al MASC
    4: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 4 — PUNTO 2. Fondo crema-pergamino. Badge circular dorado GIGANTE '2'. "
        "Título marrón: 'EXCEPCIONES AL REQUISITO MASC'. Sub-título dorado: 'Art. 5 LO 1/2025'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ NO NECESITAN MASC PREVIO': 'Procedimientos donde la urgencia o la naturaleza lo impiden.' "
        "(B) header dorado '📊 SUPUESTOS TASADOS': 'Solicitud de medidas cautelares previas (urgencia + efecto sorpresa). Tutela judicial de derechos fundamentales. Materias indisponibles. Monitorio europeo. Procesos con la Administración (no MASC privado).' "
        "(C) header rojo '⚠️ TRAMPA': 'Si la materia es indisponible o hay medidas cautelares, NO hace falta MASC. Pero en la reclamación civil ordinaria entre particulares, SÍ es obligatorio.' "
        "(D) header marrón '💡 CLAVE': 'Memoriza el listado de excepciones: es donde el examen pone la trampa.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 3 — Tribunales de Instancia
    5: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 5 — PUNTO 3. Fondo crema-pergamino. Badge circular dorado GIGANTE '3'. "
        "Título marrón: 'LOS TRIBUNALES DE INSTANCIA'. Sub-título dorado: 'Art. 4 LOPJ · Nueva estructura 2025'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ CAMBIA': 'Desaparecen los Juzgados unipersonales tradicionales. Se sustituyen por TRIBUNALES DE INSTANCIA organizados en SECCIONES (Civil, Penal, Instrucción, Familia, Mercantil, Social...).' "
        "(B) header dorado '📊 NUEVA NOMENCLATURA': 'Donde decías Juzgado de Primera Instancia → Sección Civil del Tribunal de Instancia. Juzgado de lo Penal → Sección de lo Penal.' "
        "(C) header rojo '⚠️ TRAMPA DEL EXAMEN': 'El examen te dará el nombre ANTIGUO o el NUEVO para confundirte. Asocia: misma competencia, distinta etiqueta.' "
        "(D) header marrón '💡 CLAVE': 'Un único Tribunal de Instancia por partido judicial, dividido en secciones especializadas.' "
        "Lexi pequeño esquina inf-izq con edificio judicial. " + ESTILO)},

    # PILAR 4 — MASC y costas
    6: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 6 — PUNTO 4. Fondo crema-pergamino. Badge circular dorado GIGANTE '4'. "
        "Título marrón: 'MASC Y COSTAS: EL CASTIGO POR NO NEGOCIAR'. Sub-título dorado: 'Art. 14 LO 1/2025'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'El MASC cambia las reglas de las costas. Aunque GANES el juicio, si te negaste a acudir al MASC previo sin justificación, NO cobrarás costas.' "
        "(B) header rojo '⚠️ Y VA MÁS ALLÁ': 'Incluso te pueden IMPONER las costas a ti, el ganador, si rechazaste injustificadamente una oferta razonable de la otra parte.' "
        "(C) header dorado '📊 CLAVE PROCESAL': 'El juez valora la conducta de las partes ante el MASC al decidir las costas. La buena fe negociadora ahora puntúa.' "
        "(D) header marrón '💡 CONSEJO': 'Documenta SIEMPRE el intento (burofax/correo certificado) y la respuesta. Es tu escudo en costas.' "
        "Lexi pequeño esquina inf-izq con monedas/balanza. " + ESTILO)},

    # PILAR 5 — Modalidades MASC + acreditación (la última)
    7: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 7 — PUNTO 5, LA ÚLTIMA. Fondo crema-pergamino halos dorados intensos. Badge circular ROJO GIGANTE '5' con estrella. "
        "Título marrón: 'MODALIDADES DE MASC Y CÓMO ACREDITARLO'. Sub-título dorado: 'LA QUE MÁS FALLAN'. "
        "Pizarra blanca borde rojo DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ MODALIDADES VÁLIDAS': 'Negociación directa (entre partes o sus abogados), Mediación (con mediador neutral), Derecho colaborativo (compromiso de no litigar), Conciliación.' "
        "(B) header rojo BOLD '⚠️ EL ERROR QUE TODOS COMETEN': 'Creen que hace falta un MEDIADOR OFICIAL. ¡NO! La negociación directa entre abogados también vale como requisito si se acredita.' "
        "(C) header dorado '📊 CÓMO SE ACREDITA': 'Burofax, correo certificado o email con acuse + guardar la propuesta realizada. Basta con probar el intento de buena fe.' "
        "(D) header marrón '💡 CLAVE': 'No necesitas acuerdo NI mediador profesional. Necesitas PRUEBA del intento. Eso es lo que pide el examen.' "
        "Lexi señalando con énfasis. " + ESTILO)},

    8: {"refs":[LEXI_ESTUDIA,DV_LOGO], "prompt":(
        "SLIDE 8 — Hay más. Fondo crema-pergamino halos dorados. Lexi IZQUIERDA con libro grueso glow dorado, cómplice. "
        "DERECHA banner dorado GIGANTE texto navy bold: '⚠️ ESTO SON SOLO 5'. "
        "Debajo tarjeta pergamino borde dorado texto marrón: 'La guía completa de la reforma LO 1/2025 incluye: plazos del nuevo proceso, conciliación registral y notarial, acta de la negociación, honorarios del tercero neutral, efectos sobre la prescripción y la caducidad…' "
        "Bloque dorado: 'Todo con artículos + preguntas reales 2025.' Decoración: fichas numeradas. " + ESTILO)},

    9: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 9 — La guía. Fondo crema-pergamino halos dorados. Lexi izquierda bombilla + libro glow dorado. "
        "DERECHA lista checks verdes texto marrón bold: '✅ Reforma LO 1/2025 completa  ✅ MASC y Tribunales de Instancia  ✅ Artículos clave  ✅ Preguntas REALES 2025  ✅ Trampas + análisis  ✅ Simulacros'. "
        "Banner dorado: 'Es 100% GRATIS.' Decoración: medalla, sello GRATIS. " + ESTILO)},

    10: {"refs":[LEXI_SALUDA,DV_LOGO], "prompt":(
        "SLIDE 10 — CTA. Fondo crema-pergamino halos dorados RADIANTES, partículas. Lexi IZQUIERDA sonríe señalando ABAJO. "
        "DERECHA jerarquía: (1) pequeño marrón '¿Quieres dominar TODA la reforma LO 1/2025 para el 2 de julio?' "
        "(2) mediano marrón bold mayús 'COMENTA LA PALABRA' "
        "(3) BLOQUE DORADO redondeado GIGANTE texto navy bold ULTRA-GRANDE: 'GUÍA' "
        "(4) mediano marrón 'en los comentarios y te paso la guía detallada con todo.' "
        "FLECHA dorada GIGANTE hacia abajo desde GUÍA con halo. Esquina inf-der logo DV + '@derechovirtualoficial'. " + ESTILO)},
}


def main():
    p=argparse.ArgumentParser(); p.add_argument("--slide-id",type=int,required=True); args=p.parse_args()
    OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
    out=OUTPUT_DIR/f"slide-{args.slide_id:02d}.png"; cfg=SLIDES[args.slide_id]; key=api_key()
    print(f"[slide {args.slide_id}] prompt={len(cfg['prompt'])} chars, refs={len(cfg['refs'])}")
    out.write_bytes(base64.b64decode(edit_with_refs(cfg["prompt"],[Path(p) for p in cfg["refs"]],key)))
    print(f"[saved] {out}")


if __name__=="__main__": main()
