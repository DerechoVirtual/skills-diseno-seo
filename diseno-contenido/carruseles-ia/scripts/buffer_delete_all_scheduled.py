"""
Borra TODOS los posts en estado 'scheduled' del organization en Buffer.
Acción destructiva: Carlos confirmó explícitamente.
"""
from __future__ import annotations
import json, os, subprocess, sys, tempfile, time
from pathlib import Path


API   = "https://api.buffer.com"
TOKEN = os.environ.get("BUFFER_TOKEN", "")  # export BUFFER_TOKEN=...
ORG   = "6a0c1377c788144fe2db8739"


def gql(query: str, variables: dict | None = None) -> dict:
    payload = {"query": query}
    if variables: payload["variables"] = variables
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


# 1) Listar scheduled
listing = gql(
    """query { posts(input: { organizationId: "%s", filter: { status: scheduled } }) {
        edges { node { id dueAt } } } }""" % ORG
)
edges = listing.get("data", {}).get("posts", {}).get("edges", [])
ids = [e["node"]["id"] for e in edges]
print(f"[scheduled] {len(ids)} posts encontrados")
for e in edges:
    print(f"  - {e['node']['id']}  due={e['node']['dueAt']}")

if not ids:
    print("[done] nada que borrar")
    sys.exit(0)

# 2) Borrar uno a uno
MUTATION = """
mutation Del($input: DeletePostInput!) {
  deletePost(input: $input) {
    __typename
    ... on DeletePostSuccess { id }
    ... on VoidMutationError { message }
  }
}
""".strip()

ok = 0; ko = 0
for pid in ids:
    t0 = time.time()
    resp = gql(MUTATION, {"input": {"id": pid}})
    dt = time.time() - t0
    typename = resp.get("data", {}).get("deletePost", {}).get("__typename", "?")
    success = typename == "DeletePostSuccess"
    if success:
        ok += 1
        print(f"  OK   {pid}  ({dt:.1f}s)")
    else:
        ko += 1
        msg = resp.get("data", {}).get("deletePost", {}).get("message", json.dumps(resp)[:200])
        print(f"  FAIL {pid}  {typename}  {msg}")

print(f"\n[result] ok={ok}  ko={ko}")
