<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Llamadas perdidas

**Para qué sirve.** Ver las llamadas que nadie contestó, para devolverlas.

**Dónde está.** Reportes › Llamadas Perdidas.

![Llamadas perdidas](../../manual/img/ui/reportes/07-llamadas-perdidas.png)

1. **Fecha de inicio.** Desde qué día.
2. **Fecha de fin.** Hasta qué día.
3. **Campo del filtro.** Por qué dato buscar (origen o destino).
4. **Valor.** El número o la extensión.
5. **Mostrar.** Muestra la lista de llamadas perdidas.

La tabla muestra la fecha, el origen, el destino, el tiempo desde la última llamada, el número de
intentos y el estado. Un usuario sin permiso de administrador solo ve las llamadas de su propia
extensión; si su usuario no tiene extensión, la página dice «No hay extensión para llamadas perdidas.
Contacte a su administrador.».

> **Importante.** De fábrica, un usuario del grupo **Extensión** no ve el menú **Reportes**: ni esta
> página ni el reporte de llamadas. Si quiere que el personal consulte sus llamadas perdidas, el
> administrador debe darle permiso a ese grupo en
> [Permisos de grupo](../12-sistema/06-usuarios-y-grupos.md).

> **Nota.** Con muchas llamadas en el rango (un mes en una central con cientos de miles de registros)
> el reporte ya no termina en «Gateway Timeout»: en una prueba de laboratorio con 752 mil llamadas la
> consulta tardó 1,4 segundos. Si aun así tarda, consulte rangos más cortos.

---

[← Anterior](04-reporte-de-llamadas-cdr.md) · [Inicio](../README.md) · [Uso diario](00-uso-diario.md) · [Siguiente →](06-mi-extension.md)
