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

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Mensajes de voz sintetizada. Viene instalado
de fábrica.

> **¿Qué es…?** El **motor de voz** es el programa que pone la voz al texto. Tlania trae **Piper**,
> que funciona dentro de la central, con dos voces en español de México (`es_MX-ald-medium` y
> `es_MX-claude-high`). De forma opcional se puede usar **ElevenLabs**, un servicio en la nube.

## Paso a paso: crear un mensaje hablado

1. Abra **Mensajes de voz sintetizada** y pulse **Añadir**.
2. Escriba una **Descripción**, por ejemplo «Cierre por inventario». Con ese nombre aparece también en
   **Grabaciones del sistema**.
3. En **Motor** deje **Piper** y en **Voz** elija una de las dos voces.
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

![Texto a voz, parte 1](../img/pbx/tts-01.png)

1. **Descripción.** El nombre de este mensaje. También es el nombre de su grabación del sistema.
2. **Motor.** El motor de voz que genera el audio: **Piper** (en la central) o **ElevenLabs (en la
   nube)**.
3. **Texto.** Lo que se dirá. Escríbalo como lo diría en voz alta, con frases cortas. Los saltos de
   línea y los espacios repetidos se unen en un solo espacio.
4. **Destino después de la reproducción.** A dónde sigue la llamada después del mensaje.

La imagen es de una versión anterior de esta pantalla. La pantalla actual tiene además el campo
**Voz**, entre **Motor** y **Texto**: las voces instaladas en la central para el motor elegido.

## Estado del motor

Al pie de la pantalla, el recuadro **Estado del motor** dice si el motor está listo para usarse:
**Piper** «Listo», el programa y el directorio de voces «encontrado», las **Voces** instaladas y el
**Convertidor de audio**. Si algo dice «no encontrado», los mensajes nuevos no se pueden generar:
avise al técnico.

## ElevenLabs (opcional)

ElevenLabs da voces más naturales, pero es un servicio externo de pago:

- El texto de cada mensaje sale de la central hacia los servidores de ElevenLabs, solo cuando usted
  guarda un mensaje con ese motor. Las llamadas nunca usan internet.
- Necesita una cuenta y su **Clave de API**, que se guarda en los ajustes de ElevenLabs de esta
  pantalla. El plan gratuito no permite uso comercial: la central de una empresa necesita un plan de
  pago.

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

[← Anterior](07-fax.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](10-festival.md)
