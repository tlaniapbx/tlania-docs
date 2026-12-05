<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Informe PHP (retirado)

**Qué era.** Una página que mostraba los datos técnicos de PHP, el programa con el que funciona la página
de administración: su versión, su configuración y las rutas y variables internas del equipo.

**Por qué ya no está.** Se quitó del menú por seguridad: mostraba detalles internos del equipo que no
deben quedar a la vista. El módulo se eliminó por completo del código y ya no se instala ([tlaniaPBX #46](https://github.com/tlaniapbx/tlaniaPBX/pull/46)). El cambio llega con los paquetes de la próxima versión, que se planea como 0.1.0-beta.1.

**Si su central todavía la tiene.** En 0.1.0-alpha.4 aparece en PBX › Configuración PBX › Informes ›
Informe PHP. No la necesita para el trabajo diario. Si la central ya se actualizó, la página tampoco abre: queda una copia del módulo sin acceso, que puede desinstalar en **Administración › Módulos**.

![Informe PHP en 0.1.0-alpha.4](../img/pbx/phpinfo-01.png)

> **Importante.** No comparta el contenido de esa página fuera de la empresa. Si soporte pide datos de
> PHP, ellos le dirán qué comando ejecutar en la consola.

---

[← Anterior](02-registros-de-asterisk.md) · [Inicio](../README.md) · [El PBX: diagnóstico y estado](00-si-algo-falla.md) · [Siguiente →](04-el-telefono-no-funciona.md)
