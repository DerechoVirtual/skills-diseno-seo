# Plantilla de prompt para gpt-image-2

Copiar entera, sustituir los `{{placeholders}}` con el contenido específico de cada infografía. NO acortar bloques fijos (CRITICAL TYPOGRAPHY, BACKGROUND, LEXI MASCOT, BRANDING).

## Plantilla canónica

```text
A landscape educational infographic in Spanish, 2:1 ratio, professional academic design.

CRITICAL TYPOGRAPHY RULE: ALL Spanish text MUST include correct accent marks and diacritics (tildes). Specific words to render with their accents: {{lista de palabras del contenido con sus tildes — p.ej. "POSICIÓN" not "POSICION", "CONSTITUCIÓN" not "CONSTITUCION", "MNEMOTÉCNICA" not "MNEMOTECNICA", "ESPAÑA" not "ESPANA"}}. Render every accented vowel (á é í ó ú) and the letter ñ exactly as written. ZERO spelling errors. ZERO missing diacritics.

BACKGROUND: Use a SOFT WARM BEIGE / CREAM background with subtle brown undertones (like aged parchment / vintage textbook paper, around #EFE5D7 to #E8DCC4). Do NOT use pure white. The whole canvas has a warm muted brown tonality.

LAYOUT (strict 3-column structure):
- TOP LEFT: Large colored CIRCLE with white number "{{N}}", then BIG UPPERCASE TITLE next to it
- LEFT COLUMN (~28% width): Two stacked rounded boxes:
  * Top box: Light lavender background, header "RECUERDA" with brain icon, {{N}} bullet points
  * Bottom box: Light pink background with red triangle warning icon, header "TEN CUIDADO", {{N}} bullet points
- CENTER (~42% width): Main illustrated metaphor + Lexi the legal owl mascot integrated naturally into the scene
- RIGHT COLUMN (~28% width): Rounded box with header "REGLA MNEMOTÉCNICA (ANAGRAMA)", a colored ribbon banner with the keyword, syllable breakdown, lightbulb hook

VISUAL STYLE: warm cream/beige background, professional educational poster, soft shadows, rounded corners on all boxes, generous spacing, premium textbook aesthetic. Cartoon illustration with smooth gradients and soft outlines. Sharp sans-serif typography. Spanish "oposiciones" study material aesthetic.

LEXI THE OWL MASCOT (third reference image): Lexi is a friendly cartoon brown owl wearing round glasses and holding a feather quill. {{descripción de la pose: saluda / idea / estudia / frontal — y dónde colocarla en la escena}}. Same exact style, colors and proportions as reference image #3.

BRANDING: Bottom-right corner must show the "Derecho Virtual" logo (reference image #1) at small size, clean and visible. Do NOT modify the logo.

CONTENT FOR THIS INFOGRAPHIC:

THEME COLOR: {{color tema en HEX, p.ej. Deep purple #5B2C8E, Deep red #B22234, Deep teal #1B7A6E}}

TOP-LEFT NUMBER+TITLE: {{Color}} circle with white "{{N}}", title text "{{TÍTULO EN MAYÚSCULAS CON TILDES}}"

RECUERDA box ({{N}} bullets):
- {{bullet 1, frase corta con tildes correctas}}
- {{bullet 2}}
- {{bullet 3}}

TEN CUIDADO box ({{N}} bullets):
- {{aviso 1}}
- {{aviso 2}}

CENTER ILLUSTRATION: {{descripción detallada de la metáfora visual: qué objeto/escena, qué etiquetas lleva (con tildes), cómo se posicionan los elementos, dónde se integra Lexi}}. Caption below in uppercase {{color tema}}: "{{caption final con tildes}}"

MNEMOTÉCNICA box:
- {{Color tema}} ribbon banner with white text: "{{PALABRA CLAVE}}"
- Breakdown:
  {{SIL}}  {{resto de palabra}}
  {{SIL}}  {{resto de palabra}}
  ...
- Lightbulb hook: "{{frase mnemónica memorable}}"
```

## Reglas de rellenado

1. **Lista de tildes** (`CRITICAL TYPOGRAPHY RULE`): incluir palabra por palabra del contenido concreto. No genéricos. Cuanto más explícito, mejor obedece gpt-image-2.

2. **Color tema**: un color por infografía dentro del pack. Paleta sugerida (no repetir):
   - Morado `#5B2C8E`
   - Azul navy `#1F3A93`
   - Verde teal `#1B7A6E`
   - Rojo burgundy `#B22234`
   - Dorado oscuro `#A6791F`
   - Naranja terracota `#C0573D`

3. **Metáfora visual**: SIEMPRE concreta y memorable. Catálogo de metáforas validadas:
   - Estructura/Constitución: edificio con plantas
   - Jerarquía normativa: pirámide de Kelsen
   - Histórico/Evolución: línea temporal con hitos
   - Valores/Principios: copa que se llena, pájaro con plumas
   - Territorial: mapa de España con regiones
   - Procesos: engranajes, escalera, río con afluentes

4. **Pose de Lexi** según contenido:
   - Tema introductorio → `saluda` (presenta)
   - Tip clave / "ojo a esto" → `idea` (bombilla)
   - Estructura / sistematización → `estudia` (libros)
   - Neutro → `frontal`

5. **Mnemotecnia**: anagrama o sigla. Si el contenido se presta, inventarla. Si no, usar números clave (p.ej. "169-4-9-1-1" para estructura) o las primeras letras de los conceptos.

## Longitud máxima recomendada

Mantener el prompt **≤ 4000 caracteres**. Si lo excede:
- Reducir descripción de estilo (las imágenes de referencia ya lo transmiten)
- NO reducir el bloque CRITICAL TYPOGRAPHY (es lo que evita los errores de tildes)
- NO reducir el contenido textual (aparece literal en la infografía)

Si el contenido es demasiado para una infografía → DIVIDIR en 2 infografías, no comprimir.
