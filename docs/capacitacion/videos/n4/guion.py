"""N4 · La consola del agente (lesson 21-centro-de-llamadas/09). Live on the lab central, plus guide figures.
The lab already holds the guide's examples (agent 8001 «Ventas turno mañana», callback 103 «Ventas», pause Comida, queue
500, campaign «Atención a clientes»): they are shown, never changed. On camera only the login form is filled (8001,
PJSIP/103, a masked throwaway password) and the callback form is shown; Ingresar is never pressed, so the central never
calls the test extension. What happens inside a session (idle, call, pause, transfer, schedule) and the queue's dynamic
member are the guide figures, with their boxes."""
import sys; sys.path.insert(0, 'herramientas')
import narracion_base
from narracion_base import Leccion

DIADEMA = '/home/desarrollo/tlania-work/video/n1/img/tania-agente-diadema.png'   # cuerpodiademas.png without background
GUIA = '/home/desarrollo/tlania-work/tlania-docs/docs/capacitacion/img/callcenter/'
narracion_base.SERIES.setdefault('N', ('#0E6E8C', '#4CC3E6', 'cenefa_flores_abanico', 'tania-agente-diadema.png'))
narracion_base.SERIES_NOMBRE.setdefault('N', 'Centro de llamadas')
FIGS = ['02-libre', '03-pausa', '04-llamada', '05-transferir', '06-cancelar', '07-completar', '08-cola', '10-agendar']

L = Leccion('n4', 'N4', 'N4 · La consola del agente',
            imagenes=[(DIADEMA, 'tania-agente-diadema.png')] + [GUIA + f'cc-cons-{f}.png' for f in FIGS],
            decir={'Call Center': 'col center', 'Agent/8001': 'eiyent ocho mil uno', 'PJSIP/103': 'pe jota sip ciento tres',
                   'P103,0': 'pe ciento tres coma cero', '*45': 'asterisco cuarenta y cinco', 'RFC': 'erre efe ce',
                   '2026-12-20': 'dos mil veintiséis, guion, doce, guion, veinte', '10:00': 'diez', '13:00': 'trece horas',
                   'callback': 'col bac'})
L.R = L.TC = 'img/tania-agente-diadema.png'   # series N: Tania with headset on the cover and the lesson cards
L.out['voz']['motor'] = 'local'               # never ElevenLabs for this series
L.out['marca']['edicionSub'] = 'Edición 0.1.0-beta.2'
F = {k.split('-', 1)[1]: f'img/cc-cons-{k}.png' for k in FIGS}

L.portada('La consola del agente', 'Atender, pausar, transferir y agendar desde el navegador.')
L.hola([('Iniciar sesión', 'sesión'), ('Atender y pausar', 'atiende'), ('Transferir', 'transfiere'), ('Callback y agendar', 'agenda')],
       'Hola, soy Tania. En este número: cómo inicia sesión el agente, cómo atiende y toma pausas, cómo transfiere y cómo agenda una llamada.')

C1 = L.card('01', 'Lección 1 de 1 · Centro de llamadas', 'Consola de Agente', bajada='Call Center › Consola de Agente')
L.seg('b1', 'Es la pantalla del agente: con ella inicia sesión, recibe las llamadas de la cola, ve los datos del cliente y el guion, y llena el formulario.', C1)
L.seg('b2', 'Por ejemplo, el agente 8001, Ventas turno mañana, atiende desde la extensión 103 las llamadas de la campaña Atención a clientes.', C1)
AB = L.card('01', 'Antes de empezar', 'Agente, cola, campaña y teléfono', L.T, 'El agente, fijo en la cola; la campaña, activa.')
L.seg('b3', 'Antes de empezar: el agente debe existir y estar en la cola como agente fijo, y necesita un teléfono en su extensión.', AB)
L.seg('b4', 'La campaña debe estar Activa y dentro de su horario; fuera de él, la llamada llega al agente sin campaña, guion ni formulario.', AB)

L.seg('c1', 'Paso 1. Inicie sesión: abra Call Center, Consola de Agente.')
L.seg('c2', '1. Número de agente: elija su agente, por ejemplo Agent/8001, Ventas turno mañana.')
L.seg('c3', '2. Extensión: la del teléfono que usará, por ejemplo PJSIP/103.')
L.seg('c4', '3. Contraseña: la contraseña del agente, no la de la extensión.', min=6)
L.seg('c5', '4. Inicio de sesión de callback: déjela sin marcar para un agente como el 8001.')
L.seg('c6', '5. Ingresar inicia la sesión: la central llama a su extensión. Conteste el teléfono y no cuelgue; mientras espera, oye música.')
L.seg('c7', 'Si la contraseña no es correcta, aparece Contraseña de agente incorrecta. Aquí no pulsamos Ingresar, para no llamar a la extensión de prueba.')

L.fig('d1', 'Con la sesión abierta: 1. Estado. Dice No hay llamada activa mientras espera, con el tiempo en ese estado.', F['libre'])
L.fig('d2', '2. Turno: con Desde, Hasta y Aplicar elige las horas; los contadores suman el tiempo en sesión, en pausa y en espera.', F['libre'])
L.fig('d3', '3. Iniciar pausa, en el paso 3. 4. Terminar sesión: deja de recibir llamadas y vuelve la pantalla de inicio.', F['libre'])

L.fig('e1', 'Paso 2. Cuando entra una llamada de la cola, el teléfono la conecta sola. 1. Estado: Conectado a la llamada, con la duración.', F['llamada'])
L.fig('e2', '2. Información: la campaña, el número que llama y el Contacto, si el número está en la lista de clientes.', F['llamada'])
L.fig('e3', 'Si el número coincide con un solo cliente, la central lo enlaza sola y Confirmar contacto queda gris.', F['llamada'])
L.fig('e4', '3. Guion: lo que el agente debe decir. 4. Formulario: las preguntas de la campaña; la fecha se escribe como 2026-12-20 o con el calendario.', F['llamada'])
L.fig('e5', '5. Colgar termina la llamada. 6. Poner en espera: el cliente oye música, y el botón cambia a Quitar espera.', F['llamada'])
L.fig('e6', '7. Transferir, en el paso 4. 8. Guardar datos guarda las respuestas del formulario. Agendar llamada es para campañas salientes.', F['llamada'])

L.fig('f1', 'Paso 3. Para tomar una pausa, pulse Iniciar pausa. 1. Tipo de pausa: elija la pausa, por ejemplo Comida.', F['pausa'])
L.fig('f2', '2. Iniciar pausa. Mientras dura, no le llegan llamadas y el botón dice Terminar pausa; púlselo para volver a recibir llamadas.', F['pausa'])

L.fig('g1', 'Paso 4. Durante una llamada, pulse Transferir. 1. Transferencia a ciegas: pasa la llamada sin hablar antes con la otra extensión.', F['transferir'])
L.fig('g2', '2. Transferencia asistida: primero habla usted con la otra extensión. 3. Transferir a agente cambia la casilla por la lista de agentes.', F['transferir'])
L.fig('g3', '4. Extensión: solo el número, por ejemplo 104. 5. Transferir: a ciegas, la consola queda libre para la siguiente llamada.', F['transferir'])
L.fig('g4', 'En la asistida, el cliente oye música y la central marca a la extensión. Mientras suena, Colgar cambia a Cancelar transferencia.', F['cancelar'])
L.fig('g5', '1. Usted sigue Conectado a la llamada. 2. Cancelar transferencia deja de marcar y lo regresa con el cliente.', F['cancelar'])
L.fig('g6', 'Cuando la otra persona contesta, hable con ella. 1. La llamada con el cliente sigue en espera.', F['completar'])
L.fig('g7', '2. Completar transferencia une al cliente con la otra extensión, y la consola queda libre para la siguiente llamada.', F['completar'])

L.fig('h1', 'Paso 5. Una extensión callback atiende con su propio teléfono: la central no la llama, la agrega a la cola y le pasa las llamadas.', F['cola'])
L.fig('h2', 'Antes, en PBX, Colas, abra la cola, por ejemplo 500 Ventas. 1. Miembros Dinámicos: escriba P103,0, la letra P, la extensión y la penalidad.', F['cola'])
L.fig('h3', 'Pulse Enviar y Aplicar Cambios. Sin la P, la 103 solo entra a la cola con *45 desde el teléfono, no desde la consola.', F['cola'])
L.seg('h4', 'Luego, en Call Center, Configuración, pulse Detener e Iniciar para que el marcador lea el cambio.')
L.seg('h5', 'Después, en la Consola de Agente: 1. Inicio de sesión de callback. Márquela: el formulario cambia a los datos de la extensión.')
L.seg('h6', '2. Extensión de callback, por ejemplo PJSIP/103, Ventas. 3. Contraseña: la de la extensión callback.', min=7)
L.seg('h7', '4. Ingresar: la consola se abre y la extensión entra a la cola. Al pulsar Terminar sesión, sale de la cola.')
L.seg('h8', 'Una extensión no puede ser a la vez la de un agente y una callback: aparece La extensión ya está siendo usada por otro agente.')

L.fig('i1', 'Paso 6. En una llamada de campaña saliente, el agente puede pedir que se vuelva a llamar al cliente: pulse Agendar llamada.', F['agendar'])
L.fig('i2', '1. Número de teléfono: ya trae el del cliente; cámbielo si el cliente dio otro. 2. Nombres: el nombre del cliente.', F['agendar'])
L.fig('i3', '3. Llamar al final de la campaña: el número vuelve a la lista y lo llama cualquier agente. 4. Agendar por fecha muestra las fechas y horas.', F['agendar'])
L.fig('i4', '5. Fecha de inicio y de fin: los días en que se puede llamar, no antes de hoy. 6. Hora de inicio y de fin, por ejemplo de 10:00 a 13:00.', F['agendar'])
L.fig('i5', '7. Agendar con el mismo agente: la llamada le llega a usted. 8. Agendar lo guarda; Cerrar lo cancela.', F['agendar'])

CK = L.card('01', 'Cómo comprobar', 'Que funciona', L.T, 'Sesión, llamada, pausa y agenda.')
L.seg('j1', 'Cómo comprobar que funciona: después de Ingresar, su teléfono suena; al contestar, la consola dice No hay llamada activa.', CK)
L.seg('j2', 'Una llamada a la cola aparece con la campaña, el guion y el formulario. Con Iniciar pausa, el botón cambia a Terminar pausa.', CK)
L.seg('j3', 'Después de Agendar, el marcador vuelve a llamar en el horario elegido, y la llamada aparece en Reportes, Detalle de Llamadas.', CK)

res = [('Iniciar sesión: agente y extensión', 'sesión'), ('Atender, guardar datos y pausar', 'atiende'),
       ('Transferir a ciegas o asistida', 'transfiere'), ('Callback y agendar', 'agenda')]
L.lista('y1', 'Resumen. El agente inicia sesión con su número, su extensión y su contraseña, y contesta la llamada de la central.', 'Resumen', 'Lo que vimos', res, 0, '02', L.P)
L.lista('y2', 'Atiende con el guion y el formulario, guarda los datos y toma pausas.', 'Resumen', 'Lo que vimos', res, 1, '02', L.P)
L.lista('y3', 'Transfiere a ciegas, o asistida, hablando antes con la otra extensión.', 'Resumen', 'Lo que vimos', res, 2, '02', L.P)
L.lista('y4', 'Y la extensión callback atiende con su propio teléfono; en las campañas salientes, el agente agenda llamadas.', 'Resumen', 'Lo que vimos', res, 3, '02', L.P)
L.cierre('N5 · Reportes, monitoreo y fallas', 'Vea en vivo cómo va el equipo y qué hacer si algo falla.', 'los reportes y el monitoreo')
L.guardar()
