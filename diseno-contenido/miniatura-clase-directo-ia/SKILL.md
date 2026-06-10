---
name: miniatura-clase-directo-ia
description: "Genera miniaturas (thumbnails) para CLASES EN DIRECTO de 'IA Para Abogados' / Derecho Virtual. Carlos a la izquierda (foto modelo en assets/), texto del título a la derecha en grande, fondo navy con gradient ULTRA-trabajado (capas + vignette + glow + circuitos tech), badge 'CLASE EN DIRECTO', fecha + hora prominente, logo DV. Default: miércoles 19:00. Activar cuando Carlos diga 'miniatura clase en directo', 'miniatura clase IA en directo', 'crear miniatura clase directo', 'miniatura para clase del miércoles', o variantes que combinen 'miniatura' + 'clase' + 'directo/en vivo/streaming'."
---

# Miniatura Clase en Directo — IA Para Abogados

Skill para generar miniaturas profesionales de **clases en directo** del canal/comunidad **IA Para Abogados** (Carlos Rivero, Derecho Virtual).

## Activación

Carlos dispara esta skill con frases como:
- "quiero crear miniatura clase en directo"
- "miniatura para la clase del miércoles"
- "miniatura clase IA directo"
- "crea miniatura para clase en vivo de [tema]"

## Defaults (no preguntar si Carlos no dice lo contrario)

| Variable | Default |
|---|---|
| Día | **miércoles** |
| Hora | **19:00** |
| Fondo | Navy `#0A1A3F` con gradient ULTRA-trabajado (NUNCA plano) |
| Modelo en imagen | Carlos (`assets/carlos_modelo.png`) |
| Logo | DV (`assets/logo-dv.png`) |
| Tamaño solicitado | 1080×1080 (cuadrado) — generar a `1024x1024` y resize a 1080×1080 con Pillow |
| Quality | `medium` (regla cardinal, NUNCA `high`) |
| Modelo IA | `gpt-image-2` (NO Nano Banana) |

Pedir a Carlos solo si falta:
- **Título de la clase** (ej. "CLASE CHAT GPT 5.5 Y NUEVOS AGENTES GPT")
- **Subtítulo / promesa** (ej. "Un nuevo paradigma en nuestro trabajo como Abogados")
- **Fecha concreta** (si NO es el próximo miércoles)

## Estilo visual fijo — REGLAS CARDINALES

### 1. Fondo navy ultra-trabajado (NUNCA plano)

Aplicar la regla `feedback_ads_dv_fondos_trabajados.md`. Mínimo 3 capas:

1. **Gradient base** radial o diagonal: `#0A1A3F` (navy profundo) → `#1B3D7A` (navy medio) → `#2E5BAB` (azul eléctrico) en una esquina.
2. **Vignette / spotlight** oscurecido en bordes para enmarcar al sujeto.
3. **Textura tech**: circuitos sutiles, líneas de código fantasmales, partículas de datos, redes neuronales en bokeh, hologramas semitransparentes con tono **púrpura `#7B2CBF`** y **dorado `#D4AF37`**.

### 2. Paleta IA Para Abogados

- **Navy:** `#0A1A3F` (base) / `#1B3D7A` (medio)
- **Azul eléctrico:** `#2E5BAB` / `#3C7BD9` (acentos tech)
- **Púrpura:** `#7B2CBF` (hologramas, glow)
- **Dorado metálico:** `#D4AF37` (badges, fecha, logo DV)
- **Blanco:** `#FFFFFF` (texto principal, alto contraste)

### 3. Composición fija

- **Carlos a la IZQUIERDA** ocupando ~⅓ del frame, recortado de cintura/pecho hacia arriba, mirada cámara, traje, iluminación lateral con borde de luz dorada/púrpura.
- **Texto principal CENTRO-DERECHA** en sans-serif bold tipo Inter / Montserrat 900 / Anton, todo MAYÚSCULAS, palabras de acento en **dorado `#D4AF37`**.
- **Badge "CLASE EN DIRECTO"** arriba a la derecha en pill rojo `#E63946` o pill rojo + punto blanco animado-look (estilo "live").
- **Fecha + hora** abajo derecha o centro inferior, en cápsula dorada con icono calendario + reloj (formato: `MIÉRCOLES 29 ABRIL · 19:00`).
- **Logo DV** esquina inferior izquierda, tamaño discreto.
- **Safe zone 12%** desde cada borde (regla cardinal). Nada de texto cortado.

### 4. Tipografía

- Título principal: 80–120 px equivalente, peso 800–900, tracking ajustado, line-height 0.95.
- Sub/promesa: 35–50 px, peso 600, color blanco con opacidad 95%.
- Badge "EN DIRECTO": 28–36 px peso 800, color blanco sobre rojo.
- Fecha: 32–42 px peso 700, navy oscuro sobre cápsula dorada.

## Prompt template (gpt-image-2)

> ⚠️ Pasar SIEMPRE 2 referencias: `carlos_modelo.png` (cara/cuerpo) + `logo-dv.png` (rama dorada).

```
YouTube/livestream thumbnail, square 1024x1024, ultra-cinematic tech aesthetic for "IA Para Abogados" (AI for Lawyers) live class.

LAYOUT:
- LEFT THIRD: photorealistic portrait of the man from the first reference image (Carlos, dark hair, beard, navy suit), shot from chest up, looking directly at camera with confident expression, dramatic three-point lighting with subtle gold/purple rim light on shoulders.
- CENTER + RIGHT: large bold ALL-CAPS title text "{TITULO_LINEA_1}" / "{TITULO_LINEA_2}" in sans-serif Inter Black or Anton font, white with selected accent words in metallic gold #D4AF37, line-height 0.95, font auto-fit to safe zone.
- BELOW TITLE: smaller subtitle "{SUBTITULO}" in white 60% opacity, weight 600.
- TOP-RIGHT corner: red pill badge "🔴 CLASE EN DIRECTO" in #E63946 with white text, slight glow.
- BOTTOM CENTER-RIGHT: gold capsule pill #D4AF37 with navy text containing calendar+clock icons and "{FECHA_HORA}" (e.g. "MIÉRCOLES 29 ABRIL · 19:00").
- BOTTOM-LEFT corner: small "DERECHO VIRTUAL" gold column logo from the second reference image, discreet size.

BACKGROUND (CRITICAL — NEVER FLAT):
- Layer 1: deep navy radial gradient #0A1A3F at center fading to #1B3D7A and #2E5BAB in one corner.
- Layer 2: cinematic vignette darkening edges to frame the subject.
- Layer 3: subtle tech texture — faint circuit board lines, holographic AI neural network nodes glowing in purple #7B2CBF and electric blue #3C7BD9, data particles bokeh, ghost code streams, depth of field blur.
- Layer 4: gold #D4AF37 spotlight beam from upper-right hitting Carlos's shoulder.

STYLE: high-end editorial tech magazine cover, dramatic, premium, NOT cartoon, NOT flat illustration. Maximum contrast and CTR. SAFE ZONE: at least 12% padding from every edge — no text touches borders. Sharp focus on Carlos and on the title.
```

## Script de generación

Usar el script existente de la skill `gpt-image-2`:

```bash
export OPENAI_API_KEY="<tu-api-key-openai>"  # ver memoria reference_openai.md

python ~/.claude/skills/gpt-image-2/scripts/edit_with_refs.py \
  --prompt "$(cat /tmp/prompt_miniatura.txt)" \
  --refs ~/.claude/skills/miniatura-clase-directo-ia/assets/carlos_modelo.png \
         ~/.claude/skills/miniatura-clase-directo-ia/assets/logo-dv.png \
  --size 1024x1024 \
  --quality medium \
  --output "$HOME/Downloads/miniatura_clase_{slug}.png"
```

Después, **resize 1024→1080** con Pillow:

```python
from PIL import Image
img = Image.open("miniatura_clase_xxx.png").resize((1080, 1080), Image.LANCZOS)
img.save("miniatura_clase_xxx_1080.png", "PNG", optimize=True)
```

## Workflow al recibir petición

1. Confirmar / preguntar **título + subtítulo + fecha** (si no se han dado).
2. Calcular slug del título para el nombre de archivo.
3. Componer prompt sustituyendo placeholders.
4. Llamar `edit_with_refs.py` con las 2 referencias.
5. Resize a 1080×1080.
6. Mostrar resultado a Carlos. Si dice algo como "más X" → regenerar variando solo lo pedido.

## Output paths

- Salida bruta 1024: `~/Downloads/miniatura_clase_<slug>_1024.png`
- Salida final 1080: `~/Downloads/miniatura_clase_<slug>_1080.png`

## Assets

```
~/.claude/skills/miniatura-clase-directo-ia/
├── SKILL.md                        ← este archivo
└── assets/
    ├── carlos_modelo.png            ← retrato Carlos (referencia obligatoria)
    └── logo-dv.png                  ← logo Derecho Virtual
```

## Memorias relacionadas

- `feedback_ads_dv_fondos_trabajados.md` — fondos NUNCA planos, mín 3 capas
- `feedback_gpt_image_2_nunca_high.md` — quality medium siempre
- `feedback_gpt_image_2_safe_zone_marron.md` — padding 12% obligatorio
- `feedback_default_imagen_gpt_image_2.md` — gpt-image-2 es default para imágenes redes
- `reference_openai.md` — API key

## NO hacer

- ❌ Fondo plano de color sólido.
- ❌ `quality=high` salvo orden expresa.
- ❌ Usar Nano Banana 2 (skill dedicada gpt-image-2).
- ❌ Texto cortado por bordes.
- ❌ Carlos a la derecha (regla canal: SIEMPRE izquierda).
- ❌ Estética cartoon / flat / educativo whiteboard (eso es otro canal).
