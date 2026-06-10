"""
Programa una serie de Instagram Stories a la queue de Buffer.
Cada story = 1 mutation createPost con type=story. La última puede llevar link sticker.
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
    ... on PostActionSuccess { post { id status dueAt } }
    ... on NotFoundError { message }
    ... on UnauthorizedError { message }
    ... on UnexpectedError { message }
    ... on RestProxyError { message link code }
    ... on LimitReachedError { message }
    ... on InvalidInputError { message }
  }
}
""".strip()


def post_story(url: str, link: str | None, mode: str, channel: str) -> dict:
    meta = {"type": "story", "shouldShareToFeed": False}
    if link:
        meta["link"] = link
    variables = {
        "input": {
            "channelId": channel,
            "schedulingType": "automatic",
            "mode": mode,
            "text": "",
            "assets": [{"image": {"url": url}}],
            "metadata": {"instagram": meta},
            "source": "claude-code-stories",
        }
    }
    payload = {"query": MUTATION, "variables": variables}
    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
        body_path = f.name
    r = subprocess.run(
        ["curl", "-s", "-X", "POST", API,
         "-H", f"Authorization: Bearer {TOKEN}",
         "-H", "Content-Type: application/json",
         "--data-binary", f"@{body_path}",
         "--max-time", "60"],
        capture_output=True, timeout=80,
    )
    if r.returncode != 0:
        return {"error": f"curl rc={r.returncode}", "stderr": r.stderr.decode("utf-8","replace")[:300]}
    return json.loads(r.stdout.decode("utf-8"))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--urls", required=True, help="JSON file with ordered story->url")
    p.add_argument("--link", default=None, help="URL to attach as sticker on the LAST story")
    p.add_argument("--mode", default="addToQueue",
                   choices=["addToQueue", "shareNow", "shareNext", "customScheduled", "recommendedTime"])
    p.add_argument("--channel", default=CHANNEL_INSTAGRAM)
    p.add_argument("--out", required=True, help="JSON file with all responses")
    args = p.parse_args()

    urls = list(json.loads(Path(args.urls).read_text(encoding="utf-8")).values())
    n = len(urls)
    print(f"[buffer-stories] {n} stories, link on #{n}: {args.link or '(none)'}", file=sys.stderr)

    results = []
    for i, url in enumerate(urls, 1):
        is_last = (i == n)
        link_arg = args.link if is_last else None
        t0 = time.time()
        resp = post_story(url, link_arg, args.mode, args.channel)
        dt = time.time() - t0
        # Extraer info útil
        ok = "PostActionSuccess" in json.dumps(resp)
        post_id = None
        due_at = None
        err = None
        if ok:
            try:
                post_id = resp["data"]["createPost"]["post"]["id"]
                due_at  = resp["data"]["createPost"]["post"]["dueAt"]
            except Exception:
                pass
        else:
            try:
                err = resp["data"]["createPost"].get("message")
            except Exception:
                err = json.dumps(resp)[:200]
        tag = " 🔗" if is_last and link_arg else ""
        print(f"[{i:02d}/{n}{tag}] {dt:.1f}s  ok={ok}  id={post_id}  due={due_at}  err={err}", file=sys.stderr)
        results.append({"index": i, "url": url, "link_attached": link_arg, "ok": ok,
                        "post_id": post_id, "due_at": due_at, "error": err, "raw": resp})
    Path(args.out).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[saved] {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
