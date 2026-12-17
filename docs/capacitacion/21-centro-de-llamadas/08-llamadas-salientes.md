<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Llamadas salientes

**Para qué sirve.** Que la central marque sola una lista de números y pase cada llamada contestada
a un agente libre, con un guion y un formulario. Esto se llama **campaña saliente**. Por ejemplo,
la Oficina Ejemplo llama a sus clientes con pagos pendientes con la campaña **Cobranza diciembre**,
atendida por la cola **501 Cobranza**.

**Antes de empezar.**

- La cola debe existir en la central, con los agentes del Call Center como agentes fijos, igual que
  en [Llamadas entrantes](07-llamadas-entrantes.md). Una cola reservada para llamadas entrantes no
  se puede usar en una campaña saliente.
- Necesita al menos un formulario activo (vea [Formularios](06-formularios.md)).
- Para marcar a la calle necesita una troncal (vea [Llamadas salientes](../08-llamadas-salientes/00-llamadas-salientes.md)).

**Dónde está.** Call Center › Llamadas Salientes.

> **Importante.** Una campaña **activa**, con números cargados y dentro de su horario, empieza a
> marcar de inmediato. Las campañas nuevas se crean **inactivas**: actívela solo cuando la lista
> de números y la de No Llamar estén revisadas.

## Paso 1. URL externa (opcional)

Una URL externa abre otra aplicación web, por ejemplo el sistema de clientes, en la Consola de
Agente cuando entra una llamada. Abra Call Center › Llamadas Salientes › URLs Externos.

![URLs externas: lista](../img/callcenter/cc-url-01-lista.png)

1. **Nueva URL.** Agrega una URL.
2. **Plantilla.** La dirección que se abrirá.
3. **[Editar].** Cambia la URL o la desactiva.

Pulse **Nueva URL**.

![URLs externas: nueva](../img/callcenter/cc-url-02-nueva.png)

1. **Plantilla de URL.** La dirección. Puede llevar datos de la llamada entre llaves, que la
   central reemplaza: `{__PHONE__}` (el número del cliente), `{__AGENT_NUMBER__}` (el número del
   agente), `{__AGENT__}` (su nombre), `{__CAMPAIGN_ID__}`, `{__CALL_ID__}` y `{__UNIQUEID__}`.
   Ejemplo: `https://crm.ejemplo.mx/cliente?telefono={__PHONE__}&agente={__AGENT_NUMBER__}`.
2. **Descripción.** El nombre con el que aparece al elegirla en una campaña, por ejemplo **Ficha
   del cliente**.
3. **Abrir URL en.** **Ventana nueva**, **Ventana emergente automática**, **Marco incrustado**
   (una pestaña dentro de la Consola de Agente), **JSONP**, o las versiones **(al colgar)**, que la
   abren cuando termina la llamada.
4. **Guardar.** Crea la URL.

La URL aparece en las campañas entrantes y salientes, en **URLs externas**.

## Paso 2. Lista de No Llamar

Los números de esta lista **nunca se marcan**, aunque vengan en el archivo de una campaña. Abra
Call Center › Llamadas Salientes › Lista de No Llamar y pulse **Agregar**.

![No llamar: agregar un número](../img/callcenter/cc-dnc-01-agregar.png)

1. **Subir archivo.** Para cargar muchos números de una vez.
2. **Agregar nuevo número.** Para escribir un solo número.
3. **Número.** Solo dígitos, sin espacios ni guiones; si escribe otro signo, el formulario no se
   envía.
4. **Guardar.** Lo agrega. Si el número ya estaba, no se duplica.

Para cargar un archivo, elija **Subir archivo**: un archivo de texto (CSV) con un número por línea.

![No llamar: cargar archivo](../img/callcenter/cc-dnc-02-archivo.png)

1. **Resultado.** En verde: cuántos números leyó, cuántos agregó y cuántos rechazó. Un número que
   ya estaba en la lista no cuenta como agregado.
2. **Subir archivo.** La opción elegida.
3. **Archivo.** El archivo CSV.
4. **Guardar.** Lo carga.

![No llamar: lista](../img/callcenter/cc-dnc-03-lista.png)

1. **Agregar.** Agrega más números.
2. **Eliminar.** Marque uno o más números y pulse aquí; la central pide confirmación.

## Paso 3. Crear la campaña

Abra Call Center › Llamadas Salientes › Campañas y pulse **Crear nueva campaña**. Llene el nombre,
el **Rango de fechas** (con el calendario), el **Horario diario** y el **Guion**, como en una
campaña entrante. La imagen muestra la campaña ya creada, abierta para editarla.

![Campaña saliente](../img/callcenter/cc-out-02-campana.png)

1. **Nombre.** Por ejemplo, **Cobranza diciembre**.
2. **Troncal.** Por dónde salen las llamadas, por ejemplo **PJSIP/trunk2**. Con **(Por plan de
   marcado)** las llamadas siguen las rutas de salida de la central.
3. **Máx. de canales a usar.** Cuántas llamadas puede hacer a la vez. Con **0** no hay límite.
4. **Cola.** La cola cuyos agentes atienden, por ejemplo **501 Cobranza**. Solo aparecen las colas
   que no están reservadas para llamadas entrantes.
5. **Intentos.** Cuántas veces vuelve a marcar un número que no contestó.
6. **Formulario.** Pase el formulario a la lista de elegidos con **>>**.

**Contexto** se deja en **from-internal**. Pulse **Guardar**: la campaña queda en la lista como
**Inactiva**.

## Paso 4. Cargar los números

En la lista de campañas, pulse **[Cargar contactos]** en la fila de la campaña.

![Campaña saliente: cargar contactos](../img/callcenter/cc-out-03-contactos.png)

1. **Codificación.** Deje **UTF-8**, salvo que su archivo use otra.
2. **Archivo de llamadas.** Un archivo CSV con el teléfono en la primera columna. Puede agregar más
   columnas, por ejemplo nombre, apellido y saldo; si la primera línea lleva los títulos, la
   central los usa como nombre de cada dato. Ejemplo:

   ```text
   "Teléfono","Nombre","Apellido","Saldo"
   5550009001,Laura,Martínez,1500
   5550007001,Sofía,Hernández,2300
   ```

3. **Guardar.** Carga los números y regresa a la lista.

## Paso 5. Activar la campaña

![Campañas salientes: lista](../img/callcenter/cc-out-01-lista.png)

1. **Crear nueva campaña.** Agrega otra campaña.
2. **Activar o Desactivar.** Elija qué hacer con la campaña marcada…
3. **Cambiar estado.** …y pulse aquí para aplicarlo.
4. **Purgar llamadas pendientes.** Borra los números que aún no se marcan de la campaña marcada;
   pide confirmación.
5. **[Cargar contactos].** Agrega más números. **[Datos CSV]**, a su lado, descarga los resultados
   de las llamadas.

Las columnas **Total de llamadas**, **Llamadas pendientes** y **Llamadas completadas** cuentan los
números cargados. Un número de la Lista de No Llamar cuenta en el total pero no queda pendiente: no
se marca.

Para borrar una campaña, márquela y pulse **Eliminar**; la central pide confirmación.

## Cómo comprobar que funciona

- La campaña aparece en la lista con su troncal, su cola y el número de llamadas cargadas.
- **Llamadas pendientes** es menor que **Total de llamadas** si algún número está en la Lista de No
  Llamar.
- Al activarla, dentro de su horario y con un agente en sesión, la central empieza a marcar.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| «Los siguientes campos contienen errores: Nombre» | Escriba el nombre de la campaña. |
| «Archivo CSV no válido, línea N: Número no válido» | En ese renglón el teléfono lleva letras o signos. Solo la primera línea puede llevar títulos. |
| Al pulsar **Purgar llamadas pendientes** o **Eliminar** aparece «Debe seleccionar una campaña» | Marque primero la campaña en la lista. |
| La URL externa no se ofrece en la campaña | Revise que esté habilitada en URLs Externos (**[Editar]**). |
| «Los siguientes campos contienen errores: Plantilla de URL, Descripción de la URL» | Escriba la dirección y la descripción. |

## Para el técnico

- Las campañas están en la tabla `campaign` de `call_center`, sus números en `calls` (la columna
  `dnc` vale 1 si el número está en la Lista de No Llamar) y los datos extra en `call_attribute`.
- La Lista de No Llamar está en `dont_call`; las URLs externas, en `campaign_external_url`.

---

[← Anterior](07-llamadas-entrantes.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](09-consola-de-agente.md)
