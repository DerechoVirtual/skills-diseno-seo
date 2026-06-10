"""
Transcribe un vídeo de YouTube usando Gemini 3 Flash con fileData (sin descargar el archivo).
"""
import argparse, json, os, sys, time, urllib.request


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--api-key", default=os.environ.get("GEMINI_API_KEY"))
    args = p.parse_args()

    payload = {
        "contents": [{"parts": [
            {"fileData": {"mimeType": "video/*", "fileUri": args.url}},
            {"text": "Transcribe completamente este video en español, palabra por palabra, sin resúmenes. Incluye TODO el contenido hablado desde el inicio hasta el final. Si el video tiene segmentos en pantalla con texto importante (capturas, ejemplos), descríbelos brevemente entre corchetes. Devuelve solo la transcripción + descripciones, sin comentarios."}
        ]}],
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 65536}
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash:generateContent?key={args.api_key}"
    req = urllib.request.Request(url, json.dumps(payload).encode("utf-8"), {"Content-Type": "application/json"})

    t0 = time.time()
    print(f"[transcribe] enviando a Gemini 3 Flash...", file=sys.stderr)
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            result = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"HTTP {e.code} error body:\n{body[:3000]}", file=sys.stderr)
        sys.exit(1)
    dt = time.time() - t0
    print(f"[transcribe] {dt:.1f}s", file=sys.stderr)

    if "candidates" not in result or not result["candidates"]:
        print(json.dumps(result, indent=2)[:2000])
        sys.exit("ERROR: respuesta sin candidates")
    text = result["candidates"][0]["content"]["parts"][0]["text"]
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[saved] {args.out}  ({len(text):,} caracteres)", file=sys.stderr)


if __name__ == "__main__":
    main()
