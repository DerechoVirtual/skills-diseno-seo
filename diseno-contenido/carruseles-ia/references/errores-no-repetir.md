# Errores cometidos en la primera iteración (2026-05-05) — JAMÁS REPETIR

Documenta cada cagada para que el próximo carrusel salga a la primera. Lectura obligatoria antes de generar nada.

---

## 1. Pillow JAMÁS toca la imagen

**Error:** Compuse el carrusel en dos pasos: gpt-image-2 generaba el FONDO limpio, y Pillow pegaba encima logos, foto de Carlos y texto literal.

**Síntoma:** Resultado plano y "copia-pega". Logos sin sombras coherentes. Carlos no se integra con la luz de la escena. Textos sobreimpuestos sin atmósfera. Carlos lo describió textual: *"horrible peor imposible"*, *"siempre logos sin fondo"*, *"copia y pega"*.

**Solución:** **gpt-image-2 hace TODO en UNA sola llamada.** Pasamos como referencias (image[]) la foto de Carlos, los logos y las capturas. El prompt describe la escena cinematográfica + qué hacer con cada referencia + el texto literal exacto entre comillas. Pillow no se importa siquiera en el script.

**Bandera roja:** Si te ves escribiendo `from PIL import …` en el script de generación, PARA. Estás cometiendo el mismo error.

---

## 2. gpt-image-2 va en `/v1/images/generations` o `/v1/images/edits`. NUNCA en `/v1/responses`.

**Error:** Intenté llamar `/v1/responses` con `model: "gpt-image-2"` y `tools: [image_generation]`. La API devolvió 404 `model_not_found`.

**Síntoma:** error HTTP 400 inmediato.

**Solución correcta:**
- **Sin referencias** → `POST /v1/images/generations` con JSON `{model: "gpt-image-2", prompt, size, quality, n}`.
- **Con referencias** → `POST /v1/images/edits` con multipart form: `model=gpt-image-2`, `prompt`, `size`, `quality`, `n=1`, y una entrada `image[]` por cada referencia (sí, con `[]` literal en el nombre del campo).

**`/v1/responses` con tool `image_generation` SÍ existe**, pero requiere un modelo orquestador (gpt-4.1, gpt-5…) que llama internamente a gpt-image-2. **No lo uses para esta skill** — añade latencia y coste innecesarios. Carlos lo cazó al instante: *"para que ibas a usar gpt 4 no tiene sentido solo gpt-image-2"*.

---

## 3. Tamaño 1024×1024, no 1080×1080

**Error:** Intenté generar a 1088×1088 para acercarme a 1080.

**Síntoma:** funciona pero innecesario, y abre la puerta a "necesitar resize" → tentación de usar Pillow.

**Solución:** **1024×1024 nativo de gpt-image-2.** Instagram lo escala a 1080 automáticamente al subirlo. Diferencia visual nula. Cero post-proceso.

---

## 4. Slide 1 con Carlos cortado y palabra partida

**Error inicial slide 1:** Foto de Carlos forzada a la izquierda con crop horrible (cuello cortado, traje a medias). Titular "JURISPRU-DENCIA" partido con guion porque el ancho no le cabía.

**Solución:** **portada sin Carlos** (Carlos lo dijo expresamente: *"mejor que ni aparezca yo en la portada pero que sea super llamativa"*). Solo tipografía gigante + decoración (papel rasgado, partículas, halo rojo "ALERTA IA"). Y el texto en líneas que respeten la palabra completa, jamás partir con guion.

---

## 5. Copy literal de Carlos. NUNCA resumir.

**Error:** Recorté frases del texto original ("a ti te devuelve" → "te devuelve") pensando que quedaba más limpio. Pasé de 12 frases a 7 slides condensados.

**Síntoma:** Carlos: *"te comiste mucho texto"*, *"falta muchisimo texto del original que te envie"*, *"siempre copias mi texto"*.

**Solución:** Cada frase natural del texto de Carlos = un slide. Mínimo 8 slides, recomendado 10-15. Si una frase es larga, divídela en dos slides — nunca la recortes. Las palabras clave se destacan en dorado #E8B85E DENTRO del texto literal, no se sustituyen por bullets.

Ya está como memoria global: `feedback_carruseles_ia_copy_literal_y_extender.md`.

---

## 6. Assets en disco desde el principio

**Error:** Acepté capturas y logos pegados en el chat sin guardarlos. Cuando llegó la hora de pasarlos a gpt-image-2, no estaban en disco.

**Solución:** En cuanto Carlos pega un asset, créale una ruta canónica en `assets/inbox/<fecha-tema>/NN_descripcion.png`. Los logos y la foto de Carlos van además a `assets/logos/` y `assets/carlos/` (permanentes, ver §7).

---

## 7. Logos y foto de Carlos están en `assets/` permanente — NO los pidas

**Error:** Le pedí a Carlos "pégame el logo oficial de Claude" / ChatGPT / Chrome / vLex / CENDOJ / Derecho Virtual. Pérdida de tiempo: ya los tenía pegados de un post anterior y el chat los había cazado en la carpeta inbox.

**Solución:** Estos archivos VIVEN en disco permanentemente:

```
assets/logos/
├── claude.png            ← sunburst naranja + wordmark Claude
├── chatgpt.png           ← logo monocromo ChatGPT
├── chrome.png            ← esfera multicolor Chrome
├── vlex.png              ← texto azul vLex
├── cendoj.png            ← banner CENDOJ + Consejo General Poder Judicial
└── derecho_virtual.png   ← columna jónica dorada Derecho Virtual

assets/carlos/
└── carlos_traje_azul.jpg ← retrato hi-res traje navy, brazos cruzados
```

**Cuando un post mencione cualquiera de esos elementos, ya los tienes — no los pidas a Carlos.** Solo pide assets nuevos: capturas específicas del post, screenshots de tweets, logos de herramientas que no estén en la lista.

Si en el futuro aparece una herramienta nueva (ej. Perplexity, Mistral, Gemini), añádela a `assets/logos/` para que esté disponible la próxima vez.

---

## 8. Subagentes para paralelizar — bloques de 4

**Lo que funcionó bien:** lanzar la generación en bloques de 4 slides en paralelo con `&` y `wait` en bash. Cada bloque tarda ~75-130s. 11 slides en ~5 minutos totales.

**Patrón:**
```bash
for ID in 2 3 4 5; do (python scripts/generate_slide.py --slide-id $ID > /tmp/s$ID.log 2>&1 && echo "[done $ID]") & done; wait
```

Repetir para 6-9 y luego 10-11. Cuando termina cada bloque, abrir Explorer en `outputs/` para que Carlos vea el progreso.

---

## 9. Pedir permisos / preguntar entre pasos

**Error sutil:** En varios momentos paré para preguntar "¿procedo?" o "¿luz verde?". Carlos lo tiene escrito como memoria global (`feedback_no_pedir_permisos.md`): **modo omitir permisos por defecto**.

**Solución:** Después de validar un patrón (ej. portada aprobada), seguir adelante sin pedir confirmación. Solo confirmar acciones destructivas o irreversibles (publicar a redes, borrar archivos del usuario, gastar dinero significativo).

---

## Checklist rápido antes de generar

- [ ] ¿Tengo el texto literal completo de Carlos sin recortar?
- [ ] ¿He distribuido cada frase en su propio slide? (≥8 slides totales)
- [ ] ¿Los assets están en disco en `assets/inbox/<sesion>/` o ya en `assets/logos/` permanente?
- [ ] ¿El script usa `/v1/images/edits` con multipart `image[]` (con refs) o `/v1/images/generations` (sin refs)?
- [ ] ¿GEN_SIZE = 1024x1024? ¿QUALITY = medium?
- [ ] ¿El script NO importa Pillow para nada?
- [ ] ¿Cada prompt tiene 1500-2000 chars con escena + acción Carlos + integración refs + texto literal entre comillas + bloque ESTILO?
- [ ] ¿La portada NO lleva Carlos? (a menos que Carlos pida lo contrario en este post concreto)
- [ ] ¿Voy a lanzar en bloques de 4 en paralelo?
