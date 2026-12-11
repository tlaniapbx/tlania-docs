<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Logs de Asterisk

**Para qué sirve.** Leer el registro de lo que hizo la central (Asterisk es el programa que maneja las
llamadas) sin entrar a una consola. Es una pantalla para quien da soporte: si una llamada falló, el
técnico puede pedirle que revise o copie las líneas de ese día.

**Dónde está.** Reportes › Logs de Asterisk.

![Registro de Asterisk](../../manual/img/ui/reportes/04-logs-de-asterisk.png)

1. **Filtro por fecha y texto.** Se abre con **Mostrar Filtro** o con la flechita de al lado. Ahí elige el día del
   registro (la lista ofrece los días disponibles) y puede escribir un texto a buscar.
2. **Filtro en uso.** Indica qué fecha está viendo.
3. **Líneas del registro de Asterisk.** Cada línea trae fecha, nivel (por ejemplo **VERBOSE** para
   información o **WARNING** para avisos) y el mensaje. Normalmente solo se leen.

> **Consejo.** Al buscar un texto (por ejemplo, el número de una extensión) quedan solo las líneas
> que lo contienen, y arriba se lee «Filtro aplicado: Cadena de búsqueda = …».

## Cómo comprobar que funciona

Elija el día de hoy: deben verse líneas recientes, con la hora de las últimas llamadas.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| El panel de filtro no abre | Pulse **Mostrar Filtro** o la flechita de al lado. |
| No hay líneas de ese día | Elija otro día de la lista. |

---

[← Anterior](01-uso-de-canales.md) · [Inicio](../README.md) · [Reportes](00-reportes.md) · [Siguiente →](03-reporte-grafico.md)
