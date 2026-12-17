"""N2 · Agentes, pausas y formularios (lessons 21-centro-de-llamadas/03, 04, 05, 06). Live on the lab central.
The lab already holds the guide's examples (agent 8001, callback 103, pause Comida, form Encuesta de ventas): they are
shown, never changed. On camera: agent 8002 «Ventas turno tarde», callback 104 «Soporte» and the form «Encuesta turno
tarde» are created (limpiar deletes them); the pause «Capacitación» is filled and cancelled, because the screen cannot
delete pauses. Series N colours are registered here as in n1.py."""
import sys; sys.path.insert(0, 'herramientas')
import narracion_base
from narracion_base import Leccion

DIADEMA = '/home/desarrollo/tlania-work/video/n1/img/tania-agente-diadema.png'   # cuerpodiademas.png without background
narracion_base.SERIES.setdefault('N', ('#0E6E8C', '#4CC3E6', 'cenefa_flores_abanico', 'tania-agente-diadema.png'))
narracion_base.SERIES_NOMBRE.setdefault('N', 'Centro de llamadas')

L = Leccion('n2', 'N2', 'N2 · Agentes, pausas y formularios', imagenes=[(DIADEMA, 'tania-agente-diadema.png')],
            decir={'ECCP': 'e ce ce pe', 'Call Center': 'col center', 'callback': 'col bak', 'Callback': 'col bak',
                   '>>': 'flechas', '<<': 'flechas'})
L.R = L.TC = 'img/tania-agente-diadema.png'   # series N: Tania with headset on the cover and the lesson cards
L.out['voz']['motor'] = 'local'               # never ElevenLabs for this series
L.out['marca']['edicionSub'] = 'Edición 0.1.0-beta.2'
REPARAR = 'img/cc-agentes-03-reparar.png'     # guide figure (tlania-docs/docs/capacitacion/img/callcenter/), boxes drawn

L.portada('Agentes, pausas y formularios', 'Dé de alta a su equipo y lo que anotará en cada llamada.')
L.hola([('Agentes', 'agentes'), ('Extensiones callback', 'extensiones'), ('Pausas', 'pausas'), ('Formularios', 'formularios')],
       'Hola, soy Tania. En este número: los agentes, las extensiones callback, las pausas y los formularios del Call Center.')

E = 'Lección {} de 4 · Centro de llamadas'
C1 = L.card('01', E.format(1), 'Agentes', bajada='Call Center › Opciones de Agente › Agentes')
L.seg('b1', 'Un agente es una persona que atiende llamadas en el Call Center.', C1)
L.seg('b2', 'Cada agente tiene un número y una contraseña con los que inicia sesión en la Consola de Agente.', C1)
L.seg('b3', 'Por ejemplo, la Oficina Ejemplo da de alta al agente 8001, Ventas turno mañana, para la persona que llama a los clientes por la mañana.', C1)
L.seg('b4', 'Un agente de esta pantalla es una cuenta propia del Call Center. Si prefiere que la extensión del teléfono sea el agente, use las Extensiones Callback.',
      L.card('01', 'Importante', '¿Agente o extensión callback?', L.T, 'Una cuenta propia, o la extensión del teléfono.'))
L.seg('c1', 'Paso 1. Abra Call Center, Opciones de Agente y después Agentes.')
L.seg('c2', '1. Nuevo agente abre el formulario para crear un agente.')
L.seg('c3', '2. Eliminar borra el agente marcado; sus llamadas siguen en los reportes. 3. Desconectar cierra su sesión en la Consola de Agente.')
L.seg('c4', '4. Mostrar Filtro muestra solo los agentes en un estado: Todos, Conectado, Desconectado o Por reparar.')
L.seg('c5', '5. Aquí se marca el agente para Eliminar o Desconectar. 6. La palomita en Configurar indica que el agente está en orden.')
L.seg('c6', '7. Estado: Conectado si tiene la sesión abierta, Desconectado si no. 8. Editar cambia su nombre o sus contraseñas.')
L.seg('d1', 'Paso 2. Pulse Nuevo agente.', min=4.5)
L.seg('d2', '1. Número de agente: solo dígitos, por ejemplo 8002. Es el número con el que inicia sesión y no puede repetirse.')
L.seg('d3', '2. Nombre: el que verá en la lista y en los reportes, por ejemplo Ventas turno tarde.')
L.seg('d4', '3 y 4. La contraseña del agente para iniciar sesión, y la misma contraseña otra vez.')
L.seg('d5', '5 y 6. La contraseña ECCP la usan los programas que se conectan por ECCP. Puede dejarla vacía: la central crea una al azar.')
L.seg('d6', '7. Guardar crea el agente y regresa a la lista. 8. Cancelar regresa a la lista sin crear nada.')
L.seg('d7', 'Pulse Guardar.', min=4.5)
L.seg('e1', 'Cómo comprobar que funciona: el agente nuevo aparece en la lista con la palomita en Configurar.')
L.seg('e2', 'Su estado es Desconectado. Cuando inicie sesión en la Consola de Agente, cambia a Conectado.')
L.fig('f1', 'Cada agente se guarda en la base del Call Center y en la configuración de Asterisk. Si no coinciden, la lista dice Por reparar.', REPARAR)
L.fig('f2', 'Pulse Por reparar y confirme: la central corrige el agente, y la lista vuelve a mostrar la palomita.', REPARAR)

C2 = L.card('02', E.format(2), 'Extensiones Callback', bajada='Call Center › Opciones de Agente › Extensiones Callback')
L.seg('h1', 'Una extensión callback convierte una extensión que ya existe en un agente del Call Center.', C2)
L.seg('h2', 'La persona inicia sesión en la Consola de Agente con su extensión y recibe las llamadas en su propio teléfono.', C2)
L.seg('h3', 'Por ejemplo, en la Oficina Ejemplo la extensión 103, Ventas, se registra como extensión callback.', C2)
L.seg('h4', 'Antes de empezar: la extensión debe existir en la central.',
      L.card('02', 'Antes de empezar', 'La extensión debe existir', L.T, 'Créela primero en la PBX.'))
L.seg('i1', 'Paso 1. Abra Call Center, Opciones de Agente, Extensiones Callback.')
L.seg('i2', '1. Nueva extensión de callback abre el formulario. 2. Eliminar la quita: la extensión sigue en la central, solo deja de ser agente.')
L.seg('i3', '3. Desconectar cierra su sesión. 4. Estado: Conectado o Desconectado. 5. Editar cambia su nombre o sus contraseñas.')
L.seg('j1', 'Paso 2. Pulse Nueva extensión de callback.', min=4.5)
L.seg('j2', '1. Elija la extensión. La lista solo ofrece las que todavía no están registradas; aquí, la 104.')
L.seg('j3', '2. Nombre: el que verá en la lista y en los reportes, por ejemplo Soporte.')
L.seg('j4', '3 y 4. La contraseña para iniciar sesión en la Consola de Agente, dos veces.')
L.seg('j5', '5 y 6. La contraseña ECCP puede quedar vacía: la central crea una al azar.')
L.seg('j6', '7. Guardar registra la extensión y regresa a la lista. 8. Cancelar regresa sin registrar nada.')
L.seg('j7', 'Pulse Guardar.', min=4.5)
L.seg('k1', 'Cómo comprobar que funciona: la extensión aparece en la lista con el estado Desconectado.')
L.seg('k2', 'Y ya no se ofrece en Nueva extensión de callback.')

C3 = L.card('03', E.format(3), 'Pausas', bajada='Call Center › Pausas')
L.seg('l1', 'Las pausas son los tipos de descanso que un agente puede tomar: comida, capacitación, trámite.', C3)
L.seg('l2', 'Mientras un agente está en pausa no recibe llamadas, y el tiempo queda en los reportes con el nombre de la pausa.', C3)
L.seg('l3', 'Por ejemplo, la Oficina Ejemplo crea la pausa Comida para la hora de comida de sus agentes.', C3)
L.seg('m1', 'Paso 1. Abra Call Center, Pausas.')
L.seg('m2', '1. Crear nueva pausa abre el formulario para crear una pausa.')
L.seg('m3', '2. Activar vuelve a poner en uso la pausa marcada. 3. Desactivar la retira sin borrarla.')
L.seg('m4', '4. Aquí se marca la pausa. 5. Estado: Activo o Inactivo. 6. Editar pausa cambia su nombre o su descripción.')
L.seg('m5', 'La pantalla no tiene una opción para borrar pausas, y una pausa inactiva no se puede editar.',
      L.card('03', 'Importante', 'Las pausas no se borran', L.T, 'Se activan o se desactivan.'))
L.seg('n1', 'Paso 2. Pulse Crear nueva pausa.', min=4.5)
L.seg('n2', '1. Nombre de la pausa: el que elige el agente al tomarla, por ejemplo Capacitación. Es obligatorio y no puede repetirse.')
L.seg('n3', '2. Descripción: una explicación breve, por ejemplo Curso o reunión de capacitación.')
L.seg('n4', '3. Guardar crea la pausa, ya activa, y regresa a la lista. 4. Cancelar regresa sin crear nada.')
L.seg('n5', 'En este video pulsamos Cancelar, porque una pausa no se puede borrar. Usted pulse Guardar para crearla.')
L.seg('o1', 'Cómo comprobar que funciona: la pausa aparece en la lista con el estado Activo, como Comida.')

C4 = L.card('04', E.format(4), 'Formularios', bajada='Call Center › Formularios › Diseñador de Formularios')
L.seg('p1', 'Los formularios son las preguntas que el agente llena durante una llamada de campaña.', C4)
L.seg('p2', 'Por ejemplo, los datos del cliente, el producto que le interesa o una fecha para volver a llamar.', C4)
L.seg('p3', 'Cada formulario se asigna después a una campaña. La Oficina Ejemplo crea la Encuesta de ventas para sus llamadas de ventas.', C4)
L.seg('q1', 'Paso 1. Abra Call Center, Formularios y después Diseñador de Formularios.', min=6.5)
L.seg('q2', '1. Crear nuevo formulario abre el diseñador con un formulario vacío.')
L.seg('q3', '2 y 3. Activar y Desactivar: un formulario inactivo no se puede editar. 4. Eliminar lo borra, después de preguntar.')
L.seg('q4', '5. La lista muestra solo los formularios activos; con Mostrar Filtro puede ver también los inactivos.')
L.seg('q5', '6. Aquí se marca el formulario. 7. Editar lo abre en el diseñador; solo aparece en los formularios activos.')
L.seg('r1', 'Paso 2. Pulse Crear nuevo formulario.', min=4.5)
L.seg('r2', '1. Nombre del formulario, por ejemplo Encuesta turno tarde. Es obligatorio.')
L.seg('r3', '2. Descripción: una explicación breve, por ejemplo Preguntas para las llamadas de la tarde.')
L.seg('r4', '3. En la última fila escriba el nombre del campo, el texto que verá el agente: Nombre del cliente.')
L.seg('r5', '4. Tipo: cómo se captura el dato. Tipo texto es una línea, por ejemplo el nombre del cliente.')
L.seg('r6', '5. Pulse el botón más: el campo se agrega al formulario y se abre otra fila vacía.')
L.seg('r7', 'Otro campo: Producto de interés, de Tipo lista, una lista de opciones para elegir.')
L.seg('r8', '6. Escriba cada opción a la izquierda y pulse >> para pasarla a la lista: Paquete básico y Paquete empresarial.')
L.seg('r9', 'Para quitar una opción, márquela en la lista y pulse <<.')
L.seg('s1', 'Pulse el botón más para agregar el campo.')
L.seg('s2', 'Y un campo de Tipo fecha: Fecha de seguimiento, cuándo volver a llamar.')
L.seg('s3', '8. Los campos aparecen en el orden de la columna Orden. 9. El botón menos quita ese campo del formulario.')
L.seg('s4', '10. Guardar guarda el formulario y sus campos y regresa a la lista. 11. Cancelar regresa sin guardar.')
L.seg('s5', 'Pulse Guardar.', min=4.5)
L.seg('t1', 'Cómo comprobar que funciona: el formulario aparece en la lista con el estado Activo.')
L.seg('t2', 'Para verlo como lo verá el agente, abra Formularios, Vista Previa de Formularios.')
L.seg('t3', 'Pulse Vista previa en su fila.', min=4.5)
L.seg('t4', 'La vista previa muestra el nombre, la descripción y los campos en orden. Lo que escriba ahí no se guarda.')

res = [('Agentes: número y contraseña', 'agentes'), ('Extensiones callback', 'callback'), ('Pausas: activar y desactivar', 'pausas'),
       ('Formularios para cada llamada', 'formularios')]
L.lista('y1', 'Resumen. Los agentes son cuentas del Call Center con número y contraseña.', 'Resumen', 'Lo que vimos', res, 0, '05', L.P)
L.lista('y2', 'Las extensiones callback hacen agente a una extensión que ya existe.', 'Resumen', 'Lo que vimos', res, 1, '05', L.P)
L.lista('y3', 'Las pausas se activan o se desactivan; la pantalla no las borra.', 'Resumen', 'Lo que vimos', res, 2, '05', L.P)
L.lista('y4', 'Y los formularios preparan las preguntas que el agente llena en cada llamada.', 'Resumen', 'Lo que vimos', res, 3, '05', L.P)
L.cierre('N3 · Campañas entrantes y salientes', 'Reparta las llamadas que llegan y marque listas de clientes.', 'campañas entrantes y salientes')
L.guardar()
