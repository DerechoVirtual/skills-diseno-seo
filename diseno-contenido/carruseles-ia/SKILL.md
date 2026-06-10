---
name: carruseles-ia
description: >-
  Genera carruseles de Instagram sobre IA (ChatGPT, Claude, Gemini, herramientas IA, noticias del sector, casos de uso jurídicos con IA) para la cuenta @IAParaAbogados de Carlos Rivero. REGLA CARDINAL — esta skill NUNCA genera el carrusel sin antes haber recibido los recursos visuales reales (logos oficiales, capturas de UI, screenshots de tweets/noticias). Para posts de IA inventar logos o reconstruir interfaces queda falso y destruye credibilidad. Activar SIEMPRE que Carlos pida un carrusel/post de Instagram relacionado con IA, ChatGPT, Claude, Gemini, herramientas IA, noticias IA, comparativas de modelos, o casos de uso de IA aplicada a abogacía — incluso si no menciona explícitamente la palabra "carrusel". Triggers - "carrusel IA", "post IG IA", "carrusel ChatGPT", "comparativa Claude vs ChatGPT", "post sobre el lanzamiento de X", "carrusel de cómo usar X para abogados", "post de actualidad IA". Estilo navy gradients pesados, cuenta destino @IAParaAbogados.
---

# Carruseles IA — IA Para Abogados

Esta skill produce carruseles de Instagram con identidad visual fuerte y, sobre todo, con **assets reales**. Para posts de IA, los logos y capturas tienen que ser los oficiales: si los inventamos, el post pierde credibilidad al instante.

## Reglas cardinales

### Regla 1 — Bloqueo por recursos
**No generes ninguna imagen del carrusel hasta tener todos los recursos visuales que el guion requiere.** Si falta uno, lo pides. Si Carlos confirma que no hay forma de conseguirlo, ofreces alternativa explícita (cambiar slide, sustituir por mockup neutro) y reconfirmas antes de seguir.

### Regla 2 — gpt-image-2 hace TODO. Pillow JAMÁS.
**Esta es la regla más importante de la skill (validada por Carlos 2026-05-05 tras una iteración fallida).**

Cada slide es **UNA SOLA llamada a gpt-image-2 vía /v1/responses con tool image_generation**, pasando como referencias (input_image / file_id) las imágenes reales necesarias (foto de Carlos, logos, capturas) y un **prompt extenso y cinematográfico** que describe:

- la escena completa (qué pasa, qué hace Carlos, qué acción concreta — ej. "buscando en el ordenador con cara de frustración"),
- el estilo (fotorrealismo editorial premium, navy gradients, iluminación, profundidad),
- la integración (Carlos sin fondo recortado e integrado en la escena con luz coherente; logos flotantes con glow y sombra; capturas como mockup en monitor con marco fino integrado),
- **el texto literal exacto que debe aparecer renderizado en la imagen** (entre comillas dobles dentro del prompt).

**Pillow JAMÁS toca la imagen.** Ni para componer texto, ni para pegar logos, ni para resize. El PNG que devuelve gpt-image-2 se guarda directo a disco con `out.write_bytes(base64.b64decode(b64))`. Por eso usamos `GEN_SIZE = "1088x1088"` (múltiplo de 16, casi 1080×1080 nativo) — para no necesitar resize.

**Por qué esta regla:** componer con Pillow encima de un fondo gpt-image-2 produce un resultado plano y "copia-pega" — los logos quedan sin sombras coherentes, Carlos no se integra con la luz de la escena, los textos se ven sobreimpuestos. gpt-image-2 con prompt extenso + referencias produce escenas integradas a nivel de anuncio premium.

**Trade-off aceptado:** gpt-image-2 a veces escribe el texto con erratas o caracteres raros si la frase es muy larga. Carlos prefiere ese riesgo iterativo (regenerar slide 1 vez) antes que un resultado plano y artificial.

**Estructura del prompt** (cada slide, ~1500–2000 chars):
1. Tipo de escena ("Escena cinematográfica fotorrealista para Instagram, formato cuadrado…")
2. Setting (despacho, fondo navy, iluminación, partículas)
3. Carlos: dónde aparece, qué acción concreta, qué expresión, recortado del fondo original e integrado con luz coherente — referenciando la imagen adjunta
4. Logos / capturas: dónde aparecen, cómo (flotantes con glow / mockup en monitor / banner), referenciando las imágenes adjuntas
5. Texto literal: entre comillas dobles, palabras clave en color dorado #E8B85E
6. Bloque ESTILO compartido (paleta, tipografía, calidad, prohibiciones)

## Flujo

### 1 · Briefing

Pregunta a Carlos con `AskUserQuestion` (en una sola tanda, máximo 4 preguntas):

- **Tema/ángulo del carrusel** — ¿de qué va exactamente? Si Carlos ya lo dio en el mensaje, no preguntes.
- **Tipo de post** — comparativa de herramientas / noticia o actualidad / caso de uso jurídico. Determina qué recursos pedirás.
- **Número de slides** — 5, 7, 8 o **10 MAX** (límite duro IG Graph API). Recomendado 8-10 con slides densos (varios sub-bloques por slide).
- **Tono** — didáctico-serio / provocador-clickbait / urgente-noticia.

Si todo eso ya viene claro en el mensaje original, sáltate la pregunta y confirma con una frase corta.

### 2 · Guion en texto plano

Antes de pedir nada, redacta el guion completo del carrusel en texto: titular de cada slide + copy de cada uno + CTA final. **Sin imágenes todavía.** Muéstralo a Carlos para que lo apruebe o ajuste. Mejor iterar el copy aquí que tener que regenerar imágenes después.

**REGLA CARDINAL DE COPY — NO RESUMIR EL TEXTO DE CARLOS.**
Si Carlos te da un texto, frase por frase es el guion. Cada frase entra **literal** en el slide que le toca. **No condenses, no parafrasees, no acortes "para que quede más limpio".** Carlos quiere que el lector lea su texto entero, no un resumen tuyo. Solo ajustes de puntuación menor o reformulación leve si la frase rompe la lectura visual.

**⚠️ LÍMITE DURO — MÁXIMO 10 SLIDES POR CARRUSEL** (validado 2026-05-19, hard limit de Instagram Graph API).

Instagram nativo permite 20 manualmente, **pero la Graph API (Metricool, Buffer, todas las herramientas terceras) descarta silenciosamente los slides 11+ al publicar**. Si el carrusel necesita más texto, hay que **densificar cada slide**, no añadir más.

**Implicaciones cardinales**:
- Antes recomendábamos 10-15 slides. **Ya no**: ahora **8-10 slides**, ningún más.
- Cada slide DEBE llevar MÁS información que antes para compensar (varios bloques, pizarras, listas) — ver patrón pizarra de los carruseles de DV.
- **Slide 10 SIEMPRE = CTA** (porque es el último que verá el usuario; si lo pones en slide 11, lo pierdes).
- Si el guion exige más de 10 contenidos importantes → **dividir en 2 carruseles** (parte 1 + parte 2 secuenciales).

Reglas de estructura ajustadas al límite de 10:
- **Slide 1 (portada):** titular literal del tema. Sin diálogo, sin keyword. Hasta 10-12 palabras.
- **Slides 2-9 (contenido):** texto literal de Carlos, **densificado** — varios sub-bloques por slide si hace falta, en lugar de un solo párrafo corto.
- **Slide visual de prueba:** cuando Carlos diga "metemos ej de escrito / captura / pantallazo", reservar un slide específico para ese visual con poco o ningún texto encima.
- **Slide 10 (CTA):** keyword en bloque dorado gigante + flecha a comentarios. **Nunca después del 10**.

### 3 · Lista de recursos

Una vez el guion está aprobado, **lee `references/checklist-recursos.md`** y genera la lista exacta de recursos que necesitas, slide por slide. Ejemplo:

> Para este carrusel necesito que me pegues en el chat:
> - Slide 2: logo oficial Claude (sunburst naranja, PNG)
> - Slide 2: logo oficial ChatGPT (PNG)
> - Slide 2: logo oficial Gemini (PNG)
> - Slide 3: captura de la UI de ChatGPT mostrando un análisis de contrato
> - Slide 4: screenshot del tweet de Sam Altman del 3 de mayo de 2026 sobre GPT-5
> - Slide 5: logo de Westlaw / vLex (lo que uses como ejemplo)

Sé **específico**: "logo Claude" no basta — di "sunburst naranja, fondo transparente, alta resolución". Si Carlos pega algo de baja calidad (<800px) o con marca de agua, pídelo de nuevo.

### 4 · Recepción de assets

Carlos pegará las imágenes directamente en el chat. A medida que llegan:
- Guárdalas en `C:\Users\carlo\.claude\skills\carruseles-ia\assets\inbox\<fecha>-<tema>\` con nombres descriptivos (`logo-claude.png`, `tweet-altman.png`).
- Marca cada recurso de la lista como recibido.
- Si falta alguno, recordáselo en una sola línea: "Me falta el logo de Gemini y la captura del tweet."

**No avances al paso 5 hasta que la lista esté 100% completa o Carlos haya autorizado expresamente sustituciones.**

### 5 · Generación

Lee `references/estilo-visual.md` para los prompts base de gpt-image-2 y la paleta exacta. Composición:

- **Modelo:** gpt-image-2 (default global de Carlos), `quality=medium` siempre. NUNCA `high` salvo que Carlos lo pida textualmente.
- **Tamaño:** 1080x1080 (cuadrado) o 1152x1440 (4:5 vertical, mayor alcance). Default 4:5 salvo que Carlos diga otra cosa. NUNCA reescalar — generar nativo.
- **Composición:** los logos/capturas reales son los protagonistas. gpt-image-2 genera el fondo, los headers tipográficos y la atmósfera; los assets reales se componen encima en post-proceso (Pillow) o se referencian dentro del prompt si gpt-image-2 los puede integrar directamente con `images` array.
- **Throttling:** máx 4 workers paralelos, prompts <2000 chars, backoff exponencial ante 429. Generar slides en serie de 4 si son más.
- **Si necesitas alpha/transparencia:** gpt-image-2 NO la soporta. Usa gpt-image-1 para esos elementos sueltos o trabaja con fondos planos.

### 6 · Entrega y siguiente paso

Cuando estén los slides:
- Guarda en `C:\Users\carlo\.claude\skills\carruseles-ia\outputs\<fecha>-<tema>\slide-01.png` ... `slide-NN.png`.
- Devuelve a Carlos los enlaces `computer://` de la carpeta y los archivos.
- **Pregunta acto seguido:** "¿Lo mando a los grupos de WhatsApp de IA?" (skill `grupos-ia` ya existe, 4 grupos canónicos, excluye Nivel Profesional). Sin emojis, frase directa.

## Estilo visual

Lee `references/estilo-visual.md` para el detalle. En resumen:

- **Default:** fondo navy oscuro #0A1628 con gradients trabajados (mín 3 capas: gradiente radial + vignette + textura/partículas finas). Mismo lenguaje que ads de IA Para Abogados.
- **Variante azul vivo:** para noticias/anuncios urgentes, fondo azul eléctrico #1E40AF + gradients. Da sensación de "novedad / alerta". Carlos pidió esta variante explícitamente.
- **Tipografía:** sans-serif bold mayúsculas para titulares (estilo Inter Black, Montserrat Black o equivalente). Cuerpo en peso medium.
- **Si aparece Carlos en algún slide:** usa la foto real de los assets de la skill `miniaturas-youtube-ia-abogados`, NO generes a Carlos con IA.

## Regla de conectores narrativos — OBLIGATORIA

Cada slide del 2 al penúltimo (CTA) DEBE conectar narrativamente con el siguiente. **JAMÁS** dejar saltos abruptos entre ideas.

**Cada slide acaba con un puente al siguiente** o **abre con bisagra del anterior**. Patrones validados (usados en `ejemplo-estilo-narrativo`):

- Pregunta retórica al final que el siguiente responde: *"¿Y entonces por qué se nota?"* / *"¿Cómo se aprende todo esto?"*
- Cierre transitorio en bloque dorado: *"Pues bien, hoy te voy a explicar cómo evitarlo."* / *"Te explico el método paso a paso."*
- Bisagra de entrada: *"Y ojo, que no te engañe..."* / *"Ahora bien..."* / *"La realidad es que..."* / *"Por eso..."*
- Conector de causa: *"Porque te puedo asegurar que..."*
- Numeración de pasos visible: badge dorado **"PASO 1"**, **"PASO 2"**... cuando el carrusel tiene un método paso a paso.

Cuando el guion tiene un **método paso a paso** (ej. "primero haces X, luego Y, después Z"), aplicar **etiqueta de PASO** en cada slide del método para que el lector sepa dónde está. NO mezclar "PASO 1" en un solo slide y dejar el resto sin numerar — o todos llevan paso o ninguno.

**Bandera roja:** si lees el carrusel slide a slide y entre dos consecutivos hay un "pero" abrupto sin transición, FALTA bisagra. Cazado por Carlos 2026-05-09 entre slides 3-4 del post estilo-narrativo.

## 5 reglas de oro (validadas 2026-05-05/06 — JAMÁS romper)

1. **Humano = Carlos Rivero, siempre.** Si una imagen tiene persona, debe ser Carlos según la foto de referencia. NUNCA un hombre genérico ni parecido. Si el slide no incluye a Carlos en su descripción, escribir literal "SIN PERSONAS HUMANAS en la imagen" en el prompt.
2. **Apellido: Rivero, NO Ramírez.** Si aparece su apellido, siempre Rivero.
3. **Ambiente despacho de abogados español al fondo** en TODAS las imágenes: estanterías con libros jurídicos en cuero, balanza de la justicia, archivos legales, lámpara cálida — siempre difuminado en bokeh, nunca protagonista.
4. **TODO el texto renderizado en español.** Prohibido traducir al inglés. Reforzar en cada prompt.
5. **Carlos aparece en al menos el 30% de los slides** del carrusel (mínimo absoluto). En carruseles narrativos en primera persona ("yo", "nosotros", "a mí me pasaba") subir a 60-100% — Carlos en casi todos los slides. Validado 2026-05-06: post "estafa IAs abogados" v1 falló por tener Carlos solo en 2 de 15; v2 lo metió en 13 de 15.

Estas 5 reglas están integradas en el bloque `ESTILO` compartido del script `generate_*.py` y se aplican automáticamente a cada llamada gpt-image-2.

## Assets permanentes — NO los pidas a Carlos

Estos archivos viven en `assets/` y están disponibles SIEMPRE. Cuando un post mencione cualquiera de estos elementos, **úsalos directamente sin pedirlos**:

```
assets/logos/
├── claude.png            ← sunburst naranja + wordmark
├── chatgpt.png           ← logo monocromo
├── chrome.png            ← esfera multicolor
├── vlex.png              ← texto azul "vlex"
├── cendoj.png            ← banner CENDOJ + Consejo General Poder Judicial
└── derecho_virtual.png   ← columna jónica dorada

assets/carlos/
└── carlos_traje_azul.jpg ← retrato hi-res traje navy, brazos cruzados, fondo neutro
```

Solo pide assets nuevos: capturas específicas del post, screenshots de tweets, o logos de herramientas que no estén en la lista (Perplexity, Mistral, Gemini, etc.). Cuando aparezca una herramienta nueva, añádela a `assets/logos/` para tenerla disponible la próxima vez.

## Ejemplos canónicos validados

**Antes de generar un nuevo carrusel, lee al menos uno de estos dos ejemplos:**

1. **`references/ejemplo-jurisprudencia/`** — primer post validado (11 slides). Tema: "Cómo evitar que la IA se invente jurisprudencia" (Claude in Chrome + vLex).
2. **`references/ejemplo-skills-demandas/`** — segundo post validado (16 slides, narrativa en 4 actos con antes/después). Tema: "Cómo redactar demandas perfectas de 34 páginas con skills". **Este post fijó las 4 reglas de oro de la skill.**

Cada uno trae los slides finales + script con los prompts + README con tabla de refs y patrón narrativo. Son la fuente de verdad de cómo construir prompts para esta skill.

## Errores históricos — lectura obligatoria

**Antes de generar, lee `references/errores-no-repetir.md`.** Documenta las 9 cagadas de la primera iteración (Pillow encima del fondo, modelo orquestador innecesario, copy resumido, portada con Carlos cortado, etc.). Cada error tiene síntoma + solución + bandera roja. No los repitas.

## Estructura de la skill

```
carruseles-ia/
├── SKILL.md                          (este archivo)
├── references/
│   ├── checklist-recursos.md         (qué pedir según tipo de post)
│   ├── estilo-visual.md              (paletas, prompts base)
│   ├── errores-no-repetir.md         (cagadas de la 1ª iteración — leer antes de generar)
│   └── ejemplo-jurisprudencia/       (post validado completo + slides + script)
│       ├── README.md
│       ├── generate_slide.py
│       └── slides/slide-01.png ... slide-11.png
├── scripts/
│   └── generate_slide.py             (generador parametrizado por slide-id)
├── assets/
│   ├── carlos/                       (foto retrato Carlos — permanente)
│   ├── logos/                        (logos oficiales — permanentes)
│   └── inbox/<fecha-tema>/           (capturas específicas de cada post)
└── outputs/<fecha-tema>/             (slides finales)
```

## Errores típicos a evitar

- **Generar antes de tener los assets** → el carrusel queda con logos inventados, basura.
- **Reescalar** → pierde nitidez. Generar nativo en el tamaño objetivo.
- **Quality=high por defecto** → coste y rate-limit. Solo si Carlos lo pide.
- **Keyword en portada** → mata el clickbait. Va en el último slide.
- **Diálogo/bocadillo en portada** → idem, slide 1 es solo titular gigante.
- **Asumir que un asset es suficiente** → pide alta resolución, sin marca de agua. Si dudas, pide otra versión.
