<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Respaldar y restaurar la central

**Qué logra.** Guardar una copia de toda la configuración y regresar a ella si algo sale mal.

**Antes de empezar.** Un lugar fuera de la central para guardar la copia (su computadora o un disco externo).

## Pasos

1. Haga el respaldo y descárguelo. Vea [Respaldar y restaurar](../12-sistema/03-respaldar-y-restaurar.md).
2. Para regresar, elija el respaldo y restáurelo. Vea [Respaldar y restaurar](../12-sistema/03-respaldar-y-restaurar.md).

> **Importante.** Esta receta sirve solo para respaldos hechos con Tlania. Una central Issabel 5 no se
> restaura aquí: se migra con una importación (`tlania-export` y `tlania-import`, vea la
> [migración desde Issabel](../../manual/07-migracion-desde-issabel.md)); Issabel 4 y Elastix no
> tienen soporte. En esta versión el respaldo no guarda las funciones y procedimientos propios de la
> base de datos (falla SIS-038); si su central los tiene, pida al técnico que los guarde aparte. El
> botón **Subir** puede verse cortado en el borde de la pantalla; sigue funcionando. Se corrige en una
> compilación posterior.

## Cómo se ve al terminar

![Restauración completada](../img/pasos/resp-06-restaurado.png)

1. **¡Proceso de restauración completado!** La configuración quedó como estaba el día del respaldo.

## Cómo comprobar que funciona

Después de restaurar, revise que lo que cambió desde el respaldo volvió a su estado anterior. En el laboratorio se borró una ruta saliente, se restauró y la ruta regresó.

---

[← Anterior](08-conectar-un-telefono.md) · [Inicio](../README.md) · [Recetas](00-recetas.md) · [Siguiente →](../20-si-algo-falla/00-si-algo-falla.md)
