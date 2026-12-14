#!/usr/bin/env python3
"""Saca UNA imagen por slide de un video de referencia (una grabación de pantalla pasando las slides de un carrusel).

    python cuadros.py <video> <carpeta de salida>

Deja slide-01.jpg, slide-02.jpg… en la carpeta (de 1080 de ancho o lo que dé el video) para que Claude las mire una por una.
Busca los momentos en que la pantalla se queda quieta (la slide ya llegó) y se salta los de en medio (el deslizamiento).
No necesita nada instalado aparte de ffmpeg (el que tenga la computadora o el de AskCut).
"""
import os, pathlib, shutil, subprocess, sys

ANCHO, ALTO, FPS = 54, 96, 6          # una miniatura chiquita a color por cada 1/6 de segundo alcanza para ver si se mueve


def buscar_ffmpeg():
    f = shutil.which("ffmpeg")
    if f:
        return f
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        pass
    casa = pathlib.Path.home() / ".askcut" / "venv"
    for py in (casa / "Scripts" / "python.exe", casa / "bin" / "python"):
        if py.exists():
            r = subprocess.run([str(py), "-c", "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip()
    sys.exit("No encuentro ffmpeg para leer el video. Pídele mejor una captura de cada slide (funciona igual).")


def miniaturas(ff, video):
    r = subprocess.run([ff, "-v", "error", "-i", str(video), "-vf", f"fps={FPS},scale={ANCHO}:{ALTO},format=rgb24",
                        "-f", "rawvideo", "-"], capture_output=True)
    if r.returncode != 0:
        sys.exit("No pude leer ese video: " + r.stderr.decode("utf-8", "replace")[-300:])
    n = ANCHO * ALTO * 3
    return [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)]


def diferencia(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def momentos(cuadros, quieto=1.5, minimo=2, distinta=2.5):
    """Tramos donde la pantalla no se mueve; de cada uno, el cuadro del medio. Se descartan los repetidos."""
    tramos, ini = [], None
    for i in range(1, len(cuadros)):
        q = diferencia(cuadros[i - 1], cuadros[i]) < quieto
        if q and ini is None:
            ini = i - 1
        if (not q or i == len(cuadros) - 1) and ini is not None:
            fin = i if q else i - 1
            if fin - ini + 1 >= minimo:
                tramos.append((ini, fin))
            ini = None
    elegidos = []
    for a, b in tramos:
        m = (a + b) // 2
        if not elegidos or diferencia(cuadros[elegidos[-1]], cuadros[m]) > distinta:
            elegidos.append(m)
    return elegidos


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, salida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    if not video.is_file():
        sys.exit(f"No encuentro el video: {video}")
    salida.mkdir(parents=True, exist_ok=True)
    for viejo in salida.glob("slide-*.jpg"):
        viejo.unlink()
    ff = buscar_ffmpeg()
    cuadros = miniaturas(ff, video)
    if not cuadros:
        sys.exit("El video no tiene imágenes.")
    elegidos = momentos(cuadros) or [0]
    for k, i in enumerate(elegidos[:20], 1):
        t = (i + 0.5) / FPS
        destino = salida / f"slide-{k:02d}.jpg"
        subprocess.run([ff, "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", "scale='min(1080,iw)':-2", "-q:v", "3", str(destino)], check=False)
    hechos = sorted(salida.glob("slide-*.jpg"))
    print(f"listo: {len(hechos)} slides en {salida}")
    for h in hechos:
        print(" ", h.name)


if __name__ == "__main__":
    main()
