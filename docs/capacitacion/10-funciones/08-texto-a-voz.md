<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Texto a voz

**Para qué sirve.** El texto a voz convierte un texto escrito en un mensaje hablado, sin tener que
grabarlo con su voz. Ejemplo: escribe «Nuestra oficina está cerrada por inventario; vuelva a llamar
el lunes» y la central lo dice a quien llama.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Texto al habla.

> **Paquete opcional.** Texto al habla viene en el paquete opcional `tlaniapbx-module-tts`, que la ISO
> no incluye y que en esta versión todavía no se puede instalar (vea «Para el técnico»). Una central
> que ya la tenía la conserva al actualizar.
>
> **Se va a sustituir.** Este módulo es deuda técnica: se cambiará por otro en una versión
> posterior de Tlania. Úselo si ya lo tiene; para mensajes nuevos, prefiera grabarlos en
> **Grabaciones del sistema**.

## Paso a paso: crear un mensaje hablado

1. Abra **Texto al habla** y agregue uno nuevo.
2. Escriba una **Descripción**, por ejemplo «Cierre por inventario».
3. Elija el **Motor** (el programa que pone la voz).
4. Escriba el mensaje en **Texto**.
5. En **Destino** elija qué pasa al terminar el mensaje (por ejemplo, **Terminar llamada**).
6. Pulse **Enviar** y después **Aplicar Cambios**.

## Las opciones de la pantalla

![Texto a voz, parte 1](../img/pbx/tts-01.png)

1. **Descripción.** Un nombre para reconocer este mensaje.
2. **Motor.** El motor de texto a voz que leerá el texto (se configuran en «Motores de texto al habla»).
3. **Texto.** Lo que se dirá. Escríbalo como lo diría en voz alta, con frases cortas.
4. **Destino.** A dónde sigue la llamada después del mensaje.

## Para el técnico

El paquete opcional es `tlaniapbx-module-tts`. En Tlania 0.1.0-alpha.5 todavía no está publicado en
el repositorio: `sudo apt install tlaniapbx-module-tts` responde que el paquete «no tiene un
candidato para la instalación». El programa de voz Festival sí se puede instalar y encender
(vea [Festival](10-festival.md)), pero no agrega estas pantallas.

---

[← Anterior](07-fax.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](09-motores-de-texto-a-voz.md)
