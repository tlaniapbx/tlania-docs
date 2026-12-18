# Guion del video N5 · Reportes, monitoreo y fallas

Narrado por Tania con la voz local (Clonar-voz, «Kelyn», semilla 42). Fuente: guía N5
(`tlania-work/tlania-docs/docs/capacitacion/guias/N5-reportes-y-monitoreo.md`), lecciones
`21-centro-de-llamadas/10-reportes`, `11-monitoreo` y `12-si-algo-falla`. Se genera con `herramientas/guiones/n5.py`
(esta tabla es su copia legible). Las secciones «Si algo falla» de las lecciones 10 y 11 entran en el paso 2 de la
lección 12, que las repite; «Para el técnico» queda en el PDF.

- **Central:** VM 110 del laboratorio pve1. **Serie N:** acento `#0E6E8C`, brillo `#4CC3E6`, cenefa `cenefa_flores_abanico`.
- **Tania:** `tania-agente-diadema.png` en portada, tarjetas de lección y cierre.
- **Leyenda:** `T` tarjeta, `V` en vivo, `F` figura de la guía (con sus recuadros).

## Lo que ya tiene la central y lo que pasa en cámara

Solo lectura. El laboratorio ya tiene el día de llamadas del que salieron las capturas de la guía (2026-12-17: el agente
8001 «Ventas turno mañana», la cola 500, la campaña «Atención a clientes», la pausa Comida). Nada se crea ni se borra.

| Pantalla | En cámara | Lo borra `limpiar` |
|---|---|---|
| Los 12 reportes con tabla (pasos 1 a 5 y 7 a 14) | se abren con el día 2026-12-17 en su filtro (los mismos parámetros que envía su formulario), para que una toma después de medianoche muestre los mismos datos | — |
| Detalle de Llamadas | se abre el filtro y se cambia **Tipo** a **Entrante**; se abre el menú **Descargar** sin descargar nada | — (el filtro no se guarda) |
| Monitoreo de Campaña, Monitoreo de Agentes, Monitoreo Llamadas Entrantes y los dos paneles | se muestran en vivo; los subtítulos no citan sus números, que cambian con el día | — |
| Call Center › Configuración | se señala **Estado actual** y el botón **Detener**; **no se pulsa** | — |

- **Nunca se detiene el marcador ni se inicia sesión de agente:** el aviso del marcador detenido (lección 3, paso 1)
  es la figura de la guía `img/callcenter/cc-falla-01-marcador.png`, recortada a la cabecera y el aviso (`n5/img/cc-falla-01-aviso.png`, la hace `n5.py`), con su recuadro.
- **Recorte:** los 14 pasos de la lección 10 salen todos; los pasos 8 a 14 van en uno o dos segmentos cada uno.
  La comprobación con el total de Detalle de Llamadas no se dice: en el laboratorio el total (57) no coincide con
  Llamadas por Agente más las abandonadas (50 + 4); se anota como diferencia con la fuente.
- **Diferencias con la fuente:** el ejemplo de la guía en Llamadas por Agente dice 25 llamadas (11 y 14); el
  laboratorio tiene ahora 50 (31 y 19), así que el subtítulo no da la cifra. Tiempo de Espera (26) y Éxito de Llamadas
  Entrantes (31 y 4) sí coinciden con la guía y se dicen.
- `lab.js n5 estado` comprueba agentes, extensiones callback, campañas entrantes y salientes, y el estado del marcador
  (`n5/build/estado-antes.json` y `estado-antes.err`).

## Guion

| # | Tipo | Subtítulo |
|---|---|---|
| a1 | T | Centro de llamadas: reportes, monitoreo y fallas. |
| a2 | T | Hola, soy Tania. En este número: los reportes del Call Center, cómo filtrarlos y descargarlos, el monitoreo en vivo y qué hacer si algo falla. |
| b1 | T | Los reportes muestran lo que pasó: las llamadas de cada agente, la espera de los clientes, las sesiones, las pausas y las campañas. |
| b2 | T | Por ejemplo, al final del día el supervisor revisa cuántas llamadas atendió el agente 8001, Ventas turno mañana, en cada campaña. |
| b3 | T | Antes de empezar: debe haber llamadas atendidas por agentes; sin ellas, los reportes salen vacíos. |
| b4 | T | Los reportes leen lo que guarda el marcador: su servicio debe estar en marcha. |
| c1 | V | Están en Call Center, Reportes. El menú tiene 17 reportes; todos se pueden filtrar por fechas y descargar. |
| c2 | V | Los reportes en vivo, como Monitoreo de Agentes, se actualizan solos; los demás muestran el día de hoy hasta que se cambia el filtro. |
| d1 | V | Paso 1. Filtrar un reporte. Todos los reportes con tabla filtran igual; por ejemplo, Detalle de Llamadas. |
| d2 | V | 1. Mostrar Filtro abre y cierra la franja del filtro. |
| d3 | V | 2. Fecha de inicio: el primer día del reporte; la Fecha de fin es el último. Escriba la fecha o use el calendario. |
| d4 | V | 3. Tipo: Entrante, Saliente o cualquier tipo. Al cambiarlo, el reporte se actualiza; aquí elegimos Entrante. |
| d5 | V | 4. No. de agente: solo las llamadas de un agente, por ejemplo 8001, Ventas turno mañana. |
| d6 | V | 5. Estado: solo las llamadas Exitosa, Abandonada, Fallida, y otras. |
| d7 | V | 6. Filtro aplicado: lo que el reporte está filtrando. La x de cada aviso quita ese filtro. |
| d8 | V | Pulse Filtrar para aplicar las fechas. El encabezado de la tabla dice el total de llamadas. |
| e1 | V | Paso 2. Descargar un reporte. 1. Descargar abre el menú: se descarga lo que muestra la tabla, con el filtro aplicado. |
| e2 | V | 2. CSV, texto separado por comas. 3. Hoja de cálculo, para Excel o LibreOffice Calc. 4. PDF, listo para imprimir. |
| e3 | V | El archivo se llama como el reporte, con la fecha y la hora. |
| f1 | V | Paso 3. Abra Llamadas por Agente. 1. Tipo: cada agente tiene una fila para las llamadas Entrante y otra para las Saliente. |
| f2 | V | 2. Total: la suma de todos los agentes. 3. Campañas entrantes: la gráfica de llamadas contestadas por agente; abajo, la de salientes. |
| g1 | V | Paso 4. Tiempo de Sesión. 1. Cola entrante: solo los agentes de una cola. 2. Tipo: Detallado, cada sesión; General, una fila por agente. |
| g2 | V | 3. Consultar aplica el filtro. 4. Total: el tiempo de sesión y de llamadas; Servicio dice qué parte de la sesión pasó en llamadas. |
| h1 | V | Paso 5. Reporte de Pausas. 1. Una columna por pausa, por ejemplo Comida, con el tiempo de cada agente. 2. Total: la suma de todos. |
| i1 | V | Paso 6. Monitoreo de Campaña sigue una campaña en vivo. 1. Campaña: elija una, por ejemplo Atención a clientes. |
| i2 | V | 2. Datos de la campaña: cola, fechas y horario; debajo, los contadores, las llamadas que se marcan y los agentes con su estado. |
| j1 | V | Paso 7. Recorrido del Agente. 1. Agente: uno, o Todos los agentes. 2. Incluir espera: Sí agrega las pausas de tipo espera. |
| j2 | V | 3. Los eventos en orden: sesiones, pausas y llamadas, con su hora y duración. En las salientes, el número y cómo terminó. |
| k1 | V | Paso 8. Llamadas por hora. 1. Una fila por hora del día. 2. Una columna por cola, por ejemplo la 500. 3. Todas: la suma de las colas. |
| k2 | V | Paso 9. Gráfico Llamadas por hora: una barra por hora para Todas, Completadas y Abandonadas. Debajo, la misma tabla. |
| k3 | V | Paso 10. Tiempo de Espera. 1. Las llamadas por segundos de espera: de 0 a 10, de 11 a 20, y así; aquí, 26 esperaron 10 o menos. |
| k4 | V | 2. Tiempo promedio de espera, en segundos, por cola. 3. Espera mayor: la más larga del periodo. |
| k5 | V | Paso 11. Éxito de Llamadas Entrantes. 1. Exitosas: las que contestó un agente, aquí 31. 2. Abandonadas: aquí 4. |
| k6 | V | 3. Tiempo de espera: el total que esperaron los clientes de esa cola. La última columna dice el total de llamadas. |
| k7 | V | Paso 12. Detalle de Pausas por Agente. 1. Nombre de la pausa. 2. Desde: cuándo empezó; Hasta, cuándo terminó. 3. Duración. |
| k8 | V | Paso 13. Información de Agentes. 1. Datos de conexión. 2. Tiempo de conexión y número de conexiones. 3. Llamadas entrantes. |
| k9 | V | Paso 14. Troncales por hora. 1. Una fila por cada hora con llamadas. 2. Ingresadas y Contestadas. 3. Abandonadas. |
| l1 | T | Cómo comprobar: descargue el reporte en CSV y ábralo. Tiene las mismas filas que la tabla. |
| m1 | T | Las pantallas de monitoreo muestran lo que pasa ahora: qué hace cada agente y cuántas llamadas esperan. Se actualizan solas. |
| m2 | T | Por ejemplo, el supervisor ve que el agente 8001 pasa de disponible a en llamada cuando contesta, y a en pausa cuando sale a comer. |
| m3 | T | Antes de empezar: debe haber agentes en las colas y, para los paneles, una campaña activa. El marcador debe estar en marcha. |
| n1 | V | Paso 1. Abra Monitoreo de Agentes. 1. Horario del turno: Desde y Hasta limitan los totales; pulse Aplicar. Por omisión, todo el día. |
| n2 | V | 2. Estado actual: en llamada, disponible, en pausa con su nombre, o DESCONECTADO si no ha iniciado sesión; con el tiempo en ese estado. |
| n3 | V | 3. Total de llamadas que atendió el agente en ese horario. A la derecha, el tiempo en sesión, en llamadas, en pausas y en espera. |
| n4 | V | 4. Total de la cola: la suma de sus agentes. Si un agente está en varias colas, aparece en cada una. |
| o1 | V | Paso 2. Monitoreo Llamadas Entrantes. 1. Llamadas en espera: clientes en la cola, sin agente. 2. Abandonadas: colgaron antes. |
| o2 | V | 3. Contestadas: las que un agente atiende ahora. 4. Ingresadas: todas las que entraron hoy. Terminadas: las atendidas que ya colgaron. |
| p1 | V | Paso 3. Panel de Campañas Entrantes. 1. Horario, igual que en el paso 1. 2. Contadores del día: total, en cola, conectadas, abandonadas. |
| p2 | V | 3. Llamadas activas: las que todavía no tienen agente. 4. Agentes: cada uno con su campaña y su estado: Libre, Ocupado o Sin sesión. |
| p3 | V | Solo cuentan las llamadas que llegan dentro del horario de la campaña: una llamada fuera de él entra a la cola, pero no sale en el panel. |
| p4 | V | El Panel de Campañas Salientes tiene las mismas partes; ahí, Llamadas activas muestra los números que el marcador está marcando. |
| q1 | T | Cómo comprobar: con Monitoreo de Agentes abierto, inicie sesión con el 8001 en la consola. Sin recargar, pasa de DESCONECTADO a disponible. |
| r1 | T | Casi todo en el Call Center depende del marcador. Lo primero es revisar si está en marcha. |
| s1 | F | Paso 1. Con el marcador detenido, las pantallas del Call Center muestran un aviso que termina en Connection refused. |
| s2 | F | 1. Aviso de error: el monitoreo y los paneles se quedan sin datos. En la consola, Ingresar dice No se puede iniciar la sesión del agente. |
| s3 | V | Para arreglarlo, abra Call Center, Configuración. Aquí, Estado actual dice En ejecución: el marcador está en marcha. |
| s4 | V | Si dice Detenido, este botón dice Iniciar: púlselo y recargue la pantalla del aviso. Si vuelve a detenerse, avise al técnico. |
| t1 | T | Paso 2. Si no le llegan llamadas al agente: que no esté en pausa, que su teléfono esté conectado y que esté en la cola como A8001,0. |
| t2 | T | Si la llamada llega sin campaña, guion ni formulario: la campaña está inactiva, o la llamada llegó fuera de su horario. |
| t3 | T | Si la campaña saliente no marca: que esté Activa, en sus fechas y su horario, con números sin llamar y un agente en sesión en su cola. |
| t4 | T | Si la central vuelve a llamar a un cliente, el agente colgó antes del Umbral de llamada corta; el marcador lo reintenta hasta completar los Intentos. |
| t5 | T | Si los reportes salen vacíos, revise las fechas del filtro. Si el monitoreo no cambia, recargue la página y revise el marcador. |
| t6 | T | Con muchas pestañas de monitoreo abiertas, otras páginas de la central tardan en abrir: cierre las que no use. |
| u1 | V | Cómo comprobar que funciona: Configuración dice En ejecución, y Monitoreo de Agentes muestra la tabla de agentes, sin aviso de error. |
| y1 | T | Resumen. Los reportes se filtran por fechas, tipo, agente y estado, y se descargan en CSV, hoja de cálculo o PDF. |
| y2 | T | El monitoreo en vivo muestra qué hace cada agente y cuántas llamadas esperan en cada cola. |
| y3 | T | Y si algo falla, revise primero el marcador, en Call Center, Configuración. |
| z1 | T | En el próximo video: la receta del centro de atención. |
| z2 | T | Toda la colección en tlaniapbx.com/capacitacion. |

## Cierre y limpieza

`node lab.js n5 limpiar` (no borra nada: comprueba que nadie quedó en sesión y que el marcador sigue en ejecución),
después `node lab.js n5 estado` y comparar con `n5/build/estado-antes.json`.
