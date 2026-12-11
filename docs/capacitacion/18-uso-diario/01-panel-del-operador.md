<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Panel del operador

**Para qué sirve.** Ver de un vistazo qué teléfonos están conectados. La recepcionista sabe a quién
puede pasar una llamada sin tener que marcar.

**Dónde está.** PBX › Panel del Operador.

![Panel del operador](../../manual/img/ui/pbx-menu/02-panel-del-operador.png)

1. **Título de la página.** Confirma que está en el Panel del Operador.
2. **Extensiones en línea.** Los teléfonos conectados a la central.
3. **Extensiones fuera de línea.** Los teléfonos apagados, desconectados o mal configurados.

## Qué se ve durante una llamada

El panel tarda unos segundos en cargar. Después muestra cada extensión con su estado, y debajo las
colas, las conferencias, los lugares de estacionamiento y las troncales.

![Panel durante una llamada](../img/pasos/panel-01-llamada.png)

1. **Extensiones en línea.** Cuántos teléfonos están conectados ahora.
2. **Extensiones fuera de línea.** Cuántos no responden (apagados o desconectados).
3. **Llamada activa.** En **Línea 1** se ve cuánto lleva la llamada y con quién habla. El ícono de
   audífonos verdes indica que la extensión está ocupada.

> **Cómo comprobar que funciona.** En la central de prueba, la 105 llamó a la 103 y la 103 contestó:
> el panel mostró a las dos ocupadas, con el tiempo de la llamada y el número del otro lado.

> **Nota.** En la 0.1.0-beta.1 los botones **Extensiones en línea** y **Extensiones fuera de línea**
> salen sin el número; cada extensión sí se ve en verde o en rojo según su estado, así que cuéntelas
> en la lista. Además, si abre el panel con una llamada ya en curso, la línea de quien llamó puede
> decir `s` en lugar del número marcado. La versión siguiente corrige las dos cosas.

> **Consejo.** Si una extensión aparece fuera de línea y el teléfono está encendido, revise el cable
> de red del teléfono o avise al técnico.

---

[← Anterior](00-uso-diario.md) · [Inicio](../README.md) · [Uso diario](00-uso-diario.md) · [Siguiente →](02-correo-de-voz.md)
