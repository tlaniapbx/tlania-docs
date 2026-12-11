<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Horario de oficina y mensaje de cerrado

**Qué logra.** De lunes a viernes de 9:00 a 18:00 las llamadas van al menú; fuera de ese horario, quien llama oye «nuestro horario es…» y puede dejar un mensaje.

**Antes de empezar.** El menú de la receta anterior y el aviso de cerrado grabado.

## Pasos

1. Cree el grupo horario «Horario de oficina». Vea [Grupos horarios](../07-llamadas-entrantes/07-grupos-horarios.md).
2. Cree el anuncio «Aviso cerrado», que termina en el buzón general. Vea [Anuncios](../07-llamadas-entrantes/04-anuncios.md).
3. Cree la condición horaria «Abierto o cerrado». Vea [Condiciones horarias](../07-llamadas-entrantes/08-condiciones-horarias.md).
4. En la ruta entrante, elija como destino la condición horaria. Vea [Rutas entrantes](../07-llamadas-entrantes/02-rutas-entrantes.md).
5. Opcional: un interruptor para cerrar antes por un imprevisto. Vea [Control de flujo día/noche](../07-llamadas-entrantes/09-control-de-flujo-de-llamadas-dia-noche.md).

> **Nota.** En la 0.1.0-beta.1, en **Grupos horarios** y **Control de flujo de llamadas** la barra con
> **Enviar**, **Restaurar** y **Volver** puede quedar bajo el borde de la pantalla; baje la página para
> verla. La corrección llega con la versión siguiente.

## Cómo se ve al terminar

![Horario de oficina](../img/pasos/horario-01-nombre-y-horas.png)

1. **Hora de inicio.** 9:00.
2. **Hora de fin.** 18:00.
3. **Día de la semana de inicio.** Lunes.
4. **Día de la semana de fin.** Viernes.

## Cómo comprobar que funciona

Llame fuera del horario: debe oír el aviso de cerrado. En el laboratorio, a las 23:45 la llamada fue al aviso y después al buzón 300.

---

[← Anterior](02-menu-de-bienvenida.md) · [Inicio](../README.md) · [Recetas](00-recetas.md) · [Siguiente →](04-llamar-a-celulares.md)
