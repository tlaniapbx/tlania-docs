<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Agentes

**Para qué sirve.** Dar de alta a las personas que atienden llamadas en el Call Center. Cada **agente**
tiene un número y una contraseña con los que inicia sesión en la Consola de Agente. Por ejemplo, la
Oficina Ejemplo da de alta al agente **8001, «Ventas turno mañana»**, para la persona que llama a los
clientes por la mañana.

> **¿Agente o extensión callback?** Un **agente** de esta pantalla es una cuenta propia del Call
> Center, con su número (por ejemplo, 8001). Si prefiere que la propia extensión del teléfono sea el
> agente, use las [Extensiones Callback](04-extensiones-callback.md).

**Dónde está.** Call Center › Opciones de Agente › Agentes.

## Paso a paso: dar de alta un agente

### Paso 1. Abrir la lista

![Agentes: lista](../img/callcenter/cc-agentes-01-lista.png)

1. **Nuevo agente.** Abre el formulario para crear un agente.
2. **Eliminar.** Borra el agente marcado, después de preguntar si desea continuar. El agente deja de
   existir en la central, pero sus llamadas siguen en los reportes.
3. **Desconectar.** Cierra la sesión del agente marcado si la tiene abierta en la Consola de Agente.
4. **Mostrar Filtro.** Muestra solo los agentes en un estado: **Todos**, **Conectado**,
   **Desconectado** o **Por reparar**.
5. **Selección del agente.** Marque aquí el agente para **Eliminar** o **Desconectar**.
6. **Configurar.** La palomita indica que el agente está en orden. Si dice **Por reparar**, vea
   [Cuando un agente dice «Por reparar»](#cuando-un-agente-dice-por-reparar).
7. **Estado.** **Conectado** si el agente tiene la sesión abierta en la Consola de Agente;
   **Desconectado** si no.
8. **[Editar].** Abre el agente para cambiar su nombre o sus contraseñas.

### Paso 2. Llenar el agente

Pulse **Nuevo agente**.

![Agentes: nuevo agente](../img/callcenter/cc-agentes-02-nuevo.png)

1. **Número de agente.** Solo dígitos, por ejemplo `8002`. Es el número con el que el agente inicia
   sesión y no puede repetirse.
2. **Nombre.** El nombre que verá en la lista y en los reportes, por ejemplo «Ventas turno tarde».
3. **Contraseña.** La contraseña del agente para iniciar sesión.
4. **Repita la contraseña.** La misma contraseña otra vez.
5. **Contraseña ECCP.** La usan los programas que se conectan por [ECCP](02-usuarios-eccp.md) para
   trabajar con este agente. Puede dejarla vacía: la central crea una al azar.
6. **Repita la contraseña ECCP.** La misma contraseña ECCP otra vez, si escribió una.
7. **Guardar.** Crea el agente y regresa a la lista.
8. **Cancelar.** Regresa a la lista sin crear nada.

## Cómo comprobar que funciona

El agente nuevo aparece en la lista con la palomita en **Configurar** y el estado **Desconectado**.
Cuando inicie sesión en la Consola de Agente, el estado cambia a **Conectado**.

## Cuando un agente dice «Por reparar»

Cada agente se guarda en dos lugares: la base de datos del Call Center y la configuración de Asterisk.
Si los dos no coinciden (por ejemplo, después de restaurar un respaldo a medias), la lista lo marca
con una cruz roja y el enlace **Por reparar**.

![Agentes: agente por reparar](../img/callcenter/cc-agentes-03-reparar.png)

1. **Por reparar.** Pulse el enlace y confirme. Si al agente le falta la configuración de Asterisk, la
   central se la agrega; si solo existe en Asterisk, la central lo borra de ahí. Al terminar, la lista
   vuelve a mostrar la palomita, o el agente desaparece si solo existía en Asterisk.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «Las contraseñas están vacías o no coinciden» | Escriba la misma contraseña en los dos campos. |
| «Los siguientes campos contienen errores: Número de agente» | El número solo puede llevar dígitos. |
| «Los siguientes campos contienen errores: Nombre» | Escriba un nombre. |
| El agente no se crea y la lista no cambia | Ese número ya existe: use otro. |
| El agente dice **Por reparar** | Pulse **Por reparar** y confirme. |

## Para el técnico

- Los agentes son cuentas `Agent/<número>` de `app_agent_pool`, escritas en `/etc/asterisk/agents.conf`
  (plantilla `[agent-defaults]`); `asterisk -rx "agent show all"` las lista.
- Al eliminar, el agente sale de `agents.conf` y queda inactivo (`estatus = 'I'`) en la tabla `agent` de
  `call_center`, para conservar el historial de los reportes.

---

[← Anterior](02-usuarios-eccp.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](04-extensiones-callback.md)
