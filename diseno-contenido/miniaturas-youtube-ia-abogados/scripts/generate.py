"""Generate one YouTube thumbnail for the IA-para-Abogados channel via gpt-image-2 edits."""
import argparse
import base64
import os
import sys
import time
from pathlib import Path

import requests
from PIL import Image
from io import BytesIO

API_URL = "https://api.openai.com/v1/images/edits"
MODEL = "gpt-image-2"


def build_prompt(title_l1: str, title_l2: str, tool_name: str, variation: dict) -> str:
    """Compose the editing prompt for gpt-image-2 with per-variation tweaks."""
    return f"""High-impact YouTube thumbnail for the Spanish channel "IA para Abogados" (AI for Lawyers). Premium production, ultra-saturated, very high contrast.

LEFT THIRD: man from the photo reference (Carlos), cropped from chest up, {variation["expression"]}. His eyes are clearly looking TOWARD the AI tool logo on the right side of the frame, NOT at the camera. Large electric-blue glow halo behind his silhouette (hex #60A5FA, 80px diffusion). Skin slightly warm.

CENTER-RIGHT: huge {tool_name} logo from the second reference image, {variation["logo_treatment"]}, cyan glow (#00D4FF) radiating outward like a spotlight, slightly tilted for dynamism. The logo MUST stay recognizable and clean — do not redesign it.

TOP BANNER (CRITICAL, MUST RESPECT MARGINS): bold ALL-CAPS sans-serif text exactly two lines:
Line 1: "{title_l1}"
Line 2: "{title_l2}"
Pure white (#FFFFFF) with thick black outline (8px) and dark-blue drop shadow (#001E5C 12px). Condensed display font (Anton/Impact style).
THE ENTIRE TITLE BLOCK MUST START AT LEAST 12% BELOW THE TOP EDGE — leave a clear empty band of background (the navy gradient) above the first line. NO LETTER may touch or be cut by the top edge. The title block lives between 12% and 38% from the top of the frame. {variation["text_accent"]}

BOTTOM-RIGHT CORNER ({variation['icon_size']} of frame width): {variation["bottom_icon"]}.

FLOATING ELEMENTS: small yellow warning triangle (#FFC107) near the logo, thin white arrows pointing toward the logo, tiny blue particles, {variation["extra_elements"]}.

BACKGROUND — NEVER FLAT: multi-layer radial gradient deep navy (#0A1A3D) → blue (#1E3A8A) → bright electric blue (#2563EB) emanating from the centre, subtle binary-code or circuit-board texture overlay, electric-blue glow radiating from the logo, dark vignette on the corners. Cinematic premium feel.

AUDIENCE CONTEXT: lawyers (abogados). Optional secondary iconography hinting at justice (gavel, scales, code book) is welcome but small and clearly secondary to the AI tool logo. {variation["legal_hint"]}

SAFE-ZONE: 12% padding on all sides — never crop face nor any letter of the title. NO additional text beyond the two-line title. NO watermarks, NO captions, NO subtitles.
"""


def call_api(prompt: str, image_paths: list[Path], out_path: Path, size: str = "1536x1024", quality: str = "medium") -> None:
    """POST to /v1/images/edits and save the resulting PNG."""
    api_key = os.environ["OPENAI_API_KEY"]
    files = []
    for p in image_paths:
        files.append(("image[]", (p.name, open(p, "rb"), "image/png")))
    data = {
        "model": MODEL,
        "prompt": prompt,
        "size": size,
        "quality": quality,
        "n": "1",
    }
    headers = {"Authorization": f"Bearer {api_key}"}
    t0 = time.time()
    r = requests.post(API_URL, headers=headers, data=data, files=files, timeout=300)
    for _, (_, fh, _) in files:
        fh.close()
    if r.status_code != 200:
        sys.stderr.write(f"[{out_path.name}] HTTP {r.status_code}: {r.text[:500]}\n")
        sys.exit(1)
    body = r.json()
    b64 = body["data"][0]["b64_json"]
    raw_path = out_path.with_suffix(".raw.png")
    raw_path.write_bytes(base64.b64decode(b64))
    crop_to_youtube(raw_path, out_path)
    raw_path.unlink(missing_ok=True)
    sys.stderr.write(f"[{out_path.name}] OK in {time.time()-t0:.1f}s\n")


def crop_to_youtube(src: Path, dst: Path) -> None:
    """Crop a 1536x1024 to 16:9 anchored at the TOP so the title banner is never clipped."""
    im = Image.open(src)
    w, h = im.size
    target_h = int(w * 9 / 16)
    if target_h > h:
        target_w = int(h * 16 / 9)
        left = (w - target_w) // 2
        crop = im.crop((left, 0, left + target_w, h))
    else:
        crop = im.crop((0, 0, w, target_h))
    final = crop.resize((1280, 720), Image.LANCZOS)
    final.save(dst, "PNG", optimize=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--title-l1", required=True)
    ap.add_argument("--title-l2", required=True)
    ap.add_argument("--tool-name", required=True, help="e.g. ChatGPT, Gemini, Claude…")
    ap.add_argument("--carlos", required=True, type=Path)
    ap.add_argument("--logo", required=True, type=Path)
    ap.add_argument("--ref", required=True, type=Path, help="style reference thumbnail")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--variation-json", required=True, help="JSON dict of variation knobs")
    args = ap.parse_args()

    import json
    variation = json.loads(args.variation_json)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    prompt = build_prompt(args.title_l1, args.title_l2, args.tool_name, variation)
    call_api(prompt, [args.carlos, args.logo, args.ref], args.out)


if __name__ == "__main__":
    main()
