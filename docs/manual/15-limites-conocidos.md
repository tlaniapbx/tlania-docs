# Límites conocidos de Tlania 0.1.0-beta.2

Tlania 0.1.0-beta.2 es una **versión preliminar, no apta para producción**: sus funciones ya están
definidas, pero sigue en pruebas y corrección de errores. Esta página dice qué problemas conocidos
tiene, qué no incluye, qué no se ha podido probar y cómo se validó esta versión.

## Problemas conocidos de esta versión

| Tema | Detalle |
|---|---|
| Corte durante la instalación de la PBX en el primer arranque | Si `install_amp` se interrumpe a mitad (por ejemplo, un corte de luz), el siguiente intento falla una vez (`Unknown Setting`); el reintento siguiente termina bien. El primer arranque reintenta solo ([Primer arranque](06-primer-arranque.md)) |
| El primer arranque reintenta sin límite un paso que falla | Mientras quede un marcador en `/var/lib/tlania-firstboot/`, cada arranque reintenta el paso que falló, sin límite de intentos: la contraseña del administrador de Cyrus, la contraseña del administrador web y los scripts de base de datos que quedaron en `/var/spool/tlania-mysqldbscripts` (solo la instalación de la PBX se abandona tras 3 intentos). Si falla la creación del certificado, se avisa en la consola, pero no se reintenta. Mientras falle el paso de las contraseñas, el firewall de Tlania queda sin activar y, en una instalación desatendida, `/etc/tlania-firstboot.answers` (dueño `root`, modo `0600`, contraseñas en texto plano) sigue en el disco; se borra cuando el primer arranque termina. Para recuperarse: revise `journalctl -u tlania-firstboot` y los mensajes de la consola (tty1), corrija la causa y reinicie; el siguiente arranque completa solo lo que falta. Los scripts de base de datos se pueden reintentar con `sudo tlania-admin-passwords --apply-spool`. Cuando `/var/lib/tlania-firstboot/` queda vacío, el primer arranque terminó; solo entonces cambie las contraseñas con `sudo change-passwords` (antes, el siguiente arranque vuelve a fijar el paso pendiente) ([Primer arranque](06-primer-arranque.md#si-algo-falla)) |
| Voz de Tania (locuciones en español) | Generada con ElevenLabs con un plan de pago que permite redistribuir el audio (atribución en el paquete `tlania-sounds-es-mx`). Las locuciones `.wav` y `.sln16` del set no se incluyen; los tonos y silencios solo existen en GSM ([Primer arranque](06-primer-arranque.md#idioma)) |
| Arranque UEFI desde el CD | En el primer arranque UEFI desde el CD, el firmware a veces no lee el cargador del disco («Device Error») y el instalador no aparece. Reiniciar el equipo lo resuelve: el siguiente intento arranca normal ([Instalación desde la ISO](03-instalacion-iso.md#si-algo-falla)) |
| Instalación sin red | Si se instala con la red desactivada, el instalador no pregunta el dominio y el equipo queda como `<equipo>.localdomain` (en `/etc/hosts`, en `myhostname` de Postfix y en `/etc/mailname`). Sirve para el correo local, pero no para enviar a Internet: antes, fije el nombre completo con `sudo postconf -e myhostname=<nombre.completo>` y `sudo systemctl reload postfix` ([Correo](11-correo.md)) |
| XMPP (prosody) tras un arranque sin red | Si el equipo arranca sin red, prosody usa los servidores raíz de DNS (root hints) para resolver nombres hasta que se reinicia, porque lee la configuración de DNS una sola vez al iniciar. Afecta solo a las consultas de servidor a servidor. Cuando la red esté disponible, reinícielo con `sudo systemctl restart prosody` |
| Sin actualización en sitio | No hay actualización en sitio desde Issabel: los datos pasan con exportación e importación a un Tlania nuevo; el sistema antiguo solo se lee ([Migración](07-migracion-desde-issabel.md)) |
| Solo se migra desde Issabel 5 | Esta versión solo migra desde Issabel 5: desde la web, con su respaldo (**Sistema → Respaldar/Restaurar → Importar**, [tlania-system #44](https://github.com/tlaniapbx/tlania-system/pull/44)), o por consola con `tlania-export` y `tlania-import`. Issabel 4, Elastix, FreePBX y otros sistemas no tienen soporte. **Sistema → Respaldar/Restaurar** solo restaura respaldos de Tlania: un respaldo de Issabel 5 muestra **Importar** y uno de otro sistema aparece como «no compatible» ([Migración](07-migracion-desde-issabel.md#sistemas-de-origen), [Respaldo](08-respaldo-restauracion.md#qué-conviene-saber)) |
| Entre compilaciones beta | No se promete otra ruta de actualización que `apt full-upgrade`; una compilación beta puede exigir reinstalar ([Actualizaciones](14-actualizaciones.md)) |
| API REST (`pbxapi`) | Las escrituras (crear extensiones, troncales o rutas entrantes) fallan en PHP 8 y una extensión puede quedar a medio crear. Configure desde la interfaz web. Reparado en [tlania-framework #21](https://github.com/tlaniapbx/tlania-framework/pull/21) y presente en esta versión; esa corrección todavía no se comprobó en la central. Tras una [migración desde Issabel](07-migracion-desde-issabel.md#api-rest-pbxapi-tras-importar), la API rechazaba (403) la contraseña web de `admin` importada, porque solo validaba contra `amiadminpwd` de `/etc/tlania.conf`. Corregido en esta versión ([tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52)): `/pbxapi/authenticate` acepta también la contraseña web de `admin` (con el campo `code` si tiene doble factor) y los intentos fallidos se registran en `audit.log` para Fail2Ban; con una compilación anterior use `amiadminpwd` |
| Nombre de una ruta saliente con espacios | El **Nombre de Ruta** solo admite letras sin acento, números, guion (`-`) y guion bajo (`_`). Con un espacio o un acento aparece «El nombre de la ruta no es válido, inténtelo de nuevo» y la ruta no se guarda. Qué hacer: separe las palabras con guion bajo, por ejemplo `Celulares_y_nacionales` |
| Tonos de la línea analógica en una central actualizada | Una instalación nueva deja los tonos de México (zona `mx`) en las tarjetas analógicas; una central actualizada conserva la zona que ya tenía (en una instalada con la 0.1.0-alpha.5 o anterior, la de Estados Unidos, `us`: el tono de marcar, el de ocupado y el de llamada en espera no son los de México, aunque las llamadas funcionan). Qué hacer en una central antigua, o para usar otro país: en `/etc/dahdi/system.conf` ponga la zona en `loadzone` y `defaultzone` (`mx`, `us`, …) y aplique con `sudo dahdi_cfg -vv`; la tarjeta debe seguir en `OK`. Los tonos que genera la central (**Configuración avanzada › Tonos de indicación de país**) nacen en `mx` en las instalaciones nuevas; una central actualizada conserva su valor |
| Firmware y fondos de teléfonos | Tlania ya no incluye el firmware de los fabricantes (por ejemplo, el de los Cisco 7940/7960) ni sus fondos de pantalla ([tlania-endpointconfig2 #13](https://github.com/tlaniapbx/tlania-endpointconfig2/pull/13)). Qué hacer: descárguelos del sitio del fabricante, con su licencia, y cópielos al directorio TFTP (`/srv/tftp`). Fanvil y Grandstream anuncian el fondo solo si usted copió la imagen |
| Música en espera de ejemplo | Las tres pistas de ejemplo se reemplazaron por música de Kevin MacLeod (incompetech.com) con licencia CC BY 3.0, con los mismos nombres de archivo ([tlania-pbx #24](https://github.com/tlaniapbx/tlania-pbx/pull/24)). La atribución está en `THIRD_PARTY.md` y en `debian/copyright`. Las pistas son más largas y ocupan más espacio (unos 15 MB en total) |
| Mensajes de texto a voz y teléfonos Digium | El módulo **Mensajes de texto a voz** (`tlaniapbx-module-ttsprompts`, con el motor local Piper y sus voces de México) viene instalado en la ISO, pero el metapaquete `tlania` no lo instala: en un netinstall o en una central actualizada se instala aparte con `sudo apt install tlaniapbx-module-ttsprompts tlania-piper tlania-piper-voices-es-mx`. El módulo heredado de texto a voz (`tlaniapbx-module-tts`) ya no viene en la ISO. Los teléfonos Digium son el paquete opcional `tlaniapbx-module-digium-phones` ([tlaniaPBX #45](https://github.com/tlaniapbx/tlaniaPBX/pull/45), [tlania-distro #49](https://github.com/tlaniapbx/tlania-distro/pull/49)); con el repositorio de Tlania configurado, instálelo con `sudo apt install tlaniapbx-module-digium-phones` |
| Voces de Piper | Las voces de México que incluye Piper no tienen una procedencia limpia documentada: no documentan el permiso del hablante ni sus datos de entrenamiento. Cada voz viaja con su tarjeta del modelo (`MODEL_CARD`) |
| ElevenLabs (opcional) | Es un servicio de terceros: solo se usa si el administrador escribe su clave de API, y el texto de cada mensaje se envía a ElevenLabs al guardarlo. El uso comercial y las voces clonadas exigen un plan de pago del proveedor |
| Avisos en el diario del sistema | Sin efecto en el funcionamiento: al restaurar un respaldo queda una línea de error de `cyrus-imapd` (el motor de respaldos lo detiene a propósito); en cada arranque, un aviso de `udev` por la regla `60-dahdi.rules` del paquete DAHDI y, en el primer arranque, tres líneas `saslpasswd2 … DB_NOTFOUND` de la biblioteca Cyrus SASL; en cada recarga, avisos `Unknown signalling -1 ignored` de `chan_dahdi` |
| Texto de un mensaje de buzón de voz | El archivo de texto de cada mensaje (`msgNNNN.txt`) se crea con modo 0666: lo fija Asterisk |
| Buscador «Buscar en TLANIA» | Muestra «Grabaciones» dos veces |
| La llamada no se cuelga al usar una pasarela SIP | En una llamada que sale por una pasarela con líneas analógicas (probado con una Grandstream GXW4104), si la persona de fuera cuelga, la llamada puede seguir abierta en Tlania hasta que se cuelga del lado de la oficina. La línea de Telmex manda el ocupado en 480 + 620 Hz; la pasarela no lo reconoce si la cadencia de sus tonos está mal: en el firmware 1.4.1.5 `c=` va en unidades de 10 ms (`c=50/50`, no `c=500/500`). No es una falla de Tlania. Qué hacer: ajuste los tonos y la desconexión de la pasarela como en [Troncales, sección 6](12-troncales.md#6-colgado-de-la-línea-analógica); con esos valores el canal se cerró solo unos 11 s después de contestar, al colgar el destino (2026-12-04) |

## DAHDI en 0.1.0-beta.2

- **Tarjetas con puertos FXO.** La ISO instala `tlania-dahdi`, que trae los controladores DAHDI
  (se compilan durante la instalación, sin conexión), sus herramientas y el módulo de Asterisk. Una
  instalación nueva con una tarjeta de puertos FXO (probada con una Digium TDM410) queda configurada
  de fábrica, sin pulsar **Habilitar** ni editar archivos: se probaron una llamada saliente real y
  llamadas entrantes reales por la línea. En la llamada entrante solo se registró señal de la línea
  en los primeros 2 s: el audio en ambos sentidos no está comprobado. Los puertos FXS (extensiones
  analógicas) y las tarjetas digitales (E1/T1) no se han probado: pruebe su línea con una llamada
  antes de depender de ella.
- **Una central actualizada conserva su configuración DAHDI.** La configuración nueva solo se aplica a
  instalaciones nuevas: en una central ya instalada, los canales siguen en el contexto `from-pstn`
  después de actualizar y reiniciar (`dahdi-channels.conf` no se regenera si ya hay tramos
  configurados) y la primera troncal puede seguir atada a la ruta `9_outside`. Revise la
  configuración DAHDI en la interfaz web y esa ruta antes de conectar una línea.
- **Avisos de la tarjeta al arrancar.** Pueden aparecer avisos de interrupciones de la tarjeta («Unable
  to service card…», «Host failed to service card interrupt…»); probablemente vienen del paso directo
  PCI de la máquina virtual y no se han probado en un equipo físico.
- **La línea analógica no avisa cuándo contestan.** En cuanto termina de marcar, la central da la
  llamada por contestada: el reporte de llamadas la marca como contestada y cuenta su duración
  desde ese momento, aunque nadie conteste. Tómelo en cuenta si cobra o mide llamadas por la línea
  analógica.
- **No pulse Habilitar en *Config Hardware DAHDi*.** La ventana que abre ese módulo de la interfaz
  web ofrece habilitar la escritura de la configuración; si se acepta, sobrescribe
  `chan_dahdi.conf` y `system.conf`, de los que depende `tlania-dahdi`. Deje **Deshabilitar**.
- **El núcleo no se actualiza solo con DAHDI instalado** ([Actualizaciones](14-actualizaciones.md)).
  Para actualizarlo: `sudo apt full-upgrade`, compruebe con `sudo dkms status` que `dahdi` figura
  para el núcleo nuevo y entonces reinicie.
- Los archivos de configuración de DAHDI son de `root`: `/etc/dahdi` (salvo
  `/etc/dahdi/system.conf`), `/etc/modprobe.d/dahdi.conf` y `/etc/wanpipe`. La página DAHDI de la
  interfaz web los escribe y aplica la configuración de los puertos (`dahdi_cfg`) a través del
  asistente privilegiado de `tlania-system` (`tlania-helper dahdiconfig`), que valida cada valor. Si
  el asistente rechaza un cambio o `dahdi_cfg` falla, la página lo muestra en un aviso. Este camino de
  escritura no se ha probado con una tarjeta.
- Con Secure Boot activo, los módulos DKMS firmados localmente necesitan registrar una clave MOK.
- Alternativa: pasarelas SIP ([Troncales](12-troncales.md)).

## Sin probar

| Área | Estado |
|---|---|
| Proveedor SIP por Internet | Sin probar |
| Correo hacia Internet | Probado por SMTP remoto contra un servidor real (puerto 25 con STARTTLS y puerto 465 con TLS implícito); el puerto 465 desde la red nueva de las pruebas y el envío directo, sin relay, no se probaron ([Correo](11-correo.md)) |
| Migración desde Issabel 5 (Rocky Linux 8) | La importación de un sistema real con `tlania-export` y `tlania-import` se ensayó y se detuvo en varios pasos. Corregido en [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) y [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41), presentes en esta versión; la importación completa con esos paquetes sobre un sistema real sigue sin comprobarse. Una versión anterior sigue fallando como en el ensayo. Procedimiento y qué hacer: [Migración](07-migracion-desde-issabel.md) |
| Tarjetas DAHDI | Una tarjeta analógica de puertos FXO (TDM410) con llamadas saliente y entrantes reales; puertos FXS, tarjetas digitales y el audio en ambos sentidos de la llamada entrante, sin probar ([DAHDI en 0.1.0-beta.2](#dahdi-en-010-beta2)) |
| Teléfonos SIP físicos | Sin probar: todas las pruebas usaron teléfonos de software |
| Actualización desde una alfa | `sudo apt update && sudo apt full-upgrade`, sin probar en una máquina real |
| Voces clonadas de ElevenLabs | Sin probar con un plan que las permita (el proveedor rechazó la voz clonada con su propio mensaje) |
| Certificado de Let's Encrypt desde la interfaz web | Sin probar de punta a punta; la sección de validación por DNS (acme-dns) solo guarda la configuración ([WebRTC](13-webrtc.md#certificado)) |
| Grabación de la ISO en una memoria USB y arranque en un equipo físico | Sin probar; las pruebas de instalación se hicieron en máquinas virtuales |
| Procesador físico x86-64-v1 | Sin probar: el nivel x86-64-v1 solo se probó con una CPU emulada; el procesador físico x86-64-v2 pasó la instalación y las baterías ([Requisitos](01-requisitos.md#cpu)) |
| Instalación atendida desde la consola | Probada con la ISO de esta versión en máquinas virtuales (arranque UEFI). Si un diálogo del instalador falla, instale con el disco de respuestas ([Instalación desde la ISO](03-instalacion-iso.md)) |
| Llamadas a la red telefónica pública | Saliente y entrante por una tarjeta DAHDI probadas; saliente por una troncal IAX2 probada; por un proveedor SIP, sin probar |

## Validación de esta versión

Las pruebas se hicieron en máquinas virtuales, con ISO compiladas desde `main`, teléfonos de software
(baresip) por extensión y la interfaz web a 1440, 1366 y 390 px de ancho. La pasada final de regresión
sobre una instalación nueva de la ISO cubrió 29 pruebas: 26 funcionan, 3 con nota y 0 fallan. Incluye
llamadas internas, buzón de voz, grupos, grabación, clases de servicio, SMTP remoto, permisos, caché de
plantillas, respaldo, restauración y reinicio, y las 82 páginas de la interfaz sin errores antes y
después del reinicio. Además:

- El módulo de texto a voz: Piper sintetiza con sus voces sin conexión; con red, un mensaje guardado
  aparece en las grabaciones del sistema y se oye en una llamada. Con ElevenLabs (clave propia), la
  prueba de conexión lista las voces, una voz del catálogo guarda y se oye en una llamada, y la clave
  nunca aparece en la página.
- La línea analógica con una tarjeta TDM410, en una instalación nueva con la configuración de fábrica.
- SMTP remoto contra un servidor real, por el puerto 25 con STARTTLS y por el 465 con TLS implícito.
- Una llamada a la red pública por una troncal IAX2: saliente, contestada y registrada en el CDR.

AppArmor: el recuento de denegaciones vale en las máquinas virtuales, no dentro de un contenedor
([AppArmor](10-apparmor.md)).

| Prueba | Cómo se hizo en esta versión |
|---|---|
| Prueba de resistencia de 24 horas | El generador de llamadas SIPp (una llamada corta a la prueba de eco cada 10 segundos) corre en el mismo servidor que se prueba, no en una máquina aparte: su memoria y su CPU cuentan en las mediciones del servidor y las llamadas no pasan por la red entre dos equipos. Resultado en un sistema instalado con una compilación anterior a la beta (máquina virtual), 24 horas del 2026-11-29 17:03Z al 2026-11-30 17:03Z, con 289 muestras: 8640 de 8640 llamadas correctas y 0 fallidas; 0 unidades de systemd fallidas, 0 denegaciones de AppArmor y 0 errores fatales de PHP; el conjunto de reglas de nftables no cambió y logrotate se ejecutó. La memoria media de las últimas 6 horas frente a las horas 2 a 8 creció +0,3 % en asterisk, +6,2 % en mariadbd, 0 % en php-fpm y +3,9 % en apache2 (límite +10 % en cada uno); el aumento de mariadbd son páginas del búfer de InnoDB tocadas por los registros de llamadas (unos 4 kB por llamada, sin crecer sin llamadas), no una fuga. |
| Instalación atendida desde la consola | Ejecutada con la ISO de esta versión en máquinas virtuales (arranque UEFI) |
| Actualización con `apt` contra el repositorio publicado | Pendiente: se confirma con la publicación del repositorio |

## Componentes fuera de Tlania 0.1.0-beta.2

| Componente | Motivo |
|---|---|
| `callcenter`, `ai_assistant`, `addons`, `ledcontrol` | Fuera de alcance de esta versión |
| Tlania Meet (paquete `tlania-extras`) | Retirado del proyecto: abría las salas de videoconferencia en servidores de terceros. La ISO no lleva `tlania-extras` y el metapaquete `tlania` no depende de él; el repositorio APT lo conserva como paquete de transición, que retira Meet al actualizar una central que lo tenía ([Extras](ui/03-extras.md)) |
| Servicios en línea del proyecto original (registro, repositorio de módulos en línea, noticias) | Eliminados: Tlania no contacta servidores externos por su cuenta. Los módulos de la PBX se instalan y actualizan con `apt` |
| Perfiles de AppArmor propios | Ninguno en esta versión; AppArmor queda como lo distribuye Debian |

## Comportamientos conocidos

| Tema | Detalle |
|---|---|
| GeoIP | El filtrado por país usa una base de países en formato GeoLite2-Country. Sin clave de MaxMind, `tlania-geoip` descarga la base gratuita de DB-IP (necesita salida a Internet); con una clave en **GeoIP KEY**, la de MaxMind. Si no hay ninguna base, las reglas por país se omiten con un aviso y el resto del firewall carga ([GeoIP](09-firewall-fail2ban-portknock.md#geoip)) |
| Asterisk tras una actualización | Nunca se reinicia solo: `needrestart -b` lo informa (`NEEDRESTART-SVC: asterisk.service`) y se reinicia a mano ([Actualizaciones](14-actualizaciones.md#reiniciar-asterisk-a-mano)) |
| Filtro antispam (SpamAssassin) | Las pruebas de red vienen apagadas: el filtro no consulta listas negras DNS ni otros servicios de terceros, que recibirían datos de cada mensaje. Las reglas locales, el filtro bayesiano y la lista automática de remitentes siguen puntuando, pero se detecta menos spam. Se pueden encender ([Correo](11-correo.md#filtro-antispam-spamassassin)) |
| Desinstalar un módulo | `remove` lo quita de la interfaz y conserva sus datos; solo `purge` los borra |
| Sesión de la interfaz web | La sesión del administrador vence tras 24 minutos sin actividad (valor por defecto de PHP en Debian); después se vuelve a iniciar sesión |

## Lo que queda después de purgar Tlania

`apt-get purge` de todos los paquetes de Tlania borra los paquetes, sus archivos y los datos de
sus módulos, pero conserva a propósito los datos y las contraseñas que se crearon durante el primer
arranque o con el uso de la central: un paquete solo borra lo que él mismo creó, y una
reinstalación los vuelve a usar.

| Qué queda | Contenido |
|---|---|
| Bases de datos MariaDB `asterisk`, `asteriskcdrdb`, `roundcube`, `roundcubedb`, `meetme` | configuración de la PBX, registro de llamadas, teléfonos, correo web, conferencias |
| (La base `endpointconfig` se borra al purgar `tlania-endpointconfig2`.) | |
| Usuarios MariaDB `asteriskuser@localhost` y `roundcube@localhost` | cuentas de acceso a esas bases |
| `/etc/tlania.conf`, `/etc/amportal.conf`, `/etc/tlaniapbx.conf` | contraseñas de la instalación |
| `/etc/ssl/tlania/*` | certificado y clave del sitio HTTPS |
| `/etc/sasldb2` | cuentas de correo (SASL) |
| `/etc/asterisk`, `/var/lib/asterisk`, `/var/spool/asterisk`, `/var/log/asterisk` | configuración, grabaciones, buzones de voz y registros de Asterisk |
| Buzones de Cyrus (`/var/spool/cyrus`, `/var/lib/cyrus`) | correo de los usuarios |
| Directorios vacíos `/root/.spamassassin`, `/srv/tftp`, `/usr/share/tlania`, `/var/www/db`, `/var/www/html` | sin contenido |

Si MariaDB ya estaba detenida o se quitó en la misma desinstalación, la purga no puede borrar las
bases de los módulos: lo avisa ("database … NOT deleted") y esas bases quedan con las demás de la
tabla.

La purga con `--autoremove` quita además dos rutas del sistema base, por paquetes de Debian que
se van con Tlania: `/etc/apparmor.d/disable` (se recupera con
`sudo apt-get install --reinstall apparmor`) y `/usr/lib/firmware/regulatory.db`, que solo se usa
con Wi-Fi (`sudo apt-get install wireless-regdb`).

Para borrarlo todo (no se puede deshacer; solo si no se quiere conservar nada):

```bash
sudo mariadb -e "DROP DATABASE IF EXISTS asterisk; DROP DATABASE IF EXISTS asteriskcdrdb;
  DROP DATABASE IF EXISTS endpointconfig; DROP DATABASE IF EXISTS roundcube;
  DROP DATABASE IF EXISTS roundcubedb; DROP DATABASE IF EXISTS meetme;
  DROP USER IF EXISTS 'asteriskuser'@'localhost'; DROP USER IF EXISTS 'roundcube'@'localhost';"
sudo rm -f /etc/tlania.conf /etc/amportal.conf /etc/tlaniapbx.conf /etc/sasldb2
sudo rm -rf /etc/ssl/tlania /etc/asterisk /var/lib/asterisk /var/spool/asterisk /var/log/asterisk \
  /var/spool/cyrus /var/lib/cyrus
```
