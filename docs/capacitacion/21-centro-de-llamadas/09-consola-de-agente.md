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
4. **Inicio de sesión de callback.** Déjela sin marcar para un agente como el 8001.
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

**Agendar llamada** solo se usa en las llamadas de campañas salientes.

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
2. **Transferencia asistida.** Otra forma de transferir.
3. **Transferir a agente.** Cambia la casilla por la lista de agentes.
4. **Extensión.** El número de la extensión, por ejemplo **104**. Solo acepta números de extensión.
5. **Transferir.** Pasa la llamada; la consola queda libre para la siguiente.

## Cómo comprobar que funciona

- Después de **Ingresar**, su teléfono suena; al contestar, la consola dice «No hay llamada activa».
- Una llamada a la cola aparece en la consola con la campaña, el guion y el formulario.
- Con **Iniciar pausa**, el botón cambia a **Terminar pausa**.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «Contraseña de agente incorrecta» | Escriba la contraseña del agente, no la de la extensión. |
| Al pulsar **Ingresar** no pasa nada y el teléfono no suena | Revise que la extensión esté registrada (que el teléfono esté conectado). |
| Llega la llamada pero sin campaña, guion ni formulario | La campaña está inactiva o fuera de su horario. |
| «Error al guardar los datos del formulario … Date format not acceptable» | Escriba la fecha como `aaaa-mm-dd`, por ejemplo `2026-12-20`, o use el calendario. |
| «La extensión a transferir es incorrecta o falta» | Escriba solo el número de la extensión. |
| No llegan llamadas | Revise que el botón diga **Iniciar pausa** (no está en pausa) y que el agente esté en la cola. |

## Para el técnico

- Al iniciar sesión, la central llama a la extensión y el canal queda en `AgentLogin`
  (`asterisk -rx "agent show online"`); la pausa aparece como `paused:Comida` en
  `asterisk -rx "queue show 500"`.
- Las llamadas atendidas quedan en `call_entry` de `call_center` (con `id_contact` si se enlazó un
  cliente) y las respuestas del formulario en `form_data_recolected_entry`.
- La consola se conecta al marcador con el usuario ECCP `agentconsole`, que se crea solo al iniciar
  sesión.

---

[← Anterior](08-llamadas-salientes.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md)
