<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# El estado de la PBX

**Para qué sirve.** Es la portada de Configuración PBX: muestra de un vistazo si la central funciona.
Si alguien dice «no hay línea» o «mi teléfono no suena», este es un buen primer lugar para mirar.

**Dónde está.** PBX › Configuración PBX (es lo primero que se ve al entrar).

![Estado del sistema de la PBX](../../manual/img/ui/pbx-a-l/29-index.png)

1. **Estado del sistema de TlaniaPBX.** El título de la portada de Configuración PBX.
2. **Notificaciones de TlaniaPBX.** Avisos del sistema, con fecha (por ejemplo, módulos por
   actualizar o problemas detectados). **Mostrar todas las notificaciones** abre la lista completa.
3. **Estadísticas de TlaniaPBX.** Cuántas llamadas hay en este momento (internas y externas), cuántos
   canales están en uso y, en **Conexiones**, cuántos teléfonos y troncales por Internet están
   conectados. Si espera tener una troncal y aquí dice 0, la central no puede llamar hacia fuera
   por ella.
4. **Estadísticas del sistema.** Uso del procesador, de la memoria, de los discos y de la red.

Más abajo en la misma pantalla (desplace la página) hay dos cuadros más:

- **Tiempo encendido.** Desde cuándo funciona el equipo, desde cuándo Asterisk (el motor telefónico)
  y cuándo se aplicaron cambios por última vez (**Última recarga**).
- **Estado del servidor.** Si **Asterisk** y el **Servidor web** dicen **Aceptar** (todo en orden).
  Si Asterisk no dice **Aceptar**, no hay llamadas: avise al técnico.

---

[← Anterior](02-la-pantalla-de-configuracion-pbx.md) · [Inicio](../README.md) · [La PBX: primeros pasos](00-pbx-primeros-pasos.md) · [Siguiente →](04-como-seguir.md)
