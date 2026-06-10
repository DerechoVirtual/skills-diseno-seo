# Llamada API gpt-image-2 — multi-image refs

## Endpoint

`POST https://api.openai.com/v1/images/edits`

## Headers

```
Authorization: Bearer ${OPENAI_API_KEY}
```

(no Content-Type explícito — `requests` lo añade automáticamente con boundary multipart cuando pasas `files=`)

## Form fields

| Campo | Valor | Notas |
|-------|-------|-------|
| `model` | `gpt-image-2` | El modelo de Carlos. NO `gpt-image-1`, NO `dall-e-3` |
| `size` | `1536x1024` | 3:2 oficial. Alternativa custom 2:1: `2048x1024` |
| `quality` | `medium` | NUNCA `high`. Drafts: `low` |
| `n` | `1` | Una imagen por llamada (la N viene por paralelización) |
| `prompt` | `<string>` | El prompt completo (ver `prompt_template.md`) |
| `image[]` | array | Hasta 16 imágenes de referencia. Default: 3 |

## Array de referencias (orden importa)

```python
files = [
    ("image[]", ("logo_dv.png",     open(LOGO,  "rb").read(), "image/png")),
    ("image[]", ("ref_estilo.png",  open(REF,   "rb").read(), "image/png")),
    ("image[]", ("lexi_pose.png",   open(LEXI,  "rb").read(), "image/png")),
]
```

Convención:
1. **Logo DV** primero (siempre)
2. **Referencia de estilo** segunda (una infografía aprobada del pack o de inspiración)
3. **Pose de Lexi** tercera (varía por infografía)

En el prompt referirlas como "reference image #1, #2, #3".

## Esqueleto Python

```python
import requests, base64

API_KEY = open("C:/Users/carlo/.claude/projects/.../memory/reference_openai.md").read()  # extraer key
ENDPOINT = "https://api.openai.com/v1/images/edits"

def call(prompt, logo, ref_style, lexi_pose, output_path):
    with open(logo, "rb") as a, open(ref_style, "rb") as b, open(lexi_pose, "rb") as c:
        files = [
            ("image[]", ("logo_dv.png",    a.read(), "image/png")),
            ("image[]", ("ref_estilo.png", b.read(), "image/png")),
            ("image[]", ("lexi.png",       c.read(), "image/png")),
        ]
    r = requests.post(
        ENDPOINT,
        headers={"Authorization": f"Bearer {API_KEY}"},
        data={
            "model": "gpt-image-2",
            "size": "1536x1024",
            "quality": "medium",
            "n": "1",
            "prompt": prompt,
        },
        files=files,
        timeout=300,
    )
    r.raise_for_status()
    b64 = r.json()["data"][0]["b64_json"]
    with open(output_path, "wb") as f:
        f.write(base64.b64decode(b64))
```

## Reintentos

```python
import time
for attempt in range(1, 4):
    try:
        call(...)
        break
    except Exception as e:
        if attempt < 3:
            time.sleep(5 * attempt)  # 5s, 10s, 15s
        else:
            raise
```

## Errores conocidos

- **`model_not_found`** → endpoint incorrecto. Verificar `/v1/images/edits` (no `/generations` para multi-image refs).
- **`RemoteDisconnected`** → rate limit. Bajar a 2 workers paralelos, esperar 30s.
- **`image too large`** → reducir tamaño de las refs PNG (max ~8MB cada una).
- **`unsupported size`** → usar `1536x1024` (siempre aceptado) en vez de custom.

## Paralelización (3 subagentes)

Lanzar 3 subagentes `general-purpose` en una sola llamada con múltiples bloques `Agent`:

```
Agent(description="Gen infografia 1", subagent_type="general-purpose", prompt="<self-contained>")
Agent(description="Gen infografia 2", subagent_type="general-purpose", prompt="<self-contained>")
Agent(description="Gen infografia 3", subagent_type="general-purpose", prompt="<self-contained>")
```

Cada prompt incluye: API key, endpoint, model, size, quality, paths de las 3 referencias, prompt completo a enviar, output path.

Tiempo típico: 90-180s por infografía en paralelo (vs 300-450s en serie).
