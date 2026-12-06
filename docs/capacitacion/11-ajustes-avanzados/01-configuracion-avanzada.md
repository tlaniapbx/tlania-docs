<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Configuración avanzada

**Para qué sirve.** Es la lista de ajustes internos de la central: cientos de valores que controlan el
funcionamiento del sistema (rutas de archivos, opciones del servidor web interno, avisos, etc.).
Solo para el técnico.

**Dónde está.** PBX › Configuración PBX › Configuración › Configuración avanzada.

## Las opciones de la pantalla

![Configuración avanzada, parte 1](../../manual/img/ui/pbx-a-l/36-advancedsettings.png)

1. **Configuración Avanzada de TlaniaPBX.** El título de la pantalla.
2. **Buscar.** Un cuadro para encontrar un ajuste por su nombre.
3. **Mostrar nombre amistoso.** Un ajuste con interruptor **Verdadero**/**Falso**; es el primero de
   la sección **Detalle de configuraciones avanzadas**.
4. **Mostrar configuraciones de sólo lectura.** Otro interruptor de la misma sección; hace visibles
   los ajustes de solo lectura (vea más abajo).

La página muestra:

- Arriba, un aviso **IMPORTANTE**: algunos ajustes pueden dejar el sistema inoperable y se recomienda
  respaldar la configuración antes de cambiar nada.
- Un cuadro **Buscar** para encontrar un ajuste por su nombre.
- Los ajustes agrupados por secciones (por ejemplo **Detalle de configuraciones avanzadas** y **Mini
  servidor HTTP de Asterisk**). Cada uno tiene su ayuda «?» y un valor: un interruptor
  **Verdadero**/**Falso** o un cuadro de texto.
- Un cambio se aplica pulsando el ícono que aparece a la derecha del valor. El botón **Refrescar
  Página** vuelve a cargar la lista.

Hay ajustes de «solo lectura» que no se ven ni se pueden cambiar salvo que el técnico active
**Mostrar configuraciones de sólo lectura** y **Anular configuraciones de sólo lectura**. Normalmente
se dejan en **Falso**.

## Paso a paso: cambiar los tonos del país

Los **tonos de progreso de llamada** son los que oye quien llama: el tono para marcar, el timbre y
el de ocupado. Tlania genera los de **México** (`mx`) de fábrica. Si la central está en otro país,
cámbielos así:

1. En el cuadro **Buscar** escriba `Tonos`.
2. En **Tonos de indicación de país**, elija el país en la lista, que muestra los nombres en
   español; por ejemplo, **México** (`mx`) o **Estados Unidos** (`us`).
3. Pulse el ícono de guardar que aparece a la derecha del valor.
4. Pulse **Aplicar Cambios** en la barra superior.

![Tonos de indicación de país, con la lista de países en español](../../manual/img/ui/pbx-a-l/39-advancedsettings-tonos-pais.png)

1. **Tonos de indicación de país.** La lista de países, con los nombres en español y en orden
   alfabético; el país elegido aparece resaltado (en la imagen, **México**).

> **Importante.** Si actualizó desde una versión anterior de Tlania, la central conserva el país
> que ya tenía (puede ser `us`). Revise este ajuste después de actualizar.

---

[← Anterior](00-ajustes-avanzados.md) · [Inicio](../README.md) · [El PBX: ajustes avanzados](00-ajustes-avanzados.md) · [Siguiente →](02-configuracion-pjsip.md)
