"""
Carrusel "Cómo evitar que escritos IA sean una mierda — Estilo narrativo" — 15 slides + 3 portadas.
Texto LITERAL frase a frase. Carlos en 5 de 15 (33%). Visual exagerado.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
INBOX = ROOT / "assets/inbox/2026-05-09-estilo-narrativo"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-09-estilo-narrativo"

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
    "(3) Despacho de abogados español al fondo en bokeh suave. "
    "(4) Calidad fotográfica editorial cinematográfica premium estilo Forbes, fondo navy #0A1628 con gradients ricos, partículas finas, lente 50mm. "
    "(5) MÁXIMA RIQUEZA VISUAL EXAGERADA: cada slide DEBE estar lleno de elementos visuales. PROHIBIDO slides vacíos o planos. "
    "(6) Sin watermarks añadidos."
)


# Texto compartido por las 3 portadas (V2 — título refinado por Carlos)
TITULO_PORTADA = (
    " Tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, varias líneas centradas: "
    "'¿CÓMO EVITAR QUE / TUS ESCRITOS / JUDICIALES / PAREZCAN GENERADOS / POR IA?' "
    "(las palabras 'GENERADOS POR IA' destacadas en color rojo brillante #DC2626 GIGANTE). "
    "Debajo del titular, en bloque dorado redondeado pequeño con texto navy bold mayúsculas: 'SOLUCIÓN EXPLICADA'. "
    "Esquina inferior pequeño en blanco: '@derechovirtual1'. "
)


SLIDES = {
    # ====== 3 PORTADAS DRAMÁTICAS ======
    "01a": {  # Captura del escrito con warning IA gigante
        "refs": [INBOX / "06_demanda_antes_recita.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro #050E1F con vignette potente, niebla densa, partículas rojas de alerta. SIN PERSONAS HUMANAS. "
            "Visual potente: una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (fragmento real de demanda con texto 'PRIMERO.- Infracción del art. 97 CC...', 'flagrante confusión', 'A mayor abundamiento, la STS Sala 1.ª, n.º 658/2019') — pantalla nítida idéntica perfectamente legible. "
            "Sobre la pantalla, atravesando en diagonal, un GRAN SELLO ROJO en tinta dramática con el texto 'GENERADO POR IA' en mayúsculas. Símbolo ⚠ rojo gigante en una esquina. Halos rojos de alerta. Atmósfera de denuncia editorial cinematográfica. Despacho legal al fondo en bokeh." + TITULO_PORTADA + REGLAS
        ),
    },
    "01b": {  # Captura del escrito con marcas rojas / IA detectada
        "refs": [INBOX / "06_demanda_antes_recita.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro con vignette dramático, atmósfera fría azulada con destellos rojos. SIN PERSONAS HUMANAS. "
            "Visual potente: una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (fragmento real de demanda) — pantalla nítida idéntica. Sobre el documento, círculos rojos pintados a mano alzada y subrayados rojos sobre frases típicas de IA, con etiquetas rojas redondeadas que dicen 'IA DETECTADA', 'SUENA A IA' apuntando con flechas a frases concretas. "
            "Una lupa metálica gigante flotante a un lado escaneando el documento con halo rojo. Símbolos ⚠ rojos flotantes. Atmósfera de detección cinematográfica. Despacho legal al fondo en bokeh." + TITULO_PORTADA + REGLAS
        ),
    },
    "01c": {  # Documento con robot escribiéndolo + alertas
        "refs": [INBOX / "06_demanda_antes_recita.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro con vignette potente, atmósfera de oficina nocturna iluminada por lámpara cálida única, polvo en suspensión en los haces de luz. SIN PERSONAS HUMANAS. "
            "Visual potente: una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (fragmento real de demanda) — pantalla nítida idéntica. Una mano ROBÓTICA metálica brillante sale de la parte superior de la pantalla sosteniendo una pluma estilográfica y escribiendo sobre el documento. Líneas de circuitos azules irradiando desde la mano robótica. "
            "Sobre la pantalla, etiquetas rojas redondeadas flotantes con texto blanco bold 'IA' apareciendo como warnings. Símbolos ⚠ rojos flotantes. Halos rojos de alerta. Despacho legal al fondo en bokeh." + TITULO_PORTADA + REGLAS
        ),
    },
    # ====== ACTO 1: PROBLEMA ======
    2: {  # Sin Carlos — demanda/burofax/correo + cierre conector
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: tres mockups flotantes en composición horizontal — a la izquierda, una DEMANDA jurídica formal; en el centro, un BUROFAX certificado; a la derecha, un CORREO ELECTRÓNICO en pantalla — todos con texto borroso pero claramente con estilo IA genérico (frases planas, repetitivas). Cada documento tiene sutiles marcas y banderas rojas/lupas resaltando frases sospechosas. Halos azules de detección. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'No sé si te ha pasado, pero cada vez que ves una DEMANDA, un BUROFAX o incluso un CORREO ELECTRÓNICO redactado por un abogado, enseguida eres capaz de DETECTAR cuándo está hecho por IA.' "
            "Línea separadora dorada fina horizontal. "
            "Debajo, en bloque dorado redondeado con texto navy bold mayúsculas, perfectamente legible: 'PUES BIEN, HOY TE VOY A EXPLICAR CÓMO EVITARLO.' "
            "'DEMANDA', 'BUROFAX', 'CORREO ELECTRÓNICO' destacados en dorado #E8B85E y 'DETECTAR' en color rojo #DC2626." + REGLAS
        ),
    },
    3: {  # Carlos sí — el "abogado cuñado" (texto nuevo)
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión irónica / leve sonrisa de complicidad, una mano abierta como diciendo 'no te creas a este'. Despacho legal al fondo en bokeh con biblioteca, balanza, lámpara cálida. "
            "A la derecha, un BLOQUE DE CITA grande estilo periódico con comillas dobles GIGANTES doradas envolviendo el texto y un fondo semi-transparente, perfectamente legible. Encima del bloque, en blanco bold pequeño: 'Y ojo, que no te engañe el ABOGADO CUÑADO que dice:' "
            "Dentro del bloque cita, texto en blanco perfectamente legible: 'Yo redacto todo a mano, porque se nota muchísimo cuando algo está hecho o no con IA.' "
            "Debajo del bloque, en blanco bold pequeño cierre conector: 'Porque te puedo asegurar que puedes lograr un resultado MUCHO MEJOR si usas IA que si no la usas.' "
            "'ABOGADO CUÑADO' destacado en color rojo #DC2626 GIGANTE y 'MUCHO MEJOR' destacado en dorado #E8B85E. Texto sin errores en español." + REGLAS
        ),
    },
    4: {  # Sin Carlos — la verdad (con bisagra de entrada)
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual potente: una balanza dorada gigante en el centro con halo de revelación. En un platillo, un cubo brillante con la etiqueta 'IA' intacto; en el otro, un DICCIONARIO grueso abierto con la palabra 'TU LENGUAJE' brillando en dorado sobre las páginas. La balanza se inclina dramáticamente hacia el platillo del DICCIONARIO. Partículas doradas brillantes irradian desde el diccionario. Despacho legal al fondo en bokeh. "
            "En la parte superior, badge horizontal pequeño con texto bold mayúsculas: '¿ENTONCES POR QUÉ SE NOTA?' (bisagra de entrada con la slide anterior). "
            "Debajo, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Esto ocurre NO porque estés usando IA, sino porque no has ENTRENADO a la IA con TU LENGUAJE.' "
            "Debajo, en bloque dorado pequeño redondeado con texto navy bold mayúsculas conector hacia siguiente slide: 'TE EXPLICO EL MÉTODO PASO A PASO.' "
            "'NO' en color rojo #DC2626 y 'ENTRENADO' / 'TU LENGUAJE' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    # ====== ACTO 2: MÉTODO PASO A PASO ======
    5: {  # Sin Carlos — PASO 1: ChatGPT modo audio
        "refs": [INBOX / "01_chatgpt_modo_audio.png", LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Etiqueta GIGANTE en la parte superior izquierda en bloque dorado redondeado con texto navy bold mayúsculas: 'PASO 1'. "
            "En el centro, una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (interfaz de ChatGPT con la BARRA DE MODO AUDIO ACTIVADA — onda de audio dinámica visible con los iconos ✓ y ✗ a los lados) — pantalla nítida idéntica. "
            "El logo de ChatGPT (segunda imagen) flotando con halo blanco arriba a la derecha. Iconos de micrófono dorados grandes flotantes con halo, ondas de sonido irradiando. Despacho legal al fondo en bokeh. "
            "Debajo de la pantalla, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Vas a ir a ChatGPT y vas a activar el MODO DE AUDIO.' "
            "'MODO DE AUDIO' destacado en dorado #E8B85E gigante." + REGLAS
        ),
    },
    6: {  # Sin Carlos — pedirle 30 preguntas
        "refs": [INBOX / "02_chatgpt_30_preguntas.png", LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro, una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (conversación de ChatGPT con el prompt visible: 'mi ámbito de trabajo como abogado es el derecho civil hazme una entrevista completa con mas de 30 preguntas sobre mi trabajo y sobre como actuo frente a cada caso ademas planteame casos concretos con preguntas y que diria al respecto' y la respuesta de ChatGPT 'Te preparo una entrevista completa para perfilar tu forma real de trabajar como abogado civilista...') — pantalla nítida idéntica perfectamente legible. "
            "El logo de ChatGPT (segunda imagen) flotando con halo en una esquina. Número '30' GIGANTE en dorado flotando con halo. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Le vas a explicar quién eres y le vas a pedir que te haga 30 preguntas, que te planteen 30 cuestiones acerca de tu DÍA A DÍA TRABAJANDO.' "
            "'30 preguntas' y '30 cuestiones' y 'DÍA A DÍA TRABAJANDO' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    7: {  # Sin Carlos — 15-20 minutos hablando
        "refs": [LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: un RELOJ DORADO GIGANTE en el centro con halo cálido intenso marcando 15-20 minutos (manecilla en movimiento con efecto de tiempo pasando), ondas de sonido azules irradiando, micrófono dorado integrado en el reloj. El logo de ChatGPT (imagen adjunta) flotando con halo blanco al lado. Burbujas de chat azules y verdes flotando alrededor representando la conversación. Despacho legal al fondo en bokeh. "
            "En el centro vertical, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Lo que ocurrirá aquí es que vas a estar hablando con ChatGPT durante 15 a 20 MINUTOS.' "
            "'15 a 20 MINUTOS' destacados en dorado #E8B85E gigante." + REGLAS
        ),
    },
    8: {  # Sin Carlos — copiar y pegar a Claude
        "refs": [INBOX / "02_chatgpt_30_preguntas.png", LOGOS / "chatgpt.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Composición split: a la izquierda, una pantalla mockup pequeña mostrando EXACTAMENTE el contenido de la primera imagen adjunta (conversación con ChatGPT) — nítida idéntica. Una FLECHA dorada gigante con efecto de movimiento atraviesa el centro hacia la derecha. A la derecha, una pantalla mockup mostrando claude.ai vacía con el cursor en el campo de texto, esperando recibir el contenido pegado. "
            "El logo de ChatGPT (segunda imagen) izquierda y el logo de Claude (tercera imagen) derecha con halos. Símbolos de copiar/pegar (Ctrl+C / Ctrl+V) flotando en dorado. Despacho legal al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Y luego, todo este texto de toda esta conversación, lo vas a COPIAR y se lo vas a PEGAR a Claude.' "
            "'COPIAR' y 'PEGAR' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    9: {  # Carlos sí — pedir crear skill estilo
        "refs": [CARLOS, INBOX / "03_claude_skill_estilo_creada.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con gesto de presentar/mostrar, mano señalando hacia la derecha. "
            "A la derecha, una pantalla mockup mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (Claude.ai con la skill 'Family law attorney writing style guide' visible y proceso de creación de skill) — nítida idéntica. El logo de Claude (tercera imagen) flotando con halo cálido. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Lo que haremos ahora es pedirle a Claude que cree una SKILL con TU ESTILO NARRATIVO, TU FORMA DE HABLAR y TU FORMA DE EXPRESARTE.' "
            "'SKILL', 'TU ESTILO NARRATIVO', 'TU FORMA DE HABLAR', 'TU FORMA DE EXPRESARTE' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    10: {  # Sin Carlos — para qué — estilo único
        "refs": [INBOX / "04_claude_config_skill.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro, una pantalla mockup grande mostrando EXACTAMENTE el contenido de la imagen adjunta (preguntas de configuración de la skill: '¿Cómo quieres que esta skill de estilo Carlos interactúe con tus skills judiciales actuales?', 'Capa de estilo encima', '¿En qué tipos de escritos judiciales quieres que se aplique?', 'Todo escrito procesal civil', etc.) — pantalla nítida idéntica perfectamente legible. "
            "Símbolos de huella dactilar dorados gigantes flotando con halo intenso evocando 'tu estilo único'. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'¿Y para qué usaremos esto? Para que la próxima vez que redactemos una demanda tenga NUESTRO PROPIO ESTILO NARRATIVO. Y tu estilo narrativo es ÚNICO.' "
            "'NUESTRO PROPIO ESTILO NARRATIVO' y 'ÚNICO' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    # ====== ACTO 3: ANTES / SPLIT FRASES / DESPUÉS ======
    11: {  # Carlos sí — demanda ANTES (captura 06 — versión "que recita")
        "refs": [CARLOS, INBOX / "06_demanda_antes_recita.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión seria/crítica, una mano apuntando hacia un documento a la derecha. "
            "A la derecha, una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (fragmento de demanda con texto 'PRIMERO.- Infracción del art. 97 CC...', 'La sentencia apelada identifica —y así lo declara con literalidad—...', 'flagrante confusión', 'En efecto, la STS Sala 1.ª, n.º 1017/2022', 'A mayor abundamiento, la STS Sala 1.ª, n.º 658/2019') — pantalla nítida idéntica perfectamente legible. "
            "Una etiqueta ROJA grande en la esquina superior del documento que dice 'ANTES'. Halo rojo desaturado. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Por ejemplo: esta era una demanda que tenía en mi despacho ANTES de implementar mi estilo narrativo. Frases que SUENAN A IA.' "
            "'ANTES' y 'SUENAN A IA' destacados en color rojo #DC2626 GIGANTE." + REGLAS
        ),
    },
    12: {  # Sin Carlos — SPLIT comparativo de frases ANTES/DESPUÉS
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual COMPARATIVA SPLIT para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Pantalla dividida verticalmente por una línea fina dorada en el centro: a la izquierda fondo navy con tinte rojo; a la derecha fondo navy con tinte dorado cálido. "

            "MITAD IZQUIERDA — etiqueta ROJA arriba 'ANTES' (texto blanco bold). Debajo, en tipografía sans-serif blanca con comillas dobles y bullets, texto literal exacto en español, perfectamente legible: "
            "'flagrante confusión' / 'A mayor abundamiento...' / 'con infracción directa de la doctrina citada'. "
            "Halo rojo de alerta. "

            "MITAD DERECHA — etiqueta DORADA arriba 'DESPUÉS' (texto navy bold). Debajo, en tipografía sans-serif blanca con comillas dobles, texto literal exacto en español perfectamente legible: "
            "'Confundir ambos planos no es un matiz menor.' / 'La apelante percibe 2.100 € netos. La brecha supera los 4.200 € anuales.' / 'Esa es la cuestión que debe resolverse en esta apelación. Lo demás es accesorio.' "
            "Halo dorado de éxito. "

            "Encima de la línea separadora, en la parte superior centrada, tipografía sans-serif Black ultra-bold blanca GIGANTE: 'MIRA LA DIFERENCIA'. "

            "Despacho legal difuminado al fondo en bokeh. Texto sin errores ortográficos." + REGLAS
        ),
    },
    13: {  # Sin Carlos — DESPUÉS (captura 07 — versión estilo Carlos)
        "refs": [INBOX / "07_demanda_despues_estilo_carlos.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro, una pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (fragmento de demanda con texto 'PRIMERO.- Infracción del art. 97 CC...', 'Conviene precisar una distinción que aquí está en el centro del pleito...', 'Confundir ambos planos no es un matiz menor', 'La doctrina exige un juicio relativo —comparativo entre cónyuges—') — pantalla nítida idéntica perfectamente legible. "
            "Una etiqueta DORADA grande en la esquina superior del documento que dice 'DESPUÉS'. Halo dorado intenso de éxito alrededor de la pantalla, partículas doradas brillantes flotando, símbolos ✓ verdes. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Tras implementar mi estilo narrativo: cada frase suena mucho más POTENTE, cada párrafo está redactado tal y como lo haría yo y suena mucho más PERSUASIVO. ¿Por qué? Porque es HUMANO.' "
            "'POTENTE', 'PERSUASIVO' y 'HUMANO' destacadas en dorado #E8B85E GIGANTE." + REGLAS
        ),
    },
    # ====== ACTO 4: PROMESA + CTA ======
    14: {  # (era 13) Carlos sí — pero hay que aprender
        "refs": [CARLOS, LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con gesto serio y didáctico, dedo índice levantado o mano abierta como diciendo 'pero ojo'. "
            "A la derecha, el logo de Claude (segunda imagen — sunburst naranja) flotando con halo cálido. Despacho legal al fondo difuminado. "
            "Junto a Carlos, tipografía sans-serif Black blanca perfectamente legible, texto literal: "
            "'Pero claro: implementar tu estilo narrativo en tus escritos judiciales generados por IA NO es algo que se logre de la noche a la mañana. Sino que tienes que aprender a cómo usar Claude.' "
            "'NO' destacado en color rojo #DC2626 y 'aprender a cómo usar Claude' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    15: {  # (era 14) Sin Carlos — 12 mayo conferencia
        "refs": [LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: el logo de Claude (imagen adjunta — sunburst naranja) flotando GIGANTE en el centro con halo cálido naranja-dorado intenso, partículas doradas radiantes, rayos de luz dorada irradiando, atmósfera de evento premium en directo. Despacho legal al fondo en bokeh. "
            "Alrededor del logo, jerarquía vertical de texto en español perfectamente legible: "
            "(1) Pequeño en blanco arriba: 'Y esto precisamente lo vamos a ver este...' "
            "(2) GIGANTE en dorado #E8B85E mayúsculas: 'MARTES 12 DE MAYO' "
            "(3) Mediano en blanco: '19:00 · CLASE GRATIS EN DIRECTO' "
            "(4) Pequeño abajo en blanco: 'Conferencia exclusiva sobre Claude'" + REGLAS
        ),
    },
    16: {  # (era 15) Carlos sí — CTA
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista CTA para Instagram cuadrado. Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz evocando evento premium en directo. "
            "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, mano abierta hacia el espectador. "
            "A la derecha, jerarquía vertical de texto perfectamente legible en español, texto literal: "
            "(1) Pequeño en blanco: 'Si quieres venir a la conferencia,' "
            "(2) Mediano blanco bold: 'escribe la palabra' "
            "(3) Bloque dorado redondeado grande con la palabra en navy bold: 'CONFERENCIA' "
            "(4) Pequeño blanco: 'en los comentarios y te mando toda la información.' "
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
