"""Une las secciones de docs/articulo/ en un HTML y lo imprime a PDF con un navegador.

    python scripts/exportar_articulo.py            # docs/articulo/articulo.html y .pdf
    python scripts/exportar_articulo.py --solo-html

Las fórmulas $...$ se renderizan con MathJax (necesita conexión la primera vez). El PDF se
imprime con Microsoft Edge o Google Chrome en modo headless; si no hay ninguno, queda el HTML
para imprimirlo a mano desde el navegador.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

import markdown
from bs4 import BeautifulSoup

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ART = RAIZ / "docs" / "articulo"
NAVEGADORES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "msedge", "google-chrome", "chromium", "chromium-browser",
]

CSS = """
@page { size: A4; margin: 2cm 2cm 2.2cm 2cm; }
body { font-family: 'Cambria', 'Georgia', serif; font-size: 10.5pt; line-height: 1.45;
       color: #111; max-width: 17cm; margin: auto; }
h1 { font-size: 15pt; margin-top: 1.4em; } h2 { font-size: 12.5pt; margin-top: 1.1em; }
h1:first-of-type { font-size: 17pt; text-align: center; margin-top: 0; }
p, li { text-align: justify; }
table { border-collapse: collapse; width: 100%; font-size: 8.8pt; margin: 0.6em 0;
        page-break-inside: avoid; }
th, td { border: 1px solid #999; padding: 3px 5px; } th { background: #eee; }
img { max-width: 100%; display: block; margin: 0.8em auto 0.2em; page-break-inside: avoid; }
code { font-size: 8.8pt; background: #f3f3f3; padding: 0 2px; overflow-wrap: anywhere; }
.seccion { page-break-before: auto; }
.junto { break-inside: avoid; page-break-inside: avoid; }
"""


def agrupar_con_siguiente(html: str) -> str:
    """Envuelve cada título, pie de tabla o imagen junto con el bloque que lo sigue en un
    contenedor que no se parte entre páginas: así no quedan títulos huérfanos al pie."""
    sopa = BeautifulSoup(html, "html.parser")

    def ata(el):
        if el.name in ("h1", "h2", "h3"):
            return True
        if el.name == "p":
            hijos = [c for c in el.children if getattr(c, "name", None) or str(c).strip()]
            if len(hijos) == 1 and getattr(hijos[0], "name", None) in ("strong", "img"):
                return True                      # "**Objetivos específicos.**" o una imagen
            if el.em and el.get_text().lstrip().startswith("Tabla"):
                return True                      # pie de tabla, que va antes de la tabla
        return False

    bloques = [c for c in sopa.contents if getattr(c, "name", None)]
    salida, grupo = [], []
    for el in bloques:
        grupo.append(el)
        if not ata(el):
            if len(grupo) > 1:
                caja = sopa.new_tag("div", attrs={"class": "junto"})
                for g in grupo:
                    caja.append(g.extract())
                salida.append(caja)
            else:
                salida.append(el.extract())
            grupo = []
    salida += [g.extract() for g in grupo]
    return "".join(str(s) for s in salida)


def proteger_math(texto):
    """Saca las fórmulas antes de Markdown (para que no toque _ ni *) y las devuelve después."""
    guardadas = []

    def guardar(m):
        guardadas.append(m.group(0))
        return f"\x00MATH{len(guardadas) - 1}\x00"

    texto = re.sub(r"\$[^$]+\$", guardar, texto)          # una fórmula puede ocupar dos líneas
    return texto, guardadas


def restaurar_math(html, guardadas):
    for i, f in enumerate(guardadas):
        html = html.replace(f"\x00MATH{i}\x00", "\\(" + " ".join(f[1:-1].split()) + "\\)")
    return html


def construir_html() -> pathlib.Path:
    partes = []
    for md in sorted(ART.glob("[0-9][0-9]-*.md")):
        # el ancla y el espacio que la precede: así no queda "segmentos , proyectado"
        texto = re.sub(r"[ \t]*\n?[ \t]*<!--.*?-->", "", md.read_text(encoding="utf-8"), flags=re.S)
        texto, math = proteger_math(texto)
        html = markdown.markdown(texto, extensions=["tables", "sane_lists"])
        partes.append(f'<div class="seccion">{agrupar_con_siguiente(restaurar_math(html, math))}</div>')
    pagina = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<title>Corredores críticos de la red vial: Miraflores, San Isidro, Surquillo y Barranco</title>
<style>{CSS}</style>
<script>window.MathJax = {{ tex: {{ inlineMath: [['\\\\(', '\\\\)']] }} }};</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head><body>{''.join(partes)}</body></html>"""
    salida = ART / "articulo.html"
    salida.write_text(pagina, encoding="utf-8")
    return salida


def imprimir_pdf(html: pathlib.Path) -> pathlib.Path | None:
    navegador = next((n for n in NAVEGADORES if pathlib.Path(n).exists() or shutil.which(n)), None)
    if navegador is None:
        return None
    pdf = html.with_suffix(".pdf")
    subprocess.run([navegador, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=15000", f"--print-to-pdf={pdf}", html.as_uri()],
                   check=True, capture_output=True, timeout=180)
    return pdf


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--solo-html", action="store_true")
    args = p.parse_args()
    html = construir_html()
    print(f"HTML: {html.relative_to(RAIZ)}")
    if args.solo_html:
        return 0
    pdf = imprimir_pdf(html)
    if pdf is None:
        print("No se encontró Edge ni Chrome: imprime el HTML a PDF desde el navegador.")
        return 1
    print(f"PDF:  {pdf.relative_to(RAIZ)} ({pdf.stat().st_size / 1e6:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
