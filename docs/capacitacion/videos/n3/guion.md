# Guion del video N3 · Campañas entrantes y salientes

Narrado por Tania con la voz local (Clonar-voz, «Kelyn», semilla 42). Fuente: guía N3
(`tlania-work/tlania-docs/docs/capacitacion/guias/N3-campanas-entrantes-y-salientes.md`), lecciones
`21-centro-de-llamadas/07-llamadas-entrantes` y `08-llamadas-salientes`. Se genera con `herramientas/guiones/n3.py`
(esta tabla es su copia legible). «Si algo falla» y «Para el técnico» quedan en el PDF.

- **Central:** VM 110 del laboratorio pve1. **Serie N:** acento `#0E6E8C`, brillo `#4CC3E6`, cenefa `cenefa_flores_abanico`.
- **Tania:** `tania-agente-diadema.png` en portada, tarjetas de lección y cierre.
- **Leyenda:** `T` tarjeta, `V` en vivo, `F` figura de la guía.

## Lo que ya tiene la central y lo que se crea en cámara

El laboratorio ya tiene los ejemplos de la guía: la cola 500 reservada con su guion, la campaña entrante «Atención a
clientes», las salientes «Cobranza diciembre» y «Encuesta de satisfacción», la URL «Ficha del cliente» y tres números
en la Lista de No Llamar (5550009001 a 5550009003). Se muestran, **no se tocan**.

| Pantalla | En cámara | Lo borra `limpiar` |
|---|---|---|
| Colas (Call Center) | se elige la 501, se escribe el guion y se pulsa **Cancelar** | — (una cola reservada no se borra) |
| Clientes | solo se muestra; la carga se ve en la figura de la guía | — (los clientes no se borran) |
| Campañas Entrantes | «Atención turno tarde», hoy al 29 de enero, 14:00 a 20:00, cola 500, formulario «Encuesta de ventas» | sí (Eliminar) |
| URLs Externos | se llena la URL del ejemplo y se pulsa **Cancelar** | — (la pantalla no borra URLs) |
| Lista de No Llamar | 5550009004 se agrega y se **elimina en cámara** | sí, si quedara |
| Campañas (salientes) | «Cobranza enero», 4 al 29 de enero, 9:00 a 18:00, PJSIP/trunk2, cola 501, 3 intentos; se cargan dos números ficticios (`n3/csv/cobranza-enero.csv`) | sí (Eliminar) |

- **Seguridad de la campaña saliente:** nunca se activa. Se crea **Inactiva** (la escena se detiene si no lo está
  antes de cargar números), con fechas de enero y números 555 ficticios; uno de ellos (5550009001) está en la Lista
  de No Llamar, así que el video muestra «Total 2, pendientes 1», como pide «Cómo comprobar».
- **Numeración:** los recuadros siguen la guía en las listas; en el formulario de la campaña saliente se numeran en el
  orden de la pantalla (Nombre, Formulario, Troncal, Canales, Cola, Intentos).
- **Diferencias con la fuente:** el ejemplo de la guía (cola 500, «Atención a clientes», «Cobranza diciembre») ya
  existe, por eso las campañas nuevas usan otros nombres. La ventana de enlace, tabla y caracteres del guion no se
  abre en cámara (son ventanas emergentes); se señalan sus botones.

## Guion

| # | Tipo | Subtítulo |
|---|---|---|
| a1 | T | Centro de llamadas: campañas entrantes y salientes. |
| a2 | T | Hola, soy Tania. En este número: las campañas entrantes, que reparten las llamadas que llegan, y las salientes, que marcan listas de clientes. |
| b1 | T | En una campaña entrante, los agentes del Call Center atienden las llamadas que entran a una cola. |
| b2 | T | El agente ve un guion, lo que debe decir, y un formulario para anotar los datos. |
| b3 | T | Por ejemplo, la Oficina Ejemplo atiende la cola 500 Ventas con la campaña Atención a clientes. |
| b4 | T | Antes de empezar: la cola debe existir en la central, con los agentes del Call Center como agentes fijos, y necesita un formulario activo. |
| b5 | T | En Agentes fijos escriba el número del agente con una A delante y coma cero al final: A8001,0 es el agente 8001. |
| c1 | V | Paso 1. Reserve la cola para el Call Center: abra Call Center, Llamadas Entrantes, Colas. |
| c2 | V | 1. Seleccionar una cola la reserva para las campañas entrantes. 2 y 3. Activar o Desactivar la cola marcada, y Cambiar estado. |
| c4 | V | 4. Aquí se marca la cola. 5. Estado: Activa o Inactiva. 6. Editar cambia el guion de la cola. |
| d1 | V | Pulse Seleccionar una cola. |
| d2 | V | 1. Cola. Solo aparecen las colas de la central que todavía no están reservadas; aquí, la 501 Cobranza. |
| d3 | V | 2. Guion: lo que el agente debe decir al contestar, por ejemplo un saludo. Es obligatorio. |
| d4 | V | La barra da formato al texto. Enlace, carácter especial y tabla abren una ventana pequeña; si no se abre, permita las ventanas emergentes. |
| d6 | V | 3. Guardar reserva la cola y regresa a la lista. 4. Cancelar regresa a la lista sin guardar. |
| d7 | V | Aquí pulsamos Cancelar: la 501 es la cola de las llamadas salientes, y una cola reservada para llamadas entrantes no sirve en una campaña saliente. |
| e1 | V | Paso 2, opcional. Cargue los clientes: abra Llamadas Entrantes, Clientes. |
| e3 | V | 4. Formato: un archivo CSV, que puede guardar desde una hoja de cálculo. Cada renglón lleva el teléfono, la cédula o el RFC, el nombre y el apellido. |
| e4 | V | 2. Archivo: elija el CSV. 3. Subir lo carga, después de preguntar. 5. Descargar contactos descarga todos los clientes. |
| e5 | F | 1. Resultado: cuántos clientes se agregaron y cuántos se actualizaron. Si la cédula o el RFC ya existe, se actualizan sus datos. |
| f1 | V | Paso 3. Cree la campaña: abra Llamadas Entrantes, Campañas Entrantes. |
| f2 | V | 1. Crear nueva campaña. 2 y 3. Activar o Desactivar y Cambiar estado. 4. Eliminar borra la campaña marcada, después de preguntar. |
| f3 | V | 5. Aquí se marca la campaña. 6. Pulse su nombre para editarla. |
| g1 | V | Pulse Crear nueva campaña. |
| g2 | V | 1. Nombre, por ejemplo Atención turno tarde. Es obligatorio. |
| g3 | V | 2 y 3. Inicio y Fin: elija el primer y el último día con el calendario. Después del fin, la campaña ya no recibe llamadas. |
| g5 | V | 4. Hora de inicio, por ejemplo 14:00. 5. Hora de fin, por ejemplo 20:00. |
| g6 | V | 6. Formularios disponibles: marque uno, 7. y pulse >> para pasarlo a 8. Formularios elegidos. Debe haber al menos uno. |
| g8 | V | 9. URL externa, opcional: una página que se abre en la Consola de Agente con cada llamada. |
| g9 | V | 10. Cola: la cola reservada en el paso 1, por ejemplo 500 Ventas. |
| g10 | V | 11. Guion: lo que el agente debe decir en esta campaña. Es obligatorio. |
| g12 | V | 12. Guardar guarda la campaña y regresa a la lista; 13. Cancelar regresa sin guardar. Pulse Guardar. |
| h1 | V | Cómo comprobar que funciona: la campaña aparece en la lista con el estado Activa, su rango de fechas, su horario y su cola. |
| h2 | V | La cola aparece en Colas con el estado Activa. Para recibir llamadas, el agente inicia sesión en la Consola de Agente. |
| i1 | T | En una campaña saliente, la central marca sola una lista de números y pasa cada llamada contestada a un agente libre. |
| i2 | T | Por ejemplo, la Oficina Ejemplo cobra sus pagos pendientes con la campaña Cobranza diciembre, atendida por la cola 501 Cobranza. |
| i3 | T | Antes de empezar: una cola y un formulario, igual que en las entrantes, y una troncal para marcar a la calle. |
| i5 | T | Importante: una campaña activa, con números cargados y dentro de su horario, empieza a marcar de inmediato. |
| i6 | T | Las campañas nuevas se crean inactivas: actívela solo cuando la lista de números y la de No Llamar estén revisadas. |
| j1 | V | Paso 1, opcional: la URL externa. Abra Call Center, Llamadas Salientes, URLs Externos. |
| j2 | V | Una URL externa abre otra aplicación web, como el sistema de clientes, en la Consola de Agente cuando entra una llamada. |
| j3 | V | 1. Nueva URL agrega una. 2. Plantilla: la dirección que se abrirá. 3. Editar cambia la URL o la desactiva. |
| k1 | V | Pulse Nueva URL. |
| k2 | V | 1. Plantilla de URL: la dirección. Puede llevar datos de la llamada entre llaves: PHONE es el número del cliente; AGENT_NUMBER, el del agente. |
| k4 | V | 2. Descripción: el nombre con el que aparece al elegirla en una campaña, por ejemplo Ficha del cliente. |
| k5 | V | 3. Abrir URL en: ventana nueva, ventana emergente, marco incrustado o JSONP; las versiones al colgar la abren al terminar la llamada. |
| k7 | V | 4. Guardar crea la URL. Aquí pulsamos Cancelar: la Oficina Ejemplo ya tiene su Ficha del cliente, y la pantalla no borra URLs. |
| l1 | V | Paso 2. Los números de la Lista de No Llamar nunca se marcan, aunque vengan en el archivo de una campaña. |
| l2 | V | Abra Llamadas Salientes, Lista de No Llamar. |
| l3 | V | Pulse Agregar. |
| l4 | V | 1. Subir archivo carga muchos números de una vez. 2. Agregar nuevo número escribe uno solo. |
| l5 | V | 3. Número: solo dígitos, sin espacios ni guiones, por ejemplo 5550009004. |
| l6 | V | 4. Guardar lo agrega; si el número ya estaba, no se duplica. Pulse Guardar. |
| l8 | V | El número aparece en la lista. 1. Agregar agrega más. 2. Eliminar quita los números marcados, después de pedir confirmación. |
| l9 | V | Marque el número de prueba y pulse Eliminar. |
| l10 | V | El número de prueba ya no está en la lista. |
| m1 | V | Paso 3. Abra Llamadas Salientes, Campañas. |
| m2 | V | Pulse Crear nueva campaña. |
| m3 | V | 1. Llene el nombre como en una campaña entrante, por ejemplo Cobranza enero. |
| m4 | V | El rango de fechas, con el calendario: el primer día y el último; por ejemplo, del 4 al 29 de enero. |
| m5 | V | Y el horario diario, por ejemplo de 9:00 a 18:00. |
| m6 | V | 2. Formulario: páselo a la lista de elegidos con >>. |
| m7 | V | 3. Troncal: por dónde salen las llamadas, por ejemplo PJSIP/trunk2. Con Por plan de marcado siguen las rutas de salida de la central. |
| m8 | V | 4. Máx. de canales: cuántas llamadas hace a la vez; 0 es sin límite. Contexto se deja en from-internal. |
| m9 | V | 5. Cola: la cola cuyos agentes atienden, la 501 Cobranza. No se ofrecen las colas reservadas para llamadas entrantes. |
| m10 | V | 6. Intentos: cuántas veces vuelve a marcar un número que no contestó, por ejemplo 3. |
| m11 | V | Y el guion, como en la campaña entrante. |
| m12 | V | Pulse Guardar. |
| m13 | V | La campaña queda en la lista como Inactiva. |
| n1 | V | Paso 4. Cargue los números: pulse Cargar contactos en la fila de la campaña. |
| n2 | V | 1. Codificación: deje UTF-8, salvo que su archivo use otra. |
| n3 | V | 2. Archivo de llamadas: un CSV con el teléfono en la primera columna. Puede llevar más datos, con sus títulos en la primera línea. |
| n5 | V | 3. Guardar carga los números y regresa a la lista. |
| o1 | V | Paso 5. 1. Crear nueva campaña agrega otra. 2 y 3. Activar o Desactivar la campaña marcada, y Cambiar estado. |
| o2 | V | 4. Purgar llamadas pendientes borra de la campaña marcada los números que aún no se marcan; pide confirmación. |
| o3 | V | 5. Para borrar una campaña, márquela y pulse Eliminar; la central pide confirmación. |
| o4 | V | 6. Cargar contactos agrega más números. Datos CSV, a su lado, descarga los resultados de las llamadas. |
| p1 | V | Cómo comprobar que funciona: la campaña aparece en la lista con su troncal, su cola y el número de llamadas cargadas. |
| p2 | V | Llamadas pendientes es menor que Total de llamadas si algún número está en la Lista de No Llamar: aquí, uno de los dos. |
| p3 | V | Al activarla, dentro de su horario y con un agente en sesión, la central empieza a marcar. Aquí la dejamos inactiva. |
| y1 | T | Resumen. Una campaña entrante empieza por reservar la cola, con su guion. |
| y2 | T | La campaña lleva fechas, horario, formulario, cola y guion. |
| y3 | T | La URL externa abre otra aplicación, y la Lista de No Llamar evita marcar esos números. |
| y4 | T | Y la campaña saliente se crea inactiva: actívela cuando sus listas estén revisadas. |
| z1 | T | En el próximo video: la consola del agente. |
| z2 | T | Toda la colección en tlaniapbx.com/capacitacion. |

## Cierre y limpieza

Antes: `node lab.js n3 estado > n3/build/estado-antes.json`. Entre tomas: `node lab.js n3 limpiar-camara`.
Al final: `node lab.js n3 limpiar`, `node lab.js n3 estado` y comparar con `estado-antes.json`.
