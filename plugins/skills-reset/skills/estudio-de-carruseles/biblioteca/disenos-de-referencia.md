# Diseños de referencia: cómo copiar el estilo de un carrusel o de un reel

Ella te muestra un carrusel (o un reel) que le encanta y tú copias **cómo está hecho**, no **qué dice**. El resultado es una
«receta» (un `.json`) que el editor dibuja con SUS textos, SUS fotos y SUS colores, y que queda guardada para siempre
como «Tus diseños».

## Lo que se copia y lo que nunca

| Se copia (la forma) | Nunca (el contenido) |
|---|---|
| Dónde va cada cosa y de qué tamaño | Su texto, sus frases, sus títulos |
| El ritmo: cuánto aire hay entre título, línea y texto | Sus fotos, su cara, sus productos |
| El tipo de letra (la misma o la más parecida) | Su @, su logo, su marca de agua |
| Cómo resalta (cursiva, caja, pastilla, marcador) | Sus colores exactos: van los de ella |
| Las formas: líneas, marcos, tarjetas, números grandes | |

Si la referencia es de una cuenta conocida, igual se copia solo la forma. El diseño es inspiración; la voz es de ella.

## 1 · Sacar las slides

- **Video** (grabación de pantalla pasando las slides): `py "<skill>/scripts/cuadros.py" "<video>" "<carpeta>/cuadros"`
  (Mac: `python3`). Deja `slide-01.jpg`, `slide-02.jpg`… una por slide. Míralas todas.
  Si dice que no encuentra ffmpeg, pídele capturas.
- **Reel de inspiración** (un video donde la persona habla o se mueve): el mismo comando. Si ve que todo se mueve, saca
  `cuadro-01.jpg`, `cuadro-02.jpg`… (uno cada 1,5 segundos). De un reel copias **sus textos en pantalla**: la letra, el
  tamaño, dónde van, el color, cómo resalta, si van en caja o con sombra, y el ambiente (foto a sangre, oscuro, claro).
  Con eso armas un carrusel que se sienta igual: normalmente su foto a sangre con el texto donde lo ponía el reel.
  Si quiere un reel editado así, eso es de AskCut, no de esta skill.
- **Capturas**: míralas directo.
- **Link de Instagram**: Instagram no deja bajarlo. Pídele en una frase: «Grábame la pantalla pasando las slides, o
  mándame una captura de cada una».
- Si salen slides repetidas o falta una, dile cuál ves y sigue con las que hay.

## 2 · Medir

En cada slide, mide sobre un lienzo de **1080 × 1350** (si la captura trae la barra del celular, mide solo la slide):

- La **posición** (x, y) y el **ancho** de cada texto, y su **tamaño** de letra en px (alto de una mayúscula × 1,4 ≈ tamaño).
- Qué es cada texto: etiqueta chiquita arriba (`eti`), título (`titulo`), texto de apoyo (`apoyo`), número de paso
  (`paso`), lista (`lista`), palabra del cierre (`palabra`), usuario (`usuario`), «2/5» (`numtot`).
- **La letra**: elige la más parecida de las del editor (tabla abajo). Si es otra y tienes el archivo (Génesis Estudio
  trae muchas en `skills/askcut/fuentes/`, o se baja gratis de Google Fonts si es de ahí), cópiala a
  `_mis-disenos/letras/` y úsala con `fuentes` (abajo).
- **El fondo**: color liso, cuadrícula, foto completa con velo, o foto en un recuadro.
- **Los colores, por su papel**: qué es el fondo, qué la letra, qué el color que resalta. Después se traducen a los de ella.

Arma los cuatro tipos de slide: `portada`, `texto`, `lista` y `cierre`. Si la referencia no tiene alguno, invéntalo
con las mismas reglas (misma letra, mismos márgenes, mismo resaltado).

## 3 · Preguntar UNA cosa

Si ella tiene sus letras de marca (archivos o `mi-marca.md`):
«¿Uso las letras de la referencia o la referencia con tus letras de marca?» (opciones: «Las de la referencia»,
«Con mis letras»). Si no tiene, usa las de la referencia sin preguntar.

## 4 · Escribir la receta

Guárdala en `Documentos/Mi contenido/Carruseles/_mis-disenos/<id>.json` (crea la carpeta). `armar.py` la encuentra
sola (también sirve `--disenos "<carpeta>"`). En el `datos.json` del carrusel pon `"diseno": "ref:<id>"`.

```json
{
  "id": "guia-en-bloque",
  "nombre": "Guía en bloque",
  "letras": "referencia",
  "fuentes": {"mont-b": {"nombre": "Montserrat ExtraBold", "archivo": "letras/Montserrat-ExtraBold.ttf", "peso": 800}},
  "slides": {
    "portada": {"fondo": {"color": "tinta"}, "piezas": [ … ]},
    "texto":   {"fondo": {"color": "tinta"}, "piezas": [ … ]},
    "lista":   {"fondo": {"color": "tinta"}, "piezas": [ … ]},
    "cierre":  {"fondo": {"color": "tinta"}, "piezas": [ … ]}
  }
}
```

- `id`: corto, sin espacios. `nombre`: como lo verá ella en el editor (nunca el @ de la otra cuenta).
- `letras`: `"referencia"` o `"marca"` (su respuesta del paso 3). Con `"marca"`, los títulos usan su letra de títulos y
  los textos su letra de textos; las cursivas y letras a mano de la referencia se quedan (son parte del estilo).
- `fuentes` (opcional): letras que no están en el editor. `archivo` relativo a la carpeta `_mis-disenos`.

### Colores (siempre por su papel, nunca el color de la otra cuenta)

`fondo` (su claro) · `tinta` (su oscuro) · `acento` (su principal) · `suave` (su resaltado clarito) · `blanco` ·
`negro` · `crema` · `tinta-suave` · `acento-oscuro` · `acento-claro`.
Referencia de fondo oscuro → `"fondo": {"color": "tinta"}` y letra `"fondo"`. Referencia clara → al revés.

### Fondo

- `{"color": "fondo"}` liso · `{"color": "fondo", "patron": "cuadros"}` (o `puntos`, `renglones`, `grano`)
- `{"foto": true, "velo": "abajo", "colorSinFoto": "tinta"}`: su foto a sangre (velo `abajo`, `arriba`, `todo`, `ambos`)

### Piezas

Todas con `x`, `y`, `w` en px del lienzo 1080 × 1350.

| `t` | Para qué | Campos |
|---|---|---|
| `texto` | Un texto | `rol` (`eti`, `titulo`, `apoyo`, `palabra`, `usuario`, `paso`, `num`, `numtot`), `size`, `font`, `color`, `align`, `upper`, `ls` (espaciado, 0.05), `lh`, `h` (alto máximo: se achica para caber), `anclar` (`abajo`/`centro` dentro de `h`), `resalta`, `cinta` (color de fondo detrás del texto), `sombra` (`suave`) |
| `lista` | Los puntos de una slide `lista` | `h` (alto total), `alto` (alto de cada punto), `gap`, `vineta` (`numero`, `punto`, `check`, `nada`), `fontNum`, `sizeNum`, `anchoNum`, `colorVineta` (en fondo oscuro, un color claro como `suave` o `blanco`), `tarjeta` (color de la caja), `borde`, `radio`, `font`, `size`, `color` |
| `foto` | Su foto en un recuadro | `h`, `radio`, `marco` (px de borde blanco), `polaroid`, `forma` (`arco`), `bn`, `rot`, `otra` (la foto siguiente) |
| `forma` | Líneas, cajas, decoraciones | `k` (`rect`, `linea`, `bola`, `chispa`, `estrella`, `corazon`, `flecha`, `circulo`, `subrayado`, `cinta`, `cursor`…), `h`, `color`, `radio`, `trazo`, `op`, `rot` |
| `sticker` | Un emoji | `ch`, `size` |

- `resalta` (la palabra entre `*asteriscos*` de su texto): `{"tipo": "cursiva", "font": "elei", "color": "suave", "escala": 1.3}`
  · `{"tipo": "caja", "fondo": "suave"}` · `{"tipo": "pastilla", "fondo": "suave"}` · `{"tipo": "marcador", "fondo": "suave"}`
  · `{"tipo": "color", "color": "acento"}`. La cursiva queda en minúscula aunque el título vaya en mayúsculas.
- `seguir: 30`: la pieza va 30 px debajo de lo anterior (así el ritmo se mantiene si el título sale de 1 o de 3 líneas).
  Úsalo en la línea, el apoyo y la lista que van debajo del título.
- `soloConFoto` / `soloSinFoto`: la pieza aparece solo si esa slide tiene (o no) foto.
- `paso` cuenta desde la slide 2 (01, 02…); `num` es el número de la slide; `numtot` es «02/05».

### Letras del editor (`font`)

| Clave | Letra | Parecida a… |
|---|---|---|
| `tit` | Inter Tight Black | títulos gruesos sin serifa (Montserrat Black, Helvetica Bold) |
| `tit2` | Inter Tight ExtraBold | ídem, un poco menos gruesa |
| `mod` | DM Sans ExtraBold | redondeadas y modernas (Poppins, Montserrat) |
| `txt` | DM Sans SemiBold | texto de apoyo sin serifa |
| `rev` / `revi` | DM Serif Display / cursiva | serifas de revista (Playfair) |
| `ele` / `elei` | Instrument Serif / cursiva | serifas finas elegantes, cursivas delgadas |
| `cla` | Bodoni Moda | moda, lujo |
| `con` | Anton | condensadas altas (Bebas, Oswald) |
| `glo` | Gloock | serifa gruesa con carácter, números grandes |
| `mano` / `marc` | Caveat / Kalam | escritas a mano, marcador |

## 5 · Revisar y entregar

1. `armar.py` como siempre. Después `py "<skill>/scripts/vista.py" "<carpeta>/carrusel.html"`: deja `vista.png` con
   todas las slides juntas. **Mírala al lado de la referencia** (sin la vista, ábrelo tú y revisa el editor). Que no
   haya textos encima de otros, cortados, torcidos o de más de 2 líneas. Corrige la receta y vuelve a armar.
2. Entrégalo con el editor abierto. En 2 líneas: qué copiaste («el número grande, la cursiva rosa y la línea fina») y
   que quedó guardado en **Diseños → Tus diseños** para sus próximos carruseles.
3. Si pide un cambio de diseño («más aire», «el título más grande»), cambia la receta y vuelve a armar: así queda
   arreglado para siempre, no solo en este carrusel.
