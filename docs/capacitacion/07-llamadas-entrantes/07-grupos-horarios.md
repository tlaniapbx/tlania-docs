<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Grupos horarios

**Para qué sirve.** Un grupo horario describe un horario: «lunes a viernes de 9:00 a 18:00», o «25 de
diciembre». Por sí solo no hace nada; lo usa la condición horaria para decidir a dónde va la llamada.

> **¿Qué es un grupo horario?** Es la respuesta a la pregunta «¿cuándo estamos abiertos?». Puede
> tener varias filas, por ejemplo una para lunes a viernes y otra para el sábado por la mañana.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Grupos horarios.

## Paso a paso: horario de lunes a viernes de 9 a 18

Entre a **PBX › Configuración PBX › Aplicaciones › Grupos horarios** y pulse **Añadir**.

### Paso 1. Escriba el horario

En **Descripción** escriba «Horario de oficina». Después llene la parte **Nueva hora**:

![Horas y días del grupo horario](../img/pasos/horario-01-nombre-y-horas.png)

1. **Hora de inicio.** Elija `09` y `00`.
2. **Hora de fin.** Elija `18` y `00`.
3. **Día de la semana de inicio.** Elija **Lunes**.
4. **Día de la semana de fin.** Elija **Viernes**.

Deje con «-» los días del mes y los meses: así el horario vale todo el año.

### Paso 2. Enviar y aplicar

Pulse **Enviar** y después **Aplicar Cambios**.

> **Importante.** En la 0.1.0-beta.1 la barra con **Enviar**, **Restaurar** y **Volver** puede quedar
> bajo el borde inferior de la pantalla. Baje con la barra de desplazamiento hasta verla completa. La
> corrección ya está hecha y llega con la versión siguiente.

![Grupo horario creado](../img/pasos/horario-04-aplicado.png)

1. **Horario de oficina.** El grupo ya está en la lista. Al abrirlo verá el resumen
   `09:00-18:00|mon-fri|*|*`: de 9 a 18, de lunes a viernes, cualquier día del mes y cualquier mes.

> **Ojo con la hora.** La central compara contra su propio reloj, que se ve arriba como **Hora del
> servidor**. Si esa hora no es la de su oficina, corrija la zona horaria antes de seguir.

## Paso a paso: días festivos

Para cerrar en días festivos aunque caigan entre semana, cree un segundo grupo horario solo con esos
días. Pulse **Añadir** otra vez:

![Grupo horario de días festivos](../img/pasos/horario-05-festivos.png)

1. **Descripción.** Escriba «Días festivos».
2. **Nombre.** Escriba el nombre del festivo, por ejemplo «Navidad».
3. **Día del mes de inicio.** Elija `25`.
4. **Día del mes de fin.** Elija `25`.
5. **Mes de inicio.** Elija **Diciembre**.
6. **Mes de fin.** Elija **Diciembre**.

Deje las horas y los días de la semana con «-»: así el grupo vale el día completo. Pulse **Enviar** y
**Aplicar Cambios**. Para añadir otro festivo, abra el grupo y llene otra vez **Nueva hora**: cada
festivo es una fila. Después use el grupo en una
[condición horaria de días festivos](08-condiciones-horarias.md#paso-a-paso-días-festivos).

## Las opciones de la pantalla

![Grupos horarios, parte 1](../img/pbx/timegroups-01.png)

1. **Descripción.** El nombre del grupo horario, el que verá después en la condición horaria.
2. **Nombre.** Sección **Nueva hora**: un nombre opcional para esta fila de horario, por ejemplo
   «Semana».
3. **Hora de inicio.** Hora y minuto en que empieza el horario.
4. **Hora de fin.** Hora y minuto en que termina el horario.
5. **Día de la semana de inicio.** Primer día de la semana del horario, por ejemplo lunes.
6. **Día de la semana de fin.** Último día de la semana del horario, por ejemplo viernes.
7. **Día del mes de inicio.** Primer día del mes, si el horario es para fechas concretas (por ejemplo
   un feriado). Con «-» vale cualquier día.
8. **Día del mes de fin.** Último día del mes de esas fechas. Con «-» vale cualquier día.
9. **Mes de inicio.** Primer mes del horario. Con «-» vale cualquier mes.
10. **Mes de fin.** Último mes del horario. Con «-» vale cualquier mes.

> **Consejo.** Para los feriados, cree otro grupo horario (por ejemplo «Feriados» con día y mes) y una
> condición horaria propia que se revise antes que la del horario de oficina.

---

[← Anterior](06-musica-en-espera.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](08-condiciones-horarias.md)
