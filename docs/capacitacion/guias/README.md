<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Guías del Centro de llamadas

Las guías PDF del Call Center, en el formato «TLANIA Capacitación» de
<https://www.tlaniapbx.com/capacitacion/>. Cada guía es primero una página `.md` de esta carpeta, que dice su
título, su resumen y qué lecciones de la guía de capacitación junta; después se construye su PDF.

| Guía | Resumen | PDF |
|---|---|---|
| [N1 · Qué es el Call Center y cómo se prepara](N1-centro-de-llamadas.md) | Encienda el marcador y conecte la consola de los agentes. | [PDF](N1-centro-de-llamadas.pdf) |
| [N2 · Agentes, pausas y formularios](N2-agentes-pausas-formularios.md) | Dé de alta a su equipo y lo que anotará en cada llamada. | [PDF](N2-agentes-pausas-formularios.pdf) |
| [N3 · Campañas entrantes y salientes](N3-campanas-entrantes-y-salientes.md) | Reparta las llamadas que llegan y marque listas de clientes. | [PDF](N3-campanas-entrantes-y-salientes.pdf) |
| [N4 · La consola del agente](N4-consola-del-agente.md) | Atender, pausar, transferir y agendar desde el navegador. | [PDF](N4-consola-del-agente.pdf) |
| [N5 · Reportes, monitoreo y fallas](N5-reportes-y-monitoreo.md) | Vea en vivo cómo va el equipo y qué hacer si algo falla. | [PDF](N5-reportes-y-monitoreo.pdf) |
| [K10 · Receta: centro de atención](K10-receta-centro-de-atencion.md) | Una cola con agentes y una campaña de salida, de principio a fin. | [PDF](K10-receta-centro-de-atencion.pdf) |

## Cómo se construyen

1. Edite la página `.md` de la guía (título, resumen, lista de lecciones) o las lecciones que enlaza.
2. Desde `tlania-theme`, construya el PDF en esta carpeta:

   ```sh
   bash herramientas/pdf-guias/construir.sh --solo N1 --salida ../tlania-docs/docs/capacitacion/guias
   ```

   La herramienta lee la lista de lecciones de la página `.md`; los colores y la ilustración de cada serie
   siguen en `herramientas/pdf-guias/guias.json`.
3. Cada guía debe decir `0 fragmentos sin resolver`. Revise el PDF y suba la página y el PDF en el mismo cambio.

Los videos de cada guía están en [Videos](../videos/README.md).
