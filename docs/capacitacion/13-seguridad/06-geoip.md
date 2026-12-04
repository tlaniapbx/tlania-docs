<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# GeoIP

**Para qué sirve.** GeoIP reconoce de qué país llega cada conexión. Permite hacer reglas por país
y ver un mapa de los países desde los que llegan conexiones. Necesita una clave de licencia gratuita
del servicio MaxMind.

**Dónde está.** Seguridad › Cortafuegos › GeoIP KEY y Seguridad › Cortafuegos › Mapa GeoIP.

## Clave de GeoIP

![Clave de GeoIP](../../manual/img/ui/seguridad/14-geoip-clave.png)

1. **Clave de licencia obtenida en maxmind.com.** Se obtiene gratis en el sitio de MaxMind. Si queda vacía, la página muestra «Error de Validación: Clave de licencia no válida».
2. **Guarda la clave.**

> **Nota.** Con la alpha.4 parte del texto de esta página está mezclado con inglés y tiene erratas
> (falla SEG-004, reparada para la siguiente versión; la imagen ya muestra el texto corregido). No
> afecta el funcionamiento.

## Mapa de GeoIP

![Mapa de GeoIP](../../manual/img/ui/seguridad/15-geoip-mapa.png)

1. **Sin datos GeoIP no hay mapa.** La página avisa que faltan los datos de países y que se
   descargan al guardar la clave de MaxMind en **GeoIP KEY**; el enlace **Abrir GeoIP KEY** lleva a esa
   página.

> **Nota.** Con la alpha.4 la página no avisa que falta la clave: el panel sale vacío (falla SEG-006,
> reparada para la siguiente versión). Primero guarde la clave y luego vuelva a abrir el mapa.

---

[← Anterior](05-golpeo-de-puertos.md) · [Inicio](../README.md) · [Seguridad](00-seguridad.md) · [Siguiente →](07-fail2ban.md)
