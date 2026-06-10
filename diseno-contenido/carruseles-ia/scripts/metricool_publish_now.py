"""
Publica un carrusel en Instagram vía Metricool API.
Programa para AHORA+3 min (autoPublish=true → publicación automática).
Soporta múltiples blogIds (publica en varias cuentas a la vez).
"""
from __future__ import annotations
import argparse, json, os, subprocess, sys, tempfile, time
from datetime import datetime, timedelta, timezone
from pathlib import Path


API   = "https://app.metricool.com/api/v2/scheduler/posts"
TOKEN = os.environ.get("METRICOOL_TOKEN", "")  # export METRICOOL_TOKEN=...
USER_ID = "2558280"


def post(blog_id: str, payload: dict) -> dict:
    url = f"{API}?blogId={blog_id}&userId={USER_ID}&userToken={TOKEN}"
    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
        body_path = f.name
    try:
        t0 = time.time()
        r = subprocess.run(
            ["curl", "-s", "-w", "\n[HTTP %{http_code}]",
             "-X", "POST", url,
             "-H", "Content-Type: application/json",
             "--data-binary", f"@{body_path}",
             "--max-time", "120"],
            capture_output=True, timeout=140,
        )
    finally:
        Path(body_path).unlink(missing_ok=True)
    raw = r.stdout.decode("utf-8", "replace")
    print(f"[blog {blog_id}] {time.time()-t0:.1f}s rc={r.returncode}", file=sys.stderr)
    print(raw, file=sys.stderr)
    # Intentar parsear JSON pre-HTTP
    body = raw.rsplit("\n[HTTP ", 1)[0]
    try:
        return json.loads(body)
    except Exception:
        return {"raw": raw}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--urls", required=True)
    p.add_argument("--caption", required=True)
    p.add_argument("--blogs", required=True, help="comma-separated blogIds")
    p.add_argument("--delay-minutes", type=int, default=3)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    urls = list(json.loads(Path(args.urls).read_text(encoding="utf-8")).values())
    caption = Path(args.caption).read_text(encoding="utf-8").strip()

    # Calcular publicationDate = now Madrid + delay
    # Madrid es UTC+2 en mayo (DST activo) → restamos +2h al UTC actual para tener Madrid local
    now_utc = datetime.now(timezone.utc)
    madrid_now = now_utc + timedelta(hours=2)
    pub_dt = madrid_now + timedelta(minutes=args.delay_minutes)
    pub_iso = pub_dt.strftime("%Y-%m-%dT%H:%M:%S")
    print(f"[scheduled] publicationDate (Madrid) = {pub_iso}", file=sys.stderr)

    payload = {
        "publicationDate": {"dateTime": pub_iso, "timezone": "Europe/Madrid"},
        "text": caption,
        "providers": [{"network": "instagram"}],
        "media": urls,
        "autoPublish": True,
        "draft": False,
        "instagramData": {"autoPublish": True, "type": "POST"},
    }

    results = {}
    for blog in args.blogs.split(","):
        blog = blog.strip()
        print(f"\n=== Publishing to blogId={blog} ===", file=sys.stderr)
        results[blog] = post(blog, payload)
    Path(args.out).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[saved] {args.out}", file=sys.stderr)
    # Summary
    print("\n=== Summary ===", file=sys.stderr)
    for blog, resp in results.items():
        success = "id" in str(resp) and "error" not in json.dumps(resp).lower()[:200]
        print(f"  blog {blog}: {'OK' if success else 'CHECK'} -> {json.dumps(resp)[:200]}", file=sys.stderr)


if __name__ == "__main__":
    main()
