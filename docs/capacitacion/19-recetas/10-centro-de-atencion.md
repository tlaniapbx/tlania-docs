<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Centro de atención: atender a los clientes y llamarlos con una campaña

**Qué logra.** El agente **8001, «Ventas turno mañana»**, contesta las llamadas de los clientes con
la campaña **Atención a clientes** (cola 500 Ventas). Cuando la central marca la lista de la campaña
**Cobranza diciembre** (cola 501 Cobranza), le pasa al mismo agente cada llamada que contestan. El
supervisor lo sigue todo en vivo y en los reportes.

**Antes de empezar.**

- La extensión 103 (Ventas), con un teléfono conectado: es el teléfono del agente (vea
  [Conectar un teléfono o softphone](08-conectar-un-telefono.md)).
- Una troncal para marcar a la calle (vea [Llamar a celulares y números fijos](04-llamar-a-celulares.md)).
- La lista de clientes a llamar, en un archivo CSV.

## Pasos

1. Revise que el marcador esté en marcha. Vea [Configuración del Call Center](../21-centro-de-llamadas/01-configuracion.md).
2. Dé de alta al agente 8001. Vea [Agentes](../21-centro-de-llamadas/03-agentes.md).
3. Cree las colas 500 Ventas y 501 Cobranza con el agente como agente fijo: `A8001,0`. Vea
   [Colas](../07-llamadas-entrantes/11-colas.md) y el «Antes de empezar» de
   [Llamadas entrantes](../21-centro-de-llamadas/07-llamadas-entrantes.md).
4. Cree la pausa «Comida». Vea [Pausas](../21-centro-de-llamadas/05-pausas.md).
5. Cree el formulario que llenará el agente. Vea [Formularios](../21-centro-de-llamadas/06-formularios.md).
6. Reserve la cola 500 y cree la campaña entrante **Atención a clientes**. Vea
   [Llamadas entrantes](../21-centro-de-llamadas/07-llamadas-entrantes.md).
7. Cree la campaña saliente **Cobranza diciembre** en la cola 501, cargue los números y actívela.
   Vea [Llamadas salientes](../21-centro-de-llamadas/08-llamadas-salientes.md).
8. El agente inicia sesión en la consola con la extensión 103 y atiende las llamadas. Vea
   [Consola de Agente](../21-centro-de-llamadas/09-consola-de-agente.md).
9. El supervisor abre **Monitoreo de Agentes** y, al final del día, **Detalle de Llamadas**. Vea
   [Monitoreo en vivo](../21-centro-de-llamadas/11-monitoreo.md) y
   [Reportes del Call Center](../21-centro-de-llamadas/10-reportes.md).

Use una cola distinta para cada campaña: una cola reservada para llamadas entrantes no se puede usar
en una campaña saliente.

## Cómo se ve al terminar

![Consola de Agente con una llamada](../img/callcenter/cc-cons-04-llamada.png)

1. **Estado.** **Conectado a la llamada**, con el tiempo que lleva la llamada.
2. **Información.** La campaña (**Atención a clientes** o **Cobranza diciembre**), el número y los
   datos del cliente.
3. **Guion.** El texto que el agente lee al cliente.
4. **Formulario.** Las preguntas que llena durante la llamada.
5. **Colgar.** Termina la llamada.
6. **Poner en espera.** El cliente oye música mientras el agente consulta algo.
7. **Transferir.** Pasa la llamada a otra extensión.
8. **Guardar datos.** Guarda lo que el agente escribió en el formulario.

## Cómo comprobar que funciona

1. Con el agente en la consola, llame a la cola 500 desde otra extensión y conteste: en
   **Información** aparece **Atención a clientes** con los datos de quien llama.
2. Dentro del horario de **Cobranza diciembre**, la central marca el primer número de la lista y,
   cuando contestan, la consola muestra **Cobranza diciembre** con el número y el nombre del
   cliente.
3. En Call Center › Reportes › **Detalle de Llamadas** están las dos llamadas del agente 8001: una
   **Entrante** en la cola 500 y una **Saliente** en la cola 501, las dos **Exitosa**.

Si una llamada llega sin campaña, guion ni formulario, revise el horario de la campaña: fuera de él,
la llamada entra a la cola, pero sin campaña.

---

[← Anterior](09-respaldar-y-restaurar.md) · [Inicio](../README.md) · [Recetas](00-recetas.md) · [Siguiente →](../20-si-algo-falla/00-si-algo-falla.md)
