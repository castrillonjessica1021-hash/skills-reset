#!/usr/bin/env python3
"""Arma el carrusel: mete el texto (y las fotos, si hay) en el editor y lo deja listo para abrir.

    python armar.py datos.json carrusel.html [foto1.jpg foto2.jpg ... | carpeta-de-fotos]
                    [--letra-titulos archivo.ttf] [--letra-texto archivo.otf] [--logo logo.png] [--disenos carpeta]
"""
import base64, io, json, pathlib, sys, time
AQUI = pathlib.Path(__file__).resolve().parent.parent
FUENTE = {".ttf": "font/ttf", ".otf": "font/otf", ".woff": "font/woff", ".woff2": "font/woff2"}
EXT = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}

def foto(p):
    try:
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); im.thumbnail((1800, 1800))
        b = io.BytesIO(); im.save(b, "JPEG", quality=86)
        return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    except Exception:
        return f"data:{EXT[p.suffix.lower()]};base64," + base64.b64encode(p.read_bytes()).decode()

def carpetas_disenos(datos_json, explicita=None):
    """Dónde guarda sus diseños de referencia: Mi contenido/Carruseles/_mis-disenos (o la carpeta que le digan)."""
    out = [explicita] if explicita else []
    for p in [datos_json.parent, *datos_json.parents]:
        out.append(p / "_mis-disenos")
    casa = pathlib.Path.home()
    for doc in ("Documents", "Documentos", "OneDrive/Documents", "OneDrive/Documentos"):
        out.append(casa / doc / "Mi contenido" / "Carruseles" / "_mis-disenos")
    vistos, buenas = set(), []
    for c in out:
        if c and c.is_dir() and c.resolve() not in vistos:
            vistos.add(c.resolve()); buenas.append(c)
    return buenas

def mis_disenos(datos_json, explicita=None):
    """Sus diseños sacados de referencias (recetas .json). Las letras que traen como archivo van adentro del editor."""
    recs, ids = [], set()
    for c in carpetas_disenos(datos_json, explicita):
        for f in sorted(c.glob("*.json")):
            try:
                r = json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                print("este diseño no se pudo leer (revisa el JSON):", f.name); continue
            r.setdefault("id", f.stem)
            if r["id"] in ids or not isinstance(r.get("slides"), dict):
                continue
            for kk, fu in list((r.get("fuentes") or {}).items()):
                a = pathlib.Path(fu.get("archivo", "")) if fu.get("archivo") else None
                if a and not a.is_absolute():
                    a = f.parent / a
                if a and a.is_file() and a.suffix.lower() in FUENTE:
                    fu["data"] = f"data:{FUENTE[a.suffix.lower()]};base64," + base64.b64encode(a.read_bytes()).decode()
                fu.pop("archivo", None)
                if not fu.get("data"):
                    del r["fuentes"][kk]
            ids.add(r["id"]); recs.append(r)
    return recs

def main():
    if len(sys.argv) < 3: sys.exit("uso: python armar.py datos.json carrusel.html [fotos...]")
    datos = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    rutas, args, extra = [], sys.argv[3:], {}
    for flag in ("--letra-titulos", "--letra-texto", "--logo", "--disenos"):
        if flag in args:
            i = args.index(flag); extra[flag] = pathlib.Path(args[i + 1]); del args[i:i + 2]
    marca = datos.setdefault("marca", {})
    for flag, kk in (("--letra-titulos", "tit"), ("--letra-texto", "txt")):
        if flag in extra:
            f = extra[flag]; mime = FUENTE.get(f.suffix.lower())
            if not mime: print("esa letra no sirve (usa .ttf, .otf, .woff o .woff2):", f.name); continue
            marca.setdefault("letras", {})[kk] = {"nombre": f.stem, "data": f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()}
            marca["usarLetras"] = True
    if "--logo" in extra: marca["logo"] = foto(extra["--logo"]) if extra["--logo"].suffix.lower() != ".png" else "data:image/png;base64," + base64.b64encode(extra["--logo"].read_bytes()).decode()
    for a in args:
        p = pathlib.Path(a)
        rutas += sorted(x for x in p.iterdir() if x.suffix.lower() in EXT) if p.is_dir() else [p]
    malas = [r.name for r in rutas if r.suffix.lower() not in EXT]
    datos["fotos"] = [foto(r) for r in rutas if r.suffix.lower() in EXT][:12]
    datos["referencias"] = mis_disenos(pathlib.Path(sys.argv[1]).resolve(), extra.get("--disenos"))
    if str(datos.get("diseno", "")).startswith("ref:") and not any("ref:" + r["id"] == datos["diseno"] for r in datos["referencias"]):
        print("no encuentro ese diseño de referencia:", datos["diseno"], "(uso historias)"); datos["diseno"] = "historias"
    datos.setdefault("id", str(int(time.time())))
    datos.setdefault("diseno", "historias")
    base = (AQUI / "plantilla" / "editor.html").read_text(encoding="utf-8")
    js = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    a = base.index("/*DATOS*/") + len("/*DATOS*/"); b = base.index("/*FIN*/")
    out = pathlib.Path(sys.argv[2]); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(base[:a] + js + base[b:], encoding="utf-8", newline="\n")
    print(f"listo: {len(datos.get('slides', []))} slides, {len(datos['fotos'])} fotos -> {out}")
    if malas: print("no pude usar estas fotos (pásalas a JPG o PNG):", ", ".join(malas))

if __name__ == "__main__": main()
