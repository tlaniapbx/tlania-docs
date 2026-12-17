<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Llamadas entrantes

**Para qué sirve.** Que los agentes del Call Center atiendan las llamadas que entran a una cola, con
un **guion** (lo que el agente debe decir) y un formulario para anotar los datos. Esto se llama
**campaña entrante**. Por ejemplo, la Oficina Ejemplo atiende la cola **500 Ventas** con la campaña
**Atención a clientes**.

**Antes de empezar.**

- La cola debe existir en la central, con los agentes del Call Center como agentes fijos (vea
  [Colas](../07-llamadas-entrantes/11-colas.md)). En **Agentes fijos** escriba el número del agente
  con una **A** delante y `,0` al final: `A8001,0` es el agente 8001. La ayuda del Call Center
  recomienda, en la cola: **Estrategia de Timbrado** «rrmemory», **Autorelleno** en **Sí** y
  **Saltear Agentes Ocupados** en **Sí + (ringinuse=no)**.
- Necesita al menos un formulario activo (vea [Formularios](06-formularios.md)).

**Dónde está.** Call Center › Llamadas Entrantes.

## Paso 1. Reservar la cola para el Call Center

Abra Call Center › Llamadas Entrantes › Colas.

![Colas del Call Center: lista](../img/callcenter/cc-colas-01-lista.png)

1. **Seleccionar una cola.** Reserva una cola de la central para las campañas entrantes.
2. **Activar o Desactivar.** Elija qué hacer con la cola marcada…
3. **Cambiar estado.** …y pulse aquí para aplicarlo.
4. **Selección de la cola.** Marque aquí la cola para cambiar su estado.
5. **Estado.** **Activa** o **Inactiva**.
6. **[Editar].** Cambia el guion de la cola.

Pulse **Seleccionar una cola**. La imagen muestra la cola 500 ya reservada, abierta con **[Editar]**.

![Colas del Call Center: guion](../img/callcenter/cc-colas-02-guion.png)

1. **Cola.** Elija la cola, por ejemplo **500 Ventas**. Solo aparecen las colas de la central que
   todavía no están reservadas.
2. **Guion.** Lo que el agente debe decir al contestar, por ejemplo «Buenos días, gracias por llamar a
   Oficina Ejemplo. ¿En qué le puedo ayudar?». Es obligatorio. La barra de arriba da formato al texto
   (negritas, listas, colores).
3. **Guardar.** Reserva la cola y regresa a la lista.
4. **Cancelar.** Regresa a la lista sin guardar.

Tres botones de la barra del guion abren una ventana pequeña: **Insertar enlace**, **Insertar
tabla** e **Insertar carácter especial**. Si no se abre, el navegador la bloqueó: permita las
ventanas emergentes para la dirección de la central.

![Editor de guion: insertar enlace](../img/callcenter/cc-guion-01-enlace.png)

1. **Dirección.** La página que se abrirá, por ejemplo `https://www.ejemplo.com/promociones`. Para
   un enlace de correo, empiece con `mailto:`.
2. **Texto.** Lo que verá el agente, por ejemplo «Promociones de diciembre».
3. **Abrir en.** **Ventana nueva** deja el guion a la vista mientras el agente consulta la página.
4. **Insertar enlace.** Agrega el enlace al guion. Si falta la dirección o el texto, la ventana lo
   pide.

![Editor de guion: insertar tabla](../img/callcenter/cc-guion-02-tabla.png)

1. **Filas.** Cuántos renglones tendrá la tabla.
2. **Columnas.** Cuántas columnas tendrá.
3. **Ancho.** En **por ciento** del guion o en **píxeles**.
4. **Borde.** El grosor de las líneas, en píxeles.
5. **Relleno.** El espacio dentro de cada celda, en píxeles; **Espaciado** es el espacio entre
   celdas.
6. **Insertar tabla.** Agrega la tabla vacía; después escriba en cada celda.

![Editor de guion: caracteres especiales](../img/callcenter/cc-guion-03-caracteres.png)

1. **Caracteres especiales.** Pulse uno para agregarlo al guion, por ejemplo **¿**, **¡** o **€**;
   la ventana se cierra sola.

## Paso 2. Cargar los clientes (opcional)

Abra Call Center › Llamadas Entrantes › Clientes. Aquí se carga la lista de clientes con un archivo
CSV, que puede hacer en una hoja de cálculo y guardar como «CSV delimitado por comas». Cada renglón
lleva el teléfono, la cédula o el RFC, el nombre y el apellido. Por ejemplo:

```text
"Teléfono","Cédula/RFC","Nombre","Apellido"
5550001003,1003,Sofía,Hernández
5550001004,MAHL800101AB1,Luis,Mendoza
```

El primer renglón, con los nombres de las columnas, es opcional.

![Clientes: cargar archivo](../img/callcenter/cc-clientes-01-cargar.png)

1. **Resultado.** Cuántos clientes se agregaron y cuántos se actualizaron. Si un cliente ya existe (la
   misma cédula o RFC), se actualizan su nombre, su apellido y su teléfono.
2. **Archivo.** Elija el archivo CSV.
3. **Subir.** Carga el archivo, después de preguntar si desea continuar.
4. **Formato del archivo.** El orden de las columnas.
5. **Descargar contactos.** Descarga en CSV todos los clientes cargados.

## Paso 3. Crear la campaña

Abra Call Center › Llamadas Entrantes › Campañas Entrantes.

![Campañas Entrantes: lista](../img/callcenter/cc-in-01-lista.png)

1. **Crear nueva campaña.** Abre el formulario de una campaña nueva.
2. **Activar o Desactivar.** Elija qué hacer con la campaña marcada…
3. **Cambiar estado.** …y pulse aquí para aplicarlo.
4. **Eliminar.** Borra la campaña marcada, después de preguntar si desea continuar.
5. **Selección de la campaña.** Marque aquí la campaña para cambiar su estado o eliminarla.
6. **Nombre de la campaña.** Pulse el nombre para editar la campaña.

La tabla es más ancha que la pantalla: desplácela hacia la derecha para ver el **Estado** y el enlace
**[Datos CSV]**, que descarga los datos de las llamadas de la campaña.

Pulse **Crear nueva campaña**. La imagen muestra la campaña ya creada, abierta para editar.

![Campañas Entrantes: campaña](../img/callcenter/cc-in-02-campana.png)

1. **Nombre.** Por ejemplo «Atención a clientes». Es obligatorio.
2. **Inicio.** Elija el primer día con el calendario.
3. **Fin.** Elija el último día. Después de esa fecha la campaña ya no recibe llamadas.
4. **Hora de inicio.** A partir de qué hora atiende cada día, por ejemplo 08:00.
5. **Hora de fin.** Hasta qué hora atiende cada día, por ejemplo 19:00.
6. **Formularios disponibles.** Los formularios activos. Marque uno…
7. **>>.** …y pulse aquí para pasarlo a la campaña; **<<** lo regresa.
8. **Formularios elegidos.** Los formularios que el agente llenará. Debe haber al menos uno.
9. **URL externa.** Opcional: una página que se abre en la Consola de Agente con cada llamada (vea
   **Administrar URLs externas**). Hay lugar para tres.
10. **Cola.** La cola reservada en el paso 1, por ejemplo **500 Ventas**.
11. **Guion.** Lo que el agente debe decir en esta campaña. Es obligatorio.
12. **Guardar** (en una campaña nueva) o **Aplicar cambios** (al editar). Guarda la campaña y regresa a
    la lista.
13. **Cancelar.** Regresa a la lista sin guardar.

## Cómo comprobar que funciona

- La cola aparece en Call Center › Llamadas Entrantes › Colas con el estado **Activa**.
- La campaña aparece en la lista de Campañas Entrantes con el estado **Activa**, su rango de fechas,
  su horario y su cola.
- Para recibir llamadas, el agente inicia sesión en la Consola de Agente.

## Si algo falla

Si al pulsar **Crear nueva campaña** aparece un aviso en lugar del formulario, falta una cola o un
formulario. El aviso dice qué falta y lleva a la pantalla donde se arregla:

![Campañas Entrantes: no hay colas reservadas](../img/callcenter/cc-in-00-sin-cola.png)

1. **Call Center › Llamadas Entrantes › Colas.** Reserve una cola (paso 1).
2. **PBX › Configuración PBX › Colas.** Cree una cola en la central, si no hay ninguna.

| Lo que pasa | Qué revisar |
|---|---|
| «Los siguientes campos contienen errores: Guion» | Escriba el guion. |
| «Los siguientes campos contienen errores: Nombre» | Escriba el nombre de la campaña. |
| «No hay formularios seleccionados» | Pase al menos un formulario a la lista de elegidos con **>>**. |
| **Seleccionar una cola** no ofrece ninguna cola | Todas las colas de la central ya están reservadas: cree otra en la central. |
| «Línea N - Cédula/RFC no válida» al cargar clientes | En ese renglón la cédula o el RFC lleva espacios o signos, o pasa de 15 caracteres. |
| «Línea N - Número telefónico no válido» | En ese renglón el teléfono lleva letras o signos: use solo dígitos. |
| «Línea N - Falta el nombre o está vacío» o «Falta el apellido» | Complete el nombre y el apellido de ese renglón. |

## Para el técnico

- Las colas reservadas están en la tabla `queue_call_entry` de `call_center`; las campañas en
  `campaign_entry` y sus formularios en `campaign_form_entry`; los clientes en `contact`.
- `A8001,0` en la cola de la central queda en Asterisk como el miembro `Agent/8001`
  (`asterisk -rx "queue show 500"`).

---

[← Anterior](06-formularios.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](08-llamadas-salientes.md)
