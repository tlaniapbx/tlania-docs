<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Configurador de Endpoint

**Para qué sirve.** Configura teléfonos IP de escritorio desde la central, sin entrar uno por uno a
la página de cada teléfono. Un **endpoint** es el aparato (o programa) que hace y recibe llamadas,
normalmente un teléfono IP. Ejemplo: llegan diez teléfonos nuevos para Ventas; el técnico los conecta a
la red, la central los encuentra, se le asigna a cada uno su extensión y la central les envía la
configuración de una vez.

**Antes de empezar.** Las extensiones deben existir (vea [Nueva extensión PJSIP](01-nueva-extension-pjsip.md))
y los teléfonos deben estar conectados a la misma red que la central. La pantalla es para el técnico.

**Dónde está.** PBX › Configurador de Endpoint.

> **Importante.** **Buscar** recorre toda la red de la oficina y el botón de configurar cambia la
> configuración de los teléfonos elegidos: si se equivoca de teléfono o de extensión, ese teléfono deja
> de funcionar hasta que se corrija. Hágalo fuera del horario de trabajo y con la lista de teléfonos a
> la mano. En el laboratorio de esta guía no se buscó ni se configuró ningún teléfono: las imágenes
> muestran la pantalla antes de usarla.

![Configurador de Endpoint](../img/pasos/endpoint-01-pantalla.png)

1. **Red.** La red donde se buscan los teléfonos, con su máscara (por ejemplo `192.168.1.0/24`).
   Viene llena con la red de la central; cámbiela solo para buscar en una parte de la red.
2. **Buscar endpoints en la red.** La lupa inicia la búsqueda. Los teléfonos encontrados se suman a la
   lista con su **Dirección MAC** (la identificación única del aparato), **IP actual**, **Fabricante**
   y **Modelo**. Mientras busca, la barra muestra un botón **Cancelar**.
3. **Aplicar configuración a todos los endpoints seleccionados.** Aplica la configuración a los teléfonos marcados en la lista, con una barra de
   avance.
4. **Mostrar registro de la última configuración.** Muestra qué pasó en la última configuración;
   sirve para saber por qué falló un teléfono.
5. **Remover configuración para los endpoints seleccionados.** Quita de la lista (y de la central) los
   teléfonos marcados. Pide confirmación y no cambia nada dentro del teléfono.
6. **Descargar lista de endpoints configurables.** Descarga la lista en un archivo.
7. **Cargar lista de configuración de endpoints.** Sube un archivo con la lista ya preparada.

## Paso a paso: configurar teléfonos nuevos

1. Conecte los teléfonos a la red de la oficina y enciéndalos.
2. Revise la **Red** (1) y pulse la lupa (2). Espere a que termine o pulse **Cancelar**.
3. En cada teléfono encontrado revise el **Modelo**. Si dice «(no detectado)», elíjalo de la lista.
4. En **Opciones** de cada teléfono asigne su extensión (arrástrela de la lista de cuentas libres a la
   del teléfono).
5. Marque los teléfonos y pulse el botón de configurar (3). Al terminar, la página dice si todos quedaron
   bien; si no, abra el registro (4).

## Paso a paso: trabajar con un archivo

Para muchos teléfonos es más cómodo preparar la lista en una hoja de cálculo.

**Paso 1.** Pulse **Descargar** (6) y elija el formato.

![Formatos de descarga](../img/pasos/endpoint-02-descargar.png)

1. **Formatos.** **CSV (Antiguo)** es una cuenta por teléfono; **XML** y **CSV (anidado)** permiten
   varias cuentas y ajustes por teléfono. Para una hoja de cálculo use **CSV (anidado)**.

**Paso 2.** Corrija el archivo (cada teléfono debe tener un modelo válido; si no, la carga se
rechaza), pulse **Cargar** y elija el archivo.

![Cargar la lista](../img/pasos/endpoint-03-cargar.png)

1. **Cargar.** Abre el cuadro para subir el archivo.
2. **Seleccionar archivo.** Elija el archivo corregido. La central reconoce sola el formato.

Después marque los teléfonos y pulse el botón de configurar (3), como en el paso a paso anterior.

## Cómo comprobar que funciona

Después de configurar, el teléfono se reinicia y muestra su extensión en la pantalla. Haga una
llamada de prueba a otra extensión.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| La búsqueda no encuentra un teléfono | Que esté encendido y en la misma red; que la **Red** (1) la incluya. |
| El modelo dice «(no detectado)» | Elíjalo a mano; sin modelo no se pueden asignar cuentas. |
| Un teléfono no quedó configurado | Abra el registro (4); muchas veces el teléfono tiene una contraseña distinta a la de fábrica. |

---

[← Anterior](12-conectar-un-softphone.md) · [Inicio](../README.md) · [El PBX: extensiones y teléfonos](00-extensiones.md) · [Siguiente →](14-lote-de-extensiones.md)
