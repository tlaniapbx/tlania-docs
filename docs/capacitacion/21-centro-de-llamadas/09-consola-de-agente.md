<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Consola de Agente

**Para qué sirve.** Es la pantalla del agente: con ella inicia sesión, recibe las llamadas de la
cola, ve los datos del cliente y el guion, llena el formulario, toma pausas y transfiere llamadas.
Por ejemplo, el agente **8001, «Ventas turno mañana»**, atiende desde la extensión **103** las
llamadas de la campaña **Atención a clientes**.

**Antes de empezar.**

- El agente debe existir (vea [Agentes](03-agentes.md)) y estar en la cola como agente fijo (vea
  [Llamadas entrantes](07-llamadas-entrantes.md)).
- La campaña debe estar **Activa** y dentro de su horario; fuera del horario, la llamada llega al
  agente pero sin campaña, guion ni formulario.
- El agente necesita un teléfono en su extensión.

**Dónde está.** Call Center › Consola de Agente.

## Paso 1. Iniciar sesión

![Consola de Agente: iniciar sesión](../img/callcenter/cc-cons-01-entrar.png)

1. **Número de agente.** Elija su agente, por ejemplo **Agent/8001 - Ventas turno mañana**.
2. **Extensión.** La extensión del teléfono que usará, por ejemplo **PJSIP/103**.
3. **Contraseña.** La contraseña del agente.
4. **Inicio de sesión de callback.** Déjela sin marcar para un agente como el 8001 (vea el paso 5).
5. **Ingresar.** Inicia la sesión.

Al pulsar **Ingresar**, **la central llama a su extensión**. Conteste el teléfono y **no cuelgue**:
mientras espera llamadas oye música. Si la contraseña no es correcta, aparece «Contraseña de agente
incorrecta».

![Consola de Agente: esperando llamada](../img/callcenter/cc-cons-02-libre.png)

1. **Estado.** «No hay llamada activa» mientras espera, con el tiempo en ese estado.
2. **Turno.** Con **Desde**, **Hasta** y **Aplicar** elige las horas del turno; los tres contadores
   suman, en ese horario, el tiempo en sesión (verde), en pausa (rojo) y en espera (amarillo). Pase
   el ratón sobre cada uno para ver su nombre.
3. **Iniciar pausa.** Vea el paso 3.
4. **Terminar sesión.** Cierra la sesión del agente: deja de recibir llamadas y vuelve la pantalla
   de inicio.

## Paso 2. Atender una llamada

Cuando entra una llamada de la cola, su teléfono la conecta sola y la consola muestra sus datos.

![Consola de Agente: llamada](../img/callcenter/cc-cons-04-llamada.png)

1. **Estado.** «Conectado a la llamada», con la duración.
2. **Información.** La campaña, el número que llama y el **Contacto**: si el número está en la lista
   de clientes (vea [Llamadas entrantes](07-llamadas-entrantes.md)), aparecen su nombre, apellido y
   cédula o RFC. Si el número coincide con un solo cliente, la central lo enlaza sola y
   **Confirmar contacto** queda gris.
3. **Guion.** Lo que el agente debe decir, escrito en la cola.
4. **Formulario.** Las preguntas del formulario de la campaña. La fecha se escribe como
   `2026-12-20` o con el calendario.
5. **Colgar.** Termina la llamada.
6. **Poner en espera.** El cliente oye música; el botón cambia a **Quitar espera** para regresar.
7. **Transferir.** Vea el paso 4.
8. **Guardar datos.** Guarda las respuestas del formulario; aparece «Los datos del formulario se
   guardaron correctamente».

**Agendar llamada** solo se usa en las llamadas de campañas salientes (vea el paso 6).

## Paso 3. Tomar una pausa

Pulse **Iniciar pausa**.

![Consola de Agente: pausa](../img/callcenter/cc-cons-03-pausa.png)

1. **Tipo de pausa.** Elija la pausa, por ejemplo **Comida** (vea [Pausas](05-pausas.md)).
2. **Iniciar pausa.** Mientras dura la pausa no le llegan llamadas y el botón dice **Terminar
   pausa**; púlselo para volver a recibir llamadas.

## Paso 4. Transferir una llamada

Durante una llamada, pulse **Transferir**.

![Consola de Agente: transferir](../img/callcenter/cc-cons-05-transferir.png)

1. **Transferencia a ciegas.** Pasa la llamada a otra extensión sin hablar antes con ella.
2. **Transferencia asistida.** Primero habla usted con la otra extensión y después le pasa la llamada
   (vea abajo).
3. **Transferir a agente.** Cambia la casilla por la lista de agentes.
4. **Extensión.** El número de la extensión, por ejemplo **104**. Solo acepta números de extensión.
5. **Transferir.** Con **Transferencia a ciegas**, pasa la llamada y la consola queda libre para la
   siguiente.

**Transferencia asistida.** Al pulsar **Transferir**, el cliente oye música y la central marca a la
extensión. Mientras suena, **Colgar** cambia a **Cancelar transferencia**:

![Consola de Agente: transferencia asistida sonando](../img/callcenter/cc-cons-06-cancelar.png)

1. **Estado.** Usted sigue «Conectado a la llamada»; **Poner en espera** y **Transferir** quedan grises.
2. **Cancelar transferencia.** Deja de marcar y lo regresa con el cliente; el botón vuelve a decir
   **Colgar**.

Cuando la otra persona contesta, hable con ella; el botón cambia a **Completar transferencia**:

![Consola de Agente: transferencia asistida contestada](../img/callcenter/cc-cons-07-completar.png)

1. **Estado.** La llamada con el cliente sigue en espera.
2. **Completar transferencia.** Une al cliente con la otra extensión; la consola queda libre para
   la siguiente llamada.

## Paso 5. Iniciar sesión como extensión callback

Una extensión callback (vea [Extensiones Callback](04-extensiones-callback.md)) atiende con su
propio teléfono: la central no la llama al iniciar sesión, sino que la agrega a la cola y le pasa
las llamadas como a cualquier extensión.

Antes, en la cola del Call Center, escriba la extensión en **Miembros Dinámicos** con la letra **P**
delante (PJSIP). Vaya a PBX › Configuración PBX › Colas y abra la cola, por ejemplo **500: Ventas**:

![Cola del Call Center: miembro dinámico](../img/callcenter/cc-cons-08-cola.png)

1. **Miembros Dinámicos.** Escriba `P103,0`: la letra **P**, la extensión y, después de la coma, la
   penalidad. Pulse **Enviar** y **Aplicar Cambios**. Sin la **P**, la 103 solo entra a la cola con
   `*45` desde el teléfono, no desde la consola (vea
   [Colas: reparto y agentes](../07-llamadas-entrantes/11a-colas-reparto-y-agentes.md)). Luego, en
   Call Center › Configuración, pulse **Detener** e **Iniciar** para que el marcador lea el cambio.

Después, en la Consola de Agente:

![Consola de Agente: inicio de sesión de callback](../img/callcenter/cc-cons-09-callback.png)

1. **Inicio de sesión de callback.** Márquela: el formulario cambia a los datos de la extensión.
2. **Extensión de callback.** Elija la extensión, por ejemplo **PJSIP/103 - Ventas**.
3. **Contraseña.** La contraseña de la extensión callback.
4. **Ingresar.** La consola se abre y la extensión entra a la cola. Al pulsar **Terminar
   sesión**, sale de la cola.

Una extensión no puede usarse a la vez como extensión de un agente (paso 1) y como extensión
callback: aparece «La extensión ya está siendo usada por otro agente».

## Paso 6. Agendar una llamada

Durante una llamada de una campaña saliente, el agente puede pedir que se vuelva a llamar al
cliente, por ejemplo porque le pidió que le marquen mañana entre 10:00 y 13:00. Pulse
**Agendar llamada**:

![Consola de Agente: agendar llamada](../img/callcenter/cc-cons-10-agendar.png)

1. **Número de teléfono.** Ya trae el número del cliente; cámbielo si el cliente dio otro.
2. **Nombres.** El nombre del cliente.
3. **Llamar al final de la campaña.** El número se agrega de nuevo a la lista y el marcador lo
   vuelve a llamar cuando le toque, con cualquier agente.
4. **Agendar por fecha.** Muestra las fechas y horas de abajo.
5. **Fecha de inicio** y **Fecha de fin.** Los días en que se puede llamar, por ejemplo
   `2026-12-18`. No pueden ser anteriores a hoy.
6. **Hora de inicio** y **Hora de fin.** El horario de esos días, por ejemplo de 10:00 a 13:00.
7. **Agendar con el mismo agente.** Márquelo para que la llamada le llegue al mismo agente.
8. **Agendar.** Guarda el agendamiento; **Cerrar** lo cancela.

El marcador hace la llamada agendada dentro de ese horario, como cualquier otro número de la
campaña.

## Cómo comprobar que funciona

- Después de **Ingresar**, su teléfono suena; al contestar, la consola dice «No hay llamada activa».
- Una llamada a la cola aparece en la consola con la campaña, el guion y el formulario.
- Con **Iniciar pausa**, el botón cambia a **Terminar pausa**.
- Después de **Agendar**, el marcador vuelve a llamar al número en el horario elegido y la llamada
  aparece en Reportes › **Detalle de Llamadas** (vea [Reportes](10-reportes.md)).

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «Contraseña de agente incorrecta» | Escriba la contraseña del agente, no la de la extensión. |
| Al pulsar **Ingresar** no pasa nada y el teléfono no suena | Revise que la extensión esté registrada (que el teléfono esté conectado). |
| Llega la llamada pero sin campaña, guion ni formulario | La campaña está inactiva o fuera de su horario. |
| «Error al guardar los datos del formulario … Date format not acceptable» | Escriba la fecha como `aaaa-mm-dd`, por ejemplo `2026-12-20`, o use el calendario. |
| «La extensión a transferir es incorrecta o falta» | Escriba solo el número de la extensión. |
| «La extensión no es miembro dinámico de ninguna cola» | En la cola, escriba la extensión en **Miembros Dinámicos** con la **P** delante, por ejemplo `P103,0`, y detenga e inicie el marcador (paso 5). |
| «La extensión ya está siendo usada por otro agente» | Esa extensión tiene abierta otra sesión; ciérrela con **Terminar sesión**. |
| No llegan llamadas | Revise que el botón diga **Iniciar pausa** (no está en pausa) y que el agente esté en la cola. |

## Para el técnico

- Al iniciar sesión, la central llama a la extensión y el canal queda en `AgentLogin`
  (`asterisk -rx "agent show online"`); la pausa aparece como `paused:Comida` en
  `asterisk -rx "queue show 500"`.
- Las llamadas atendidas quedan en `call_entry` de `call_center` (con `id_contact` si se enlazó un
  cliente) y las respuestas del formulario en `form_data_recolected_entry`.
- La consola se conecta al marcador con el usuario ECCP `agentconsole`, que se crea solo al iniciar
  sesión.
- Los miembros dinámicos de cada cola se guardan en la base de Asterisk
  (`asterisk -rx "database show QPENALTY"`); el Call Center solo reconoce las claves con prefijo
  (`P103` para PJSIP, `S103` para SIP, `X103` para IAX2). Tras cambiar la lista, pulse **Detener** e
  **Iniciar** en Call Center › Configuración para que el marcador la lea.
- Una llamada agendada es una fila nueva en `calls` de la misma campaña; con **Agendar por fecha**
  lleva `date_init`, `date_end`, `time_init` y `time_end`, y con el mismo agente, `agent` (por
  ejemplo `Agent/8001`).
- En la transferencia asistida, el teléfono del agente pasa al contexto `atxfer-consult` y el cliente
  a `atxfer-hold` (música); se ven con `asterisk -rx "core show channels"`.

---

[← Anterior](08-llamadas-salientes.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](10-reportes.md)
