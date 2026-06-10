# Ejemplo canónico — "La mayoría de IAs para abogados son una estafa"

**Validado por Carlos el 2026-05-06** (3ª iteración tras pulir la regla de "Carlos en el 30%, no en todos"). Tercer post de referencia, junto con `ejemplo-jurisprudencia/` y `ejemplo-skills-demandas/`.

## Archivos

- `slides/slide-01.png` ... `slides/slide-15.png` — los 15 slides finales (1024×1024)
- `generate_estafa.py` — snapshot del script V3 con los 15 prompts validados

## Resumen del post

- **Tema:** denuncia de las IAs legales que reempaquetan ChatGPT/Gemini con interfaz bonita y lo cobran 10x más caro
- **Cuenta destino:** Derecho Virtual / IA Para Abogados
- **CTA:** clase gratis 12 mayo 19:00, keyword `CONFERENCIA`
- **Slides:** 15 (3 acto 1 + 5 acto 2 + 3 acto 3 + 4 acto 4)
- **Tipo de post:** denuncia/exposición + tutorial/comparativa + CTA evento

## Distribución de Carlos (regla 30%)

Carlos en **5 de 15 slides (33%)**:

- **1** Portada (autor de la denuncia)
- **9** Testimonio personal ("he podido comprobar")
- **12** Nuestro stack ("nosotros, por ejemplo, con Claude")
- **13** Didáctico ("tienes que aprender")
- **15** CTA (invitando)

Los otros 10 slides son SIN PERSONAS, máxima riqueza visual:
- móvil con captura de búsqueda real Google
- mosaico saturado de banners genéricos
- Ferrari rojo con motor Clio (metáfora)
- signos de interrogación gigantes flotando
- 3 logos IA + llave dorada gigante
- llave dorada conectada a apps
- mockup SaaS legal genérico "Powered by ChatGPT" + LEC/LECRIM
- pregunta retórica "¿Sí?" con respuesta dorada
- billetes de euro volando (ahorro)
- evento Claude 12 mayo

## Las 5 reglas de oro aplicadas

1. **Humano = Carlos Rivero** ✅ (5 slides con Carlos, refs siempre)
2. **Apellido Rivero** ✅
3. **Despacho de abogados al fondo** ✅ en todos los slides en bokeh
4. **Texto siempre español** ✅ literal frase a frase
5. **Carlos ~30%** ✅ exactamente 5 de 15

## Las 2 reglas extra del bloque ESTILO

6. **Máxima riqueza visual exagerada** ✅ cada slide cargado de elementos
7. **Quality default `low`** (cola medium saturada desde 2026-05-06)

## Iteraciones para llegar a v3 (errores cazados)

- **v1 (descartado):** Carlos solo en 2 slides + slides genéricos sin riqueza visual. *"no aparece carlos, muy poco visual, ve de nuevo desde 0"*.
- **v2 (descartado):** Carlos en TODOS los 15 slides. *"salgo en todas las imagenes, te dije un 30% aprox"*.
- **v3 (validado):** Carlos en 5 (33%), resto SIN PERSONAS con máxima riqueza visual. ✅

## Patrón de prompt validado

Cada slide del SLIDES dict tiene:
- `refs`: lista de paths a `assets/` (foto Carlos + logos relevantes + capturas inbox)
- `prompt`: descripción cinematográfica + texto literal entre comillas + bloque REGLAS compartido

Ejemplo slide 9 (testimonio personal):
- refs: Carlos + logo ChatGPT
- prompt: Carlos central escandalizado + comparativa "ChatGPT 20€" vs "LegalTech ficticio 200€" + flecha "×10" + texto literal Carlos

## Tiempo de generación

- 15 slides en ~3-4 min (3 bloques de 5 paralelos, ~40-60s cada uno con quality=low)
- Reintentos puntuales por rc=56 (curl): 1-2 slides
