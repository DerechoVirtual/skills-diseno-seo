"""
Carrusel DV GUÍA Abogacía — PENAL. 10 slides Lexi + pizarras DENSAS (máximo contenido).
5 pilares reales del PDF PROMO ABOGACÍA PENAL. NUNCA 'opositor'. "Ojo a la última".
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

OUTPUT_DIR = ROOT / "outputs/2026-05-31-guia-penal"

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
    "Acentos: marrón oscuro #3E2723 títulos, dorado #C9A227, rojo #C0392B alertas, verde #2E7D32 confirmaciones, negro penal. "
    "Bloques borde redondeado sombra suave. Iconografía penal (balanza, mazo, esposas, código penal, columna jónica). "
    "Logo Derecho Virtual (última imagen adjunta) esquina inferior derecha + '@derechovirtualoficial'. "
    "PROHIBIDA palabra 'opositor'/'oposición' (son ABOGADOS). Sin watermarks. Premium editorial."
)


SLIDES = {
    1: {"refs":[DV_LOGO], "prompt":(
        "PORTADA cinematográfica DRAMÁTICA penal para Instagram cuadrado. SIN PERSONAJES. "
        "Fondo crema-pergamino con halos dorados + toques rojos dramáticos, vignette potente, partículas, rayos. "
        "Decoración penal: balanza dorada gigante, mazo de juez, código penal abierto, esposas metálicas, columnas jónicas, sello rojo. "
        "Banner superior dorado pequeño texto navy bold: '🎁 GUÍA GRATIS · DERECHO VIRTUAL'. "
        "Tipografía Black ULTRA-BOLD MAYÚSCULAS centrada: "
        "Línea1 (mediano marrón): 'EXAMEN DE ABOGACÍA · PENAL' "
        "Línea2 (GIGANTE marrón #3E2723 relieve+glow): 'ESTAS 5 PREGUNTAS' "
        "Línea3 (mediano dorado bold): 'te van a caer el 2 de julio' "
        "Línea4 (banner ROJO redondeado texto blanco bold): '⚠️ OJO A LA ÚLTIMA' "
        "Badge sup-izq dorado: 'PENAL'. Esquina inf-der: logo DV + '@derechovirtualoficial'. " + ESTILO)},

    2: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 2 cómic. Fondo crema-pergamino. Lexi (búho jurista) IZQUIERDA expresión seria didáctica, pluma señalando. "
        "DERECHA tarjeta pergamino borde dorado texto marrón grande: "
        "'En Penal NO se trata de saberte el Código entero. Se trata de CLAVAR las preguntas que SIEMPRE caen.' "
        "Debajo bloque dorado texto navy bold: 'Estas 5 han salido año tras año. La 5ª es la que MÁS gente falla. Léela hasta el final.' "
        "Pequeño abajo: 'Guarda este post 👇'. Decoración: balanza, código penal. " + ESTILO)},

    # PILAR 1 — Clasificación delitos por pena (DENSO)
    3: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 3 — PUNTO 1. Fondo crema-pergamino. Badge circular dorado GIGANTE '1'. "
        "Título marrón: 'CLASIFICACIÓN DE DELITOS POR LA PENA'. Sub-título dorado: 'Art. 13 y 33 CP · LA PREGUNTA Nº1'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'Te dan un delito y su pena abstracta. Debes clasificarlo: grave / menos grave / leve.' "
        "(B) header dorado '📊 ESQUEMA DE UMBRALES': 'PRISIÓN: +5 años=GRAVE · 3 meses-5 años=MENOS GRAVE · hasta 3 meses=LEVE.  MULTA: +3 meses=MENOS GRAVE · hasta 3 meses=LEVE.  PRIVACIÓN DERECHOS: +8 años=GRAVE · 1-8 años=MENOS GRAVE.' "
        "(C) header rojo '⚠️ REGLA DE ORO (Art. 13.4)': 'Si la horquilla toca grave Y menos grave → GRAVE en todo caso.' "
        "(D) header marrón '💡 TRAMPA REAL (cayó 2021, 2022 x2)': 'Prisión 1 a 6 años = GRAVE (su máximo supera 5). Multa 3 a 6 meses = MENOS grave, NO leve.' "
        "Lexi pequeño esquina inf-izq con balanza. " + ESTILO)},

    # PILAR 2 — Suspensión pena (DENSO)
    4: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 4 — PUNTO 2. Fondo crema-pergamino. Badge circular dorado GIGANTE '2'. "
        "Título marrón: 'SUSPENSIÓN DE LA EJECUCIÓN DE LA PENA'. Sub-título dorado: 'Art. 80 CP'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'El juez puede dejar en suspenso las penas de prisión NO superiores a 2 AÑOS si es razonable esperar que el penado no vuelva a delinquir.' "
        "(B) header dorado '🔑 REQUISITOS': 'Primer delito (o antecedentes irrelevantes) + satisfacer la responsabilidad civil + pena ≤ 2 años.' "
        "(C) header rojo '⚠️ TRAMPA 1 — Reo habitual': '+3 delitos de la misma naturaleza en 5 años → NO cabe suspensión (salvo drogadicción o enfermedad muy grave).' "
        "(D) header rojo '⚠️ TRAMPA 2 — Resp. civil': 'Si NO paga pudiendo → no se suspende. Insolvente que se compromete a pagar → SÍ.' "
        "Lexi pequeño esquina inf-izq. " + ESTILO)},

    # PILAR 3 — Prisión provisional (DENSO)
    5: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 5 — PUNTO 3. Fondo crema-pergamino. Badge circular dorado GIGANTE '3'. "
        "Título marrón: 'PRISIÓN PROVISIONAL · PLAZOS MÁXIMOS'. Sub-título dorado: 'Art. 504 LECrim'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'La libertad es la regla; la prisión, la excepción. Plazos taxativos según la pena ABSTRACTA del delito.' "
        "(B) header dorado '📊 ESQUEMA BINARIO': 'Pena <3 años → MÁX 1 AÑO (+6 meses prórroga). Pena >3 años → MÁX 2 AÑOS (+2 años, total 4). Si hay condena y se recurre → hasta la MITAD de la pena.' "
        "(C) header rojo '⚠️ TRAMPA': 'Fíjate en el LÍMITE MÁXIMO de la pena del enunciado. Robo de 1 a 3 años → grupo de 1 año.' "
        "(D) header marrón '💡 EJEMPLO (simulacro real)': '11 meses preso por delito de 6 meses-2 años → hasta 1 año + 6 meses prórroga. Si el juez no dicta el auto de prórroga a tiempo, SALE LIBRE aunque sea culpable.' "
        "Lexi pequeño esquina inf-izq con reloj. " + ESTILO)},

    # PILAR 4 — Competencia objetiva (DENSO)
    6: {"refs":[LEXI_FRONTAL,DV_LOGO], "prompt":(
        "SLIDE 6 — PUNTO 4. Fondo crema-pergamino. Badge circular dorado GIGANTE '4'. "
        "Título marrón: 'COMPETENCIA OBJETIVA · ¿QUÉ JUEZ FALLA?'. Sub-título dorado: 'Art. 14 LECrim · LO 1/2025'. "
        "Pizarra blanca borde dorado DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ LA FRONTERA MÁGICA': 'Son los 5 AÑOS de prisión (pena para JUZGAR, no para instruir).' "
        "(B) header dorado '📊 DISTRIBUCIÓN': 'Delitos leves → Juzgado de Instancia. Prisión HASTA 5 años → Sección de lo Penal del Tribunal de Instancia (ej. robo, lesiones). Prisión +5 años → AUDIENCIA PROVINCIAL (ej. homicidio, violación).' "
        "(C) header marrón '💰 OTRAS PENAS': 'Multa (cualquier cuantía) e inhabilitación hasta 10 años → al Penal.' "
        "(D) header rojo '⚠️ NOVEDAD 2025': 'La LO 1/2025 cambia el nombre: donde decías Juzgado de lo Penal → ahora SECCIÓN DE LO PENAL del Tribunal de Instancia.' "
        "Lexi pequeño esquina inf-izq con mazo. " + ESTILO)},

    # PILAR 5 — Dispensa declarar (DENSO, la última)
    7: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 7 — PUNTO 5, LA ÚLTIMA. Fondo crema-pergamino con halos dorados intensos. Badge circular ROJO GIGANTE '5' con corona/estrella. "
        "Título marrón: 'DISPENSA DE DECLARAR DEL FAMILIAR'. Sub-título dorado: 'Art. 416 LECrim · LA QUE MÁS FALLAN'. "
        "Pizarra blanca borde rojo DENSA con 4 sub-bloques: "
        "(A) header verde '⚖️ QUÉ DICE': 'Cónyuge, pareja de hecho, ascendientes, descendientes y hermanos del procesado NO están obligados a declarar. La ley no te obliga a elegir entre mentir o mandar a tu familiar a la cárcel.' "
        "(B) header rojo BOLD '⚠️ EL GIRO QUE TODOS FALLAN — PIERDES la dispensa si:': '1. Eres el DENUNCIANTE.  2. Te personas como ACUSACIÓN PARTICULAR.  3. Aceptaste declarar al inicio (ya no puedes echarte atrás).' "
        "(C) header dorado '💡 CLAVE': 'La posición procesal ACTIVA mata la dispensa. Si la madre denuncia al hijo y se persona como acusación, ya eligió atacar → DEBE declarar.' "
        "(D) header marrón pequeño: 'Pensado para que las víctimas de violencia doméstica no se acojan a la dispensa dejando el caso sin prueba.' "
        "Lexi señalando con énfasis. " + ESTILO)},

    8: {"refs":[LEXI_ESTUDIA,DV_LOGO], "prompt":(
        "SLIDE 8 — Hay más. Fondo crema-pergamino halos dorados. Lexi IZQUIERDA con libro grueso glow dorado, cómplice. "
        "DERECHA banner dorado GIGANTE texto navy bold: '⚠️ ESTO SON SOLO 5'. "
        "Debajo tarjeta pergamino borde dorado texto marrón: 'La guía completa tiene los 16 PILARES de Penal: conformidad en juicio rápido (reducción 1/3 de la pena), orden de protección, juicio en ausencia, cancelación de antecedentes, reincidencia, responsabilidad de personas jurídicas, prueba preconstituida (reforma 2025)…' "
        "Bloque dorado: 'Todo con artículos + preguntas reales 2021-2025.' Decoración: fichas numeradas. " + ESTILO)},

    9: {"refs":[LEXI_IDEA,DV_LOGO], "prompt":(
        "SLIDE 9 — La guía. Fondo crema-pergamino halos dorados. Lexi izquierda con bombilla + libro glow dorado. "
        "DERECHA lista con checks verdes texto marrón bold: '✅ 16 pilares de Penal  ✅ Artículos CP + LECrim  ✅ Preguntas REALES 2021-2025  ✅ Trampas + análisis  ✅ Simulacros  ✅ Reforma LO 1/2025'. "
        "Banner dorado: 'Es 100% GRATIS.' Decoración: medalla, sello GRATIS. " + ESTILO)},

    10: {"refs":[LEXI_SALUDA,DV_LOGO], "prompt":(
        "SLIDE 10 — CTA. Fondo crema-pergamino halos dorados RADIANTES, partículas. Lexi IZQUIERDA sonríe señalando ABAJO. "
        "DERECHA jerarquía: (1) pequeño marrón '¿Quieres TODO lo que cae de Penal el 2 de julio?' "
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
