<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Registros de Asterisk

**Para qué sirve.** Muestra el registro de la central: el «diario» donde anota, con fecha y hora, todo
lo que pasa. Solo para el técnico: lo usa para encontrar la causa de una falla.

**Dónde está.** PBX › Configuración PBX › Informes › Archivos de registro de Asterisk.

## Las opciones de la pantalla

![Registros de Asterisk, parte 1](../../manual/img/ui/pbx-a-l/32-logfiles.png)

1. **Archivos de registro de Asterisk.** El título de la pantalla.
2. **Archivo de registro.** Una lista para elegir el archivo (por ejemplo **full**, el registro
   completo).
3. **Número de líneas.** Cuántas líneas mostrar (por ejemplo 500, las más recientes).
4. **Mostrar.** Carga esas líneas.

Debajo aparecen las líneas del registro. Cada una empieza con la fecha y hora, seguida del tipo de
mensaje: **VERBOSE** o **NOTICE** son informativos, **WARNING** es un aviso y **ERROR** un error.

> **¿Qué es…?** En una central con tarjeta analógica se ven avisos como «Detected alarm on channel 1: Red Alarm». Significa
> que un puerto de la tarjeta analógica no tiene línea conectada (vea
> [La línea analógica](../09-linea-analogica/00-linea-analogica.md)). Si el puerto está vacío a propósito, es normal.

Un registro con algunos avisos o errores no siempre indica un problema. Interpretarlo es tarea del
técnico.

---

[← Anterior](01-informacion-de-asterisk.md) · [Inicio](../README.md) · [El PBX: diagnóstico y estado](00-si-algo-falla.md) · [Siguiente →](03-version-y-datos-del-sistema.md)
