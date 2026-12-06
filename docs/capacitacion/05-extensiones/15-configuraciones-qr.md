<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Configuraciones QR

**Para qué sirve.** Genera un **código QR** por extensión (el cuadro de puntos que se lee con la cámara
del celular) para configurar un softphone sin escribir datos. Ejemplo: Soporte instala un softphone en
su celular, lee el código de la extensión 104 y la cuenta queda configurada.

**Antes de empezar.** El softphone debe saber leer códigos QR de configuración; la lista de modelos
indica cuáles se pueden usar. Vea también [Conectar un softphone](12-conectar-un-softphone.md).

**Dónde está.** PBX › Configuración por Lotes › Configuraciones QR.

## Paso a paso: generar los códigos

**Paso 1.** Elija el modelo y la dirección, y pulse **Generar**.

![Configuraciones QR](../img/pasos/qr-01-formulario.png)

1. **Modelo de Teléfono.** El softphone que leerá el código (en esta versión, **GSWave**).
2. **Dirección IP/Host del servidor Tlania.** La dirección de la central que usará el softphone. Elija
   la que el celular alcanza (la de la red de la oficina).
3. **Generar.** Muestra la lista de códigos.

**Paso 2.** Busque la extensión y léala con el softphone.

![Códigos QR por extensión](../img/pasos/qr-02-codigos.png)

1. **Código QR.** Arriba de cada código están el número y el nombre de la extensión (aquí `101:
   Recepción`). Al final de la lista, **Cerrar** vuelve al formulario.

> **Importante.** Cada código lleva la contraseña de la extensión: quien lo lea puede usar esa
> extensión. No imprima ni comparta la página completa; muestre a cada persona solo su código. En la
> imagen los códigos están tapados por eso.

## Cómo comprobar que funciona

En el softphone, la cuenta debe quedar **registrada**. Llame a otra extensión (por ejemplo, a la
101).

---

[← Anterior](14-lote-de-extensiones.md) · [Inicio](../README.md) · [El PBX: extensiones y teléfonos](00-extensiones.md) · [Siguiente →](../07-llamadas-entrantes/00-llamadas-entrantes.md)
