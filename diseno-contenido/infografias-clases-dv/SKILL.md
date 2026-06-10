---
name: infografias-clases-dv
description: Genera infografías educativas para clases/temarios/tips trampa de oposiciones de Derecho Virtual con gpt-image-2. Reglas FIJAS NEGOCIABLES NUNCA — fondo marrón suave (pergamino), mascota Lexi (búho jurista) siempre presente, logo DV abajo derecha, tildes correctas obligatorias, texto íntegro JAMÁS recortado (si no cabe en una infografía, propone dividir en 2 o más). Maquetado final en PDF con img2pdf SIN PÉRDIDA. Activar cuando Carlos pida convertir clase/tema/temario/tips trampa/materia en infografías para Teachable o cuando hable de "infografías para mi clase de X" o similar.
---

# Infografías Clases DV — Skill canónica

Genera packs de infografías educativas para las clases de oposiciones de Derecho Virtual a partir de un texto/temario/tips trampa que Carlos te entrega.

## CUÁNDO ACTIVAR

Triggers:
- "crea infografías para esta clase"
- "infografías de [tema]"
- "convierte estos tips trampa en infografías"
- "haz X infografías de este temario"
- "infografías para Teachable"
- Carlos pega un texto de clase y dice "tres infografías" / "las que consideres"

## REGLAS INVIOLABLES (jamás romper)

### 1. Fondo marrón suave — pergamino
- Color: warm beige/cream con tinte marrón (#EFE5D7 → #E8DCC4)
- **NO blanco puro**. NO marrón oscuro saturado.
- Aspecto: papel pergamino antiguo / textbook vintage
- Aplicar al canvas completo + cajas RECUERDA / TEN CUIDADO en lavanda y rosa pálidos para contraste.

### 2. Lexi siempre presente
- Mascota oficial: búho marrón cartoon con gafas redondas y pluma de escribir
- 4 poses canónicas en `assets/lexi/`:
  - `lexi_pose_frontal.png` — neutra, mirando al frente
  - `lexi_pose_saluda.png` — ala levantada, presenta el tema
  - `lexi_pose_idea.png` — bombilla encendida, "ojo a esto"
  - `lexi_pose_estudia.png` — sentado en libros, leyendo
- **Asignar la pose según el contenido:**
  - Tema introductorio / presentación → `saluda`
  - Tip clave / concepto importante → `idea`
  - Estructura / sistematización → `estudia`
  - Default → `frontal`
- Pasar la pose elegida como referencia (`image[]`) a gpt-image-2.
- Integrarla en la escena central, NO flotando aparte.

### 3. Logo Derecho Virtual
- `assets/logo_dv.png`
- Esquina inferior derecha
- Tamaño pequeño y limpio
- Pasar como referencia (`image[]`) en cada llamada.

### 4. Tildes y diacríticos correctos — CERO TOLERANCIA
gpt-image-2 tiende a perder tildes. Forzar siempre con un bloque `CRITICAL TYPOGRAPHY RULE` en el prompt que liste las palabras vulnerables del temario concreto. Palabras frecuentes a vigilar:
- Á: artículos, pirámide, máxima, párrafo
- É: número, déficit, régimen, también
- Í: jurídico, título, párrafo, así
- Ó: posición, división, Constitución, declaración, organización, inclusión
- Ú: público, número, según
- Ñ: España, año, mañana, señor
- Combinadas: mnemotécnica, dogmática, orgánica, autonomía, ortográfica, económica

Frase obligatoria al final del bloque: **"ZERO spelling errors. ZERO missing diacritics."**

### 5. Texto íntegro — NUNCA RECORTAR
- El texto que Carlos pasa **debe aparecer completo** en las infografías.
- Si una palabra es de relleno y sobra, puedes eliminarla. Pero NUNCA recortes el contenido sustantivo.
- **Si una infografía queda sobrecargada de texto:** PROPÓN dividirla en 2 o 3 infografías. No comprimas tipografía hasta hacerla ilegible.
- Para tips trampa esto es CRÍTICO: el opositor tiene que leer el tip íntegro o no sirve de nada.

### 6. Layout estándar (3 columnas)
```
┌─────────────────────────────────────────────────┐
│ ⓘ TÍTULO EN MAYÚSCULAS                         │
│ ┌──RECUERDA──┐ ┌──ILUSTRACIÓN──┐ ┌──MNEMO──┐ │
│ │ 🧠         │ │   metáfora    │ │ Banner  │ │
│ │ • bullet   │ │   visual +    │ │ XXXXX   │ │
│ │ • bullet   │ │   Lexi        │ │ desglose│ │
│ │ • bullet   │ │               │ │ por     │ │
│ ├────────────┤ │               │ │ sílaba  │ │
│ │ ⚠️ CUIDADO │ │               │ │ 💡 hook │ │
│ │ • bullet   │ │               │ │         │ │
│ │ • bullet   │ │               │ │         │ │
│ └────────────┘ └───────────────┘ └─────────┘ │
│                                    [logo DV]   │
└─────────────────────────────────────────────────┘
```

Componentes obligatorios por infografía:
- **Header**: número en círculo del color tema + título en MAYÚSCULAS
- **RECUERDA** (caja lavanda, icono cerebro, 3-5 bullets) — info clave
- **TEN CUIDADO** (caja rosa pálido, triángulo rojo, 2-3 bullets) — avisos / errores comunes
- **ILUSTRACIÓN CENTRAL** — metáfora visual cartoon + Lexi integrado
- **REGLA MNEMOTÉCNICA (ANAGRAMA)**: banner con palabra clave + desglose silábico + bombilla con frase mnemónica
- **Logo DV** abajo derecha

Color tema único por infografía (un epígrafe = un color):
- Morado / azul / verde / rojo / teal / dorado / etc. (varía por infografía dentro del pack)

### 7. Parámetros API
- **Endpoint**: `https://api.openai.com/v1/images/edits` (multipart/form-data)
- **Model**: `gpt-image-2`
- **Size**: `1536x1024` (3:2 standard) — formato presentación
  - Alternativa custom 2:1: `2048x1024` (múltiplo de 16, ratio 2:1, 2.10 MP, dentro de límites 0.65–8.29 MP)
- **Quality**: `medium` SIEMPRE (NUNCA `high` salvo que Carlos lo pida explícitamente)
- **n**: `1`
- **image[]**: array de 3 referencias por defecto:
  1. `assets/logo_dv.png`
  2. Una infografía de referencia de estilo (ver `assets/examples/inspiracion_original/`)
  3. Pose de Lexi elegida según contenido
- **Auth**: `Authorization: Bearer ${OPENAI_API_KEY}` (ver memoria `reference_openai.md`)

### 8. Paralelización
- Lanzar **un subagente por infografía** en paralelo (general-purpose).
- Máximo 3-4 simultáneos (rate limit gpt-image-2 — ver memoria `feedback_gpt_image_2_anti_rate_limit.md`).
- Cada subagente self-contained: API key + prompt completo + paths input/output.
- Reintentos x3 con backoff (5s, 10s, 15s).

### 9. Maquetado PDF — SIN PÉRDIDA OBLIGATORIO
**Problema histórico:** maquetar con Pillow / reportlab degrada las imágenes (recompresión JPEG, downsampling).

**Solución obligatoria:** usar `img2pdf` que embebe los PNG byte-perfect.

```python
import img2pdf
pngs = ['infografia_1.png', 'infografia_2.png', 'infografia_3.png']
with open('output.pdf', 'wb') as f:
    f.write(img2pdf.convert(pngs))
```

**Validación post-PDF:**
- Tamaño del PDF ≥ suma de PNG individuales − 5 % (margen pequeño por estructura PDF)
- Si pesa significativamente menos, sospecha recompresión: investiga.

**PROHIBIDO:**
- `from PIL import Image; img.save(pdf, 'PDF')` → recomprime
- `reportlab.platypus.Image(...)` con auto-resize → recomprime
- ImageMagick `convert *.png out.pdf` (lo intenta sin pérdida pero a veces re-encoda)

### 10. Verificación final (siempre hacerla)
Antes de entregar:
1. Leer cada PNG con la Read tool y comprobar visualmente:
   - ¿Fondo marrón suave? ✓
   - ¿Lexi presente y bien integrado? ✓
   - ¿Logo DV abajo derecha? ✓
   - ¿Todas las tildes correctas? Repasar palabra por palabra. ✓
   - ¿Todo el texto del input visible? ✓
2. Si alguna infografía falla un check, REGENERAR esa concreta (no las 3) con el ajuste necesario.
3. Tras PDF: verificar peso ≥ suma PNGs − 5 %.

## FLUJO DE TRABAJO

1. Carlos pega un texto de clase/tema/tips trampa.
2. Detectar bloques de contenido (cada bloque → 1 infografía). Si Carlos pide N infografías, agrupar contenido en N bloques. Si no, decidir por extensión: 3 si encaja, 4-5 si hay mucho contenido, "X+Y" partidas si un bloque es demasiado grande.
3. Para cada bloque diseñar:
   - Color tema (no repetir colores en el mismo pack)
   - Metáfora visual central (pirámide, edificio, línea temporal, copa, pájaro con plumas...)
   - Mnemotécnica (anagrama o sigla) + desglose
   - Pose de Lexi
4. Escribir un prompt por infografía siguiendo la plantilla de `references/prompt_template.md`.
5. Lanzar 3 (o N) subagentes en paralelo. Patrón: `references/api_call.md`.
6. Esperar resultados, verificar visualmente cada PNG.
7. Combinar en PDF con `img2pdf`. Patrón: `references/pdf_assembly.md`.
8. Abrir el PDF y la carpeta para Carlos.
9. Reportar tildes / Lexi / logo / peso PDF como confirmación.

## DIRECTORIO DE TRABAJO

Ubicación de outputs por defecto: `C:\Users\carlo\OneDrive\Documentos\antigravity\<asignatura>_<tema>_<clase>_infografias\`

Estructura:
```
<output_dir>/
├── infografia_1_<topic>.png
├── infografia_2_<topic>.png
├── infografia_3_<topic>.png
├── <Asignatura>_<Tema>_<Clase>_Infografias.pdf
├── ref_estilo.png   (página 1 del PDF inspiración como referencia)
└── _gen.py          (script de generación, opcional, para reproducibilidad)
```

## REFERENCIAS

- `references/prompt_template.md` — plantilla completa de prompt para gpt-image-2
- `references/api_call.md` — cómo construir la llamada multipart con multi-image refs
- `references/pdf_assembly.md` — img2pdf sin pérdida + validación
- `assets/examples/inspiracion_original/` — PDF original de Carlos (3 páginas: Preámbulo, Art. 1, Art. 2) que define el formato canónico
- `assets/examples/v2_marron_lexi/` — pack final aprobado (Tema 1 Clase 1 Constitución) con marrón + Lexi + tildes
- `assets/lexi/` — 4 poses canónicas de la mascota
- `assets/logo_dv.png` — logo Derecho Virtual

## MEMORIAS RELACIONADAS

- `feedback_gpt_image_2_nunca_high.md` — quality medium siempre
- `feedback_gpt_image_2_anti_rate_limit.md` — máx 4 workers paralelos
- `feedback_default_imagen_gpt_image_2.md` — modelo por defecto para imágenes redes/educativas
- `reference_gpt_image_2_sizes.md` — tamaños válidos
- `reference_openai.md` — API key
- `feedback_no_pedir_permisos.md` — Carlos en modo omitir permisos: ejecutar sin preguntar entre pasos
