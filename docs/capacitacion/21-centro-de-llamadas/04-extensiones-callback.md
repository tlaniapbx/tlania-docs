<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Extensiones Callback

**Para qué sirve.** Convertir una extensión que ya existe en un agente del Call Center: la persona
inicia sesión en la Consola de Agente con su extensión y recibe las llamadas en su propio teléfono.
Por ejemplo, en la Oficina Ejemplo la extensión **103 (Ventas)** se registra como extensión callback.

**Antes de empezar.** La extensión debe existir en la central (vea
[Nueva extensión PJSIP](../05-extensiones/01-nueva-extension-pjsip.md)).

**Dónde está.** Call Center › Opciones de Agente › Extensiones Callback.

## Paso a paso: registrar la extensión 103

### Paso 1. Abrir la lista

![Extensiones Callback: lista](../img/callcenter/cc-cb-01-lista.png)

1. **Nueva extensión de callback.** Abre el formulario para registrar una extensión.
2. **Eliminar.** Quita la extensión marcada, después de preguntar si desea continuar. La extensión sigue
   existiendo en la central; solo deja de ser agente, y vuelve a ofrecerse para registrarla otra vez.
3. **Desconectar.** Cierra la sesión que la extensión marcada tiene abierta en la Consola de Agente.
4. **Estado.** **Conectado** si la extensión tiene la sesión abierta en la Consola de Agente;
   **Desconectado** si no.
5. **[Editar].** Abre la extensión para cambiar su nombre o sus contraseñas.

### Paso 2. Llenar la extensión

Pulse **Nueva extensión de callback**.

![Extensiones Callback: nueva](../img/callcenter/cc-cb-02-nuevo.png)

1. **Extensión de callback.** Elija la extensión. La lista solo ofrece las que todavía no están
   registradas.
2. **Nombre.** El nombre que verá en la lista y en los reportes, por ejemplo «Soporte».
3. **Contraseña.** La contraseña para iniciar sesión en la Consola de Agente.
4. **Repita la contraseña.** La misma contraseña otra vez.
5. **Contraseña ECCP.** La usan los programas que se conectan por [ECCP](02-usuarios-eccp.md). Puede
   dejarla vacía: la central crea una al azar.
6. **Repita la contraseña ECCP.** La misma contraseña ECCP otra vez, si escribió una.
7. **Guardar.** Registra la extensión y regresa a la lista.
8. **Cancelar.** Regresa a la lista sin registrar nada.

## Cómo comprobar que funciona

La extensión aparece en la lista con el estado **Desconectado** y ya no se ofrece en **Nueva extensión
de callback**.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| La extensión no aparece en la lista para elegir | Ya está registrada, o no existe en la central: créela primero. |
| «Las contraseñas están vacías o no coinciden» | Escriba la misma contraseña en los dos campos. |

## Para el técnico

- Las extensiones callback se guardan en la tabla `agent` de `call_center` con tipo `PJSIP` (o `IAX2`).
- Al eliminar, quedan inactivas (`estatus = 'I'`) para conservar el historial de los reportes.

---

[← Anterior](03-agentes.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](05-pausas.md)
