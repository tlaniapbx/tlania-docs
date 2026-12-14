<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Texto a voz: mensajes de voz sintetizada

**Para qué sirve.** El texto a voz convierte un texto escrito en un mensaje hablado, sin tener que
grabarlo con su voz. Ejemplo: escribe «Nuestra oficina está cerrada por inventario. Vuelva a llamar
el lunes.» y la central lo dice a quien llama.

La central convierte el texto en voz **una sola vez, al guardarlo**, y lo guarda como una grabación
del sistema. Durante las llamadas solo reproduce ese audio: no necesita internet ni hace esperar a
quien llama.

**Dónde está.** PBX › Herramientas › Texto a voz, que abre la pantalla **Mensajes de voz
sintetizada**. También está en PBX › Configuración PBX › Aplicaciones › Mensajes de voz sintetizada.
Viene instalado de fábrica.

![PBX › Herramientas › Texto a voz](../img/pasos/texto-a-voz-00-menu.png)

En el menú de la izquierda, abra **PBX › Herramientas** y pulse **Texto a voz**. A la derecha se abre
el formulario del mensaje; al pie, el recuadro **Estado del motor**.

> **¿Qué es…?** El **motor de voz** es el programa que pone la voz al texto. Tlania trae **Piper**,
> que funciona dentro de la central, con una voz en español de México
> (`es_MX-ald-medium`), que es el motor por omisión. De forma opcional se puede usar **ElevenLabs**,
> un servicio en la nube que solo funciona con la clave de API de su propia cuenta.

## Paso a paso: crear un mensaje hablado

1. Abra **Mensajes de voz sintetizada** y pulse **Añadir**.
2. Escriba una **Descripción**, por ejemplo «Cierre por inventario». Con ese nombre aparece también en
   **Grabaciones del sistema**.
3. En **Motor** deje **Piper** y en **Voz** deje `es_MX-ald-medium`.
4. Escriba el mensaje en **Texto**.
5. En **Destino después de la reproducción** elija qué pasa al terminar el mensaje (por ejemplo,
   **Terminar llamada** › **Colgar**).
6. Pulse **Enviar**. La pantalla muestra un indicador mientras genera el audio; espere a que termine.

Después elija el mensaje como destino en una ruta entrante, un IVR o una condición horaria: aparece
en la lista de destinos como **Mensajes de voz sintetizada**. Ahí sí pulse **Aplicar Cambios**.

## Cómo comprobar que funciona

Abra **Aplicaciones › Grabaciones del sistema**: el mensaje aparece con su descripción. Ponga el
mensaje como destino de una prueba (por ejemplo, de una opción del IVR) y llame: debe oír el texto
con la voz elegida.

## Las opciones de la pantalla

![Mensajes de voz sintetizada, parte 1](../img/pbx/tts-01.png)

1. **Descripción.** El nombre de este mensaje. También es el nombre de su grabación del sistema.
2. **Motor.** El motor de voz que genera el audio: **Piper** (en la central) o **ElevenLabs (en la
   nube)**.
3. **Voz.** Las voces instaladas en la central para el motor elegido (con Piper, la única voz es la de
   español de México `es_MX-ald-medium`).
4. **Texto.** Lo que se dirá. Escríbalo como lo diría en voz alta, con frases cortas. Los saltos de
   línea y los espacios repetidos se unen en un solo espacio.
5. **Destino después de la reproducción.** A dónde sigue la llamada después del mensaje.

## Estado del motor

Al pie de la pantalla, el recuadro **Estado del motor** dice si el motor está listo para usarse:
**Piper** «Listo», el programa y el directorio de voces «encontrado», las **Voces** instaladas y el
**Convertidor de audio**. Si algo dice «no encontrado», los mensajes nuevos no se pueden generar:
avise al técnico.

## ElevenLabs (opcional)

ElevenLabs da voces más naturales, pero es un servicio externo de pago:

- El texto de cada mensaje sale de la central hacia los servidores de ElevenLabs, solo cuando usted
  guarda un mensaje con ese motor. Las llamadas nunca usan internet.
- Solo funciona con la **Clave de API** de su propia cuenta de ElevenLabs: Tlania no trae ninguna. El
  plan gratuito no permite uso comercial: la central de una empresa necesita un plan de pago.

Los ajustes se abren con el enlace **Ajustes de ElevenLabs**, en el recuadro **Estado del motor** o
junto al motor cuando elige ElevenLabs.

![Ajustes de ElevenLabs](../img/pasos/texto-a-voz-01-ajustes-elevenlabs.png)

- **Clave de API.** La clave de su cuenta. Es un campo de contraseña: la central la guarda en un
  archivo que solo ella puede leer y nunca la vuelve a mostrar. Déjelo vacío para conservar la clave
  guardada, o escriba otra para cambiarla; **Eliminar la clave guardada** la borra.
- **Voz predeterminada.** El identificador de una voz de su cuenta. Viene en blanco: mientras esté en
  blanco, ElevenLabs no se usa y los mensajes se generan con Piper.
- **Modelo.** Lista desplegable con los modelos de ElevenLabs; el de fábrica es `eleven_v4`.
- **Guardar ajustes** guarda los cambios y **Probar conexión** comprueba la clave con ElevenLabs.

Si ElevenLabs falla (por ejemplo, la clave ya no es válida o no hay internet), la central usa Piper.

Si no tiene cuenta, use **Piper**: no necesita nada más.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «La voz seleccionada no está instalada» | Elija otra voz de la lista **Voz**. |
| «El motor de voz tardó demasiado y se detuvo» | Acorte el texto o divídalo en dos mensajes. |
| «El programa del motor de voz no está instalado o no se puede ejecutar» | Avise al técnico: revise el **Estado del motor**. |
| «No hay una clave de API de ElevenLabs guardada» | Guarde la clave en los ajustes de ElevenLabs o use **Piper**. |

## Para el técnico

- Paquetes: `tlaniapbx-module-ttsprompts` (la pantalla) y `tlania-piper` (el programa, en
  `/usr/lib/tlania-piper/bin/piper`, y sus voces). Ambos vienen en la ISO.
- El audio queda en `/var/lib/asterisk/sounds/custom/ttsp-<código>.wav` (8000 Hz, 16 bits, mono) y se
  registra como grabación del sistema.
- La ruta del programa Piper, el directorio de voces, el programa `sox` y el tiempo máximo de síntesis
  se cambian en **Configuración avanzada**, sección «Mensajes de voz sintetizada». Normalmente se
  dejan como están.
- Las pantallas anteriores «Texto al habla» y «Motores de texto al habla» (paquete
  `tlaniapbx-module-tts`) ya no existen. Si una central actualizada tenía mensajes de ese módulo, esta
  pantalla ofrece **Importar mensajes del módulo anterior**.

---

[← Anterior](07-fax.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](11-aplicaciones-varias.md)
