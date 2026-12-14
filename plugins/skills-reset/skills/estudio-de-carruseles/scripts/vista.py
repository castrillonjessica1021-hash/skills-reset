#!/usr/bin/env python3
"""Saca una foto de TODAS las slides del carrusel juntas (vista.png), para que Claude lo revise antes de entregarlo.

    python vista.py <carrusel.html> [vista.png]

Usa Playwright si la computadora lo tiene (Génesis Estudio lo trae). Si no, avisa y no pasa nada: se revisa en el editor.
"""
import os, pathlib, subprocess, sys

CODIGO = r'''
import sys
from playwright.sync_api import sync_playwright
url, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = None
    for canal in ("msedge", "chrome", None):
        try:
            b = p.chromium.launch(channel=canal) if canal else p.chromium.launch()
            break
        except Exception:
            continue
    if not b:
        sys.exit(3)
    pg = b.new_page(viewport={"width": 1730, "height": 900})
    pg.goto(url)
    pg.wait_for_function("document.title === 'vista lista'", timeout=45000)
    pg.wait_for_timeout(400)
    alto = pg.evaluate("Math.max(...[...document.querySelectorAll('canvas')].map(c => c.getBoundingClientRect().bottom)) + 14")
    pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": 1730, "height": max(200, alto)})
    b.close()
'''


def pythons():
    yield sys.executable
    casa = pathlib.Path.home() / ".askcut" / "venv"
    for py in (casa / "Scripts" / "python.exe", casa / "bin" / "python"):
        if py.exists():
            yield str(py)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    html = pathlib.Path(sys.argv[1]).resolve()
    out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else html.with_name("vista.png")).resolve()
    url = html.as_uri() + "#vista"
    for py in pythons():
        if subprocess.run([py, "-c", "import playwright"], capture_output=True).returncode != 0:
            continue
        r = subprocess.run([py, "-c", CODIGO, url, str(out)], capture_output=True, text=True)
        if r.returncode == 0 and out.exists():
            print("vista lista:", out)
            return
    print("No pude sacar la vista en esta computadora (no hay Playwright). Revísalo abriendo el editor.")


if __name__ == "__main__":
    main()
