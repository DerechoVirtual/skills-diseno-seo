"""
Variante LinkedIn del slide 16 del carrusel 'estilo narrativo'.
Sin keyword 'CONFERENCIA' — invitación abierta a comentar/aportar.
"""
from __future__ import annotations
import base64, json, os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
CARLOS = ROOT / "assets/carlos/carlos_traje_azul.jpg"
LOGOS = ROOT / "assets/logos"
OUT = ROOT / "outputs/2026-05-09-estilo-narrativo/slide-16-linkedin.png"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
QUALITY = "medium"
MODEL = "gpt-image-2"

PROMPT = (
    "Escena cinematográfica fotorrealista CTA profesional para LinkedIn post cuadrado. "
    "Fondo gradient navy oscuro #0A1628 a #1E40AF con halos dorados suaves, rayos sutiles, ambiente premium editorial Forbes. "
    "Carlos Rivero (primera imagen adjunta — cara IDÉNTICA, traje azul navy) RECORTADO e integrado a la izquierda, "
    "expresión profesional y reflexiva, ligera sonrisa, mano ligeramente abierta hacia el espectador como invitando al diálogo. "

    "A la derecha, jerarquía vertical de texto perfectamente legible en español: "
    "(1) Pequeño en blanco arriba: '¿Y tú cómo lo aplicas en tu despacho?' "
    "(2) GIGANTE en blanco bold mayúsculas en varias líneas: 'CUÉNTAME / TU EXPERIENCIA' "
    "(3) Línea separadora dorada fina horizontal. "
    "(4) Mediano en dorado #E8B85E: 'Comenta abajo qué método usas tú con IA' "
    "(5) Pequeño en blanco: 'Aporta tu prompt, tu workflow, tu experiencia real.' "

    "Esquina inferior con el logo de Derecho Virtual (segunda imagen adjunta — columna jónica dorada) pequeño integrado y junto en blanco: 'Carlos Rivero · Derecho Virtual'. "
    "Despacho legal premium español al fondo en bokeh suave (libros jurídicos, balanza dorada, lámpara cálida). "

    "REGLAS DE ORO: "
    "(1) Texto SIEMPRE en ESPAÑOL, sin erratas. "
    "(2) Si aparece persona = Carlos Rivero según referencia adjunta. NUNCA otra persona. Apellido: Rivero. "
    "(3) Despacho de abogados español al fondo en bokeh suave. "
    "(4) Calidad fotográfica editorial cinematográfica premium estilo Forbes, navy con gradients ricos. "
    "(5) MÁXIMA RIQUEZA VISUAL EXAGERADA: lleno de elementos visuales — halos, partículas, capas. "
    "(6) PROHIBIDO incluir la palabra 'CONFERENCIA' en la imagen. Tampoco 'escribe la palabra', 'palabra clave', ni similares. "
    "(7) Sin watermarks."
)


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    refs = [CARLOS, LOGOS / "derecho_virtual.png"]
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {api_key()}",
            "-F", f"model={MODEL}",
            "-F", f"prompt={PROMPT[:4000]}",
            "-F", f"size={SIZE}",
            "-F", f"quality={QUALITY}", "-F", "n=1"]
    for r in refs:
        args.extend(["-F", f"image[]=@{str(r)}"])
    args.extend(["--max-time", "400"])
    t0 = time.time()
    r = subprocess.run(args, capture_output=True, timeout=450)
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    data = json.loads(r.stdout.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {json.dumps(data['error'])[:600]}")
    OUT.write_bytes(base64.b64decode(data["data"][0]["b64_json"]))
    print(f"[saved {time.time()-t0:.1f}s] {OUT}")


if __name__ == "__main__":
    main()
