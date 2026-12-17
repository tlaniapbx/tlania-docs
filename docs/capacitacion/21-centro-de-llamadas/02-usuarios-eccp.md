<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Usuarios ECCP

**Para qué sirve.** Crear las cuentas con las que otros programas se conectan al Call Center por
**ECCP** (el protocolo con el que un programa pide al marcador que inicie la sesión de un agente, le
pase llamadas o le dé información de ellas). Por ejemplo, si la Oficina Ejemplo conecta su sistema de
ventas (CRM) para que los agentes trabajen desde ahí, ese sistema necesita su propio usuario ECCP.

La lista trae de fábrica el usuario **agentconsole**: es el que usa la Consola de Agente de la propia
central. Si nadie conecta otro programa, no hace falta crear ninguno.

**Dónde está.** Call Center › Opciones de Agente › Usuarios ECCP.

> **Importante.** No cambie ni borre **agentconsole**. Si lo borra, la Consola de Agente lo vuelve a
> crear la siguiente vez que un agente inicia sesión.

## Paso a paso: crear un usuario para el sistema de ventas

### Paso 1. Abrir la lista

![Usuarios ECCP: lista](../img/callcenter/cc-eccp-01-lista.png)

1. **Nuevo usuario ECCP.** Abre el formulario para crear una cuenta.
2. **Selección del usuario.** Marque aquí el usuario que quiere borrar.
3. **Eliminar.** Borra el usuario marcado. Antes pregunta «¿Está seguro de que desea eliminar este
   usuario?»: **Cancelar** no borra nada.
4. **[Modificar].** Abre el usuario para cambiar su nombre o su contraseña.

### Paso 2. Llenar el usuario

Pulse **Nuevo usuario ECCP**.

![Usuarios ECCP: nuevo usuario](../img/callcenter/cc-eccp-02-nuevo.png)

1. **Nombre de usuario.** El nombre que el otro programa usará para conectarse, por ejemplo
   `crm-ventas`.
2. **Contraseña.** La contraseña de la cuenta. Es obligatoria.
3. **Vuelva a escribir la contraseña.** La misma contraseña otra vez.
4. **Guardar.** Crea el usuario y regresa a la lista.
5. **Cancelar.** Regresa a la lista sin crear nada.

Entregue el nombre y la contraseña a quien configura el otro programa. Para cambiar la contraseña
después, pulse **[Modificar]**, escriba la nueva dos veces y pulse **Aplicar cambios**: la anterior deja de
servir en ese momento.

## Cómo comprobar que funciona

- El usuario nuevo aparece en la lista.
- El otro programa se conecta con ese nombre y esa contraseña. Con una contraseña distinta, la conexión
  se rechaza.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| Al guardar aparece «Las contraseñas están vacías o no coinciden» | Escriba la misma contraseña en los dos campos. |
| El otro programa no se puede conectar | Revise el nombre y la contraseña, y que el marcador esté **En ejecución** en la [Configuración](01-configuracion.md). |

## Para el técnico

- ECCP escucha en el puerto TCP 20005 con TLS; lo atiende el servicio `tlania-dialer`.
- Las cuentas están en la tabla `eccp_authorized_clients` de la base de datos `call_center`.

---

[← Anterior](01-configuracion.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](03-agentes.md)
