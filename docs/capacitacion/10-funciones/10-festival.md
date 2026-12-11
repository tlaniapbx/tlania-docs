<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Festival

**Para qué sirve.** Festival es un programa de **texto a voz**: lee en voz alta un texto escrito. Esta
pantalla lo enciende o lo apaga. Lo usan los técnicos que arman mensajes hablados a mano en el plan de
marcación; la oficina, en el día a día, no la necesita.

**Dónde está.** PBX › Herramientas › Festival.

> **Importante.** La ISO de Tlania 0.1.0-beta.1 **no instala** el programa Festival. Para mensajes
> hablados no lo necesita: use [Texto a voz: mensajes de voz sintetizada](08-texto-a-voz.md), que
> viene instalado y trae voces en español de México. Esta página sirve para saber qué ve y qué tiene
> que hacer el técnico si aun así quiere usar Festival.

## Lo que se ve sin Festival

![Festival no está instalado](../img/pasos/festival-00-no-instalado.png)

1. **Aviso.** «Festival no está instalado. Instale el paquete festival para usar texto a voz.» Es lo
   normal en una central recién instalada. Pida al técnico que instale el paquete (vea «Para el
   técnico»).

## Paso a paso: encender Festival

**Paso 1.** Con el paquete ya instalado, abra la pantalla.

![Pantalla de Festival](../img/pasos/festival-01-pantalla.png)

1. **Festival.** La opción en el menú, dentro de **Herramientas**.
2. **Estado.** El interruptor: **No** apagado, **Sí** encendido.

**Paso 2.** Pulse el interruptor. No hace falta **Aplicar Cambios**.

![Festival activado](../img/pasos/festival-02-activado.png)

1. **Mensaje.** «Festival ha sido activado exitosamente».
2. **Estado.** El interruptor queda en **Sí**. Para apagarlo, púlselo otra vez («Festival ha sido
   desactivado exitosamente»).

> **Importante.** En esta versión el interruptor solo responde si pulsa su **esquina izquierda** (sobre
> el círculo cuando está en **No**). Si lo pulsa en el centro, no pasa nada. Fíjese en que cambie a
> **Sí** y en que aparezca el mensaje.

## Para el técnico

- Instale el programa con `sudo apt install festival` y recargue la página. El repositorio de la ISO
  no lo trae: hace falta tener configurados los repositorios de Debian.
- Al encenderlo, Tlania arranca el servicio `festival.service`, que solo atiende a la propia central,
  con su archivo `/etc/tlania/festival/tlania.scm`. Compruébelo con `systemctl is-active festival`.
- La aplicación `Festival()` de Asterisk no se carga hasta que exista `/etc/asterisk/festival.conf`;
  mientras no exista, `asterisk -rx "module show like festival"` dice «Not Running».
- La voz que trae el paquete es en inglés. Para español instale además una voz en español (por ejemplo
  `festvox-ellpc11k`) y pruébela antes de usarla con clientes; en el laboratorio de esta guía solo se
  probó encender y apagar el servicio.

---

[← Anterior](08-texto-a-voz.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](11-aplicaciones-varias.md)
