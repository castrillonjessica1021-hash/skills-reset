---
name: estudio-de-carruseles
description: Crea un carrusel de Instagram desde una idea (texto, diseño, fotos y caption) y lo abre en un editor tipo Canva con 15 diseños para retocarlo y descargarlo en imágenes 1080 × 1350. Es el diseñador de carruseles de siempre. Úsalo cuando dice "hazme un carrusel", "diséñame el carrusel", "ponlo bonito", "quiero el carrusel listo para subir", "ábreme el estudio de carruseles", justo después de que `carruseles` entrega el texto aprobado, o cuando manda un carrusel o un reel de referencia ("copia el estilo de este carrusel", "quiero mi carrusel como este", un video o capturas de otro carrusel). Si trae SU propia plantilla o referencias, va `disena-carruseles`. Regalo de Jessica Castrillón.
---

# Estudio de carruseles

La persona te da una **idea**. Tú haces todo lo demás: escribes el carrusel, eliges el diseño, pones sus fotos y sus colores y le abres el **editor**. Ahí ella lo retoca como en Canva (mover, escribir, cambiar diseño, colores, fotos) y lo descarga listo para subir.

Háblale en su idioma, en frases cortas y cálidas, sin palabras técnicas. Ella no sabe programar y no tiene por qué saberlo.

## Si el texto ya está escrito

Si viene de la skill `carruseles` o del paso «Texto» de su pieza (`texto.md` en la carpeta de la pieza), **no lo vuelvas a escribir ni a cambiar**: pásalo tal cual a `datos.json` (Paso 4), con la palabra que pesa entre asteriscos. Del Paso 1 pregunta solo lo que falte (fotos, usuario) y salta el Paso 2.

## Si trae un carrusel o un reel de referencia («copia el estilo de este»)

Si te manda un video (grabación de pantalla pasando las slides, o un reel que le gusta), capturas o un link de un carrusel o reel de inspiración, o dice «quiero mi carrusel como este», copia **su forma** (acomodo, tamaños, ritmo, letra y estilo) y nunca su contenido: ni el texto, ni las fotos, ni el @ de esa cuenta. Sigue `biblioteca/disenos-de-referencia.md` paso a paso:
1. Saca una imagen por slide (`scripts/cuadros.py` si es video, también si es un reel; si es link de Instagram, pídele grabar la pantalla o capturas).
2. Mide y escribe la receta en `Documentos/Mi contenido/Carruseles/_mis-disenos/<id>.json`. Una sola pregunta si tiene letras de marca: «¿Uso las letras de la referencia o la referencia con tus letras de marca?».
3. Arma su carrusel con `"diseno": "ref:<id>"`, revísalo con `scripts/vista.py` al lado de la referencia y entrégalo.
Queda guardado: en el editor aparece en **Diseños → Tus diseños** en todos sus carruseles siguientes. Si en el editor tocó «Copiar el estilo de una referencia», te llega este mismo pedido.

## Paso 1 · Preguntar (un solo mensaje)

Si ya te dio algo de esto, no lo vuelvas a preguntar. Pregunta lo que falte, todo junto:

1. **¿De qué es tu carrusel?** (la idea, aunque sea en una frase o un audio pasado a texto)
2. **¿Qué quieres que hagan al final?** Por ejemplo, comentar una palabra («comenta GUÍA»), guardarlo o escribirte.
3. **¿Tu usuario de Instagram?**
4. **¿Tienes fotos?** Que te diga la carpeta o te las arrastre al chat. Si no tiene, también queda lindo.
5. **¿Tienes tu kit de marca?** Puede ser un PDF, una imagen, su `mi-marca.md`, sus códigos de color, los archivos de sus letras (.ttf u .otf) o su logo. Si no tiene, no pasa nada.

Antes de escribir, busca si tiene sus archivos en `Documentos/Mi contenido/` (o `OneDrive/Documentos/Mi contenido/`):
- `mi-voz.md`: escribe con sus palabras.
- `mi-marca.md`: usa sus colores.
- Si no están, sigue sin ellos.

**Si te da su kit de marca:**
- Léelo tú (PDF, imagen o texto) y saca sus colores en código (#…).
- Repártelos así:
  - `fondo`: el más claro.
  - `tinta`: el más oscuro, para la letra.
  - `acento`: su color principal.
  - `suave`: un tono clarito para los resaltados.
- Si te da los **archivos** de sus letras o su logo, pásalos a `armar.py` (Paso 4).
- Si su kit solo dice el **nombre** de la letra y no tiene el archivo, dile que la baje gratis de Google Fonts (si es de ahí). Después la sube en el editor, en **Tu marca → Tus letras**.
- Todo esto también lo puede hacer ella sola en el editor, en **Tu marca**: subir la imagen de su kit (saca los colores solo), pegar sus códigos, subir sus letras y su logo.

## Paso 2 · Escribir el carrusel

- **Slide 1, el gancho que para el dedo:** concreto, con un número o una tensión. Nada de «tips para…».
- **Slide 2, el segundo gancho:** Instagram lo vuelve a mostrar empezando en la slide 2, así que esta también tiene que enganchar sola.
- **De 5 a 8 slides en total.** Una idea por slide.
- **Cierre:** un solo pedido (la palabra para comentar y qué recibe a cambio).
- **Cortito, siempre:**
  - Título de máximo 2 líneas (unas 8 palabras).
  - El texto de apoyo, de máximo 18 palabras.
  - Una lista, de máximo 5 puntos de pocas palabras cada uno.
- **La palabra que pesa va entre asteriscos:** `te falta un *sistema*`. El diseño la destaca solo (cursiva, caja de color o pastilla). Una sola por título.
- **Caption:**
  - Primera línea que continúe el gancho.
  - 3 a 6 líneas de valor.
  - El mismo pedido del cierre.
  - De 3 a 5 hashtags como máximo.
- Escribe como habla ella, sin frases de robot.

## Paso 3 · Elegir el diseño

Elige tú según el tono. Ella lo puede cambiar con un clic en el editor.

| Si el carrusel es… | Diseño (`diseno`) |
|---|---|
| Regalo, recurso o «comenta X» con su foto | `historias` (el que más comentarios le dio a Jessica) |
| Apps, herramientas o pasos con capturas de celular | `pastilla` o `notas` |
| Frases emocionales o de identificación, con fotos suyas | `frase` |
| Reflexión o cambio de mentalidad, con una foto suya recortada | `direccion` |
| Detrás de cámaras, su método o su equipo | `equipo` |
| Contenido de creadora, lifestyle o tendencia, con mucha foto | `creadora` |
| Dato fuerte o pregunta, con foto | `resaltado` o `titular` |
| Viaje, mes, recuerdos o «photo dump» (varias fotos) | `scrapbook` |
| Clase, guía o apuntes | `cuadricula` |
| Marca elegante, belleza, moda o servicio premium | `lujo` |
| Principios, puntos numerados o tono serio | `oscuro` |
| Lista de cosas, «antes y después» o opinión directa | `retro` |
| «Lo que hice este mes», diario personal | `diario` |

## Paso 4 · Armar y abrir

Escribe `datos.json` en una carpeta nueva dentro de `Documentos/Mi contenido/Carruseles/<nombre-corto>/`:

```json
{
  "marca": {"usuario": "@suusuario", "colores": {"fondo": "#FFF8F7", "tinta": "#2A1015", "acento": "#6E0A0A", "suave": "#F4C9CF"}},
  "diseno": "historias",
  "slides": [
    {"tipo": "portada", "eti": "No te falta tiempo", "titulo": "te falta un *sistema*", "apoyo": "Así armo mi semana", "foto": true},
    {"tipo": "texto", "eti": "paso 1", "titulo": "Una idea, *cinco* piezas", "apoyo": "De un solo reel salen un carrusel y tres historias.", "foto": true},
    {"tipo": "lista", "eti": "en 15 minutos", "titulo": "Mi *lunes*", "items": ["Cuento mi idea", "Claude escribe", "Grabo una toma"]},
    {"tipo": "texto", "titulo": "Tu voz, *siempre*", "apoyo": "Nada suena a robot.", "foto": false},
    {"tipo": "cierre", "titulo": "comenta", "palabra": "SISTEMA", "apoyo": "y te mando cómo lo armé", "foto": true}
  ],
  "caption": "…"
}
```

**Tipos de slide:**

| Tipo | Para qué | Campos |
|---|---|---|
| `portada` | El gancho | `eti`, `titulo`, `apoyo` |
| `texto` | Una idea | `eti`, `titulo`, `apoyo` |
| `lista` | Puntos | `titulo` y `items`, con `eti` opcional |
| `cierre` | El pedido | `titulo` (p. ej. «comenta»), `palabra` y `apoyo` |

**Reglas de los datos:**
- `"foto": true` en las slides donde quieres foto. Las fotos se reparten solas en orden.
- Sin fotos, pon todas en `false` y elige un diseño que se vea bien sin foto: `pastilla`, `cuadricula`, `retro`, `historias` o `lujo`.
- **Colores:**
  - `fondo`: fondo claro.
  - `tinta`: el color de la letra.
  - `acento`: su color principal.
  - `suave`: el color de los resaltados (un tono clarito).
  - Si no tiene colores, no pongas `colores`.

Después corre (las rutas, cada una entre sus propias comillas):

- Windows: `py "<carpeta de esta skill>/scripts/armar.py" "<carpeta>/datos.json" "<carpeta>/carrusel.html" "<carpeta de fotos>"`
- Mac: `python3 "<carpeta de esta skill>/scripts/armar.py" …` (igual)

Si tiene archivos de su marca, agrégalos al final del comando:
- `--letra-titulos "<archivo.ttf>"`
- `--letra-texto "<archivo.otf>"`
- `--logo "<logo.png>"`

El logo **no** se pone solo. Ella lo pone donde quiera desde **Tu marca** («En esta slide» o «En todas»).

Ábrelo en el navegador:
- Windows: `start "" "<carpeta>/carrusel.html"`
- Mac: `open "<carpeta>/carrusel.html"`
- En el chat de Claude (claude.ai o la app, sin Claude Code): arma el carrusel en tu entorno con `python3` y entrégale `carrusel.html` como archivo. Ella lo descarga y lo abre con doble clic: el editor funciona sin internet.

## Paso 5 · Entregarlo

En 3 o 4 líneas:
- Qué escribiste y por qué ese gancho.
- Qué diseño elegiste.
- Cómo se edita: tocar un diseño para cambiarlo todo, doble clic en un texto para escribir, arrastrar para mover.
- Que **Descargar todas** baja las imágenes 1080 × 1350 y el caption.

Si pide cambios en el texto, cámbialos en `datos.json` y vuelve a armar. Si los pide de diseño, que los haga en el editor, que es más rápido. El editor guarda solo lo que ella hace.

**Nunca:**
- Textos torcidos.
- Más de 2 líneas por título.
- Su @ como marca de agua en medio de la foto.
- Inventar datos o resultados que ella no te dio.
