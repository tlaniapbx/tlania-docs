<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Interfaz web: Extras

**Meet no se incluye en esta versión.** La videoconferencia **Tlania Meet** se quitó de Tlania y el
menú **Extras** ya no aparece. El paquete `tlania-extras` quedó como paquete de transición: al
actualizar una instalación anterior, quita el menú; `tlania-release` ya no depende de él. La ISO no
lleva `tlania-extras`; el paquete solo se publica en el repositorio APT de Tlania, para las
instalaciones que se actualizan.

Las fallas que se registraron de Meet (EXT-001 y EXT-002) siguen en [`fallas/extras.md`](fallas/extras.md),
solo como historial. EXT-001 se resolvió retirando el módulo, por decisión del responsable del
proyecto.
