<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Monitoreo en vivo

**Para qué sirve.** Las pantallas de monitoreo muestran lo que pasa en el Call Center en este
momento: qué hace cada agente, cuántas llamadas esperan en cada cola y qué llamada atiende cada
agente. Se actualizan solas; no hace falta recargar la página.

Por ejemplo, el supervisor deja abierto **Monitoreo de Agentes** y ve que el agente **8001,
«Ventas turno mañana»**, pasa de disponible a «en llamada» cuando contesta a un cliente, y a «en
pausa» cuando sale a comer.

**Antes de empezar.**

- Debe haber agentes en las colas (vea [Agentes](03-agentes.md)) y, para los paneles, una campaña
  activa (vea [Llamadas entrantes](07-llamadas-entrantes.md) y
  [Llamadas salientes](08-llamadas-salientes.md)).
- El servicio del marcador debe estar en marcha (vea [Configuración](01-configuracion.md)).

**Dónde está.** Call Center › Reportes:

| Pantalla | Qué muestra |
| --- | --- |
| **Monitoreo de Agentes** | El estado de cada agente en cada cola y sus totales del día. |
| **Monitoreo Llamadas Entrantes** | Por cola: llamadas en espera, abandonadas, contestadas y terminadas. |
| **Panel de Campañas Entrantes** | Las llamadas y los agentes de las campañas entrantes. |
| **Panel de Campañas Salientes** | Lo mismo para las campañas salientes. |
| **Monitoreo de Campaña** | Una sola campaña (vea [Reportes](10-reportes.md), paso 6). |

## Paso 1. Ver el estado de los agentes

![Monitoreo de Agentes](../img/callcenter/cc-mon-01-agentes.png)

1. **Horario del turno.** **Desde** y **Hasta** limitan los totales a un horario; pulse
   **Aplicar**. Por omisión es todo el día (**Hoy 00:00 - 23:59**).
2. **Estado actual.** Un icono y el tiempo que lleva el agente en ese estado:
   - teléfono verde: **en llamada**;
   - **disponible**: inició sesión y espera llamadas;
   - **en pausa**, con el nombre de la pausa, por ejemplo **Comida**;
   - **DESCONECTADO**: no ha iniciado sesión.
3. **Total de llamadas.** Las llamadas que atendió el agente en el horario elegido. A la derecha
   están el tiempo en sesión, en llamadas, en pausas y en espera.
4. **Total de la cola.** La suma de los agentes de esa cola. Si un agente está en varias colas,
   aparece en cada una.

El estado cambia solo cuando el agente contesta, pausa o cierra sesión en la
[Consola de Agente](09-consola-de-agente.md).

## Paso 2. Ver las llamadas de cada cola

![Monitoreo Llamadas Entrantes](../img/callcenter/cc-mon-02-entrantes.png)

1. **Llamadas en espera.** Los clientes que están en la cola en este momento, sin agente. En la
   imagen hay **1**: el agente está en pausa y nadie puede contestar.
2. **Abandonadas.** Los clientes que colgaron antes de que un agente les contestara.
3. **Contestadas.** Las llamadas que un agente está atendiendo ahora.
4. **Ingresadas.** Todas las llamadas que entraron hoy a la cola.

**Terminadas** cuenta las llamadas atendidas que ya colgaron. **Sin monitoreo** cuenta las llamadas
de las que el marcador perdió el rastro; normalmente es 0.

## Paso 3. Seguir las campañas entrantes

![Panel de Campañas Entrantes](../img/callcenter/cc-mon-03-panel.png)

1. **Horario.** Igual que en el paso 1.
2. **Contadores del día.** Total de llamadas, en cola, conectadas, abandonadas y terminadas, y la
   duración promedio y máxima.
3. **Llamadas activas.** Las llamadas que todavía no tienen agente, por ejemplo una con estado
   **En cola**. Cuando un agente contesta, la llamada pasa a su fila en **Agentes**.
4. **Agentes.** Cada agente con la campaña, su estado (**Libre**, **Ocupado** o **Sin sesión** si no
   ha iniciado sesión), el número del cliente, la troncal y la hora en que empezó.

Las llamadas solo cuentan para la campaña si llegan dentro de su horario. Por ejemplo, si
**Atención a clientes** atiende de 08:00 a 19:00, una llamada de las 07:30 entra a la cola, pero no
aparece en el panel.

**Panel de Campañas Salientes** tiene las mismas partes para las campañas salientes; ahí
**Llamadas activas** muestra los números que el marcador está marcando.

![Panel de Campañas Salientes](../img/callcenter/cc-mon-04-panel-salientes.png)

1. **Horario.** Igual que en el paso 1.
2. **Contadores del día.** Los mismos del panel de entrantes, para las campañas salientes.
3. **Llamadas activas.** Los números que el marcador está marcando en ese momento.
4. **Agentes.** Cada agente con la campaña saliente y su estado.

El panel solo muestra las campañas salientes activas; si ninguna marcó hoy, los contadores quedan
en 0, como en la imagen.

## Cómo comprobar

1. Abra **Monitoreo de Agentes** y, en otra pestaña, la
   [Consola de Agente](09-consola-de-agente.md).
2. Inicie sesión con el agente 8001: sin recargar, su estado cambia de **DESCONECTADO** a
   disponible.
3. Llame a la cola desde una extensión y conteste en la consola: el estado cambia a en llamada y,
   en **Monitoreo Llamadas Entrantes**, aumenta **Contestadas**.
4. Pulse **Iniciar pausa** y vuelva a llamar a la cola: en **Monitoreo Llamadas Entrantes**,
   **Llamadas en espera** sube a 1 hasta que termine la pausa.

## Si algo falla

| Lo que ve | Qué hacer |
| --- | --- |
| Los números no cambian | Revise que el servicio del marcador esté en marcha en Call Center › Configuración y recargue la página. |
| El panel no muestra una llamada que sí está en la cola | La llamada llegó fuera del horario de la campaña; revise **Hora de inicio** y **Hora de fin** de la campaña. |
| Un agente aparece como **DESCONECTADO** aunque tiene la consola abierta | El agente no ha iniciado sesión o la cerró; pídale que vuelva a entrar en la consola. |
| Con muchas pestañas de monitoreo abiertas, otra página de la central tarda en abrir | Cada pantalla de monitoreo mantiene una conexión abierta con la central y el navegador admite pocas a la vez; cierre las pestañas que no use. |

## Para el técnico

- Las pantallas de monitoreo reciben los cambios por *Server-Sent Events* (SSE) y leen el estado
  del marcador por ECCP (puerto 20005).
- Cada conexión SSE dura como máximo 5 minutos (`SSE_MAX_LIFETIME` en
  `modules/agent_console/libs/issabel2.lib.php`); al cumplirse, la página abre otra sin recargar.
  Así, una pestaña cerrada detrás de NAT o de una VPN no ocupa un proceso de PHP por más tiempo.
- Cada pantalla abierta ocupa un proceso del grupo PHP-FPM `tlania` (20 como máximo). Si se
  ocupan todos, la central deja de servir páginas hasta que se liberan.

---

[← Anterior](10-reportes.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](12-si-algo-falla.md)
