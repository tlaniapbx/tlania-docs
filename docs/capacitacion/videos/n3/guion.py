"""N3 · Campañas entrantes y salientes (lessons 21-centro-de-llamadas/07, 08). Live on the lab central.
The lab already holds the guide's examples (queue 500 reserved, incoming campaign «Atención a clientes», outgoing
«Cobranza diciembre», URL «Ficha del cliente», three numbers in No Llamar): they are shown, never changed.
On camera: incoming campaign «Atención turno tarde», a test number in No Llamar (added and deleted on camera), and the
outgoing campaign «Cobranza enero» (created Inactiva, dates in January, two fictitious 555 numbers, never activated).
limpiar deletes the two campaigns. The queue reservation and the external URL are filled and cancelled: the screens
cannot delete them. The customer upload (Clientes) is not run: contacts cannot be deleted; its result is the guide figure."""
import sys; sys.path.insert(0, 'herramientas')
import narracion_base
from narracion_base import Leccion

DIADEMA = '/home/desarrollo/tlania-work/video/n1/img/tania-agente-diadema.png'   # cuerpodiademas.png without background
GUIA = '/home/desarrollo/tlania-work/tlania-docs/docs/capacitacion/img/callcenter/'
narracion_base.SERIES.setdefault('N', ('#0E6E8C', '#4CC3E6', 'cenefa_flores_abanico', 'tania-agente-diadema.png'))
narracion_base.SERIES_NOMBRE.setdefault('N', 'Centro de llamadas')

L = Leccion('n3', 'N3', 'N3 · Campañas entrantes y salientes',
            imagenes=[(DIADEMA, 'tania-agente-diadema.png'), GUIA + 'cc-clientes-01-cargar.png'],
            decir={'Call Center': 'col center', 'A8001,0': 'a ocho mil uno coma cero', '>>': 'flechas', '<<': 'flechas',
                   'URL': 'u erre ele', 'URLs': 'u erre eles', 'RFC': 'erre efe ce', 'UTF-8': 'u te efe ocho',
                   'PJSIP/trunk2': 'pe jota sip trunk dos', 'from-internal': 'from internal', 'PHONE': 'fon',
                   'AGENT_NUMBER': 'eiyent namber', '5550009004': 'cinco cinco cinco, cero cero cero, nueve cero cero cuatro',
                   '14:00': 'catorce horas', '20:00': 'veinte horas', '9:00': 'nueve', '18:00': 'dieciocho horas',
                   'JSONP': 'yeison pe', 'Máx.': 'Máximo'})
L.R = L.TC = 'img/tania-agente-diadema.png'   # series N: Tania with headset on the cover and the lesson cards
L.out['voz']['motor'] = 'local'               # never ElevenLabs for this series
L.out['marca']['edicionSub'] = 'Edición 0.1.0-beta.2'
CLIENTES = 'img/cc-clientes-01-cargar.png'    # guide figure, boxes drawn

L.portada('Campañas entrantes y salientes', 'Reparta las llamadas que llegan y marque listas de clientes.')
L.hola([('Campañas entrantes', 'entrantes'), ('Campañas salientes', 'salientes')],
       'Hola, soy Tania. En este número: las campañas entrantes, que reparten las llamadas que llegan, y las salientes, que marcan listas de clientes.')

E = 'Lección {} de 2 · Centro de llamadas'
C1 = L.card('01', E.format(1), 'Llamadas entrantes', bajada='Call Center › Llamadas Entrantes')
L.seg('b1', 'En una campaña entrante, los agentes del Call Center atienden las llamadas que entran a una cola.', C1)
L.seg('b2', 'El agente ve un guion, lo que debe decir, y un formulario para anotar los datos.', C1)
L.seg('b3', 'Por ejemplo, la Oficina Ejemplo atiende la cola 500 Ventas con la campaña Atención a clientes.', C1)
AB = L.card('01', 'Antes de empezar', 'Una cola y un formulario', L.T, 'La cola, con los agentes como agentes fijos.')
L.seg('b4', 'Antes de empezar: la cola debe existir en la central, con los agentes del Call Center como agentes fijos, y necesita un formulario activo.', AB)
L.seg('b5', 'En Agentes fijos escriba el número del agente con una A delante y coma cero al final: A8001,0 es el agente 8001.', AB)

L.seg('c1', 'Paso 1. Reserve la cola para el Call Center: abra Call Center, Llamadas Entrantes, Colas.')
L.seg('c2', '1. Seleccionar una cola la reserva para las campañas entrantes. 2 y 3. Activar o Desactivar la cola marcada, y Cambiar estado.')
L.seg('c4', '4. Aquí se marca la cola. 5. Estado: Activa o Inactiva. 6. Editar cambia el guion de la cola.')
L.seg('d1', 'Pulse Seleccionar una cola.', min=4.5)
L.seg('d2', '1. Cola. Solo aparecen las colas de la central que todavía no están reservadas; aquí, la 501 Cobranza.')
L.seg('d3', '2. Guion: lo que el agente debe decir al contestar, por ejemplo un saludo. Es obligatorio.', min=7.5)
L.seg('d4', 'La barra da formato al texto. Enlace, carácter especial y tabla abren una ventana pequeña; si no se abre, permita las ventanas emergentes.')
L.seg('d6', '3. Guardar reserva la cola y regresa a la lista. 4. Cancelar regresa a la lista sin guardar.')
L.seg('d7', 'Aquí pulsamos Cancelar: la 501 es la cola de las llamadas salientes, y una cola reservada para llamadas entrantes no sirve en una campaña saliente.')

L.seg('e1', 'Paso 2, opcional. Cargue los clientes: abra Llamadas Entrantes, Clientes.')
L.seg('e3', '4. Formato: un archivo CSV, que puede guardar desde una hoja de cálculo. Cada renglón lleva el teléfono, la cédula o el RFC, el nombre y el apellido.')
L.seg('e4', '2. Archivo: elija el CSV. 3. Subir lo carga, después de preguntar. 5. Descargar contactos descarga todos los clientes.')
L.fig('e5', '1. Resultado: cuántos clientes se agregaron y cuántos se actualizaron. Si la cédula o el RFC ya existe, se actualizan sus datos.', CLIENTES)

L.seg('f1', 'Paso 3. Cree la campaña: abra Llamadas Entrantes, Campañas Entrantes.')
L.seg('f2', '1. Crear nueva campaña. 2 y 3. Activar o Desactivar y Cambiar estado. 4. Eliminar borra la campaña marcada, después de preguntar.')
L.seg('f3', '5. Aquí se marca la campaña. 6. Pulse su nombre para editarla.')
L.seg('g1', 'Pulse Crear nueva campaña.', min=4.5)
L.seg('g2', '1. Nombre, por ejemplo Atención turno tarde. Es obligatorio.')
L.seg('g3', '2 y 3. Inicio y Fin: elija el primer y el último día con el calendario. Después del fin, la campaña ya no recibe llamadas.', min=9)
L.seg('g5', '4. Hora de inicio, por ejemplo 14:00. 5. Hora de fin, por ejemplo 20:00.', min=7)
L.seg('g6', '6. Formularios disponibles: marque uno, 7. y pulse >> para pasarlo a 8. Formularios elegidos. Debe haber al menos uno.')
L.seg('g8', '9. URL externa, opcional: una página que se abre en la Consola de Agente con cada llamada.')
L.seg('g9', '10. Cola: la cola reservada en el paso 1, por ejemplo 500 Ventas.')
L.seg('g10', '11. Guion: lo que el agente debe decir en esta campaña. Es obligatorio.', min=7.5)
L.seg('g12', '12. Guardar guarda la campaña y regresa a la lista; 13. Cancelar regresa sin guardar. Pulse Guardar.', min=4.5)
L.seg('h1', 'Cómo comprobar que funciona: la campaña aparece en la lista con el estado Activa, su rango de fechas, su horario y su cola.')
L.seg('h2', 'La cola aparece en Colas con el estado Activa. Para recibir llamadas, el agente inicia sesión en la Consola de Agente.')

C2 = L.card('02', E.format(2), 'Llamadas salientes', bajada='Call Center › Llamadas Salientes')
L.seg('i1', 'En una campaña saliente, la central marca sola una lista de números y pasa cada llamada contestada a un agente libre.', C2)
L.seg('i2', 'Por ejemplo, la Oficina Ejemplo cobra sus pagos pendientes con la campaña Cobranza diciembre, atendida por la cola 501 Cobranza.', C2)
AB2 = L.card('02', 'Antes de empezar', 'Una cola, un formulario y una troncal', L.T, 'La cola no puede estar reservada para llamadas entrantes.')
L.seg('i3', 'Antes de empezar: una cola y un formulario, igual que en las entrantes, y una troncal para marcar a la calle.', AB2)
IM = L.card('02', 'Importante', 'Una campaña activa marca de inmediato', L.T, 'Las campañas nuevas se crean inactivas.')
L.seg('i5', 'Importante: una campaña activa, con números cargados y dentro de su horario, empieza a marcar de inmediato.', IM)
L.seg('i6', 'Las campañas nuevas se crean inactivas: actívela solo cuando la lista de números y la de No Llamar estén revisadas.', IM)

L.seg('j1', 'Paso 1, opcional: la URL externa. Abra Call Center, Llamadas Salientes, URLs Externos.')
L.seg('j2', 'Una URL externa abre otra aplicación web, como el sistema de clientes, en la Consola de Agente cuando entra una llamada.')
L.seg('j3', '1. Nueva URL agrega una. 2. Plantilla: la dirección que se abrirá. 3. Editar cambia la URL o la desactiva.')
L.seg('k1', 'Pulse Nueva URL.', min=4.5)
L.seg('k2', '1. Plantilla de URL: la dirección. Puede llevar datos de la llamada entre llaves: PHONE es el número del cliente; AGENT_NUMBER, el del agente.', min=8)
L.seg('k4', '2. Descripción: el nombre con el que aparece al elegirla en una campaña, por ejemplo Ficha del cliente.')
L.seg('k5', '3. Abrir URL en: ventana nueva, ventana emergente, marco incrustado o JSONP; las versiones al colgar la abren al terminar la llamada.')
L.seg('k7', '4. Guardar crea la URL. Aquí pulsamos Cancelar: la Oficina Ejemplo ya tiene su Ficha del cliente, y la pantalla no borra URLs.')

L.seg('l1', 'Paso 2. Los números de la Lista de No Llamar nunca se marcan, aunque vengan en el archivo de una campaña.')
L.seg('l2', 'Abra Llamadas Salientes, Lista de No Llamar.')
L.seg('l3', 'Pulse Agregar para escribir un número o subir un archivo.', min=4.5)
L.seg('l4', '1. Subir archivo carga muchos números de una vez. 2. Agregar nuevo número escribe uno solo.')
L.seg('l5', '3. Número: solo dígitos, sin espacios ni guiones, por ejemplo 5550009004.', min=6.5)
L.seg('l6', '4. Guardar lo agrega; si el número ya estaba, no se duplica. Pulse Guardar.')
L.seg('l7', 'Un aviso confirma que se agregó. Pulse Cancelar para volver a la lista.', min=6)
L.seg('l8', 'El número aparece en la lista. 1. Agregar agrega más. 2. Eliminar quita los números marcados, después de pedir confirmación.')
L.seg('l9', 'Marque el número de prueba, pulse Eliminar y acepte la confirmación.', min=6)
L.seg('l10', 'El número de prueba ya no está en la lista.')

L.seg('m1', 'Paso 3. Abra Llamadas Salientes, Campañas.')
L.seg('m2', 'Pulse Crear nueva campaña.', min=4.5)
L.seg('m3', '1. Llene el nombre como en una campaña entrante, por ejemplo Cobranza enero.')
L.seg('m4', 'El rango de fechas, con el botón del calendario: elija el primer día y después el último, por ejemplo del 4 al 29 de enero.', min=8.5)   # the voice covers the two calendar picks (about 8 s); a shorter text left a 4 s silence
L.seg('m5', 'Y el horario diario: la hora de inicio y la de fin, por ejemplo de 9:00 a 18:00.', min=6)
L.seg('m6', '2. Formulario: páselo a la lista de elegidos con >>.')
L.seg('m7', '3. Troncal: por dónde salen las llamadas, por ejemplo PJSIP/trunk2. Con Por plan de marcado siguen las rutas de salida de la central.')
L.seg('m8', '4. Máx. de canales: cuántas llamadas hace a la vez; 0 es sin límite. Contexto se deja en from-internal.')
L.seg('m9', '5. Cola: la cola cuyos agentes atienden, la 501 Cobranza. No se ofrecen las colas reservadas para llamadas entrantes.')
L.seg('m10', '6. Intentos: cuántas veces vuelve a marcar un número que no contestó, por ejemplo 3.')
L.seg('m11', 'Y el guion, lo que el agente debe decir, como en la campaña entrante.', min=6.5)
L.seg('m12', 'Pulse Guardar: la central crea la campaña y regresa a la lista.', min=4.5)
L.seg('m13', 'La campaña nueva queda en la lista como Inactiva: todavía no marca.')

L.seg('n1', 'Paso 4. Cargue los números: pulse Cargar contactos en la fila de la campaña.', min=6)
L.seg('n2', '1. Codificación: deje UTF-8, salvo que su archivo use otra.')
L.seg('n3', '2. Archivo de llamadas: un CSV con el teléfono en la primera columna. Puede llevar más datos, con sus títulos en la primera línea.')
L.seg('n5', '3. Guardar carga los números y regresa a la lista.', min=4.5)

L.seg('o1', 'Paso 5. 1. Crear nueva campaña agrega otra. 2 y 3. Activar o Desactivar la campaña marcada, y Cambiar estado.')
L.seg('o2', '4. Purgar llamadas pendientes borra de la campaña marcada los números que aún no se marcan; pide confirmación.')
L.seg('o3', '5. Para borrar una campaña, márquela y pulse Eliminar; la central pide confirmación.')
L.seg('o4', '6. Cargar contactos agrega más números. Datos CSV, a su lado, descarga los resultados de las llamadas.')
L.seg('p1', 'Cómo comprobar que funciona: la campaña aparece en la lista con su troncal, su cola y el número de llamadas cargadas.')
L.seg('p2', 'Llamadas pendientes es menor que Total de llamadas si algún número está en la Lista de No Llamar: aquí, uno de los dos.')
L.seg('p3', 'Al activarla, dentro de su horario y con un agente en sesión, la central empieza a marcar. Aquí la dejamos inactiva.')

res = [('Reservar la cola y su guion', 'reservar'), ('Campaña entrante', 'fechas'), ('URL externa y No Llamar', 'No Llamar'),
       ('Campaña saliente, inactiva', 'inactiva')]
L.lista('y1', 'Resumen. Una campaña entrante empieza por reservar la cola, con su guion.', 'Resumen', 'Lo que vimos', res, 0, '03', L.P)
L.lista('y2', 'La campaña lleva fechas, horario, formulario, cola y guion.', 'Resumen', 'Lo que vimos', res, 1, '03', L.P)
L.lista('y3', 'La URL externa abre otra aplicación, y la Lista de No Llamar evita marcar esos números.', 'Resumen', 'Lo que vimos', res, 2, '03', L.P)
L.lista('y4', 'Y la campaña saliente se crea inactiva: actívela cuando sus listas estén revisadas.', 'Resumen', 'Lo que vimos', res, 3, '03', L.P)
L.cierre('N4 · La consola del agente', 'Atender, pausar, transferir y agendar desde el navegador.', 'la consola del agente')
L.guardar()
