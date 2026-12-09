<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Despertador de hotel

**Para qué sirve.** Programa una llamada a una hora fija que suena en una extensión, como despertador o
recordatorio. Ejemplo: recepción pide que el teléfono de la sala de juntas suene a las 7:30 para abrir
la oficina.

**Antes de empezar.** La fecha, la hora y la zona horaria de la central deben ser correctas; si no, la
llamada no llega a tiempo. Se revisan en **Sistema › Preferencias › Fecha/Hora**. La propia pantalla
muestra la zona horaria y la hora que la central tiene en ese momento.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Despertador de hotel. También se usa desde
cualquier teléfono con el código `*68` (vea [Códigos de función](01-codigos-de-funcion.md)).

## Paso a paso: programar una llamada desde la web

1. Abra **Despertador de hotel** y pulse **Añadir**.
2. En **Destino**, escriba la extensión que debe sonar.
3. En **Fecha/Hora**, elija el día y la hora.
4. Pulse **Enviar**. La llamada queda programada; no hace falta **Aplicar Cambios**.

![Despertador de hotel: formulario para añadir una llamada](../../manual/img/ui/pbx-a-l/43-hotelwakeup.png)

Si falta algún dato o la hora ya pasó, la pantalla avisa «Cannot schedule the call, either due to
insufficient data or the scheduled time was in the past» (no se puede programar la llamada por datos
insuficientes o porque la hora ya pasó). Para cancelar una llamada, ábrala desde la lista de la derecha y
elimínela.

## Paso a paso: programarla desde el teléfono

1. Marque `*68`.
2. Si la extensión ya tiene una llamada programada, la central ofrece `1` para programar otra o `2` para
   cancelarla.
3. Escriba la hora con cuatro dígitos, por ejemplo `0730`. Si la hora es menor que `1300`, la central
   pregunta `1` para a. m. o `2` para p. m.

## Cómo comprobar que funciona

Programe una llamada para dentro de dos minutos a una extensión que tenga un teléfono conectado: debe
sonar a esa hora. Si no contesta, la central vuelve a intentar.

## Para el técnico

Valores de fábrica: suena 60 segundos, reintenta 3 veces y espera 60 segundos entre intentos. Cada
extensión solo programa despertadores para sí misma; el «modo operador», que permite programarlos para
otro número, viene activado solo para las extensiones `00` y `01`. Para que nadie use la función,
ponga el código **Despertador de hotel** en **Inactivo** en [Códigos de función](01-codigos-de-funcion.md).
Los valores de intentos y los números de operador se cambian en **Configuración del módulo**, en la lista de la derecha de la pantalla.

---

[← Anterior](15-funciones-dinamicas.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](17-agenda-telefonica-de-asterisk.md)
