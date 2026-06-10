"""
Carrusel "¿Está la IA sustituyendo el trabajo de los abogados?" — 15 slides 1024x1024.
TODO con gpt-image-2 directo. 5 reglas de oro + máxima riqueza visual + Carlos ~30%.
Quality: low (cola medium saturada). Carlos en slides 1, 9, 11, 13, 15 (33%).
"""
from __future__ import annotations
import argparse, base64, json, mimetypes, os, subprocess, sys, tempfile, time, uuid
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
INBOX = ROOT / "assets/inbox/2026-05-06-estafa-ias-abogados"  # reutilizamos esta carpeta
LOGOS = ROOT / "assets/logos"
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
OUTPUT_DIR = ROOT / "outputs/2026-05-07-sustituyendo-abogados"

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
    "(5) MÁXIMA RIQUEZA VISUAL EXAGERADA: cada slide DEBE estar lleno de elementos visuales — logos flotantes con glow, mockups, gráficos, partículas, halos, símbolos, capas de profundidad, iluminación dramática. PROHIBIDO slides vacíos o planos. "
    "(6) Sin watermarks añadidos."
)


SLIDES = {
    # === ACTO 1: Pregunta + objeción + tesis ===
    1: {  # Carlos sí — portada
        "refs": [CARLOS],
        "prompt": (
            "PORTADA cinematográfica MUY visual para Instagram cuadrado. Fondo navy oscuro #050E1F a #1A2845 con gradient dramático, vignette potente, partículas doradas. "
            "Carlos Rivero (imagen adjunta — hombre joven moreno traje azul navy, cara IDÉNTICA a la referencia) RECORTADO e integrado a la izquierda con expresión SERIA y de denuncia, mirando frontal al espectador. "
            "Alrededor, siluetas difuminadas de robots/IA estilo silicio reemplazando figuras de abogados con toga (concepto de sustitución). Despacho legal al fondo en bokeh. "
            "En la parte central-derecha, tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, varias líneas: "
            "'¿ESTÁ LA IA / SUSTITUYENDO / EL TRABAJO DE LOS / ABOGADOS?' "
            "(la palabra 'SUSTITUYENDO' destacada en color rojo brillante #DC2626 GIGANTE). "
            "Esquina inferior: '@derechovirtual1'." + REGLAS
        ),
    },
    2: {  # Sin Carlos — máquina de vapor
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una MÁQUINA DE VAPOR antigua del siglo XIX en primer plano lateral, con humo blanco saliendo de la chimenea y engranajes de bronce visibles, iluminación cálida sepia/dorada estilo grabado vintage. Alrededor flotan partículas de hollín y chispas con halo dorado. Despacho legal al fondo en bokeh ligeramente desaturado. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal en español: "
            "'Muchos juristas argumentan que la IA no sustituirá a los abogados porque comete errores y se inventa datos.' "
            "Debajo: 'Pero es un argumento muy pobre: la MÁQUINA DE VAPOR también cometía errores en sus inicios y acabó REVOLUCIONANDO EL MUNDO.' "
            "'MÁQUINA DE VAPOR' y 'REVOLUCIONANDO EL MUNDO' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    3: {  # Sin Carlos — productividad
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una flecha gigante dorada apuntando hacia ARRIBA en el centro con halo dorado intenso, partículas brillantes irradiando, gráfico de productividad subiendo exponencialmente al fondo. Alrededor, siluetas de iconos de empleados desapareciendo / disolviéndose en pixeles. Despacho legal difuminado al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Solo hay que aplicar un poco de lógica para entender que la IA va a acabar con MILES DE EMPLEOS en la abogacía.' "
            "Debajo más grande: 'Y el motivo es solo una palabra:' "
            "Y debajo GIGANTE en dorado #E8B85E mayúsculas: 'PRODUCTIVIDAD.' "
            "'MILES DE EMPLEOS' destacada en color rojo brillante #DC2626." + REGLAS
        ),
    },
    # === ACTO 2: Caso real con datos ===
    4: {  # Sin Carlos — noticia El País
        "refs": [INBOX / "02_noticia_elpais_despidos.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "En el centro flota una pantalla mockup con marco fino mostrando EXACTAMENTE el contenido de la imagen adjunta (titular de El País 'Nubarrones en los despachos de abogados: la IA ya sustituye algunos puestos' con imagen del despacho Baker McKenzie en 100 New Bridge Street) — pantalla nítida idéntica a la referencia. "
            "Alrededor de la pantalla: nubes de tormenta gris-azuladas con relámpagos sutiles, partículas de papeles cayendo (como despidos físicos), atmósfera dramática. Despacho legal al fondo difuminado. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Hace poco, uno de los MAYORES DESPACHOS DE ESPAÑA — que lleva Ley de Segunda Oportunidad — ha despedido a DECENAS DE TRABAJADORES.' "
            "'MAYORES DESPACHOS DE ESPAÑA' y 'DECENAS DE TRABAJADORES' destacadas en color rojo #DC2626." + REGLAS
        ),
    },
    5: {  # Sin Carlos — 10 trabajadores con tareas
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: 10 ICONOS estilizados de figuras corporativas (siluetas tipo iconos en color blanco con bordes dorados) ordenados en cuadrícula 2x5 o 5x2, cada uno con un pequeño icono distintivo encima representando una tarea diferente: pluma de escribir, sobre de email, teléfono, documento judicial, calendario, balanza, archivo, libro, carpeta, campana de notificación. Halo dorado tenue alrededor del grupo. Despacho legal al fondo difuminado. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Antes, este despacho necesitaba 10 PERSONAS para redactar escritos, atender clientes, responder correos, coger llamadas, gestionar notificaciones judiciales...' "
            "'10 PERSONAS' destacado en dorado #E8B85E gigante." + REGLAS
        ),
    },
    6: {  # Sin Carlos — productividad disparada
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una GRÁFICA / cohete dorado disparándose verticalmente hacia el cielo con estela de fuego y partículas, dejando una línea de productividad ascendente exponencial detrás (curva pronunciada hacia arriba). Iconos de IA flotando alrededor, halo dorado intenso. Despacho legal al fondo difuminado. "
            "En el centro, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal grande: "
            "'¿Qué es lo que ocurre? Que la IA te DISPARA la productividad.' "
            "'DISPARA' destacada en dorado #E8B85E gigante." + REGLAS
        ),
    },
    7: {  # Sin Carlos — comparativa 10 → 2
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual COMPARATIVA para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: a la izquierda, '10' GIGANTE en blanco con 10 iconos de figuras corporativas pequeñas debajo. Una FLECHA roja gigante apuntando hacia la derecha. A la derecha, '2' GIGANTE en color rojo brillante #DC2626 con solo 2 iconos pequeños debajo. Atmósfera de cambio drástico, partículas dispersas. Despacho legal al fondo difuminado. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Ahora, en vez de necesitar 10 personas para todo ese trabajo administrativo, vas a necesitar solo 2.' "
            "Los números '10' y '2' destacados a sus tamaños correspondientes." + REGLAS
        ),
    },
    8: {  # Sin Carlos — 8 fuera
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: 8 ICONOS de figuras corporativas SALIENDO del cuadro (saliendo por un lado de la imagen), con sus maletines, líneas dinámicas indicando movimiento de salida. Una puerta de cristal abierta y una flecha roja gigante hacia el exterior. Atmósfera dramática gris-rojiza. Despacho legal al fondo. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'¿Necesitas gente que verifique el trabajo? Sí, pero mucha menos.' "
            "Debajo más grande en dorado #E8B85E: 'De los 10 que hemos visto antes, 8 SE VAN A LA CALLE.' "
            "'8 SE VAN A LA CALLE' destacado en color rojo brillante #DC2626 gigante." + REGLAS
        ),
    },
    # === ACTO 3: Pero hay quien gana más que nunca ===
    9: {  # Carlos sí — testimonio
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda, expresión confiada con ligera sonrisa segura, una mano abierta hacia el espectador. "
            "Alrededor de Carlos, billetes de euro dorados volando suspendidos con halo dorado, símbolos € flotantes, atmósfera positiva de éxito. Despacho legal al fondo difuminado. "
            "A la derecha, tipografía sans-serif Black blanca perfectamente legible, texto literal: "
            "'¿Esto le va a ocurrir a TODOS los abogados? NO.' "
            "Debajo más pequeño: 'De hecho, hay abogados que están GANANDO MÁS QUE NUNCA gracias a la IA. Y lo hacen por dos motivos.' "
            "'NO' y 'GANANDO MÁS QUE NUNCA' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    10: {  # Sin Carlos — Skills + Claude + Cowork
        "refs": [LOGOS / "claude.png", INBOX / "03_cowork_interfaz.png"],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Composición: a la izquierda, el logo de Claude (primera imagen adjunta — sunburst naranja + wordmark) flotando con halo cálido. "
            "A la derecha, una pantalla mockup con marco fino mostrando EXACTAMENTE el contenido de la segunda imagen adjunta (interfaz de Cowork con 'Vamos a completar algo de tu lista', 'Aprende a usar Cowork de forma segura' y lista de tareas) — pantalla nítida idéntica. "
            "Cables luminosos dorados conectando el logo Claude con la pantalla Cowork. Iconos de skills/agentes flotando con glow. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'EL PRIMER MOTIVO: están aprendiendo a usar la IA mejor que sus compañeros.' "
            "Debajo más pequeño: 'Saben qué es una SKILL, qué es CLAUDE, y utilizan AGENTES DE IA en COWORK.' "
            "'SKILL', 'CLAUDE', 'AGENTES DE IA' y 'COWORK' destacadas en dorado #E8B85E." + REGLAS
        ),
    },
    11: {  # Carlos sí — trato personal
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado en posición central tres cuartos, gesto de apretón de manos visible (ofreciendo la mano hacia el espectador o hacia un cliente sugerido fuera de cuadro), expresión cálida y profesional. "
            "Alrededor: símbolos de conexión humana (corazón sutil, manos entrelazadas), halo cálido dorado evocando confianza personal. Despacho legal al fondo en bokeh. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'EL SEGUNDO MOTIVO: el cliente que contrata a un abogado por la PERSONA que es o por el TRATO PERSONAL que le va a dar — eso jamás lo va a poder sustituir una IA.' "
            "'PERSONA' y 'TRATO PERSONAL' destacadas en dorado #E8B85E gigante." + REGLAS
        ),
    },
    12: {  # Sin Carlos — caso homicidio sala juicio
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: una sala de TRIBUNAL clásica española (estrado de juez con el escudo de España, banderas, balanza de la justicia gigante en bronce dorado, mazo de juez sobre la mesa, bancos vacíos visibles), iluminación dramática lateral cinematográfica con haces de luz cálidos atravesando el aire con polvo en suspensión. Halo dorado intenso. Sin personas. "
            "En la parte superior, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Por ejemplo: un cliente con un caso de HOMICIDIO. Ese abogado JAMÁS va a desaparecer.' "
            "'HOMICIDIO' destacada en color rojo brillante #DC2626 y 'JAMÁS' en dorado #E8B85E gigante." + REGLAS
        ),
    },
    13: {  # Carlos sí — didáctico trato humano
        "refs": [CARLOS],
        "prompt": (
            "Escena cinematográfica fotorrealista MUY visual para Instagram cuadrado. Carlos Rivero (imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado central, gesto serio y didáctico de profesor, dedo índice levantado o mano abierta, expresión de autoridad calmada. "
            "Despacho de abogados al fondo difuminado con biblioteca de derecho visible (libros jurídicos en cuero, balanza dorada, lámpara cálida). Iluminación dramática lateral. "
            "A la derecha de Carlos, tipografía sans-serif Black blanca perfectamente legible, texto literal: "
            "'¿Por qué? Porque el TRATO HUMANO para una cuestión de suma importancia para un cliente siempre va a ser necesario.' "
            "'TRATO HUMANO' destacado en dorado #E8B85E gigante." + REGLAS
        ),
    },
    14: {  # Sin Carlos — riesgo / aviso
        "refs": [],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS HUMANAS. "
            "Visual: un acantilado / precipicio dramático con niebla al fondo, una silueta dorada de un maletín de abogado al borde del precipicio sobre el suelo, símbolos rojos de alerta ⚠ flotando, partículas cayendo, atmósfera de tensión cinematográfica. Despacho legal al fondo en bokeh. "
            "En el centro, tipografía sans-serif Black blanca centrada perfectamente legible, texto literal: "
            "'Siento decirte que si NO TE PONES AL DÍA con la IA...' "
            "Debajo GIGANTE en color rojo brillante #DC2626 mayúsculas: 'TIENES UN RIESGO GRAVE DE QUEDARTE FUERA DEL MERCADO LABORAL.' " + REGLAS
        ),
    },
    15: {  # Carlos sí — CTA
        "refs": [CARLOS, LOGOS / "derecho_virtual.png"],
        "prompt": (
            "Escena cinematográfica fotorrealista CTA para Instagram cuadrado. Fondo gradient azul vivo eléctrico #1E40AF a #3B82F6 con halos dorados radiantes y rayos de luz evocando evento premium en directo. "
            "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, mano abierta hacia el espectador como invitando. "
            "A la derecha, jerarquía vertical de texto perfectamente legible en español: "
            "(1) Pequeño en blanco arriba: 'El próximo MARTES 12 DE MAYO, conferencia GRATIS sobre Claude.' "
            "(2) Mediano blanco bold: 'Si quieres apuntarte, comenta la palabra' "
            "(3) Bloque dorado redondeado grande con la palabra en navy bold: 'CONFERENCIA' "
            "(4) Pequeño blanco: 'en los comentarios.' "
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
