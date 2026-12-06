<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Mantenimiento del sistema

Qué hace Tlania sola para mantenerse (tareas programadas, rotación de registros, limpiezas) y cómo
están armados el servidor web y PHP de la interfaz. Sirve para saber qué revisar cuando algo se
llena, se queda viejo o deja de responder. Los comandos se ejecutan como `root`.

## Ruta rápida

```sh
ls /etc/cron.d /etc/cron.daily /etc/cron.hourly     # tareas programadas instaladas
systemctl list-timers                               # temporizadores de systemd
ls /etc/logrotate.d                                 # reglas de rotación de registros
systemctl is-active apache2 php8.4-fpm              # active active
```

## Tareas programadas

Las instalan los paquetes de Tlania y las ejecuta el `cron` de Debian. Las de `/etc/cron.daily` y
`/etc/cron.hourly` corren a la hora que fija `/etc/crontab`.

| Archivo | Cuándo | Paquete | Qué hace |
|---|---|---|---|
| `/etc/cron.d/tlania` | Cada 5 minutos, como `asterisk` | `tlania-framework` | Ejecuta `/usr/share/tlania/sampler.php`: toma una muestra de llamadas activas, uso de CPU, memoria y canales por tecnología (DAHDI, SIP/PJSIP, IAX, H.323, Local) para las gráficas del **Dashboard**, y borra las muestras de más de 26 horas. Solo corre con el paquete instalado y si existen `/var/www/db/settings.db` y `samples.db` |
| `/etc/cron.hourly/tlaniaPBX` | Cada hora, como `asterisk` | `tlaniapbx` | Ejecuta `tlaniapbx-cron-scheduler.php`, las tareas programadas propias de la PBX, que dejan sus avisos en las notificaciones |
| `/etc/cron.d/tlania-portknock` | Cada hora, en el minuto 0 | `tlania-security` | `tlania-portknock-cleanup`: quita las reglas abiertas por golpes de más de un día ([Firewall](09-firewall-fail2ban-portknock.md#portknock)) |
| `/etc/cron.daily/purgeattacks` | Diaria, como `asterisk` | `tlania-security` | Borra de `/var/www/db/attacks.db` los bloqueos de más de un día (los que muestra el **Mapa GeoIP**) |
| `/etc/cron.daily/renewssl` | Diaria | `tlania-security` | Renueva el certificado de Let's Encrypt; no hace nada si no se pidió uno (`/etc/letsencrypt/values`) o si falta `certbot` |
| `/etc/cron.daily/asterisk_cleanup` | Diaria, como `asterisk` | `tlania-pbx` | Borra los archivos de `/var/lib/asterisk/sounds/tts` (audios de texto a voz ya generados) con más de un día. No toca grabaciones, buzones ni otros sonidos |

Otras tareas las crea la interfaz web cuando usted activa la opción:

| Archivo | Lo crea | Qué hace |
|---|---|---|
| `/etc/cron.d/tlania-automatic-backup` | **Sistema → Respaldar/Restaurar → Establecer Respaldo Automático** | Respaldo diario, semanal o mensual a las 23:59 ([Respaldo](08-respaldo-restauracion.md#tareas-programadas)). En esta versión no respalda las funciones ni los procedimientos almacenados de MariaDB (falla conocida, se corrige en una compilación posterior) |
| `/etc/cron.daily/rm_backups` | **Borrar backups más antiguos que** (misma página) | Borra los respaldos de más de N días |
| `/etc/cron.daily/rm_recordings`, `/etc/cron.daily/rm_faxes` | `/usr/share/tlania/privileged/create_rm_crons` | Borran grabaciones o faxes de más de N días ([Respaldo](08-respaldo-restauracion.md#tareas-programadas)) |
| `/etc/cron.d/vacations` | **Correo Electrónico → Vacaciones** | Cada día a las 00:59 activa y termina las respuestas de vacaciones según sus fechas |
| `/etc/cron.d/tlania-checkspamfolder` | **Correo Electrónico → Antispam**, con el borrado de spam activado | A las 23:55 revisa las carpetas de spam y a las 23:59 borra el spam de más de N días |

> **Nota.** El `cron` de Debian no ejecuta los archivos de `/etc/cron.d` con un punto en el
> nombre; por eso los paquetes de Tlania instalan `tlania`, `tlania-portknock` y
> `tlania-checkspamfolder` sin punto. Con `tlania-email-admin` anterior a 5.0.0.41 el antispam
> escribía `checkSpamFolder.cron` y el borrado de spam nunca corría (falla COR-008 del
> [registro de fallas](ui/FALLAS.md)); al actualizar el paquete, el archivo anterior se renombra
> solo.

Dos temporizadores de systemd completan la lista:

| Temporizador | Paquete | Qué hace |
|---|---|---|
| `tlania-geoip-update.timer` | `tlania-geoip` | Cada día actualiza la base de países de GeoIP ([Firewall](09-firewall-fail2ban-portknock.md#actualización-de-la-base-de-países)) |
| `tlania-postfix-stats.timer` | `tlania-email-admin` | Cada hora, en el minuto 1, junta como `asterisk` las conexiones SMTP de las últimas horas para **Correo Electrónico → Estadísticas**. Solo corre si existe `/var/www/db/email.db` |

Comprobar:

```sh
systemctl list-timers 'tlania-*'                    # próxima y última ejecución de cada temporizador
journalctl -u cron --since today                    # qué tareas de cron corrieron hoy
```

## Rotación de registros

`logrotate` (cada día, temporizador `logrotate.timer` de Debian) rota los registros de Tlania con
estas reglas de `/etc/logrotate.d`:

| Regla | Registros | Frecuencia y copias |
|---|---|---|
| `tlaniaAudit` (`tlania-framework`) | `/var/log/tlania/audit.log`, auditoría de la interfaz web | Mensual, 24 copias |
| `tlaniaEmailStats` (`tlania-framework`) | `/var/log/tlania/postfix_stats.log`, estadísticas del correo | Semanal, 5 copias |
| `asterisk` (`tlania-asterisk`) | `/var/log/asterisk/full`, `messages`, `messages.log`, `security`, `queue_log`, `mmlog` | Semanal, 8 copias comprimidas; después pide a Asterisk `logger reload` |
| `tlaniapbx` (`tlaniapbx`) | `/var/log/asterisk/tlaniapbx.log`, registro de la PBX | Semanal, 5 copias |
| `tlania-webmail` (`tlania-email-admin`) | `/var/log/tlania-webmail/*.log`, registros del webmail (los lee la jaula `roundcube-auth` de fail2ban) | Diaria, 14 copias comprimidas |

Los registros de Apache, PHP-FPM, MariaDB, Postfix y fail2ban los rota la configuración de Debian
de cada paquete. Ningún paquete de Tlania instala una regla para el registro de errores de PHP de la
interfaz (`/var/log/tlania-php/error.log`, abajo): si crece, revíselo y vacíelo a mano.

Comprobar una regla sin rotar nada:

```sh
logrotate -d /etc/logrotate.d/asterisk
```

## Servidor web: Apache y PHP-FPM

La interfaz web la sirve Apache (`apache2`, usuario `www-data`); el PHP corre aparte, en un grupo
(*pool*) propio de PHP-FPM que se ejecuta como `asterisk`. Todo lo instala `tlania-framework`, en
archivos propios, sin editar los de Debian:

| Archivo | Qué hace |
|---|---|
| `/etc/apache2/conf-available/tlania.conf` | Configuración general de la interfaz: `Timeout 300`; redirige a `https` todo lo que llega por `http` a `/var/www/html`; niega el acceso directo a las carpetas `libs` y `configs` de los módulos; envía los `.php` al grupo `tlania` por `/run/php/tlania-fpm.sock` (reemplaza al `php8.4-fpm.conf` de Debian); entrega la salida de las páginas en vivo (panel del operador, configurador de endpoints) sin esperar a que terminen; e incluye primero el sitio HTTPS de Tlania |
| `/etc/apache2/sites-available/tlania-ssl.conf` | Sitio HTTPS (`*:443`) con el certificado `/etc/ssl/tlania/tlania.crt` y su clave ([Primer arranque](06-primer-arranque.md#el-certificado)). Es el que responde cuando se entra por la dirección IP o por un nombre desconocido, aunque esté habilitado el `default-ssl` de Debian. Lo coloca `ucf`, que conserva el `ServerName` que agrega Let's Encrypt |
| `/etc/php/8.4/fpm/pool.d/tlania.conf` | Grupo `tlania`: usuario `asterisk`, socket `/run/php/tlania-fpm.sock` (solo Apache puede conectarse), hasta 20 procesos. Los errores de PHP van a `/var/log/tlania-php/error.log` y nunca se muestran al navegador |
| `/etc/php/8.4/fpm/pool.d/zz-tlania-www-off.conf` | Apaga en la práctica el grupo `www` de Debian: no inicia procesos y su socket solo lo abre `root` |
| `/etc/php/8.4/mods-available/tlania.ini` | Ajustes de PHP para FPM y la terminal (`90-tlania.ini`): subidas y memoria de hasta 1024 MB y sesiones en `/var/lib/php/session-asterisk` |

<!-- CAPTURA PENDIENTE: terminal con systemctl status apache2 php8.4-fpm y la lista de /etc/apache2/conf-enabled de la central (S4) -->

Comprobar:

```sh
apache2ctl configtest                      # Syntax OK
apache2ctl -S                              # el sitio tlania-ssl como predeterminado de *:443
php-fpm8.4 -t                              # test is successful
ls -l /run/php/tlania-fpm.sock             # srw-rw---- www-data www-data
tail /var/log/tlania-php/error.log         # errores de PHP de la interfaz
```

Si la interfaz responde `503 Service Unavailable`, normalmente PHP-FPM está detenido o su socket
no existe: `systemctl restart php8.4-fpm`. Una página que tarda más de 300 segundos se corta con
`504`; por eso la restauración de respaldos corre aparte ([Respaldo](08-respaldo-restauracion.md#el-motor-de-respaldo-backupengine)).
Un caso conocido de esta versión es **Reportes → Llamadas perdidas** con un mes de llamadas
(cientos de miles): la consulta puede pasar de 300 segundos y la página termina en «Gateway
Timeout» (`504`). Se corrige en una compilación posterior; mientras, consulte rangos de pocos días.

Después de cambiar algo de esta configuración:

```sh
systemctl reload apache2
systemctl restart php8.4-fpm
```

No edite los archivos de Tlania de la tabla: una actualización los reemplaza o le pregunta qué
versión conservar. Ponga sus ajustes en archivos propios (otro `.conf` en `conf-available` o en
`pool.d`).
