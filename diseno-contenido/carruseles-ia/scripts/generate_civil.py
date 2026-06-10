"""
Carrusel DV GUÍA Abogacía — CIVIL Y MERCANTIL. 10 slides Lexi + pizarras DENSAS.
Datos reales PROMO ABOGACÍA CIVIL Y MERCA. NUNCA 'opositor'.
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

OUTPUT_DIR = ROOT / "outputs/2026-06-06-guia-civil"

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
    "Acentos: marrón oscuro #3E2723 títulos, dorado #C9A227, rojo #C0392B alertas, verde #2E7D32 confirmaciones, azul #1B3D7A. "
    "Bloques borde redondeado sombra suave. Iconografía civil-mercantil (balanza, Código Civil, contrato, casa/inmueble, monedas, reloj, columna jónica). "
    "Logo Derecho Virtual (última imagen adjunta) esquina inferior derecha + '@derechovirtualoficial'. "
    "PROHIBIDA palabra 'opositor'/'oposición' (son ABOGADOS). Sin watermarks. Premium editorial."
)


SLIDES = {
    1: {"refs":[DV_LOGO], "prompt":(
        "PORTADA cinematográfica DRAMÁTICA para Instagram cuadrado. SIN PERSONAJES. "
        "Fondo crema-pergamino con halos dorados, vignette, partículas, rayos. Decoración: balanza dorada, Código Civil abierto, contrato con sello, casa/inmueble, monedas, columnas jónicas, calendario '2 JUL'. "
        "Banner superior dorado pequeño texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "
        "Tipografía Black ULTRA-BOLD MAYÚSCULAS centrada: "
        "Línea1 (mediano marrón): 'EXAMEN DE ABOGACÍA · CIVIL Y MERCANTIL' "
        "Línea2 (GIGANTE marrón #3E2723 relieve+glow): '5 PREGUNTAS CLAVE' "
        "Línea3 (mediano dorado bold): 'que deciden tu APTO el 2 de julio' "
        "Línea4 (banner ROJO redondeado texto blanco bold): '⚠️ OJO A LA ÚLTIMA' "
        "Badge sup-izq dorado: 'CIVIL'. Esquina inf-der logo DV + '@derechovirtualoficial'. " + ESTILO)},

    2: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 2 cómic. Fondo crema-pergamino. Lexi (búho) IZQUIERDA serio didáctico, pluma señalando. "
        "DERECHA tarjeta pergamino borde dorado texto marrón grande: "
        "'Civil y Mercantil es la parte más extensa. Pero el examen se repite en los MISMOS plazos y conceptos clave.' "
        "Debajo bloque dorado texto navy bold: 'Estas 5 caen año tras año. La 5ª esconde una trampa que casi todos fallan. Léela hasta el final 👇'. "
        "Decoración: Código Civil, balanza. " + ESTILO)},

    # PILAR 1 — Ejecución título judicial / caducidad 5 años
    3: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 3 — PUNTO 1. Fondo crema-pergamino. Badge circular dorado GIGANTE '1'. "
        "Título marrón: 'PLAZO PARA EJECUTAR LA SENTENCIA'. Sub-título dorado: 'Art. 518 LEC'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'La acción ejecutiva basada en sentencia o resolución judicial CADUCA si no se interpone la demanda ejecutiva en los 5 AÑOS siguientes a la firmeza.' "
        "(B) header dorado '📊 ES CADUCIDAD': 'Plazo de caducidad, no de prescripción. Si dejas pasar 5 años desde que la sentencia es firme, pierdes la ejecución.' "
        "(C) header rojo '⚠️ TRAMPA': 'En la ejecución forzosa NO hay caducidad de la instancia (Art. 239 LEC), aunque sí archivo provisional si no se encuentran bienes. No confundir.' "
        "(D) header marrón '💡 CLAVE': 'Cuenta desde la FIRMEZA de la sentencia. 5 años para pedir su ejecución.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 2 — Mandato actos de dominio
    4: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 4 — PUNTO 2. Fondo crema-pergamino. Badge circular dorado GIGANTE '2'. "
        "Título marrón: 'MANDATO Y ACTOS DE DOMINIO'. Sub-título dorado: 'Art. 1713 CC'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'El mandato concebido en términos generales solo comprende actos de ADMINISTRACIÓN.' "
        "(B) header rojo '⚠️ PARA ACTOS DE DOMINIO': 'Para transigir, enajenar, hipotecar o ejecutar cualquier acto de riguroso dominio se necesita MANDATO EXPRESO.' "
        "(C) header dorado '📊 LA FRONTERA': 'Administrar (cobrar rentas, conservar) = mandato general. Disponer (vender, hipotecar) = mandato expreso.' "
        "(D) header marrón '💡 EJEMPLO': 'Un poder general para administrar un piso NO permite venderlo. Para vender hace falta poder expreso para enajenar.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 3 — Deber solicitar concurso (mercantil)
    5: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 5 — PUNTO 3. Fondo crema-pergamino. Badge circular dorado GIGANTE '3'. "
        "Título marrón: 'DEBER DE SOLICITAR EL CONCURSO'. Sub-título dorado: 'Art. 5 TRLC · MERCANTIL'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'El deudor debe solicitar la declaración de concurso dentro de los 2 MESES siguientes a la fecha en que conoció o debió conocer su estado de INSOLVENCIA ACTUAL.' "
        "(B) header dorado '📊 EL PLAZO': '2 meses desde el conocimiento de la insolvencia. Es uno de los plazos estrella del bloque mercantil.' "
        "(C) header rojo '⚠️ CONSECUENCIA': 'Incumplir el plazo puede llevar a la calificación del concurso como CULPABLE (presunción), con responsabilidad de los administradores.' "
        "(D) header marrón '💡 CLAVE': 'Insolvencia ACTUAL → 2 meses para pedir concurso. La insolvencia inminente es voluntaria, no obligatoria.' "
        "Lexi pequeño esquina inf-izq con monedas. " + ESTILO)},

    # PILAR 4 — Ejecución provisional excepciones
    6: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 6 — PUNTO 4. Fondo crema-pergamino. Badge circular dorado GIGANTE '4'. "
        "Título marrón: 'EJECUCIÓN PROVISIONAL: EXCEPCIONES'. Sub-título dorado: 'Art. 525 LEC'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ REGLA GENERAL': 'Si ganas en primera instancia, puedes pedir la ejecución provisional ya, aunque la otra parte recurra.' "
        "(B) header rojo '⚠️ NO CABE EJECUCIÓN PROVISIONAL EN': 'Sentencias sobre paternidad, maternidad, filiación, nulidad matrimonial, separación, divorcio, capacidad y estado civil.' "
        "(C) header dorado '📊 POR QUÉ': 'Son materias tan delicadas que deshacerlas sería imposible (no puedes divorciar a alguien y luego volver atrás).' "
        "(D) header marrón '💡 PREGUNTA REAL (2021)': 'No es susceptible de ejecución provisional → sentencias de paternidad, filiación, nulidad, separación y divorcio.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 5 — Prescripción acciones (la última)
    7: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 7 — PUNTO 5, LA ÚLTIMA. Fondo crema-pergamino halos dorados intensos. Badge circular ROJO GIGANTE '5' con estrella. "
        "Título marrón: 'PRESCRIPCIÓN DE LAS ACCIONES'. Sub-título dorado: 'Art. 1964 CC · LA QUE MÁS FALLAN'. "
        "Pizarra blanca borde rojo DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ REGLA GENERAL': 'Las acciones PERSONALES sin plazo especial prescriben a los 5 AÑOS desde que pueda exigirse el cumplimiento de la obligación.' "
        "(B) header rojo BOLD '⚠️ LAS TRAMPAS QUE TODOS FALLAN': 'Acción HIPOTECARIA → 20 AÑOS (Art. 1964 CC y 128 LH). Responsabilidad EXTRACONTRACTUAL (daños, accidentes) → 1 AÑO (Art. 1968 CC).' "
        "(C) header dorado '📊 RESUMEN': 'Personales: 5 años. Hipotecaria: 20 años. Extracontractual: 1 año.' "
        "(D) header marrón '💡 PREGUNTA REAL (2025)': 'Plazo de la acción hipotecaria → 20 AÑOS (la excepción del 1964, no los 5 generales). Aquí cae casi todo el mundo.' "
        "Lexi señalando con énfasis. " + ESTILO)},

    8: {"refs":[LEXI_ESTUDIA,DV_LOGO], "prompt":(
        "SLIDE 8 — Hay más. Fondo crema-pergamino halos dorados. Lexi IZQUIERDA con libro grueso glow dorado, cómplice. "
        "DERECHA banner dorado GIGANTE texto navy bold: '⚠️ ESTO SON SOLO 5'. "
        "Debajo tarjeta pergamino borde dorado texto marrón: 'La guía completa de Civil y Mercantil incluye: adquisición a non domino (Art. 464 CC), tercería de dominio, juicio cambiario, división de la herencia, competencia de los Juzgados de lo Mercantil, diligencias preliminares…' "
        "Bloque dorado: 'Todo con artículos + preguntas reales 2021-2025.' Decoración: fichas numeradas. " + ESTILO)},

    9: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 9 — La guía. Fondo crema-pergamino halos dorados. Lexi izquierda bombilla + libro glow dorado. "
        "DERECHA lista checks verdes texto marrón bold: '✅ Todo Civil y Mercantil  ✅ CC + LEC + LSC + TRLC  ✅ Plazos y prescripciones  ✅ Preguntas REALES 2021-2025  ✅ Trampas + análisis  ✅ Simulacros'. "
        "Banner dorado: 'Es 100% GRATIS.' Decoración: medalla, sello GRATIS. " + ESTILO)},

    10: {"refs":[LEXI_SALUDA,DV_LOGO], "prompt":(
        "SLIDE 10 — CTA. Fondo crema-pergamino halos dorados RADIANTES, partículas. Lexi IZQUIERDA sonríe señalando ABAJO. "
        "DERECHA jerarquía: (1) pequeño marrón '¿Quieres TODO lo que cae de Civil y Mercantil el 2 de julio?' "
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
