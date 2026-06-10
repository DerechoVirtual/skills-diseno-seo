"""
Generador de los 16 slides del post "Skills para redactar demandas perfectas".
TODO con gpt-image-2 directo. Pillow JAMÁS.
"""
from __future__ import annotations
import argparse, base64, json, mimetypes, os, sys, time, uuid
from pathlib import Path
from urllib import request as urlreq
from urllib import error as urlerr

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
INBOX = ROOT / "assets/inbox/2026-05-05-skills-demandas"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-05-skills-demandas"

GEN_URL = "https://api.openai.com/v1/images/generations"
EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
QUALITY = "medium"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k:
        sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def generate(prompt: str, key: str) -> str:
    payload = {"model": MODEL, "prompt": prompt[:4000], "size": SIZE, "quality": QUALITY, "n": 1}
    req = urlreq.Request(GEN_URL,
                         data=json.dumps(payload).encode("utf-8"),
                         headers={"Authorization": f"Bearer {key}",
                                  "Content-Type": "application/json"},
                         method="POST")
    t0 = time.time()
    try:
        with urlreq.urlopen(req, timeout=300) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urlerr.HTTPError as e:
        sys.exit(f"ERROR /generations: {e.code} {e.read().decode('utf-8','replace')[:500]}")
    print(f"[ok] {time.time()-t0:.1f}s")
    return data["data"][0]["b64_json"]


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    boundary = f"----refs-{uuid.uuid4().hex}"
    parts = []
    def add(name: str, value: bytes, filename: str | None = None, ctype: str | None = None):
        parts.append(f"--{boundary}".encode())
        if filename:
            parts.append(f'Content-Disposition: form-data; name="{name}"; filename="{filename}"'.encode())
            parts.append(f"Content-Type: {ctype}".encode())
        else:
            parts.append(f'Content-Disposition: form-data; name="{name}"'.encode())
        parts.append(b"")
        parts.append(value)
    add("model", MODEL.encode())
    add("prompt", prompt[:4000].encode("utf-8"))
    add("size", SIZE.encode())
    add("quality", QUALITY.encode())
    add("n", b"1")
    for p in refs:
        ctype = mimetypes.guess_type(str(p))[0] or "image/png"
        add("image[]", p.read_bytes(), filename=p.name, ctype=ctype)
    parts.append(f"--{boundary}--".encode())
    parts.append(b"")
    body = b"\r\n".join(parts)
    req = urlreq.Request(EDIT_URL, data=body,
                         headers={"Authorization": f"Bearer {key}",
                                  "Content-Type": f"multipart/form-data; boundary={boundary}"},
                         method="POST")
    t0 = time.time()
    try:
        with urlreq.urlopen(req, timeout=300) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urlerr.HTTPError as e:
        sys.exit(f"ERROR /edits: {e.code} {e.read().decode('utf-8','replace')[:500]}")
    print(f"[ok edit] {time.time()-t0:.1f}s")
    return data["data"][0]["b64_json"]


ESTILO = (
    " Estilo coherente: fotorrealismo editorial cinematográfico premium calidad anuncio Forbes/Apple, "
    "fondo navy azul oscuro #0A1628 con gradients ricos y vignette dramático, iluminación con bokeh y rim-light sutil, "
    "partículas de polvo finas en el aire, profundidad fotográfica lente 50mm, "
    "tipografía sans-serif ultra-bold (peso Black) mayúsculas, blanco principal con acentos dorados #E8B85E, "
    "imagen cuadrada formato Instagram. "

    "REGLA TEXTO: TODO el texto renderizado en la imagen DEBE estar en ESPAÑOL. "
    "PROHIBIDO TOTALMENTE traducir frases al inglés o renderizar texto en inglés bajo ningún concepto. "
    "Texto perfectamente escrito sin erratas ni errores ortográficos en español. "

    "REGLA HUMANOS — CRÍTICA: si en la imagen aparece CUALQUIER persona humana, DEBE ser Carlos Rivero según la referencia fotográfica adjunta (hombre joven moreno, traje azul navy, cara y peinado IDÉNTICOS a la referencia). "
    "PROHIBIDO generar otro hombre genérico, ni un hombre parecido a Carlos pero distinto. "
    "Si el slide NO incluye explícitamente a Carlos en la descripción, entonces NO incluir ninguna persona humana en la imagen — ni siquiera de fondo, ni difuminada, ni en sombras. "
    "El nombre completo es 'Carlos Rivero' (NUNCA Ramírez ni similar). "

    "AMBIENTE despacho de abogados español: en el fondo (sutil, difuminado con bokeh, NUNCA protagonista) deben aparecer detalles de un despacho legal premium español: estanterías de madera oscura con libros jurídicos encuadernados en cuero, balanza de la justicia metálica dorada, archivos legales clásicos, mesa de despacho de madera noble, lámpara cálida dorada, papeles legales. Estos detalles dan contexto profesional sin saturar. "

    "Las referencias adjuntas (Carlos, logos, capturas) se integran de forma fotorrealista con sombras coherentes e iluminación natural, sin parecer pegadas. "
    "Carlos siempre recortado del fondo original e integrado en la nueva escena con luz coherente. "
    "Logos flotantes con leve glow y sombra suave, sin fondo recortado. "
    "Capturas de pantalla integradas como mockup en monitor con marco delgado, mostrando exactamente el contenido de la captura adjunta."
)


SLIDES = {
    1: {
        "refs": [],
        "prompt": (
            "Portada cinematográfica para Instagram cuadrado. Fondo navy azul oscuro muy dramático con gradient #050E1F a #1A2845, "
            "documentos legales premium volando suspendidos en el aire con iluminación lateral cálida tenue, partículas doradas dispersas, "
            "halo dorado central evocando éxito y maestría. Atmósfera de poster cinematográfico legal premium estilo Forbes. "
            "En el centro, tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, en cuatro líneas centradas: "
            "línea 1 'ASÍ ES COMO PUEDES', línea 2 'REDACTAR DEMANDAS', línea 3 'PERFECTAS DE 34 PÁGINAS' (con '34 PÁGINAS' en color dorado #E8B85E), línea 4 'USANDO LA IA'. "
            "Debajo del titular, pequeño y centrado en blanco: '@derechovirtual1'. "
            "Texto perfectamente escrito sin erratas en español." + ESTILO
        ),
    },
    2: {
        "refs": [],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado, atmósfera de fricción/escepticismo. Fondo navy con gradient. "
            "Como elemento visual decorativo: una piedra o tablet de piedra primitiva flotando con grietas, contrastando con un símbolo IA luminoso a su lado, "
            "evocando la oposición entre lo viejo y lo nuevo. Sin personas. Atmósfera editorial premium. "
            "Sobre la escena, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal exacto: "
            "'Y es que la mayoría de abogados que se niegan a utilizar la inteligencia artificial aún viven en el PALEOLÍTICO. Argumentan que ChatGPT no sirve porque le pides cualquier cosa y se inventa las sentencias y te redacta como un becario generalista.' "
            "La palabra 'PALEOLÍTICO' destacada en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    3: {
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (imagen adjunta — hombre joven moreno con traje azul navy, cara y peinado IDÉNTICOS a la referencia) "
            "RECORTADO del fondo original e integrado en una nueva escena con iluminación coherente. Carlos en posición central tres cuartos, "
            "expresión PENSATIVA y honesta, mirada baja hacia un lado, una mano apoyada bajo el mentón en gesto reflexivo, como recordando algo que le pasaba. "
            "Despacho moderno con biblioteca de derecho difuminada al fondo, iluminación cálida lateral cinematográfica. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Y la verdad es que llevan razón. A mí esto me ocurría hasta hace unos meses.' "
            "La frase 'A mí esto me ocurría' destacada en color dorado #E8B85E. Texto sin errores." + ESTILO
        ),
    },
    4: {
        "refs": [CARLOS, INBOX / "01_chatgpt_prompt_divorcio.png", LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre traje navy, cara IDÉNTICA) "
            "RECORTADO del fondo e integrado a la izquierda, mirando una pantalla, expresión concentrada. "
            "A la derecha, una pantalla mockup moderna con marco fino mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (interfaz de ChatGPT con el prompt de Carlos visible: 'Oye ChatGPT, redáctame una demanda para mi cliente que se quiere divorciar') — el contenido idéntico a la referencia, perfectamente legible. "
            "El logo de ChatGPT (tercera imagen adjunta) pequeño en la esquina superior derecha de la pantalla, con leve glow blanco. "
            "Despacho moderno difuminado al fondo. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Cogía ChatGPT y le pedía: redáctame una demanda para mi cliente que se quiere divorciar.' "
            "Texto sin errores ortográficos en español." + ESTILO
        ),
    },
    5: {
        "refs": [INBOX / "02_chatgpt_demanda_inventada.png", LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. En el centro flota una pantalla de ordenador moderna con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (escrito jurídico de ChatGPT con encabezado 'AL JUZGADO DE PRIMERA INSTANCIA' y secciones de demanda) — el contenido nítido idéntico a la referencia. "
            "Sobre el escrito, tres CÍRCULOS ROJOS GRUESOS pintados a mano alzada (estilo subrayado profesor con tinta roja) sobre fragmentos del texto, y junto a cada círculo una etiqueta roja redondeada con texto blanco bold mayúsculas que dice exactamente 'INVENTADA'. "
            "Halo rojo de alerta detrás del monitor, partículas de error rojas. "
            "Esquina inferior derecha el logo de ChatGPT (segunda imagen adjunta) integrado pequeño con leve glow. "
            "En la parte superior, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'¿El resultado? Una demanda donde todas las sentencias eran INVENTADAS, y que tenía que volver a redactar a mano.' "
            "La palabra 'INVENTADAS' destacada en color rojo brillante #DC2626. Texto sin errores." + ESTILO
        ),
    },
    6: {
        "refs": [LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado de momento de revelación. Fondo navy con gradient y un halo cálido naranja-dorado central muy luminoso evocando un descubrimiento épico. "
            "En el centro flota grande el logo de Claude (imagen adjunta — sunburst naranja + wordmark) con un halo naranja-dorado intenso, partículas doradas brillantes irradiando. "
            "Sobre la escena, en la parte superior, badge dorado horizontal redondeado pequeño con texto en navy oscuro bold mayúsculas: 'NOVIEMBRE 2025'. "
            "Debajo, tipografía sans-serif Black blanca centrada, en dos líneas, texto literal exacto: "
            "'Hasta que en noviembre todo cambió con la llegada de las SKILLS.' "
            "La palabra 'SKILLS' destacada en color dorado #E8B85E gigante. Texto sin errores." + ESTILO
        ),
    },
    7: {
        "refs": [LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica minimalista para Instagram cuadrado. SIN PERSONAS HUMANAS en la imagen, ni Carlos ni nadie — solo tipografía, logo y ambiente. "
            "Fondo navy con gradient y partículas finas, con detalles de despacho de abogados difuminados al fondo (estantería con libros jurídicos, balanza de la justicia, lámpara cálida) en bokeh suave. "
            "En el centro, una pregunta gigante en tipografía sans-serif Black ultra-bold blanca: '¿QUÉ ES UNA SKILL?' (con la palabra 'SKILL' en color dorado #E8B85E). "
            "Debajo, en tipografía sans-serif Black blanca más pequeña pero perfectamente legible, texto literal exacto en español: "
            "'Las skills son conjuntos de instrucciones acerca de cómo realizar una determinada tarea.' "
            "Las palabras 'conjuntos de instrucciones' destacadas en dorado #E8B85E. "
            "En la esquina superior derecha, integrado pequeño con leve glow, el logo de Claude (imagen adjunta). "
            "Texto perfectamente escrito en español sin errores ortográficos." + ESTILO
        ),
    },
    8: {
        "refs": [LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica conceptual para Instagram cuadrado. Diagrama visual: a la izquierda un libro/manual abierto luminoso (representa el manual de instrucciones), una flecha luminosa dorada en el centro apuntando a la derecha, y a la derecha el logo de Claude (imagen adjunta — sunburst naranja) con halo cálido. Como diciendo 'manual + IA = skill'. "
            "Fondo navy con gradient, partículas doradas finas. "
            "Sobre la escena, en la parte superior, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Le cargas a la IA un MANUAL sobre cómo realizar un trabajo concreto. Por ejemplo: redactar una demanda.' "
            "Las palabras 'MANUAL' y 'redactar una demanda' destacadas en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    9: {
        "refs": [LOGOS / "chatgpt.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica comparativa para Instagram cuadrado. Pantalla dividida en dos mitades: a la izquierda con tono más oscuro/desaturado el logo de ChatGPT (primera imagen adjunta) con una gran X ROJA encima tachándolo, y debajo en blanco bold mayúsculas: 'NO'. "
            "A la derecha con tono cálido y vibrante el logo de Claude (segunda imagen adjunta — sunburst naranja) con un check dorado encima, y debajo en blanco bold mayúsculas: 'SÍ'. "
            "Una línea separadora vertical fina dorada en el centro entre las dos mitades. Fondo navy con gradient. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Las skills NO funcionan en ChatGPT. Funcionan en Claude.' "
            "La palabra 'NO' destacada en color rojo #DC2626 y 'Claude' en dorado #E8B85E. Texto sin errores." + ESTILO
        ),
    },
    10: {
        "refs": [CARLOS, LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre traje navy, cara IDÉNTICA) "
            "RECORTADO del fondo e integrado a la izquierda, gesto seguro de profesor explicando, mano abierta señalando hacia el espectador, expresión confiada. "
            "A la derecha en el aire, el logo de Claude (segunda imagen adjunta) flotando con halo cálido dorado. "
            "Despacho moderno difuminado al fondo. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Por eso la clave para redactar estos escritos es crearte BUENAS SKILLS.' "
            "Las palabras 'BUENAS SKILLS' destacadas en color dorado #E8B85E. Texto sin errores." + ESTILO
        ),
    },
    11: {
        "refs": [INBOX / "03_claude_skill_creator.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. En el centro flota una pantalla mockup de la app Claude Desktop con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (interfaz Claude con saludo '¡Carlos ha vuelto!' y un campo de prompt con '/skill-creator quiero crear una skill para redactar demandas de divorcio') — contenido nítido idéntico a la referencia. "
            "Esquina superior derecha de la pantalla con el logo de Claude (segunda imagen adjunta) pequeño con leve glow. "
            "Fondo navy con gradient cálido sutil naranja en el centro. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Crea cuenta en Claude, descárgalo y pídele: Quiero que me crees una skill para redactar demandas de divorcio.' "
            "Las palabras 'crea una skill' destacadas en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    12: {
        "refs": [CARLOS, LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre traje navy, cara IDÉNTICA) "
            "RECORTADO del fondo e integrado a la izquierda, GESTO de arrastrar/soltar archivos: una mano levantada como sosteniendo o soltando documentos digitales en el aire. "
            "A la derecha, varios iconos grandes de archivos PDF flotando ordenadamente con leve glow azul (representan demandas tuyas siendo cargadas), uno detrás de otro como un stack de documentos, y al final el logo de Claude (segunda imagen adjunta) recibiéndolos con halo cálido. "
            "Líneas luminosas doradas fluyendo desde los PDFs hacia el logo de Claude representando carga de contexto. "
            "Despacho moderno difuminado al fondo. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Y aquí está el truco: le das CONTEXTO añadiéndole un par de demandas tuyas. Y le das a enviar.' "
            "La palabra 'CONTEXTO' destacada en color dorado #E8B85E. Texto sin errores." + ESTILO
        ),
    },
    13: {
        "refs": [INBOX / "04_claude_skill_creada.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. En el centro flota una pantalla mockup de Claude con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (panel de skill 'demandas-civiles' con descripción y código SKILL.md visible — Skill: Redacción de Demandas Civiles, secciones, etc.) — contenido nítido idéntico a la referencia, perfectamente legible. "
            "Halo dorado intenso alrededor de la pantalla evocando éxito. Partículas doradas brillantes flotando. Fondo navy con gradient cálido. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'El resultado, en pocos minutos: una skill SUPER-DESARROLLADA con todos los parámetros para realizar la tarea.' "
            "Las palabras 'SUPER-DESARROLLADA' destacadas en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    14: {
        "refs": [INBOX / "05_claude_prompt_demanda.png", LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. En el centro flota una pantalla mockup de Claude con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (nueva conversación titulada 'Demanda de pensión compensatoria para Luis' con el prompt visible: 'oye claude redactame demanda completa sobre pension compensatoria para el caso de Luis') — contenido nítido idéntico a la referencia. "
            "Esquina superior derecha el logo de Claude (segunda imagen adjunta) pequeño con leve glow indicando 'skill activada'. "
            "Halo cálido naranja alrededor de la pantalla. Fondo navy con gradient. "
            "En la parte superior de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'¿Y para activarla? Nueva conversación, le pides una demanda y YA LA TIENES LISTA.' "
            "Las palabras 'YA LA TIENES LISTA' destacadas en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    15: {
        "refs": [INBOX / "02_chatgpt_demanda_inventada.png", INBOX / "06_demanda_completa_word.png"],
        "prompt": (
            "Escena cinematográfica COMPARATIVA para Instagram cuadrado. Pantalla dividida verticalmente en dos mitades por una línea fina dorada vertical en el centro: "
            "- MITAD IZQUIERDA con tono rojizo desaturado: pantalla mockup mostrando EXACTAMENTE el contenido de la primera imagen adjunta (demanda corta de ChatGPT). En la parte superior izquierda un badge ROJO redondeado con texto blanco bold: 'ANTES — CHATGPT'. Ambiente más oscuro con halo rojo de alerta. "
            "- MITAD DERECHA con tono dorado vibrante: pantalla mockup mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (documento Word de demanda completa, larga, profesional, con texto denso y formato legal). En la parte superior derecha un badge DORADO redondeado con texto navy bold: 'DESPUÉS — CLAUDE + SKILL'. Ambiente cálido con halo dorado de éxito. "
            "Las dos pantallas con marco fino integrado, contenido nítido idéntico a las referencias. "
            "Fondo navy con gradient. "
            "En la parte superior de la imagen, sobre la línea separadora, tipografía sans-serif Black blanca centrada gigante, texto literal exacto: 'MIRA LA DIFERENCIA'. "
            "En la parte inferior de la imagen, debajo de las dos pantallas, una línea pequeña en blanco centrada: 'De demanda inventada a 34 PÁGINAS reales con jurisprudencia verificada.' "
            "El '34 PÁGINAS' destacado en dorado #E8B85E. Texto sin errores." + ESTILO
        ),
    },
    16: {
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Escena cinematográfica CTA evento para Instagram cuadrado. Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz que evocan un evento premium en directo. "
            "Carlos (primera imagen adjunta — mismo hombre traje navy IDÉNTICA cara y peinado) RECORTADO del fondo e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, mano abierta hacia el espectador como invitando. "
            "A la derecha, jerarquía vertical de texto perfectamente legible: "
            "(1) Pequeño en blanco arriba: '¿Quieres aprender a crear buenas skills como abogado?'. "
            "(2) GIGANTE en dorado #E8B85E mayúsculas: '12 DE MAYO'. "
            "(3) Mediano en blanco: '19:00 · CLASE GRATIS EN DIRECTO'. "
            "(4) Línea separadora dorada fina horizontal. "
            "(5) En blanco: 'Comenta:'. "
            "(6) Bloque dorado redondeado grande con la palabra en navy oscuro centrada: 'CONFERENCIA'. "
            "(7) Esquina inferior con el logo de Derecho Virtual (segunda imagen adjunta) pequeño integrado y junto en blanco: '@derechovirtual1'. "
            "Texto perfectamente escrito en español sin errores." + ESTILO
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
