<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Prioridades de cola

**Para qué sirve.** Da preferencia a ciertas llamadas. Hay dos formas:

- **Prioridad de la llamada** (esta pantalla): dentro de una misma [cola](11-colas.md), las llamadas
  que pasan por aquí se atienden antes que las demás, aunque hayan llegado después. Por ejemplo, las
  de clientes preferentes.
- **Peso de la cola** (en la pantalla de la cola): cuando dos colas comparten agentes, la de más peso
  reparte primero sus llamadas. Por ejemplo, la cola de mayoristas antes que la de clientes.

**Antes de empezar.** Las colas creadas. En el ejemplo, «Clientes» 414 y «Mayoristas» 415, las dos
atendidas por la extensión 105.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Prioridades de Cola (la prioridad) y
Aplicaciones › Colas (el peso).

## Paso a paso: clientes preferentes primero

![Nueva prioridad de cola](../img/pasos/queueprio-01-preferentes.png)

1. **Descripción.** Escriba «Preferentes».
2. **Prioridad.** Elija un número mayor que 0, por ejemplo **5**. Cuanto más alto, antes se atiende.
3. **Destino.** Elija **Colas** y después la cola, en el ejemplo **Clientes <414>**. Pulse **Enviar**
   y **Aplicar Cambios**.

Después, en lugar de mandar las llamadas preferentes directo a la cola, mándelas a **Prioridades de
Cola › Preferentes**: desde la ruta entrante de la línea de clientes preferentes o, como en el
ejemplo, desde una opción de un IVR.

![Opción del IVR hacia la prioridad](../img/pasos/queueprio-02-ivr.png)

1. **Opción 1.** En el IVR «Salida de cola», la tecla `1` lleva a **Prioridades de Cola ›
   Preferentes**.

**Cómo comprobar que funciona.** Con la 105 desconectada, la 103 llamó al `414` y se quedó esperando.
Después la 101 llamó a la cola «Mayoristas» 415; a los 15 segundos oyó el menú «Salida de cola», marcó
`1` y pasó a la cola 414 con prioridad 5. Al conectar la 105, la primera llamada que contestó fue la
de la 101, aunque la 103 llevaba más tiempo esperando.

## Paso a paso: una cola antes que otra (peso)

![Peso de la cola](../img/pasos/cola-30-peso.png)

1. **Peso de Cola.** En «Mayoristas» 415 elija **5**; deje «Clientes» 414 en **0**. Pulse **Enviar**
   y **Aplicar Cambios**.

**Cómo comprobar que funciona.** Con la 105 desconectada, la 103 llamó a «Clientes» 414 y, cinco
segundos después, la 104 llamó a «Mayoristas» 415. Al conectar la 105, la primera llamada que contestó
fue la de la 415, la de más peso, aunque llegó después.

> **Importante.** El peso solo decide entre colas que comparten agentes. Si cada cola tiene sus
> propios agentes, cada una reparte sus llamadas sin esperar a la otra.

## Las opciones de la pantalla

![Prioridades de cola, parte 1](../img/pbx/queueprio-01.png)

1. **Descripción.** Un nombre para esta prioridad, por ejemplo «Preferentes».
2. **Prioridad.** El nivel de preferencia que tendrá la llamada al entrar a la cola. Cuanto más alto,
   antes se atiende.
3. **Destino.** La cola (u otro destino) al que se envía la llamada con esa prioridad.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| La llamada preferente no pasa adelante | Que llegue a la cola **a través** de la prioridad (ruta entrante o IVR con destino **Prioridades de Cola**), no directo a la cola. |
| La cola de más peso no se atiende primero | Que las dos colas tengan el mismo agente y que el peso se haya guardado con **Aplicar Cambios**. |

---

[← Anterior](11b-colas-espera-y-anuncios.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](13-directorio.md)
