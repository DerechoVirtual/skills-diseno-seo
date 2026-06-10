# Maquetado PDF sin pérdida de calidad

## REGLA CARDINAL

**Las imágenes en el PDF JAMÁS deben perder calidad.** Esto fue un error histórico.

## Solución obligatoria: img2pdf

`img2pdf` embebe los PNG **byte-perfect**, sin re-encoding ni recompresión. Es la única opción aceptable.

```bash
pip install img2pdf
```

```python
import img2pdf
from pathlib import Path

pngs = [
    "infografia_1_naturaleza.png",
    "infografia_2_reformas.png",
    "infografia_3_estructura.png",
]
output = "Tema1_Clase1_Constitucion_Infografias.pdf"

with open(output, "wb") as f:
    f.write(img2pdf.convert(pngs))

print(f"PDF: {output} ({Path(output).stat().st_size // 1024} KB)")
```

## Validación post-PDF

Tras generar el PDF, comprobar:

```python
from pathlib import Path
total_png = sum(Path(p).stat().st_size for p in pngs)
total_pdf = Path(output).stat().st_size
ratio = total_pdf / total_png
print(f"PNG total: {total_png // 1024} KB")
print(f"PDF total: {total_pdf // 1024} KB")
print(f"Ratio:     {ratio:.3f}")
assert ratio >= 0.95, "ALERTA: PDF parece tener recompresión (ratio < 0.95)"
```

Esperado: `ratio` entre 0.97 y 1.05 (ligero overhead por estructura PDF).

## PROHIBIDO

Estas opciones recomprimen y degradan calidad:

```python
# ❌ Pillow guarda como JPEG embebido y baja calidad
from PIL import Image
imgs = [Image.open(p) for p in pngs]
imgs[0].save(output, save_all=True, append_images=imgs[1:])

# ❌ reportlab con auto-resize hace lo mismo
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import SimpleDocTemplate, Image as RLImage
doc = SimpleDocTemplate(output, pagesize=landscape(A4))
doc.build([RLImage(p, width=...) for p in pngs])

# ❌ ImageMagick/convert puede re-encodar según versión
# convert *.png output.pdf
```

## Edge cases

- **Múltiples ratios**: si las infografías tienen tamaños distintos, img2pdf las inserta como están. Si quieres uniformar a un tamaño de página, usa `img2pdf.get_layout_fun(...)` (ver docs), pero **eso NO afecta a las imágenes** (que siguen embebidas sin pérdida) — solo a la "página" PDF que las contiene.

- **Ordering**: img2pdf preserva el orden de la lista. Numerar archivos PNG con prefijo (`01_`, `02_`, `03_`) o pasarlos en lista explícita.

- **Tamaños grandes**: PNGs de ~3 MB cada uno → PDF de ~9 MB con 3 páginas. Normal y aceptable.

- **PDF interactivo**: si Carlos pide PDF con bookmarks/links, usar `pypdf` para post-procesar el PDF generado por img2pdf, no recrearlo.

## Apertura automática post-generación

Tras generar el PDF, abrirlo automáticamente para Carlos:

```bash
start "" "Tema1_Clase1_Constitucion_Infografias.pdf"
```

Y abrir la carpeta:

```bash
start "" "C:\Users\carlo\OneDrive\Documentos\antigravity\<output_dir>"
```
