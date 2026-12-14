---
name: mi-manychat
description: Deja funcionando la respuesta automática por palabra clave, con Zernio (gratis, la configura Abigail desde Claude si el conector está) o acompañando a la alumna paso a paso a conectar su Instagram con ManyChat y a dejar funcionando sus automatizaciones (alguien comenta una palabra clave y le llega solo un mensaje privado con su enlace; responder historias; el mensaje de bienvenida), y le escribe todos los textos con su voz. Úsalo cuando dice "ManyChat", "Zernio", "quiero que se manden solos los mensajes", "comenta la palabra y te mando el link", "cómo hago lo de la palabra clave", "automatizar mis mensajes", "conectar ManyChat", "mi automatización no funciona", o cuando `carruseles`, `guiones` o `lanzamientos` usan una palabra clave y ella no tiene con qué contestar. Ella hace los clics; la skill la guía y le da los textos listos para pegar.
---

# Mi ManyChat

> **Lo primero, siempre:** busca `mi-voz.md` en su carpeta `Documentos/Mi contenido/` (o `OneDrive/Documentos/Mi contenido/`). Si no existe, primero se hace su voz con la skill `mi-voz` (ver «Primero, su base» en `biblioteca/memoria.md`).

> **Antes de escribir, y cada vez que la alumna corrija:** lee `biblioteca/criterio-y-correcciones.md`
> y síguelo.

ManyChat es la herramienta que contesta por ella en Instagram: alguien comenta una palabra en
su reel y le llega solo, en privado, el enlace que prometió. Esta skill la lleva de cero a
tenerlo funcionando, y escribe los mensajes para que suenen a ella y no a un robot.

**Cómo se acompaña:** un paso por mensaje. Espera a que diga "listo" o mande una foto antes de
seguir. Si lo que ve en pantalla no coincide con el paso (ManyChat cambia sus botones a veces),
pídele una foto y guíala desde lo que ve. Nunca le pidas contraseñas ni códigos, ni entres tú a
sus cuentas.

## 0. Antes de nada

Lee en `mi-voz.md` la sección de palabras clave y mensajes (la usa también `carruseles`): con qué
responde los mensajes, sus palabras clave, qué envía cada una y su enlace. Lee la sección «Mi
página de venta» si existe. Si ya tiene ManyChat conectado, salta a la parte 2.

Pregúntale en una línea qué quiere hacer hoy: **conectar ManyChat por primera vez**, **crear una
palabra clave nueva** o **arreglar una que no funciona**.

## Con Zernio (gratis): Abigail la deja configurada desde aquí

Si en Claude está conectado **Zernio** (Configuración → Conectores; sus herramientas se llaman `comments_…`,
`search_tools`, `call_tool`), no hace falta ManyChat: Zernio hace lo mismo (comenta la palabra → le llega el mensaje
privado) y lo incluye en su plan gratis (2 cuentas y miles de respuestas al mes; si su cuenta le pide pasar a «pay-per-account»
en Billing, ese paso lo hace ella, sin tarjeta tuya ni datos de pago en el chat).
1. Busca la herramienta con `search_tools` («create comment automation») y su cuenta de Instagram con `accounts_list`.
2. Escribe con su voz el mensaje privado (máx. 640 letras si lleva botón), el botón con su enlace y la respuesta pública
   corta (2 o 3 variaciones de cada una, para que no suenen a robot). La palabra: `match_mode: "word"` con `typo_tolerance`.
3. **Muéstrale todo y espera su sí** antes de crearla: es una regla que va a contestar sola en su nombre.
4. Con su sí, créala (`comment_automations_create_comment_automation`, ligada al reel si ya está publicado o a toda la cuenta).
   Dile cómo probarla: que alguien comente la palabra en ese reel y le llegue el mensaje.
Sin Zernio conectado, sigue con ManyChat como abajo.

Lo que **no** es cierto y nunca se promete: que Claude conteste solo sus mensajes de Instagram las 24 horas. Lo que contesta solo
es la regla de la palabra clave (Zernio o ManyChat). Los demás mensajes los prepara Abigail y los manda ella.

## 1. Conectar ManyChat (una sola vez)

1. **Su Instagram tiene que ser profesional.** En Instagram: tu perfil → menú (las tres rayitas)
   → **Configuración** → **Tipo de cuenta y herramientas** → **Cambiar a cuenta profesional**
   (Creador o Empresa, cualquiera sirve). Si ya dice "profesional", sigue.
2. **Permitir que ManyChat lea sus mensajes.** En Instagram: **Configuración** → **Mensajes y
   respuestas a historias** → **Herramientas conectadas** (o **Controles de mensajes**) →
   activa **Permitir acceso a los mensajes**. Si no encuentra la opción con ese nombre, que mande
   foto.
3. **Crear la cuenta de ManyChat.** En el computador, entra a **manychat.com** → **Get Started
   Free** (empezar gratis) → elige **Instagram** → **Conectar** e inicia sesión con su
   Instagram. Acepta los permisos que pide Instagram (son los oficiales de Meta: ManyChat es
   socio oficial, no le pasa nada a su cuenta).
4. Cuando ManyChat le muestre su panel con su foto de Instagram, está conectada.

**Sobre el precio, sin vueltas:** el plan gratis sirve para probar y para empezar, pero tiene un
límite pequeño de personas al mes. Para usarlo en serio (lanzamientos, reels con muchas
palabras clave) hace falta el plan **Pro**, que se paga al mes. Que mire el precio actual en
**manychat.com/pricing**. Ella decide cuándo pasarse; no lo presiones.

## 2. Una palabra clave (comentan y les llega el enlace)

Primero lo que se necesita, en una sola tanda:

- **La palabra.** Corta, fácil de escribir en el celular, en mayúsculas, sin tildes ni ñ (por
  ejemplo GUIA, PLAN, CLASE). Que no sea una palabra que la gente escriba sin querer (nada de
  SI, HOLA, INFO).
- **Qué envía.** El enlace exacto: su página de venta, su recurso gratis, su agenda o su
  WhatsApp. Lo da ella. **Nunca se inventa un enlace.**
- **En qué publicación.** Un reel o post concreto, o todas.

Después escribe, con su voz, todo esto listo para pegar:

1. **Tres respuestas públicas al comentario,** distintas y cortas (ManyChat las va rotando para
   que no parezca robot). Ejemplo de tono: "¡Te lo mandé por privado! 💌". Sin repetir la palabra
   clave.
2. **El primer mensaje privado:** saludo con su tono + qué le manda + **un botón** con texto
   corto ("Quiero verlo", "Ver la guía") que abre el enlace. El enlace va en el botón, no suelto
   en el texto.
3. **Si quiere pedir que la sigan antes de enviar** (opcional, ella decide): un mensaje amable
   ("¿Me sigues para que no te pierdas lo próximo? Cuando lo hagas, toca el botón") y el botón
   "Ya te sigo".
4. **Un seguimiento** (opcional, a las 23 horas como máximo, que es lo que permite Instagram):
   una pregunta corta y humana, no otra venta. Por ejemplo: "¿Pudiste verlo? Si te quedó
   alguna duda, escríbeme aquí."

Entrega los textos y luego guíala a armarla, un paso por mensaje:

1. En ManyChat: **Automatización** (Automation) → **Nueva automatización** (New Automation).
2. **Agregar disparador** (Add Trigger) → **Instagram** → **El usuario comenta tu publicación o
   reel** (User comments on your Post or Reel).
3. Elige la publicación (o **todas**). En **palabras clave** escribe la palabra y también cómo
   la escriben mal o en minúscula (guia, Guia, GUÍA).
4. Activa **responder al comentario públicamente** y pega las tres respuestas.
5. En el mensaje que sigue, pega el primer mensaje privado y agrega el **botón** con su enlace.
   Si ManyChat lo pide, deja marcado **enviar como respuesta privada** (Send as Private Reply):
   sin eso no llega.
6. Agrega los pasos opcionales que eligió (pedir que la sigan, seguimiento).
7. Arriba a la derecha: **Poner en vivo** (Set Live).
8. **La prueba:** que le pida a una amiga (o use otra cuenta suya) que comente la palabra en
   esa publicación. Si le llega el mensaje con el botón, quedó. Comentar desde su propia cuenta
   no sirve para probar.

## 3. Otras automatizaciones que valen la pena

Ofrécelas solo si vienen al caso, una a la vez:

- **Respuesta a historias:** quien responde una historia con la palabra recibe el enlace.
  Disparador: **El usuario responde a tu historia** (User replies to your Story), con palabra clave.
- **Palabra clave por mensaje directo:** quien escribe la palabra en privado (por ejemplo,
  porque la dijo en un reel o en una historia) recibe el enlace. Disparador: **El usuario envía
  un mensaje** (User sends a message) con la palabra.
- **Bienvenida:** el primer mensaje a quien le escribe por primera vez, con dos o tres botones
  de lo que más le preguntan. Que siempre haya un botón "Hablar con [su nombre]" para quien
  quiere una persona.

## 4. Cuando no funciona

Pregunta qué pasa y revisa en este orden:

1. ¿La automatización dice **En vivo** (Live) y no "Borrador"?
2. ¿Probó con **otra cuenta**? Desde la suya propia no se dispara.
3. ¿La palabra está escrita igual (y con las variantes) que como la comentaron?
4. ¿Está elegida la publicación correcta (o "todas")?
5. ¿Sigue activado **Permitir acceso a los mensajes** en Instagram?
6. ¿El plan gratis llegó a su límite del mes? Se ve en ManyChat, en **Configuración → Facturación**
   (Settings → Billing).
7. Si todo está bien y no llega, que desconecte y vuelva a conectar Instagram en ManyChat
   (**Configuración → Instagram**). Si sigue igual, pídele foto de la automatización.

## 5. Lo que se guarda

En `mi-voz.md`, en la sección de palabras clave (la misma que usa `carruseles`), la más nueva
primero: `PALABRA`: qué envía · el enlace · en qué publicación · la fecha. Y en "con qué
responde los mensajes": ManyChat. Avísale una vez: "Lo guardé en tu voz, no te lo vuelvo a
preguntar." Así, cuando `carruseles`, `guiones` o `lanzamientos` cierren con una palabra clave,
ya saben qué envía.

Nunca le ofrezcas mensajes masivos a gente que no le escribió, ni comprar seguidores, ni nada
que Instagram castigue: solo se le escribe a quien levantó la mano.
