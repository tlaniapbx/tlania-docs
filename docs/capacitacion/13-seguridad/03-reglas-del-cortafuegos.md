<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Reglas del cortafuegos

**Para qué sirve.** El cortafuegos es el guardia de la puerta de la central: cada regla dice qué
tráfico se acepta, cuál se descarta y desde dónde. Las reglas se leen de arriba abajo.

**Dónde está.** Seguridad › Cortafuegos › Reglas del Cortafuegos.

> **Importante.** Un cambio equivocado puede dejarlo sin acceso a la interfaz web. Antes de cambiar
> algo, tenga a la mano una consola local (teclado y pantalla en el servidor) y una copia de respaldo.

## La lista de reglas

![Reglas del cortafuegos](../../manual/img/ui/seguridad/05-reglas-cortafuegos.png)

1. **Borrar.** Borra las reglas marcadas.
2. **Desactivar Cortafuegos.** Apaga o enciende el cortafuegos completo.
3. **Nueva Regla.** Abre el formulario para crear una regla.
4. **Columnas: tráfico, objetivo, interfaz, origen, destino, protocolo y detalles.** Una fila por regla.
5. **Activa o desactiva esta regla.** El interruptor apaga la regla sin borrarla.
6. **Edita esta regla.** Abre el mismo formulario de la regla nueva.

> **Importante.** Apagar el cortafuegos deja la central sin filtro; hágalo solo en una red de
> confianza. Una regla mal puesta puede cortar su propio acceso a la interfaz web.

> **Nota.** El aviso naranja de la imagen («no tiene soporte para localización GeoIP») aparece
> mientras no se configure GeoIP; vea [GeoIP](06-geoip.md).

## El formulario de una regla

![Nueva regla](../../manual/img/ui/seguridad/06-regla-nueva.png)

1. **Sentido del tráfico: entrada, salida o a través.**
2. **Interfaz de entrada.** La conexión de red por la que llega el tráfico.
3. **Dirección de origen.** Desde dónde viene el tráfico.
4. **Máscara de origen.** La casilla después de la «/» de la dirección de origen; viene vacía. Para un solo equipo se usa `32`; `0.0.0.0` con máscara `0` significa cualquier dirección.
5. **Protocolo: todos, TCP, UDP, ICMP, IP, estado o GeoIP.** Según el protocolo aparecen más campos, como los puertos.
6. **Objetivo: aceptar, descartar o rechazar.** Lo que se hace con el tráfico que cumple la regla.
7. **Guarda la regla.**
8. **Cierra el formulario sin guardar.**

Una regla nueva se coloca antes de la regla final que descarta el resto, para que tenga efecto. Para
limitarla a un puerto, defínalo antes en [Puertos y lista blanca](04-puertos-y-lista-blanca.md).

> **Importante.** En la 0.1.0-beta.1, al elegir el protocolo **TCP**, los campos **Puerto
> Origen** y **Puerto Destino** aparecen con «HTTP» en lugar de «CUALQUIERA». Ponga **Puerto Origen**
> en «CUALQUIERA» (casi nunca se limita el puerto de origen) y elija el **Puerto Destino** que
> necesita antes de **Guardar**; si deja «HTTP», la regla no coincide con el tráfico real. La versión
> siguiente ya propone «CUALQUIERA».

> **Importante.** **Guardar** solo anota la regla en la lista. La regla nueva o modificada, el cambio
> de orden, el interruptor de una regla y el borrado tienen efecto en el cortafuegos hasta que usted
> pulsa **Aplicar Cambios**, el botón que aparece en la parte superior de la página después del cambio.

---

[← Anterior](02-configuraciones-avanzadas-y-certificado.md) · [Inicio](../README.md) · [Seguridad](00-seguridad.md) · [Siguiente →](04-puertos-y-lista-blanca.md)
