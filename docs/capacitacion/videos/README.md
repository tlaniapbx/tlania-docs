<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Videos del Centro de llamadas

Un video por guía del Centro de llamadas, como en <https://www.tlaniapbx.com/capacitacion/>: grabado en vivo en
una central de laboratorio, narrado por Tania con la voz local y con subtítulos.

| Video | Estado |
|---|---|
| [N1 · Qué es el Call Center y cómo se prepara](N1-centro-de-llamadas.md) | aprobado |
| [N2 · Agentes, pausas y formularios](N2-agentes-pausas-formularios.md) | en revisión |
| [N3 · Campañas entrantes y salientes](N3-campanas-entrantes-y-salientes.md) | en revisión |
| [N4 · La consola del agente](N4-consola-del-agente.md) | en revisión |
| [N5 · Reportes, monitoreo y fallas](N5-reportes-y-monitoreo.md) | en revisión |
| [K10 · Receta: centro de atención](K10-receta-centro-de-atencion.md) | en revisión |

## Qué se guarda aquí

- Una ficha `.md` por video (esta carpeta) y sus fuentes en `<id>/`: primero `guion.md`, escrito a partir de la
  guía; después `narracion.json` (subtítulos, tarjetas y voz) y `escenas.js` (lo que pasa en la pantalla).
- Los MP4 y sus subtítulos `.srt` no se guardan en el repositorio por su tamaño: se suben como adjuntos de una
  release de GitHub y la ficha enlaza la descarga.

## Cómo se hace un video

Con el paquete de videos de Tlania (skill `video-capacitacion-tlania`): se escribe `guion.md` a partir de la guía,
se genera y revisa la voz, se ensaya, se graba en la central del laboratorio y se revisa la hoja de contacto cuadro
por cuadro. La central termina como empezó. Al aprobarse la toma, sus fuentes se copian a `<id>/` y el MP4 a la
release.

Las guías PDF están en [Guías](../guias/README.md).
