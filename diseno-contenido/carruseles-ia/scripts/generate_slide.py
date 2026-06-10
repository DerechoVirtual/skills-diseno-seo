"""
Generador de slides — TODO con gpt-image-2 directo.

REGLA CARDINAL: gpt-image-2 hace TODO. Pillow JAMÁS.
- Sin referencias  -> /v1/images/generations
- Con referencias  -> /v1/images/edits (multipart con image[] array)
"""
from __future__ import annotations
import argparse, base64, json, mimetypes, os, sys, time, uuid
from pathlib import Path
from urllib import request as urlreq
from urllib import error as urlerr

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
INBOX = ROOT / "assets/inbox/2026-05-05-jurisprudencia"
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-05-jurisprudencia"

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
    """Sin referencias. Devuelve b64."""
    payload = {
        "model": MODEL,
        "prompt": prompt[:4000],
        "size": SIZE,
        "quality": QUALITY,
        "n": 1,
    }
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
    """Con referencias. Multipart con image[] array. Devuelve b64."""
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


# ---------- prompts + refs por slide ----------

ESTILO = (
    " Estilo coherente: fotorrealismo editorial cinematográfico premium calidad anuncio Forbes/Apple, "
    "fondo navy azul oscuro #0A1628 con gradients ricos y vignette dramático, iluminación con bokeh y rim-light sutil, "
    "partículas de polvo finas en el aire, profundidad fotográfica lente 50mm, "
    "tipografía sans-serif ultra-bold (peso Black) mayúsculas, blanco principal con acentos dorados #E8B85E, "
    "imagen cuadrada formato Instagram. Texto perfectamente escrito sin errores ortográficos en español. "
    "Las referencias adjuntas (Carlos, logos, capturas) se integran de forma fotorrealista con sombras coherentes e iluminación natural, sin parecer pegadas. "
    "Carlos siempre recortado del fondo original e integrado en la nueva escena con luz coherente. "
    "Logos flotantes con leve glow y sombra suave, sin fondo recortado. "
    "Capturas de pantalla integradas como mockup en monitor con marco delgado, mostrando exactamente el contenido de la captura adjunta."
)


SLIDES = {
    1: {
        "refs": [],
        "prompt": (
            "Portada cinematográfica para Instagram, formato cuadrado. "
            "Escena: fondo navy azul oscuro muy dramático con gradient #050E1F a #1A2845, "
            "fragmentos de papel rasgado de documentos legales antiguos flotando suspendidos en el aire con iluminación lateral cálida tenue, "
            "partículas de tinta y polvo dispersas, halos rojos sutiles en las esquinas evocando alerta. "
            "Atmósfera de poster de película thriller legal premium. "
            "Sobre la escena, en el centro vertical, tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, en cuatro líneas centradas y JUSTIFICADAS al centro: "
            "línea 1 'CÓMO EVITAR', línea 2 'QUE LA IA', línea 3 'SE INVENTE', línea 4 'JURISPRUDENCIA' (esta última en color dorado #E8B85E). "
            "Encima del titular, un pequeño badge horizontal rojo redondeado con texto blanco bold mayúsculas que dice exactamente 'ALERTA IA'. "
            "Debajo del titular, pequeño y centrado en blanco, el texto exacto: '@derechovirtual1'. "
            "Texto perfectamente escrito sin erratas, en español." + ESTILO
        ),
    },
    2: {
        "refs": [INBOX / "01_chatgpt_escrito_inventado.png", LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. En el centro flota un monitor de ordenador moderno con marco fino negro mostrando EXACTAMENTE el contenido de la primera imagen adjunta: un escrito jurídico con citas STS de 2008, 2010 y 2012 — el texto del escrito debe verse nítido y legible idéntico a la referencia. "
            "Sobre las tres citas STS del escrito hay tres CÍRCULOS ROJOS GRUESOS pintados a mano alzada (estilo subrayado de profesor con tinta roja), y junto a cada círculo una etiqueta roja redondeada con texto blanco bold mayúsculas que dice exactamente 'INVENTADA'. "
            "Halo rojo de alerta detrás del monitor, partículas de error rojas flotando. "
            "Encima del monitor, badge horizontal rojo grande con texto blanco bold mayúsculas: 'ESTO ES LO QUE TE DEVUELVE CHATGPT'. "
            "Esquina inferior derecha: el logo de ChatGPT (segunda imagen adjunta) integrado pequeño con leve glow. "
            "Despacho de abogado moderno difuminado al fondo con bokeh." + ESTILO
        ),
    },
    3: {
        "refs": [LOGOS / "chatgpt.png", LOGOS / "cendoj.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. A la izquierda, el logo de ChatGPT (primera imagen adjunta) flotando con glow blanco. "
            "A la derecha, el banner del CENDOJ Centro de Documentación Judicial (segunda imagen adjunta) integrado limpio con glow azul. "
            "Entre ambos en el centro, un cable digital luminoso azul que se ROMPE con un símbolo rojo gigante de PROHIBICIÓN (X enorme rojo) bloqueando la conexión, partículas rojas de error saltando. "
            "Mostrando claramente que ChatGPT NO puede acceder al CENDOJ. "
            "En la mitad inferior de la imagen, tipografía sans-serif Black blanca perfectamente legible centrada en varias líneas, texto literal exacto: "
            "'Si le pides a ChatGPT que te busque jurisprudencia, lo más normal es que lo haga MAL porque no tiene acceso en tiempo real al CENDOJ.' "
            "Las palabras 'MAL' y 'CENDOJ' destacadas en color dorado #E8B85E. Texto perfectamente escrito sin errores en español." + ESTILO
        ),
    },
    4: {
        "refs": [CARLOS, LOGOS / "chatgpt.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (hombre joven moreno con traje azul navy y corbata oscura, según la primera imagen adjunta — su cara, peinado, barba sutil y vestimenta IDÉNTICOS a la referencia) aparece sentado frente a un escritorio moderno, RECORTADO del fondo original e integrado en una nueva escena con iluminación coherente. "
            "Carlos tiene un GESTO DE FRUSTRACIÓN claro: una mano apoyada en la frente o pellizcándose el puente de la nariz, ojos cerrados o entornados, expresión de exasperación clara. "
            "Frente a él, la pantalla del ordenador muestra el logo de ChatGPT (segunda imagen adjunta) con efecto GLITCH digital intenso: distorsión rojo/cian, fragmentos de texto deshaciéndose, partículas de error rojas saltando, líneas de scan. "
            "Despacho moderno con biblioteca de derecho difuminada al fondo, iluminación cálida lateral, profundidad cinematográfica. "
            "En la parte SUPERIOR de la imagen, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal exacto: "
            "'El resultado es que ChatGPT alucina, a ti te devuelve algo inventado y te hace perder el tiempo.' "
            "La palabra 'alucina' destacada en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    5: {
        "refs": [CARLOS, LOGOS / "claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre con traje azul navy, cara y peinado IDÉNTICOS a la referencia) RECORTADO del fondo e integrado en nueva escena con iluminación coherente. "
            "Carlos está de pie a la izquierda con expresión confiada y abierta, ligera sonrisa segura, el brazo derecho extendido hacia la derecha en gesto de PRESENTAR/MOSTRAR algo. "
            "A la derecha, en el aire, flota un holograma luminoso del logo de Claude (segunda imagen adjunta — sunburst naranja y wordmark) con un HALO cálido naranja-dorado a su alrededor que ilumina la escena con tono cálido. "
            "Despacho premium con biblioteca al fondo difuminada, iluminación dramática tipo retrato editorial. "
            "En la parte SUPERIOR de la imagen, tipografía sans-serif Black blanca centrada perfectamente legible, en dos líneas, texto literal exacto: "
            "'En su lugar, nosotros usaremos Claude.' "
            "La palabra 'Claude' destacada en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    6: {
        "refs": [CARLOS, INBOX / "10_menu_conectores_claude.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre traje navy, cara IDÉNTICA) RECORTADO del fondo e integrado en nueva escena. "
            "Carlos a la izquierda señalando con la mano abierta hacia la derecha, gesto explicativo de presentar/mostrar, expresión confiada. "
            "A la derecha, ocupando aproximadamente el 55-60% del ancho, una pantalla flotante mockup moderna con marco fino mostrando EXACTAMENTE el contenido de la segunda imagen adjunta: el menú de Conectores de Claude.ai con su lista visible (sección Web con Gmail Google Drive, sección Escritorio con Claude in Chrome INCLUIDO, etc.) — el contenido debe verse nítido y legible idéntico a la referencia. "
            "Glow azul suave alrededor de la pantalla, despacho moderno difuminado al fondo. "
            "En la parte SUPERIOR de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Claude tiene una función que son los conectores.' "
            "La palabra 'conectores' destacada en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    7: {
        "refs": [LOGOS / "claude.png", LOGOS / "chrome.png", INBOX / "02_claude_in_chrome_badge.png"],
        "prompt": (
            "Escena cinematográfica para Instagram cuadrado. En el centro de la imagen, dos elementos potentes flotando con glow: a la izquierda el logo de Claude (sunburst naranja + wordmark, primera imagen adjunta), a la derecha el logo de Chrome (esfera multicolor, segunda imagen adjunta). "
            "Entre ambos un haz de LUZ luminoso azul-naranja conectándolos en el aire, con partículas digitales fluyendo entre los dos logos. "
            "Justo bajo los dos logos, integrado y centrado, el badge horizontal 'Claude in Chrome' con su etiqueta 'Beta' (tercera imagen adjunta) — idéntico a la referencia, mismo tipo de letra. "
            "Fondo navy oscuro con sutiles líneas de cuadrícula tech azules muy tenues, profundidad cinematográfica. "
            "En la parte SUPERIOR de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Uno de ellos es Claude in Chrome.' "
            "La frase 'Claude in Chrome' destacada en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    8: {
        "refs": [LOGOS / "chrome.png", LOGOS / "vlex.png", LOGOS / "cendoj.png"],
        "prompt": (
            "Escena cinematográfica tech para Instagram cuadrado. En el centro flota grande el logo de Chrome (primera imagen adjunta — esfera multicolor) irradiando rayos luminosos dorados hacia abajo. "
            "En la parte INFERIOR IZQUIERDA, integrado el logo de vLex (segunda imagen adjunta — texto azul 'vlex'). En la parte INFERIOR DERECHA, integrado el banner del CENDOJ (tercera imagen adjunta). "
            "Líneas de luz dorada brillante conectan Chrome con vLex y con CENDOJ representando flujos de conexión digital a bases de datos. Partículas digitales tech flotantes, atmósfera 3D premium tipo info-graphic, profundidad cinematográfica. "
            "En la parte SUPERIOR de la imagen, tipografía sans-serif Black blanca centrada, texto literal exacto: "
            "'Claude in Chrome te permite conectarte a través de tu navegador a bases de datos.' "
            "La frase 'bases de datos' destacada en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    9: {
        "refs": [CARLOS, LOGOS / "claude.png", LOGOS / "vlex.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre traje navy, cara y peinado IDÉNTICOS) RECORTADO del fondo e integrado a la izquierda de la escena. "
            "Carlos con la mano abierta señalándose el pecho con gesto claro de PRIMERA PERSONA, expresión segura como diciendo 'yo'. "
            "A la derecha de Carlos, dos logos flotando uno junto al otro conectados por un cable luminoso dorado: el logo de Claude (segunda imagen adjunta — sunburst naranja) y el logo de vLex (tercera imagen adjunta — texto azul 'vlex'). Glow cálido alrededor de los logos. "
            "Despacho moderno difuminado al fondo. "
            "En la parte SUPERIOR de la imagen, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal exacto: "
            "'Por ejemplo, yo tengo conectada mi cuenta de Claude con vLex para verificar siempre que la jurisprudencia que uso sea la correcta.' "
            "Las palabras 'Claude', 'vLex' y 'verificar' destacadas en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    10: {
        "refs": [CARLOS, INBOX / "04_claude_prompt_demanda.png", INBOX / "03_claude_vlex_pension.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Carlos (primera imagen adjunta — mismo hombre traje navy IDÉNTICO) RECORTADO del fondo e integrado en la parte INFERIOR IZQUIERDA, escribiendo en un teclado de portátil, perfil tres cuartos, expresión concentrada. "
            "Sobre/junto a Carlos, dos pantallas mockup con marco fino flotando: "
            "(a) la primera pantalla muestra EXACTAMENTE el contenido de la segunda imagen adjunta — Claude.ai con el prompt 'oye claude redactame demanda completa sobre pension compensatoria para el caso de Luis'. "
            "(b) la segunda pantalla muestra EXACTAMENTE el contenido de la tercera imagen adjunta — Claude operando vLex con búsqueda 'pension compensatoria tribunal supremo jurisprudencia' y resultados STS reales. "
            "Las dos pantallas con glow azul, integradas en composición cinematográfica con flecha luminosa dorada de la primera a la segunda. "
            "Parte SUPERIOR, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal exacto: "
            "'De esta forma, cada vez que prompteo Oye Claude prepárame una demanda para mi cliente, Claude revisa y verifica que la jurisprudencia esté correcta.' "
            "Las palabras 'Claude', 'verifica' y 'jurisprudencia' destacadas en color dorado #E8B85E. Texto sin errores en español." + ESTILO
        ),
    },
    11: {
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista CTA evento para Instagram cuadrado. Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz que evocan un evento premium en directo. "
            "Carlos (primera imagen adjunta — mismo hombre traje navy IDÉNTICA cara y peinado) RECORTADO del fondo e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, una mano abierta hacia el espectador como invitando a la clase. "
            "A la derecha de Carlos, jerarquía vertical de texto perfectamente legible: "
            "(1) Pequeño en blanco arriba, texto literal: 'Si quieres aprender a hacer esto:'. "
            "(2) GIGANTE en color dorado #E8B85E mayúsculas: '12 DE MAYO'. "
            "(3) Mediano en blanco debajo: '19:00 · CLASE GRATIS EN DIRECTO'. "
            "(4) Una línea separadora dorada fina horizontal. "
            "(5) En blanco: 'Comenta:'. "
            "(6) Bloque dorado redondeado grande con la palabra en navy oscuro centrada: 'CONFERENCIA'. "
            "(7) Esquina inferior: el logo de Derecho Virtual (segunda imagen adjunta — columna jónica dorada con texto 'DERECHO VIRTUAL') pequeño integrado, junto al texto blanco '@derechovirtual1'. "
            "Texto perfectamente escrito en español sin errores ortográficos, sin watermarks añadidos." + ESTILO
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
