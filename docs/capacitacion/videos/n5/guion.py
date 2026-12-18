"""N5 · Reportes, monitoreo y fallas (lessons 21-centro-de-llamadas/10, 11, 12). Live on the lab central, plus guide figures.
Read-only: the lab already holds the day of calls the guide's screenshots were taken from (2026-12-17: agent 8001 «Ventas
turno mañana», queue 500, campaign «Atención a clientes», pause Comida). The reports are opened with that date in their
filter (the date is fixed, so a take after midnight still shows the same data); on camera only filters change (Tipo:
Entrante, the export menu is opened). The live monitors show whatever the dialer has now, so no live number is quoted.
The stopped dialer is the guide figure: the dialer, the agent session and the services are never touched."""
import sys; sys.path.insert(0, 'herramientas')
import narracion_base
from narracion_base import Leccion

DIADEMA = '/home/desarrollo/tlania-work/video/n1/img/tania-agente-diadema.png'   # cuerpodiademas.png without background
GUIA = '/home/desarrollo/tlania-work/tlania-docs/docs/capacitacion/img/callcenter/'
narracion_base.SERIES.setdefault('N', ('#0E6E8C', '#4CC3E6', 'cenefa_flores_abanico', 'tania-agente-diadema.png'))
narracion_base.SERIES_NOMBRE.setdefault('N', 'Centro de llamadas')

L = Leccion('n5', 'N5', 'N5 · Reportes, monitoreo y fallas',
            imagenes=[(DIADEMA, 'tania-agente-diadema.png'), GUIA + 'cc-falla-01-marcador.png'],
            decir={'Call Center': 'col center', 'CSV': 'ce ese ve', 'PDF': 'pe de efe', 'LibreOffice Calc': 'libre ofis calc',
                   'Excel': 'éxcel', 'Connection refused': 'conécshon refiúsd', 'A8001,0': 'a ocho mil uno coma cero',
                   'DESCONECTADO': 'desconectado'})
L.R = L.TC = 'img/tania-agente-diadema.png'   # series N: Tania with headset on the cover and the lesson cards
L.out['voz']['motor'] = 'local'               # never ElevenLabs for this series
L.out['marca']['edicionSub'] = 'Edición 0.1.0-beta.2'
# The guide's screenshot is a whole page with the warning at the top: crop the header and the warning (with its box 1)
# so it reads at video size.
from PIL import Image
Image.open(L.dir / 'img' / 'cc-falla-01-marcador.png').crop((240, 60, 1366, 330)).save(L.dir / 'img' / 'cc-falla-01-aviso.png')
FALLA = 'img/cc-falla-01-aviso.png'

L.portada('Reportes, monitoreo y fallas', 'Vea en vivo cómo va el equipo y qué hacer si algo falla.')
L.hola([('Reportes', 'reportes'), ('Filtrar y descargar', 'filtrarlos'), ('Monitoreo en vivo', 'monitoreo'), ('Si algo falla', 'falla')],
       'Hola, soy Tania. En este número: los reportes del Call Center, cómo filtrarlos y descargarlos, el monitoreo en vivo y qué hacer si algo falla.')

# ---- Lesson 1: Reportes del Call Center (21/10) ----
C1 = L.card('01', 'Lección 1 de 3 · Centro de llamadas', 'Reportes del Call Center', bajada='Call Center › Reportes')
L.seg('b1', 'Los reportes muestran lo que pasó: las llamadas de cada agente, la espera de los clientes, las sesiones, las pausas y las campañas.', C1)
L.seg('b2', 'Por ejemplo, al final del día el supervisor revisa cuántas llamadas atendió el agente 8001, Ventas turno mañana, en cada campaña.', C1)
AB = L.card('01', 'Antes de empezar', 'Llamadas y marcador', L.T, 'Sin llamadas atendidas, los reportes salen vacíos.')
L.seg('b3', 'Antes de empezar: debe haber llamadas atendidas por agentes; sin ellas, los reportes salen vacíos.', AB)
L.seg('b4', 'Los reportes leen lo que guarda el marcador: su servicio debe estar en marcha.', AB)

L.seg('c1', 'Están en Call Center, Reportes. El menú tiene 17 reportes; todos se pueden filtrar por fechas y descargar.')
L.seg('c2', 'Los reportes en vivo, como Monitoreo de Agentes, se actualizan solos; los demás muestran el día de hoy hasta que se cambia el filtro.')

L.seg('d1', 'Paso 1. Filtrar un reporte. Todos los reportes con tabla filtran igual; por ejemplo, Detalle de Llamadas.')
L.seg('d2', '1. Mostrar Filtro abre y cierra la franja del filtro.')
L.seg('d3', '2. Fecha de inicio: el primer día del reporte; la Fecha de fin es el último. Escriba la fecha o use el calendario.')
L.seg('d4', '3. Tipo: Entrante, Saliente o cualquier tipo. Al cambiarlo, el reporte se actualiza; aquí elegimos Entrante.', min=11)
L.seg('d5', '4. No. de agente: solo las llamadas de un agente, por ejemplo 8001, Ventas turno mañana.')
L.seg('d6', '5. Estado: solo las llamadas Exitosa, Abandonada, Fallida, y otras.')
L.seg('d7', '6. Filtro aplicado: lo que el reporte está filtrando. La x de cada aviso quita ese filtro.')
L.seg('d8', 'Pulse Filtrar para aplicar las fechas. El encabezado de la tabla dice el total de llamadas.')

L.seg('e1', 'Paso 2. Descargar un reporte. 1. Descargar abre el menú: se descarga lo que muestra la tabla, con el filtro aplicado.')
L.seg('e2', '2. CSV, texto separado por comas. 3. Hoja de cálculo, para Excel o LibreOffice Calc. 4. PDF, listo para imprimir.')
L.seg('e3', 'El archivo se llama como el reporte, con la fecha y la hora.')

L.seg('f1', 'Paso 3. Abra Llamadas por Agente. 1. Tipo: cada agente tiene una fila para las llamadas Entrante y otra para las Saliente.')
L.seg('f2', '2. Total: la suma de todos los agentes. 3. Campañas entrantes: la gráfica de llamadas contestadas por agente; abajo, la de salientes.')

L.seg('g1', 'Paso 4. Tiempo de Sesión. 1. Cola entrante: solo los agentes de una cola. 2. Tipo: Detallado, cada sesión; General, una fila por agente.')
L.seg('g2', '3. Consultar aplica el filtro. 4. Total: el tiempo de sesión y de llamadas; Servicio dice qué parte de la sesión pasó en llamadas.')

L.seg('h1', 'Paso 5. Reporte de Pausas. 1. Una columna por pausa, por ejemplo Comida, con el tiempo de cada agente. 2. Total: la suma de todos.')

L.seg('i1', 'Paso 6. Monitoreo de Campaña sigue una campaña en vivo. 1. Campaña: elija una, por ejemplo Atención a clientes.')
L.seg('i2', '2. Datos de la campaña: cola, fechas y horario; debajo, los contadores, las llamadas que se marcan y los agentes con su estado.')

L.seg('j1', 'Paso 7. Recorrido del Agente. 1. Agente: uno, o Todos los agentes. 2. Incluir espera: Sí agrega las pausas de tipo espera.')
L.seg('j2', '3. Los eventos en orden: sesiones, pausas y llamadas, con su hora y duración. En las salientes, el número y cómo terminó.')

L.seg('k1', 'Paso 8. Llamadas por hora. 1. Una fila por hora del día. 2. Una columna por cola, por ejemplo la 500. 3. Todas: la suma de las colas.')
L.seg('k2', 'Paso 9. Gráfico Llamadas por hora: una barra por hora para Todas, Completadas y Abandonadas. Debajo, la misma tabla.')
L.seg('k3', 'Paso 10. Tiempo de Espera. 1. Las llamadas por segundos de espera: de 0 a 10, de 11 a 20, y así; aquí, 26 esperaron 10 o menos.')
L.seg('k4', '2. Tiempo promedio de espera, en segundos, por cola. 3. Espera mayor: la más larga del periodo.')
L.seg('k5', 'Paso 11. Éxito de Llamadas Entrantes. 1. Exitosas: las que contestó un agente, aquí 31. 2. Abandonadas: aquí 4.')
L.seg('k6', '3. Tiempo de espera: el total que esperaron los clientes de esa cola. La última columna dice el total de llamadas.')
L.seg('k7', 'Paso 12. Detalle de Pausas por Agente. 1. Nombre de la pausa. 2. Desde: cuándo empezó; Hasta, cuándo terminó. 3. Duración.')
L.seg('k8', 'Paso 13. Información de Agentes. 1. Datos de conexión. 2. Tiempo de conexión y número de conexiones. 3. Llamadas entrantes.')
L.seg('k9', 'Paso 14. Troncales por hora. 1. Una fila por cada hora con llamadas. 2. Ingresadas y Contestadas. 3. Abandonadas.')

CK = L.card('01', 'Cómo comprobar', 'Los reportes', L.T, 'La descarga, igual que la tabla.')
L.seg('l1', 'Cómo comprobar: descargue el reporte en CSV y ábralo. Tiene las mismas filas que la tabla.', CK)

# ---- Lesson 2: Monitoreo en vivo (21/11) ----
C2 = L.card('02', 'Lección 2 de 3 · Centro de llamadas', 'Monitoreo en vivo', bajada='Call Center › Reportes')
L.seg('m1', 'Las pantallas de monitoreo muestran lo que pasa ahora: qué hace cada agente y cuántas llamadas esperan. Se actualizan solas.', C2)
L.seg('m2', 'Por ejemplo, el supervisor ve que el agente 8001 pasa de disponible a en llamada cuando contesta, y a en pausa cuando sale a comer.', C2)
AB2 = L.card('02', 'Antes de empezar', 'Agentes, campaña y marcador', L.T, 'El marcador, en marcha.')
L.seg('m3', 'Antes de empezar: debe haber agentes en las colas y, para los paneles, una campaña activa. El marcador debe estar en marcha.', AB2)

L.seg('n1', 'Paso 1. Abra Monitoreo de Agentes. 1. Horario del turno: Desde y Hasta limitan los totales; pulse Aplicar. Por omisión, todo el día.')
L.seg('n2', '2. Estado actual: en llamada, disponible, en pausa con su nombre, o DESCONECTADO si no ha iniciado sesión; con el tiempo en ese estado.')
L.seg('n3', '3. Total de llamadas que atendió el agente en ese horario. A la derecha, el tiempo en sesión, en llamadas, en pausas y en espera.')
L.seg('n4', '4. Total de la cola: la suma de sus agentes. Si un agente está en varias colas, aparece en cada una.')
L.seg('o1', 'Paso 2. Monitoreo Llamadas Entrantes. 1. Llamadas en espera: clientes en la cola, sin agente. 2. Abandonadas: colgaron antes.')
L.seg('o2', '3. Contestadas: las que un agente atiende ahora. 4. Ingresadas: todas las que entraron hoy. Terminadas: las atendidas que ya colgaron.')
L.seg('p1', 'Paso 3. Panel de Campañas Entrantes. 1. Horario, igual que en el paso 1. 2. Contadores del día: total, en cola, conectadas, abandonadas.')
L.seg('p2', '3. Llamadas activas: las que todavía no tienen agente. 4. Agentes: cada uno con su campaña y su estado: Libre, Ocupado o Sin sesión.')
L.seg('p3', 'Solo cuentan las llamadas que llegan dentro del horario de la campaña: una llamada fuera de él entra a la cola, pero no sale en el panel.')
L.seg('p4', 'El Panel de Campañas Salientes tiene las mismas partes; ahí, Llamadas activas muestra los números que el marcador está marcando.')

CK2 = L.card('02', 'Cómo comprobar', 'El monitoreo', L.T, 'El estado cambia sin recargar.')
L.seg('q1', 'Cómo comprobar: con Monitoreo de Agentes abierto, inicie sesión con el 8001 en la consola. Sin recargar, pasa de DESCONECTADO a disponible.', CK2)

# ---- Lesson 3: Si algo falla en el Call Center (21/12) ----
C3 = L.card('03', 'Lección 3 de 3 · Centro de llamadas', 'Si algo falla', bajada='Primero, el marcador.')
L.seg('r1', 'Casi todo en el Call Center depende del marcador. Lo primero es revisar si está en marcha.', C3)
L.fig('s1', 'Paso 1. Con el marcador detenido, las pantallas del Call Center muestran un aviso que termina en Connection refused.', FALLA)
L.fig('s2', '1. Aviso de error: el monitoreo y los paneles se quedan sin datos. En la consola, Ingresar dice No se puede iniciar la sesión del agente.', FALLA)
L.seg('s3', 'Para arreglarlo, abra Call Center, Configuración. Aquí, Estado actual dice En ejecución: el marcador está en marcha.')
L.seg('s4', 'Si dice Detenido, este botón dice Iniciar: púlselo y recargue la pantalla del aviso. Si vuelve a detenerse, avise al técnico.')

T2 = [('No le llegan llamadas', 'no le llegan'), ('Llega sin campaña', 'sin campaña'), ('La saliente no marca', 'no marca'),
      ('Vuelve a llamar al cliente', 'vuelve a llamar'), ('Reportes vacíos', 'vacíos'), ('Muchas pestañas', 'pestañas')]
L.lista('t1', 'Paso 2. Si no le llegan llamadas al agente: que no esté en pausa, que su teléfono esté conectado y que esté en la cola como A8001,0.', 'Paso 2', 'Buscar lo que le pasa', T2, 0, '03')
L.lista('t2', 'Si la llamada llega sin campaña, guion ni formulario: la campaña está inactiva, o la llamada llegó fuera de su horario.', 'Paso 2', 'Buscar lo que le pasa', T2, 1, '03')
L.lista('t3', 'Si la campaña saliente no marca: que esté Activa, en sus fechas y su horario, con números sin llamar y un agente en sesión en su cola.', 'Paso 2', 'Buscar lo que le pasa', T2, 2, '03')
L.lista('t4', 'Si la central vuelve a llamar a un cliente, el agente colgó antes del Umbral de llamada corta; el marcador lo reintenta hasta completar los Intentos.', 'Paso 2', 'Buscar lo que le pasa', T2, 3, '03')
L.lista('t5', 'Si los reportes salen vacíos, revise las fechas del filtro. Si el monitoreo no cambia, recargue la página y revise el marcador.', 'Paso 2', 'Buscar lo que le pasa', T2, 4, '03')
L.lista('t6', 'Con muchas pestañas de monitoreo abiertas, otras páginas de la central tardan en abrir: cierre las que no use.', 'Paso 2', 'Buscar lo que le pasa', T2, 5, '03')

L.seg('u1', 'Cómo comprobar que funciona: Configuración dice En ejecución, y Monitoreo de Agentes muestra la tabla de agentes, sin aviso de error.')

res = [('Reportes: filtrar y descargar', 'filtran'), ('Monitoreo en vivo', 'monitoreo'), ('Si algo falla: el marcador', 'marcador')]
L.lista('y1', 'Resumen. Los reportes se filtran por fechas, tipo, agente y estado, y se descargan en CSV, hoja de cálculo o PDF.', 'Resumen', 'Lo que vimos', res, 0, '04', L.P)
L.lista('y2', 'El monitoreo en vivo muestra qué hace cada agente y cuántas llamadas esperan en cada cola.', 'Resumen', 'Lo que vimos', res, 1, '04', L.P)
L.lista('y3', 'Y si algo falla, revise primero el marcador, en Call Center, Configuración.', 'Resumen', 'Lo que vimos', res, 2, '04', L.P)
L.cierre('K10 · Receta: centro de atención', 'Una cola con agentes y una campaña de salida, de principio a fin.', 'la receta del centro de atención')
L.guardar()
