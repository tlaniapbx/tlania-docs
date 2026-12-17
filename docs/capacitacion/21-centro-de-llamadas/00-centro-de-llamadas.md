<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Centro de llamadas (Call Center)

El **Call Center** convierte la central en un centro de atención telefónica: un grupo de personas, los
**agentes**, atiende llamadas que entran por una cola o que la central marca sola desde una lista de
números (una **campaña**). Por ejemplo, el equipo de Ventas de la Oficina Ejemplo llama cada mañana a
los clientes de una lista: la central marca los números y pasa a un agente libre solo las llamadas que
alguien contesta.

El Call Center es un paquete adicional (`tlania-callcenter`). Cuando está instalado aparece el menú
**Call Center** en la barra de la izquierda.

![El menú Call Center](../img/callcenter/cc-01-menu.png)

1. **Consola de Agente.** La pantalla con la que cada agente inicia sesión, recibe las llamadas y toma
   pausas.
2. **Llamadas Salientes.** Las campañas en las que la central marca una lista de números.
3. **Llamadas Entrantes.** Las colas y campañas para atender llamadas que llegan.
4. **Opciones de Agente.** Los agentes, los usuarios ECCP y las extensiones callback.
5. **Pausas.** Los tipos de pausa que un agente puede tomar (comida, capacitación…).
6. **Formularios.** Las preguntas que el agente llena durante una llamada.
7. **Reportes.** Los informes de llamadas, agentes, pausas y campañas, y las pantallas de monitoreo
   en vivo.
8. **Configuración.** Los ajustes del marcador y su botón para detenerlo o iniciarlo.

> **¿Qué es el marcador?** El **marcador** (en inglés *dialer*) es el programa de la central que marca
> los números de las campañas, reparte las llamadas a los agentes y da servicio a la Consola de Agente.
> Si el marcador está detenido, nada de esto funciona.

## En esta parte

1. [Configuración del Call Center](01-configuracion.md)
2. [Usuarios ECCP](02-usuarios-eccp.md)
3. [Agentes](03-agentes.md)
4. [Extensiones Callback](04-extensiones-callback.md)
5. [Pausas](05-pausas.md)
6. [Formularios](06-formularios.md)
7. [Llamadas entrantes](07-llamadas-entrantes.md)
8. [Llamadas salientes](08-llamadas-salientes.md)
9. [Consola de Agente](09-consola-de-agente.md)
10. [Reportes del Call Center](10-reportes.md)
11. [Monitoreo en vivo](11-monitoreo.md)
12. [Si algo falla en el Call Center](12-si-algo-falla.md)

## Resumen

- **Configuración**: los ajustes del marcador y el botón para detenerlo o iniciarlo.
- **Usuarios ECCP**: las cuentas con las que otros programas se conectan al Call Center.
- **Agentes** y **Extensiones Callback**: quién atiende las llamadas y con qué cuenta inicia sesión.
- **Pausas**: los tipos de pausa que el agente puede tomar.
- **Formularios**: las preguntas que el agente llena durante una llamada.
- **Llamadas entrantes**: la cola, los clientes y la campaña con que se atienden las llamadas que entran.
- **Llamadas salientes**: la Lista de No Llamar, las URLs externas y la campaña que marca una lista de números.
- **Consola de Agente**: la pantalla con la que el agente inicia sesión, atiende, toma pausas y transfiere.
- **Reportes**: lo que pasó con las llamadas, los agentes y las campañas, para filtrar y descargar.
- **Monitoreo en vivo**: qué hace cada agente y cuántas llamadas esperan en cada cola, al momento.
- **Si algo falla**: los problemas más comunes y dónde mirar, empezando por el marcador.

**Para imprimir.** Esta parte también está en seis guías PDF, una por tema:

- [N1 · Qué es el Call Center y cómo se prepara](../guias/N1-centro-de-llamadas.pdf).
- [N2 · Agentes, pausas y formularios](../guias/N2-agentes-pausas-formularios.pdf).
- [N3 · Campañas entrantes y salientes](../guias/N3-campanas-entrantes-y-salientes.pdf).
- [N4 · La consola del agente](../guias/N4-consola-del-agente.pdf).
- [N5 · Reportes, monitoreo y fallas](../guias/N5-reportes-y-monitoreo.pdf).
- [K10 · Receta: centro de atención](../guias/K10-receta-centro-de-atencion.pdf): todo junto, de
  principio a fin.

---

[← Anterior](../20-si-algo-falla/09-editor-de-archivos.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](01-configuracion.md)
