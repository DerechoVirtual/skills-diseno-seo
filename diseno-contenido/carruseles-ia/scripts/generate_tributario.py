"""
Carrusel DV "¿Cómo aprobar Derecho Tributario?" — 10 slides exactos (regla hard limit IG API).
5 pizarras densas con artículos LIRPF + cifras reales del manual + 3 narrativos con Lucía y Marcos.
Mismo estilo crema pergamino + cartoon Disney/Pixar premium.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")
INBOX = Path(r"C:/Users/carlo/OneDrive/Documentos/antigravity/skills/OneDrive_1_21-5-2026")
CAP1 = INBOX / "Captura de pantalla 2026-05-21 191636.png"  # Ganancias no justificadas
CAP2 = INBOX / "Captura de pantalla 2026-05-21 191648.png"  # Tabla Art. 43
CAP3 = INBOX / "Captura de pantalla 2026-05-21 191659.png"  # Componentes renta general

OUTPUT_DIR = ROOT / "outputs/2026-05-21-tributario"

EDIT_URL = "https://api.openai.com/v1/images/edits"
SIZE = "1024x1024"
QUALITY = "medium"
MODEL = "gpt-image-2"


def api_key() -> str:
    k = os.environ.get("OPENAI_API_KEY", "").strip()
    if not k: sys.exit("ERROR: OPENAI_API_KEY no definida.")
    return k


def edit_with_refs(prompt: str, refs: list[Path], key: str) -> str:
    args = ["curl", "-s", "-X", "POST", EDIT_URL,
            "-H", f"Authorization: Bearer {key}",
            "-F", f"model={MODEL}", "-F", f"prompt={prompt[:4000]}",
            "-F", f"size={SIZE}", "-F", f"quality={QUALITY}", "-F", "n=1"]
    for p in refs:
        args.extend(["-F", f"image[]=@{str(p)}"])
    args.extend(["--max-time", "400"])
    t0 = time.time()
    r = subprocess.run(args, capture_output=True, timeout=450)
    if r.returncode != 0:
        sys.exit(f"ERROR curl rc={r.returncode}: {r.stderr.decode('utf-8','replace')[:500]}")
    print(f"[ok {time.time()-t0:.1f}s]")
    data = json.loads(r.stdout.decode("utf-8"))
    if "error" in data: sys.exit(f"ERROR /edits: {json.dumps(data['error'])[:600]}")
    return data["data"][0]["b64_json"]


ESTILO_BASE = (
    " ESTILO CANÓNICO Derecho Virtual: "
    "fondo crema-pergamino #F5EBD8 con textura sutil de papel envejecido y sombras suaves marrones. "
    "Layout de infografía educativa estructurada en bloques claros. "
    "Tipografía sans-serif limpia, ultra-legible, en español sin erratas. "
    "Colores de acento: marrón oscuro #3E2723 para títulos, dorado #C9A227, rojo #C0392B para alertas, verde #2E7D32 para confirmaciones. "
    "Bloques con borde redondeado, sombra suave. "
    "Iconos jurídicos como decoración (balanza, columna jónica, calculadora, monedas, formulario IRPF, sello). "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño en la esquina inferior derecha + handle blanco/marrón '@derechovirtualoficial'. "
    "NUNCA texto en otro idioma. NUNCA pixel art ni dibujo infantil — siempre premium editorial. Sin watermarks."
)

PERSONAJES = (
    " PERSONAJES (cartoon premium estilo Disney/Pixar 3D, MISMO LOOK CONSISTENTE en todos los slides): "
    "LUCÍA — chica universitaria 22 años, pelo castaño claro a media melena con ondas suaves, gafas redondas finas color marrón, "
    "sudadera burgundy de facultad de Derecho con cuello redondo, expresión expresiva. "
    "MARCOS — chico universitario 23 años, pelo castaño oscuro corto bien peinado, sin gafas, camisa azul claro con suéter beige encima, "
    "expresión amable y didáctica, postura segura. "
    "Ambos con piel cálida natural, look universitario español contemporáneo. Render premium 3D cartoon como Pixar."
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA SIN PERSONAJES =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica DRAMÁTICA estilo poster jurídico premium para Instagram cuadrado. "
            "PROHIBIDO incluir personajes, búhos, mascotas, ni cualquier ser vivo. Solo tipografía + elementos decorativos. "

            "Fondo crema-pergamino #F5EBD8 con TEXTURA RICA de papel envejecido vintage premium, halos dorados radiantes desde el centro, "
            "partículas doradas brillantes flotando, vignette suave marrón en los bordes, rayos de luz cinematográficos. "

            "Composición CENTRADA en el TÍTULO como protagonista absoluto. Elementos decorativos tributarios flanqueando el título: "
            "CALCULADORA dorada gigante difuminada al fondo, MONEDAS apiladas, FORMULARIO IRPF con sellos, símbolo % grande, "
            "balanza de la justicia, columnas jónicas a los lados, billetes flotando con glow dorado. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (mediano marrón oscuro #3E2723): '¿CÓMO APROBAR' "
            "Línea 2 (GIGANTE dorado #C9A227 con efecto oro pulido y relieve): 'DERECHO TRIBUTARIO?' "
            "Línea 3 (mediano marrón oscuro, ENTRE COMILLAS, estilo manuscrito sutil): '\"sin tener ni puta idea de números\"' "

            "Debajo, bloque dorado redondeado pequeño con texto navy bold: '✅ Los 4 BLOQUES que CAEN siempre'. "

            "Esquina superior izquierda: badge dorado circular con texto 'TRIBUTARIO' rotado. "
            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) y handle '@derechovirtualoficial'. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 2 — LUCÍA AGOBIADA + MARCOS PROPOSE =====
    2: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 2 cómic narrativo. Fondo crema-pergamino #F5EBD8 con textura papel. "
            "Composición split: a la IZQUIERDA Lucía sentada en una mesa de estudio, rodeada de tomos de derecho tributario, calculadora, papeles desordenados, "
            "expresión agobiada y cansada (rostro en gesto de frustración), pelo despeinado por estudiar, mano en la frente. "
            "A la DERECHA Marcos llega con mochila, sonrisa amable y postura segura. "

            "Bocadillos tipo cómic premium con borde redondeado: "
            "Bocadillo Lucía (cara desesperada): 'Examen de Derecho TRIBUTARIO en 2 días… y siempre fallo la CUOTA LÍQUIDA del IRPF.' "
            "Bocadillo Marcos (sonriente, con dedo en alto): 'Normal. Te regalo los 4 bloques que CAEN siempre. Lee y GUARDA este post.' "

            "Decoración alrededor: tomos LEC/LIRPF apilados, calculadora con cifras IRPF, reloj de pared marcando las 02:00, taza de café, balanza dorada al fondo difuminada. "
            "Iconos pequeños tributarios flotando suavemente (% €, formulario, sello). "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 3 — PROMESA CON LISTA =====
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 3 — Promesa. Fondo crema-pergamino. Marcos en posición central-izquierda señalando con la mano abierta hacia una PIZARRA grande a la derecha. "
            "Pizarra blanca con sombra y borde dorado, mostrando título grande arriba marrón oscuro: 'LOS 4 BLOQUES QUE CAEN SIEMPRE'. "

            "Debajo, lista vertical numerada con badges dorados circulares por número, texto marrón oscuro alineado: "
            "1️⃣ Clasificación RENTA GENERAL vs AHORRO (Art. 45-46 LIRPF) "
            "2️⃣ CUOTA LÍQUIDA — el cálculo paso a paso "
            "3️⃣ Ganancias patrimoniales NO JUSTIFICADAS (Art. 39 LIRPF) "
            "4️⃣ Rentas en ESPECIE (Art. 43 LIRPF) "

            "Debajo de la lista, bloque dorado redondeado con texto navy bold centrado: 'Con esto tienes el 60% del examen 🎯'. "
            "Marcos con expresión confiada explicando. "

            "Decoración: calculadora pequeña, balanza, columna jónica difuminada al fondo. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 4 — BLOQUE 1: RENTA GENERAL vs AHORRO =====
    4: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 4 — BLOQUE 1. Fondo crema-pergamino. SIN PERSONAJES. "
            "Badge circular dorado GIGANTE arriba izquierda con número '1'. "
            "Título grande marrón oscuro: 'RENTA GENERAL vs RENTA DEL AHORRO'. Sub-título dorado: 'Art. 45 vs 46 LIRPF'. "
            "Badge verde pequeño junto al título: 'ALTO RENDIMIENTO'. "

            "Centro: pizarra blanca grande con sombra y borde dorado conteniendo una TABLA de 3 columnas perfectamente legible. "
            "Encabezados de columna: 'TIPO DE RENTA' | 'GENERAL (Art. 45)' | 'AHORRO (Art. 46)'. "
            "Filas: "
            "• Rend. trabajo | ✅ SÍ | ❌ NO "
            "• Rend. cap. inmobiliario | ✅ SÍ | ❌ NO "
            "• Rend. cap. mobiliario | Solo Art. 25.4 (otros: prop. intelectual, industrial, asistencia técnica, arrendamiento muebles) | Solo Art. 25.1, 2 y 3 (dividendos, intereses, seguros vida) "
            "• Rend. actividades económicas | ✅ SÍ | ❌ NO "
            "• Ganancias/pérdidas patrim. | NO derivan de transmisión | SÍ derivan de transmisión "
            "• Imputaciones de renta | ✅ SÍ | ❌ NO "

            "Debajo de la tabla, bloque dorado pequeño centrado con texto navy: '💡 Clasificar mal la renta = todo el cálculo está mal. Aprende esta tabla.' "

            "Decoración lateral sutil: iconos pequeños tributarios (€ %), balanza al fondo en bokeh. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 5 — BLOQUE 2: CUOTA LÍQUIDA PASO A PASO =====
    5: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 5 — BLOQUE 2. Fondo crema-pergamino. SIN PERSONAJES. "
            "Badge circular dorado GIGANTE arriba izquierda con número '2'. "
            "Título grande marrón oscuro: 'CUOTA LÍQUIDA IRPF — paso a paso'. "

            "Centro: ESQUEMA VERTICAL en flujo descendente con flechas (estilo flowchart educativo premium), 7 niveles con bloques redondeados y flechas dorada hacia abajo entre cada paso: "

            "(1) Bloque marrón: 'BASE IMPONIBLE GENERAL + BASE IMPONIBLE DEL AHORRO' "
            "↓ (flecha dorada con texto pequeño: 'reducciones — Art. 50') "
            "(2) Bloque verde claro: 'BASE LIQUIDABLE GENERAL + BL AHORRO' "
            "↓ (texto: 'escala progresiva estatal + autonómica — Art. 63') "
            "(3) Bloque dorado: 'CUOTA ÍNTEGRA' "
            "↓ (texto: 'restar escala aplicada al MÍNIMO personal/familiar') "
            "(4) Bloque rojo destacado con marco grueso: 'CUOTA LÍQUIDA' (con asterisco) "
            "↓ (texto: 'deducciones inversión, donativos') "
            "(5) Bloque verde claro: 'CUOTA DIFERENCIAL' "
            "↓ (texto: 'retenciones e ingresos a cuenta') "
            "(6) Bloque marrón: 'RESULTADO IRPF — a ingresar o devolver' "

            "A la derecha del esquema, bloque dorado vertical con texto navy bold: "
            "'💡 TRUCO TRAMPA: Cuota ÍNTEGRA ≠ Cuota LÍQUIDA. La LÍQUIDA ya tiene aplicada la deducción del mínimo personal y familiar.' "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 6 — BLOQUE 3: MÍNIMO PERSONAL Y FAMILIAR =====
    6: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 6 — BLOQUE 3. Fondo crema-pergamino. SIN PERSONAJES. "
            "Badge circular dorado GIGANTE arriba izquierda con número '3'. "
            "Título grande marrón oscuro: 'MÍNIMO PERSONAL Y FAMILIAR'. Sub-título dorado: 'Art. 57-60 LIRPF'. "

            "Centro: pizarra blanca con borde dorado, TABLA de 3 columnas perfectamente legible: "
            "Encabezados: 'COMPONENTE' | 'CUANTÍA BASE ANUAL' | 'INCREMENTOS' "
            "Filas: "
            "• Contribuyente (Art. 57) | 5.550 € | +1.150€ si >65 años · +1.400€ adicional si >75 "
            "• Descendiente (Art. 58) | 1º: 2.400€ · 2º: 2.700€ · 3º: 4.000€ · 4º+: 4.500€ | +2.800€ si <3 años "
            "• Ascendiente (Art. 59) | 1.150 € | +1.400€ si >75 años "
            "• Discapacidad (Art. 60) | 3.000€ (33-65%) · 9.000€ (≥65%) | +3.000€ ayuda terceros / movilidad reducida "

            "Debajo, bloque rojo de aviso con icono ⚠️ y texto blanco bold: "
            "'REQUISITOS descendientes/ascendientes (Art. 61): rentas NETAS <8.000€ Y no presentar declaración con rentas >1.800€.' "

            "Decoración: icono pequeño de familia, calculadora, balanza al fondo difuminada. "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 7 — BLOQUE 4: GANANCIAS NO JUSTIFICADAS (con captura 1) =====
    7: {
        "refs": [CAP1, DV_LOGO],
        "prompt": (
            "SLIDE 7 — BLOQUE 4. Fondo crema-pergamino. SIN PERSONAJES. "
            "Badge circular dorado GIGANTE arriba izquierda con número '4'. "
            "Título grande marrón oscuro: 'GANANCIAS PATRIMONIALES NO JUSTIFICADAS'. Sub-título dorado: 'Art. 39 LIRPF'. "
            "Badge rojo pequeño junto al título: 'TRATAMIENTO PUNITIVO'. "

            "A la IZQUIERDA: mockup pequeño con marco dorado de la PRIMERA imagen adjunta (página del manual con el texto sobre ganancias no justificadas) — perfectamente legible, integrada como muestra del manual real. "

            "A la DERECHA: pizarra blanca con borde dorado, contenido estructurado en 3 sub-bloques: "

            "(A) Sub-bloque header verde 'QUÉ SON' y texto: "
            "'• Incrementos de patrimonio (bienes o derechos)   • O disminuciones de deudas (desaparición de pasivos)   • Cuya procedencia el contribuyente NO ha declarado o NO puede acreditar.' "

            "(B) Sub-bloque header rojo '🕒 IMPUTACIÓN TEMPORAL' y texto: "
            "'Se integran en el período en que se DESCUBRAN (no cuando se generaron).' "

            "(C) Sub-bloque header dorado '💰 CALIFICACIÓN' y texto: "
            "'SIEMPRE en BASE LIQUIDABLE GENERAL (tipos progresivos más altos). NUNCA en Base Liquidable del Ahorro.' "

            "Debajo, bloque rojo de aviso con texto blanco bold: "
            "'Cae casi todos los años con el mismo gancho: \"el contribuyente no puede acreditar\". Si lo ves en el caso → BLG con tipos máximos.' "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 8 — BLOQUE 5: RENTAS EN ESPECIE (con captura 2) =====
    8: {
        "refs": [CAP2, DV_LOGO],
        "prompt": (
            "SLIDE 8 — BLOQUE 5. Fondo crema-pergamino. SIN PERSONAJES. "
            "Badge circular dorado GIGANTE arriba izquierda con número '5'. "
            "Título grande marrón oscuro: 'RENTAS EN ESPECIE'. Sub-título dorado: 'Art. 43 LIRPF — TABLA QUE CAE SIEMPRE'. "

            "A la IZQUIERDA SUPERIOR: mockup pequeño con marco dorado de la PRIMERA imagen adjunta (página del manual con la tabla del Art. 43) — perfectamente legible, integrada como muestra. "

            "A la DERECHA y CENTRO: pizarra blanca grande con borde dorado, TABLA de 3 columnas perfectamente legible: "
            "Encabezados: 'RENTA EN ESPECIE' | 'REGLA DE VALORACIÓN' | 'LÍMITE' "
            "Filas: "
            "• Vivienda (prop. pagador) | 10% V.C. (5% si revisado <10 años) | Máx 10% resto retrib. "
            "• Vivienda (NO prop., alquiler) | Coste real | Mín. = la regla anterior "
            "• Vehículo (entrega) | Coste adquisición + tributos | — "
            "• Vehículo (utilización) | 20% anual coste adq. | Reducción 15-30% si eficiente "
            "• Préstamos | Diferencia interés pagado vs interés legal del dinero | — "
            "• Manutención/hospedaje/seguros | Coste pagador | — "
            "• Acciones empresa | Exenta hasta 12.000€/año | 50.000€ si empresa emergente "

            "Debajo, bloque dorado con texto navy bold: "
            "'⚠️ REGLA DE CIERRE: Si el pagador es empresa de ese sector (ej. renting) → MÍNIMO precio ofertado al público.' "
            + ESTILO_BASE
        ),
    },
    # ===== SLIDE 9 — RECAP MANUAL + PRUEBA SOCIAL =====
    9: {
        "refs": [CAP3, DV_LOGO],
        "prompt": (
            "SLIDE 9 — Recap + prueba social. Fondo crema-pergamino. "
            "A la izquierda Marcos sosteniendo un MANUAL ABIERTO grande mostrando la PRIMERA imagen adjunta (componentes renta general — captura real del manual), brillante con halo dorado intenso. "
            "A la derecha Lucía con expresión esperanzada, sonriente, asintiendo. "

            "Bocadillo Marcos (a la izquierda, sobre el manual): 'Estos 4 bloques + IS, IVA, IBI, ITP, AJD… TODO está en el MANUAL. Con tablas, esquemas y casos resueltos.' "
            "Bocadillo Lucía (a la derecha): '¿Y de verdad funciona?' "
            "Bocadillo Marcos respuesta (debajo, más pequeño): 'Más de 15.000 aprobados ya lo confirman.' "

            "Decoración: partículas doradas, medalla de aprobado, balanza dorada al fondo difuminada, columna jónica. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
    # ===== SLIDE 10 — CTA MANUAL =====
    10: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA FINAL. Fondo crema-pergamino con halos dorados radiantes muy intensos, partículas doradas brillantes, vignette cálido. "
            "Marcos a la izquierda señalando claramente con el dedo HACIA ABAJO (zona de comentarios), sonrisa confiada e invitadora. "

            "A la DERECHA, jerarquía vertical de texto: "
            "(1) Pequeño marrón oscuro arriba: '¿Quieres la vista previa GRATIS?' "
            "(2) Mediano marrón bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'MANUAL' "
            "(4) Mediano marrón oscuro: 'en los comentarios y te paso el acceso + muestra GRATIS.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque MANUAL hacia el espacio inferior, con halo brillante. "

            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) y handle '@derechovirtualoficial'. "

            "Decoración: partículas, balanza dorada, columna, medalla 'CURSO VALIDADO'. "
            + PERSONAJES + ESTILO_BASE
        ),
    },
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--slide-id", type=int, required=True)
    args = p.parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / f"slide-{args.slide_id:02d}.png"
    cfg = SLIDES[args.slide_id]
    key = api_key()
    print(f"[slide {args.slide_id}] prompt={len(cfg['prompt'])} chars, refs={len(cfg['refs'])}")
    b64 = edit_with_refs(cfg["prompt"], [Path(p) for p in cfg["refs"]], key)
    out.write_bytes(base64.b64decode(b64))
    print(f"[saved] {out}")


if __name__ == "__main__":
    main()
