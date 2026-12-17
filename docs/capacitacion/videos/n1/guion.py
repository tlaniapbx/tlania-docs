"""N1 · Qué es el Call Center y cómo se prepara (lessons 21-centro-de-llamadas/00, 01, 02). Live on the lab central:
the Call Center menu, the dialer configuration (inactivity set to 30 on camera, restored by limpiar) and the ECCP users
(crm-ventas created on camera, deleted by limpiar; agentconsole never touched). Series N is not in narracion_base.SERIES
yet, so it is registered here (colours and greca from tlania-theme/herramientas/pdf-guias/guias.json)."""
import sys; sys.path.insert(0, 'herramientas')
import narracion_base
from narracion_base import Leccion

DIADEMA = '/home/desarrollo/tlania-work/video/n1/img/tania-agente-diadema.png'   # cuerpodiademas.png without background
narracion_base.SERIES.setdefault('N', ('#0E6E8C', '#4CC3E6', 'cenefa_flores_abanico', 'tania-agente-diadema.png'))
narracion_base.SERIES_NOMBRE.setdefault('N', 'Centro de llamadas')

L = Leccion('n1', 'N1', 'N1 · Qué es el Call Center y cómo se prepara', imagenes=[(DIADEMA, 'tania-agente-diadema.png')],
            decir={'ECCP': 'e ce ce pe', 'agentconsole': 'éjent consol', 'crm-ventas': 'ce erre eme ventas', 'Call Center': 'col center'})
L.R = L.TC = 'img/tania-agente-diadema.png'   # series N: Tania with headset on the cover and the lesson cards
L.out['voz']['motor'] = 'local'               # never ElevenLabs for this series
L.out['marca']['edicionSub'] = 'Edición 0.1.0-beta.2'

L.portada('Qué es el Call Center y cómo se prepara', 'Encienda el marcador y conecte la consola de los agentes.')
L.hola([('Qué es el Call Center', 'qué es'), ('La configuración del marcador', 'cómo se ajusta'), ('Los usuarios ECCP', 'marcador')],
       'Hola, soy Tania. En este número: qué es el Call Center, cómo se ajusta el marcador y los usuarios ECCP.')

E1 = 'Lección 1 de 3 · Centro de llamadas'
C1 = L.card('01', E1, 'El Call Center', bajada='Un equipo que atiende o hace llamadas.')
L.seg('b1', 'El Call Center convierte la central en un centro de atención telefónica: un grupo de personas, los agentes, atiende las llamadas.', C1)
L.seg('b2', 'Las llamadas entran por una cola, o la central las marca sola desde una lista de números: eso es una campaña.', C1)
L.seg('b3', 'Por ejemplo, Ventas llama cada mañana a una lista de clientes: la central marca y pasa a un agente libre solo las llamadas que alguien contesta.', C1)
L.seg('c1', 'El Call Center es un paquete adicional. Cuando está instalado aparece el menú Call Center en la barra de la izquierda.')
L.seg('c2', '1. Consola de Agente: con ella cada agente inicia sesión, recibe las llamadas y toma pausas.')
L.seg('c3', '2 y 3. Llamadas Salientes: las campañas que marcan una lista. Llamadas Entrantes: las colas y campañas que atienden lo que llega.')
L.seg('c4', '4 y 5. Opciones de Agente: los agentes, los usuarios ECCP y las extensiones callback. Pausas: comida, capacitación y otras.')
L.seg('c5', '6 y 7. Formularios: las preguntas que el agente llena en la llamada. Reportes: los informes y el monitoreo en vivo.')
L.seg('c6', '8. Configuración: los ajustes del marcador y su botón para detenerlo o iniciarlo.')
M = L.card('01', 'Importante', '¿Qué es el marcador?', L.T, 'En inglés, dialer.')
L.seg('b4', 'El marcador es el programa de la central que marca las campañas, reparte las llamadas a los agentes y da servicio a la Consola de Agente.', M)
L.seg('b5', 'Si el marcador está detenido, nada de esto funciona.', M)

E2 = 'Lección 2 de 3 · Centro de llamadas'
C2 = L.card('02', E2, 'Configuración del Call Center', bajada='Call Center › Configuración')
L.seg('d1', 'Aquí se ajusta cómo trabaja el marcador, y se detiene o se vuelve a iniciar.', C2)
L.seg('d2', 'Por ejemplo, si los agentes se levantan sin tomar una pausa, aquí decide cuántos minutos sin actividad espera antes de cerrar su sesión.', C2)
L.seg('d3', 'Los valores de fábrica sirven para casi cualquier oficina. Cambie solo lo que necesite y anote el valor anterior.',
      L.card('02', 'Consejo', 'Antes de cambiar algo', L.T, 'Anote el valor anterior.'))
L.seg('e1', 'Paso 1. Abra Call Center, Configuración.')
L.seg('e2', 'Paso 2. En Tiempo máximo de inactividad del agente escriba 30. Son minutos sin llamadas y sin estar en pausa.')
L.seg('e3', 'Paso 3. Pulse Guardar. La página vuelve a cargar con el valor nuevo.')
L.seg('e4', 'Paso 4. El cambio aplica a cada agente la próxima vez que inicie sesión en la Consola de Agente.')
L.seg('f1', 'Cómo comprobar que funciona: vuelva a abrir Call Center, Configuración.')
L.seg('f2', 'El campo que cambió muestra el valor nuevo: 30.')
L.seg('f3', 'A la derecha, Estado actual dice En ejecución. Si dice Detenido, pulse Iniciar.')
L.seg('f4', 'Con el marcador detenido no salen las llamadas de las campañas y la Consola de Agente no se conecta. Deténgalo solo cuando nadie trabaje.',
      L.card('02', 'Importante', 'Detener el marcador', L.T, 'Solo cuando nadie esté trabajando.'))

E3 = 'Lección 3 de 3 · Centro de llamadas'
C3 = L.card('03', E3, 'Usuarios ECCP', bajada='Call Center › Opciones de Agente › Usuarios ECCP')
L.seg('h1', 'ECCP es el protocolo con el que otro programa, como un sistema de ventas, se conecta al marcador.', C3)
L.seg('h2', 'Si la oficina conecta su sistema de ventas para que los agentes trabajen desde ahí, ese sistema necesita su propio usuario ECCP.', C3)
L.seg('h3', 'La lista trae de fábrica el usuario agentconsole, el de la Consola de Agente. Si nadie conecta otro programa, no hace falta crear ninguno.', C3)
L.seg('h4', 'No cambie ni borre agentconsole. Si lo borra, la Consola de Agente lo vuelve a crear la siguiente vez que un agente inicia sesión.',
      L.card('03', 'Importante', 'No toque agentconsole', L.T, 'Lo usa la Consola de Agente.'))
L.seg('i1', 'Paso 1. Abra Call Center, Opciones de Agente y después Usuarios ECCP.', semilla=77)
L.seg('i2', 'En la lista está agentconsole, el usuario de la Consola de Agente.')
L.seg('j1', 'Paso 2. Pulse Nuevo usuario ECCP.', semilla=7)
L.seg('j2', 'Nombre de usuario: el que usará el otro programa para conectarse, por ejemplo crm-ventas.')
L.seg('j3', 'La contraseña es obligatoria. Escríbala otra vez en el campo de abajo.')
L.seg('j4', 'Arriba están Guardar y Cancelar. Cancelar regresa a la lista sin crear nada.')
L.seg('j5', 'Pulse Guardar: el usuario se crea y regresa a la lista.')
L.seg('j6', 'El usuario nuevo aparece en la lista. Entregue el nombre y la contraseña a quien configura el otro programa.')
L.seg('j7', 'Para cambiar la contraseña después, pulse Modificar, escriba la nueva dos veces y pulse Aplicar cambios.')
L.seg('j8', 'Para borrar un usuario, márquelo aquí y pulse Eliminar. Antes, la central pregunta: Cancelar no borra nada.')
L.seg('k1', 'El otro programa se conecta con ese nombre y esa contraseña. Con una contraseña distinta, la conexión se rechaza.',
      L.card('03', 'Cómo comprobar que funciona', 'La conexión', L.P, 'Mismo nombre, misma contraseña.'))

res = [('Call Center: agentes, colas y campañas', 'centro de atención'), ('Configuración: el marcador', 'marcador'), ('Usuarios ECCP: otros programas', 'ECCP')]
L.lista('r1', 'Resumen. El Call Center convierte la central en un centro de atención telefónica.', 'Resumen', 'Lo que vimos', res, 0, '04', L.P)
L.lista('r2', 'En Configuración se ajusta el marcador, que debe decir En ejecución.', 'Resumen', 'Lo que vimos', res, 1, '04', L.P)
L.lista('r3', 'Y los usuarios ECCP conectan otros programas; agentconsole no se toca.', 'Resumen', 'Lo que vimos', res, 2, '04', L.P)
L.cierre('N2 · Agentes, pausas y formularios', 'Dé de alta a su equipo y lo que anotará en cada llamada.', 'agentes, pausas y formularios')
L.guardar()
