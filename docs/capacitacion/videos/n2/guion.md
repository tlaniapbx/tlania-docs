# Guion del video N2 · Agentes, pausas y formularios

Narrado por Tania con la voz local (Clonar-voz, «Kelyn», semilla 42). Fuente: guía N2
(`tlania-work/tlania-docs/docs/capacitacion/guias/N2-agentes-pausas-formularios.md`), lecciones
`21-centro-de-llamadas/03-agentes`, `04-extensiones-callback`, `05-pausas` y `06-formularios`. Se genera con
`herramientas/guiones/n2.py` (esta tabla es su copia legible). «Si algo falla» y «Para el técnico» quedan en el PDF.

- **Central:** VM 110 del laboratorio pve1. **Serie N:** acento `#0E6E8C`, brillo `#4CC3E6`, cenefa `cenefa_flores_abanico`.
- **Tania:** `tania-agente-diadema.png` en portada, tarjetas de lección y cierre.
- **Leyenda:** `T` tarjeta, `V` en vivo, `F` figura de la guía, `[n]` recuadro rojo número n.

## Lo que ya tiene la central y lo que se crea en cámara

El laboratorio ya tiene los ejemplos de la guía: el agente 8001 «Ventas turno mañana», la extensión callback 103
«Ventas», la pausa «Comida» y el formulario «Encuesta de ventas». Se muestran, **no se tocan**. Para crear algo en
cámara se usan los otros ejemplos de la guía:

| Pantalla | Se crea en cámara | Lo borra `limpiar` |
|---|---|---|
| Agentes | 8002 «Ventas turno tarde» (ejemplo del paso 2 de la guía) | sí (Eliminar) |
| Extensiones Callback | 104 «Soporte» (la 104 Soporte ya existe en la central; ejemplo del paso 2) | sí (Eliminar; la extensión sigue en la central) |
| Pausas | **nada**: se llena «Capacitación» y se pulsa **Cancelar** | — |
| Formularios | «Encuesta turno tarde» con tres campos de la guía | sí (Eliminar) |

- **Pausas:** la guía dice que «la pantalla no tiene una opción para borrar pausas». Guardar una pausa dejaría la
  central distinta para siempre, así que el formulario se llena y se cancela (como el cortafuegos de H2a), y el video
  lo dice.
- **Formulario:** el nombre «Encuesta de ventas» ya existe; el nuevo se llama «Encuesta turno tarde» para que la
  limpieza no pueda confundirlos. Sus campos son los de la captura de la guía: Nombre del cliente (texto), Producto de
  interés (lista: Paquete básico, Paquete empresarial) y Fecha de seguimiento (fecha).
- **Contraseñas:** desechables en cada toma, solo dígitos, en campos de contraseña (puntos) y además difuminados.
- **Diferencias con la fuente:** la captura de la guía «Por reparar» muestra el menú «Recesos»; la central de hoy dice
  «Pausas». El video usa el nombre de la pantalla. En la lista de callback, el estado sale «Desconectado ❌».
- Al eliminar, el agente y la callback quedan inactivos en la base del Call Center (la guía lo dice en «Para el
  técnico»); no se ven en ninguna lista.

## Guion

| # | Tipo | Pantalla | Subtítulo |
|---|---|---|---|
| a1 | T | Agentes, pausas y formularios | Centro de llamadas: agentes, pausas y formularios. |
| a2 | T | Hola, soy Tania | Hola, soy Tania. En este número: los agentes, las extensiones callback, las pausas y los formularios del Call Center. |
| b1 | T | 01 Agentes | Un agente es una persona que atiende llamadas en el Call Center. |
| b2 | T | 01 Agentes | Cada agente tiene un número y una contraseña con los que inicia sesión en la Consola de Agente. |
| b3 | T | 01 Agentes | Por ejemplo, la Oficina Ejemplo da de alta al agente 8001, Ventas turno mañana, para la persona que llama a los clientes por la mañana. |
| b4 | T | 01 ¿Agente o extensión callback? | Un agente de esta pantalla es una cuenta propia del Call Center. Si prefiere que la extensión del teléfono sea el agente, use las Extensiones Callback. |
| c1 | V | clic en Opciones de Agente; [1] Agentes; se abre | Paso 1. Abra Call Center, Opciones de Agente y después Agentes. |
| c2 | V | [1] Nuevo agente | 1. Nuevo agente abre el formulario para crear un agente. |
| c3 | V | [2] Eliminar, [3] Desconectar | 2. Eliminar borra el agente marcado; sus llamadas siguen en los reportes. 3. Desconectar cierra su sesión en la Consola de Agente. |
| c4 | V | [4] Mostrar Filtro | 4. Mostrar Filtro muestra solo los agentes en un estado: Todos, Conectado, Desconectado o Por reparar. |
| c5 | V | [5] selección de 8001, [6] palomita | 5. Aquí se marca el agente para Eliminar o Desconectar. 6. La palomita en Configurar indica que el agente está en orden. |
| c6 | V | [7] Estado, [8] [Editar] | 7. Estado: Conectado si tiene la sesión abierta, Desconectado si no. 8. Editar cambia su nombre o sus contraseñas. |
| d1 | V | [1] Nuevo agente; clic | Paso 2. Pulse Nuevo agente. |
| d2 | V | [1] Número de agente: 8002 | 1. Número de agente: solo dígitos, por ejemplo 8002. Es el número con el que inicia sesión y no puede repetirse. |
| d3 | V | [2] Nombre: Ventas turno tarde | 2. Nombre: el que verá en la lista y en los reportes, por ejemplo Ventas turno tarde. |
| d4 | V | [3] Contraseña, [4] repetirla (puntos, difuminado) | 3 y 4. La contraseña del agente para iniciar sesión, y la misma contraseña otra vez. |
| d5 | V | [5] Contraseña ECCP, [6] repetirla (vacías) | 5 y 6. La contraseña ECCP la usan los programas que se conectan por ECCP. Puede dejarla vacía: la central crea una al azar. |
| d6 | V | [7] Guardar, [8] Cancelar | 7. Guardar crea el agente y regresa a la lista. 8. Cancelar regresa a la lista sin crear nada. |
| d7 | V | [7] Guardar; clic | Pulse Guardar. |
| e1 | V | [1] renglón 8002 con la palomita | Cómo comprobar que funciona: el agente nuevo aparece en la lista con la palomita en Configurar. |
| e2 | V | [1] Estado Desconectado de 8002 | Su estado es Desconectado. Cuando inicie sesión en la Consola de Agente, cambia a Conectado. |
| f1 | F | captura de la guía «Por reparar» | Cada agente se guarda en la base del Call Center y en la configuración de Asterisk. Si no coinciden, la lista dice Por reparar. |
| f2 | F | captura de la guía «Por reparar» | Pulse Por reparar y confirme: la central corrige el agente, y la lista vuelve a mostrar la palomita. |
| h1 | T | 02 Extensiones Callback | Una extensión callback convierte una extensión que ya existe en un agente del Call Center. |
| h2 | T | 02 Extensiones Callback | La persona inicia sesión en la Consola de Agente con su extensión y recibe las llamadas en su propio teléfono. |
| h3 | T | 02 Extensiones Callback | Por ejemplo, en la Oficina Ejemplo la extensión 103, Ventas, se registra como extensión callback. |
| h4 | T | 02 Antes de empezar | Antes de empezar: la extensión debe existir en la central. |
| i1 | V | [1] Extensiones Callback; se abre | Paso 1. Abra Call Center, Opciones de Agente, Extensiones Callback. |
| i2 | V | [1] Nueva extensión de callback, [2] Eliminar | 1. Nueva extensión de callback abre el formulario. 2. Eliminar la quita: la extensión sigue en la central, solo deja de ser agente. |
| i3 | V | [3] Desconectar, [4] Estado, [5] [Editar] | 3. Desconectar cierra su sesión. 4. Estado: Conectado o Desconectado. 5. Editar cambia su nombre o sus contraseñas. |
| j1 | V | [1] Nueva extensión de callback; clic | Paso 2. Pulse Nueva extensión de callback. |
| j2 | V | [1] Extensión de callback: PJSIP/104 | 1. Elija la extensión. La lista solo ofrece las que todavía no están registradas; aquí, la 104. |
| j3 | V | [2] Nombre: Soporte | 2. Nombre: el que verá en la lista y en los reportes, por ejemplo Soporte. |
| j4 | V | [3] Contraseña, [4] repetirla | 3 y 4. La contraseña para iniciar sesión en la Consola de Agente, dos veces. |
| j5 | V | [5] y [6] Contraseña ECCP (vacías) | 5 y 6. La contraseña ECCP puede quedar vacía: la central crea una al azar. |
| j6 | V | [7] Guardar, [8] Cancelar | 7. Guardar registra la extensión y regresa a la lista. 8. Cancelar regresa sin registrar nada. |
| j7 | V | [7] Guardar; clic | Pulse Guardar. |
| k1 | V | [1] renglón 104, Desconectado | Cómo comprobar que funciona: la extensión aparece en la lista con el estado Desconectado. |
| k2 | V | clic en Nueva extensión de callback; [1] lista sin la 104 | Y ya no se ofrece en Nueva extensión de callback. |
| l1 | T | 03 Pausas | Las pausas son los tipos de descanso que un agente puede tomar: comida, capacitación, trámite. |
| l2 | T | 03 Pausas | Mientras un agente está en pausa no recibe llamadas, y el tiempo queda en los reportes con el nombre de la pausa. |
| l3 | T | 03 Pausas | Por ejemplo, la Oficina Ejemplo crea la pausa Comida para la hora de comida de sus agentes. |
| m1 | V | [1] Pausas en el menú; se abre | Paso 1. Abra Call Center, Pausas. |
| m2 | V | [1] Crear nueva pausa | 1. Crear nueva pausa abre el formulario para crear una pausa. |
| m3 | V | [2] Activar, [3] Desactivar | 2. Activar vuelve a poner en uso la pausa marcada. 3. Desactivar la retira sin borrarla. |
| m4 | V | [4] selección de Comida, [5] Estado, [6] [Editar pausa] | 4. Aquí se marca la pausa. 5. Estado: Activo o Inactivo. 6. Editar pausa cambia su nombre o su descripción. |
| m5 | T | 03 Las pausas no se borran | La pantalla no tiene una opción para borrar pausas, y una pausa inactiva no se puede editar. |
| n1 | V | [1] Crear nueva pausa; clic | Paso 2. Pulse Crear nueva pausa. |
| n2 | V | [1] Nombre de la pausa: Capacitación | 1. Nombre de la pausa: el que elige el agente al tomarla, por ejemplo Capacitación. Es obligatorio y no puede repetirse. |
| n3 | V | [2] Descripción: Curso o reunión de capacitación | 2. Descripción: una explicación breve, por ejemplo Curso o reunión de capacitación. |
| n4 | V | [3] Guardar, [4] Cancelar | 3. Guardar crea la pausa, ya activa, y regresa a la lista. 4. Cancelar regresa sin crear nada. |
| n5 | V | [4] Cancelar; clic; lista sin cambios | En este video pulsamos Cancelar, porque una pausa no se puede borrar. Usted pulse Guardar para crearla. |
| o1 | V | [1] Estado Activo de Comida | Cómo comprobar que funciona: la pausa aparece en la lista con el estado Activo, como Comida. |
| p1 | T | 04 Formularios | Los formularios son las preguntas que el agente llena durante una llamada de campaña. |
| p2 | T | 04 Formularios | Por ejemplo, los datos del cliente, el producto que le interesa o una fecha para volver a llamar. |
| p3 | T | 04 Formularios | Cada formulario se asigna después a una campaña. La Oficina Ejemplo crea la Encuesta de ventas para sus llamadas de ventas. |
| q1 | V | clic en Formularios; [1] Diseñador de Formularios; se abre | Paso 1. Abra Call Center, Formularios y después Diseñador de Formularios. |
| q2 | V | [1] Crear nuevo formulario | 1. Crear nuevo formulario abre el diseñador con un formulario vacío. |
| q3 | V | [2] Activar, [3] Desactivar, [4] Eliminar | 2 y 3. Activar y Desactivar: un formulario inactivo no se puede editar. 4. Eliminar lo borra, después de preguntar. |
| q4 | V | [5] Mostrar Filtro | 5. La lista muestra solo los formularios activos; con Mostrar Filtro puede ver también los inactivos. |
| q5 | V | [6] selección, [7] Editar de Encuesta de ventas | 6. Aquí se marca el formulario. 7. Editar lo abre en el diseñador; solo aparece en los formularios activos. |
| r1 | V | [1] Crear nuevo formulario; clic | Paso 2. Pulse Crear nuevo formulario. |
| r2 | V | [1] Nombre: Encuesta turno tarde | 1. Nombre del formulario, por ejemplo Encuesta turno tarde. Es obligatorio. |
| r3 | V | [2] Descripción | 2. Descripción: una explicación breve, por ejemplo Preguntas para las llamadas de la tarde. |
| r4 | V | [3] campo nuevo: Nombre del cliente | 3. En la última fila escriba el nombre del campo, el texto que verá el agente: Nombre del cliente. |
| r5 | V | [4] Tipo texto | 4. Tipo: cómo se captura el dato. Tipo texto es una línea, por ejemplo el nombre del cliente. |
| r6 | V | [5] botón más; clic; fila nueva | 5. Pulse el botón más: el campo se agrega al formulario y se abre otra fila vacía. |
| r7 | V | [3] Producto de interés, [4] Tipo lista | Otro campo: Producto de interés, de Tipo lista, una lista de opciones para elegir. |
| r8 | V | [6] opciones de la lista; se pasan dos | 6. Escriba cada opción a la izquierda y pulse >> para pasarla a la lista: Paquete básico y Paquete empresarial. |
| r9 | V | [7] botón << | Para quitar una opción, márquela en la lista y pulse <<. |
| s1 | V | [5] botón más; clic | Pulse el botón más para agregar el campo. |
| s2 | V | [3] Fecha de seguimiento, [4] Tipo fecha; más | Y un campo de Tipo fecha: Fecha de seguimiento, cuándo volver a llamar. |
| s3 | V | [8] columna Orden, [9] botón menos | 8. Los campos aparecen en el orden de la columna Orden. 9. El botón menos quita ese campo del formulario. |
| s4 | V | [10] Guardar, [11] Cancelar | 10. Guardar guarda el formulario y sus campos y regresa a la lista. 11. Cancelar regresa sin guardar. |
| s5 | V | [10] Guardar; clic | Pulse Guardar. |
| t1 | V | [1] Encuesta turno tarde, Activo | Cómo comprobar que funciona: el formulario aparece en la lista con el estado Activo. |
| t2 | V | [1] Vista Previa de Formularios; se abre | Para verlo como lo verá el agente, abra Formularios, Vista Previa de Formularios. |
| t3 | V | [1] Vista previa de Encuesta turno tarde; clic | Pulse Vista previa en su fila. |
| t4 | V | [1] nombre y descripción, [2] campos | La vista previa muestra el nombre, la descripción y los campos en orden. Lo que escriba ahí no se guarda. |
| y1 | T | 05 Lo que vimos | Resumen. Los agentes son cuentas del Call Center con número y contraseña. |
| y2 | T | 05 Lo que vimos | Las extensiones callback hacen agente a una extensión que ya existe. |
| y3 | T | 05 Lo que vimos | Las pausas se activan o se desactivan; la pantalla no las borra. |
| y4 | T | 05 Lo que vimos | Y los formularios preparan las preguntas que el agente llena en cada llamada. |
| z1 | T | N3 · Campañas entrantes y salientes | En el próximo video: campañas entrantes y salientes. |
| z2 | T | tlaniapbx.com/capacitacion | Toda la colección en tlaniapbx.com/capacitacion. |

## Limpieza

`lab.js n2 limpiar` borra el agente 8002, la extensión callback 104 y el formulario «Encuesta turno tarde» (también
cuando un segmento falla); nunca toca 8001, 103, «Comida» ni «Encuesta de ventas». No hay cambios de la PBX: no se
aplica nada.
