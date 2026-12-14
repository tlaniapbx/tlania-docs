<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Colas: espera, anuncios y grabación

**Para qué sirve.** Esta página explica qué vive el cliente mientras espera en una [cola](11-colas.md):
cuánto tiempo puede esperar, qué oye, cuándo sale de la fila y a dónde va, y cómo grabar las
conversaciones. Ejemplo: si en cinco minutos nadie contesta, el cliente deja un mensaje; si no hay
nadie en la oficina, ni siquiera entra a la fila.

**Antes de empezar.** Una cola creada (ver [Colas](11-colas.md)) y las grabaciones que se van a oír,
subidas en [Grabaciones del sistema](05-grabaciones-del-sistema.md). En el ejemplo se usan
«cola-espere» (para el cliente) y «aviso-agente» (para el agente), y el anuncio «Cola sin agentes»
de [Anuncios](04-anuncios.md) como destino en caso de fallo.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Colas, eligiendo la cola en la lista de la
derecha.

## Paso a paso: cuánto puede esperar el cliente

En la cola de ejemplo «Espera» 413 (agente fijo 105, destino en caso de fallo: anuncio «Cola sin
agentes»).

![Tiempo máximo de espera y su modo](../img/pasos/cola-20-tiempo-maximo.png)

1. **Tiempo máximo de espera.** Cuánto espera el cliente antes de salir al **Destino en caso de
   fallo**. En el ejemplo, 10 segundos para probarlo; en la oficina, unos minutos.
2. **Modo de Tiempo máximo.** **Estricto** saca al cliente justo al cumplirse el tiempo;
   **Tolerante** espera a que termine de sonar el teléfono del agente.

**Cómo comprobar que funciona.** Con la 105 sonando sin contestar (Tiempo de espera de agente:
15 segundos), la 101 llamó al `413`:

| Modo | Lo que pasa |
|---|---|
| **Estricto** | A los 10 segundos la 101 salió de la fila y oyó el anuncio «Cola sin agentes». |
| **Tolerante** | La 101 salió a los 15 segundos, cuando la 105 dejó de sonar, y oyó el mismo anuncio. |

![Llamantes máximos](../img/pasos/cola-21-llamantes-maximos.png)

1. **Llamantes máximos.** Cuántos clientes pueden esperar a la vez. Con 1, el segundo cliente no
   entra a la fila y va directo al destino en caso de fallo.

## Paso a paso: si no hay nadie para atender

En la cola «Turno» 412 (solo agentes dinámicos, que entran y salen).

![Entrar y salir si la cola está vacía](../img/pasos/cola-22-cola-vacia.png)

1. **Entrar si la cola está vacía.** Si se acepta al cliente en la fila cuando no hay agentes que
   puedan atender.
2. **Salir si la cola está vacía.** Si se saca de la fila al cliente que ya espera cuando ya no queda
   nadie que pueda atender.

## Paso a paso: cuánto suena cada agente

![Tiempo de espera de agente y Reintentar](../img/pasos/cola-23-agente-reintento.png)

1. **Tiempo de espera de agente.** Segundos que suena el teléfono del agente antes de darse por no
   contestado.
2. **Reintentar.** Segundos de pausa antes de volver a llamar. **No reintentar** manda al cliente al
   destino en caso de fallo en cuanto el agente no contesta.

**Cómo comprobar que funciona.** En «Espera» 413, con **Tiempo de espera de agente** en 5 segundos,
**Reintentar** en 5 segundos y la 105 sin contestar, la 105 sonó a los 0, 10 y 20 segundos de la
llamada: 5 segundos sonando y 5 de pausa. Con **No reintentar**, la 105 sonó 5 segundos y la 101 pasó
enseguida al anuncio «Cola sin agentes», sin esperar al tiempo máximo.

## Paso a paso: lo que oye el cliente

En la cola «Soporte» 400.

![Música y anuncio de entrada](../img/pasos/cola-24-entrada-y-musica.png)

1. **Clase de música en espera.** **Por defecto** es la música del sistema; **Ninguna**, silencio. A
   la derecha, qué oye el cliente: **Sólo música**, **Timbrado de Agente** (la música se detiene
   mientras suena un agente) o **Sólo Timbrado** (oye timbre en lugar de música).
2. **Anuncio de entrada.** La grabación que oye el cliente al entrar, por ejemplo «cola-espere». A la
   derecha, cuándo se reproduce: **Siempre**, **Cuando no hay agentes libres** o **Cuando no hay
   agentes listos**.

![Anuncios de posición](../img/pasos/cola-26-posicion.png)

1. **Frecuencia.** Cada cuántos segundos se le dice al cliente su lugar y el tiempo estimado.
2. **Anunciar posición.** **Sí** para decirle qué lugar ocupa en la fila.
3. **Anunciar tiempo de espera estimado.** **Sí**, **No** o **Sólo una vez**.

## Paso a paso: lo que oye el agente

![Anuncio de agente](../img/pasos/cola-25-anuncio-agente.png)

1. **Anuncio de agente.** La grabación que oye el agente antes de hablar con el cliente, por ejemplo
   «aviso-agente» («llamada de la cola de soporte»).
2. **Reportar Tiempo de Espera.** Con **Si**, la central le dice al agente cuánto esperó el cliente.

## Paso a paso: grabar las llamadas de la cola

![Grabación de llamadas](../img/pasos/cola-27-grabacion.png)

1. **Grabación de llamadas.** Elija el formato, por ejemplo **WAV**. **No** desactiva la grabación.
2. **Modo de Grabación.** **Luego de Atendido** graba solo la conversación; **Incluir Tiempo
   Esperando** graba también la espera.

**Cómo comprobar que funciona.** La 101 llamó al `400` y contestó la 104. La central guardó la
conversación en `/var/spool/asterisk/monitor/`, con un nombre como `q-400-101-…wav`, y la enlazó en
el registro de la llamada. En la grabación se oyen las dos personas.

> **Importante.** Grabar llamadas tiene reglas: avise a quien llama (por ejemplo, en el anuncio de
> entrada) que la llamada puede ser grabada.

## Paso a paso: un menú para salir de la fila

Mientras espera, el cliente puede oír cada cierto tiempo un [IVR](03-ivr-menu-de-voz.md) («si es
cliente preferente, marque 1»). En el ejemplo, la cola «Mayoristas» 415 ofrece el IVR «Salida de
cola», cuya opción 1 lleva a [Prioridades de cola](12-prioridades-de-cola.md).

![Menú de salida](../img/pasos/cola-28-menu-salida.png)

1. **Menú de salida IVR.** El IVR que se ofrece. Debe tener solo opciones de una tecla.
2. **Frecuencia de repetición.** Cada cuántos segundos se reproduce su grabación.

**Cómo comprobar que funciona.** La 101 llamó a la cola «Mayoristas» 415 con la 105 desconectada. A
los 15 segundos oyó la grabación del IVR «Salida de cola», marcó `1` y salió de la fila hacia
**Prioridades de Cola › Preferentes** (en el registro de la cola queda como «salió con tecla»). Lo
que pasa después está en [Prioridades de cola](12-prioridades-de-cola.md).

> **Importante.** Mientras el cliente espera, el menú solo acepta opciones de **una tecla**; las
> opciones de varias cifras del IVR no funcionan aquí.

![Prefijo del nombre](../img/pasos/cola-29-prefijo.png)

1. **Prefijo del nombre del CID.** Texto que se agrega delante del nombre de quien llama en el
   teléfono del agente, para que sepa de qué cola viene la llamada. En «Clientes» 414: `Clientes:`.

**Cómo comprobar que funciona.** La 101 (Recepción) llamó al `414` y contestó la 105. La central le
mandó a la 105, como nombre de quien llama, «Clientes:Recepción 205»; un teléfono de escritorio lo
muestra en la pantalla.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| Un cliente no entra a la fila y va directo al destino en caso de fallo | **Llamantes máximos**: con 1, solo espera un cliente a la vez. |
| El cliente pasa al destino en caso de fallo en cuanto un agente no contesta | **Reintentar**: con **No reintentar** no se vuelve a llamar a los agentes. |
| El cliente marca una opción del menú de salida y no sale de la fila | Mientras espera, el menú solo acepta opciones de **una tecla**. |
| El agente no sabe de qué cola viene la llamada | Escriba un **Prefijo del nombre del CID** en la cola. |

---

[← Anterior](11a-colas-reparto-y-agentes.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](12-prioridades-de-cola.md)
