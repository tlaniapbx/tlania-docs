<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Lote de extensiones

**Para qué sirve.** Crea o actualiza muchas extensiones a la vez desde un archivo **CSV** (una tabla de
texto que se abre con una hoja de cálculo, con las columnas separadas por comas). Ejemplo: la empresa
abre una sucursal con Almacén y Caja; en lugar de dar de alta cada extensión, se preparan en una hoja de
cálculo y se cargan juntas. También descarga todas las extensiones, lo que sirve de respaldo o de
plantilla.

**Dónde está.** PBX › Configuración por Lotes › Lote de Extensiones.

![Lote de Extensiones](../img/pasos/lote-01-pantalla.png)

1. **Cargar archivo CSV.** Procesa el archivo elegido y crea o actualiza las extensiones.
2. **Eliminar todas las Extensiones.** Borra **todas** las extensiones de la central, no solo las del
   archivo. Pide confirmación.
3. **Seleccionar archivo.** El archivo CSV que se va a cargar.
4. **Descargar las extensiones actuales en formato CSV.** Guarda en su computadora todas las
   extensiones, con la lista completa de columnas en el orden correcto.

> **Importante.** **Eliminar todas las Extensiones** deja la oficina sin teléfonos. Haga un respaldo
> antes (vea [Respaldar y restaurar](../12-sistema/03-respaldar-y-restaurar.md)) y no lo use para
> borrar una sola extensión.

## Paso a paso: dar de alta dos extensiones

**Paso 1.** Prepare el archivo. La primera línea lleva el nombre de las columnas; las cuatro
obligatorias son **Display Name** (nombre), **User Extension** (número), **Secret** (contraseña del
teléfono: al menos 6 caracteres, con mayúsculas, minúsculas y números) y **Tech** (`pjsip` o `iax2`).
Este es el archivo que se cargó en el laboratorio:

```text
Display Name,User Extension,Secret,Tech
Almacén,106,Almacen2026x,pjsip
Caja,107,Caja2026yz,pjsip
```

> **Consejo.** Descargue primero las extensiones actuales (4) y use ese archivo como plantilla: ya
> trae todas las columnas opcionales (buzón de voz, grabación, correo del buzón…).

**Paso 2.** Pulse **Seleccionar archivo** (3), elija el archivo y pulse **Cargar archivo CSV** (1).

![Extensiones cargadas](../img/pasos/lote-02-cargado.png)

1. **Mensaje.** «Total de extensiones actualizadas: 2». Las extensiones quedan creadas y la central
   aplica la configuración sola.
2. **Descargar las extensiones actuales en formato CSV.** Descárguelo de nuevo si quiere comprobar
   cómo quedaron.

> **Nota.** Si la carga salió bien, el aviso sale en verde y dice «Total de extensiones actualizadas»
> con el número de extensiones cargadas. Las líneas con problemas se listan debajo con su motivo.

## Cómo comprobar que funciona

Abra **PBX › Configuración PBX › Extensiones**: en el panel derecho aparecen `106: Almacén` y
`107: Caja`. Conecte un teléfono con la extensión 106 y su contraseña, y llame a la 101.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| Error con líneas repetidas | Una misma extensión aparece dos veces en el archivo; deje una sola. |
| La extensión no se crea | Que el archivo tenga las cuatro columnas obligatorias y la contraseña cumpla el mínimo. |
| Las extensiones existen pero no funcionan | Pulse **Aplicar Cambios** en Configuración PBX. |

---

[← Anterior](13-configurador-de-endpoint.md) · [Inicio](../README.md) · [El PBX: extensiones y teléfonos](00-extensiones.md) · [Siguiente →](15-configuraciones-qr.md)
