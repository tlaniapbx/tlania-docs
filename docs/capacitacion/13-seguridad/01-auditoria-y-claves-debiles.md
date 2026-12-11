<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Auditoría y claves débiles

**Para qué sirve.** La **auditoría** es el registro de quién entró a la interfaz web y qué páginas
visitó; sirve para detectar accesos que usted no reconoce. **Claves Débiles** señala las extensiones
cuya contraseña es fácil de adivinar (por ejemplo, igual al número de la extensión).

**Dónde está.** Seguridad › Auditoría y Seguridad › Claves Débiles.

## Auditoría

![Auditoría](../../manual/img/ui/seguridad/01-auditoria.png)

1. **Muestra u oculta el filtro.** Permite elegir la fecha y escribir un texto para buscar. Por
   omisión se ve el día de hoy.
2. **Descarga el registro de auditoría.** Para guardarlo o enviarlo.
3. **Número de página que se muestra.** Para avanzar entre páginas.
4. **Columnas: fecha, tipo, usuario y mensaje.** Los tipos son, por ejemplo, «Inicio de sesión» (entrada) y «Navegación» (visita a una página).

> **Nota.** Cada visita a una página genera un renglón, así que el registro crece rápido. Las
> direcciones IP de las imágenes están tapadas.

> **Nota.** En la 0.1.0-beta.1 la tabla de la auditoría puede salir más ancha que la tarjeta y cortar
> la columna del mensaje. Use la barra de desplazamiento horizontal; los datos son correctos. La
> corrección llega con la versión siguiente.

## Claves débiles

![Claves débiles](../../manual/img/ui/seguridad/02-claves-debiles.png)

1. **Filtra la lista por extensión.**
2. **Descarga la lista de extensiones con clave débil.**
3. **Extensiones cuya contraseña es débil y su estado.** Una lista vacía significa que no se encontró ninguna.

Para corregir una contraseña, cámbiela desde las extensiones de la PBX; vea
[Extensiones](../05-extensiones/00-extensiones.md).

---

[← Anterior](00-seguridad.md) · [Inicio](../README.md) · [Seguridad](00-seguridad.md) · [Siguiente →](02-configuraciones-avanzadas-y-certificado.md)
