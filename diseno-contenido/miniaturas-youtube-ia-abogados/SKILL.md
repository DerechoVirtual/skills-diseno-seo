---
name: miniaturas-youtube-ia-abogados
description: >-
  Genera miniaturas (thumbnails) para videos YouTube del canal "IA para Abogados" de Carlos Rivero. ESTILO VALIDADO 2026-04-27 con 3 referencias en assets/references/. Activar cuando Carlos pida miniatura/thumbnail para un video del canal IA para Abogados, video sobre ChatGPT/Gemini/Claude/Perplexity/NotebookLM u otra herramienta IA aplicada al derecho/abogados. Usa gpt-image-2 (quality medium). REGLAS CARDINALES — (1) Carlos SIEMPRE aparece a la izquierda con expresión exagerada y halo azul; (2) Logo grande de la herramienta IA del video SIEMPRE presente; (3) Fondo gradient azul navy impresionante con capas (NO plano); (4) Texto blanco en mayúsculas gigante con outline negro arriba, máximo 2 líneas, 4-6 palabras totales; (5) Robot/icono 3D estilo Pixar abajo-derecha. El logo lo intenta descargar la skill automáticamente y solo lo pide a Carlos si falla.
---

# Miniaturas YouTube — IA para Abogados

Skill para crear miniaturas 1280×720 (16:9) para el canal **IA para Abogados** de Carlos Rivero. Estilo validado contra 3 miniaturas reales del canal (assets/references/).

## Reglas cardinales (no negociables)

1. **Carlos siempre aparece**. Foto recortada a la **izquierda** (~⅓ del ancho), expresión EXAGERADA pero específica: **ojos mirando hacia el logo/herramienta** con cara de **impresionado/asombro** (boca abierta tipo "wow", cejas arriba). NO mira a cámara, mira el logo como si acabara de descubrir algo. Halo azul eléctrico detrás de su silueta. Foto modelo en `assets/carlos_modelo.png`.
2. **Logo grande de la herramienta IA del video** siempre presente, ocupando el centro o centro-derecha. Ej: logo ChatGPT, Gemini, Claude, Perplexity, NotebookLM, Copilot, Llama, Grok, Sora, Midjourney…
3. **Fondo gradient azul navy IMPRESIONANTE**. Nunca plano. Mínimo 3 capas: gradiente radial azul oscuro→azul medio + textura de código binario/circuitos sutil + glow azul eléctrico irradiando desde el centro + vignette en bordes.
4. **Texto blanco MAYÚSCULAS GIGANTE** arriba (banner superior), máx 2 líneas, 4-6 palabras totales, sans-serif bold (estilo Bebas/Anton/Impact), **outline negro grueso** + sombra azul. Frase tipo gancho: "ESTA IA NO SE INVENTA ARTÍCULOS", "AHORRA HORAS DE TRABAJO", "CURSO ABOGADOS", "CHATGPT REVIENTA TODO".
5. **Robot 3D estilo Pixar/cartoon** abajo-derecha (azul + blanco + LED cian). Si la temática lo pide, sustituir por icono representativo (balanza, libro, código, **martillo de juez/toga si el video va de jueces o tribunales**). Tamaño ~25% del ancho.
6. **Iconos auxiliares flotando**: triángulo warning amarillo, flechas blancas finas señalando el logo, partículas azules. Refuerzan que algo "explota" o "alerta importante".
7. **Saturación alta, contraste alto**, sensación de YouTube clickbait pero profesional.
8. **Audiencia = ABOGADOS profesionales** (no opositores, no estudiantes de derecho carrera). Iconografía secundaria puede incluir balanza, toga, código civil, martillo de juez, sala de tribunales — pero siempre supeditado al logo principal de la herramienta IA.
9. **🚫 NUNCA cortar texto del banner por arriba** (regla cardinal aprendida 2026-04-27 — el primer batch falló esto). Tres barreras OBLIGATORIAS:
   - **Generación**: gpt-image-2 produce a 1536×1024. Prompt fuerza padding ≥12% top y prohíbe que cualquier letra toque el borde superior.
   - **Crop**: SIEMPRE top-anchored (`im.crop((left, 0, left+target_w, h))`) — NUNCA centrado vertical, porque eso come los primeros ~80px del banner. Verifica que `crop_to_youtube` en `scripts/generate.py` mantenga `top=0`.
   - **QA visual**: tras generar, abrir cada miniatura y comprobar que las dos líneas del banner están enteras y con margen de fondo navy visible arriba. Si alguna sale cortada → regenerar SOLO esa variación con prompt aún más estricto en padding superior.

## Paleta exacta

- Fondo base: gradient `#0A1A3D` → `#1E3A8A` → `#2563EB` (radial desde centro)
- Glow herramienta: cian eléctrico `#00D4FF`
- Halo Carlos: azul claro `#60A5FA` con difusión 80px
- Texto: blanco `#FFFFFF` + outline `#000000` 8px + sombra `#001E5C` 12px
- Warning amarillo: `#FFC107`
- Robot: cuerpo `#FFFFFF` + paneles `#1E3A8A` + LEDs `#00D4FF`

## Composición (1280×720)

```
┌──────────────────────────────────────────────────────────┐
│  [TEXTO BLANCO MAYÚSCULAS 2 LÍNEAS GIGANTE — banner sup] │  ← 25% sup
├──────────────────────────────────────────────────────────┤
│            │                              │  ⚠            │
│ CARLOS     │   [LOGO GIGANTE HERRAMIENTA] │  ↗            │  ← centro
│ (izq, ⅓)   │   con glow cian              │               │
│ halo azul  │                              │   [ROBOT 3D]  │
│            │                              │   abajo-der   │
└──────────────────────────────────────────────────────────┘
```

## Workflow

Cuando Carlos pida una miniatura, sigue estos pasos en orden:

### Paso 1 — Recoger inputs

Si Carlos no ha dado todos los datos, pregúntale en una sola tanda con AskUserQuestion:
- **Título** (frase corta 4-6 palabras MAYÚSCULAS, será el texto banner)
- **Herramienta IA del video** (ChatGPT, Gemini, Claude, Perplexity, NotebookLM, otra…)
- **Tono** (alarmante / asombro / curso / comparativa)

### Paso 2 — Conseguir el logo automáticamente

**SIEMPRE intenta tú primero**. Sólo pide a Carlos si fallan todas las opciones.

Logos conocidos en `assets/logos/` (cachear cuando se descarguen):
- `chatgpt.png`, `gemini.png`, `claude.png`, `perplexity.png`, `notebooklm.png`, `copilot.png`, `llama.png`, `grok.png`, `sora.png`, `midjourney.png`

Si no está cacheado, descárgalo con `scripts/get_logo.py <nombre>`. El script intenta:
1. URL conocida en el mapa interno (Wikipedia Commons / web oficial / CDN)
2. Búsqueda WebSearch + WebFetch del PNG transparente

Si después de eso no tienes el logo → **AHÍ pídelo a Carlos** ("no encuentro el logo de X, ¿me lo pasas?").

### Paso 3 — Generar la miniatura

Llama a `scripts/generate.py` con:
- `--title "TEXTO BANNER"`
- `--tool chatgpt|gemini|claude|...`
- `--carlos-photo assets/carlos_modelo.png`
- `--tool-logo assets/logos/<tool>.png`
- `--out output/miniatura_<slug>.png`

El script:
1. Llama a `gpt-image-2` (`/v1/images/edits`) pasando como references **carlos_modelo.png + tool_logo.png + ref_<algo>.png** (una de las 3 references como guía visual de estilo).
2. Tamaño: `1536x1024`, quality: `medium`.
3. Recorta a 16:9 (1536×864) y reescala a 1280×720.
4. Guarda en `output/`.

### Paso 4 — Mostrar y validar

Muestra la imagen a Carlos. Si pide ajustes (texto más grande, otra expresión, otro logo), ajusta el prompt y regenera.

## Prompt base para gpt-image-2 (edits)

```
YouTube thumbnail 16:9, "IA para Abogados" channel style.

LEFT THIRD: man from reference photo (Carlos), cropped from chest up, dramatic exaggerated facial expression (wide-open mouth in shock OR pointing finger directly at camera with wide eyes), strong electric-blue glow halo behind his silhouette (#60A5FA, 80px diffusion), highly saturated, sharp.

CENTER-RIGHT: huge {TOOL_NAME} logo from reference, with intense cyan glow (#00D4FF) radiating outward, slightly tilted for dynamism.

TOP BANNER: bold ALL-CAPS sans-serif text "{TITLE}" in pure white, 8px black outline, deep blue drop shadow (#001E5C), maximum 2 lines, condensed display font (Anton/Impact style), takes top 25% of frame.

BOTTOM-RIGHT CORNER: 3D Pixar-style cartoon robot (white body + navy panels + cyan LED eyes), friendly but tech, ~25% frame width.

FLOATING ELEMENTS: small yellow warning triangle, thin white arrows pointing toward the logo, subtle blue particles.

BACKGROUND: NEVER FLAT. Multi-layer radial gradient deep navy (#0A1A3D) → blue (#1E3A8A) → bright blue (#2563EB) from center, subtle binary-code/circuit-board texture overlay, electric blue glow radiating from center, dark vignette on edges. Layered, cinematic, premium feel.

OVERALL: high saturation, high contrast, YouTube clickbait but professional, premium production. 12% safe-zone padding so no text or face is cropped. NO additional text beyond the title.
```

## Output siempre

- Resolución final: **1280×720 PNG**
- Peso: < 2 MB (YouTube limit)
- Carpeta: `output/miniatura_<slug-titulo>.png`
- Tras generar, mostrar a Carlos y preguntar si va a grupos WhatsApp IA (skill `grupos-ia` lo cubre).

## NO hacer

- ❌ Fondos planos
- ❌ Carlos a la derecha o ausente
- ❌ Texto en minúsculas o frases largas (>6 palabras)
- ❌ Saturación baja / look "corporate aburrido"
- ❌ Sin logo de herramienta
- ❌ Sin halo azul detrás de Carlos
- ❌ Quality high en gpt-image-2 (siempre medium salvo orden expresa de Carlos)

## Referencias visuales (assets/references/)

- `ref_perplexity.png` — "ESTA IA NO SE INVENTA ARTÍCULOS" + Perplexity
- `ref_notebooklm.png` — "AHORRA HORAS DE TRABAJO" + NotebookLM
- `ref_gemini.png` — "CURSO ABOGADOS" + Gemini

Pasarlas como reference adicional al modelo cuando se llame `images/edits`.
