# Guion del video N4 · La consola del agente

Narrado por Tania con la voz local (Clonar-voz, «Kelyn», semilla 42). Fuente: guía N4
(`tlania-work/tlania-docs/docs/capacitacion/guias/N4-consola-del-agente.md`), lección
`21-centro-de-llamadas/09-consola-de-agente`. Se genera con `herramientas/guiones/n4.py` (esta tabla es su copia legible).
«Si algo falla» y «Para el técnico» quedan en el PDF.

- **Central:** VM 110 del laboratorio pve1. **Serie N:** acento `#0E6E8C`, brillo `#4CC3E6`, cenefa `cenefa_flores_abanico`.
- **Tania:** `tania-agente-diadema.png` en portada, tarjeta de lección y cierre.
- **Leyenda:** `T` tarjeta, `V` en vivo, `F` figura de la guía (con sus recuadros).

## Lo que ya tiene la central y lo que pasa en cámara

El laboratorio ya tiene los ejemplos de la guía: el agente 8001 «Ventas turno mañana», la extensión callback 103
«Ventas», la pausa Comida, la cola 500 y la campaña «Atención a clientes». Se muestran, **no se tocan**.

| Pantalla | En cámara | Lo borra `limpiar` |
|---|---|---|
| Consola de Agente (inicio de sesión) | se elige Agent/8001 y PJSIP/103 y se escribe una contraseña desechable, borrosa; **no se pulsa Ingresar** | — (nada se envía) |
| Call Center › Configuración | se señala **Detener** (Estado del marcador); no se pulsa | — |
| Consola de Agente (callback) | se marca la casilla, se elige PJSIP/103 - Ventas y se escribe una contraseña borrosa; **no se pulsa Ingresar** | — |

- **Por qué no se inicia sesión:** al pulsar Ingresar la central llama a la extensión del agente; el video no llama a
  la extensión de prueba ni deja agentes en sesión. Las pantallas de la sesión (esperando, llamada, pausa, transferencia,
  agendar) y el miembro dinámico de la cola (paso 5) son las **figuras de la guía** (`img/callcenter/cc-cons-*.png`), con sus
  recuadros numerados.
- `lab.js n4 estado` comprueba que el agente 8001 y la callback 103 siguen «Desconectado» y que los usuarios ECCP no
  cambian (`agentconsole` ya existía).
- **Diferencias con la fuente:** ninguna en el texto; el paso 1 se muestra sin enviar el formulario (vea arriba).

## Guion

| # | Tipo | Subtítulo |
|---|---|---|
| a1 | T | Centro de llamadas: la consola del agente. |
| a2 | T | Hola, soy Tania. En este número: cómo inicia sesión el agente, cómo atiende y toma pausas, cómo transfiere y cómo agenda una llamada. |
| b1 | T | Es la pantalla del agente: con ella inicia sesión, recibe las llamadas de la cola, ve los datos del cliente y el guion, y llena el formulario. |
| b2 | T | Por ejemplo, el agente 8001, Ventas turno mañana, atiende desde la extensión 103 las llamadas de la campaña Atención a clientes. |
| b3 | T | Antes de empezar: el agente debe existir y estar en la cola como agente fijo, y necesita un teléfono en su extensión. |
| b4 | T | La campaña debe estar Activa y dentro de su horario; fuera de él, la llamada llega al agente sin campaña, guion ni formulario. |
| c1 | V | Paso 1. Inicie sesión: abra Call Center, Consola de Agente. |
| c2 | V | 1. Número de agente: elija su agente, por ejemplo Agent/8001, Ventas turno mañana. |
| c3 | V | 2. Extensión: la del teléfono que usará, por ejemplo PJSIP/103. |
| c4 | V | 3. Contraseña: la contraseña del agente, no la de la extensión. |
| c5 | V | 4. Inicio de sesión de callback: déjela sin marcar para un agente como el 8001. |
| c6 | V | 5. Ingresar inicia la sesión: la central llama a su extensión. Conteste el teléfono y no cuelgue; mientras espera, oye música. |
| c7 | V | Si la contraseña no es correcta, aparece Contraseña de agente incorrecta. Aquí no pulsamos Ingresar, para no llamar a la extensión de prueba. |
| d1 | F | Con la sesión abierta: 1. Estado. Dice No hay llamada activa mientras espera, con el tiempo en ese estado. |
| d2 | F | 2. Turno: con Desde, Hasta y Aplicar elige las horas; los contadores suman el tiempo en sesión, en pausa y en espera. |
| d3 | F | 3. Iniciar pausa, en el paso 3. 4. Terminar sesión: deja de recibir llamadas y vuelve la pantalla de inicio. |
| e1 | F | Paso 2. Cuando entra una llamada de la cola, el teléfono la conecta sola. 1. Estado: Conectado a la llamada, con la duración. |
| e2 | F | 2. Información: la campaña, el número que llama y el Contacto, si el número está en la lista de clientes. |
| e3 | F | Si el número coincide con un solo cliente, la central lo enlaza sola y Confirmar contacto queda gris. |
| e4 | F | 3. Guion: lo que el agente debe decir. 4. Formulario: las preguntas de la campaña; la fecha se escribe como 2026-12-20 o con el calendario. |
| e5 | F | 5. Colgar termina la llamada. 6. Poner en espera: el cliente oye música, y el botón cambia a Quitar espera. |
| e6 | F | 7. Transferir, en el paso 4. 8. Guardar datos guarda las respuestas del formulario. Agendar llamada es para campañas salientes. |
| f1 | F | Paso 3. Para tomar una pausa, pulse Iniciar pausa. 1. Tipo de pausa: elija la pausa, por ejemplo Comida. |
| f2 | F | 2. Iniciar pausa. Mientras dura, no le llegan llamadas y el botón dice Terminar pausa; púlselo para volver a recibir llamadas. |
| g1 | F | Paso 4. Durante una llamada, pulse Transferir. 1. Transferencia a ciegas: pasa la llamada sin hablar antes con la otra extensión. |
| g2 | F | 2. Transferencia asistida: primero habla usted con la otra extensión. 3. Transferir a agente cambia la casilla por la lista de agentes. |
| g3 | F | 4. Extensión: solo el número, por ejemplo 104. 5. Transferir: a ciegas, la consola queda libre para la siguiente llamada. |
| g4 | F | En la asistida, el cliente oye música y la central marca a la extensión. Mientras suena, Colgar cambia a Cancelar transferencia. |
| g5 | F | 1. Usted sigue Conectado a la llamada. 2. Cancelar transferencia deja de marcar y lo regresa con el cliente. |
| g6 | F | Cuando la otra persona contesta, hable con ella. 1. La llamada con el cliente sigue en espera. |
| g7 | F | 2. Completar transferencia une al cliente con la otra extensión, y la consola queda libre para la siguiente llamada. |
| h1 | F | Paso 5. Una extensión callback atiende con su propio teléfono: la central no la llama, la agrega a la cola y le pasa las llamadas. |
| h2 | F | Antes, en PBX, Colas, abra la cola, por ejemplo 500 Ventas. 1. Miembros Dinámicos: escriba P103,0, la letra P, la extensión y la penalidad. |
| h3 | F | Pulse Enviar y Aplicar Cambios. Sin la P, la 103 solo entra a la cola con *45 desde el teléfono, no desde la consola. |
| h4 | V | Luego, en Call Center, Configuración, pulse Detener e Iniciar para que el marcador lea el cambio. |
| h5 | V | Después, en la Consola de Agente: 1. Inicio de sesión de callback. Márquela: el formulario cambia a los datos de la extensión. |
| h6 | V | 2. Extensión de callback, por ejemplo PJSIP/103, Ventas. 3. Contraseña: la de la extensión callback. |
| h7 | V | 4. Ingresar: la consola se abre y la extensión entra a la cola. Al pulsar Terminar sesión, sale de la cola. |
| h8 | V | Una extensión no puede ser a la vez la de un agente y una callback: aparece La extensión ya está siendo usada por otro agente. |
| i1 | F | Paso 6. En una llamada de campaña saliente, el agente puede pedir que se vuelva a llamar al cliente: pulse Agendar llamada. |
| i2 | F | 1. Número de teléfono: ya trae el del cliente; cámbielo si el cliente dio otro. 2. Nombres: el nombre del cliente. |
| i3 | F | 3. Llamar al final de la campaña: el número vuelve a la lista y lo llama cualquier agente. 4. Agendar por fecha muestra las fechas y horas. |
| i4 | F | 5. Fecha de inicio y de fin: los días en que se puede llamar, no antes de hoy. 6. Hora de inicio y de fin, por ejemplo de 10:00 a 13:00. |
| i5 | F | 7. Agendar con el mismo agente: la llamada le llega a usted. 8. Agendar lo guarda; Cerrar lo cancela. |
| j1 | T | Cómo comprobar que funciona: después de Ingresar, su teléfono suena; al contestar, la consola dice No hay llamada activa. |
| j2 | T | Una llamada a la cola aparece con la campaña, el guion y el formulario. Con Iniciar pausa, el botón cambia a Terminar pausa. |
| j3 | T | Después de Agendar, el marcador vuelve a llamar en el horario elegido, y la llamada aparece en Reportes, Detalle de Llamadas. |
| y1 | T | Resumen. El agente inicia sesión con su número, su extensión y su contraseña, y contesta la llamada de la central. |
| y2 | T | Atiende con el guion y el formulario, guarda los datos y toma pausas. |
| y3 | T | Transfiere a ciegas, o asistida, hablando antes con la otra extensión. |
| y4 | T | Y la extensión callback atiende con su propio teléfono; en las campañas salientes, el agente agenda llamadas. |
| z1 | T | En el próximo video: los reportes y el monitoreo. |
| z2 | T | Toda la colección en tlaniapbx.com/capacitacion. |

## Cierre y limpieza

`node lab.js n4 limpiar` y `estado`; comparar con `n4/build/estado-antes.json` (stdout) y `estado-antes.err` (secciones del Call Center).
