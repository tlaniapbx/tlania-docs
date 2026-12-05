<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# GeoIP

**Para qué sirve.** GeoIP reconoce de qué país llega cada conexión. Permite hacer reglas por país
y ver un mapa de los países desde los que llegan conexiones. Los datos de países se descargan solos cada día de
un servicio gratuito (DB-IP); la clave de MaxMind es opcional.

**Dónde está.** Seguridad › Cortafuegos › Clave de GeoIP y Seguridad › Cortafuegos › Mapa GeoIP.

## Clave de GeoIP

![Clave de GeoIP](../../manual/img/ui/seguridad/14-geoip-clave.png)

1. **Clave de licencia obtenida en maxmind.com.** Opcional. Si su empresa prefiere los datos de MaxMind, la clave se
   obtiene gratis en su sitio. Sin clave, la central usa los datos de DB-IP. Si pulsa Guardar con la casilla vacía, la
   página muestra «Error de Validación: Clave de licencia no válida».
2. **Guarda la clave.**

> **Nota.** Con la alpha.4 parte del texto de esta página está mezclado con inglés y tiene erratas
> (falla SEG-004, reparada para la siguiente versión; la imagen ya muestra el texto corregido). No
> afecta el funcionamiento.

## Mapa de GeoIP

![Mapa de GeoIP](../../manual/img/ui/seguridad/15-geoip-mapa.png)

1. **Sin datos GeoIP no hay mapa.** Mientras los datos de países no se han descargado, la página lo
   avisa y ofrece un enlace a la página de la clave. En una central con salida a internet, los
   datos llegan solos unos minutos después de encenderla, sin clave.

> **Nota.** Con la alpha.4 la página no avisaba que faltaban los datos: el panel salía vacío (falla
> SEG-006, reparada). Si el mapa sigue vacío horas después de encender la central, revise que tenga
> salida a internet.

![Mapa de GeoIP con datos de DB-IP](../../manual/img/ui/seguridad/16-geoip-mapa-datos.png)

1. **Mapa.** Con los datos de países ya descargados, el mapa mundial aparece con sus fronteras; se puede acercar y alejar con los botones de la esquina.
2. **Leyenda.** «Atacantes bloqueados por Fail2ban»: los países de donde vienen los bloqueos se marcan con ese color.

---

[← Anterior](05-golpeo-de-puertos.md) · [Inicio](../README.md) · [Seguridad](00-seguridad.md) · [Siguiente →](07-fail2ban.md)
