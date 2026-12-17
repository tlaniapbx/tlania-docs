<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Editor de archivos de Asterisk

**Para quién es.** Para el técnico. Esta pantalla abre y cambia los archivos de configuración de
Asterisk (el programa que maneja las llamadas) desde el navegador. Se usa para lo que las pantallas del
PBX no tienen, por ejemplo un plan de marcación propio en `extensions_custom.conf`.

**Dónde está.** PBX › Herramientas › Editor Archivos Asterisk.

> **Importante.** Un error en estos archivos puede dejar sin llamadas a toda la oficina. Antes de
> guardar, haga un respaldo (vea [Respaldar y restaurar](../12-sistema/03-respaldar-y-restaurar.md)) y
> copie el contenido original. Cambie solo los archivos que terminan en `_custom.conf`: muchos de los demás
> los reescribe la central cada vez que se pulsa **Aplicar Cambios** y su cambio se perdería.

## Paso a paso: agregar una línea a extensions_custom.conf

**Paso 1.** Busque el archivo en la lista y púlselo.

![Lista de archivos](../img/pasos/editor-01-lista.png)

1. **Nuevo Archivo.** Crea un archivo nuevo.
2. **Mostrar Filtro.** Muestra un buscador para encontrar un archivo por su nombre. La lista ocupa
   varias páginas; las flechas de arriba a la derecha pasan de página.
3. **extensions_custom.conf.** El archivo que se abre en este ejemplo.

**Paso 2.** Escriba el cambio, pulse **Guardar** y después **Recargar Asterisk**.

![Archivo guardado](../img/pasos/editor-02-archivo.png)

1. **Contenido.** El texto del archivo. Para probar, escriba solo un comentario (las líneas que
   empiezan con `;` no hacen nada).
2. **Guardar.** Guarda el archivo en la central.
3. **Mensaje.** «Los cambios han sido guardados en el archivo».
4. **Recargar Asterisk.** Hace que Asterisk lea de nuevo sus archivos. Al terminar, la página dice
   «Asterisk ha sido recargado». Sin este paso el cambio no se usa.

**« Regresar** (a la izquierda de **Archivo**) vuelve a la lista sin guardar.

## Cómo comprobar que funciona

Después de recargar, revise en [Asterisk-Cli](08-asterisk-cli.md) que el cambio se tomó; por ejemplo,
para un plan de marcación nuevo, `dialplan show <nombre-del-contexto>`. Si algo dejó de funcionar,
devuelva el archivo a su contenido original, guárdelo y recargue.

---

[← Anterior](08-asterisk-cli.md) · [Inicio](../README.md) · [El PBX: diagnóstico y estado](00-si-algo-falla.md) · [Siguiente →](../21-centro-de-llamadas/00-centro-de-llamadas.md)
