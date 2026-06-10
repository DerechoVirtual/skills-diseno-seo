"""Orchestrate N parallel thumbnail generations with variation knobs."""
import argparse
import concurrent.futures as cf
import json
import os
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSETS = SKILL_DIR / "assets"


VARIATIONS = [
    # 10 distinct visual variations of the same thumbnail
    {
        "expression": "mouth wide open in shock, eyebrows raised high, eyes wide staring at the logo",
        "logo_treatment": "huge, occupying the centre of the frame",
        "text_accent": "Word 'JUECES' in bright yellow (#FFD93D) for emphasis, rest in white",
        "icon_size": "~25%",
        "bottom_icon": "3D Pixar-style cartoon judge gavel hovering on a tiny pedestal, with a tiny crack/explosion effect underneath",
        "extra_elements": "small floating gavel and tiny scales icons in low opacity",
        "legal_hint": "tiny ghosted scales-of-justice silhouette behind the logo",
    },
    {
        "expression": "pointing his finger directly at the AI tool logo with wide-eyed astonishment, mouth slightly open",
        "logo_treatment": "huge, centered slightly to the right",
        "text_accent": "Word 'HUMILLA' in red (#FF3B30) for emphasis, rest in white",
        "icon_size": "~22%",
        "bottom_icon": "3D Pixar-style robot in white-and-cyan armor holding a tiny gavel and smiling confidently",
        "extra_elements": "yellow lightning bolts radiating from the logo, two small white arrows pointing inward",
        "legal_hint": "tiny silhouette of a Spanish judge's robe in the background haze",
    },
    {
        "expression": "head tilted slightly, mouth in a stunned 'O', both hands raised near his face like clutching his head",
        "logo_treatment": "very large, occupying right half, slight 3D extrusion",
        "text_accent": "Both lines pure white, but second line slightly larger than the first",
        "icon_size": "~28%",
        "bottom_icon": "3D Pixar-style golden scales of justice, tilted dramatically to one side, sparks flying off the lower pan",
        "extra_elements": "subtle red warning lines at the top corners, tiny white question marks floating",
        "legal_hint": "courtroom bench silhouette barely visible behind the gradient",
    },
    {
        "expression": "biting his lower lip with eyes wide, eyebrows knitted, looking tense at the logo",
        "logo_treatment": "huge, slightly tilted clockwise 8 degrees",
        "text_accent": "Word 'CHATGPT 5.5' in cyan (#00D4FF), rest in white with red drop shadow",
        "icon_size": "~24%",
        "bottom_icon": "3D Pixar-style stack of three thick law books with a glowing AI brain hovering above them",
        "extra_elements": "tiny binary-code particles drifting upward, yellow caution stripes in lower-left corner",
        "legal_hint": "subtle outline of the Spanish Supreme Court building in the deepest layer",
    },
    {
        "expression": "jaw dropped open, both eyebrows shooting up, eyes wide focused on the logo",
        "logo_treatment": "extra-large, with a crack-of-light effect splitting the background behind it",
        "text_accent": "Both lines white, but '¡HUMILLA!' has an exclamation outlined in red",
        "icon_size": "~26%",
        "bottom_icon": "3D Pixar-style judge's wig and gavel both glowing, slightly cracked as if defeated",
        "extra_elements": "white exclamation marks floating, blue energy waves rippling outward from the logo",
        "legal_hint": "scales-of-justice icon glowing dim in the lower-left corner",
    },
    {
        "expression": "leaning forward, both hands on imaginary glass, eyes locked on the logo with shocked admiration",
        "logo_treatment": "huge, with a holographic shimmer overlay",
        "text_accent": "Word 'JUECES' has a tiny crown icon above it",
        "icon_size": "~25%",
        "bottom_icon": "3D Pixar-style robot wearing a tiny lawyer's tie, holding a tablet that shows lines of code",
        "extra_elements": "circuit-board lines extending from the logo into the background",
        "legal_hint": "very subtle gavel icon top-right, tilted",
    },
    {
        "expression": "wide-eyed surprise, hand near his open mouth as if gasping, looking sideways at the logo",
        "logo_treatment": "huge, rotated counter-clockwise 5 degrees, with intense central glow",
        "text_accent": "Banner text outlined in golden yellow instead of black for warmth",
        "icon_size": "~23%",
        "bottom_icon": "3D Pixar-style courtroom hammer hovering, with electric-blue lightning encircling it",
        "extra_elements": "particles of broken paperwork floating, subtle red warning flashes",
        "legal_hint": "ghosted text fragments from the Spanish Civil Code in the background haze",
    },
    {
        "expression": "shocked grin showing teeth, eyes squinted with astonishment, body slightly twisted toward the logo",
        "logo_treatment": "very large, dead-centre, with a soft cyan halo and slight bevel",
        "text_accent": "First line smaller, second line MUCH larger and more aggressive",
        "icon_size": "~27%",
        "bottom_icon": "3D Pixar-style robotic judge sitting at a tiny bench, hand raised mid-objection",
        "extra_elements": "yellow warning chevrons running along the bottom edge",
        "legal_hint": "Spanish flag colour accents (red and yellow) in tiny corner detail",
    },
    {
        "expression": "speechless, mouth half-open, eyes locked on the logo with a 'I can't believe this' look",
        "logo_treatment": "huge, with the typical OpenAI/ChatGPT swirl mark glowing in cyan",
        "text_accent": "Word 'HUMILLA' has tiny flame emojis on each side",
        "icon_size": "~25%",
        "bottom_icon": "3D Pixar-style gavel mid-air about to strike, with shockwaves and tiny digital sparks",
        "extra_elements": "blue spark particles, two thin diagonal arrows pointing at the logo",
        "legal_hint": "very faint outline of legal books stacked behind the gradient",
    },
    {
        "expression": "double take, eyebrows shooting up, hand pulled back near his ear in disbelief",
        "logo_treatment": "huge, with a clean cyan ring of light orbiting around it",
        "text_accent": "Both lines stacked tightly, second line ends with a giant exclamation mark",
        "icon_size": "~26%",
        "bottom_icon": "3D Pixar-style robot offering a tiny scroll labeled 'sentencia' to a defeated tiny judge figure",
        "extra_elements": "yellow warning triangle prominently between Carlos and the logo, tiny code snippets floating",
        "legal_hint": "subtle Latin maxim text fragments scattered as background texture",
    },
]


def run_one(i: int, args, var: dict) -> tuple[int, bool, str]:
    out_file = args.out_dir / f"miniatura_{args.slug}_{i+1:02d}.png"
    cmd = [
        sys.executable,
        str(SKILL_DIR / "scripts" / "generate.py"),
        "--title-l1", args.title_l1,
        "--title-l2", args.title_l2,
        "--tool-name", args.tool_name,
        "--carlos", str(ASSETS / "carlos_modelo.png"),
        "--logo", str(ASSETS / "logos" / args.logo_file),
        "--ref", str(ASSETS / "references" / args.ref_file),
        "--out", str(out_file),
        "--variation-json", json.dumps(var),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    ok = proc.returncode == 0 and out_file.exists()
    return i, ok, proc.stderr[-400:] if not ok else str(out_file)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--title-l1", required=True)
    ap.add_argument("--title-l2", required=True)
    ap.add_argument("--tool-name", required=True)
    ap.add_argument("--logo-file", required=True, help="filename inside assets/logos/")
    ap.add_argument("--ref-file", default="ref_perplexity.png")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--workers", type=int, default=5)
    args = ap.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    variations = VARIATIONS[: args.n]

    results: list[tuple[int, bool, str]] = []
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = {ex.submit(run_one, i, args, v): i for i, v in enumerate(variations)}
        for fut in cf.as_completed(futures):
            results.append(fut.result())

    results.sort()
    ok_count = sum(1 for _, ok, _ in results if ok)
    print(f"\n=== {ok_count}/{len(results)} miniaturas OK ===")
    for i, ok, info in results:
        flag = "OK" if ok else "FAIL"
        print(f"  [{i+1:02d}] {flag} :: {info}")


if __name__ == "__main__":
    main()
