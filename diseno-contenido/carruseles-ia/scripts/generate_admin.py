"""
Carrusel DV GUÍA Abogacía — ADMINISTRATIVO. 10 slides Lexi + pizarras DENSAS.
Datos reales PROMO ABOGACÍA ADMINISTRATIVO. NUNCA 'opositor'.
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

OUTPUT_DIR = ROOT / "outputs/2026-06-05-guia-admin"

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
    "Bloques borde redondeado sombra suave. Iconografía administrativa (balanza, edificio Administración/ministerio, sello oficial, expediente, reloj, columna jónica). "
    "Logo Derecho Virtual (última imagen adjunta) esquina inferior derecha + '@derechovirtualoficial'. "
    "PROHIBIDA palabra 'opositor'/'oposición' (son ABOGADOS). Sin watermarks. Premium editorial."
)


SLIDES = {
    1: {"refs":[DV_LOGO], "prompt":(
        "PORTADA cinematográfica DRAMÁTICA institucional para Instagram cuadrado. SIN PERSONAJES. "
        "Fondo crema-pergamino con halos dorados, vignette, partículas, rayos. Decoración: balanza dorada, edificio de la Administración, sello oficial rojo, expedientes apilados, columnas jónicas, calendario '2 JUL'. "
        "Banner superior dorado pequeño texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "
        "Tipografía Black ULTRA-BOLD MAYÚSCULAS centrada: "
        "Línea1 (mediano marrón): 'EXAMEN DE ABOGACÍA · ADMINISTRATIVO' "
        "Línea2 (GIGANTE marrón #3E2723 relieve+glow): '5 PREGUNTAS CLAVE' "
        "Línea3 (mediano dorado bold): 'que deciden tu APTO el 2 de julio' "
        "Línea4 (banner ROJO redondeado texto blanco bold): '⚠️ OJO A LA ÚLTIMA' "
        "Badge sup-izq dorado: 'CONTENCIOSO'. Esquina inf-der logo DV + '@derechovirtualoficial'. " + ESTILO)},

    2: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 2 cómic. Fondo crema-pergamino. Lexi (búho) IZQUIERDA serio didáctico, pluma señalando. "
        "DERECHA tarjeta pergamino borde dorado texto marrón grande: "
        "'Administrativo es la parte donde más gente cae por los PLAZOS y los SILENCIOS. Son preguntas de detalle puro.' "
        "Debajo bloque dorado texto navy bold: 'Estas 5 caen año tras año. La 5ª la falla casi todo el mundo. Léela hasta el final 👇'. "
        "Decoración: expediente con sello, reloj. " + ESTILO)},

    # PILAR 1 — Doble silencio
    3: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 3 — PUNTO 1. Fondo crema-pergamino. Badge circular dorado GIGANTE '1'. "
        "Título marrón: 'EL DOBLE SILENCIO ADMINISTRATIVO'. Sub-título dorado: 'Art. 24.1 LPAC (Ley 39/2015)'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'Si la Administración no contesta a tu solicitud (silencio NEGATIVO) y recurres en ALZADA, y tampoco te contestan al recurso… el silencio se vuelve POSITIVO.' "
        "(B) header dorado '📊 LA REGLA': 'Es una sanción a la Administración por no contestar DOS VECES. Silencio del recurso de alzada contra una desestimación presunta = estimatorio.' "
        "(C) header rojo '⚠️ EXCEPCIONES': 'No aplica si una norma con rango de ley o de Derecho de la UE establece lo contrario, ni en procedimientos de impugnación de actos.' "
        "(D) header marrón '💡 CLAVE': 'Primer silencio negativo + segundo silencio (alzada) = POSITIVO. Es la trampa estrella.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 2 — Recurso especial contratación
    4: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 4 — PUNTO 2. Fondo crema-pergamino. Badge circular dorado GIGANTE '2'. "
        "Título marrón: 'RECURSO ESPECIAL EN CONTRATACIÓN'. Sub-título dorado: 'Ley 9/2017 LCSP'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ ES': 'El recurso estrella en contratos del sector público. Potestativo y GRATUITO, ante un Tribunal Administrativo especializado (no ante el juez).' "
        "(B) header dorado '📊 EFECTO CLAVE': 'La interposición contra el acto de adjudicación DEJA EN SUSPENSO automáticamente la formalización del contrato.' "
        "(C) header rojo '⚠️ UMBRALES': 'Procede en contratos por encima de los umbrales (obras, suministros, servicios). Plazo: 15 días hábiles.' "
        "(D) header marrón '💡 EJEMPLO (2025)': 'Recurso contra adjudicación de un contrato → queda EN SUSPENSO hasta resolver.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 3 — Medidas cautelarísimas
    5: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 5 — PUNTO 3. Fondo crema-pergamino. Badge circular dorado GIGANTE '3'. "
        "Título marrón: 'MEDIDAS CAUTELARÍSIMAS'. Sub-título dorado: 'Art. 135 LJCA'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ SON': 'Medidas cautelares adoptadas INAUDITA PARTE (sin oír a la otra parte) por razones de ESPECIAL URGENCIA.' "
        "(B) header dorado '📊 PROCEDIMIENTO EXPRÉS': 'El juez resuelve sin contradicción previa mediante AUTO. Después convoca a las partes en 3 días para ratificar, modificar o levantar la medida.' "
        "(C) header rojo '⚠️ TRAMPA': 'No confundir con las cautelares ordinarias (art. 130, con audiencia). Las cautelarísimas son SIN audiencia previa, solo si hay urgencia extrema.' "
        "(D) header marrón '💡 CLAVE': 'Urgencia + sin oír a la contraparte + ratificación posterior en 3 días.' "
        "Lexi pequeño esquina inf-izq con reloj de urgencia. " + ESTILO)},

    # PILAR 4 — Ejecutividad sanciones
    6: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 6 — PUNTO 4. Fondo crema-pergamino. Badge circular dorado GIGANTE '4'. "
        "Título marrón: 'EJECUTIVIDAD DE LAS SANCIONES'. Sub-título dorado: 'Art. 90 LPAC (Ley 39/2015)'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'Una multa NO es ejecutiva mientras quepa recurso en la propia vía administrativa (alzada/reposición). No tienes que pagar todavía.' "
        "(B) header dorado '📊 CUÁNDO ES EJECUTIVA': 'Cuando se agota la vía administrativa (la sanción pone fin a la vía).' "
        "(C) header rojo '⚠️ EL SALVAVIDAS': 'Aunque sea ejecutiva, si anuncias que vas al juez (contencioso) y PIDES la suspensión, se mantiene en suspenso hasta que el juez decida sobre la medida cautelar.' "
        "(D) header marrón '💡 CLAVE (cayó 2021)': 'Vía administrativa abierta = no ejecutiva. Agotada = ejecutiva, salvo suspensión pedida al contencioso.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 5 — Caducidad procedimiento a instancia de parte (la última)
    7: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 7 — PUNTO 5, LA ÚLTIMA. Fondo crema-pergamino halos dorados intensos. Badge circular ROJO GIGANTE '5' con estrella. "
        "Título marrón: 'CADUCIDAD DEL PROCEDIMIENTO A INSTANCIA DE PARTE'. Sub-título dorado: 'Art. 95 LPAC · LA QUE MÁS FALLAN'. "
        "Pizarra blanca borde rojo DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'En procedimientos iniciados a SOLICITUD del interesado, si se paraliza por causa imputable a ti y no subsanas lo requerido, la Administración te ARCHIVA el expediente por CADUCIDAD a los 3 MESES.' "
        "(B) header rojo BOLD '⚠️ EL GIRO QUE TODOS FALLAN': 'La caducidad por inactividad solo opera en los iniciados A INSTANCIA DE PARTE. En los iniciados DE OFICIO desfavorables, la inactividad lleva a caducidad distinta (art. 25); en los de oficio favorables, a silencio.' "
        "(C) header dorado '📊 PLAZO': '3 MESES de paralización imputable al interesado tras la advertencia.' "
        "(D) header marrón '💡 EJEMPLO': 'Solicitas una licencia, te piden un papel, no lo llevas → a los 3 meses, archivo por caducidad.' "
        "Lexi señalando con énfasis. " + ESTILO)},

    8: {"refs":[LEXI_ESTUDIA,DV_LOGO], "prompt":(
        "SLIDE 8 — Hay más. Fondo crema-pergamino halos dorados. Lexi IZQUIERDA con libro grueso glow dorado, cómplice. "
        "DERECHA banner dorado GIGANTE texto navy bold: '⚠️ ESTO SON SOLO 5'. "
        "Debajo tarjeta pergamino borde dorado texto marrón: 'La guía completa de Administrativo incluye: extensión de efectos de sentencia, plazo del recurso contencioso (2 meses), recurso contra disposiciones generales, responsabilidad patrimonial (art. 32 LRJSP), competencia territorial sancionadora…' "
        "Bloque dorado: 'Todo con artículos + preguntas reales 2021-2025.' Decoración: fichas numeradas. " + ESTILO)},

    9: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 9 — La guía. Fondo crema-pergamino halos dorados. Lexi izquierda bombilla + libro glow dorado. "
        "DERECHA lista checks verdes texto marrón bold: '✅ Todo el contencioso-administrativo  ✅ LPAC + LJCA + LRJSP  ✅ Plazos y silencios  ✅ Preguntas REALES 2021-2025  ✅ Trampas + análisis  ✅ Simulacros'. "
        "Banner dorado: 'Es 100% GRATIS.' Decoración: medalla, sello GRATIS. " + ESTILO)},

    10: {"refs":[LEXI_SALUDA,DV_LOGO], "prompt":(
        "SLIDE 10 — CTA. Fondo crema-pergamino halos dorados RADIANTES, partículas. Lexi IZQUIERDA sonríe señalando ABAJO. "
        "DERECHA jerarquía: (1) pequeño marrón '¿Quieres TODO lo que cae de Administrativo el 2 de julio?' "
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
