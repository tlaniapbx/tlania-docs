<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Extensiones a granel

**Para qué sirve.** Crea, cambia o borra muchas extensiones a la vez con un archivo CSV, igual que
[DIDs a granel](18-dids-a-granel.md) lo hace con las rutas entrantes. Ejemplo: abrir una sucursal con 40
empleados nuevos.

**Dónde está.** PBX › Configuración PBX › Configuración › Extensiones a granel.

> **No es lo mismo que «Configuración por Lotes».** **Extensiones a granel** exporta las extensiones que ya
> existen para editarlas y aplica altas, cambios y bajas fila por fila. **Configuración por Lotes** es otra
> pantalla del menú PBX, solo para cargar altas.

## Paso a paso: dar de alta o cambiar varias extensiones

1. Abra **Extensiones a granel** y pulse **Exportar extensiones** (o descargue la plantilla CSV).
2. Edite el archivo: una fila por extensión. La columna `action` dice qué hacer: `add`, `edit` o `del`.
3. Guárdelo como CSV, pulse **Seleccione un archivo CSV…**, elíjalo y pulse **Subir**.
4. Espere: con muchas extensiones el proceso tarda (la pantalla advierte que agregar 100 extensiones puede
   tomar de 30 a 60 segundos en un sistema pequeño, y cerca de 5 minutos en uno con 2000).
5. Revise la acción mostrada para cada fila y pulse **Aplicar Cambios**.
   En la 0.1.0-beta.1 el botón **Aplicar Cambios** no aparece en la página de resultados: abra
   **Extensiones** y ahí aparece. La corrección llega con la versión
   siguiente.

![Extensiones a granel: exportar, subir archivo y notificación de correo](../../manual/img/ui/pbx-a-l/42-bulkextensions.png)

Más abajo, la pantalla trae **Notificación por correo electrónico para cuentas nuevas**: de forma
predeterminada se envía un aviso al correo de voz de cada cuenta agregada, y ahí se cambian el destino y el
contenido de ese aviso.

## Cómo comprobar que funciona

Abra la lista de extensiones: las del archivo deben aparecer con su nombre y número.

> **Consejo.** Pruebe primero con una sola fila. Una fila `del` borra la extensión.

---

[← Anterior](18-dids-a-granel.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md)
