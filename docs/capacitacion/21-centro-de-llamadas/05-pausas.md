<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Pausas

**Para qué sirve.** Definir los tipos de **pausa** que un agente puede tomar: comida, capacitación,
trámite… Mientras un agente está en pausa no recibe llamadas, y el tiempo queda registrado en los
reportes con el nombre de la pausa. Por ejemplo, la Oficina Ejemplo crea la pausa **Comida** para la
hora de comida de sus agentes.

**Dónde está.** Call Center › Pausas.

## Paso a paso: crear la pausa «Comida»

### Paso 1. Abrir la lista

![Pausas: lista](../img/callcenter/cc-pausas-01-lista.png)

1. **Crear nueva pausa.** Abre el formulario para crear una pausa.
2. **Activar.** Vuelve a poner en uso la pausa marcada.
3. **Desactivar.** Retira la pausa marcada sin borrarla. Una pausa inactiva no se puede editar. La
   pantalla no tiene una opción para borrar pausas.
4. **Selección de la pausa.** Marque aquí la pausa para **Activar** o **Desactivar**.
5. **Estado.** **Activo** o **Inactivo**.
6. **[Editar pausa].** Abre la pausa para cambiar su nombre o su descripción. Solo aparece en las pausas
   activas.

### Paso 2. Llenar la pausa

Pulse **Crear nueva pausa**.

![Pausas: nueva pausa](../img/callcenter/cc-pausas-02-nueva.png)

1. **Nombre de la pausa.** El nombre que el agente elige al tomar la pausa, por ejemplo «Comida». Es
   obligatorio y no puede repetirse.
2. **Descripción de la pausa.** Una explicación breve, por ejemplo «Hora de comida (60 minutos)».
3. **Guardar.** Crea la pausa, ya activa, y regresa a la lista.
4. **Cancelar.** Regresa a la lista sin crear nada.

## Cómo comprobar que funciona

La pausa nueva aparece en la lista con el estado **Activo**.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «Los siguientes campos contienen errores: Nombre de la pausa» | Escriba un nombre. |
| «El nombre de la pausa ya existe» | Ya hay una pausa con ese nombre: use otro, o active la que existe. |
| No aparece **[Editar pausa]** | La pausa está inactiva: márquela y pulse **Activar**. |

## Para el técnico

- Las pausas están en la tabla `break` de `call_center` (`status` `A` o `I`). La pausa interna `Hold`
  (`tipo = 'H'`) la usa el Call Center para las llamadas en espera y no aparece en esta lista.

---

[← Anterior](04-extensiones-callback.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](06-formularios.md)
