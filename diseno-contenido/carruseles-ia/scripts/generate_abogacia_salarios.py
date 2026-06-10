"""
Carrusel DV "Abogacía y Salarios — por qué montar tu despacho" — libro El Sistema de Abel.
10 slides navy+dorado premium (dinero/éxito). Abel CARTOON en 7 slides con gestos distintos.
Portada SIN Abel, impresionante.
"""
from __future__ import annotations
import argparse, base64, json, os, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:/Users/carlo/.claude/skills/carruseles-ia")
ABEL = ROOT / "assets/abel_real.jpg"
DV_LOGO = Path(r"C:/Users/carlo/.claude/skills/infografias-clases-dv/assets/logo_dv.png")

OUTPUT_DIR = ROOT / "outputs/2026-05-29-abogacia-salarios"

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


ESTILO = (
    " ESTILO: ilustración premium estilo CARTOON 3D Disney/Pixar de alta gama, NO fotorrealista para los personajes. "
    "Fondo NAVY oscuro #0A1628 a #16284A con gradients ricos azul-dorado, halos dorados, partículas doradas finas, vignette, iluminación cinematográfica premium de éxito y dinero. "
    "Tipografía sans-serif Black ultra-bold perfectamente legible en ESPAÑOL sin erratas. "
    "Acentos: dorado #E8B85E (dinero/éxito), blanco, verde #2ECC71 (ganancias), rojo #E74C3C (pérdidas/dolor). "
    "MÁXIMA riqueza visual: billetes, monedas €, gráficos ascendentes, skyline de Madrid (Cuatro Torres), balanza dorada, despacho de abogados premium. "
    "Logo de Derecho Virtual (última imagen adjunta — columna jónica dorada) pequeño esquina inferior derecha + '@derechovirtualoficial'. "
    "Sin watermarks."
)

ABEL_CARTOON = (
    " ABEL (basado en la primera imagen adjunta — hombre joven ~30 años, pelo castaño oscuro corto peinado hacia atrás, barba corta cuidada, camisa azul claro). "
    "CONVERTIDO EN CARTOON 3D premium estilo Pixar (NO foto), cara reconocible, simpático y carismático. MISMO personaje cartoon en todos los slides, cambiando solo gesto y pose. "
)


SLIDES = {
    # ===== SLIDE 1 — PORTADA SIN ABEL =====
    1: {
        "refs": [DV_LOGO],
        "prompt": (
            "PORTADA cinematográfica MUY IMPRESIONANTE poster editorial de negocio/éxito para Instagram cuadrado. SIN PERSONAS. "
            "Fondo navy oscuro dramático con el SKYLINE de Madrid al atardecer (las Cuatro Torres recortadas, cielo dorado-naranja épico), lluvia de billetes de euro y monedas doradas cayendo con glow, balanza de la justicia dorada gigante, vignette potente, partículas doradas, rayos de luz. "

            "Tipografía sans-serif Black ULTRA-BOLD MAYÚSCULAS centrada: "
            "Línea 1 (GIGANTE dorado #E8B85E con relieve y glow): 'ABOGACÍA Y SALARIOS' "
            "Línea 2 (mediano blanco): '¿Por qué ya SOLO merece la pena ser abogado' "
            "Línea 3 (mediano-grande blanco bold): 'si te montas tu PROPIO DESPACHO?' "

            "Esquina superior: badge dorado con texto navy 'REALIDAD 2026'. "
            "Esquina inferior derecha: logo Derecho Virtual (imagen adjunta) + '@derechovirtualoficial'. "
            + ESTILO
        ),
    },
    # ===== SLIDE 2 — DATO SHOCK (Abel) =====
    2: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 2. Fondo navy. Abel CARTOON a la IZQUIERDA con expresión seria/preocupada señalando un dato, gesto de 'mira esto'. "
            "A la DERECHA, dato GIGANTE: número '40.000€' en dorado tachado y debajo '2.000€ netos/mes' en rojo. Gráfico de barras bajo. "

            "Texto blanco sans-serif: "
            "'La MITAD de los abogados de Madrid ganan menos de 40.000€ al año.' "
            "Debajo, mediano: 'Eso son poco más de 2.000€ netos al mes.' "

            "Bloque rojo conector pequeño abajo: 'Y espera a ver lo que cuesta vivir en Madrid 👇'. "
            + ABEL_CARTOON + ESTILO
        ),
    },
    # ===== SLIDE 3 — ALQUILER (sin Abel) =====
    3: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 3. Fondo navy. SIN PERSONAS. "
            "Visual: un piso/edificio de Madrid con un cartel de 'SE ALQUILA' y billetes volando hacia él, balanza desequilibrada (sueldo abajo, alquiler arriba). "

            "Texto blanco sans-serif centrado: "
            "'El alquiler medio de un piso estándar en la capital se mueve entre' "
            "Número GIGANTE rojo: '2.130€ y 2.505€ al mes.' "
            "Debajo, mediano blanco: 'Casi TODO tu sueldo. Solo para el alquiler.' "

            "Bloque rojo conector pequeño abajo: 'Pero aún hay abogados que ganan MENOS 👇'. "
            + ESTILO
        ),
    },
    # ===== SLIDE 4 — EL OTRO EXTREMO (Abel) =====
    4: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 4. Fondo navy. Abel CARTOON a la DERECHA con expresión de incredulidad/lástima, mano en la cara. "
            "A la IZQUIERDA, 2 tarjetas con cifras: "
            "Tarjeta 1: 'Despachos medianos/pequeños: 27.900€/año' "
            "Tarjeta 2: 'Despachos unipersonales: 23.900€ brutos/año' "

            "Texto blanco arriba: 'Y en el OTRO EXTREMO, los jóvenes profesionales:' "

            "Bloque rojo conector abajo: 'Trabajando 12-14 horas al día. Esta es la realidad 👇'. "
            "Las cifras en rojo #E74C3C destacadas. "
            + ABEL_CARTOON + ESTILO
        ),
    },
    # ===== SLIDE 5 — LA REALIDAD (Abel) =====
    5: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 5. Fondo navy. Abel CARTOON central con expresión de cansancio/agotamiento, rodeado de pilas de expedientes, reloj marcando tarde, café. "

            "Texto blanco sans-serif grande: "
            "'El abogado lucha por SOBREVIVIR trabajando 12-14 HORAS al día.' "
            "Debajo, mediano dorado: 'Esta es la realidad de la profesión en pleno 2026.' "

            "Bloque dorado conector pequeño abajo: 'Pero hay otra forma. Te la explico 👇'. "
            "'12-14 HORAS' destacado en rojo gigante. "
            + ABEL_CARTOON + ESTILO
        ),
    },
    # ===== SLIDE 6 — MITO vs REALIDAD (Abel) =====
    6: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 6. Fondo navy con halos dorados. Abel CARTOON a la izquierda con expresión confiada y dedo levantado (gesto 'te lo explico'). "

            "A la derecha, comparación visual: "
            "Bloque tachado rojo 'HACE 20 AÑOS: imposible sin contactos, familia o dinero.' "
            "Bloque verde con check 'HOY: con redes sociales, IA e internet es MUCHO más fácil.' "

            "Texto blanco arriba: 'Te han dicho que montar un despacho sin contactos es mala idea.' "

            "Bloque dorado conector abajo: '¿Y cómo se gana más? Mira este ejemplo 👇'. "
            + ABEL_CARTOON + ESTILO
        ),
    },
    # ===== SLIDE 7 — GANAR MÁS (Abel) =====
    7: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 7. Fondo navy con lluvia de billetes y monedas doradas. Abel CARTOON central sonriente con gesto de éxito, billetes alrededor. "

            "Texto blanco sans-serif grande centrado: "
            "'Con tu PROPIO despacho, SIEMPRE vas a ganar más que por cuenta ajena.' "
            "Debajo, mediano dorado: 'Y es más fácil de lo que crees.' "

            "Bloque dorado conector abajo: 'Te pongo un ejemplo REAL con Derecho de Familia 👇'. "
            "'SIEMPRE MÁS' destacado en verde #2ECC71 gigante. "
            + ABEL_CARTOON + ESTILO
        ),
    },
    # ===== SLIDE 8 — EJEMPLO FAMILIA (sin Abel) =====
    8: {
        "refs": [DV_LOGO],
        "prompt": (
            "SLIDE 8. Fondo navy. SIN PERSONAS. Esquema visual de cálculo con flechas y monedas doradas. "

            "Título blanco arriba: 'EJEMPLO: te especializas en DERECHO DE FAMILIA' "

            "Esquema vertical con cifras GIGANTES: "
            "'3 clientes nuevos al mes' → "
            "'9.000€ facturados' (dorado) → "
            "'tras gastos: te quedan 6.000-7.000€ NETOS' (verde gigante) "

            "Debajo, bloque blanco con texto navy bold: 'Eso, como asociado en un despacho, NO lo ganas NUNCA.' "

            "Bloque dorado conector abajo: 'Pero hay que saber CÓMO hacerlo 👇'. "
            + ESTILO
        ),
    },
    # ===== SLIDE 9 — EL LIBRO (Abel) =====
    9: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 9. Fondo navy con halos dorados intensos. Abel CARTOON a la izquierda sosteniendo con orgullo un LIBRO con halo dorado brillante (título visible en la cubierta: 'EL SISTEMA · Cómo montar tu despacho'). "

            "Texto blanco sans-serif a la derecha: "
            "'He creado un LIBRO donde te cuento paso a paso cómo montar tu propio despacho.' "
            "Debajo, mediano dorado: 'En base a MI experiencia: cómo lo hice para ganar más que el 95% de los abogados.' "

            "Bloque dorado conector abajo: '¿Quieres acceder? 👇'. "
            "'95%' destacado dorado gigante. "
            + ABEL_CARTOON + ESTILO
        ),
    },
    # ===== SLIDE 10 — CTA LIBRO (Abel) =====
    10: {
        "refs": [ABEL, DV_LOGO],
        "prompt": (
            "SLIDE 10 — CTA. Fondo navy con halos dorados RADIANTES MUY INTENSOS, lluvia de billetes, partículas doradas. "
            "Abel CARTOON a la izquierda con sonrisa amable señalando claramente HACIA ABAJO (a los comentarios), gesto invitador. "

            "A la derecha, jerarquía de texto: "
            "(1) Pequeño blanco: '¿Quieres montar tu despacho y ganar más?' "
            "(2) Mediano blanco bold mayúsculas: 'ESCRIBE LA PALABRA' "
            "(3) BLOQUE DORADO redondeado GIGANTE con texto navy bold ULTRA-GRANDE: 'LIBRO' "
            "(4) Mediano blanco: 'en los comentarios y te lo mando por privado.' "

            "FLECHA dorada GIGANTE apuntando hacia abajo desde el bloque LIBRO con halo brillante. "
            "Esquina inferior derecha: logo Derecho Virtual + '@derechovirtualoficial'. "
            + ABEL_CARTOON + ESTILO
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
