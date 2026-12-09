<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Directorio

**Para qué sirve.** El directorio permite que quien llama busque a una persona por su nombre con las
teclas del teléfono, sin saber su extensión. Por ejemplo: «Marque las primeras letras del apellido de
la persona».

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Directorio.

## Paso a paso: directorio de la empresa

Pulse **Añadir**:

![Nombre del directorio](../img/pasos/directorio-01-nombre.png)

1. **Nombre.** Escriba «Directorio general».

Baje hasta **Entradas de Directorio** y agregue a cada persona:

![Entradas del directorio](../img/pasos/directorio-02-entradas.png)

1. **Añadir nueva entrada.** Elija una extensión de la lista; se agrega un renglón con su nombre.
2. **Almacen sucursal.** En **Anuncio de nombre**, «Deletrear nombre» hace que la central deletree el
   nombre al confirmar. Si la persona grabó su nombre en el buzón, puede elegir «Saludo de buzón de
   voz».
3. **Soporte sucursal.**
4. **Ventas sucursal.**
5. **Enviar.** Pulse **Enviar** y después **Aplicar Cambios**.

Para usarlo, en el [IVR](03-ivr-menu-de-voz.md) añada una opción (por ejemplo `9`) con destino
**Directorio** › «Directorio general».

## Cómo comprobar que funciona

Llame al menú y marque `9`. La central pide las primeras letras del nombre: marque `7` `6` `7`
(«SOP», de «Soporte»). Le dice el nombre que encontró; marque `1` para aceptarlo. En el laboratorio
la llamada pasó a la 203 (Soporte sucursal).

## Las opciones de la pantalla

![Directorio, parte 1](../img/pbx/directory-01.png)

1. **Nombre.** El nombre del directorio.
2. **Descripción.** Una nota sobre este directorio.
3. **Prefijo de CallerID.** Texto que se agrega delante del nombre de quien llama cuando lo transfiere
   el directorio. Normalmente se deja vacío.
4. **Alert Info.** Timbre distinto en algunos teléfonos SIP para llamadas que llegan desde el
   directorio. Normalmente se deja vacío.
5. **Anuncio.** El saludo que se reproduce al entrar al directorio. Normalmente se deja «Por defecto».
6. **Reintentos opción inválida.** Cuántas veces se deja intentar de nuevo si lo marcado no coincide
   con nadie. Lo habitual es 2.
7. **Grabación reintento opción inválida.** Mensaje que se reproduce cuando no hay coincidencia, antes
   de pedir que lo intente otra vez. Normalmente se deja «Por defecto».
8. **Grabación opción inválida.** Mensaje que se reproduce antes de enviar la llamada al destino
   alternativo (marcó 0 o se agotaron los intentos). Normalmente se deja «Por defecto».
9. **Destino opción inválida.** A dónde va la llamada en ese caso. Conviene poner recepción.
10. **Retornar al IVR.** Si la llamada vino desde un IVR con «volver al IVR», regresa a ese menú en
    lugar de ir al destino inválido.
11. **Anunciar extensión.** Si se activa, se dice el número de extensión antes de transferir. Así el
    cliente lo aprende para la próxima vez.
12. **Directorio por defecto.** Lo convierte en el directorio principal de la central, y sus entradas
    aparecen en la pantalla de cada extensión. Solo uno puede serlo.
13. **Añadir nueva entrada.** Sección **Entradas de Directorio**: agrega una persona al directorio,
    con su nombre, cómo se anuncia su nombre y el número que se marca.

---

[← Anterior](12-prioridades-de-cola.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](14-rutas-dinamicas.md)
