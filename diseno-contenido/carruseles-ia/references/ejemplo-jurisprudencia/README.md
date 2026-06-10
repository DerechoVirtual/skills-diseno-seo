# Ejemplo canónico — "Cómo evitar que la IA se invente jurisprudencia"

**Validado por Carlos el 2026-05-05.** Este es el patrón ganador para carruseles IA. Cuando dudes sobre cómo estructurar un nuevo carrusel, **mira este ejemplo primero**.

## Archivos

- `slides/slide-01.png` ... `slides/slide-11.png` — los 11 slides generados, formato 1024×1024
- `generate_slide.py` — script completo con los 11 prompts usados (snapshot del estado validado)

## Resumen del post

- **Tema:** ChatGPT inventa jurisprudencia → solución: Claude + Claude in Chrome + vLex
- **Cuenta destino:** Derecho Virtual (firma `@derechovirtual1`)
- **CTA:** clase gratis 12 mayo 19:00, keyword `CONFERENCIA`
- **Slides:** 11 (1 portada + 9 contenido + 1 CTA fusionado)
- **Tipo de post:** caso de uso jurídico + comparativa + CTA evento

## Estructura de cada slide

| # | Texto literal | Refs adjuntas a gpt-image-2 |
|---|---|---|
| 1 | Portada "CÓMO EVITAR / QUE LA IA / SE INVENTE / JURISPRUDENCIA" + badge "ALERTA IA" + @derechovirtual1 | (ninguna) |
| 2 | Tag "ESTO ES LO QUE TE DEVUELVE CHATGPT" + 3 marcas rojas "INVENTADA" sobre las STS | captura escrito ChatGPT, logo ChatGPT |
| 3 | "Si le pides a ChatGPT que te busque jurisprudencia, lo más normal es que lo haga MAL porque no tiene acceso en tiempo real al CENDOJ." | logo ChatGPT, logo CENDOJ |
| 4 | "El resultado es que ChatGPT alucina, a ti te devuelve algo inventado y te hace perder el tiempo." + Carlos frustrado | foto Carlos, logo ChatGPT |
| 5 | "En su lugar, nosotros usaremos Claude." + Carlos presentando | foto Carlos, logo Claude |
| 6 | "Claude tiene una función que son los conectores." + Carlos señalando captura menú | foto Carlos, captura menú Conectores |
| 7 | "Uno de ellos es Claude in Chrome." | logo Claude, logo Chrome, badge Claude in Chrome |
| 8 | "Claude in Chrome te permite conectarte a través de tu navegador a bases de datos." | logo Chrome, logo vLex, logo CENDOJ |
| 9 | "Por ejemplo, yo tengo conectada mi cuenta de Claude con vLex…" + Carlos señalándose | foto Carlos, logo Claude, logo vLex |
| 10 | "De esta forma, cada vez que prompteo «Oye Claude, prepárame una demanda…», Claude revisa y verifica…" + Carlos prompteando + dos pantallas con capturas reales | foto Carlos, captura Claude.ai prompt, captura Claude+vLex |
| 11 | CTA fusionado: "Si quieres aprender" / "12 DE MAYO" / "19:00 · GRATIS" / "Comenta CONFERENCIA" + Carlos invitando | foto Carlos, logo Derecho Virtual |

## Patrón de prompt validado

Cada prompt sigue esta estructura (~1500-2000 chars):

1. **Setup escena** — "Escena cinematográfica fotorrealista para Instagram cuadrado…"
2. **Setting** — fondo, iluminación, atmósfera, decoración
3. **Carlos** (cuando aparece) — "primera imagen adjunta — mismo hombre traje navy, cara IDÉNTICA a la referencia, RECORTADO del fondo e integrado en nueva escena con luz coherente. Carlos hace [gesto/acción concreta]."
4. **Logos / capturas** — "logo X (segunda imagen adjunta) integrado [posición] con [glow/sombra]" / "pantalla mockup mostrando EXACTAMENTE el contenido de la imagen adjunta — debe verse nítido idéntico a la referencia"
5. **Texto literal** — "tipografía sans-serif Black blanca centrada, texto literal exacto: 'FRASE LITERAL DE CARLOS'. Palabra X destacada en dorado #E8B85E."
6. **Bloque ESTILO compartido** — fotorrealismo Forbes, paleta navy, lente 50mm, prohibiciones.

## Tiempo y coste

- 11 slides en ~5 min total (3 bloques de 4 en paralelo, ~75-130s cada bloque)
- Modelo: gpt-image-2, quality=medium, size=1024x1024
- Endpoint: `/v1/images/edits` (con refs) o `/v1/images/generations` (sin refs)
