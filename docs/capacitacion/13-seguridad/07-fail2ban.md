<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Fail2Ban

**Para qué sirve.** Fail2Ban vigila los intentos de entrada y, si una dirección falla demasiadas
veces (por ejemplo, contraseña equivocada), la bloquea durante unas horas. Cada servicio vigilado
tiene su «jaula» (*jail*): asterisk (los teléfonos), sshd (el acceso remoto del técnico), postfix
(el correo), apache (la interfaz web) y cyrus (los buzones de correo).

**Dónde está.** Seguridad › Fail2Ban › Administrador y Seguridad › Fail2Ban › IPs Bloqueadas.

> **Importante.** Un cambio equivocado puede dejarlo sin acceso a la interfaz web. Antes de cambiar
> algo, tenga a la mano una consola local (teclado y pantalla en el servidor) y una copia de respaldo.

> **Nota.** En las imágenes, las direcciones IP aparecen como `x.x.x.x` por privacidad. En su
> central verá los números completos.

## Administrador

![Administrador de Fail2Ban](../img/pasos/f2b-03-administrador.png)

1. **Desactivar fail2ban.** Apaga Fail2Ban por completo; el botón cambia a **Activar fail2ban** para
   encenderlo de nuevo. Si no se puede, la página muestra un error.
2. **Nombre.** La jaula. Cada fila es una jaula.
3. **Nro Intentos Fallidos.** Cuántos fallos se permiten antes de bloquear.
4. **Tiempo de Bloqueo (horas).** Cuánto dura el bloqueo.
5. **Lista Blanca.** Direcciones y redes que esta jaula nunca bloquea (ver «Lista blanca y red
   local» más abajo).
6. **Activada.** «Sí» si la jaula está encendida.
7. **Ver.** Abre el detalle de la jaula.

La tabla muestra los valores que la central está usando en ese momento, incluidas las redes locales
que se agregan solas.

> **Nota.** En esta versión la tabla puede salir un poco más ancha que la tarjeta; use el
> desplazamiento horizontal para ver el enlace **Ver**.

> **Nota.** Falla SEG-000: abrir la Configuración PBX varias veces seguidas podía bloquear al
> administrador 12 horas. Existe reparación, pero aún no viene en la instalación.

## Detalle de una jaula

En **Administrador**, pulse **Ver** en la fila de la jaula. El detalle se abre solo para lectura.

![Detalle de una jaula de Fail2Ban](../img/pasos/f2b-04-jaula.png)

1. **Nro Intentos Fallidos.** Cuántos fallos de contraseña se permiten antes de bloquear.
2. **Tiempo de Bloqueo (horas).** Cuánto dura el bloqueo.
3. **Lista Blanca.** Direcciones que esta jaula nunca bloquea.
4. **Activada.** Indica si la jaula está encendida.
5. **Modificar.** Abre la jaula para cambiarla (siguiente paso). **Cancelar** regresa a la lista.

Arriba, **Nombre** dice qué jaula está viendo (en la imagen, `asterisk`, la que vigila los
teléfonos). Pocos intentos y muchas horas son más estrictos, pero bloquean antes a quien se equivoca de
contraseña. Si no está seguro, deje los valores de fábrica (5 intentos, 12 horas).

## Paso a paso: cambiar una jaula

### Paso 1. Abrir la jaula

En **Administrador**, pulse **Ver** en la fila de la jaula y luego **Modificar**.

### Paso 2. Cambiar los valores y guardar

![Fail2ban: modificar una jaula](../img/pasos/f2b-05-modificar.png)

1. **Nro Intentos Fallidos.** Un número de 1 a 1000.
2. **Tiempo de Bloqueo (horas).** Un número de 1 a 8760 (un año).
3. **Lista Blanca.** Escriba las direcciones o redes separadas por espacios o comas, por ejemplo
   `127.0.0.1 ::1 192.168.100.0/24 203.0.113.7`. Conserve las que ya están: lo que borre deja de
   estar protegido. Puede dejarla vacía.
4. **Guardar.** Aplica los cambios de inmediato y vuelve a la lista con el mensaje «Modificado
   correctamente».
5. **Cancelar.** Descarta los cambios.

El **Nombre** no se puede cambiar. Si un valor no es válido, la página muestra «Error de Validación»
y conserva lo que escribió para que lo corrija.

> **Importante.** La jaula **apache** agrupa todas las protecciones de la interfaz web y la jaula
> **asterisk** incluye también el acceso del panel (AMI): al guardar, los valores se aplican a todo
> el grupo.

## Lista blanca y red local

Las direcciones de la **Lista Blanca** nunca se bloquean, aunque se equivoquen de contraseña.

- **La red local se agrega sola.** Cada vez que la red de la central se enciende (al arrancar, al
  conectar el cable o al recibir dirección), la central agrega sus redes locales (las redes privadas
  de sus tarjetas de red, por ejemplo `192.168.100.0/24`) a la lista blanca de cada jaula que
  conserva la lista de fábrica (`127.0.0.1 ::1`). Así un equipo de su oficina que se equivoca de
  contraseña no queda bloqueado, aunque la central se haya instalado sin red.
- **Las listas que usted cambió se conservan.** Si una jaula tiene una lista distinta de la de
  fábrica, la central no la toca: agregue usted la red de la oficina si la necesita.
- **Para cambiarla desde la web:** **Administrador** › **Ver** en la jaula › **Modificar** › escriba
  la lista en **Lista Blanca** › **Guardar** (ver «Paso a paso: cambiar una jaula»).
- Si administra la central desde fuera de la red local (por ejemplo, desde su casa), agregue esa
  dirección a la lista blanca de las jaulas **apache** y **sshd**.

> **Consejo.** Para que una dirección pase siempre, en todas las jaulas y en el cortafuegos, use
> también Seguridad › Cortafuegos › Lista Blanca (ver [Puertos y lista blanca](04-puertos-y-lista-blanca.md)).

## IPs bloqueadas

Muestra todas las direcciones que Fail2Ban tiene bloqueadas en este momento, de todas las jaulas
(también las del correo web).

![IPs bloqueadas](../img/pasos/f2b-01-bloqueada.png)

1. **Marcar la IP.** La casilla de la fila de la dirección que quiere desbloquear. La columna
   **Jaula** dice qué servicio la bloqueó; aquí, `asterisk`, por contraseñas de extensión
   equivocadas. A la derecha están la **IP** y el **País**.
2. **Desbloquear.** Desbloquea las direcciones marcadas.

> **Consejo.** Si usted se bloquea, otro administrador (o la consola del servidor) puede liberarlo
> desde esta pantalla.

## Paso a paso: desbloquear una dirección

### Paso 1. Marcar la dirección

En la imagen anterior: marque la casilla **(1)** de la fila de la dirección y pulse
**Desbloquear (2)**. La página pide confirmación: «¿Seguro que desea desbloquear las direcciones
marcadas?». Pulse **Aceptar**.

### Paso 2. Comprobar

![Fail2ban: IP desbloqueada](../img/pasos/f2b-02-desbloqueada.png)

1. **Lista vacía.** El mensaje dice «Desbloqueado correctamente» y la dirección ya no aparece.

Solo se desbloquean las direcciones que marcó. Si entre tanto la lista cambió (por ejemplo, llegó un
bloqueo nuevo), la central no desbloquea otra dirección por error.

> **Cómo comprobar que funciona.** En la central de prueba se bloqueó la dirección de ejemplo
> `192.0.2.99` en la jaula `asterisk`: apareció en **IPs Bloqueadas**, se desbloqueó desde esta
> pantalla y la lista quedó vacía. Además, siete intentos de entrada a la web con contraseña
> equivocada desde un equipo de la red local no lo bloquearon, porque esa red está en la lista
> blanca.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| Un equipo de la oficina quedó bloqueado | Desbloquéelo en **IPs Bloqueadas** y revise que la red de la oficina esté en la **Lista Blanca** de la jaula. |
| «Error de Validación» al guardar | Revise el número de intentos (1 a 1000), las horas (1 a 8760) y que la lista blanca tenga solo direcciones o redes. |
| «No se pudo activar fail2ban» | Pida al técnico que revise el servicio (ver «Para el técnico»). |

## Para el técnico

- Los valores de la página salen de `/etc/fail2ban/jail.d/tlania.conf`; la web lo cambia con
  `/usr/share/tlania/privileged/fb_client setjail`, y `fb_client getjails` muestra lo que la web lee.
- Las redes locales las agrega `fb_client localnets`, que corre en el primer arranque y cada vez que
  una interfaz se activa (dispatcher de NetworkManager `tlania-f2b-localnets`). Para forzarlo:
  `/usr/share/tlania/privileged/fb_client localnets` y compruebe con
  `grep ignoreip /etc/fail2ban/jail.d/tlania.conf`.
- `fb_client` usa el bloqueo `/run/lock/tlania-fail2ban-jails.lock`: si otro cambio está en curso,
  espera hasta 10 segundos y, si no puede, sale con «jail file is locked…» sin tocar el archivo.
- Bloqueos actuales: `fb_client banned` o `fail2ban-client banned`.

---

[← Anterior](06-geoip.md) · [Inicio](../README.md) · [Seguridad](00-seguridad.md) · [Siguiente →](../14-correo/00-correo.md)
