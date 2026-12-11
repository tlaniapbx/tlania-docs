<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# DIDs a granel

**Para qué sirve.** Crea, cambia o borra muchas rutas entrantes a la vez con un archivo CSV (una hoja de
cálculo guardada como texto). Ejemplo: la empresa contrata 20 números nuevos y en lugar de crear 20
[rutas entrantes](../07-llamadas-entrantes/02-rutas-entrantes.md) una por una, las escribe en una hoja y las sube.

**Dónde está.** PBX › Configuración PBX › Configuración › DIDs a granel.

## Paso a paso: dar de alta varios números

1. Abra **DIDs a granel** y pulse **Exportar DIDs** (o descargue la **Plantilla CSV**).
2. Abra el archivo en una hoja de cálculo. Una fila por número. La columna `action` dice qué hacer:
   `add` (crear), `edit` (cambiar) o `del` (borrar); las demás son el número (`DID`), la descripción
   (`description`) y el destino (`destination`, por ejemplo `app-daynight,0,1`), más las opciones de la ruta
   entrante. No cambie los nombres de las columnas; el orden sí se puede cambiar.
3. Guarde el archivo como CSV.
4. Pulse **Seleccione un archivo CSV…**, elíjalo y pulse **Subir**.
5. La pantalla muestra la acción realizada en cada fila. Revise que ninguna diga error y pulse
   **Aplicar Cambios**.
   En la 0.1.0-beta.1 el botón **Aplicar Cambios** no aparece en la página de resultados: abra
   **Rutas entrantes** y ahí aparece. La corrección llega con la versión
   siguiente.

![DIDs a granel: exportar, subir archivo y columnas del CSV](../../manual/img/ui/pbx-a-l/41-bulkdids.png)

## Cómo comprobar que funciona

Abra [Rutas entrantes](../07-llamadas-entrantes/02-rutas-entrantes.md): los números del archivo deben estar
en la lista con el destino que escribió.

> **Consejo.** Haga primero una prueba con una sola fila. Una fila `del` borra la ruta.

---

[← Anterior](17-agenda-telefonica-de-asterisk.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](19-extensiones-a-granel.md)
