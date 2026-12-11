<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# IVR (menú de voz)

**Para qué sirve.** El IVR es el menú de voz que atiende la llamada y ofrece opciones: «Para ventas
marque 1, para soporte marque 2». Así el cliente llega solo al área correcta y la recepción recibe
menos llamadas que transferir.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › IVR.

## Paso a paso: menú «Para ventas marque 1…»

En el ejemplo, el menú es el de la [sucursal](../00-antes-de-empezar/02-oficina-de-ejemplo.md#la-sucursal).
Antes, suba el mensaje del menú en [Grabaciones del sistema](05-grabaciones-del-sistema.md). Después
entre a **PBX › Configuración PBX › Aplicaciones › IVR**.

### Paso 1. Nombre y mensaje

![Nombre y anuncio del IVR](../img/pasos/ivr-01-nombre-y-anuncio.png)

1. **Nombre.** Escriba «Menú principal». En **Descripción** puede poner una nota para usted.
2. **Anuncio.** Elija `bienvenida`: es lo que oye quien llama («Para ventas marque 1…»).

### Paso 2. Si se equivoca o no marca nada

![Destino inválido y por tiempo excedido](../img/pasos/ivr-02-invalido-y-tiempo.png)

1. **Destino Inválido.** Elija **Grupos de extensiones** › **Sonar todos <600>**. Ahí va quien marca
   una opción que no existe: con **Reintentos Inválidos** en 3, al cuarto intento.
2. **Destino Tiempo Excedido.** Elija lo mismo. Ahí va quien no marca nada. Así nadie se queda sin
   atender.

### Paso 3. Las opciones del menú

Pulse dos veces **Añadir Opción** para tener tres renglones y llénelos:

![Entradas del IVR](../img/pasos/ivr-03-opciones.png)

1. **Opción 1.** Escriba `1` y elija **Extensiones** › **<202> Ventas sucursal**.
2. **Opción 2.** Escriba `2` y elija **Extensiones** › **<203> Soporte sucursal**. Si tiene una
   [cola](11-colas.md) de soporte, elija **Colas** y la cola.
3. **Opción 0.** Escriba `0` y elija **Grupos de extensiones** › **Sonar todos <600>**.
4. **Enviar.** Pulse **Enviar** y después **Aplicar Cambios**.

![IVR creado](../img/pasos/ivr-05-aplicado.png)

1. **Menú principal.** El IVR ya está en la lista.

## Paso a paso: un submenú

Un IVR puede mandar a otro IVR. En el ejemplo, la opción 3 del «Menú principal» lleva al «Menú
ventas», que tiene su propio mensaje y una opción para regresar.

Cree el segundo IVR igual que el primero, con el nombre «Menú ventas» y el anuncio `menu-ventas`, y
llene sus opciones:

![Opciones del submenú](../img/pasos/ivr-06-submenu.png)

1. **Opción 1.** Escriba `1` y elija **Extensiones** › **<202> Ventas sucursal**.
2. **Opción 9.** Escriba `9` y elija **IVR** › «Menú principal»: así quien llama puede regresar al
   menú anterior.

Pulse **Enviar**. Después abra «Menú principal», añada la opción que lleva al submenú y pulse
**Enviar** y **Aplicar Cambios**:

![Opción 3 del menú principal](../img/pasos/ivr-07-opcion-3.png)

1. **Opción 3.** Escriba `3` y elija **IVR** › «Menú ventas».
2. **Opción 9.** En el ejemplo, la opción 9 lleva al [directorio](13-directorio.md).

## Cómo comprobar que funciona

Llame a la ruta entrante que manda al menú. En el laboratorio se comprobó con llamadas de prueba:

- Al marcar `1` sonó la 202; al marcar `2`, la 203; al marcar `0`, las tres del grupo «Sonar todos».
- Al marcar `3` se oyó el mensaje del «Menú ventas»; ahí `1` llevó a la 202 y `9` regresó al
  «Menú principal».
- Al marcar una opción que no existe (`7`), el menú pidió otra opción; al cuarto `7` (el primero y 3
  reintentos) la llamada pasó al grupo «Sonar todos». Sin marcar nada pasó lo mismo al agotar los
  reintentos por tiempo excedido.
- Con **Marcado Directo** en «Deshabilitado», marcar una extensión (`203`) no funciona; con
  «Habilitado», sí.

## Las opciones de la pantalla

![IVR (menú de voz), parte 1](../img/pbx/ivr-01.png)

1. **Nombre.** El nombre del menú, por ejemplo «Menú principal».
2. **Descripción.** Una nota para recordar para qué es este menú.
3. **Anuncio.** La grabación que se reproduce al entrar al menú, con las opciones.
4. **Marcado Directo.** Si está activado, quien llama puede marcar directamente el número de una
   extensión durante el menú. «Deshabilitado» impide marcar extensiones; actívelo solo si quiere que
   los clientes marquen extensiones que ya conocen.
5. **Tiempo de espera.** Segundos que el menú espera a que el cliente pulse una tecla. Lo habitual es
   10.
6. **Reintentos Inválidos.** Cuántas veces se deja intentar de nuevo si el cliente pulsa una opción
   que no existe. Lo habitual es 3.
7. **Grabación de reintento inválido.** Mensaje que se reproduce cuando la opción no existe, antes de
   volver a intentarlo. Normalmente se deja «Por defecto».
8. **Repetir Anuncio por opción Inválida.** Si se activa, tras el mensaje de opción inválida se repite
   el menú completo. Recomendado.
9. **Retornar por opción Inválida.** Si este menú se llegó desde otro menú (un menú «padre»), vuelve
   a ese menú en lugar de ir al destino inválido. Puede dar resultados raros si hay varios menús en
   cadena. Normalmente se deja apagado.
10. **Grabación opción inválida.** Mensaje que se reproduce antes de enviar al cliente al destino
    alternativo, cuando se agotaron los intentos o marcó 0. Normalmente se deja «Por defecto».
11. **Destino Inválido.** A dónde va la llamada cuando se agotan los intentos con opciones inválidas.
    Conviene poner recepción o un grupo que suene en varios teléfonos, como «Sonar todos».
12. **Reintentos Tiempo Excedido.** Cuántas veces se vuelve a intentar si el cliente no pulsa nada.
    Lo habitual es 3.
13. **Grabación Reintento por Tiempo Excedido.** Mensaje que se reproduce cuando el cliente no marcó
    nada, antes de volver a intentarlo. Normalmente se deja «Por defecto».
14. **Repetir Anuncio por tiempo excedido.** Si se activa, tras ese mensaje se repite el menú
    completo. Recomendado.
15. **Retornar por tiempo excedido.** Igual que el punto 9, pero cuando el cliente no marca nada.
    Normalmente se deja apagado.
16. **Grabación por Tiempo Excedido.** Mensaje que se reproduce antes de enviar al cliente al destino
    alternativo porque no marcó nada. Normalmente se deja «Por defecto».
17. **Destino Tiempo Excedido.** A dónde va la llamada si el cliente nunca marca. Conviene poner
    recepción: muchas personas mayores esperan a que las atiendan sin marcar.
18. **Retornar al IVR luego de Buzón de Voz.** Si se activa, después de dejar un mensaje en un buzón,
    el cliente vuelve a este menú. Normalmente se deja apagado.

![IVR (menú de voz), parte 2](../img/pbx/ivr-02.png)

1. **Entradas del IVR.** Cada fila es una opción del menú. En «dígitos presionados» escriba la tecla
   (por ejemplo `1`). En la lista elija el destino de esa tecla. El interruptor **Retorno** hace que la
   opción vuelva al menú padre, si se llegó desde otro menú. El campo «palabra hablada» (columna «Hablado»)
   siempre se ve, pero solo sirve si la central tiene reconocimiento de voz; si no, déjelo vacío.
   Permite que el cliente diga una palabra en lugar de pulsar la tecla. El botón rojo borra la fila.

---

[← Anterior](02-rutas-entrantes.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](04-anuncios.md)
