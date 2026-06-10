"""
Carrusel "Claude in Word — la nueva integración que hace todo tu trabajo" — 15 slides + 3 portadas variantes.
TODO con gpt-image-2 directo. 5 reglas de oro + Carlos ~30% (slides 5, 7, 9, 14, 15).
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
INBOX = ROOT / "assets/inbox/2026-05-09-claude-word"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-09-claude-word"

GEN_URL = "https://api.openai.com/v1/images/generations"
EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
QUALITY = "low"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def _curl_run(args: list[str]) -> bytes:
    t0 = time.time()
    try:
        r = subprocess.run(args, capture_output=True, timeout=400)
    except subprocess.TimeoutExpired:
        sys.exit("ERROR: curl timeout 400s")
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok] {time.time()-t0:.1f}s")
    return r.stdout


def generate(prompt: str, key: str) -> str:
    payload = json.dumps({"model": MODEL, "prompt": prompt[:4000], "size": SIZE, "quality": QUALITY, "n": 1})
    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        f.write(payload); body_path = f.name
    try:
        out = _curl_run(["curl", "-s", "-X", "POST", GEN_URL,
                         "-H", f"Authorization: Bearer {key}",
                         "-H", "Content-Type: application/json",
                         "--data", f"@{body_path}", "--max-time", "300"])
    finally:
        os.unlink(body_path)
    data = json.loads(out.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /generations: {data['error']}")
    return data["data"][0]["b64_json"]


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}", "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE}", "-F", f"quality={QUALITY}", "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "350"])
    out = _curl_run(args)
    data = json.loads(out.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {data['error']}")
    return data["data"][0]["b64_json"]


REGLAS = (
    " REGLAS DE ORO: "
    "(1) Texto SIEMPRE en ESPAÑOL, sin erratas. "
    "(2) Si aparece persona = Carlos Rivero según referencia adjunta. NUNCA otra persona. Si no se menciona Carlos, SIN PERSONAS HUMANAS. Apellido: Rivero. "
    "(3) Despacho de abogados español al fondo en bokeh suave (libros jurídicos, balanza dorada, lámpara cálida). "
    "(4) Calidad fotográfica editorial cinematográfica premium estilo Forbes, fondo navy #0A1628 con gradients ricos, partículas finas, lente 50mm. "
    "(5) MÁXIMA RIQUEZA VISUAL EXAGERADA: cada slide DEBE estar lleno de elementos visuales — logos flotantes con glow, mockups, capturas, partículas, halos, símbolos, capas de profundidad. PROHIBIDO slides vacíos o planos. "
    "(6) Sin watermarks añadidos."
)


# Texto compartido por las 3 portadas
TITULO_PORTADA = (
    " Tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, varias líneas centradas: "
    "'ESTA NUEVA / INTEGRACIÓN / DE CLAUDE / HACE TODO / TU TRABAJO / COMO ABOGADO' "
    "(las palabras 'CLAUDE' en color naranja Claude #D97757 y 'TODO TU TRABAJO' en color dorado #E8B85E GIGANTE). "
    "Esquina inferior pequeño en blanco: '@derechovirtual1'. "
)


SLIDES = {
    # ====== PORTADAS — 3 VARIACIONES ======
    "01a": {  # Word + Claude saliendo de pantalla con manos digitales
        "refs": [LOGOS / "claude.png", LOGOS / "word.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro #050E1F a #1A2845 con vignette potente, partículas doradas finas, atmósfera tecno-cinematográfica. "
            "Visual potente: una pantalla gigante de Microsoft Word ABIERTA en el centro mostrando un escrito jurídico, con el logo de Word (segunda imagen adjunta) integrado en la esquina. "
            "DEL INTERIOR de la pantalla emergen MANOS DIGITALES holográficas brillantes con líneas de código dorado, escribiendo a velocidad inhumana sobre el documento. El logo de Claude (primera imagen adjunta — sunburst naranja) flota encima de la pantalla con halo cálido intenso irradiando rayos de luz. "
            "Documentos legales volando alrededor con glow dorado, balanzas de la justicia flotantes, partículas digitales. Despacho legal al fondo en bokeh. " + TITULO_PORTADA + REGLAS
        ),
    },
    "01b": {  # Reloj derretido + 5 minutos surrealista
        "refs": [LOGOS / "claude.png", LOGOS / "word.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA SURREALISTA para Instagram cuadrado. Fondo navy oscuro con vignette potente, atmósfera Dalí cinematográfica. "
            "Visual potente: un RELOJ DE BOLSILLO DORADO GIGANTE DERRITIÉNDOSE estilo Dalí en primer plano, con las manecillas marcando '5 MIN' grabado en grande sobre la esfera dorada. "
            "Detrás del reloj, decenas de páginas de DEMANDAS LEGALES voladoras saliendo en cascada de un Word abierto (logo Word — segunda imagen adjunta — visible en una esquina del documento), papeles fluyendo en el aire. "
            "El logo de Claude (primera imagen — sunburst naranja) flotando con halo cálido en el cielo del fondo. Partículas doradas, balanzas de justicia flotantes. Despacho legal al fondo en bokeh. " + TITULO_PORTADA + REGLAS
        ),
    },
    "01c": {  # Robot/IA tomando bufete entero
        "refs": [LOGOS / "claude.png", LOGOS / "word.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller ciencia ficción para Instagram cuadrado. Fondo navy oscuro con vignette dramático, niebla densa, rayos de luz cinematográficos. "
            "Visual potente: una FIGURA ROBÓTICA / IA gigante con cuerpo metálico brillante y líneas luminosas azul-doradas, escritorio de despacho de abogados frente a ella, sobre el escritorio múltiples pantallas de Word (logo Word — segunda imagen adjunta — visible en cada una) abiertas en cascada con escritos jurídicos. La figura robótica usa cuatro brazos simultáneamente para escribir en todas las pantallas a la vez. "
            "El logo de Claude (primera imagen — sunburst naranja) flotando como un halo brillante sobre la cabeza del robot. Documentos legales volando alrededor, balanzas de justicia, expedientes. Despacho legal al fondo en bokeh. " + TITULO_PORTADA + REGLAS
        ),
    },
    # ====== ACTO 1: EL ANUNCIO ======
    2: {  # Anuncio integración — tweet Anthropic + Word complementos
        "refs": [INBOX / "10_tweet_anthropic_word.png", INBOX / "02_word_complementos_claude.png", LOGOS / "word.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Composición: a la izquierda, una pantalla mockup mostrando EXACTAMENTE el contenido de la primera imagen adjunta (tweet oficial de @claudeai 'Claude para Excel, PowerPoint y Word ya están generalmente disponibles' con visualización 'Claude now works across Microsoft 365' e iconos Outlook/Word/Excel/PowerPoint) — pantalla nítida idéntica. "
            "A la derecha, otra pantalla mockup más pequeña mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (menú de complementos de Word con 'Claude for...' instalado) — nítida idéntica. "
            "El logo de Word (tercera imagen) y el logo de Claude (cuarta imagen) flotando con halos cálidos conectados por cables luminosos dorados. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada, texto literal: "
            "'Esta misma semana, Claude ha sacado una nueva integración que conecta tu cuenta de Claude directamente a WORD.' "
            "'WORD' destacada en color azul Word #2B579A gigante." + REGLAS
        ),
    },
    3: {  # Demanda 40 páginas en 5 minutos
        "refs": [INBOX / "03_word_contestacion_divorcio.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro, pantalla mockup con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (Word abierto con escrito 'CONTESTACIÓN A LA DEMANDA DE DIVORCIO' y panel Claude lateral) — nítida idéntica. "
            "Alrededor de la pantalla: cronómetro / reloj dorado gigante marcando '5:00' con halo intenso, páginas de la demanda volando saliendo del documento (efecto cascada), partículas doradas. El logo de Claude (segunda imagen) flotando con halo cálido. Despacho legal al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'¿Qué significa? Significa que puedes abrir tu Word y pedirle a Claude que te redacte una DEMANDA DE 40 PÁGINAS EN 5 MINUTOS.' "
            "'40 PÁGINAS' y '5 MINUTOS' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    # ====== ACTO 2: SEGUNDA SUPERPOTENCIA ======
    4: {  # Cláusulas abusivas escaneadas
        "refs": [INBOX / "08_claude_detecta_clausulas.png", INBOX / "09_clausulas_rojo_word.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Composición split: a la izquierda, una pantalla mockup mostrando EXACTAMENTE el contenido de la primera imagen adjunta (panel Claude en Word con prompt 'detecta clausulas abusivas y señalalas en rojo' + 'Thinking...') — nítida idéntica. "
            "A la derecha, una pantalla mockup más grande mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (Word con cláusulas marcadas en ROJO dentro de un contrato — apartado 1.3 con texto rojo) — nítida idéntica. "
            "Una flecha luminosa dorada conectando ambas pantallas. Símbolos de alerta rojos, halos de revelación. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'También significa que puedes abrir cualquier contrato y pedirle a Claude que te señale en 5 minutos todas las CLÁUSULAS POTENCIALMENTE ABUSIVAS que contenga.' "
            "'CLÁUSULAS POTENCIALMENTE ABUSIVAS' destacadas en color rojo #DC2626 gigante." + REGLAS
        ),
    },
    # ====== ACTO 3: CASO 1 — ARRAS ======
    5: {  # Carlos sí — caso 1 intro
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado central tres cuartos, gesto de presentar/explicar abierto, expresión confiada de profesor. "
            "Alrededor de Carlos: un gran número '2' dorado flotante a un lado y la palabra 'CASOS' en dorado, simbolizando los 2 casos de uso. Despacho legal al fondo difuminado con biblioteca, balanza, lámpara. "
            "En la parte superior, tipografía sans-serif Black blanca centrada, texto literal: "
            "'Para que veas lo potente que es, te pongo 2 casos de uso REALES que estoy empleando en mi despacho.' "
            "Debajo GIGANTE en dorado #E8B85E mayúsculas: 'CASO 1: CONTRATO DE ARRAS.' " + REGLAS
        ),
    },
    6: {  # Sin Carlos — varios contratos cada semana
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una PILA de varios contratos de arras apilados en una mesa de despacho elegante, con plumas estilográficas, sellos de notario, llaves de viviendas y modelos miniatura de casas dispersos. Iluminación cálida cinematográfica con haces de luz dorada. Calendario al fondo señalando varias semanas marcadas. Despacho legal en bokeh. "
            "En el centro, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Actualmente, en mi despacho redactamos VARIOS CONTRATOS DE ARRAS cada semana para clientes.' "
            "'VARIOS CONTRATOS DE ARRAS' destacado en dorado #E8B85E gigante." + REGLAS
        ),
    },
    7: {  # Carlos sí — antes con ChatGPT
        "refs": [CARLOS, LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión de FRUSTRACIÓN clara, mano apoyada en la frente o pellizcándose el puente de la nariz, mirando un reloj que avanza. "
            "A la derecha, el logo de ChatGPT (segunda imagen) con halo gris desaturado y un reloj gigante avanzando dramáticamente con manecillas borrosas indicando muchas horas pasadas. Páginas de borrador acumuladas. Despacho legal al fondo difuminado. "
            "Junto a Carlos, tipografía sans-serif Black blanca perfectamente legible, texto literal: "
            "'Antes, esto me llevaba HORAS con ChatGPT.' "
            "'HORAS' destacado en color rojo #DC2626 GIGANTE." + REGLAS
        ),
    },
    8: {  # Sin Carlos — Claude+Word resultado 2 minutos
        "refs": [INBOX / "01_claude_word_skill_arras.png", INBOX / "04_word_arras_resultado.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Composición: a la izquierda, una pantalla mockup mostrando EXACTAMENTE el contenido de la primera imagen adjunta (panel Claude en Word con prompt 'redactame contrato de arras' + skill activada + pregunta '¿Qué tipo de inmueble es?' con opciones) — nítida idéntica. "
            "A la derecha, otra pantalla mockup mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (Word con CONTRATO DE ARRAS PENITENCIALES redactado completo + panel Claude) — nítida idéntica. "
            "Una flecha dorada conectando ambas, cronómetro grande en el centro marcando '2:00' con halo dorado. Logo de Claude (tercera imagen) flotando con glow cálido. Despacho legal al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada, texto literal: "
            "'Ahora abro Word, uso la extensión de Claude y le pido que use mi SKILL de arras.' "
            "Debajo: 'Resultado: en 2 MINUTOS tengo el contrato listo.' "
            "'SKILL' y '2 MINUTOS' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    # ====== ACTO 4: CASO 2 — BECARIO ======
    9: {  # Carlos sí — caso 2 anoche becario
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda en perfil tres cuartos, expresión de cansancio nocturno con leve incredulidad sosteniendo un escrito en la mano, ambiente de oficina nocturna iluminada por lámpara cálida. "
            "Sobre el escritorio frente a Carlos, un escrito jurídico voluminoso de aspecto informal/desordenado con un post-it que dice 'BECARIO JR'. Despacho legal al fondo difuminado en bokeh con luz tenue nocturna. "
            "En la parte superior derecha, tipografía sans-serif Black blanca perfectamente legible, texto literal: "
            "'CASO 2: Anoche, mi BECARIO JUNIOR me mandó un escrito de contestación a la demanda de 20 PÁGINAS.' "
            "'BECARIO JUNIOR' y '20 PÁGINAS' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    10: {  # Sin Carlos — Claude marca errores en rojo
        "refs": [INBOX / "03_word_contestacion_divorcio.png", INBOX / "09_clausulas_rojo_word.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Composición split: a la izquierda, una pantalla mockup mostrando EXACTAMENTE el contenido de la primera imagen adjunta (Word con CONTESTACIÓN A LA DEMANDA DE DIVORCIO + panel Claude lateral) — nítida idéntica. "
            "A la derecha, otra pantalla mockup mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (Word con texto en ROJO marcado en el cuerpo del documento — cláusula 1.3 marcada en rojo) — nítida idéntica. "
            "Símbolos de alerta rojos sobre las marcas, marcas y tachones rojos saliendo del documento, halo rojo de revisión. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Como no me fío del becario, le pedí a mi Claude dentro de Word que editara el documento y me señalara en ROJO todos los errores e imperfecciones encontrados.' "
            "'ROJO' destacada en color rojo #DC2626 gigante." + REGLAS
        ),
    },
    11: {  # Sin Carlos — 139 bis no existe (zoom)
        "refs": [INBOX / "05_verificacion_139bis_no_existe.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro, una pantalla mockup ZOOM con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (verificación con texto en rojo 'el 139 bis LEC no existe en esta reforma' + LO 1/2025 + arts. 394.1, 394.2 LEC) — pantalla nítida idéntica perfectamente legible. "
            "Halo rojo intenso de alerta alrededor de la pantalla, símbolos de prohibición ⛔ y alertas ⚠ flotando. Marcas tipo 'INEXISTENTE' rojas. Atmósfera dramática de denuncia. Despacho legal al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Claude encontró enseguida errores. Por ejemplo, citaba un ARTÍCULO 139 BIS DE LA LEC que NO EXISTE.' "
            "'139 BIS DE LA LEC' destacado en dorado #E8B85E y 'NO EXISTE' destacado en color rojo #DC2626 GIGANTE." + REGLAS
        ),
    },
    12: {  # Sin Carlos — sustitución 394.1 y 394.2
        "refs": [INBOX / "06_articulos_394_correctos.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro, una pantalla mockup ZOOM con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (texto en rojo con 'los artículos 394.1 y 394.2 de la Ley de Enjuiciamiento Civil, en su redacción dada por la Ley Orgánica 1/2025 de 2 de enero, de medidas en materia de eficiencia del Servicio Público de Justicia') — pantalla nítida idéntica. "
            "Halo dorado de éxito alrededor de la pantalla, símbolos de check ✓ verdes flotando, partículas doradas. Atmósfera de revelación positiva. Despacho legal al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Y no solo me encontró el fallo: ME LO SUSTITUYÓ por los artículos correctos: 394.1 y 394.2.' "
            "'ME LO SUSTITUYÓ' destacado en dorado #E8B85E y '394.1 y 394.2' en dorado #E8B85E GIGANTE." + REGLAS
        ),
    },
    # ====== ACTO 5: PROMESA + CTA ======
    13: {  # Sin Carlos — 25-30 horas + pregunta retórica
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: un GRAN reloj dorado en el centro con halo intenso, los números '25' y '30' GIGANTES dorados flotando en el aire, símbolos de horas, calendario semanal con horas marcadas en verde como ahorradas, partículas doradas brillantes. Despacho legal al fondo en bokeh. "
            "En el centro vertical, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Estas son SOLO ALGUNAS de las cosas que puedes hacer con Claude para ahorrar entre 25 y 30 HORAS A LA SEMANA.' "
            "Debajo, separador dorado fino, y una pregunta GIGANTE en dorado #E8B85E: '¿Cómo se aprende a hacer todo esto?' "
            "'25 y 30 HORAS A LA SEMANA' destacado en dorado #E8B85E gigante." + REGLAS
        ),
    },
    14: {  # Carlos sí — aprende 12 mayo (responde)
        "refs": [CARLOS, LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión confiada e invitadora, gesto abierto hacia los textos. "
            "A la derecha, el logo de Claude (segunda imagen — sunburst naranja) flotando con halo cálido dorado intenso evocando un evento premium en directo. Partículas doradas radiantes. Despacho legal al fondo difuminado. "
            "Junto al logo de Claude, jerarquía vertical de texto en español perfectamente legible: "
            "(1) Mediano blanco bold: 'Tienes que APRENDERLAS.' "
            "(2) Pequeño en blanco: 'Y eso es lo que te voy a enseñar este...' "
            "(3) GIGANTE en dorado #E8B85E mayúsculas: 'MARTES 12 DE MAYO' "
            "(4) Mediano en blanco: '19:00 · CLASE GRATIS EN DIRECTO' "
            "'APRENDERLAS' destacada en dorado #E8B85E." + REGLAS
        ),
    },
    15: {  # Carlos sí — CTA
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista CTA para Instagram cuadrado. Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz evocando evento premium en directo. "
            "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, mano abierta hacia el espectador como invitando. "
            "A la derecha, jerarquía vertical de texto perfectamente legible en español: "
            "(1) Pequeño en blanco: 'Si quieres venir a la conferencia es GRATIS:'. "
            "(2) Mediano blanco bold: 'Solo escribe' "
            "(3) Bloque dorado redondeado grande con la palabra en navy bold: 'CONFERENCIA' "
            "(4) Pequeño blanco: 'en los comentarios y te mando la invitación.' "
            "Esquina inferior con el logo de Derecho Virtual (segunda imagen — columna jónica dorada) pequeño integrado y junto en blanco: '@derechovirtual1'." + REGLAS
        ),
    },
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--slide-id", required=True)
    args = p.parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sid = args.slide_id
    cfg = SLIDES[int(sid) if sid.isdigit() else sid]
    out = OUTPUT_DIR / f"slide-{int(sid):02d}.png" if sid.isdigit() else OUTPUT_DIR / f"slide-{sid}.png"
    key = api_key()
    print(f"[slide {sid}] prompt={len(cfg['prompt'])} chars, refs={len(cfg['refs'])}")
    if cfg["refs"]:
        b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    else:
        b64 = generate(cfg["prompt"], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
