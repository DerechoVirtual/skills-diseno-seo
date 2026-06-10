"""
Carrusel IA "Claude Opus 4.8 para abogados" — 10 slides navy cinematográfico.
Carlos + logo Claude + comparativas Claude vs GPT-5.5 + capturas reales.
Narrativa encadenada con conectores entre slides.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
CLAUDE_LG = ROOT / "assets/logos/claude.png"
CHATGPT_LG = ROOT / "assets/logos/chatgpt.png"
DV_LOGO = ROOT / "assets/logos/derecho_virtual.png"
INBOX = ROOT / "assets/inbox/2026-05-26-claude-opus-48"
CAP_NIVELES = INBOX / "Captura de pantalla 2026-05-28 194022.png"
CAP_TABLA = INBOX / "HJa4OYgWwAAlfWX.png"

OUTPUT_DIR = ROOT / "outputs/2026-05-28-opus48"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
QUALITY = "medium"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}", "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE}", "-F", f"quality={QUALITY}", "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "400"])
    t0 = time.time()
    r = subprocess.run(args, capture_output=True, timeout=450)
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok {time.time()-t0:.1f}s]")
    data = json.loads(r.stdout.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {json.dumps(data['error'])[:600]}")
    return data["data"][0]["b64_json"]


REGLAS = (
    " REGLAS DE ORO: "
    "(1) Texto SIEMPRE en ESPAÑOL, perfectamente legible, sin erratas. "
    "(2) Si aparece persona = Carlos Rivero según referencia adjunta (cara IDÉNTICA, hombre joven moreno traje azul navy). NUNCA otra persona. Si no se menciona Carlos, SIN PERSONAS. "
    "(3) Despacho de abogados al fondo en bokeh suave (libros jurídicos, balanza dorada). "
    "(4) Calidad fotográfica editorial cinematográfica premium estilo Forbes/thriller tecnológico, fondo NAVY oscuro #0A1628 con gradients ricos azul-eléctrico, partículas finas, lente 50mm, vignette. "
    "(5) MÁXIMA RIQUEZA VISUAL EXAGERADA: logos flotantes con glow, mockups, partículas, halos, capas de profundidad. PROHIBIDO slides planos. "
    "(6) Sin watermarks."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA =====
    1: {
        "refs": [CLAUDE_LG, DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller tecnológico para Instagram cuadrado. SIN PERSONAS. "
            "Fondo navy oscuro #0A1628 a #1A2845 con gradients azul-eléctrico ricos, vignette potente, niebla digital, partículas doradas y azules, rayos de luz. "
            "El logo de Claude (primera imagen adjunta — sunburst naranja #D97757) GIGANTE flotando en el centro-superior con halo cálido naranja intenso irradiando rayos. "
            "Documentos legales holográficos flotando con glow, balanza de justicia digital, circuitos tecnológicos sutiles. Despacho legal al fondo en bokeh. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (mediano blanco): 'NUEVO' "
            "Línea 2 (GIGANTE blanco con glow): 'CLAUDE OPUS 4.8' "
            "Línea 3 (mediano naranja Claude #D97757 bold): 'Esto es lo que puedes conseguir como ABOGADO' "
            "Línea 4 (pequeño blanco): 'con el nuevo modelo de Anthropic' "

            "Abajo, bloque naranja redondeado pequeño con texto blanco bold: '👇 Empecemos por el problema que TODOS teníamos'. "
            "Esquina inferior derecha: logo Derecho Virtual (segunda imagen) pequeño + '@derechovirtual1'. "
            + REGLAS
        ),
    },
    # ===== SLIDE 2 — EL PROBLEMA (Carlos) =====
    2: {
        "refs": [CARLOS, CLAUDE_LG],
        "prompt": (
            "Escena cinematográfica fotorrealista para Instagram cuadrado. Fondo navy oscuro con gradient. "
            "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión de FRUSTRACIÓN/hartazgo, mano en la frente o gesto de cansancio, mirando una pantalla. "
            "A la derecha, el logo de Claude (segunda imagen) con un símbolo de batería/tokens agotados en rojo y un reloj que avanza, mensaje de error 'LÍMITE ALCANZADO' en rojo. Despacho legal al fondo. "

            "Texto sans-serif blanco perfectamente legible, parte superior: "
            "'Llevas tiempo usando Claude como abogado. Pero a poco que lo usas… ¿TOKENS AGOTADOS?' "
            "Debajo, texto mediano: 'Una hora de trabajo y se queda pillado.' "

            "Abajo, bloque naranja pequeño con texto blanco bold conector: 'Pues bien, eso se ACABÓ. Y así es cómo 👇'. "
            "'TOKENS AGOTADOS' destacado en rojo #DC2626. "
            + REGLAS
        ),
    },
    # ===== SLIDE 3 — NIVELES DE ESFUERZO (captura) =====
    3: {
        "refs": [CAP_NIVELES, CLAUDE_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient azul-eléctrico. "
            "En el centro, una pantalla mockup con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (menú de Claude con niveles de esfuerzo: Low, Medium, High, Extra, Max + texto 'Un mayor esfuerzo implica respuestas más exhaustivas pero consume tus límites más rápido') — pantalla nítida idéntica perfectamente legible. "
            "El logo de Claude (segunda imagen) flotando con halo cálido. Partículas doradas, símbolos de € con flecha hacia abajo (más barato). Despacho legal al fondo en bokeh. "

            "Parte superior, tipografía sans-serif Black blanca centrada: "
            "'Opus 4.8 incorpora NIVELES DE ESFUERZO (de Low a Max).' "
            "Debajo, texto mediano: 'En el nivel básico, el modelo es hasta 3× MÁS BARATO.' "

            "Abajo, bloque naranja conector pequeño: '¿Y eso qué significa en tu día a día? 👇'. "
            "'3× MÁS BARATO' destacado en verde #2ECC71 gigante. "
            + REGLAS
        ),
    },
    # ===== SLIDE 4 — IMPACTO REAL =====
    4: {
        "refs": [CLAUDE_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient. "
            "Visual potente comparativo: a la izquierda un reloj marcando '1 HORA' con candado rojo (antes), a la derecha un reloj marcando '3 HORAS' con check verde (ahora), conectados por una flecha luminosa dorada. Partículas, glow. Logo Claude flotando con halo. Despacho legal al fondo. "

            "Parte superior, tipografía sans-serif Black blanca centrada: "
            "'¿El resultado práctico?' "
            "Centro, texto grande: 'Si antes te duraba 1 HORA y se quedaba pillado… ahora te dura 3 HORAS por el MISMO precio.' "

            "Abajo, bloque naranja conector pequeño con texto blanco bold: 'Pero abaratar no vale nada si el modelo empeora. Y aquí viene lo bueno: las MÉTRICAS 👇'. "
            "'1 HORA' en rojo, '3 HORAS' en verde #2ECC71 gigante. "
            + REGLAS
        ),
    },
    # ===== SLIDE 5 — TABLA COMPARATIVA (captura) =====
    5: {
        "refs": [CAP_TABLA, CLAUDE_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient azul-eléctrico. "
            "En el centro, pantalla mockup grande con marco fino mostrando EXACTAMENTE el contenido de la primera imagen adjunta (tabla oficial de Anthropic 'Opus 4.8' comparando Opus 4.8, Opus 4.7, GPT-5.5 y Gemini 3.1 Pro en benchmarks) — nítida idéntica perfectamente legible. "
            "Halo dorado de 'ganador' alrededor de la columna Opus 4.8, partículas doradas, símbolos de trofeo. Logo Claude flotando. Despacho legal al fondo. "

            "Parte superior, tipografía sans-serif Black blanca centrada: "
            "'Opus 4.8 ARRASA frente a GPT-5.5 y Gemini 3.1 Pro.' "

            "Abajo, bloque naranja conector pequeño: 'Pero hay 3 métricas que a TI, como abogado, te cambian la vida. La primera 👇'. "
            + REGLAS
        ),
    },
    # ===== SLIDE 6 — MÉTRICA 1: KNOWLEDGE WORK (Claude vs GPT) =====
    6: {
        "refs": [CLAUDE_LG, CHATGPT_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient. "
            "Composición VERSUS: a la IZQUIERDA el logo de Claude (primera imagen adjunta — sunburst naranja) con halo cálido GANADOR y debajo el número GIGANTE dorado '1890'. "
            "A la DERECHA el logo de ChatGPT (segunda imagen) con halo gris desaturado y debajo el número más pequeño gris '1769'. "
            "Entre ambos, un 'VS' dorado en el centro con rayo de luz. Partículas, gráfico de barras ascendente al fondo. Despacho legal en bokeh. "

            "Parte superior, banner dorado con texto navy bold: 'MÉTRICA 1 · KNOWLEDGE WORK'. "
            "Debajo de los números, texto blanco mediano: 'La métrica REINA para la abogacía: digiere expedientes de cientos de páginas sin perder contexto, correlaciona fundamentos cruzados y redacta prosa jurídica compleja.' "

            "Abajo, bloque naranja conector pequeño: 'Y si crees que eso es todo… espera a ver lo que hace SOLO 👇'. "
            "Etiquetas pequeñas bajo cada logo: 'Claude Opus 4.8' y 'GPT-5.5'. "
            + REGLAS
        ),
    },
    # ===== SLIDE 7 — MÉTRICA 2: AGENTIC COMPUTER USE (Claude vs GPT) =====
    7: {
        "refs": [CLAUDE_LG, CHATGPT_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient. "
            "Composición VERSUS: IZQUIERDA logo Claude (primera imagen — sunburst naranja) con halo GANADOR y número GIGANTE dorado '83,4%'. "
            "DERECHA logo ChatGPT (segunda imagen) con halo gris y número gris '78,7%'. 'VS' dorado central. "
            "Alrededor: iconos de un cursor de ratón autónomo, carpetas abriéndose, formularios rellenándose solos, una pantalla con 'LexNET' visible. Partículas, circuitos. Despacho legal al fondo. "

            "Parte superior, banner dorado con texto navy bold: 'MÉTRICA 2 · USO AGÉNTICO DEL ORDENADOR'. "
            "Debajo de los números, texto blanco mediano: 'Claude controla tu ordenador SOLO. El respaldo de tus automatizaciones: entrar a LexNET, descargar notificaciones, clasificarlas por cliente, scrapear leads. Ya no es promesa, es real.' "

            "Abajo, bloque naranja conector pequeño: 'Pero un buen abogado no solo ejecuta. PIENSA. Y aquí está la 3ª clave 👇'. "
            "Etiquetas pequeñas: 'Claude Opus 4.8' y 'GPT-5.5'. "
            + REGLAS
        ),
    },
    # ===== SLIDE 8 — MÉTRICA 3: MULTIDISCIPLINARY (Claude vs GPT) =====
    8: {
        "refs": [CLAUDE_LG, CHATGPT_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient. "
            "Composición VERSUS: IZQUIERDA logo Claude (primera imagen — sunburst naranja) con halo GANADOR y número GIGANTE dorado '57,9%'. "
            "DERECHA logo ChatGPT (segunda imagen) con halo gris y número gris '52,2%'. 'VS' dorado central. "
            "Alrededor: iconos de ajedrez (estrategia), una balanza, engranajes interconectados, símbolos de distintas ramas del derecho conectados por líneas luminosas. Despacho legal al fondo. "

            "Parte superior, banner dorado con texto navy bold: 'MÉTRICA 3 · RAZONAMIENTO MULTIDISCIPLINAR'. "
            "Debajo de los números (con etiqueta pequeña 'con herramientas'), texto blanco mediano: 'Un pleito o un MASC no se ganan con una sola ley. Opus 4.8 actúa como el ABOGADO DEL DIABLO: detecta las fisuras de la contraparte antes que tú.' "

            "Abajo, bloque naranja conector pequeño: 'Y todo esto con la mejora que más nos importa a los juristas 👇'. "
            "Etiquetas pequeñas: 'Claude Opus 4.8' y 'GPT-5.5'. "
            + REGLAS
        ),
    },
    # ===== SLIDE 9 — MENOS ALUCINACIONES =====
    9: {
        "refs": [CLAUDE_LG],
        "prompt": (
            "Escena cinematográfica MUY visual para Instagram cuadrado. SIN PERSONAS. Fondo navy oscuro con gradient. "
            "Visual potente: una PILA GIGANTE de expedientes judiciales (con etiquetas '40 págs', '100 págs', '200 págs') con un check verde brillante y un escudo de protección dorado encima (sin errores). Símbolos de alerta de 'alucinación' tachados en rojo. Logo Claude flotando con halo. Reloj indicando 'HORAS' de trabajo. Despacho legal al fondo. "

            "Parte superior, tipografía sans-serif Black blanca centrada: "
            "'MUCHAS MENOS ALUCINACIONES.' "
            "Centro, texto mediano: 'Trabaja expedientes de 40, 100 o 200 páginas durante HORAS sin inventarse artículos ni jurisprudencia.' "

            "Abajo, bloque naranja conector pequeño: 'Por eso te lo repito claro, como ya te dije hace semanas 👇'. "
            + REGLAS
        ),
    },
    # ===== SLIDE 10 — CIERRE + CTA =====
    10: {
        "refs": [CARLOS, CLAUDE_LG],
        "prompt": (
            "Escena cinematográfica fotorrealista CTA para Instagram cuadrado. Fondo gradient navy a azul eléctrico #1E40AF con halos naranjas y dorados radiantes, partículas, rayos de luz. "
            "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje navy) RECORTADO e integrado a la izquierda con expresión confiada e invitadora, ligera sonrisa, mano abierta hacia el espectador. "
            "A la derecha, el logo de Claude (segunda imagen) flotando con halo cálido. "

            "Jerarquía de texto a la derecha perfectamente legible: "
            "(1) Mediano blanco bold: 'A día de hoy, Claude es el MEJOR modelo de IA para redactar escritos. No hay comparación.' "
            "(2) Separador dorado fino. "
            "(3) Pequeño blanco: '¿Quieres estar al día de TODAS las novedades de IA para abogados?' "
            "(4) Mediano blanco bold: 'Comenta la palabra' "
            "(5) Bloque naranja redondeado GIGANTE con texto blanco bold: 'RECURSOS' "
            "(6) Pequeño blanco: 'y te mando el enlace a nuestra comunidad GRATUITA con todas las novedades.' "

            "Esquina inferior con handle blanco '@derechovirtual1'. "
            + REGLAS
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
    b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
