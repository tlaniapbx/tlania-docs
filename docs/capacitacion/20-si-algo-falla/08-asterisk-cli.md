<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Asterisk-Cli: la consola desde el navegador

**Para quién es.** Para el técnico. Esta pantalla ejecuta un comando de la consola de Asterisk (el
programa que maneja las llamadas dentro de la central) y muestra la respuesta, sin entrar por SSH.
Ejemplo: el técnico, desde la oficina, quiere ver qué teléfonos están conectados.

**Dónde está.** PBX › Herramientas › Asterisk-Cli.

> **Importante.** Algunos comandos cambian o detienen la central (por ejemplo, los que empiezan con
> `core stop`, `core restart` o `channel request hangup`): cortan llamadas al momento. Use aquí solo
> comandos de consulta, como los de [Para el técnico: comandos de diagnóstico](07-para-el-tecnico.md)
> (sin el `asterisk -rx` del principio).

## Paso a paso: ver los teléfonos de la central

Escriba el comando en **Comando**, por ejemplo `pjsip show endpoints`, y pulse **Ejecutar**.

![Asterisk-Cli con la lista de extensiones](../img/pasos/cli-01-comando.png)

1. **Comando.** El comando de Asterisk, tal como se escribe en la consola.
2. **Resultado.** La respuesta de Asterisk. Aquí aparece cada extensión (`101`…`105`) y la troncal,
   con su estado: **Unavailable** quiere decir que en ese momento no hay un teléfono conectado; un
   teléfono conectado aparece como **Not in use** o **In use**.

## Comandos útiles

| Para saber | Comando |
| --- | --- |
| Qué teléfonos están conectados y desde dónde | `pjsip show contacts` |
| El estado de una extensión (por ejemplo la 103) | `pjsip show endpoint 103` |
| Las llamadas en curso | `core show channels` |
| Cuánto tiempo lleva encendida la central | `core show uptime` |

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «No such command» | El comando está mal escrito; los de `sip` de centrales antiguas no existen, use los de `pjsip`. |
| La respuesta sale vacía | Algunos comandos solo responden si hay algo que mostrar (por ejemplo, llamadas en curso). |

---

[← Anterior](07-para-el-tecnico.md) · [Inicio](../README.md) · [El PBX: diagnóstico y estado](00-si-algo-falla.md) · [Siguiente →](09-editor-de-archivos.md)
