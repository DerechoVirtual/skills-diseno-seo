"""
Publica un hilo de Twitter via Buffer (X / carloslexai).
Tweet 1 lleva la imagen (asset). Tweets 2..N son thread continuations sin imagen.
"""
from __future__ import annotations
import argparse, json, os, subprocess, sys, tempfile, time
from pathlib import Path


API   = "https://api.buffer.com"
TOKEN = os.environ.get("BUFFER_TOKEN", "")  # export BUFFER_TOKEN=...
CHANNEL_TWITTER = "6a0c3479090476fb9936ed40"  # carloslexai


MUTATION = """
mutation CreatePost($input: CreatePostInput!) {
  createPost(input: $input) {
    __typename
    ... on PostActionSuccess { post { id status dueAt channel { service displayName } } }
    ... on NotFoundError { message }
    ... on UnauthorizedError { message }
    ... on UnexpectedError { message }
    ... on RestProxyError { message link code }
    ... on LimitReachedError { message }
    ... on InvalidInputError { message }
  }
}
""".strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--thread-json", required=True, help="JSON con {tweets: [...]} ordenados")
    p.add_argument("--image-url", default=None, help="URL pública para el primer tweet (opcional)")
    p.add_argument("--mode", default="shareNow",
                   choices=["addToQueue", "shareNow", "shareNext", "customScheduled", "recommendedTime"])
    p.add_argument("--channel", default=CHANNEL_TWITTER)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    data = json.loads(Path(args.thread_json).read_text(encoding="utf-8"))
    tweets = data["tweets"]
    if not tweets:
        sys.exit("ERROR: thread vacío")
    # Validar lengths
    for i, t in enumerate(tweets, 1):
        if len(t) > 280:
            sys.exit(f"ERROR: tweet #{i} = {len(t)} chars (max 280)")

    first = tweets[0]
    rest = tweets[1:]

    first_assets = [{"image": {"url": args.image_url}}] if args.image_url else []
    thread_arr = [{"text": t, "assets": []} for t in rest]

    variables = {
        "input": {
            "channelId": args.channel,
            "schedulingType": "automatic",
            "mode": args.mode,
            "text": first,
            "assets": first_assets,
            "metadata": {
                "twitter": {
                    "thread": thread_arr,
                },
            },
            "source": "claude-code-thread",
        }
    }
    payload = {"query": MUTATION, "variables": variables}

    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
        body_path = f.name
    print(f"[buffer-thread] {len(tweets)} tweets, image={'yes' if args.image_url else 'no'}, mode={args.mode}", file=sys.stderr)
    t0 = time.time()
    r = subprocess.run(
        ["curl", "-s", "-X", "POST", API,
         "-H", f"Authorization: Bearer {TOKEN}",
         "-H", "Content-Type: application/json",
         "--data-binary", f"@{body_path}",
         "--max-time", "60"],
        capture_output=True, timeout=80,
    )
    Path(body_path).unlink(missing_ok=True)
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok {time.time()-t0:.1f}s]", file=sys.stderr)

    resp = json.loads(r.stdout.decode("utf-8"))
    Path(args.out).write_text(json.dumps(resp, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(resp, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
