<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Si algo falla en el Call Center

**Para qué sirve.** Esta página junta los problemas más comunes del Call Center y dice dónde mirar.
Cada página de esta parte tiene, además, su propia sección «Si algo falla» con los avisos de su
pantalla.

**Antes de empezar.** Casi todo en el Call Center depende del **marcador**. Lo primero que hay que
revisar es si está en marcha: Call Center › Configuración, **Estado del marcador** (vea
[Configuración del Call Center](01-configuracion.md)).

## Paso 1. Reconocer que el marcador está detenido

Con el marcador detenido, las pantallas del Call Center muestran un aviso que termina en
`tls://localhost:20005: (111) Connection refused`:

![Monitoreo de Agentes con el marcador detenido](../img/callcenter/cc-falla-01-marcador.png)

1. **Aviso de error.** Las pantallas de monitoreo y los paneles se quedan sin datos. En la Consola de
   Agente, al pulsar **Ingresar** aparece «No se puede iniciar la sesión del agente» con el mismo
   final.

Para arreglarlo, vaya a Call Center › Configuración: **Estado actual** dice **Detenido**. Pulse
**Iniciar** y recargue la pantalla que tenía el aviso. Si el marcador vuelve a detenerse, avise al
técnico.

## Paso 2. Buscar lo que le pasa

| Qué se nota | Qué revisar |
| --- | --- |
| Aparece el aviso `tls://localhost:20005: (111) Connection refused` | El marcador está detenido: vea el paso 1. |
| El agente entra a la consola, pero no le llegan llamadas | Que no esté en pausa (el botón dice **Iniciar pausa**), que su teléfono esté conectado y que esté en la cola como `A8001,0` (vea [Llamadas entrantes](07-llamadas-entrantes.md)). |
| La llamada llega al agente sin campaña, guion ni formulario | La campaña está inactiva o la llamada llegó fuera de su horario (**Hora de inicio** y **Hora de fin**). |
| La campaña saliente no marca | Que esté **Activa**, que hoy esté entre sus fechas y dentro de su horario, que le queden números sin llamar y que haya al menos un agente en sesión en su cola: sin agentes, el marcador no marca. |
| La central vuelve a llamar a un cliente con el que ya se habló | El agente colgó antes del **Umbral de llamada corta** de [Configuración](01-configuracion.md), por ejemplo 10 s: la llamada queda como corta y el marcador la vuelve a intentar hasta completar los **Intentos** de la campaña. |
| Los reportes salen vacíos | Revise las fechas del filtro: por omisión solo muestran el día de hoy (vea [Reportes](10-reportes.md)). |
| Las pantallas de monitoreo no cambian | Recargue la página; si sigue igual, revise el marcador (paso 1). |
| Con muchas pestañas de monitoreo abiertas, otras páginas de la central tardan en abrir | Cierre las pestañas que no use (vea [Monitoreo en vivo](11-monitoreo.md)). |

## Cómo comprobar que funciona

1. En Call Center › Configuración, **Estado actual** dice **En ejecución**.
2. En **Monitoreo de Agentes** se ve la tabla de agentes, sin aviso de error.
3. El agente inicia sesión en la consola y queda **disponible** en **Monitoreo de Agentes**.

## Para el técnico

- El marcador es el servicio `tlania-dialer` (`/etc/systemd/system/tlania-dialer.service`): corre
  `/usr/bin/php8.4 /opt/tlania/dialer/dialerd -d` como usuario `asterisk` y systemd lo reinicia si
  falla (`Restart=on-failure`).

  ```sh
  systemctl status tlania-dialer
  systemctl restart tlania-dialer
  journalctl -u tlania-dialer -n 50
  ```

- Su registro detallado está en `/opt/tlania/dialer/dialerd.log`.
- El marcador atiende ECCP en el puerto TCP 20005 con TLS. Lo usan la Consola de Agente, los
  monitores y los paneles: `ss -tlnp | grep 20005` debe mostrar un proceso `php8.4` escuchando.
- Para ver a los agentes y las colas en Asterisk:

  ```sh
  asterisk -rx "agent show online"
  asterisk -rx "queue show 500"
  ```

- Las campañas salientes están en la tabla `campaign` de la base `call_center`, y sus números en
  `calls`; un número que no se ha marcado tiene `status` vacío:

  ```sh
  mysql call_center -e "SELECT name, estatus, datetime_init, datetime_end, daytime_init, daytime_end FROM campaign"
  ```

- Las pantallas de monitoreo mantienen conexiones SSE abiertas, cada una en un proceso del grupo
  PHP-FPM `tlania` (20 como máximo). Si la central deja de servir páginas, `https://127.0.0.1/server-status`,
  abierto en la propia central, muestra las peticiones ocupadas (estado `W`) y los segundos que
  llevan abiertas (columna `SS`).

---

[← Anterior](11-monitoreo.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md)
