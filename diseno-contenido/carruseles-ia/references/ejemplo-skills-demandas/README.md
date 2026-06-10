# Ejemplo canónico — "Skills para redactar demandas perfectas"

**Validado por Carlos el 2026-05-05** (2ª iteración tras pulir las 4 reglas de oro). Junto con `ejemplo-jurisprudencia/`, este es uno de los dos patrones ganadores. Mira ambos antes de generar un nuevo carrusel.

## Archivos

- `slides/slide-01.png` ... `slides/slide-16.png` — los 16 slides finales (1024×1024)
- `generate_skills.py` — snapshot del script con los 16 prompts validados (incluye el bloque ESTILO con las 4 reglas de oro)

## Resumen del post

- **Tema:** cómo crear skills en Claude para redactar demandas perfectas (ej. divorcio) — antes/después de usar la skill
- **Cuenta destino:** Derecho Virtual / IA Para Abogados (firma `@derechovirtual1`)
- **CTA:** clase gratis 12 mayo 19:00, keyword `CONFERENCIA`
- **Slides:** 16 (1 portada + 14 contenido en 4 actos + 1 CTA)
- **Tipo de post:** caso de uso de IA aplicada a abogacía + tutorial paso a paso + antes/después + CTA evento

## Las 4 reglas de oro (validadas en este post)

Tras la 1ª pasada, Carlos cazó 4 errores que dieron lugar a las reglas blindadas en la skill:

1. **Humano = Carlos Rivero, siempre** (slide 7 inicial generó un hombre genérico — nunca más).
2. **Apellido: Rivero**, nunca Ramírez.
3. **Ambiente despacho de abogados español al fondo** en TODAS las imágenes (libros jurídicos en cuero, balanza, archivos, lámpara cálida — bokeh suave, jamás protagonistas).
4. **Texto siempre en español** — prohibido cualquier inglés renderizado.

Estas 4 reglas viven en el bloque `ESTILO` del script (líneas ~70-95 de `generate_skills.py`) y se aplican automáticamente a cada llamada gpt-image-2.

## Estructura narrativa del post — 4 actos

### Acto 1 — El problema (1-5)
1. Portada "Demandas perfectas de 34 páginas con IA"
2. Escépticos paleolíticos
3. "A mí me pasaba" — Carlos pensativo
4. Carlos prompteando a ChatGPT
5. Demanda con sentencias inventadas

### Acto 2 — La revelación (6-9)
6. Noviembre llegaron las skills
7. ¿Qué es una skill? (definición)
8. Manual + IA = skill (analogía)
9. NO en ChatGPT, SÍ en Claude (comparativa)

### Acto 3 — Tutorial paso a paso (10-14)
10. La clave: crear buenas skills (Carlos señalando)
11. Crea cuenta Claude + prompt skill-creator
12. Dale contexto con tus demandas (Carlos arrastrando PDFs)
13. Resultado: skill super-desarrollada
14. Activarla: nueva conversación

### Acto 4 — Prueba + CTA (15-16)
15. **Antes/después** (split comparativo: ChatGPT corta vs Claude+skill larga)
16. CTA: 12 mayo, comenta CONFERENCIA

## Tabla de refs por slide

| # | Refs adjuntas |
|---|---|
| 1 | (ninguna — solo tipografía) |
| 2 | (ninguna — escena conceptual paleolítico vs IA) |
| 3 | foto Carlos |
| 4 | foto Carlos, captura ChatGPT con prompt divorcio, logo ChatGPT |
| 5 | captura escrito ChatGPT, logo ChatGPT |
| 6 | logo Claude |
| 7 | logo Claude (+ refuerzo "SIN PERSONAS" en el prompt) |
| 8 | logo Claude |
| 9 | logo ChatGPT, logo Claude |
| 10 | foto Carlos, logo Claude |
| 11 | captura Claude skill-creator, logo Claude |
| 12 | foto Carlos, logo Claude |
| 13 | captura skill creada en Claude |
| 14 | captura Claude prompt demanda, logo Claude |
| 15 | captura ChatGPT (antes), captura Word demanda larga (después) |
| 16 | foto Carlos, logo Derecho Virtual |

## Bisagras narrativas que funcionaron

Cada slide del 2 al 14 abre con un conector que enlaza con el anterior:
- "Y es que…" (2)
- "Y la verdad es que…" (3)
- "¿El resultado?" (5)
- "Hasta que en noviembre…" (6)
- "Pero seguro que te preguntas…" (7)
- "Dicho de otra forma…" (8)
- "Ahora bien…" (9)
- "Por eso, la clave…" (10)
- "Te explico cómo…" (11)
- "Y aquí está el truco…" (12)
- "El resultado…" (13)
- "¿Y para activarla?" (14)

## Tiempo de generación

- 16 slides en ~5-6 minutos totales (4 bloques de 4 en paralelo)
- Modelo: gpt-image-2, quality=medium, size=1024x1024
- Endpoint: `/v1/images/edits` (con refs) o `/v1/images/generations` (sin refs)
- 1 reintento por error 502 puntual de OpenAI (slide 2 en la 1ª pasada)
