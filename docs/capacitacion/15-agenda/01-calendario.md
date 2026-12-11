<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Calendario

**Para qué sirve.** Anotar citas, reuniones o recordatorios con su fecha y hora, y verlos por mes,
semana o día. Por ejemplo: «Revisión de llamadas perdidas, lunes a las 9:00». Cada evento puede
avisarle con una llamada a su teléfono o por correo a los invitados.

**Dónde está.** Agenda › Calendario.

## Paso a paso: crear un evento

### Paso 1. Abrir el calendario

![Calendario del usuario](../../manual/img/ui/agenda/01-calendario.png)

1. **Crea un evento.** Abre el cuadro para anotar un evento nuevo.
2. **Calendario pequeño para saltar a un día.** Cambie de mes o de año y pulse un día para ir a él.
3. **Exporta el calendario.** Descarga todos sus eventos en un archivo que otras aplicaciones de
   calendario pueden abrir (formato iCal).
4. **Vista: mes, semana o día.** Cambia cómo se ve el calendario. La vista de día muestra el día completo.
5. **Cuadrícula del mes.** Cada cuadro es un día. Un evento aparece en su día con la hora y el nombre; un
   clic sobre él lo abre para cambiarlo.

### Paso 2. Llenar el evento

Pulse **Crear Nuevo Evento** y llene el cuadro.

![Cuadro de nuevo evento](../../manual/img/ui/agenda/02-nuevo-evento.png)

1. **Nombre.** El título que verá en el calendario. Es obligatorio.
2. **Descripción.** Texto libre con los detalles. Puede dejarlo vacío.
3. **Empieza.** Fecha y hora en que empieza. El botón de la derecha abre un selector.
4. **Termina.** Fecha y hora en que termina.
5. **Color.** El color con que se dibuja en el calendario; sirve para distinguir tipos de cita.
6. **Configure llamadas de recordatorio.** Despliega las opciones para que la central llame a su extensión como
   recordatorio. Necesita una extensión asociada a su usuario.

   Al desplegarlo aparecen los datos de la llamada:

   ![Recordatorio por llamada](../img/pasos/evento-03-recordatorio.png)

   1. **Llamar a.** La extensión a la que la central llama como recordatorio.
   2. **Recordar.** Cuánto tiempo antes del evento llama (por ejemplo, 30 minutos antes).
   3. **Texto a voz.** El mensaje que la central dice al contestar, de hasta 140 caracteres.
   4. **Guardar.** Guarda el evento junto con el recordatorio.

   > **Importante.** En la 0.1.0-beta.1 el recordatorio por llamada no se puede guardar: al pulsar
   > **Guardar** aparece «No se pudo crear el evento: No se pudo programar el recordatorio - La
   > conversión de texto a voz no está disponible…» y el evento no se crea. Cree el evento sin
   > recordatorio por llamada. La versión siguiente usa la voz de
   > [Mensajes de voz sintetizada](../10-funciones/08-texto-a-voz.md) para el recordatorio.
7. **Notificar a Invitados por Correo Electrónico.** Despliega las opciones para avisar por correo a los
   invitados. Normalmente se deja como está si el evento es solo suyo.
8. **Guarda el evento.** Pulse **Guardar**: el evento se dibuja en su día.

### Paso 3. Cambiar o borrar un evento

Pulse el evento en la cuadrícula. Se abre el mismo cuadro; cambie lo que necesite y pulse **Guardar**.
Para quitarlo use **Eliminar**, que pide confirmación.

## Cómo comprobar que funciona

Cree un evento con un nombre fácil de reconocer y pulse **Guardar**. Debe aparecer en la
cuadrícula, en su día, con la hora y el nombre. Así se hizo en la central de prueba:

![Evento de prueba](../img/pasos/evento-01-datos.png)

1. **Nombre.** «Reunión de ventas».
2. **Descripción.** «Revisar los pedidos de la semana».
3. **Empieza.** Se elige con el botón del calendario que está al lado.
4. **Termina.** Igual que el inicio.
5. **Guardar.** Púlselo.

![El evento en el calendario](../img/pasos/evento-02-calendario.png)

1. **El evento.** Aparece en su día con la hora de inicio.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| No hay recordatorio por llamada | Su usuario debe tener una extensión asociada. |
| «La conversión de texto a voz no está disponible» al guardar | Es la falla de la 0.1.0-beta.1 descrita en el paso 2: guarde el evento sin recordatorio por llamada. |
| No encuentro un evento | Cambie a la vista **Mes** y vaya al mes correcto con el calendario pequeño. |

---

[← Anterior](00-agenda.md) · [Inicio](../README.md) · [Agenda](00-agenda.md) · [Siguiente →](02-libreta-de-direcciones.md)
