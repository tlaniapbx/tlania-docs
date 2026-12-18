<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Reportes del Call Center

**Para qué sirve.** Los reportes muestran lo que pasó en el Call Center: cuántas llamadas atendió
cada agente, cuánto esperaron los clientes, cuánto tiempo estuvo cada agente en sesión y en pausa,
y cómo va cada campaña. Todos se pueden filtrar por fechas y descargar.

Por ejemplo, el supervisor revisa al final del día cuántas llamadas atendió el agente **8001,
«Ventas turno mañana»**, en la campaña **Atención a clientes** y en la campaña saliente
**Encuesta de satisfacción**.

**Antes de empezar.**

- Debe haber llamadas atendidas por agentes (vea [Consola de Agente](09-consola-de-agente.md));
  sin ellas los reportes salen vacíos.
- Los reportes leen lo que guarda el marcador: el servicio del marcador debe estar en marcha (vea
  [Configuración](01-configuracion.md)).

**Dónde está.** Call Center › Reportes. El menú tiene 17 reportes:

| Reporte | Qué muestra |
| --- | --- |
| **Reporte de Pausas** | Cuántas pausas tomó cada agente y cuánto duró cada tipo de pausa. |
| **Detalle de Llamadas** | Una fila por llamada, entrante o saliente, con agente, duración, espera y estado. |
| **Llamadas por hora** | Cuántas llamadas hubo en cada hora del día, por cola. |
| **Gráfico Llamadas por hora** | Lo mismo que el anterior, en gráfica de barras. |
| **Llamadas por Agente** | Llamadas contestadas, duración total, promedio y la más larga de cada agente. |
| **Tiempo de Espera** | Cuántas llamadas esperaron 0–10 s, 11–20 s, etc., y la espera promedio y mayor. |
| **Tiempo de Sesión** | Cada inicio y cierre de sesión de los agentes, con su tiempo en llamadas. |
| **Éxito de Llamadas Entrantes** | Por cola: llamadas exitosas, abandonadas y tiempo de espera. |
| **Detalle de Pausas por Agente** | Cada pausa de cada agente, con hora de inicio, fin y duración. |
| **Información de Agentes** | Resumen por agente: sesión, llamadas, pausas, por cola. |
| **Troncales por hora** | Cuántas llamadas usó cada troncal en cada hora. |
| **Recorrido del Agente** | Todo lo que hizo un agente en orden: sesión, pausas y llamadas. |
| **Monitoreo de Agentes** | En vivo: estado de cada agente en cada cola. |
| **Monitoreo Llamadas Entrantes** | En vivo: llamadas en espera y atendidas de cada cola. |
| **Monitoreo de Campaña** | En vivo: contadores, llamadas en curso y agentes de una campaña. |
| **Panel de Campañas Entrantes** y **Panel de Campañas Salientes** | En vivo: los agentes de cada campaña y lo que hacen. |

Los reportes «en vivo» se actualizan solos; los demás muestran el día de hoy hasta que se cambia el
filtro.

## Paso 1. Filtrar un reporte

Todos los reportes con tabla filtran igual. Este ejemplo usa **Detalle de Llamadas**.

![Detalle de Llamadas: filtro](../img/callcenter/cc-rep-01-detalle.png)

1. **Mostrar Filtro.** Abre y cierra la franja del filtro.
2. **Fecha de inicio.** Primer día del reporte; la **Fecha de fin** es el último. Escriba la fecha o
   use el calendario.
3. **Tipo.** **Entrante**, **Saliente** o cualquier tipo. Al cambiarlo, el reporte se actualiza.
4. **No. de agente.** Solo las llamadas de un agente, por ejemplo **8001 - Ventas turno mañana**.
5. **Estado.** Solo las llamadas **Exitosa**, **Abandonada**, **Fallida**, etc.
6. **Filtro aplicado.** Lo que el reporte está filtrando; la **x** de cada aviso quita ese filtro.

Pulse **Filtrar** para aplicar las fechas. El encabezado de la tabla dice el total, por ejemplo
**Total: 15 llamadas**.

## Paso 2. Descargar un reporte

![Detalle de Llamadas: descargar](../img/callcenter/cc-rep-02-descargar.png)

1. **Descargar.** Abre el menú de descarga. Se descarga lo mismo que muestra la tabla, con el
   filtro aplicado.
2. **CSV.** Archivo de texto separado por comas; lo abre cualquier hoja de cálculo.
3. **Hoja de cálculo.** Archivo `.xls` para Excel o LibreOffice Calc.
4. **PDF.** Archivo listo para imprimir.

El archivo se llama como el reporte, con la fecha y la hora, por ejemplo
`Detalle de llamadas-20261217.005404.csv`.

## Paso 3. Revisar las llamadas por agente

![Llamadas por Agente](../img/callcenter/cc-rep-03-por-agente.png)

1. **Tipo.** Cada agente tiene una fila para las llamadas **Entrante** y otra para las **Saliente**.
2. **Total.** La suma de todos los agentes; en el ejemplo, 25 llamadas (11 entrantes y 14 salientes).
3. **Campañas entrantes.** Gráfica con las llamadas contestadas por cada agente; abajo hay otra para
   las **Campañas salientes**.

## Paso 4. Revisar el tiempo de sesión

![Tiempo de Sesión](../img/callcenter/cc-rep-04-sesion.png)

1. **Cola entrante.** Solo los agentes de una cola.
2. **Tipo.** **Detallado** muestra cada sesión; **General**, una fila por agente.
3. **Consultar.** Aplica el filtro.
4. **Total.** Tiempo total de sesión y de llamadas. La columna **Servicio (%)** dice qué parte de la
   sesión pasó el agente en llamadas; una sesión todavía abierta dice **EN SESIÓN**.

## Paso 5. Revisar las pausas

![Reporte de Pausas](../img/callcenter/cc-rep-05-pausas.png)

1. **Una columna por pausa.** Cada pausa creada en [Pausas](05-pausas.md), por ejemplo **Comida**,
   con el tiempo que pasó cada agente en ella.
2. **Total.** La suma de todos los agentes.

Para ver cada pausa con su hora, use **Detalle de Pausas por Agente** (paso 12).

## Paso 6. Seguir una campaña en vivo

![Monitoreo de Campaña](../img/callcenter/cc-rep-06-monitoreo.png)

1. **Campaña.** Elija la campaña, entrante o saliente, por ejemplo **Atención a clientes**.
2. **Datos de la campaña.** Cola, fechas y horario; debajo están los contadores (total, abandonadas,
   terminadas), la duración de las llamadas, las llamadas que se están marcando y los agentes con
   su estado (**Libre**, en llamada o **Sin sesión** si no han iniciado sesión).

**Llamadas conectadas** cuenta las llamadas que están en curso en ese momento.

Para seguir a todos los agentes y colas a la vez, vea [Monitoreo en vivo](11-monitoreo.md).

## Paso 7. Ver el recorrido de un agente

![Recorrido del Agente](../img/callcenter/cc-rep-07-recorrido.png)

1. **Agente.** Elija un agente o deje **(Todos los agentes)**.
2. **Incluir espera.** **Sí** agrega las pausas de tipo espera (Hold).
3. **Eventos en orden.** Cada **Inicio de sesión**, **Cierre de sesión**, **Pausa**,
   **Llamada entrante** y **Llamada saliente**, con su hora y duración. En las llamadas salientes, el
   detalle dice el número y cómo terminó, por ejemplo **(Exitosa)**.

## Paso 8. Ver las llamadas de cada hora

![Llamadas por hora](../img/callcenter/cc-rep-08-por-hora.png)

1. **Hora.** Una fila por cada hora del día, de **00:00** a **23:00**.
2. **Una columna por cola.** Las llamadas que entraron a cada cola en esa hora, por ejemplo la cola
   **500**.
3. **Todas.** La suma de todas las colas. Al final de la tabla está la fila **Total**.

## Paso 9. Ver las llamadas por hora en una gráfica

![Gráfico Llamadas por hora](../img/callcenter/cc-rep-09-grafico.png)

1. **Gráfica.** Una barra por hora para **Todas**, **Completadas** y **Abandonadas**; así se ven de
   un vistazo las horas con más llamadas.
2. **Una columna por cola.** Debajo está la misma tabla de **Llamadas por hora**.

## Paso 10. Revisar cuánto esperan los clientes

![Tiempo de Espera](../img/callcenter/cc-rep-10-espera.png)

1. **Llamadas por segundos de espera.** Cuántas llamadas esperaron de 0 a 10 segundos, de 11 a 20,
   y así hasta **61 >** (más de un minuto). En el ejemplo, 26 llamadas esperaron 10 segundos o menos.
2. **Tiempo promedio de espera.** En segundos, por cola.
3. **Espera mayor.** La espera más larga del periodo, en segundos.

## Paso 11. Ver cuántas llamadas se atendieron

![Éxito de Llamadas Entrantes](../img/callcenter/cc-rep-11-exito.png)

1. **Exitosas.** Las llamadas que contestó un agente; en el ejemplo, 31.
2. **Abandonadas.** Las que colgó el cliente antes de que lo atendieran; en el ejemplo, 4.
3. **Tiempo de espera.** El tiempo total que esperaron los clientes de esa cola. La última columna
   dice el **Total de llamadas**.

## Paso 12. Ver cada pausa con su hora

![Detalle de Pausas por Agente](../img/callcenter/cc-rep-12-pausas-agente.png)

1. **Nombre de la pausa.** Cuál tomó el agente, por ejemplo **Comida**.
2. **Desde.** Fecha y hora en que empezó; **Hasta** dice cuándo terminó.
3. **Duración.** Cuánto duró cada pausa. La fila **Total** suma todas.

## Paso 13. Ver el resumen de un agente

![Información de Agentes](../img/callcenter/cc-rep-13-info-agentes.png)

1. **Datos de conexión.** Primera conexión y última desconexión del agente en el periodo.
2. **Tiempo de conexión.** Cuánto tiempo estuvo en sesión; debajo, el **Número de conexiones**.
3. **Llamadas entrantes.** Cuántas atendió, cuántas por hora y cuánto tiempo pasó en ellas. Al final
   está el **Motivo de no disponibilidad**, con sus pausas.

## Paso 14. Ver el uso de las troncales

![Troncales por hora](../img/callcenter/cc-rep-14-troncales.png)

1. **Periodo de tiempo.** Una fila por cada hora con llamadas.
2. **Ingresadas.** Las llamadas que llegaron por la troncal en esa hora; **Contestadas** dice
   cuántas se atendieron.
3. **Abandonadas.** Las que colgaron antes de ser atendidas. La fila **TOTAL** suma el día.

## Cómo comprobar

- En **Detalle de Llamadas**, el total coincide con la suma de **Llamadas por Agente** más las
  abandonadas (que no tienen agente) y las salientes que se conectaron pero no se completaron
  (llamadas muy cortas o colgadas): **Llamadas por Agente** solo cuenta las que se completaron.
- Descargue el reporte en **CSV** y ábralo: tiene las mismas filas que la tabla.
- En **Monitoreo de Campaña**, cuando un agente inicia sesión en la consola, su fila pasa de
  **Sin sesión** a **Libre**.

## Si algo falla

| Lo que ve | Qué hacer |
| --- | --- |
| El reporte sale vacío | Revise las fechas del filtro: por omisión solo muestra el día de hoy. |
| Faltan las llamadas de un agente | Revise que el filtro **No. de agente** diga **(Todos los agentes)** y quite los avisos de **Filtro aplicado** con su **x**. |
| Las gráficas no aparecen | Recargue la página; si sigue igual, revise que esté instalado el paquete `tlania-framework`, que trae la biblioteca de gráficas. |
| Los reportes en vivo no cambian | Revise que el servicio del marcador esté en marcha en Call Center › Configuración. |

## Para el técnico

- Las llamadas entrantes están en `call_entry` y las salientes en `calls`, en la base `call_center`;
  las sesiones y pausas, en `audit` (`id_break` vacío es una sesión).
- Los reportes en vivo (monitoreo y paneles) se conectan al marcador por ECCP; si el marcador está
  detenido, se quedan sin datos.
- Las gráficas usan Chart.js local (`/libs/js/chart.js/chart.umd.min.js`), así que funcionan sin
  conexión a Internet.

---

[← Anterior](09-consola-de-agente.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](11-monitoreo.md)
