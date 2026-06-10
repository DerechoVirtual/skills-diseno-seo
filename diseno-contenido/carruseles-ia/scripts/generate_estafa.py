"""
Carrusel "La mayoría de IAs para abogados son una estafa" — 15 slides 1024x1024 — V3.
TODO con gpt-image-2 directo. Pillow JAMÁS.

V3 cambios (validados Carlos 2026-05-06):
- Carlos en ~30% de slides (5 de 15: 1, 9, 12, 13, 15) — no en todos
- Resto: SIN PERSONAS, máxima riqueza visual
- Quality default = low (medium intermitente)
- Exageradamente visual: cada slide cargado de elementos
"""
from __future__ import annotations
import argparse, base64, json, mimetypes, os, subprocess, sys, tempfile, time, uuid
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
INBOX = ROOT / "assets/inbox/2026-05-06-estafa-ias-abogados"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-06-estafa-ias-abogados"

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
    "(3) Despacho de abogados español al fondo en bokeh suave (libros jurídicos en cuero, balanza dorada, lámpara cálida). "
    "(4) Calidad fotográfica editorial cinematográfica premium estilo Forbes, fondo navy #0A1628 con gradients ricos, partículas finas, lente 50mm. "
    "(5) MÁXIMA RIQUEZA VISUAL EXAGERADA: cada slide DEBE estar lleno de elementos visuales — logos flotantes con glow intenso, mockups, billetes, partículas doradas, halos, símbolos, capas de profundidad, iluminación dramática. PROHIBIDO slides vacíos, planos o solo con texto. "
    "(6) Sin watermarks añadidos."
)


SLIDES = {
    # === ACTO 1: ACUSACIÓN ===
    1: {  # Carlos sí — portada autor
        "refs": [CARLOS, LOGOS / "chatgpt.png", LOGOS / "gemini.jpg", LOGOS / "claude.png"],
        "prompt": (
            "PORTADA cinematográfica MUY visual para Instagram cuadrado. Fondo navy oscuro #050E1F a #1A2845 con gradient dramático y vignette potente. "
            "Carlos Rivero (primera imagen adjunta — hombre joven moreno traje azul navy, cara IDÉNTICA a la referencia) RECORTADO e integrado a la izquierda con expresión SERIA y de denuncia, mirando frontal al espectador con autoridad. "
            "Alrededor de la composición, los logos de las grandes IAs flotan con glow intenso: ChatGPT (segunda imagen) arriba derecha, Gemini (tercera imagen) centro derecha, Claude (cuarta imagen) abajo derecha. "
            "Símbolo gigante WARNING ⚠ en color ROJO BRILLANTE #DC2626 destacado a un lado evocando alerta de fraude. Billetes de euro volando dispersos con halo dorado. Despacho de abogados al fondo en bokeh. "
            "En la parte central-derecha, tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible: "
            "'LA MAYORÍA DE / IAs PARA ABOGADOS / SON UNA / ESTAFA' (la palabra 'ESTAFA' en color rojo #DC2626 GIGANTE). "
            "Debajo: 'Y en este post te explico exactamente por qué.' "
            "Esquina inferior: '@derechovirtual1'." + REGLAS
        ),
    },
    2: {  # SIN Carlos — móvil con captura
        "refs": [INBOX / "01_busqueda_ias_legales.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro flota un teléfono móvil moderno con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (resultados de búsqueda con varias IAs legales: Clio, Spellbook GPT-5 for Lawyers, Harvey AI, instaspace.ai) — pantalla nítida idéntica. "
            "Alrededor del móvil flotan docenas de pequeños banners y notificaciones pop-up genéricas con diseños llamativos (colores azul/verde/morado, símbolos $, logos abstractos), todos amontonados saturando la composición evocando bombardeo publicitario. Halos rojos sutiles. Despacho de abogados al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Seguramente cada vez que te metes en Instagram te sale un anuncio de la mejor IA para abogados o prueba la última IA para abogados.' "
            "'la mejor IA para abogados' y 'la última IA para abogados' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    3: {  # SIN Carlos — explosión banners
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una EXPLOSIÓN/MOSAICO saturado de docenas de mockups de banners, anuncios pop-up y carteles de empresas IA legales ficticias (sin marcas reales) flotando solapados — cuadros con logos abstractos en azules, morados, verdes y nombres genéricos como 'LegalAI', 'LawGPT', 'JurisIA', 'AbogadoBot', 'IurisAI', 'LexBot', 'Counsel.AI', 'IurisGPT'. Caos visual con halos rojos de alerta, partículas, iluminación dramática. Despacho legal al fondo en bokeh. "
            "En la parte superior-central, tipografía sans-serif Black blanca centrada perfectamente legible en varias líneas, texto literal: "
            "'Pero, ¿cómo es posible que haya CIENTOS DE ANUNCIOS de empresas distintas anunciando que tienen la mejor IA del sector legal?' "
            "'CIENTOS DE ANUNCIOS' destacadas en color rojo brillante #DC2626 gigante." + REGLAS
        ),
    },
    # === ACTO 2: EL TRUCO ===
    4: {  # SIN Carlos — Ferrari/Clio metáfora
        "refs": [],
        "prompt": (
            "Escena cinematográfica conceptual MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual potente: un FERRARI rojo brillante deportivo de lujo en lateral en primer plano, con el capó levantado abierto dejando ver dentro un MOTOR PEQUEÑO MODESTO tipo Renault CLIO blanco viejo (claramente desproporcionado, pequeño, humilde, oxidado), evocando engaño visible y fraude. Iluminación cinematográfica dramática estilo anuncio premium con humo/luz lateral. Despacho legal al fondo difuminado en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Verás, muchas de estas empresas lo que hacen es intentar venderte un FERRARI con el motor de un CLIO.' "
            "'FERRARI' destacado en rojo #DC2626 y 'CLIO' destacado en gris claro." + REGLAS
        ),
    },
    5: {  # SIN Carlos — pregunta retórica visual
        "refs": [],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: múltiples SIGNOS DE INTERROGACIÓN '?' GIGANTES en color dorado #E8B85E flotando suspendidos en el aire con leve glow y partículas doradas, atmósfera de intriga premium. Iluminación dramática con rayos de luz. Despacho legal al fondo en bokeh con biblioteca, balanza, lámpara cálida. "
            "En el centro vertical de la imagen, tipografía sans-serif Black ultra-bold blanca centrada GIGANTE, texto literal: "
            "'¿CÓMO HACEN ESTO?' "
            "Una sola línea grande perfectamente legible." + REGLAS
        ),
    },
    6: {  # SIN Carlos — 3 logos + llave API
        "refs": [LOGOS / "chatgpt.png", LOGOS / "gemini.jpg", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro horizontal de la imagen, los TRES logos integrados con leve glow y separación equilibrada: "
            "ChatGPT (primera imagen) izquierda, Gemini (segunda — estrella multicolor + texto) centro, Claude (tercera — sunburst naranja + wordmark) derecha. "
            "Bajo los tres logos, una LLAVE DORADA GIGANTE flotando en el aire con halo dorado intenso y partículas doradas brillantes, simbolizando la API. Cables luminosos dorados conectan los 3 logos a la llave. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Los grandes modelos de IA — ChatGPT, Gemini o Claude — tienen una cosa que se llama API.' "
            "Debajo más pequeño: 'Es decir: tú puedes coger la API.' "
            "'API' destacada en dorado #E8B85E gigante." + REGLAS
        ),
    },
    7: {  # SIN Carlos — llave conectada
        "refs": [LOGOS / "chatgpt.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica conceptual MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: UNA LLAVE DORADA GIGANTE en el centro irradiando rayos de luz dorada, halo intenso, partículas doradas brillantes flotando. De la llave salen cables luminosos dorados hacia múltiples iconos de aplicaciones genéricas (mockups de apps con interfaces de chat, calendarios, documentos, hojas de cálculo) flotando alrededor con glow azul. "
            "Los logos de ChatGPT (primera imagen) y Claude (segunda imagen) integrados a los lados con halo cálido. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'La API es como una clave que te permite integrar sus modelos de IA en otras herramientas.' "
            "Debajo más pequeño: 'Y gracias a esa API, tú puedes conectar ChatGPT o cualquier IA a distintas aplicaciones.' "
            "'CLAVE' destacada en dorado #E8B85E." + REGLAS
        ),
    },
    8: {  # SIN Carlos — interfaces SaaS legal genéricas
        "refs": [LOGOS / "chatgpt.png", LOGOS / "gemini.jpg"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una pantalla mockup de ordenador moderna en el centro con interfaz GENÉRICA y BONITA tipo SaaS legal premium (fondo claro, sidebar izquierda con menú de chat, área central con conversación) — con etiqueta visible en la esquina: 'Powered by ChatGPT' (logo de ChatGPT — primera imagen — pequeño integrado allí, y logo de Gemini — segunda imagen — discreto detrás). "
            "Alrededor de la pantalla flotan documentos jurídicos con glow dorado: 'LEC', 'LECRIM', 'STS Tribunal Supremo', 'Sentencias' como capas de papeles flotando. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Lo que están haciendo es crear interfaces super bonitas donde conectan Gemini o ChatGPT a documentación jurídica.' "
            "Debajo más pequeño: 'Le meten la LEC, la LECRIM, sentencias del Supremo… y te lo venden a precio de oro.' "
            "Palabras 'LEC', 'LECRIM', 'Supremo', 'precio de oro' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    # === ACTO 3: PRUEBA + MATIZ ===
    9: {  # Carlos sí — testimonio personal
        "refs": [CARLOS, LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica COMPARATIVA MUY visual para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado central tres cuartos, expresión escandalizada / denunciando con dos manos abiertas señalando la comparativa de precios. "
            "A la izquierda de Carlos, el logo de ChatGPT (segunda imagen) sobre una etiqueta DORADA grande: '20 €/mes'. "
            "A la derecha, una caja mockup ficticia genérica de un producto LegalTech (sin marca real — color azul corporativo neutro, nombre borroso tipo 'LegalAI Pro') sobre etiqueta ROJA grande: '200 €/mes'. "
            "Una FLECHA ROJA GIGANTE y etiqueta '×10' brillando entre ambas indicando sobreprecio. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'He podido comprobar que una de estas IAs más famosas para abogados utiliza ChatGPT, pero te la venden 10 VECES MÁS CARA.' "
            "'10 VECES MÁS CARA' en color rojo #DC2626 gigante. NO usar marcas reales — todo genérico." + REGLAS
        ),
    },
    10: {  # SIN Carlos — pregunta + respuesta visual
        "refs": [],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Fondo navy con gradient dramático, partículas doradas finas, signos de interrogación '?' difuminados al fondo. Despacho legal al fondo en bokeh. "
            "En el centro vertical, dos bloques de tipografía perfectamente legibles en español: "
            "PRIMER BLOQUE arriba en blanco bold mayor: '¿Significa esto que no merezca la pena pagar ninguna de estas IAs?' "
            "Línea horizontal dorada fina separadora. "
            "SEGUNDO BLOQUE debajo en blanco: 'Pues yo creo que si no tienes ni idea de cómo usar ChatGPT o Claude...' "
            "Y debajo GIGANTE en dorado #E8B85E: 'SÍ.' "
            "Composición pregunta-respuesta con peso visual claro." + REGLAS
        ),
    },
    11: {  # SIN Carlos — billetes ahorro
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: BILLETES DE EUROS DORADOS volando suspendidos en el aire con leve halo dorado, símbolos € flotantes con glow intenso, monedas brillantes cayendo lentamente, atmósfera positiva de éxito y ahorro. Iluminación dorada cálida cinematográfica. Despacho legal al fondo en bokeh. "
            "En el centro vertical, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Pero a poco que sepas usarlo, te vas a ahorrar VARIOS MILES DE EUROS al año si pagas la herramienta original.' "
            "'VARIOS MILES DE EUROS' destacado en dorado #E8B85E gigante." + REGLAS
        ),
    },
    # === ACTO 4: SOLUCIÓN + CTA ===
    12: {  # Carlos sí — primera persona "nosotros"
        "refs": [CARLOS, LOGOS / "claude.png", LOGOS / "chrome.png", LOGOS / "vlex.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda, gesto de demostrar/presentar, mano señalando hacia los logos a su derecha como diciendo 'esto es lo que usamos'. "
            "A la derecha en composición horizontal: logo Claude (segunda imagen — sunburst naranja) izquierda, logo Chrome (tercera imagen — esfera multicolor) centro, logo vLex (cuarta imagen — texto azul) derecha. TODOS conectados por cables luminosos dorados con partículas digitales fluyendo entre ellos, halos cálidos alrededor, atmósfera tech premium. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Nosotros, por ejemplo, con Claude. Tiene una extensión que es Claude in Chrome, que te permite conectarte a bases de datos como vLex y extraer la sentencia que quieras.' "
            "'Claude', 'Claude in Chrome', 'vLex' y 'extraer la sentencia que quieras' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    13: {  # Carlos sí — didáctico
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA) RECORTADO e integrado a la izquierda, gesto SERIO y didáctico de profesor, dedo índice levantado / mano abierta señalando hacia el espectador como diciendo 'ojo, esto importa'. "
            "Despacho de abogados al fondo difuminado con biblioteca de derecho visible (libros jurídicos en cuero, balanza dorada, lámpara cálida, archivos). Iluminación dramática lateral cinematográfica. "
            "A la derecha de Carlos, tipografía sans-serif Black blanca perfectamente legible, texto literal exacto: "
            "'Pero claro: eso es algo que tienes que APRENDER.' "
            "'APRENDER' destacado en dorado #E8B85E GIGANTE." + REGLAS
        ),
    },
    14: {  # SIN Carlos — anuncio evento
        "refs": [LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: el logo de Claude (imagen adjunta — sunburst naranja + wordmark) flotando GIGANTE en el centro con halo cálido naranja-dorado intenso, partículas doradas radiantes, rayos de luz dorada, atmósfera de evento premium en directo. Despacho legal al fondo en bokeh. "
            "Alrededor del logo, jerarquía vertical de texto en español perfectamente legible: "
            "(1) Pequeño en blanco arriba: 'Y precisamente eso es lo que te vamos a enseñar...' "
            "(2) GIGANTE en dorado #E8B85E mayúsculas: 'MARTES 12 DE MAYO' "
            "(3) Mediano en blanco: 'Conferencia GRATIS de IA para abogados sobre Claude.' "
            "(4) Pequeño abajo: '19:00 · en directo'" + REGLAS
        ),
    },
    15: {  # Carlos sí — CTA
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista CTA para Instagram cuadrado. Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz evocando evento premium en directo. "
            "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, mano abierta hacia el espectador como invitando. "
            "A la derecha, jerarquía vertical de texto perfectamente legible en español: "
            "(1) Pequeño en blanco: 'Si quieres apuntarte:'. "
            "(2) Mediano blanco bold: 'Comenta la palabra' "
            "(3) Bloque dorado redondeado grande con la palabra en navy bold: 'CONFERENCIA' "
            "(4) Pequeño blanco: 'en los comentarios y te mando toda la información.' "
            "Esquina inferior con el logo de Derecho Virtual (segunda imagen — columna jónica dorada) pequeño integrado y junto en blanco: '@derechovirtual1'." + REGLAS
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
    if cfg["refs"]:
        b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    else:
        b64 = generate(cfg["prompt"], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
