# Primero, su base (Génesis Estudio)

Todo sale de su voz. **Antes de cualquier otra cosa, busca `mi-voz.md`.** Vive en su carpeta de contenido:
`Documentos/Mi contenido/` (en Windows con OneDrive, `OneDrive/Documentos/Mi contenido/`), junto con `mi-marca.md`
(su marca, de la skill `branding`) y `mis-piezas.md` (sus piezas y cómo le fue).

- **Si no existe `mi-voz.md`, no sigas con la pieza.** Dile en una frase que primero hacen su voz (unos 10 minutos de
  preguntas fáciles) porque de ahí sale todo, y corre la skill `mi-voz`. Cuando quede, vuelve a lo que pidió.
- **Si existe, úsalo y no se lo vuelvas a pedir.**
- Todo lo que entregues que sea un archivo suyo va en esa misma carpeta (cada reel en `Mis reels/<nombre>/`, cada
  carrusel en `Carruseles/<tema>/`, cada secuencia en `Historias/<tema>/`). Así el guion, la edición y lo que publica
  quedan conectados y nada se adivina.

# Memoria: mis piezas

Las skills no recuerdan nada de un chat a otro. La memoria de la alumna es un archivo suyo,
`mis-piezas.md`, que vive junto a `mi-voz.md`. Ahí queda cada pieza que hace y cómo le fue.

Sin esto, cada chat empieza de cero: se repiten temas, se repiten entradas, y nunca se sabe qué
le funciona a ELLA.

## Antes de escribir

Si existe `mis-piezas.md`, léelo. Sirve para:

- No repetir un tema o una entrada de las últimas dos semanas.
- Saber qué familia de entrada, qué formato, qué tema y qué pilar le han pasado su mediana.
- Saber qué formatos le funcionan a ELLA (ver "Qué formatos me funcionaron" abajo).
- **Series:** si la pieza es una parte, un episodio o un día de algo, lee la sección «## Mis series» de `mis-piezas.md` y
  sigue lo que dice cada episodio y lo que se prometió. Si el episodio anterior no está anotado, pregúntale de qué fue
  antes de escribir una línea y anótalo ahí. **Nunca inventes de qué fue algo que ella hizo.**

Si no existe, sigue normal. No se le exige para trabajar.

## Al entregar

Después de la pieza y de las tres líneas de criterio, la pieza queda anotada en `mis-piezas.md`,
con esta fila:

```
| Fecha | Formato | Idea en una frase | Tema | Trabajo | Pilar | Entrada (familia) | Estado | Resultado |
```

- **Formato:** el tipo de pieza (reel hablado, voz en off, carrusel, foto con una línea, clip
  corto, historias) y, si usó uno de los formatos con estructura probada, su nombre después de
  un punto: "Reel hablado · Lo que se confunde". Siempre el mismo nombre, para poder contarlos.
- **Tema:** de qué habla; uno de sus 3 a 5 temas de `mi-voz.md`.
- **Trabajo:** autoridad, trama, personalidad o señal (ver `planificar-contenido`).
- **Pilar:** Branding, Engagement o Venta.
- **Estado:** idea, guion listo, grabado, publicado.
- **Resultado:** se llena después, como múltiplo de su mediana (0,6 · 1,2 · 2,0). Ver `medicion.md`.

Si su `mis-piezas.md` es de antes, no se reescriben las filas viejas: se agregan las columnas que falten y se sigue.
"Pilar (tema)" se lee como Tema, y "Para qué" se lee como Pilar (descubrimiento es Branding, confianza es Engagement,
venta es Venta). Si en "Pilar" ya dice branding, engagement o venta, queda igual.

Cómo se guarda:

- **Si trabaja en una carpeta:** agrega tú la fila a `mis-piezas.md`. Si el archivo no existe,
  créalo con el encabezado de arriba.
- **Si trabaja en la app de Claude:** no le entregues la fila suelta para que la pegue. Entrégale
  el archivo `mis-piezas.md` **completo y actualizado**, como archivo para descargar: todo lo que
  ya tenía, sin quitar ni resumir nada, más la fila nueva. Si todavía no tiene el archivo, créalo.
  Y dile, en una línea y siempre igual: "Descarga este archivo y reemplaza el `mis-piezas.md` de
  tu proyecto." Si no puedes generar el archivo, entrégalo entero en un solo bloque para copiar.
- Si usa un tablero (Notion, La Ofi), los mismos datos van en su calendario.

La misma regla vale para `mi-voz.md` y para cualquier archivo suyo que una skill cambie: se le
devuelve entero y listo para reemplazar, nunca un pedazo para que ella lo acomode.

## Qué formatos me funcionaron

Cuando la alumna pregunta "qué formatos me funcionaron", o una skill tiene que recomendar un
formato, se cuenta desde `mis-piezas.md`: por cada formato con nombre, cuántas piezas tiene con
Resultado y la mediana de esos resultados (el múltiplo del medio). Se entrega así:

| Formato | Piezas medidas | Su resultado del medio | Qué dice |
|---|---|---|---|

- **Con 3 o más piezas medidas, manda su historial** por encima de la guía general de
  los formatos: si le da 1,5 o más, es de su 70; si le da menos de 0,75 con ángulos distintos,
  se pausa y se dice por qué.
- **Con 1 o 2 piezas**, es una pista, no una conclusión. Antes de descartar un formato se
  cambia el ángulo y se vuelve a probar: una pieza baja no juzga la estructura.
- Un reel sin voz se compara con su mediana de reels sin voz, no con la de reels hablados.

## Si no encuentras sus archivos

Si trabaja en la app de Claude y no aparecen ni `mi-voz.md` ni `mis-piezas.md`, lo más probable
es que abrió el chat fuera de su proyecto. Antes de preguntarle todo otra vez, díselo: "No veo tu
`mi-voz.md`. ¿Abriste este chat dentro de tu proyecto? Si sí, falta subir el archivo; si no,
ábrelo ahí y seguimos." Si prefiere seguir en ese chat, trabaja con lo que te dé, sin exigirlo.

## Y qué sigue

Cierra siempre con una línea que diga el siguiente paso y la skill que lo hace. Una sola
opción, la que corresponde, no un menú.

## Lo que no se guarda

Nombres ni datos personales de sus clientas. Frases textuales sí, sin nombre.

# La obra: cada pieza tiene su expediente (solo en Claude Code)

Cada reel, carrusel o secuencia de historias vive en su carpeta con un `expediente.json`. El comando es
`EDITOR pieza …` (EDITOR = `askcut/scripts/editor.py`, como lo explica la skill `askcut`). Es instantáneo.

- **Al empezar una pieza nueva:** `pieza nueva --tipo reel|carrusel|historias --titulo "…"` (con `--pilar Engagement|Venta|Branding`, los tres pilares de la casa; `--grabar` y
  `--publicar` si se saben). Si la pieza ya existe, `pieza` las lista y `pieza ver N` da su tarjeta.
- **La tarjeta manda:** dice quién sigue, la única skill que se carga, los archivos que se leen y LA pregunta que se le hace.
  No leas más, no vuelvas a preguntar lo que ya está ahí.
- **Al entregar algo:** guárdalo con el nombre que pide la tarjeta, `pieza listo N`, y hazle su pregunta sin que ella la pida
  (en un guion: «¿Te lo mando a Notion?»). Con su respuesta: `pieza firma N`, `pieza cambio N --nota "…"` o
  `pieza firma N --saltar`. Nunca firmes por ella.
- **Una idea suelta:** `pieza idea --que "…"`. **Una fecha:** `pieza agenda --fecha AAAA-MM-DD --hora "7:00 p.m." --que "…"`.
- **Su día o «¿qué hizo mi equipo?»:** `pieza reporte`.
- Si dice «después» o «sigo en el chat», para ahí: queda guardado y se retoma igual.
- En el chat de Claude (sin carpetas) no hay expediente: entrega y di en una línea qué sigue.
