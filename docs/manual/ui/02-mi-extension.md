<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Interfaz web: Mi extensión

El menú **Mi extensión** reúne los ajustes personales de la extensión telefónica del usuario que entró. Resultados de
las pruebas en [`pruebas/mi-extension.md`](pruebas/mi-extension.md) y problemas en
[`fallas/mi-extension.md`](fallas/mi-extension.md).

## Ajustes

Si el usuario ya tiene una extensión asociada, esta pantalla muestra sus ajustes personales en cuatro pestañas: *General* (No Molestar y Llamada en Espera), *Desvíos* (siempre, en caso de indisponibilidad y en caso de ocupado), *Grabación* de llamadas y *Código QR* para configurar un softphone. Guarde con *Guardar Configuración*.

![Ajustes de Mi extensión](../img/ui/mi-extension/01-ajustes.png)

1. **Enlace «aquí».** Si usted es administrador y no tiene extensión asociada, la pantalla lo avisa («No hay un número de extensión asociado al usuario actual») y el enlace abre el formulario para asociar una. Si no es administrador, el aviso le pide que contacte al administrador para que le asigne una extensión y no hay enlace.

### Asociar una extensión

![Formulario para asociar una extensión](../img/ui/mi-extension/02-formulario-extension.png)

1. **Usuario.** El usuario que entró.
2. **Extensión.** Lista de las extensiones de la PBX; al guardar, queda asociada al usuario.
3. **Grupo.** El grupo del usuario.

Este formulario se abre en una ventana aparte que sigue el tema claro u oscuro de Tlania; en la versión 0.1.0-alpha.4 salía sin el tema, con fondo blanco (falla MIE-002). Hasta esta versión el enlace abría la lista de usuarios y no el formulario (falla MIE-001, corregida en la rama indicada en [`fallas/mi-extension.md`](fallas/mi-extension.md)).

