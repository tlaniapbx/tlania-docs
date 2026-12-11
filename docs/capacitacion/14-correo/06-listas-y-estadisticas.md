<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Listas de correo y estadísticas

## Listas de correo

**Dónde está.** Correo Electrónico › Listas de Correo.

Las listas (una dirección que reparte el correo a varias personas) **no están disponibles** en esta
versión. La página solo muestra un aviso.

![Listas de correo](../../manual/img/ui/correo/10-listas-de-correo.png)

1. **Aviso.** Dice que la función no está disponible.

## Estadísticas

**Dónde está.** Correo Electrónico › Estadísticas.

![Estadísticas del correo](../../manual/img/ui/correo/11-estadisticas.png)

1. **Por día.** Cuántos correos llegaron cada día.
2. **Por mes.** Cuántos llegaron cada mes.

La página tiene además una tercera gráfica, **Correo entrante por Hora**, con cuántos correos llegaron
cada hora.

> **Nota.** Las gráficas necesitan historial. Mientras no lo hay, las de día y mes explican cuándo
> aparecerán los datos: la de día se actualiza cada 6 horas y necesita dos actualizaciones (unas 13
> horas); la de mes, los días 1 y 16 de cada mes. La de hora no muestra aviso: se dibuja vacía hasta
> que la central reciba correo por SMTP (de otros servidores o de sus propias cuentas); sin correo
> entrante sigue vacía aunque pasen horas. En la 0.1.0-beta.1 su eje marca el día en inglés (por
> ejemplo, «Fri»).

---

[← Anterior](05-smtp-remoto.md) · [Inicio](../README.md) · [Correo electrónico](00-correo.md) · [Siguiente →](../15-agenda/00-agenda.md)
