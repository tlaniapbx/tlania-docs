# Primer arranque y primer acceso

En el primer arranque, antes de la pantalla de login, Tlania pide sus contraseñas en la consola
(`tty1`), termina la instalación de la PBX, crea el certificado del equipo y activa su firewall. No
hay contraseñas predeterminadas: hasta completar este paso nadie puede entrar a la interfaz web.

## Ruta rápida

1. Encienda el equipo recién instalado. En la consola (`tty1`) aparece primero
   `Installing TlaniaPBX, please wait...`: Tlania instala los módulos de la PBX (el `install_amp`
   diferido), sin conexión a Internet.
2. Después aparecen los diálogos **Tlania password configuration** (en inglés, *Screen 1 of 4* a
   *4 of 4*): escriba dos veces la **contraseña de `root` de MariaDB** y dos veces la del
   **usuario web `admin`**.
3. Elija el idioma de la PBX si se le pregunta (viene propuesto el español; `Enter` lo acepta). El
   canal SIP es siempre PJSIP, así que no hay que elegir controlador. Espere a que termine: Tlania
   aplica las contraseñas, crea el certificado, carga el firewall y reinicia Asterisk.
   El primer arranque no sigue hasta que responda: mientras tanto `systemctl is-system-running` dice `starting`
   (la interfaz web ya funciona, pero los módulos no se terminan de cargar). Con `Enter` sigue en unos 30 segundos.
4. La consola muestra el nombre y la versión del producto (por ejemplo,
   `Tlania PBX 0.1.0 alpha.4 (basada en Issabel) - tlania`), la dirección de la interfaz web
   (`Interfaz web: https://<servidor>/`) y el indicador `tlania login:`.
5. En un navegador, abra esa dirección y entre con el usuario `admin` y la contraseña que acaba de
   escribir. Acepte el certificado: es autofirmado y se genera en cada equipo (abajo).

## Las contraseñas

| Contraseña | Para qué sirve |
|---|---|
| `root` del sistema | Entrar al sistema operativo (consola, SSH). Se fija en el instalador |
| `root` de MariaDB | Administración de la base de datos; Tlania la guarda en `/etc/tlania.conf` (modo 0600) |
| `admin` (web) | Interfaz web de Tlania; también la usan el administrador de la PBX y la AMI de Asterisk |

- Solo se aceptan letras, números, espacios y `.@=_!-`. Se rechazan las contraseñas vacías y las
  de diccionario.
- En Debian, `root` de MariaDB conserva además el acceso por el socket local: Tlania fija la
  contraseña con `ALTER USER … IDENTIFIED VIA unix_socket OR mysql_native_password`.
- La contraseña web se guarda con un hash PBKDF2-SHA256 con sal.

## Sin consola: archivo de respuestas

Para instalaciones automatizadas, cree antes del primer arranque el archivo
`/etc/tlania-firstboot.answers` (dueño `root`, modo `0600`) con dos líneas:

```text
TLANIA_MARIADB_PASSWORD=<contraseña-mariadb>
TLANIA_ADMIN_PASSWORD=<contraseña-admin>
```

- El archivo **se conserva hasta que el primer arranque termina** y se borra entonces. Si falla un
  paso o se corta la luz en medio de la instalación de la PBX, el siguiente arranque continúa solo,
  con las mismas respuestas.
- Las contraseñas nunca van en la línea de comandos ni en el journal.
- Un archivo con otro dueño o modo, o incompleto, se borra sin usarse y se muestran los diálogos.
  Tampoco se acepta un enlace simbólico. Solo se leen las dos líneas de arriba; las demás se
  ignoran y un fin de línea de Windows (`\r`) no estorba.

También se pueden fijar sin terminal, desde el entorno del proceso (las dos variables de arriba):

```sh
tlania-admin-passwords --cli init
```

## Cambiar las contraseñas después

Para cambiar más tarde la contraseña de `root` de MariaDB y la del usuario web `admin`, ejecute
como `root`:

```sh
change-passwords
```

`change-passwords` abre los mismos diálogos que el primer arranque (es `tlania-admin-passwords
--change`). Junto con las dos contraseñas se actualizan las que dependen de ellas: la del gestor
de Asterisk (AMI), la del usuario de base de datos de la PBX y la del administrador de Cyrus. Todas
quedan en `/etc/tlania.conf` (solo `root`, modo `0600`). Úselo solo con el primer arranque
terminado.

<!-- CAPTURA PENDIENTE: diálogo de change-passwords en la consola, con los campos vacíos (S4) -->

`tlania-admin-passwords` es la herramienta que hace el trabajo (`man tlania-admin-passwords`):

| Opción | Qué hace |
|---|---|
| `--init` | Primer arranque con diálogos: ejecuta el `install_amp` diferido, aplica el SQL en cola de `/var/spool/tlania-mysqldbscripts`, crea el certificado y fija las dos contraseñas. Los pasos posteriores a la contraseña de MariaDB (Cyrus, certificado, web) se anotan en `/var/lib/tlania-firstboot/init-steps`; si uno falla, la siguiente ejecución completa solo los que faltan, sin volver a cambiar la contraseña de MariaDB. No hace nada si todo está hecho |
| `--change` | Cambia las contraseñas de un sistema ya configurado, con diálogos (lo que ejecuta `change-passwords`) |
| `--cli init`, `--cli change` | Lo mismo sin diálogos. Las contraseñas se leen de las variables `TLANIA_MARIADB_PASSWORD` y `TLANIA_ADMIN_PASSWORD`. También admite las dos contraseñas como argumentos, pero así se verían en la lista de procesos: use las variables |
| `--apply-spool` | Ejecuta sin diálogos los scripts SQL que quedaron en `/var/spool/tlania-mysqldbscripts`. El primer arranque lo usa mientras exista `/var/lib/tlania-firstboot/spool-pending`. Termina con 0 y borra esa marca si todos se aplicaron; si no, la conserva y termina con 1 |
| `--ensure-jwt-secret` | Crea el secreto JWT de la API de la PBX si falta |
| `--drop-implicit-remote-root` | Borra la cuenta `root@'%'` de MariaDB que dejaban versiones anteriores |

Termina con 0 si todo salió bien (con `--init`, también cuando ya no quedaba nada por hacer) y con
1 ante cualquier fallo; el motivo se escribe en la salida de error.

## Qué hace el primer arranque

El servicio `tlania-firstboot` solo corre mientras quede trabajo pendiente. Cada paso tiene su
marcador y lo conserva hasta terminar bien, así un arranque posterior reintenta solo el paso que
falló (nunca vuelve a pedir contraseñas ya fijadas).

| Marcador | Paso pendiente |
|---|---|
| `/var/lib/tlania-firstboot/pending` | Contraseñas sin definir |
| `/var/lib/tlania-firstboot/firewall-pending` | Activar el firewall de Tlania |
| `/installamp` | Instalar los módulos de la PBX (`install_amp`) |

- **Instalación de la PBX:** si `install_amp` falla, no se fijan las contraseñas y se reintenta en
  el siguiente arranque. Tras 3 fallos (contador
  `/var/lib/tlania-firstboot/installamp-attempts`) ya no se reintenta solo.
- **Asterisk** se reinicia después de instalar la PBX, para cargar la configuración generada.
- **Firewall:** se carga la tabla nftables `inet tlania`. Mientras carga, una tabla temporal
  (`inet tlania_firstboot_guard`) solo deja pasar el tráfico ya establecido y el local; esa tabla
  se quita siempre, también si la carga falla. Detalles en
  [Firewall](09-firewall-fail2ban-portknock.md).
- **Fail2Ban:** se inicia el servicio, pero en esta versión no se agregan las redes locales a las
  listas blancas (`ignoreip`) de los jails; tras instalar desde la ISO quedan `127.0.0.1 ::1`
  (falla conocida, regresión de SEG-005 del [registro de fallas](ui/FALLAS.md)). Con la red ya
  configurada, ejecute como `root` `/usr/share/tlania/privileged/fb_client localnets`, que agrega
  las redes privadas de las interfaces a los jails con la lista de fábrica (también `sshd`) y
  recarga Fail2Ban.

## El certificado

El primer arranque crea una sola vez el par TLS del equipo:

| Archivo | Contenido |
|---|---|
| `/etc/ssl/tlania/tlania.crt` | Certificado autofirmado, con `subjectAltName` `DNS:<nombre del equipo>` y uso de servidor y cliente |
| `/etc/ssl/tlania/tlania.key` | Clave privada, modo `0640`, dueño `root:ssl-cert` |

El certificado no viene en la ISO: dos instalaciones nunca lo comparten. Al crearlo se habilita el
sitio HTTPS de Tlania (`tlania-ssl`) y se recarga Apache (`apache2`). Si el par ya existe, no se
toca.

Lo crea el script `/usr/libexec/tlania-firstboot/generate_self_signed.sh`:

- Clave RSA de 2048 bits y certificado SHA-256 válido por **824 días**, con uso de servidor y
  cliente (`extendedKeyUsage = serverAuth,clientAuth`).
- El nombre del certificado es el del equipo (`hostname`). Si el nombre completo (`hostname -f`) es
  distinto, se agrega como segundo `DNS:`. Un nombre vacío o de más de 59 caracteres se sustituye
  por `localhost.localdomain`.
- Necesita el grupo `ssl-cert` (paquete `ssl-cert`); sin él no crea nada.
- Códigos de salida: 0 bien (o el par ya existía), 1 no pudo crear el par, 2 falta la capa de
  plataforma de Tlania, 3 el par se creó pero no se pudo habilitar el sitio o recargar Apache.

Para **crear otro certificado** (por ejemplo, tras cambiar el nombre del equipo o cuando venza),
aparte el par actual y ejecute el script como `root`:

```sh
mv /etc/ssl/tlania/tlania.crt /etc/ssl/tlania/tlania.crt.old
mv /etc/ssl/tlania/tlania.key /etc/ssl/tlania/tlania.key.old
/usr/libexec/tlania-firstboot/generate_self_signed.sh
```

El navegador volverá a pedir que acepte el certificado. Para un certificado de una autoridad
reconocida use **Seguridad → Certificado HTTPS** con Let's Encrypt
([Seguridad](ui/10-seguridad.md)); su renovación la intenta cada día `/etc/cron.daily/renewssl`.

## Idioma

El español es el idioma por defecto de Tlania. Las locuciones en español (buzón de voz, IVR,
números, conferencias…) son la voz de **Tania**, la mascota VTuber de Tlania: un set propio en
español de México con 598 locuciones del núcleo de Asterisk y 1344 del paquete *extra*, en los
formatos GSM, G.711 (u-law y a-law) y G.722 (paquetes `tlania-asterisk-sounds-core-es` y
`tlania-asterisk-sounds-extra-es`). Las locuciones en inglés siguen instaladas
(`tlania-asterisk-sounds-core-en`).

- En el primer arranque, el diálogo de idioma de la PBX propone español; se puede elegir inglés,
  portugués (Brasil), francés o persa.
- Asterisk usa `defaultlanguage = es` (`/etc/asterisk/asterisk.conf`): una extensión o troncal sin
  idioma propio habla en español. El idioma de una extensión concreta se fija en su página de la
  PBX (campo *Language Code*, por ejemplo `en`).
- Para cambiar después el idioma de toda la PBX: `tlania-change-language en` (o `es`) como root
  (detalle abajo).
- El idioma de la interfaz web sigue al de la PBX elegido en el primer arranque; se cambia en
  **Sistema → Preferencias → Idioma** (*System → Preferences → Language*).

### Cambiar el idioma desde la terminal

```sh
tlania-change-language es
```

`tlania-change-language` (`man tlania-change-language`) pone un solo idioma en todos lados: la
interfaz web (`/var/www/db/settings.db`), los ajustes de idioma de los canales SIP, PJSIP e IAX,
DAHDI (`/etc/asterisk/chan_dahdi.conf`), el idioma por defecto de Asterisk
(`defaultlanguage` en `/etc/asterisk/asterisk.conf`), el de la PBX y, si está instalado, el de FOP2.
Al final recarga la PBX con `amportal a r`. Se ejecuta como `root` y toma la contraseña de MariaDB
de `/etc/tlania.conf`.

La recarga no relee `asterisk.conf`, así que el idioma por defecto de Asterisk no cambia solo con
ella. Por eso, si el idioma que usa Asterisk en ese momento es distinto del elegido,
`tlania-change-language` le pide reiniciarse cuando no haya llamadas activas
(`core restart when convenient`) y lo avisa con la línea
`NOTICE: Asterisk will restart when there are no active calls to apply the default language '<idioma>'.`
Ninguna llamada en curso se corta: Asterisk espera a que terminen todas. Si Asterisk ya usa ese
idioma, o no está en marcha, no se reinicia. Este comportamiento llega con
[tlania-config_helpers #12](https://github.com/tlaniapbx/tlania-config_helpers/pull/12); con una
versión anterior, reinicie Asterisk a mano (`systemctl restart asterisk`) para que el idioma nuevo
se aplique.

| Argumento | Idioma |
|---|---|
| `es` | Español |
| `en` | Inglés |
| `fr` | Francés |
| `pt_BR` | Portugués de Brasil |
| `pr` | Persa |

- Sin argumento aplica la selección guardada en `/tmp/ipbx.lang` por una ejecución anterior (solo
  si ese archivo es de `root` y nadie más puede escribirlo); si no existe, muestra un menú y guarda
  ahí lo que elija.
- Códigos de salida: 0 bien; 1 idioma no válido, falta `dialog` o no hay acceso a la base de datos;
  2 no se eligió idioma; 3 no se pudo guardar la selección o falló la recarga.
- No cambia el idioma de las extensiones que tienen uno propio (campo *Language Code*).

<!-- CAPTURA PENDIENTE: menú de idioma de tlania-change-language sin argumento, en la consola (S4) -->

Comprobación:

```sh
asterisk -rx 'core show settings' | grep 'Default language'   # es (tras el reinicio de Asterisk)
asterisk -rx 'core show sound vm-intro'                       # Language es: gsm,ulaw,alaw,g722
```

La voz de Tania se generó con síntesis de voz de ElevenLabs a partir de una voz propia del
proyecto; los textos adaptan al español de México los de las locuciones de Asterisk
(CC-BY-SA-3.0) y el set se distribuye con esa misma licencia (atribución completa en
`/usr/share/doc/tlania-asterisk-sounds-core-es/copyright`).

## Mensajes de la consola

Tlania muestra la dirección de la interfaz web en dos momentos:

- **Antes de entrar** (pantalla de login de la consola): `/etc/issue.d/tlania.issue`, del paquete
  `tlania-release`, muestra el nombre y la versión del producto y la línea
  `Interfaz web: https://<servidor>/` con la dirección IPv4 del equipo.
- **Al entrar** (consola o SSH): `/etc/profile.d/login-info.sh` (paquete `tlania-framework`)
  ejecuta `/usr/lib/tlania-framework/motd.sh` y después muestra un resumen del equipo. Además,
  `/etc/motd.d/tlania` (de `tlania-release`) dice el nombre del producto y, en las versiones
  preliminares, que no es apta para producción.

`motd.sh` escribe, en inglés, el logotipo de Tlania con el aviso de que el sistema se configura
desde el navegador y de que los cambios hechos desde la terminal pueden dañar la configuración o
perderse al actualizar; después, una línea `https://<dirección>` por cada dirección IPv4 de las
interfaces Ethernet, inalámbricas y seriales (nombres `eth*`, `en*`, `wl*`, `ww*`, `sl*`). Si
ninguna tiene dirección, muestra `https://<YOUR-IP(s)-HERE>` y un mensaje heredado que sugiere el
comando `setup` para fijar una IP estática. Tlania no trae ese comando: revise la red del equipo
(cable, DHCP o la configuración de red de Debian); con el equipo ya en la red, la IP fija se
cambia en **Sistema → Red → Parámetros de Red** ([menú Sistema](ui/01-sistema.md)).

El resumen que sigue trae: carga del sistema y tiempo encendido, versión de Asterisk y llamadas
activas (o `OFFLINE` si Asterisk no responde), memoria, uso del disco `/`, uso de swap, sesiones
abiertas y número de procesos.

<!-- CAPTURA PENDIENTE: consola tras iniciar sesión como root, con el banner de motd.sh y el resumen del equipo (S4) -->

## Comprobaciones

```sh
systemctl is-system-running                # running
systemctl --failed                         # (vacío)
systemctl is-active asterisk apache2 php8.4-fpm mariadb cyrus-imapd postfix \
    fail2ban prosody tlania-firewall       # todos active
nft list table inet tlania                 # la tabla del firewall de Tlania
cat /sys/module/apparmor/parameters/enabled   # Y (AppArmor de Debian, ver la página 10)
ls /var/lib/tlania-firstboot/              # sin pending ni firewall-pending
fail2ban-client get sshd ignoreip          # debe incluir su red local (vea Fail2Ban, arriba)
```

## Si algo falla

| Síntoma | Causa y solución |
|---|---|
| Los diálogos no aparecen y el login web no funciona | Revise `journalctl -u tlania-firstboot`. El siguiente arranque reintenta solo el paso que falló |
| La instalación de módulos de la PBX falló tres veces | Ya no se reintenta al arrancar; el motivo está en el journal y en `/var/log/install_tlaniaPBX.log`. Corrija la causa y borre el contador `/var/lib/tlania-firstboot/installamp-attempts` |
| Tras un corte durante la instalación de la PBX, el siguiente intento falla una vez | Problema conocido de esta alfa: el reintento siguiente termina bien. Ver [Límites conocidos](15-limites-conocidos.md) |
| No se reinicia Asterisk o no recarga Apache | El aviso queda en el journal y en `/var/log/install_tlaniaPBX.log` con el nombre de la unidad |
