"""
Programa un carrusel Instagram en Buffer (@derechovirtualoficial) vía GraphQL.
Lee URLs catbox + caption + envía mutation createPost.
"""
from __future__ import annotations
import argparse, json, os, subprocess, sys, tempfile, time
from pathlib import Path


API   = "https://api.buffer.com"
TOKEN = os.environ.get("BUFFER_TOKEN", "")  # export BUFFER_TOKEN=...
CHANNEL_INSTAGRAM = "6a0c15e6090476fb993677a6"  # derechovirtualoficial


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
    p.add_argument("--urls", required=True, help="JSON file with ordered slide->url")
    p.add_argument("--caption", required=True, help="text file with caption")
    p.add_argument("--mode", default="addToQueue",
                   choices=["addToQueue", "shareNow", "shareNext", "customScheduled", "recommendedTime"])
    p.add_argument("--scheduling", default="automatic", choices=["automatic", "notification"])
    p.add_argument("--channel", default=CHANNEL_INSTAGRAM)
    p.add_argument("--out", required=True, help="JSON file to dump full response")
    args = p.parse_args()

    urls_dict = json.loads(Path(args.urls).read_text(encoding="utf-8"))
    caption   = Path(args.caption).read_text(encoding="utf-8").strip()

    assets = [{"image": {"url": url}} for url in urls_dict.values()]
    print(f"[buffer] {len(assets)} assets, caption {len(caption)} chars, mode={args.mode}", file=sys.stderr)

    variables = {
        "input": {
            "channelId": args.channel,
            "schedulingType": args.scheduling,
            "mode": args.mode,
            "text": caption,
            "assets": assets,
            "metadata": {
                "instagram": {
                    "type": "post",
                    "shouldShareToFeed": True,
                },
            },
            "source": "claude-code-script",
        }
    }
    payload = {"query": MUTATION, "variables": variables}

    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
        body_path = f.name

    t0 = time.time()
    r = subprocess.run(
        ["curl", "-s", "-X", "POST", API,
         "-H", f"Authorization: Bearer {TOKEN}",
         "-H", "Content-Type: application/json",
         "--data-binary", f"@{body_path}",
         "--max-time", "120"],
        capture_output=True, timeout=140,
    )
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok {time.time()-t0:.1f}s]", file=sys.stderr)

    resp = json.loads(r.stdout.decode("utf-8"))
    Path(args.out).write_text(json.dumps(resp, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(resp, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
