# Guion del video N1 · Qué es el Call Center y cómo se prepara

Narrado por Tania con la voz local (Clonar-voz, «Kelyn», semilla 42). Fuente: guía N1
(`tlania-work/tlania-docs/docs/capacitacion/guias/N1-centro-de-llamadas.pdf`), lecciones `21-centro-de-llamadas/00`,
`01` y `02`. Se genera con `herramientas/guiones/n1.py` (esta tabla es su copia legible). Las secciones «Las opciones
de la pantalla», «Si algo falla» y «Para el técnico» quedan en el PDF, salvo el aviso de detener el marcador (f4).

- **Central:** VM 110 del laboratorio pve1. **Serie N:** acento `#0E6E8C`, brillo `#4CC3E6`, cenefa `cenefa_flores_abanico`.
- **Tania:** `tania-agente-diadema.png` en portada, tarjetas de lección y cierre.
- **Leyenda:** `T` tarjeta, `V` en vivo, `[n]` recuadro rojo número n.

## Preparación y limpieza (no salen en el video)

- `preparar` anota «Tiempo máximo de inactividad del agente» (15) en `build/sembrado.json` y borra restos de una toma.
- En cámara se pone 30 y se crea el usuario ECCP `crm-ventas` (contraseña desechable de cada toma).
- `limpiar` borra `crm-ventas` y regresa el valor anotado; `agentconsole` nunca se toca.

| # | Tipo | Pantalla | Subtítulo |
|---|---|---|---|
| a1 | T | Qué es el Call Center y cómo se prepara | Centro de llamadas: qué es el Call Center y cómo se prepara. |
| a2 | T | Hola, soy Tania | Hola, soy Tania. En este número: qué es el Call Center, cómo se ajusta el marcador y los usuarios ECCP. |
| b1 | T | 01 El Call Center | El Call Center convierte la central en un centro de atención telefónica: un grupo de personas, los agentes, atiende las llamadas. |
| b2 | T | 01 El Call Center | Las llamadas entran por una cola, o la central las marca sola desde una lista de números: eso es una campaña. |
| b3 | T | 01 El Call Center | Por ejemplo, Ventas llama cada mañana a una lista de clientes: la central marca y pasa a un agente libre solo las llamadas que alguien contesta. |
| c1 | V | [1] grupo Call Center del menú | El Call Center es un paquete adicional. Cuando está instalado aparece el menú Call Center en la barra de la izquierda. |
| c2 | V | [1] Consola de Agente | 1. Consola de Agente: con ella cada agente inicia sesión, recibe las llamadas y toma pausas. |
| c3 | V | [2] Llamadas Salientes, [3] Llamadas Entrantes | 2 y 3. Llamadas Salientes: las campañas que marcan una lista. Llamadas Entrantes: las colas y campañas que atienden lo que llega. |
| c4 | V | [4] Opciones de Agente, [5] Pausas | 4 y 5. Opciones de Agente: los agentes, los usuarios ECCP y las extensiones callback. Pausas: comida, capacitación y otras. |
| c5 | V | [6] Formularios, [7] Reportes | 6 y 7. Formularios: las preguntas que el agente llena en la llamada. Reportes: los informes y el monitoreo en vivo. |
| c6 | V | [8] Configuración | 8. Configuración: los ajustes del marcador y su botón para detenerlo o iniciarlo. |
| b4 | T | 01 ¿Qué es el marcador? | El marcador es el programa de la central que marca las campañas, reparte las llamadas a los agentes y da servicio a la Consola de Agente. |
| b5 | T | 01 ¿Qué es el marcador? | Si el marcador está detenido, nada de esto funciona. |
| d1 | T | 02 Configuración del Call Center | Aquí se ajusta cómo trabaja el marcador, y se detiene o se vuelve a iniciar. |
| d2 | T | 02 Configuración del Call Center | Por ejemplo, si los agentes se levantan sin tomar una pausa, aquí decide cuántos minutos sin actividad espera antes de cerrar su sesión. |
| d3 | T | 02 Antes de cambiar algo | Los valores de fábrica sirven para casi cualquier oficina. Cambie solo lo que necesite y anote el valor anterior. |
| e1 | V | [1] Configuración en el menú; se abre | Paso 1. Abra Call Center, Configuración. |
| e2 | V | [1] campo; se escribe 30 | Paso 2. En Tiempo máximo de inactividad del agente escriba 30. Son minutos sin llamadas y sin estar en pausa. |
| e3 | V | [2] Guardar; clic, recarga; [1] campo | Paso 3. Pulse Guardar. La página vuelve a cargar con el valor nuevo. |
| e4 | V | [1] campo con 30 | Paso 4. El cambio aplica a cada agente la próxima vez que inicie sesión en la Consola de Agente. |
| f1 | V | [1] Configuración; se vuelve a abrir | Cómo comprobar que funciona: vuelva a abrir Call Center, Configuración. |
| f2 | V | [1] campo con 30 | El campo que cambió muestra el valor nuevo: 30. |
| f3 | V | [1] Estado del marcador: En ejecución | A la derecha, Estado actual dice En ejecución. Si dice Detenido, pulse Iniciar. |
| f4 | T | 02 Detener el marcador | Con el marcador detenido no salen las llamadas de las campañas y la Consola de Agente no se conecta. Deténgalo solo cuando nadie trabaje. |
| h1 | T | 03 Usuarios ECCP | ECCP es el protocolo con el que otro programa, como un sistema de ventas, se conecta al marcador. |
| h2 | T | 03 Usuarios ECCP | Si la oficina conecta su sistema de ventas para que los agentes trabajen desde ahí, ese sistema necesita su propio usuario ECCP. |
| h3 | T | 03 Usuarios ECCP | La lista trae de fábrica el usuario agentconsole, el de la Consola de Agente. Si nadie conecta otro programa, no hace falta crear ninguno. |
| h4 | T | 03 No toque agentconsole | No cambie ni borre agentconsole. Si lo borra, la Consola de Agente lo vuelve a crear la siguiente vez que un agente inicia sesión. |
| i1 | V | clic en Opciones de Agente; [1] Usuarios ECCP; se abre | Paso 1. Abra Call Center, Opciones de Agente, Usuarios ECCP. |
| i2 | V | [1] renglón agentconsole | En la lista está agentconsole, el usuario de la Consola de Agente. |
| j1 | V | [1] Nuevo usuario ECCP; clic | Paso 2. Pulse Nuevo usuario ECCP. |
| j2 | V | [1] Nombre de usuario: crm-ventas | Nombre de usuario: el que usará el otro programa para conectarse, por ejemplo crm-ventas. |
| j3 | V | [2] Contraseña, [3] repetirla (puntos, difuminado) | La contraseña es obligatoria. Escríbala otra vez en el campo de abajo. |
| j4 | V | [4] Guardar, [5] Cancelar (sin pulsar) | Arriba están Guardar y Cancelar. Cancelar regresa a la lista sin crear nada. |
| j5 | V | [4] Guardar; clic | Pulse Guardar: el usuario se crea y regresa a la lista. |
| j6 | V | [1] renglón crm-ventas | El usuario nuevo aparece en la lista. Entregue el nombre y la contraseña a quien configura el otro programa. |
| j7 | V | [1] [Modificar] de crm-ventas | Para cambiar la contraseña después, pulse Modificar, escriba la nueva dos veces y pulse Aplicar cambios. |
| j8 | V | [1] selección de crm-ventas (sin marcar), [2] Eliminar (sin pulsar) | Para borrar un usuario, márquelo aquí y pulse Eliminar. Antes, la central pregunta: Cancelar no borra nada. |
| k1 | T | 03 La conexión | El otro programa se conecta con ese nombre y esa contraseña. Con una contraseña distinta, la conexión se rechaza. |
| r1 | T | 04 Lo que vimos | Resumen. El Call Center convierte la central en un centro de atención telefónica. |
| r2 | T | 04 Lo que vimos | En Configuración se ajusta el marcador, que debe decir En ejecución. |
| r3 | T | 04 Lo que vimos | Y los usuarios ECCP conectan otros programas; agentconsole no se toca. |
| z1 | T | N2 · Agentes, pausas y formularios | En el próximo video: agentes, pausas y formularios. |
| z2 | T | tlaniapbx.com/capacitacion | Toda la colección en tlaniapbx.com/capacitacion. |
