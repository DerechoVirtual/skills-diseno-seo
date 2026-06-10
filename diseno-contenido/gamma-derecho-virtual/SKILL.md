---
name: gamma-derecho-virtual
description: Crear presentaciones de Gamma para Carlos Rivero / Derecho Virtual con sus reglas fijas (copy literal preservado, modelo imagen Nano Banana 2, theme azul claro, corrección ortográfica previa). Activar SIEMPRE que Carlos pida "crea una presentación", "haz un Gamma", "genérame slides", "presentación de [tema]", "Gamma sobre X" o cualquier variante para Derecho Virtual / IA Para Abogados / Prime Opositores.
---

# Gamma — Presentaciones Derecho Virtual

Skill maestra para generar presentaciones con el conector nativo de Gamma siguiendo las reglas fijas de Carlos. Validada 2026-05-07.

## REGLAS CARDINALES INNEGOCIABLES

### 0. COMPACTAR ≠ RESUMIR — INNEGOCIABLE

**Regla aprendida 2026-05-10 v9:** cuando se fusionan 2-3 slides en 1 (para reducir nº de slides), el copy resultante debe **integrar la sustancia COMPLETA del guion** de las slides fusionadas — no quedarse en slogans sueltos.

**❌ MAL ejemplo (slogan vacío):**
> # ChatGPT sirve.
> Pero Claude encaja mejor.

**✅ BIEN ejemplo (sustancia integrada del guion):**
> # ChatGPT sirve.
>
> Yo lo uso. Sirve muchísimo.
>
> Pero cuando hablamos de **redacción jurídica**, **análisis de documentación larga**, **adaptación al estilo del abogado** y **trabajo profundo con expedientes**…
>
> **Claude encaja especialmente bien.**

**Reglas:**
- Cada slide compactada debe tener **3-6 frases** mínimo (no 1-2 slogans).
- El guion oral y el texto de la slide deben converger: lo que el ponente dice debe aparecer en gran parte en la slide (con énfasis y formato visual diferenciado).
- Bullet sueltos (•) sin frase explicativa = pobre. Mejor: frase + bullets de apoyo.
- Si el espectador silencia el audio, debe seguir entendiendo el mensaje.
- "Espacio negativo amplio" como excusa para texto pobre = NO. El espacio negativo viene del LAYOUT, no de la falta de contenido.

**Cuándo SÍ menos texto:**
- Slides puente / bisagra (ej. "Y ahora sí…", "El gran error…") — pueden ser punch dramático con pocas palabras.
- Big-number / stat slide ("1 abogado con IA = 10 sin IA") — el número es el mensaje.
- Slides de cita pura ("No es la herramienta. Es saberla usar.").

**Cuándo NO menos texto:**
- Slides de desarrollo / explicación.
- Slides de lista de beneficios / funciones.
- Slides de comparativa.
- Slides de "por qué" / razonamiento.

**Verificación pre-entrega:** leer cada slide compactada en voz alta. Si en 5 segundos NO se entiende el mensaje completo sin necesidad del audio del ponente → falta texto.

### 1. `textMode: "preserve"` SIEMPRE
- **NUNCA** usar `generate` ni `condense`. Solo `preserve`.
- El copy que pase Carlos entra **palabra por palabra**, sin resumir, sin reescribir, sin "mejorar".
- Si Carlos manda un guion para 8 slides, salen 8 slides con su texto literal.
- Si Carlos manda solo un titular, sale 1 slide con ese titular. NO inventar relleno.

### 2. Corrección ortográfica/gramatical PREVIA
- Antes de generar, leer todo el copy y **corregir erratas, tildes, concordancia, puntuación**.
- Si la corrección cambia significado o tono, **avisar a Carlos antes de generar** (mostrar el cambio).
- Si es solo errata clara (acentos, comas, mayúsculas), corregir en silencio y generar.
- **NUNCA** alterar el estilo, la voz o las palabras clave que use Carlos. Solo corregir errores objetivos.

### 3. Modelo de imagen: `gemini-3.1-flash-image` (Nano Banana 2)
- `imageOptions.model: "gemini-3.1-flash-image"` siempre.
- `imageOptions.source: "aiGenerated"` por defecto (salvo que Carlos pase fotos propias — ver sección 5).
- Solo cambiar a otro modelo (`imagen-4-ultra`, `recraft-v4-pro`, `flux-2-pro`, etc.) si Carlos lo pide explícitamente.
- ⚠️ En Gamma NO existe `gpt-image-2`, solo `gpt-image-1-medium/high`.

### 4. Theme: `default-light` (azul claro)
- `themeId: "default-light"` por defecto. Es el "Basic Light": fondo claro, acentos azul/navy, profesional.
- Solo cambiar si Carlos pide otro estilo. Alternativas válidas:
  - `blues` → azul más intenso/oscuro
  - `blueberry` → azul + morado vibrante
  - `nightsky` → gradient oscuro elegante
  - `twilight` → pastel/lavanda suave
- **NUNCA** usar themes muy oscuros sin que Carlos lo pida.

### 5. Idioma: `es`
- `textOptions.language: "es"` por defecto (o el que pida Carlos).

### 6. Prompt de imagen POR SLIDE — OBLIGATORIO
**Para CADA slide, redactar un prompt de imagen detallado.** No dejar que Gamma "adivine" la imagen a partir del texto.

**Formato del prompt (ES o EN, según calidad de render):**
- **Tipo de plano**: cinematic hero shot / close-up / wide angle / overhead / isometric…
- **Sujeto principal**: qué tiene que mostrar la imagen.
- **Texto que debe aparecer renderizado** (si aplica): entre comillas, claro y corto. Nano Banana 2 renderiza texto bien.
- **Branding obligatorio cuando toque**:
  - Claude / Anthropic → sunburst naranja 8 puntas, color `#D97757`.
  - Derecho Virtual → balanza, libros jurídicos, navy + dorado.
  - Prime Opositores → estética estudiantil, navy.
- **Ambient/iluminación**: dark mode premium / natural soft / warm golden hour…
- **Paleta**: alineada con el theme (`default-light` → azules suaves; si la imagen va dark mode, OK por contraste).
- **Calidad técnica**: "ultra-detailed, 4K, cinematic, depth of field, photorealistic" (o "modern vector illustration" según estilo).

**Cómo pasarlos a Gamma** (orden de preferencia):

**Vía A — `additionalInstructions` con prompts numerados** (recomendado para 1-5 slides):
```
Slide 1 image: <prompt detallado slide 1>.
Slide 2 image: <prompt detallado slide 2>.
...
```
Gamma respeta estas instrucciones por slide cuando son específicas.

**Vía B — Pre-generar con Nano Banana 2 + URLs Markdown** (recomendado para presentaciones grandes o cuando el resultado de Gamma no convence):
1. Generar cada imagen con la skill `anthropic-skills:nano-banana-2` usando el prompt redactado.
2. Subir a catbox.moe con `anthropic-skills:file-share` → URL pública.
3. Incrustar en el `inputText` con `![](url)` justo donde toque la imagen en la slide.
4. Resto de slides sin URL → Gamma rellena con `aiGenerated` siguiendo `additionalInstructions`.

**Vía C — `imageOptions.style` global** (solo cuando todas las slides comparten estética idéntica):
Pasar el prompt común en `imageOptions.style`. Útil para presentaciones con coherencia visual estricta.

**Regla de oro**: nunca dejar `imageOptions.style` vacío ni dejar que Gamma "adivine". Siempre prompt explícito.

### 6.5 Calidad de prompts de imagen — CONCEPTUAL, no abstracto

**Regla crítica (aprendida v6):** los prompts de imagen IA deben ser **escenas concretas que comuniquen el mensaje de la slide**, no símbolos abstractos genéricos.

**❌ Prompts MALOS:**
- "Símbolo de pausa con circuitería como raíces" → no comunica nada, es decoración vacía.
- "Tres iconos abstractos en grid" → genérico, no aporta concepto.
- "Curva exponencial dramática" → cliché, lo usa todo el mundo.
- "Símbolo € dorado glowing" → vacío.

**✅ Prompts BUENOS:**
- "Cinematic close-up de mano levantada en gesto stop, en foco. En el fondo borroso: despacho moderno con libro 'CÓDIGO CIVIL' abierto y laptop con interfaz Claude difuminada. Comunica: parar para entender los fundamentos antes de usar IA."
- "Editorial photo: dos abogados en split-screen perfectamente igualado — izquierda joven con laptop+dashboards IA glowing y café humeante, derecha abogado mayor en desk tradicional con torre de carpetas y papel manuscrito. Misma luz, mismo plano. Comunica: la brecha generacional con IA."
- "Aerial shot del despacho de un abogado a las 18:30: silla vacía con chaqueta colgada, laptop cerrado, mesa ordenada, una taza de café terminada, lápiz dorado paralelo a un cuaderno. Luz cálida del atardecer entrando. Comunica: salir antes del trabajo gracias a la IA."

**Estructura obligatoria de cada prompt:**
1. **Tipo de plano**: close-up / wide angle / aerial / split-screen / hero shot / overhead.
2. **Sujeto principal y acción**: qué se ve y qué está haciendo (no solo símbolos estáticos).
3. **Foco / desenfoque**: qué está en foco vs fondo borroso (depth of field).
4. **Atmosphere / iluminación**: hora del día, tipo de luz, ambient.
5. **Detalles concretos**: objetos identificables (libro 'CÓDIGO CIVIL', laptop con Claude, taza de café, balanza de bronce). Texto en español si aparece.
6. **Concepto comunicado**: lo que el espectador debe sentir / entender al ver la imagen — incluir explícitamente: "Comunica: <mensaje>".
7. **Paleta**: hex colors estrictos del deck.
8. **Branding**: si aplica (sunburst Claude #D97757, logo LexiAiPro, etc.).
9. **Calidad técnica**: "4K cinematic, depth of field, premium editorial photography".

**Verificación**: antes de aprobar una imagen, preguntarse: *"¿Esta imagen sin el texto de la slide ya transmite algo? ¿O es decoración vacía?"* Si no transmite, regenerar con prompt mejor.

**Slides con personajes / escenas humanas suelen ganar a símbolos abstractos.** Si una slide habla de "el abogado que sabe usar IA", mostrar UN ABOGADO USANDO IA, no un icono.

### 7. Recomendar fotos propias / capturas a Carlos — PROACTIVO
Antes de generar la presentación, **revisar slide por slide y avisar a Carlos** cuándo una foto suya o una captura de pantalla aportarían más que una imagen IA. NO esperar a que Carlos lo pida.

**Slides donde foto/captura GANA siempre a IA:**

| Tipo de slide | Qué recomendar |
|---|---|
| "Quién soy" / "Sobre mí" / Bio | Foto real de Carlos |
| Equipo docente / preparadora | Foto real (ej. Laura Pérez, Jueza Sustituta de Huelva) |
| Caso real / testimonio | Screenshot del WhatsApp / DM / reseña |
| Demo de herramienta / producto | Captura de pantalla del producto en uso |
| Datos / métricas reales | Captura del dashboard (Stripe, Teachable, MailerLite, GA…) |
| Antes/después | Screenshots reales de los dos estados |
| Tutorial paso a paso | Captura de cada paso |
| Producto físico (manuales, libros) | Foto real del producto |
| Despacho / ubicación / setup | Foto del espacio real |
| Branding propio (logo DV, IA Para Abogados) | Asset desde `assets/` si existe |
| Posts / carruseles / reels publicados | Screenshot del feed de Instagram |
| Email / newsletter | Captura del email real |

**Slides donde IA GANA a foto/captura:**

| Tipo de slide | Por qué |
|---|---|
| Hero shot conceptual / portada épica | IA da estética cinematográfica |
| Metáforas visuales abstractas | IA mejor para conceptos no tangibles |
| Iconografía decorativa | IA crea iconos custom |
| Ambientes aspiracionales ficticios | IA permite escenas imposibles |
| Diagramas / esquemas (si no los tienes ya) | IA puede generar (aunque editor Gamma tiene smartLayouts mejor) |

**Reglas específicas Derecho Virtual:**
- **Ads/contenido IA Para Abogados** → cara de Carlos SIEMPRE (memoria `feedback_ads_ia_abogados_carlos_siempre.md`).
- **Ads/contenido oposiciones Justicia** → si hay slide de equipo, foto Laura Pérez con credit "Jueza Sustituta de Huelva" (memoria `project_laura_jueza_huelva.md`).
- **Datos de oposiciones** (8,62% plaza, +2500 opositores, garantía 15 días) → captura de la landing `justicia-ads.derechovirtual.org` o gráfico real.

**Cómo avisar a Carlos:**
Antes de generar, mostrar tabla tipo:

```
Slides revisadas. Recomiendo:
- Slide 1 (portada "Quién soy"): foto tuya en el despacho. ¿Me la pasas?
- Slide 3 (caso real): screenshot del WhatsApp del cliente. ¿La tienes?
- Slide 5 (resultados): captura de Stripe con MRR. ¿La pillo yo vía API o me la pasas?
- Resto: imágenes IA con prompts que ahora te enseño.
```

Carlos decide qué mandar y qué dejar en IA. Si dice "tira con IA todo", se respeta y se generan prompts para todas. Si dice "te paso 1 y 3", esperar a que las mande, subir a catbox vía `file-share`, y proceder.

**No bloquear:** si Carlos no responde o dice "luego", generar con IA y dejar nota al final ("recuerda subir tu foto a la slide 1 desde el editor Gamma").

---

## CÓMO METER FOTOS PROPIAS DE CARLOS

Gamma **sí soporta imágenes propias**, pero por **URL pública** (no hay endpoint de upload por API). Tres caminos:

### Opción A — Carlos manda URL pública directamente
Si la foto ya está en internet (web DV, Drive público, etc.), incrustarla en el `inputText` con sintaxis Markdown:
```markdown
# Slide título

Texto de la slide aquí.

![Descripción](https://url-publica.com/foto.jpg)
```
Con `textMode: preserve` Gamma respeta la imagen donde la metas.

### Opción B — Carlos manda archivo local
1. Invocar la skill `anthropic-skills:file-share` para subir a catbox.moe.
2. Recibir URL directa.
3. Incrustarla en el `inputText` como en Opción A.

### Opción C — Edición manual post-generación
Generar la presentación normal y decirle a Carlos que arrastre las fotos en el editor Gamma (drag & drop). Útil para 1-2 fotos puntuales.

### Cuando Carlos quiere mezclar foto propia + IA
Estructurar el `inputText` con preserve:
- Slides con foto propia → marcar la URL en Markdown.
- Slides con imagen IA → dejar que Gamma genere (no marcar imagen, Gamma rellena con `aiGenerated`).

---

## PARÁMETROS BASE DE LLAMADA

```json
{
  "inputText": "<copy literal de Carlos, ya corregido ortográficamente, estructurado por slides>",
  "format": "presentation",
  "textMode": "preserve",
  "themeId": "default-light",
  "textOptions": {
    "language": "es"
  },
  "imageOptions": {
    "model": "gemini-3.1-flash-image",
    "source": "aiGenerated"
  }
}
```

### Estructurar `inputText` para `preserve`
Separar slides claramente. Cada slide empieza con `#` (heading 1) o un separador `---`. Ejemplo:

```markdown
# Título Slide 1
Bullet 1
Bullet 2

---

# Título Slide 2
Texto de cuerpo aquí.
![](https://foto-propia.com/img.jpg)

---

# Slide 3
...
```

---

## WORKFLOW

1. **Recibir copy de Carlos** (texto, audio transcrito, lista de bullets, guion completo).
2. **Pasar revisión ortográfica/gramatical**:
   - Tildes, acentos diacríticos.
   - Concordancia género/número.
   - Puntuación (comas, puntos, mayúsculas tras punto).
   - Si encuentras algo dudoso (no errata clara), preguntar a Carlos antes de generar.
3. **Estructurar en slides** con separadores Markdown si Carlos no lo ha hecho ya.
4. **Detectar imágenes propias**: si Carlos mencionó "mi foto X" o "la imagen de Y", pedir URL o subir vía `file-share`.
5. **Llamar al tool `mcp__f1aa1913-...__generate`** con los parámetros base + el `inputText` corregido.
6. **Esperar `status: completed`** llamando a `get_generation_status` (suele tardar 30-90 s para 1-10 slides).
7. **Devolver el `gammaUrl`** a Carlos con un resumen breve (nº slides, theme usado, créditos consumidos/restantes).

---

## QUÉ HACER CUANDO HAY ERROR EN EL COPY

Si Carlos pide enviar y detectas un error (ortográfico, factual obvio, dato incoherente):

- **Errata clara** (tilde, mayúscula, coma) → corregir en silencio, generar, mencionar al final ("corregí 2 tildes").
- **Error que cambia significado** → mostrar el cambio antes de generar y esperar OK.
- **Dato dudoso** (cifra, nombre, fecha) → preguntar a Carlos en una frase corta antes de generar.

NO bloquear la generación por dudas pequeñas. Carlos opera en modo "ejecuta sin pedir permisos".

---

## EJEMPLOS DE CALL

### Ejemplo 1: presentación simple 5 slides
```
inputText: "# Bienvenida\nClaude Code en tu despacho\n\n---\n\n# Qué es..."
textMode: preserve
themeId: default-light
imageOptions: { model: "gemini-3.1-flash-image", source: "aiGenerated" }
```

### Ejemplo 2: con foto propia de Carlos
```
inputText: "# Quién soy\n![](https://catbox.moe/foto-carlos.jpg)\nAbogado, fundador Derecho Virtual\n\n---\n\n# Mi propuesta..."
textMode: preserve
themeId: default-light
imageOptions: { model: "gemini-3.1-flash-image", source: "aiGenerated" }
```

### Ejemplo 3: tema azul más intenso
```
themeId: blues
```

---

## EDITAR UNA PRESENTACIÓN YA CREADA

La API de Gamma **NO permite editar** una presentación existente. Los tools `generate` y `generate_from_template` solo CREAN nuevas (lo dicen explícitamente en su descripción). Tres caminos según el caso:

### Opción 1 — Edición manual en el editor Gamma (recomendado para retoques)
Carlos abre el `gammaUrl`, edita texto, imágenes, theme, layout, lo que quiera. El editor de Gamma es WYSIWYG y soporta todo. Útil para:
- Cambios pequeños (corregir una palabra, mover una imagen).
- Subir fotos propias arrastrándolas.
- Ajustes finos de diseño.

### Opción 2 — Regenerar desde la propia presentación como template
Usar `generate_from_template` pasando el `gammaId` de la presentación anterior + un `prompt` con las directivas de cambio. Crea una **nueva** presentación basada en la original con los cambios aplicados.

Ejemplos de directivas válidas en el `prompt`:
- "Elimina la sección de equipo"
- "Reordena: pon 'Nuestra solución' antes de 'El problema'"
- "Adapta para audiencia de despachos pequeños"
- "Sustituye '[[cliente]]' por 'Bufete García'"
- "Añade una slide final con CTA a calendly.com/derechovirtual"

⚠️ Genera URL nueva — la original sigue intacta. Útil cuando Carlos quiere variantes (misma base, distinto público).

**Cómo obtener el `gammaId`:** del `gammaUrl` (`https://gamma.app/docs/<gammaId>`) o llamando a `get_gammas`.

### Opción 3 — Regenerar de cero con `generate`
Si los cambios son grandes (cambia tema completo, reescribe el guion), generar nueva con `generate` + el copy revisado. Más rápido que tirar de template para cambios masivos.

### Cuándo usar cada una

| Situación | Opción |
|---|---|
| Erratas, retoques visuales, subir foto propia, cambio de theme | 1 (manual) |
| Variante para otro público, quitar/añadir slides, sustituir variables | 2 (template) |
| Reescritura del 50%+, pivote de tema | 3 (regenerar) |

---

## NO HACER

- ❌ Usar `textMode: generate` o `condense`.
- ❌ Resumir, parafrasear o "mejorar" el copy de Carlos.
- ❌ Cambiar el modelo de imagen sin que Carlos lo pida.
- ❌ Usar themes oscuros (`nightsky`, `blues` puro) por defecto.
- ❌ Inventar contenido de slides cuando Carlos manda solo un titular.
- ❌ Subir imágenes locales a Gamma directamente (no hay API de upload).
- ❌ Bloquear la generación por dudas menores — corregir y avisar al entregar.
- ❌ **REGENERAR DE CERO PARA CAMBIOS MENORES**. Ver regla siguiente.

## REGLAS PARA PPTX (PowerPoint nativo) — APRENDIDAS A GOLPES

Cuando se construya una presentación en `.pptx` (script python-pptx, skill ppt-master, etc.) en lugar de Gamma:

### Color — AZUL es el default de Carlos
- **Default obligatorio**: paleta azul (azul polvo claro `#E4ECF7` / `#E8EEF7` como fondo, navy profundo `#0F2A5C` o `#0A1F44` como tinta principal, azul cobalto `#2563EB` como acento secundario, naranja Claude `#D97757` como acento primario para identidad).
- **NUNCA** improvisar paletas tipo "crema editorial" o cualquier otra alternativa "innovadora" sin que Carlos lo pida explícitamente. Carlos prefiere azul claro siempre como base.
- **Innovación permitida**: variar tonalidades de azul (polvo / cobalto / cobalt vibrante / azul Yves Klein), combinar con blanco/crema sutil, contrast con naranja Claude. Nunca caer en navy genérico aburrido + dorado pomposo.

### Logo en footer — visible o nada
- Tamaño mínimo: **0.6 inches de altura** (no 0.35 que parece sello de correos).
- Posición: bottom-right con margen 0.4" del borde inferior y 0.5" del borde derecho.
- **NO solapar texto del footer con el logo**. El texto del footer (etiqueta de sección, numeración) va en zona separada — banda inferior con fondo sólido o margen bien marcado.
- Si el logo es cuadrado o cuadrado-ish, mantener proporciones reales (no estirar).
- Probar siempre que el logo se LEE — si en thumbnails parece un punto, está mal.

### Portada (slide 1) — overlay full slide, no parches
- Cuando hay imagen de fondo full-bleed: el overlay (color sólido semi-transparente o gradient) DEBE cubrir TODA la slide, no solo la mitad o un tercio.
- Si quieres jerarquía con texto a un lado: en vez de overlay parcial, usar **gradient lineal de izquierda a derecha** (de opaco a transparente) para que la imagen aparezca solo en el lado del texto vacío.
- Alternativa: **dividir la slide en dos columnas reales** — columna 50% imagen pura sin overlay + columna 50% color sólido (ej. azul cobalto) con texto. Sin solapamientos.
- **NUNCA** dejar fragmentos de imagen subyacente expuestos sin contexto (como pasó con la portada "JURIS" donde se veía la mitad de una revista que no encajaba con nada).

### Footer protegido
- El footer (logo + etiqueta + número de slide) va en una **banda inferior con fondo sólido** (color del theme — azul polvo, blanco, navy según jerarquía) que NO se solapa con imágenes ni elementos visuales de la slide.
- Mínimo 0.6" de altura para la banda.

### Capturas de pantalla — SIEMPRE pasar por gpt-image-2 para composición premium

**Regla crítica (2026-05-10):** una captura de pantalla cruda (screenshot de una web, dashboard, app) NUNCA se inserta tal cual en una slide premium. Se "envuelve" en una composición editorial generada por gpt-image-2 que incluye la captura como elemento central pero MEJORA:
- El fondo (gradiente premium navy/cobalto/crema según paleta del deck)
- El marco (sombra suave, esquinas redondeadas sutiles, marco metálico fino)
- El contexto (objetos decorativos coherentes con el tema: balanza, libros, MacBook borroso, etc.)
- Limpia bordes feos del browser/OS (chrome de navegador, barra de tareas)

**Flujo técnico (gpt-image-2 modo `edits` con imagen como input):**

```python
from openai import OpenAI
client = OpenAI(api_key=API_KEY)

with open("captura-cruda.png", "rb") as img_file:
    response = client.images.edit(
        model="gpt-image-2",
        image=img_file,
        prompt=(
            "Premium editorial composition for legal-tech magazine. "
            "Feature this screenshot as the CENTRAL element, displayed on a sleek device "
            "or framed with a subtle navy bezel. Place it on a soft powder blue background "
            "(#E8EEF7) with cinematic lighting from the upper-left. Add subtle decorative "
            "elements: brass scales of justice partially blurred in foreground, leather "
            "legal folder, a fountain pen. Soft shadow under the device. Cool premium "
            "tones, depth of field. ALL TEXT VISIBLE IN THE SCREENSHOT MUST REMAIN "
            "READABLE AND IN SPANISH. Editorial 4K quality. "
            "STRICT palette: powder blue, navy, cobalt, orange Claude accent."
        ),
        size="1536x1024",  # o el ratio adecuado para el slot
        quality="medium",  # quality medium para capturas (low pierde legibilidad del texto)
    )
```

**Por qué `quality="medium"` para capturas:** el texto pequeño dentro de la captura debe quedar legible. `quality="low"` lo emborrona.

**Cuándo aplicar este flujo:**
- ✅ Captura web (pricing ChatGPT, landing Derecho Virtual, justicia-ads, derechovirtual.com)
- ✅ Captura dashboard (Cowork, Stripe, Teachable, MailerLite, n8n…)
- ✅ Captura YouTube (canal, video específico)
- ✅ Captura cualquier app/herramienta

**Cuándo NO aplicar (insertar directo):**
- ❌ Foto de persona (Carlos, Abel, Laura) — son fotos profesionales ya producidas, no capturas
- ❌ Logos de marcas — van directos en su forma original

**Ventajas del flujo:**
- La captura se ve PREMIUM (no como un screenshot pegado).
- Los bordes feos del browser/OS desaparecen.
- El fondo encaja con la paleta del deck.
- Da sensación de "diseño cuidado" en vez de "captura rápida".

**Coste extra:** cada captura procesada cuesta ~0,02-0,04 € adicional (gpt-image-2 quality medium con imagen input). Vale la pena por el upgrade visual.

### Imágenes IA — texto SIEMPRE en español
- **Cualquier texto que aparezca renderizado dentro de una imagen IA (titulares de revistas, sellos, etiquetas, interfaces, libros, banners, carteles) debe estar en ESPAÑOL.**
- Aplica tanto a Gamma como a PPTX y cualquier otra skill que genere imágenes (gpt-image-2, Nano Banana 2, etc.).
- **Cómo forzarlo en el prompt:**
  - Listar explícitamente el idioma: *"All text rendered inside the image MUST be in Spanish. NO English text anywhere."*
  - Si la imagen tiene una revista/libro/cartel ficticio: dar el nombre y subtítulo en español. Ej. "magazine titled 'LexiAiPro' with subtitle 'INTELIGENCIA ARTIFICIAL PARA ABOGADOS'".
  - Si la imagen tiene una pantalla/UI: especificar "interface text in Spanish, e.g. 'Buenas tardes, ¿en qué puedo ayudarte?'".
  - Si tiene sellos/badges: indicar palabra exacta en español ("INSUFICIENTE", "URGENTE", "CONFIDENCIAL", etc.).
- **Verificación post-generación**: leer la imagen resultante. Si detectas inglés, regenerar con prompt reforzado. Cero tolerancia a inglés en imágenes para audiencia hispana.
- **Excepción**: solo cuando Carlos pida explícitamente texto en otro idioma (ej. para audiencia internacional).

### REGLA INNEGOCIABLE PYTHON-PPTX: solo `width` O solo `height`, NUNCA ambos

**Aprendido a golpes v8:** cuando se pasa `add_picture(path, x, y, width=W, height=H)` con AMBOS valores, python-pptx **estira/comprime** la imagen para forzar esas dimensiones. Si el aspect ratio del slot (W/H) no coincide EXACTO con el aspect ratio de la imagen, **se deforma**.

**Helper obligatorio:**
```python
def img_native(slide, path, x, y, *, width=None, height=None):
    """Inserta preservando aspect ratio. SOLO uno de los dos."""
    assert (width is None) != (height is None), \
        "Pasa SOLO width O SOLO height, nunca ambos"
    return slide.shapes.add_picture(str(path), x, y, width=width, height=height)
```

**Flujo correcto:**
1. Conocer el aspect ratio de la imagen (calculado del PNG/JPG real con `PIL.Image.size` o conocido del prompt gpt-image-2 size).
2. Decidir el slot por UN solo eje (width O height).
3. Pasar solo ese eje a `add_picture`. python-pptx calcula el otro respetando aspect ratio.
4. **Diseñar el layout** sabiendo el tamaño físico real que ocupará la imagen, no a la inversa.

**Validación pre-generación:** antes de generar imagen IA, decidir el slot final del slide y asegurar que el aspect ratio del slot = aspect ratio de la imagen a generar.

**Cards blancas envolviendo imagen:** evitar. La card blanca con imagen "dentro" tienta a forzar w+h del slot interior. Mejor:
- Imagen directa con un borde fino opcional (`shape.line` con color fino).
- O un sombra sutil simulada con shape detrás semi-transparente.

### Aspect ratio NATIVO de cada imagen (NUNCA redimensionar a la fuerza)

**Regla crítica (aprendida v7):** cada imagen debe **generarse en el aspect ratio EXACTO de su slot final** en la slide. Redimensionar después degrada la calidad o deforma proporciones.

**Mapping aspect ratio → tamaño gpt-image-2 (acepta custom, múltiplos de 16):**

| Tipo de slot | Aspect ratio | Tamaño a generar | Uso típico |
|---|---|---|---|
| Square card | 1:1 | **1024×1024** | Símbolos, balanzas, badges, retratos cuadrados |
| Portrait card lateral | 4:5 | **1024×1280** | Personas, retratos, escenas verticales lateral |
| Portrait estrecho | 2:3 | **1024×1536** | Tower images, columnas largas |
| Landscape estándar | 3:2 | **1536×1024** | Close-ups, escenas amplias, overheads |
| Landscape 16:9 | 16:9 | **1920×1088** | Full-bleed, hero shots, split-screens |
| Banner panorámico | 5:2 | **1920×768** | Bandas superiores/inferiores, headers |
| Hero portrait | 4:5 | **1280×1600** | Personajes prominentes |

**REGLAS ABSOLUTAS:**
- Antes de generar, decidir el slot exacto donde irá la imagen → elegir aspect ratio → generar nativo.
- ❌ NUNCA generar 1024×1024 y meterla en slot 16:9 redimensionando (deforma o crop pierde info).
- ❌ NUNCA estirar imágenes para llenar (siempre fit, nunca stretch).
- ✅ Si en python-pptx la imagen tiene que entrar en un slot fijo, **generar la imagen en el ratio del slot** y dejar que `add_picture` la coloque sin redimensionar agresivamente.

### Variedad RADICAL de layouts (no copy-paste visual)

**Regla crítica (aprendida v7):** en un deck de 20 slides, NO repetir el mismo layout más de 2-3 veces. El espectador debe sentir que cada slide es **una pieza distinta** dentro de la misma colección.

**Catálogo de layouts mínimo a rotar (objetivo: 10-12 distintos en 20 slides):**

1. **Cover split 50/50** — bloque color izq + imagen full der (portadas)
2. **Image-full-bleed-overlay** — imagen 16:9 ocupa toda la slide, overlay sutil con texto encima
3. **Hero-quote (no-image)** — titular GIGANTE centrado con espacio negativo, sin imagen (deja respirar)
4. **Big-number** — número/stat enorme dominante + texto pequeño + imagen pequeña esquina opcional
5. **Comparison-split-vertical** — dos columnas verticales con título+bullets en cada una
6. **Magazine-3-columns** — 3 columnas estilo revista (icono+título+párrafo en cada una)
7. **Image-top-banner** — imagen panorámica 5:2 arriba + texto abajo
8. **Image-bottom-banner** — texto arriba + imagen panorámica 5:2 abajo
9. **Text-left-image-right** — texto izq + card vertical 4:5 derecha
10. **Image-left-text-right** — variante invertida
11. **Centered-text-only** — todo el texto centrado vertical+horizontal, mucho aire (transiciones)
12. **Logo-row-card** — banda con logos reales de marcas
13. **Portrait-large-left** — foto retrato 4:5 grande izquierda + texto derecha (presentación personal)
14. **Symbol-hero** — símbolo/imagen square central como hero + texto orbitando
15. **Diagonal-split** — corte diagonal con imagen en una mitad, texto en la otra

**REGLAS ABSOLUTAS:**
- ❌ NUNCA usar el mismo layout en slides consecutivas.
- ❌ NUNCA repetir más de 2 veces el mismo layout en un deck de 20 slides.
- ✅ Variar TAMAÑO de la imagen entre slides (a veces 25%, a veces 60%, a veces 100% full-bleed).
- ✅ Variar POSICIÓN de la imagen (izq, der, centro, arriba, abajo, esquina, fondo).
- ✅ Algunas slides SIN imagen IA (centered-text-only, hero-quote, big-number) — el espacio negativo es diseño.
- ✅ Cada slide debe sentirse como una página única de revista, no una plantilla rellenable.

### Coherencia imagen IA ↔ paleta del deck
- **Las imágenes IA generadas DEBEN compartir paleta con el resto del PPT.**
- Si el deck es azul polvo + navy, los prompts de las imágenes deben pedir explícitamente esos colores.
- **NUNCA** generar imágenes con paleta A (ej. crema/terracota) y luego meterlas en deck con paleta B (ej. azul). Resultado: incoherencia visual.
- En cada prompt de imagen, listar los hex colors del deck y EXCLUIR los colores opuestos (ej. "NO terracota, NO crema dominante").

### Tipografías — IMPACTANTES y JERÁRQUICAS

**🆕 PAREJA TIPOGRÁFICA OFICIAL CARLOS (validada 2026-05-10): `Fraunces` + `Inter`**

Esta es la combinación oficial para todas las presentaciones de Carlos / Derecho Virtual a partir de ahora. Carlos las tiene instaladas. Ambas son Google Fonts gratuitas (descargar de fonts.google.com si falta).

**Display / Titulares + Citas → `Fraunces`:**
- **Heurística de uso (auto-aplicar):** todo run con `italic=True` O `size ≥ 28pt` → Fraunces.
- Es una serif moderna premium con curvas elegantes (opsz axis), perfecta para titulares editoriales y citas.
- **Tamaño portada**: 50-72pt (sweet spot 56-64pt). NO subir a 90pt+ — provoca desbordes (lección aprendida v4).
- **Tamaño títulos secundarios**: 40-54pt.
- **Mayúsculas**: opcional según tono. Mixed case ("Claude para abogados.") da look editorial Vogue/The Atlantic. MAYÚSCULAS para declarations potentes ("NINGÚN PROMPT TE SALVA.").
- **Citas / hooks**: Fraunces italic 14-16pt en color de acento (naranja Claude, cobalto según paleta).
- **Contraste cromático en título**: dividir en 2 colores cuando hay 2 conceptos. Ej: "CLAUDE" en crema + "PARA ABOGADOS." en naranja Claude.

**Cuerpo / sub-titulares → `Inter`:**
- **Heurística:** todo run con `size < 28pt` y NO italic → Inter.
- Sans-serif moderna, geométrica, máxima legibilidad. La "Helvetica del 2026" — usada por Linear, Stripe, Vercel.
- **Tamaño subtítulo**: 17-20pt.
- **Tamaño cuerpo**: 13-16pt.
- **Bold**: para énfasis. Itálicas → cambiar a Fraunces.
- **Line-spacing**: 1.3-1.45 para legibilidad cómoda.

**Mono / datos / etiquetas → `JetBrains Mono` o `Consolas`:**
- **Default**: `JetBrains Mono` (mejor combinación visual con Inter).
- **Fallback**: `Consolas` (siempre disponible Windows).
- **Tamaño**: 9-11pt.
- **Uso**: eyebrows ("01 · INTRODUCCIÓN"), número de slide, ratios, código, datos numéricos.

**Si Carlos pide otra cosa:** respetar. Pero default permanente: Fraunces + Inter.

**Eyebrow / kicker (etiqueta superior):**
- Font mono Consolas 10-11pt **bold MAYÚSCULAS** con **letter-spacing amplio** (tracking 200-400 unidades en python-pptx via `run.font._rPr.set('spc', '400')`).
- Color de acento (no tinta principal).

**REGLAS ABSOLUTAS:**
- ❌ **NUNCA** usar Calibri en presentaciones premium — es el "Times New Roman" de los slides genéricos.
- ❌ **NUNCA** usar tipografía display sin condensar para titulares de portada (queda flojo).
- ✅ **SIEMPRE** mezclar mínimo 3 familias tipográficas (display + sans + mono) para crear jerarquía.
- ✅ **SIEMPRE** mayúsculas + contraste cromático en titulares de portadas.

**OJO: el principio es DESTACAR, no Impact 90 dogmático.**
- Impact, Bahnschrift Condensed, Aptos Black, Bebas Neue, Anton, Archivo Black son **opciones** cuando se busca contundencia.
- Lo importante: el titular **debe romper visualmente** vs el cuerpo. Tamaño grande + peso bold + contraste cromático.
- Variar tamaños según contexto (60-100pt portada, 40-70pt secundarios, 28-40pt internas).
- No siempre mayúsculas si la slide pide tono más conversacional o íntimo (ej. cita, agradecimiento). Mayúsculas en portadas y declarations potentes; mixed case en preguntas o reflexiones.

### Marcas, herramientas, productos mencionados → LOGO REAL, no solo texto

**REGLA INNEGOCIABLE**: cuando una slide mencione una marca/herramienta/producto identificable (ChatGPT, Gemini, Claude, OpenAI, Anthropic, Google, Microsoft, vLex, CENDOJ, Stripe, MailerLite, Calendly, Trello, Zoom, etc.), **NUNCA dejar solo el texto del nombre en una línea plana**. Meter el LOGO real visualmente.

**Dónde buscar logos (orden de prioridad):**
1. `C:\Users\carlo\.claude\skills\carruseles-ia\assets\logos\` — logos curados de Carlos (Claude, ChatGPT, Gemini, Chrome, vLex, CENDOJ, Derecho Virtual)
2. `C:\Users\carlo\.claude\skills\ppt-master\templates\icons\simple-icons\` — cientos de logos SVG de marcas (anthropic, openai, google, googlegemini, googlechrome, etc.)
3. `C:\Users\carlo\.claude\skills\miniaturas-youtube-ia-abogados\assets\logos\` — logos adicionales

**Si falta un logo**: descargarlo de la web oficial y guardarlo en `carruseles-ia/assets/logos/<marca>.png` para futuro uso. Notificar a Carlos del nuevo asset añadido.

**Cómo meterlos en slides:**
- **Fila horizontal**: misma altura uniforme (0.7-1.0" según slide), espacio igualado entre ellos.
- **Mantener proporciones reales** (NUNCA estirar deformando).
- **Sobre fondo neutro** (blanco card o azul polvo) que no choque con el color del logo.
- Si la lista es larga (>4): mostrar los 3-4 más relevantes + texto "+ cualquier otra" o "+15 más".
- **Si el logo tiene múltiples colores**: respetar el color original (no monocromar a la fuerza).

**Ejemplo de aplicación correcta:**
- ❌ Mal: `"ChatGPT · Gemini · Claude · cualquier otra"` (texto plano)
- ✅ Bien: [logo ChatGPT 0.8"] [logo Gemini 0.8"] [logo Claude 0.8"] + texto pequeño "+ cualquier otra"

### Layouts variados pero coherentes
- En presentaciones de 5+ slides: **mínimo 3 layouts distintos** rotando según función (portada, contenido, comparativa, datos, cita, cierre).
- Cada layout debe respetar la misma paleta y tipografías — solo cambia la composición.

### Verificación visual antes de entregar
- Abrir el PPTX en preview o leer las imágenes resultado antes de entregar.
- Si alguna slide parece "rota" (parches, solapamientos, elementos descontextualizados), arreglar y regenerar ANTES de entregar a Carlos.

---

## REGLA ANTI-REGENERACIÓN INNECESARIA — CRÍTICA

Antes de llamar a `generate` con la presentación entera, **evaluar el alcance del cambio**:

| Tipo de cambio | Acción correcta | Coste |
|---|---|---|
| **1-3 palabras / mayúsculas / tildes / errata** | **Decirle a Carlos: "abre el editor Gamma y cambia X en slide N"** | 0 créditos |
| **Cambiar el copy de 1-3 slides** sin tocar imágenes | `generate_from_template` con prompt "en slide N cambia X por Y" | ~30-100 créditos |
| **Reordenar slides / añadir 1-3 slides nuevas** | `generate_from_template` con prompt de directiva | ~50-200 créditos |
| **Reescritura del 50%+ del copy o cambio total de tema** | `generate` de cero | 500-1000+ créditos |
| **Cambio solo de tema/theme** | Editor Gamma manual (1 click) | 0 créditos |
| **Cambio solo de UNA imagen IA específica** | Editor Gamma → regenerar imagen ahí | 0 créditos extra a la API |

**Antes de generar, siempre preguntarse:** "¿Esto se puede arreglar en 5 segundos en el editor manual de Gamma?" → Si sí, **NO regenerar**. Solo decirle a Carlos cómo hacerlo.

**Ejemplo del fallo cometido 2026-05-10:** Carlos pidió cambiar "abogados" por "Abogados" en 2 slides. Regeneré las 23 slides (919 créditos quemados). Lo correcto era: "Abre slide 20 y 21 en el editor de Gamma y cambia la 'a' por 'A' en 'IA para abogados'". 5 segundos, 0 créditos.

**Confirmación obligatoria** antes de regenerar de cero: si el cambio parece menor, decir a Carlos algo tipo: *"Esto es un cambio pequeño. Te recomiendo editarlo en el editor Gamma directo (5 s, 0 créditos). Si prefieres que regenere de cero, son ~X créditos. ¿Cuál?"*
