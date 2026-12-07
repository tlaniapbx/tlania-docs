<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Condiciones horarias

**Para qué sirve.** La condición horaria mira el reloj y envía la llamada por un camino u otro: en
horario de oficina, al menú de voz; fuera de horario, al aviso de cerrado o al buzón.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Condiciones horarias.

## Paso a paso: abierto o cerrado

Antes cree el [grupo horario](07-grupos-horarios.md), el [IVR](03-ivr-menu-de-voz.md) y el
[anuncio](04-anuncios.md). Después entre a **PBX › Configuración PBX › Aplicaciones › Condiciones
horarias**.

### Paso 1. Nombre y horario

![Nombre y grupo horario](../img/pasos/condicion-01-nombre-y-grupo.png)

1. **Nombre de la condición horaria.** Escriba «Abierto o cerrado».
2. **Grupo horario.** Elija «Horario de oficina».

### Paso 2. A dónde va cada llamada

![Destinos de la condición horaria](../img/pasos/condicion-02-destinos.png)

1. **Destino si la hora coincide.** Elija **IVR**.
2. **IVR.** Elija «Menú principal». Es lo que oye quien llama en horario de oficina.
3. **Destino si la hora no coincide.** Elija **Anuncios**.
4. **Anuncio.** Elija «Aviso cerrado». Es lo que oye quien llama fuera de horario.
5. **Enviar.** Pulse **Enviar** y después **Aplicar Cambios**.

![Condición horaria creada](../img/pasos/condicion-04-aplicado.png)

1. **1: Abierto o cerrado.** La condición ya está en la lista. Falta decirle a la ruta entrante que
   la use: vea [Rutas entrantes](02-rutas-entrantes.md).

## Paso a paso: días festivos

Con el grupo horario [«Días festivos»](07-grupos-horarios.md#paso-a-paso-días-festivos) puede poner
una segunda condición antes de la primera: en un festivo la llamada va al aviso de cerrado; cualquier
otro día sigue a «Abierto o cerrado». Pulse **Añadir**:

![Condición de días festivos](../img/pasos/condicion-05-festivo.png)

1. **Nombre de la condición horaria.** Escriba «Día festivo».
2. **Grupo horario.** Elija «Días festivos».
3. **Destino si la hora coincide.** Elija **Anuncios**.
4. **Anuncio.** Elija «Aviso cerrado».
5. **Destino si la hora no coincide.** Elija **Condiciones horarias**.
6. **Condición.** Elija «Abierto o cerrado».

Pulse **Enviar** y **Aplicar Cambios**. Después, en la ruta entrante (o en el
[control día/noche](09-control-de-flujo-de-llamadas-dia-noche.md)) ponga como destino «Día festivo»
en lugar de «Abierto o cerrado».

## Cómo comprobar que funciona

En el laboratorio se probaron los tres casos con llamadas a la ruta entrante:

- **Fuera de horario:** un domingo en la noche, la llamada oyó «Aviso cerrado».
- **En horario de oficina:** se cambió por un momento el grupo «Horario de oficina» a todos los días,
  de 0:00 a 23:59, y la llamada llegó al IVR «Menú principal».
- **En día festivo:** con el horario todavía abierto, se puso la fecha de hoy en «Días festivos» y la
  llamada oyó «Aviso cerrado». Con el 25 de diciembre de nuevo, la llamada volvió al IVR.

Para probarlo usted sin esperar a la noche, cambie por un momento las horas del grupo horario, llame y
déjelas como estaban.

## Las opciones de la pantalla

![Condiciones horarias, parte 1](../img/pbx/timeconditions-01.png)

1. **Nombre de la condición horaria.** Un nombre corto para reconocerla, por ejemplo «Abierto o
   cerrado».
2. **Grupo horario.** El horario que se revisa, creado en [Grupos horarios](07-grupos-horarios.md). Si no
   elige ninguno, la llamada siempre va al destino «si la hora no coincide».
3. **Destino si la hora coincide.** A dónde va la llamada dentro del horario (oficina abierta).
4. **Destino si la hora no coincide.** A dónde va la llamada fuera del horario (oficina cerrada).

---

[← Anterior](07-grupos-horarios.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](09-control-de-flujo-de-llamadas-dia-noche.md)
