<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Formularios

**Para qué sirve.** Preparar las preguntas que el agente llena durante una llamada de campaña: datos del
cliente, el producto que le interesa, una fecha para volver a llamar… Cada **formulario** se asigna
después a una campaña. Por ejemplo, la Oficina Ejemplo crea el formulario **Encuesta de ventas** para
sus llamadas de ventas.

**Dónde está.** Call Center › Formularios › Diseñador de Formularios.

## Paso a paso: crear el formulario «Encuesta de ventas»

### Paso 1. Abrir la lista

![Diseñador de Formularios: lista](../img/callcenter/cc-form-01-lista.png)

1. **Crear nuevo formulario.** Abre el diseñador con un formulario vacío.
2. **Activar.** Vuelve a poner en uso el formulario marcado.
3. **Desactivar.** Retira el formulario marcado sin borrarlo. Un formulario inactivo no se puede editar.
4. **Eliminar.** Borra el formulario marcado, después de preguntar si desea continuar.
5. **Mostrar Filtro.** La lista muestra solo los formularios activos; con el filtro puede ver también
   los inactivos, para activarlos de nuevo.
6. **Selección del formulario.** Marque aquí el formulario para **Activar**, **Desactivar** o
   **Eliminar**.
7. **Editar.** Abre el formulario en el diseñador. Solo aparece en los formularios activos.

### Paso 2. Llenar el formulario y sus campos

Pulse **Crear nuevo formulario**. La imagen muestra el formulario ya terminado, abierto con **Editar**.

![Diseñador de Formularios: editar](../img/callcenter/cc-form-02-editar.png)

1. **Nombre.** El nombre del formulario, por ejemplo «Encuesta de ventas». Es obligatorio.
2. **Descripción.** Una explicación breve, por ejemplo «Preguntas para las llamadas de ventas».
3. **Nombre del campo.** El texto que verá el agente junto al dato, por ejemplo «Producto de interés».
4. **Tipo.** Cómo se captura el dato:
   - **Tipo de etiqueta**: solo un texto, sin dato; sirve para instrucciones.
   - **Tipo texto**: una línea, por ejemplo el nombre del cliente.
   - **Tipo lista**: una lista de opciones para elegir.
   - **Tipo fecha**: una fecha, por ejemplo cuándo volver a llamar.
   - **Tipo área de texto**: varias líneas, por ejemplo comentarios.
5. **Opciones de la lista.** Solo para **Tipo lista**. Escriba una opción a la izquierda y pulse **>>**
   para pasarla a la lista; para quitar una, márquela en la lista y pulse **<<**.
6. **Quitar campo (-).** Quita ese campo del formulario.
7. **Campo nuevo.** La última fila sirve para agregar un campo: escriba su nombre y elija su tipo.
8. **Agregar campo (+).** Agrega el campo nuevo al formulario y abre otra fila vacía.
9. **Guardar.** Guarda el formulario y sus campos y regresa a la lista.
10. **Cancelar.** Regresa a la lista sin guardar.

Los campos aparecen en el orden de la columna **Orden**.

## Cómo comprobar que funciona

El formulario aparece en la lista con el estado **Activo**. Para verlo como lo verá el agente, abra
Call Center › Formularios › Vista Previa de Formularios y pulse **Vista previa** en su fila.

![Vista Previa de Formularios](../img/callcenter/cc-form-03-vista-previa.png)

La vista previa muestra el nombre, la descripción y los campos en orden. Solo sirve para revisar: lo que
escriba ahí no se guarda.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «Error: el nombre del formulario está vacío» | Escriba el **Nombre** del formulario. |
| El campo que escribió no se guardó | Pulse **+** para agregarlo antes de **Guardar**. |
| La lista no tiene opciones | Escriba cada opción y pulse **>>** antes de **Guardar**. |
| No encuentra un formulario | Está inactivo: use **Mostrar Filtro** para verlo y actívelo. |

## Para el técnico

- Los formularios están en las tablas `form` y `form_field` de `call_center`; las opciones de una lista
  se guardan separadas por comas en `form_field.value`.

---

[← Anterior](05-pausas.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](07-llamadas-entrantes.md)
