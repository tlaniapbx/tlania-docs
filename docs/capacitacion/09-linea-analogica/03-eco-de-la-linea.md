<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Eco en la línea analógica

**Para qué sirve.** Quitar el eco: cuando usted habla por la línea analógica y escucha su propia voz
un instante después. Pasa porque la línea de cobre devuelve una parte del sonido.

**Dónde está.** No tiene pantalla en la interfaz web. Tlania ya trae un cancelador de eco activo en
cada puerto de la tarjeta; el ajuste fino lo hace el técnico con una herramienta del sistema.

## Dónde ver el cancelador de eco

Entre a **PBX › Configuración PBX › Conectividad › Config Hardware DAHDi** (vea
[Tarjetas analógicas](01-tarjetas-analogicas-dahdi.md)).

![Hardware DAHDI y cancelador de eco](../img/pasos/dahdi-02-hardware.png)

1. **Puertos FXO.** Los puertos de las líneas; cada uno tiene su propio cancelador de eco.
2. **Recargar módulo Dahdi en Asterisk.** No lo necesita para el eco; úselo solo si el técnico se lo
   indica.
3. **DAHDI Version.** Muestra la versión del controlador y el cancelador de eco que usa la tarjeta.

## Cómo saber si hay eco

Haga una llamada de prueba a un celular por la línea analógica y hable desde la extensión. Si quien
llama desde la oficina se escucha a sí mismo, o el otro lado dice que hay eco, avise al técnico con
la hora de la llamada y el número marcado.

> **Cómo comprobar que funciona.** En la central de prueba, con una línea conectada al puerto 3
> de una tarjeta Digium TDM410P, el ajuste automático encontró que los valores de fábrica ya eran los
> que dejaban menos eco en los cuatro puertos. La llamada de prueba a un celular sonó sin problemas.

## Para el técnico

Cada puerto usa el cancelador de eco `oslec` (líneas `echocanceller=oslec,N` en
`/etc/dahdi/system.conf`). Para medir la línea y ajustar la tarjeta se usa `fxotune`. Mientras
Asterisk tiene la tarjeta en uso, `fxotune` responde «DADHI_SPECIFY ioctl failed: Device or resource
busy» y no mide nada. Hay que liberar los puertos primero:

1. Revise que nadie esté usando la línea: `asterisk -rx "core show channels"`.
2. Libere la tarjeta. Lo más corto es descargar solo el módulo DAHDI de Asterisk, que deja funcionando
   las extensiones y las demás troncales: `asterisk -rx "module unload chan_dahdi.so"`. (También sirve
   detener Asterisk con `systemctl stop asterisk`, pero entonces no hay ninguna llamada mientras tanto.)
3. Ejecute `fxotune -i 4`. La herramienta toma cada línea, marca un `4` para quitar el tono de marcar
   (no llama a nadie) y prueba combinaciones. Para medir un solo puerto agregue `-b 3 -e 3` (puerto
   inicial y final): el puerto 3 tardó unos 50 segundos; con cuatro puertos tardó unos 10 minutos.
4. Devuelva la tarjeta a Asterisk: `asterisk -rx "module load chan_dahdi.so"` (o
   `systemctl start asterisk`) y compruebe con `asterisk -rx "dahdi show channels"`.

El resultado queda en `/etc/fxotune.conf`, una línea por puerto medido. Las herramientas de DAHDI lo
aplican solas cada vez que arranca el equipo. Si todos los valores salen en cero (por ejemplo
`3=0,0,0,0,0,0,0,0,0`), la tarjeta ya estaba en su mejor ajuste.

---

[← Anterior](02-did-por-canal-dahdi.md) · [Inicio](../README.md) · [El PBX: líneas y teléfonos analógicos (tarjeta DAHDI)](00-linea-analogica.md)
