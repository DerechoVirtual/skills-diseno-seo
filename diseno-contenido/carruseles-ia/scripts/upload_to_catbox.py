"""
Sube imágenes a catbox.moe en paralelo y devuelve JSON con URLs públicas.
Uso: python upload_to_catbox.py <dir> <slide_pattern> -> imprime JSON a stdout.
"""
from __future__ import annotations
import argparse, concurrent.futures, json, subprocess, sys, time
from pathlib import Path


def upload_one(path: Path) -> tuple[str, str]:
    t0 = time.time()
    r = subprocess.run(
        ["curl", "-s", "-F", "reqtype=fileupload",
         "-F", f"fileToUpload=@{path}",
         "https://catbox.moe/user/api.php",
         "--max-time", "180"],
        capture_output=True, timeout=200,
    )
    url = r.stdout.decode("utf-8", "replace").strip()
    if r.returncode != 0 or not url.startswith("https://"):
        return (path.name, f"ERROR rc={r.returncode}: {url[:200]}")
    print(f"[ok {time.time()-t0:.1f}s] {path.name} -> {url}", file=sys.stderr)
    return (path.name, url)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("files", nargs="+", help="paths de imágenes a subir, en orden")
    p.add_argument("--out", required=True, help="ruta JSON de salida")
    args = p.parse_args()

    paths = [Path(f) for f in args.files]
    missing = [p for p in paths if not p.exists()]
    if missing:
        sys.exit(f"ERROR archivos no encontrados: {[str(m) for m in missing]}")

    results: dict[str, str] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        future_to_path = {ex.submit(upload_one, p): p for p in paths}
        for fut in concurrent.futures.as_completed(future_to_path):
            name, url = fut.result()
            results[name] = url

    # Preservar orden original
    ordered = {p.name: results[p.name] for p in paths}
    Path(args.out).write_text(json.dumps(ordered, indent=2), encoding="utf-8")
    print(f"[saved] {args.out}", file=sys.stderr)
    print(json.dumps(ordered, indent=2))


if __name__ == "__main__":
    main()
