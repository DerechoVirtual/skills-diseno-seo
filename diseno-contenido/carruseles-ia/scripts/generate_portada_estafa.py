"""
3 variaciones de portada para "Estafa IAs abogados". SIN Carlos. Ultra llamativas para CTR.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
LOGOS = ROOT / "assets/logos"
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
    " REGLAS: SIN PERSONAS HUMANAS — ni Carlos ni nadie. Texto siempre en español sin erratas. "
    "Despacho de abogados al fondo en bokeh suave. Calidad fotográfica editorial cinematográfica premium estilo poster de película thriller, fondo navy con gradients ricos y vignette potente. "
    "MÁXIMA RIQUEZA VISUAL EXAGERADA y DRAMÁTICA. Sin watermarks."
)


# Bloque tipográfico común a las 3 variaciones
TITULO = (
    " Tipografía sans-serif Black ultra-bold mayúsculas blanca perfectamente legible, varias líneas centradas: "
    "'LA MAYORÍA DE / IAs PARA ABOGADOS / SON UNA / ESTAFA' "
    "(la palabra 'ESTAFA' destacada en color rojo brillante #DC2626 GIGANTE). "
    "Debajo del titular, en blanco más pequeño centrado: 'Y en este post te explico exactamente por qué.' "
    "Esquina inferior pequeño en blanco: '@derechovirtual1'. "
)


SLIDES = {
    # Variación A — Caja con sello ESTAFA gigante + logos IA
    "01a": {
        "refs": [LOGOS / "chatgpt.png", LOGOS / "gemini.jpg", LOGOS / "claude.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro #050E1F con vignette potente, niebla densa, partículas doradas y rojas. "
            "Visual potente: en el centro una CAJA DE PRODUCTO tipo packaging premium brillante con etiquetas falsas ('LegalAI Pro', 'Premium Legal') y un GRAN SELLO ROJO TIPO TINTA atravesando la caja en diagonal con la palabra 'ESTAFA' en mayúsculas blancas. "
            "Detrás de la caja, los logos de ChatGPT (primera imagen adjunta), Gemini (segunda imagen) y Claude (tercera imagen) flotando con halo dorado, asomando como 'la verdad detrás del producto'. "
            "Símbolo gigante WARNING ⚠ rojo en una esquina. Atmósfera de denuncia visual cinematográfica. Despacho legal al fondo en bokeh. " + TITULO + REGLAS
        ),
    },
    # Variación B — Mano robando billetes (trampa de dinero)
    "01b": {
        "refs": [LOGOS / "chatgpt.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro con vignette dramático. "
            "Visual potente: una MANO METÁLICA / robótica saliendo de una pantalla brillante de ordenador con interfaz legal genérica (sin marca real reconocible — interfaz tipo SaaS con etiqueta borrosa 'LegalAI Pro' en el header) y ROBANDO billetes de 100€ que vuelan saliendo de una cartera de abogado abierta en primer plano. "
            "El logo de ChatGPT (imagen adjunta) discreto pequeño en la esquina inferior de la pantalla con etiqueta sutil 'powered by'. Billetes dispersos volando con halo rojo de alerta. Símbolos € rojos. Atmósfera de robo / engaño cinematográfico. Despacho legal al fondo en bokeh. " + TITULO + REGLAS
        ),
    },
    # Variación C — Máscara cayendo revelando ChatGPT
    "01c": {
        "refs": [LOGOS / "chatgpt.png"],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA poster thriller para Instagram cuadrado. Fondo navy oscuro con vignette dramático y rayos rojos de alerta. "
            "Visual potente: una MÁSCARA metálica / careta brillante con etiqueta falsa 'LegalAI Pro' en color azul corporativo SE ESTÁ CAYENDO / DESLIZANDO, sostenida en el aire dramáticamente. "
            "DETRÁS de la máscara revelado el LOGO de ChatGPT (imagen adjunta) GIGANTE con halo blanco brillante intenso — la verdad oculta al descubierto. "
            "Partículas doradas y rojas explotando del momento de la revelación, niebla atmosférica. Atmósfera de gran revelación cinematográfica estilo thriller. Despacho legal al fondo en bokeh. " + TITULO + REGLAS
        ),
    },
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--variant", required=True, choices=["01a", "01b", "01c"])
    args = p.parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / f"slide-{args.variant}.png"
    cfg = SLIDES[args.variant]
    key = api_key()
    print(f"[variant {args.variant}] prompt={len(cfg['prompt'])} chars, refs={len(cfg['refs'])}")
    b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
