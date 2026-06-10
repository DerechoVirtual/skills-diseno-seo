# Estilo visual — carruseles-ia

Identidad visual fija para la cuenta @IAParaAbogados. No improvisar.

## Paleta

### Default — Navy oscuro

- **Base:** `#0A1628` (navy oscuro casi negro)
- **Gradient secundario:** `#1A2845` → `#0A1628` (radial desde top-left)
- **Acento dorado:** `#E8B85E` (para titulares clave, números, highlights)
- **Acento blanco:** `#F5F5F5` (texto cuerpo, no blanco puro)

Usar SIEMPRE para: comparativas, casos de uso jurídicos, contenido evergreen.

### Variante — Azul vivo (noticias / actualidad)

- **Base:** `#1E40AF` (azul eléctrico)
- **Gradient secundario:** `#3B82F6` → `#1E3A8A`
- **Acento dorado:** mismo `#E8B85E`
- **Acento blanco:** `#FFFFFF`

Usar SIEMPRE para: noticias, lanzamientos, anuncios urgentes, contenido fechado. Da sensación de "alerta / novedad".

## Tipografía

- **Titulares de portada:** sans-serif Black/Heavy, mayúsculas, tracking ajustado, peso 900. Referencias: Inter Black, Montserrat Black, Druk, Anton.
- **Subtítulos / bullets:** sans-serif Bold (700), mixto mayús/minús.
- **Cuerpo:** sans-serif Medium (500).
- **Números grandes:** misma familia Black, color dorado `#E8B85E`.

## Composición

### Slide 1 (portada)

- Titular gigante (ocupa 50-70% del lienzo).
- Sin keyword. Sin diálogo. Sin bocadillo.
- Imagen impactante de fondo (logo gigante difuminado, gradient con partículas, etc.).
- Si aparece Carlos: a la izquierda, mirando hacia el texto. Foto real, no IA.

### Slides intermedios

- Un titular bold arriba (15-20% altura).
- Asset real (logo/captura) protagonista en el centro.
- 1-3 bullets cortos abajo con peso medium.
- Mucho aire. No saturar.
- Numeración discreta esquina superior derecha (`02 / 07`).

### Slide final (CTA)

- Keyword/llamada a la acción gigante.
- Logo @IAParaAbogados.
- Si hay link: "Link en bio" o keyword para comentar.

## Prompt base gpt-image-2 (fondo navy)

```
Premium social media slide background, 1152x1440 vertical, deep navy blue gradient #0A1628 to #1A2845 radial from top-left, subtle vignette darkening edges, fine particle texture and very subtle geometric grid lines, polished studio depth, NO text rendered, leave large clean center area for typography overlay, NO logos, NO illustrations of people or screens, premium tech-editorial aesthetic, photographic depth, 12% safe-zone padding around edges. Quality medium.
```

## Prompt base gpt-image-2 (fondo azul vivo / noticias)

```
Premium news-flash social media slide background, 1152x1440 vertical, electric blue gradient #1E40AF to #3B82F6 to #1E3A8A radial, subtle light bloom from top-center suggesting breaking-news energy, fine grain and very subtle motion-blur radial lines, polished editorial depth, NO text, NO logos, NO illustrations, leave large clean center area for typography overlay, urgent but premium aesthetic, 12% safe-zone padding. Quality medium.
```

## Reglas técnicas gpt-image-2

- `quality=medium` por defecto. NUNCA `high` salvo petición textual de Carlos.
- Tamaños válidos:
  - 4:5 vertical → **1152x1440** (default carruseles)
  - 1:1 cuadrado → **1024x1024**
  - 9:16 historia → **1088x1920** (no aplica aquí salvo crossposting)
- NUNCA reescalar. Generar nativo.
- gpt-image-2 NO soporta `transparent`. Si necesitas alpha (recortar logo), usa gpt-image-1 o trabaja con fondos planos y composición Pillow.
- Anti rate-limit: máx 4 workers paralelos, prompts < 2000 chars, backoff exponencial ante 429.
- Si Carlos perdió tiempo con rate-limits anteriormente: mejor 4 secuenciales que 8 en paralelo.

## Composición de assets reales sobre el fondo IA

Dos vías:

**A) Pasar los assets a gpt-image-2 como referencia (`images` array)**
Útil cuando quieres que el modelo integre el logo/captura con sombra/luz coherente. Coste: el modelo puede recolocarlo o redibujar bordes.

**B) Composición Pillow (Python) post-generación**
Más control. Generas el fondo limpio con gpt-image-2, los headers tipográficos los pones tú con Pillow + fuente local, y los assets reales los pegas con `Image.alpha_composite`. Esta vía es la recomendada para preservar 100% la fidelidad del logo/captura — que es exactamente el motivo de existir de esta skill.

Default: **vía B** salvo que el slide pida una integración visual muy compleja (ej. logo "iluminado" desde dentro). Para esos casos, vía A.

## Carlos en los slides

Si aparece, usa fotos reales existentes. Hay material en:

```
C:\Users\carlo\.claude\skills\miniaturas-youtube-ia-abogados\assets\
```

NO generes a Carlos con gpt-image-2. Su cara real es una de las marcas de credibilidad del canal.
