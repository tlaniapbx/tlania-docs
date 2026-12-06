<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Seguridad

Este capítulo describe el menú **Seguridad** de la interfaz web: la auditoría de accesos, las revisiones de contraseñas, el certificado HTTPS, el cortafuegos con su golpeo de puertos y GeoIP, y Fail2Ban. En cada figura, los recuadros rojos numerados señalan los controles que explica la lista que está debajo; los números coinciden.

> Todas las pruebas de este capítulo se hicieron en una central de laboratorio. Las direcciones IP de las figuras están enmascaradas.

## Auditoría

Menú: **Seguridad ▸ Auditoría**

Registro de los accesos a la interfaz web: quién entró, cuándo y qué páginas visitó. Sirve para detectar accesos que usted no reconoce.

![Auditoría](../img/ui/seguridad/01-auditoria.png)

1. **Muestra u oculta el filtro por fecha y cadena de búsqueda.**
2. **Descarga el registro de auditoría.**
3. **Número de página que se muestra.**
4. **Columnas: fecha, tipo, usuario y mensaje.**

Por defecto muestra el día de hoy. Use el filtro (1) para elegir otra fecha o para escribir una cadena de búsqueda (el filtro tiene los campos *Fecha* y *Cadena de Búsqueda*; no hay filtro por tipo ni por usuario). Con (3) avanza entre páginas y con (2) descarga el resultado.

> **Nota.** Cada visita a una página genera un renglón, así que el registro crece rápido. Las direcciones IP aparecen enmascaradas en las figuras de este manual.

## Claves débiles

Menú: **Seguridad ▸ Claves Débiles**

Revisa las extensiones de la central (los dispositivos SIP e IAX) y señala las que usan una contraseña débil, fácil de adivinar.

![Claves débiles](../img/ui/seguridad/02-claves-debiles.png)

1. **Filtra la lista por extensión.**
2. **Descarga la lista de extensiones con clave débil.**
3. **Extensiones cuya contraseña es débil y su estado.**

Abre la página: la lista (3) muestra cada extensión con su descripción y estado. El filtro (1) solo busca por extensión (no tiene fecha, a diferencia del de la auditoría); la descarga (2) funciona igual que en la auditoría. Corrige las contraseñas desde el módulo de extensiones de la PBX.

> **Nota.** Una lista vacía significa que no se encontró ninguna contraseña débil.

## Configuraciones avanzadas

Menú: **Seguridad ▸ Configuraciones Avanzadas**

Opciones de seguridad que cambian la forma de acceder a la central y la contraseña de la base de datos y de la administración web.

![Configuraciones avanzadas](../img/ui/seguridad/03-configuraciones-avanzadas.png)

1. **Guarda los cambios de esta página.**
2. **Habilita el acceso directo y las llamadas SIP anónimas.**
3. **Nueva contraseña de la base de datos y de la administración web.**
4. **Confirmación de la contraseña.**

Active o desactive las opciones del bloque (2) y pulse Guardar (1). Para cambiar la contraseña escriba la nueva en (3) y repítala en (4): si no coinciden, la página muestra un aviso y no cambia nada.

> **Nota.** La contraseña se usa a la vez para la base de datos y para la administración web de la PBX; cámbiela solo cuando tenga la nueva anotada. Con PJSIP la opción de llamadas SIP anónimas no aplica y la página lo indica.

## Certificado HTTPS (Let's Encrypt)

Menú: **Seguridad ▸ Certificado HTTPS (Let's Encrypt)**

Solicita y renueva el certificado HTTPS de la central con Let's Encrypt.

![Certificado HTTPS (Let's Encrypt)](../img/ui/seguridad/04-certificado-https.png)

1. **Aviso: se debe entrar por un nombre de dominio válido, no por la dirección IP.** Let's Encrypt valida el nombre de dominio, así que para instalar el certificado entre a la interfaz por ese nombre.

Debajo del aviso está **Instalar certificado nuevo de Let's Encrypt**: escriba el **Dominio** y el **Email** y pulse **Instalar**. Si marca **Certificado de Pruebas**, Let's Encrypt emite uno de prueba que los navegadores no reconocen.

Más abajo está el asistente **Configurar la validación del certificado por DNS (DNS-01 con acme-dns)**, en tres pasos: dominio e IP de la central (con **Comprobar registro A**), cuenta de acme-dns y registro CNAME `_acme-challenge` (con **Comprobar CNAME**), y correo, prueba y avisos por Telegram. El asistente solo guarda la configuración, no pide certificados, y funciona aunque haya entrado por la dirección IP.

**Renovación automática.** Los certificados de Let's Encrypt vencen a los 90 días. Una vez emitido el primero, la tarea
diaria `renewssl` (en `/etc/cron.daily/`) ejecuta `certbot renew`, que solo renueva el certificado cuando está por
vencer, y copia el certificado vigente al archivo que usa Asterisk para TLS y para los teléfonos web (WSS). Mientras no
se haya pedido un certificado desde esta página o no esté instalado el paquete `certbot` (lo recomienda
`tlania-security`), la tarea no hace nada. Si la renovación falla, la central sigue usando el certificado anterior hasta
que venza; el motivo aparece al ejecutar como root la misma tarea, `/etc/cron.daily/renewssl`, sin redirigir su salida
de error.

<!-- CAPTURA PENDIENTE: Certificado HTTPS entrando por un nombre de dominio, con el formulario de correo y dominio (S4) -->

## Reglas del cortafuegos

Menú: **Seguridad ▸ Cortafuegos ▸ Reglas del Cortafuegos**

Lista de reglas del cortafuegos que filtran el tráfico de la central: qué se acepta, qué se descarta y desde dónde.

![Reglas del cortafuegos](../img/ui/seguridad/05-reglas-cortafuegos.png)

1. **Borra las reglas marcadas.**
2. **Apaga o enciende el cortafuegos completo.**
3. **Abre el formulario para crear una regla.**
4. **Columnas: tráfico, objetivo, interfaz, origen, destino, protocolo y detalles.**
5. **Activa o desactiva esta regla.**
6. **Edita esta regla.**

Cada renglón es una regla: se evalúan en orden de arriba abajo. Con (5) se activa o desactiva una regla sin borrarla; con (6) se edita; con (3) se crea una nueva. Marque las casillas y pulse (1) para borrar varias. El botón (2) apaga o enciende todo el cortafuegos.

> **Nota.** Apagar el cortafuegos deja la central sin filtro: hágalo solo en una red de confianza. Una regla nueva se coloca antes de la regla final que descarta o rechaza el resto, para que tenga efecto. «Guardar» solo anota la regla en la lista: la regla nueva o modificada, el cambio de orden, el interruptor de una regla y el borrado entran al cortafuegos al pulsar **Aplicar Cambios**, el botón que aparece en la parte superior de la página después del cambio.

## Nueva regla

Menú: **Seguridad ▸ Cortafuegos ▸ Reglas del Cortafuegos ▸ Nueva Regla**

Formulario para crear o editar una regla del cortafuegos.

![Nueva regla](../img/ui/seguridad/06-regla-nueva.png)

1. **Sentido del tráfico: entrada, salida o a través.**
2. **Interfaz de entrada.**
3. **Dirección de origen.**
4. **Máscara de origen.**
5. **Protocolo: todos, TCP, UDP, ICMP, IP, estado o GeoIP.**
6. **Acción: aceptar, descartar o rechazar.**
7. **Guarda la regla.**
8. **Cierra el formulario sin guardar.**

Elija el sentido del tráfico (1) y la interfaz (2), la dirección y la máscara de origen (3, 4) y de destino, el protocolo (5) y la acción (6). Según el protocolo aparecen más campos (puertos, tipo ICMP, estado o países). Pulse Guardar (7) o Cancelar (8).

> **Nota.** Para una regla de un solo equipo use la máscara `32`; `0.0.0.0` con máscara `0` significa cualquier dirección. Para limitar una regla a un puerto, defínalo antes en *Definir puertos*.

## Definir puertos

Menú: **Seguridad ▸ Cortafuegos ▸ Definir Puertos**

Define puertos con nombre (por ejemplo HTTP, SIP o un rango de RTP) para usarlos después en las reglas.

![Definir puertos](../img/ui/seguridad/07-definir-puertos.png)

1. **Define un puerto o un rango con nombre.**
2. **Elimina los puertos marcados.**
3. **Filtra la lista de puertos.**
4. **Página de la lista (hay más de una).**
5. **Muestra el detalle de este puerto.**

Pulse (1) para definir un puerto nuevo, marque los que sobran y pulse (2) para eliminarlos. La lista tiene más de una página (4). El enlace (5) muestra el detalle.

> **Nota.** Un puerto que una regla está usando no debe eliminarse.

## Definir un puerto

Menú: **Seguridad ▸ Cortafuegos ▸ Definir Puertos ▸ Definir Puerto**

Formulario para definir un puerto o un rango de puertos.

![Definir un puerto](../img/ui/seguridad/08-puerto-nuevo.png)

1. **Nombre del puerto.**
2. **Puerto o inicio del rango.**
3. **Fin del rango (opcional).**
4. **Comentario.**
5. **Guarda el puerto.**
6. **Vuelve sin guardar.**

Escriba el nombre (1), elija el protocolo, el puerto (2) y, si es un rango, el último puerto (3). Añada un comentario (4) y pulse Guardar (5).

> **Nota.** El puerto nuevo aparece en la última página de la lista.

## Lista blanca

Menú: **Seguridad ▸ Cortafuegos ▸ Lista Blanca**

Direcciones IP que el cortafuegos nunca bloquea.

![Lista blanca](../img/ui/seguridad/09-lista-blanca.png)

1. **Agrega una dirección IP que el cortafuegos nunca bloquea.**
2. **Quita las direcciones marcadas.**
3. **Direcciones de la lista blanca y su nota.**

Pulse (1) para agregar una dirección; marque las que quiera quitar y pulse (2). La tabla (3) muestra cada dirección y su nota.

> **Nota.** Agregue aquí la dirección desde la que administra la central.

## Agregar una dirección a la lista blanca

Menú: **Seguridad ▸ Cortafuegos ▸ Lista Blanca ▸ Agregar**

Formulario para agregar una dirección a la lista blanca.

![Agregar una dirección a la lista blanca](../img/ui/seguridad/10-ip-nueva.png)

1. **Dirección IP que se debe permitir siempre.**
2. **Nota para recordar el motivo.**
3. **Guarda la dirección.**
4. **Vuelve sin guardar.**

Escriba la dirección (1) y una nota (2) para recordar por qué está permitida, y pulse Guardar (3).

> **Nota.** Si escribe algo que no es una dirección IP o una red válida, la página muestra un aviso de validación y no guarda nada.

## Interfaces del golpeo de puertos

Menú: **Seguridad ▸ Cortafuegos ▸ Interfaces Golpeo de Puertos**

El golpeo de puertos (port knocking) oculta un puerto hasta que un usuario autorizado envía un «toque» cifrado con su usuario y su clave; si es válido, el cortafuegos le abre paso a su dirección. Esta página lista las interfaces donde está activo.

![Interfaces del golpeo de puertos](../img/ui/seguridad/11-golpeo-interfaces.png)

1. **Quita la protección de la interfaz marcada.**
2. **Interfaz, protección y puerto que se debe tocar.**

Marque una interfaz protegida y pulse (1) para quitarle la protección. La tabla (2) muestra la interfaz, su protección y el puerto que se debe tocar.

> **Nota.** No active el golpeo en los puertos de la interfaz web ni de SSH desde los que administra la central.

## Usuarios del golpeo de puertos

Menú: **Seguridad ▸ Cortafuegos ▸ Usuarios Golpeo de Puertos**

Usuarios autorizados para abrir puertos mediante golpeo de puertos.

![Usuarios del golpeo de puertos](../img/ui/seguridad/12-golpeo-usuarios.png)

1. **Revoca las autorizaciones marcadas.**
2. **Autoriza a un usuario nuevo.**
3. **Usuarios y puertos que tienen autorizados.**

Pulse (2) para autorizar a un usuario; marque los existentes y pulse (1) para revocarles la autorización. La tabla (3) muestra sus puertos.

## Autorizar un usuario

Menú: **Seguridad ▸ Cortafuegos ▸ Usuarios Golpeo de Puertos ▸ Autorizar nuevo usuario**

Formulario para autorizar a un usuario y elegir los puertos que puede abrir.

![Autorizar un usuario](../img/ui/seguridad/13-golpeo-usuario-nuevo.png)

1. **Marca cada puerto que el usuario puede abrir.**
2. **Aplica los cambios.**

Elija el usuario, marque cada puerto que podrá abrir (1) y pulse Aplicar cambios (2).

> **Nota.** La lista incluye a los usuarios de la central, tengan o no autorización; los que ya la tienen siguen apareciendo.

## Clave de GeoIP

Menú: **Seguridad ▸ Cortafuegos ▸ Clave de GeoIP**

Guarda, si se quiere, una clave de licencia de MaxMind para las reglas por país y el mapa de GeoIP. Sin clave, la
central usa los datos gratuitos de DB-IP.

![Clave de GeoIP](../img/ui/seguridad/14-geoip-clave.png)

1. **Clave de licencia obtenida en maxmind.com.**
2. **Guarda la clave.**

Para usar MaxMind, obtenga una clave gratuita en su sitio, péguela en (1) y pulse Guardar (2). Si pulsa Guardar con la
clave vacía, la página muestra *Error de Validación: Clave de licencia no válida*, como en la figura; no hace falta
guardar nada para que GeoIP funcione.

**De dónde salen los datos.** La clave ya no es obligatoria. El servicio `tlania-geoip-update` (paquete
`tlania-geoip`) descarga los datos de países unos 10 minutos después del arranque y después una vez al día. Si hay una
clave de MaxMind guardada, usa GeoLite2 de MaxMind; si no la hay, o si la descarga de MaxMind falla, usa la base
gratuita sin clave «IP to Country Lite» de DB-IP (licencia CC BY 4.0). La central necesita salida a internet para
descargarlos; si falla, el motivo queda en `journalctl -u tlania-geoip-update.service` y como notificación de Tlania.

<!-- CAPTURA PENDIENTE: Clave de GeoIP con el menú renombrado (S4) -->

## Mapa de GeoIP

Menú: **Seguridad ▸ Cortafuegos ▸ Mapa GeoIP**

Mapa de los países desde los que llegan conexiones a la central.

![Mapa de GeoIP](../img/ui/seguridad/15-geoip-mapa.png)

1. **Sin datos GeoIP no hay mapa.** Mientras los datos de países no se han descargado, la página avisa *Datos GeoIP no instalados: las reglas por país no se aplican hasta que estén disponibles los datos GeoLite2 de países*, con un enlace a la página de la clave.

En una central nueva con salida a internet, los datos llegan solos unos minutos después del arranque, sin clave (véase
*De dónde salen los datos* en [Clave de GeoIP](#clave-de-geoip)); después de eso el mapa aparece.

![Mapa de GeoIP con datos de DB-IP](../img/ui/seguridad/16-geoip-mapa-datos.png)

1. **Mapa.** Con los datos de países ya descargados, el mapa mundial aparece con sus fronteras; se puede acercar y alejar con los botones de la esquina.
2. **Leyenda.** «Atacantes bloqueados por Fail2ban»: los países de donde vienen los bloqueos se marcan con ese color.

> **Nota.** En la versión 0.1.0-alpha.4, sin la clave de GeoIP, la página mostraba un panel vacío, sin mapa ni mensaje (falla SEG-006, reparada).

## Administrador de Fail2Ban

Menú: **Seguridad ▸ Fail2Ban ▸ Administrador**

Fail2Ban bloquea durante un tiempo las direcciones que fallan demasiadas veces al entrar. Esta página administra sus jaulas (jails).

![Administrador de Fail2Ban](../img/ui/seguridad/16-fail2ban-administrador.png)

1. **Apaga o enciende Fail2Ban.**
2. **Jaula, intentos fallidos, tiempo de bloqueo, lista blanca y estado.**
3. **Muestra el detalle de la jaula.**

El botón (1) apaga o enciende Fail2Ban. La tabla (2) agrupa las jaulas en asterisk, sshd, postfix, apache y cyrus; cada fila muestra sus jaulas (por ejemplo `apache-auth` o `postfix-sasl`). Con (3) abre el detalle de una jaula.

> **Nota (falla SEG-005, reparada).** La lista blanca de fábrica contiene `127.0.0.1` y `::1`. Las redes privadas a las
> que está conectado el servidor se agregan al instalar o actualizar el paquete `tlania-security` y, en una central
> instalada desde la ISO, en el primer arranque ([tlania-firstboot #18](https://github.com/tlaniapbx/tlania-firstboot/pull/18)). Si administra la central desde fuera de esas redes, agregue
> su dirección a la lista blanca de cada jaula desde *Modificar*, para no bloquearse al equivocar la contraseña.

## Detalle de una jaula de Fail2Ban

Menú: **Seguridad ▸ Fail2Ban ▸ Administrador ▸ Ver**

Detalle de una jaula de Fail2Ban. Al abrirlo con *Ver* los campos se muestran deshabilitados aunque en el tema se vean como editables; para cambiarlos pulse *Modificar*.

![Detalle de una jaula de Fail2Ban](../img/ui/seguridad/18-fail2ban-carcel.png)

1. **Número de intentos fallidos antes de bloquear.**
2. **Horas que dura el bloqueo.**
3. **Direcciones que esta jaula nunca bloquea (lista blanca).**
4. **Indica si la jaula está activada.**
5. **Modificar.** Abre la edición de la jaula; después aparecen *Guardar* (guarda los cambios) y *Cancelar* (los descarta).

Cambie el número de intentos fallidos (1) y las horas de bloqueo (2), agregue a la lista blanca (3) las direcciones que nunca deben bloquearse y pulse Modificar (5) para editar, y después Guardar (el aviso es *Modificado correctamente*); Cancelar descarta los cambios. La casilla (4) muestra si la jaula está activada.

> **Nota.** Una jaula con pocos intentos y muchas horas de bloqueo es más estricta, pero bloquea antes a un administrador que se equivoca de contraseña.

## IPs bloqueadas

Menú: **Seguridad ▸ Fail2Ban ▸ IPs Bloqueadas**

Direcciones que Fail2Ban tiene bloqueadas en este momento.

![IPs bloqueadas](../img/ui/seguridad/17-fail2ban-bloqueadas.png)

1. **Desbloquea las direcciones marcadas.**
2. **Jaula, dirección y país de cada IP bloqueada.**

Marque las direcciones que quiera liberar y pulse (1); la página pide confirmación. La tabla (2) muestra la jaula, la dirección y el país.

> **Nota.** Si se bloquea a sí mismo, otro administrador (o la consola del servidor) puede liberarlo desde aquí.

## Cómo se probó

El resultado de cada función probada, página por página, está en [pruebas/seguridad.md](pruebas/seguridad.md). Lo que falló, con su causa y su estado de reparación, está en [fallas/seguridad.md](fallas/seguridad.md).
