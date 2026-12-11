<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Antispam y redes que pueden enviar

**Para qué sirve.** Apartar el correo basura (spam) y decidir qué equipos pueden enviar correo a
otras empresas a través de la central.

**Dónde está.** Correo Electrónico › Antispam y Correo Electrónico › Relay.

## Antispam

Arriba hay un interruptor para encenderlo y un nivel del 1 al 10: con el nivel 1 se atrapa más spam,
pero también se marca por error más correo bueno; con el 10 se atrapa menos spam y se equivoca menos. Si no está seguro, deje el nivel que trae (de fábrica, el 1).

![Antispam](../../manual/img/ui/correo/08-antispam.png)

1. **Guardar.** Aplica los cambios.
2. **Qué hacer con el spam.** *Marcar asunto* le agrega un texto al asunto; *Capturar spam* lo
   aparta.
La imagen se tomó con *Capturar spam*, por eso solo lleva los recuadros 1 y 2. Con *Marcar asunto* aparece además el campo **Texto del asunto**, que no se ve en la imagen: escriba, por ejemplo, `[SPAM]`. Es obligatorio si eligió marcar el asunto; si eligió capturar el spam, el campo se oculta y no se usa. Con *Capturar spam* aparece otra lista, **Eliminar el spam anterior a**, para borrar solo el spam guardado con más de una semana, dos semanas o un mes.

> **Nota.** En la 0.1.0-beta.1, para apagar el antispam con *Marcar asunto* elegido, el **Texto del
> asunto** también debe estar lleno: deje el que tenga y pulse **Guardar**. La versión siguiente ya no
> lo pide al apagarlo.

## Relay

**¿Qué es el relay?** Permitir que un equipo use la central para enviar correo a direcciones de
otras empresas. Por seguridad, solo la propia central puede hacerlo de fábrica.

![Redes con permiso de relay](../../manual/img/ui/correo/06-relay.png)

1. **Redes permitidas.** Una por línea, como `192.0.2.0/24` (toda la red de la oficina; use la de su red).
   `127.0.0.1/32` es la propia central; no la borre.
2. **Aplicar cambios.** Púlselo.

> **Importante.** No agregue redes de internet ni `0.0.0.0/0`: cualquiera podría usar su central para
> enviar spam y su dominio terminaría en listas negras.

---

[← Anterior](03-vacaciones.md) · [Inicio](../README.md) · [Correo electrónico](00-correo.md) · [Siguiente →](05-smtp-remoto.md)
