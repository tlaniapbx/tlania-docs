<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Agenda telefónica de Asterisk

**Para qué sirve.** Es una lista de nombres y números de la empresa que la central consulta sola. Con ella,
quien marca `411` (Directorio discado-por-nombre) escribe con el teclado las primeras letras de un nombre y
la central marca el número guardado. Cada contacto puede tener, además, un código de marcación rápida que
cualquier teléfono puede marcar. Ejemplo: guardar a «Proveedor de papelería» con el código `55`.

> **No es la Libreta de direcciones.** Los contactos personales de cada usuario están en
> **Agenda › Libreta de Direcciones** (vea [Libreta de direcciones](../15-agenda/02-libreta-de-direcciones.md)).
> Esta agenda es de toda la central.

**Dónde está.** PBX › Configuración PBX › Administración › Agenda telefónica de Asterisk.

## Paso a paso: agregar un contacto

1. Abra **Agenda telefónica de Asterisk** y pulse **Añadir**.
2. Escriba el **Nombre** y el **Número**. Para que sirva también como nombre de quien llama, el número debe
   ser igual al que llega de la compañía telefónica (vea
   [Fuentes de identificador de llamante](../07-llamadas-entrantes/17-fuentes-de-identificador-de-llamante.md)).
3. Si quiere marcación rápida, escriba un **Código de marcación rápida** y deje activada la casilla
   **¿Crear código de marcación rápida?**
4. Pulse **Enviar** y después **Aplicar Cambios**.

![Agenda telefónica de Asterisk: formulario para añadir una entrada](../../manual/img/ui/pbx-a-l/44-phonebook.png)

## Paso a paso: importar varios contactos

1. Prepare un archivo CSV con una línea por contacto, el nombre entre comillas y los campos separados por
   punto y coma: `"Nombre";Número;CódigoRápido` (por ejemplo `"Juan Pérez";5512345678;55`).
2. En **Importar desde CSV**, pulse **Escoja un archivo…**, elíjalo y pulse **Enviar**.
3. Pulse **Aplicar Cambios**.

## Cómo comprobar que funciona

Desde una extensión marque `411`, escriba las primeras letras del nombre y confirme: la central debe llamar al
número guardado.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| La pantalla pide un número válido o un código válido | El número y el código de marcación rápida solo llevan dígitos; el código puede quedar vacío. |
| El código rápido no llama al contacto o abre otra función | El número guardado sale por una ruta saliente: debe tener el formato que esa ruta espera (por ejemplo, 10 dígitos). No guarde números que empiecen con un código de la central, como `555` (escucha de llamadas), `666` (fax) o `411` (directorio): la central los toma como ese código. |
| Una línea del CSV no se importa | Debe tener los tres campos separados por `;` y el número y el código solo con dígitos. |

## Para el técnico

Los códigos de marcación rápida de la agenda se marcan con `*0` seguido del código corto (vea
[Códigos de función](01-codigos-de-funcion.md)); los módulos son `phonebook` y `pbdirectory`.

---

[← Anterior](16-despertador-de-hotel.md) · [Inicio](../README.md) · [El PBX: funciones para el día a día](00-funciones.md) · [Siguiente →](18-dids-a-granel.md)
