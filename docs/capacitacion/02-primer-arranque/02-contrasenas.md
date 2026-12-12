<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Contraseñas

Las ventanas de este paso están en inglés. Todas funcionan igual: escriba en el campo y pulse
**Intro** (el botón **Aceptar** ya está marcado). Lo que escribe no se ve.

> **Importante.** Estas dos contraseñas solo pueden llevar letras sin acentos, números, espacios y
> estos signos: `. @ = _ ! -`. No use la **ñ**, acentos ni otros signos como `#`, `$` o `%`. Si
> escribe un carácter no permitido, aparece un aviso en inglés («…may only contain alphanumeric
> characters…») y la ventana vuelve a pedir la contraseña. Si las dos veces no coinciden, aparece
> «Password and confirmation do not match!» y se piden las dos otra vez.

## Paso 2. Contraseña de la base de datos

La central guarda su configuración en una base de datos llamada **MariaDB**. Su contraseña la usa el
propio sistema; usted casi nunca la necesitará, pero guárdela.

![Contraseña de MariaDB](../img/primer-arranque/02-clave-base-de-datos.png)

1. **Ventana «Tlania password configuration (Screen 1 of 4)».** Explica que la base de datos necesita
   una contraseña maestra.
2. **Campo «Please enter your new MariaDB root password».** Escriba la contraseña de la base de datos.
3. **Botón Aceptar.** Pulse **Intro**.

## Paso 3. Repetir la contraseña de la base de datos

![Confirmación de la contraseña de MariaDB](../img/primer-arranque/03-clave-base-de-datos-repetir.png)

1. **Ventana «Screen 2 of 4».** Pide confirmar la contraseña.
2. **Campo «Please (re)confirm your new MariaDB root password».** Escriba la misma contraseña.
3. **Botón Aceptar.** Pulse **Intro**.

## Paso 4. Preparación de las bases de datos

![Preparación de las bases de datos](../img/primer-arranque/04-preparando-bases-de-datos.png)

1. **Ventana «Status».** Tlania crea las bases de datos de sus módulos (en la imagen, la del correo
   web). No pulse nada.

Antes de esta ventana pasan otras ventanas «Status» de unos segundos, por ejemplo «The password for
MariaDB was successfully changed!» (la contraseña quedó guardada) y un aviso que empieza con «Applying MariaDB
script…» (se está preparando la base de datos). Tampoco hay que pulsar nada.

![Contraseña de MariaDB cambiada](../img/primer-arranque/03b-mariadb-cambiada.png)

1. **Ventana «Status».** Dice «The password for MariaDB was successfully changed!»: la contraseña
   quedó guardada. No pulse nada.

<!-- CAPTURA PENDIENTE: ventana «Status» «Applying MariaDB script …» (dura un par de segundos) -->

## Paso 5. Contraseña del administrador web (admin)

Esta es la contraseña más importante para el día a día: con ella entra a la **interfaz web** de
Tlania como usuario **admin**, y también a la configuración de la PBX.

![Contraseña del usuario admin](../img/primer-arranque/05-clave-admin.png)

1. **Ventana «Screen 3 of 4».** Explica que la contraseña del usuario **admin** sirve para la
   página web de Tlania (Tlania Web Login) y para la PBX (TlaniaPBX).
2. **Campo «Please enter your new password for TlaniaPBX 'admin'».** Escriba la contraseña de admin.
3. **Botón Aceptar.** Pulse **Intro**.

Si la contraseña es fácil de adivinar (una palabra común o una secuencia como `admin123`), aparece la
ventana «Warning» con el texto «Password Check: … Continue anyway?». Elija **No** para escribir otra
contraseña (lo recomendado) o **Sí** para quedarse con la que escribió.

![Aviso de contraseña débil](../img/primer-arranque/05b-aviso-clave-debil.png)

1. **Ventana «Warning».** Dice «Password Check» y el motivo por el que la contraseña es débil, y
   pregunta «Continue anyway?» (¿continuar de todos modos?). **No** vuelve a pedir la contraseña;
   **Sí** se queda con la que escribió. El motivo sale tal como lo da el sistema: puede verse con
   letras mal acentuadas.

## Paso 6. Repetir la contraseña de admin

![Confirmación de la contraseña de admin](../img/primer-arranque/06-clave-admin-repetir.png)

1. **Ventana «Screen 4 of 4».** Pide confirmar la contraseña de admin.
2. **Campo de confirmación.** Escriba la misma contraseña.
3. **Botón Aceptar.** Pulse **Intro**.

## Paso 7. Se guarda la contraseña

![Guardando la contraseña de admin](../img/primer-arranque/07-guardando-clave-admin.png)

1. **Ventana «Status».** Dice «Updating TlaniaPBX admin password»; enseguida pasan «Updating Asterisk
   Manager Interface password» y «Updating Tlania admin password». Espere unos segundos.

> **Consejo.** Use una contraseña distinta de la de root. Si varias personas administran la central,
> después podrá crear un usuario para cada una desde **Sistema › Usuarios**, en lugar de compartir
> la de admin.

---

[← Anterior](01-instalacion-de-la-central.md) · [Inicio](../README.md) · [Primer arranque](00-primer-arranque.md) · [Siguiente →](03-idioma.md)
