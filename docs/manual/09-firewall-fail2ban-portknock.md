# Firewall, fail2ban y portknock

Tlania protege la central con tres piezas que trabajan juntas: su **firewall** (nftables, tabla
`inet tlania`, servicio `tlania-firewall`), **fail2ban** (banea direcciones que fallan el login) y
**portknock** (abre puertos solo a quien envía la secuencia correcta). El firewall de Tlania es el
único que se carga en el equipo. Lo completan el filtrado por país ([GeoIP](#geoip)) y el filtro
de listas negras DNS para SIP ([PacketBL](#packetbl-listas-negras-dns-para-sip)).

## Firewall

El primer arranque lo activa ([Primer arranque](06-primer-arranque.md)). Se administra en
**Seguridad → Cortafuegos → Reglas del Cortafuegos** y **Definir Puertos** (*Security → Firewall →
Firewall Rules* y *Define Ports*). `tlania-firewall.service` vuelve a
cargar las reglas desde la base `/var/www/db/iptables.db` en cada arranque.

Orden de evaluación de la entrada: lista blanca, bloqueos de fail2ban (cortan también las
conexiones ya establecidas), conexiones establecidas, filtrado por país (GeoIP) y las reglas del
administrador. La tabla cubre IPv4 e IPv6.

### Puertos definidos por defecto

| Servicio | Protocolo y puerto |
|---|---|
| SSH | TCP 22 |
| HTTP / HTTPS | TCP 80 / 443 |
| SIP | UDP 5004-5082, TCP 5060 (SIP-TCP), TCP 5061 (SIP-TLS) |
| RTP | UDP 10000-20000 |
| IAX | UDP 4569 (y 5036, IAX1) |
| MGCP | UDP 2727 |
| XMPP | TCP 5222; TCP 5281 (BOSH y WebSocket) |
| WebRTC | TCP 8088-8089 (HTTP y WebSocket de Asterisk; [WebRTC](13-webrtc.md)) |
| OpenFire | TCP 9090 |
| Correo | TCP 25, 110, 143, 587 (envío autenticado; [Correo](11-correo.md)), 993, 995 |
| TFTP | UDP 69 (aprovisionamiento de teléfonos) |
| DHCP | UDP 67-68 |
| FOP2 | TCP 4445 |
| DNS | Respuestas UDP desde el puerto 53 |

**Recomendación:** limite SSH, la web y SIP a las redes que los necesitan (oficinas, proveedor
SIP) en lugar de "cualquier origen".

Una regla nueva o modificada se guarda con **Guardar**, pero no tiene efecto hasta que pulse
**Aplicar Cambios** en la lista de reglas; entonces se inserta antes del rechazo general de su
cadena. Lo mismo vale al cambiar el orden de las reglas o borrar una.

### Comprobar

```sh
systemctl is-active tlania-firewall      # active
nft list table inet tlania               # la tabla con sus cadenas y conjuntos
```

Una actualización del paquete `tlania-security` recarga el firewall activo sin dejar un hueco;
quitar el paquete (`remove`) borra la tabla `inet tlania`.

## fail2ban

Menú **Seguridad → Fail2Ban** (**Administrador** e **IPs Bloqueadas**; *Admin* y *Banned IPs*). fail2ban viene de Debian con sus valores
por defecto (la jaula `sshd` lee el journal de systemd). Tlania agrega sus jaulas en
`/etc/fail2ban/jail.d/tlania.conf`, todas con la acción `nftables-tlania`, que pone las direcciones
en los conjuntos `f2b_v4` y `f2b_v6` de la tabla `inet tlania`.

| Jaulas de Tlania | Valores por defecto |
|---|---|
| `asterisk`, `asterisk-ami` (log `/var/log/asterisk/messages`), `tlania-gui` (interfaz web), `sshd`, `postfix`, `postfix-sasl`, las jaulas `apache-*` y, si el webmail está instalado, `roundcube-auth` | 5 intentos, baneo de 12 horas (43200 s); nunca se banean `127.0.0.1`, `::1` y las redes privadas IPv4 (RFC 1918) de las interfaces del equipo |

- **Red local en la lista blanca de fábrica:** al instalar o actualizar (`postinst`, en cada
  `configure`), `fb_client localnets` agrega a `ignoreip` las redes privadas IPv4 (10/8, 172.16/12,
  192.168/16) a las que está conectado el equipo, por ejemplo `192.168.x.0/24`, en
  `/etc/fail2ban/jail.d/tlania.conf` y en la tabla de jaulas que muestra la interfaz. Solo cambia
  las listas que siguen en el valor de fábrica (`127.0.0.1 ::1`); las que el administrador cambió
  se conservan, y no agrega direcciones públicas ni IPv6. Si deja una lista exactamente en
  `127.0.0.1 ::1`, la siguiente actualización vuelve a agregar la red local.

  > **Importante.** Falla conocida de esta versión (regresión de SEG-005 del
  > [registro de fallas](ui/FALLAS.md)): en una instalación desde la ISO el `postinst` corre sin
  > red, `fb_client localnets` no encuentra ninguna red privada y el primer arranque no lo repite;
  > las listas quedan en `127.0.0.1 ::1` y un equipo de su propia red, incluso por `sshd`, puede
  > quedar baneado. Con la red ya configurada, ejecute una vez como `root`
  > `/usr/share/tlania/privileged/fb_client localnets` (recarga fail2ban si cambió el archivo) y
  > compruebe con `grep ignoreip /etc/fail2ban/jail.d/tlania.conf`. Se corrige en una compilación
  > posterior, que lo hace en el primer arranque.

- La interfaz web cambia las jaulas solo a través de un ayudante que valida los valores; el
  archivo lo gestiona `ucf`, así que una actualización conserva sus cambios.
- **Lista blanca:** los teléfonos y equipos de confianza van en **Seguridad → Cortafuegos → Lista
  Blanca** (*White List*); la lista blanca se evalúa antes de los bloqueos de fail2ban. Un teléfono mal configurado
  puede fallar registros y terminar baneado.
- Comprobar la configuración:

```sh
fail2ban-client -t                        # la configuración es válida
```

- Probar un baneo y quitarlo (use una dirección de documentación, no una real):

```sh
fail2ban-client set sshd banip 192.0.2.10
fail2ban-client status sshd               # Banned IP list: 192.0.2.10
fail2ban-client set sshd unbanip 192.0.2.10
```

Justo después de `systemctl restart fail2ban`, `fail2ban-client` puede responder `Failed to access
socket path`: el servidor tarda unos segundos en quedar listo; vuelva a intentarlo.

## Portknock

Menú **Seguridad → Cortafuegos → Interfaces Golpeo de Puertos** y **Usuarios Golpeo de Puertos**
(*Port Knocking Interfaces* y *Port Knocking Users*). Un usuario
autorizado envía su secuencia de golpes y el firewall le abre los puertos configurados durante un
tiempo. El servicio es `tlania-portknock`.

- Elija la interfaz que protege según los nombres de su equipo (`ip link`): en Debian las
  interfaces tienen nombres como `ens18`; el valor `eth0` normalmente no existe.
- Las limpiezas periódicas corren desde `/etc/cron.d/tlania-portknock` (abajo).

### Cómo funciona por dentro

| Pieza | Qué hace |
|---|---|
| `tlania-portknock.service` | Al arrancar (después de `tlania-firewall`), `/usr/libexec/tlania-portknock-launcher` lee las interfaces protegidas de `/var/www/db/iptables.db` y lanza un `udp-portknock` por cada una. Una interfaz que no existe se salta con un aviso en el journal. Si `udp-portknock` no está instalado, no lanza nada y lo avisa |
| `udp-portknock` (paquete `tlania-portknock`, `man udp-portknock`) | Escucha con libpcap los paquetes UDP IPv4 que llegan al puerto configurado de la interfaz (`udp-portknock -i <interfaz> -p <puerto> -s <validador>`). Si el paquete tiene la forma `usuario:datos-cifrados`, ejecuta el validador, sin shell. Limita la frecuencia por dirección de origen y el número de validadores a la vez |
| `/usr/bin/tlania-portknock-validate` | El validador: `tlania-portknock-validate <interfaz> <ip-origen> <usuario> <datos>`. Descifra los datos con la contraseña del usuario de golpeo; deben traer la hora, la misma IP de origen y los servicios pedidos. Rechaza un golpe con más de **5 minutos** de diferencia con la hora de la central y uno repetido (hora igual o anterior al último aceptado de ese usuario e IP). Si el usuario tiene permiso para esos servicios en esa interfaz, agrega la regla y recarga el firewall |
| `/usr/bin/tlania-portknock-cleanup` (cada hora, `/etc/cron.d/tlania-portknock`) | Borra las reglas abiertas por golpes que tienen más de **un día** y, si borró alguna, recarga el firewall (`fwconfig --load`). Se puede ejecutar a mano como `root` |

Códigos de salida del validador, útiles si revisa el journal: 0 golpe aceptado; 1 sin permiso
para lo pedido; 2 argumentos no válidos; 3 datos que no son base64; 4 error de la base o del
bloqueo; 5 usuario sin contraseña de golpeo; 6 datos que no se descifran, hora fuera de la ventana,
IP distinta o golpe repetido.

```sh
systemctl status tlania-portknock         # active (exited) y un udp-portknock por interfaz
/usr/bin/tlania-portknock-cleanup         # quita ya las reglas de golpes de más de un día
```

### El cliente de ejemplo

Tlania trae el código de un cliente en Go en `/usr/src/portknock-client-sample/portknock-client.go`
(no se instala compilado). Se compila en la computadora del usuario con `go build` y se usa así:

```text
portknock-client -serverIP <servidor> -serverPort <puerto> -user <usuario> -password <contraseña> -servicios HTTPS,SSH [-ip <IP-pública>]
```

- `-serverPort` es el puerto UDP de la interfaz protegida (por defecto 12343); `-servicios`, los
  nombres de los servicios del firewall que pide abrir.
- El paquete lleva la dirección que la central verá como origen. Por defecto es la dirección local
  de la computadora hacia la central, que sirve dentro de la red local. Detrás de NAT (desde
  Internet) pase la dirección pública con `-ip`; si no coincide, la central rechaza el golpe.
- El ejemplo recibe la contraseña en la línea de comandos, donde otros usuarios de esa computadora
  pueden verla (`ps`): úselo solo en un equipo personal o adáptelo.

<!-- CAPTURA PENDIENTE: terminal con el cliente de ejemplo enviando un golpe y la interfaz web abriendo después (S4) -->

## GeoIP

**Seguridad → Cortafuegos → Clave de GeoIP** (*GeoIP KEY*) y **Mapa GeoIP** (*GeoIP Map*): el filtrado por país carga los países como
conjuntos nftables desde el CSV con formato GeoLite2-Country (`/usr/share/GeoIP/GeoLite2-Country-CSV`).
Sin esos datos las reglas por país se omiten con un aviso y el resto del firewall carga.

### Actualización de la base de países

El paquete `tlania-geoip` mantiene esos datos al día con el temporizador
`tlania-geoip-update.timer`: corre 10 minutos después de arrancar y una vez al día (con un retraso
al azar de hasta 4 horas), y ejecuta `tlania-geoip-update.service`
(`/usr/libexec/tlania-geoip/geoip-update`). Necesita salida a Internet.

| Con clave de MaxMind | Sin clave |
|---|---|
| Si `/etc/geoip_key.conf` tiene una `LICENSE_KEY` válida (se guarda en **Clave de GeoIP**), descarga GeoLite2-Country-CSV de MaxMind | Descarga el CSV gratuito «IP to Country Lite» de DB-IP (licencia CC BY 4.0) y la lista de países de GeoNames, y los convierte al formato de GeoLite2. También se usa si falla la descarga de MaxMind |

- Escribe los tres CSV de `/usr/share/GeoIP/GeoLite2-Country-CSV/` (`Locations-en`, `Blocks-IPv4`,
  `Blocks-IPv6`) y la base heredada `/usr/share/GeoIP/GeoIP.dat` (para `geoiplookup`), cada uno
  reemplazado de una vez, sin archivos a medias. La clave nunca va en la línea de comandos.
- La actualización no recarga el firewall: los países nuevos se aplican la próxima vez que se
  cargan las reglas (al guardar en **Reglas del Cortafuegos** o al arrancar).
- Si falla, lo dice en el journal y una vez, por cada mensaje distinto, como notificación en la
  interfaz web; el último error queda en `/var/lib/tlania-geoip/last-error`.

```sh
systemctl list-timers tlania-geoip-update.timer    # próxima ejecución
systemctl start tlania-geoip-update.service        # actualizar ahora
journalctl -u tlania-geoip-update.service          # resultado
```

### Limpieza del registro de ataques

Cada bloqueo de fail2ban se anota en `/var/www/db/attacks.db`, que alimenta el **Mapa GeoIP**.
La tarea diaria `/etc/cron.daily/purgeattacks` borra, como `asterisk`, los registros con más de un
día. Por eso el mapa solo muestra los ataques recientes.

## PacketBL: listas negras DNS para SIP

El paquete `tlania-packetbl` agrega un filtro para las conexiones SIP nuevas: consulta la dirección
de origen en listas negras DNS (DNSBL o RBL) y rechaza las que aparecen, antes de que lleguen a
Asterisk. **De fábrica no consulta ninguna lista**: hasta que agregue una, el filtro deja pasar
todo.

| Pieza | Detalle |
|---|---|
| Servicio | `packetbl.service`, habilitado al instalar. Antes de arrancar carga la cadena `packetbl` en la tabla `inet tlania`; al detenerse la borra |
| Qué revisa | Solo IPv4, solo conexiones nuevas TCP o UDP a los puertos 5060, 5061, 5066 y 5067. La cadena va después de la de Tlania (prioridad `filter + 10`): lo que el firewall de Tlania descarta nunca llega a PacketBL. Se salta el tráfico local y la lista blanca del firewall (`whitelist_v4`) |
| Si el servicio no corre | Los paquetes pasan (la cola usa `bypass`): falla en abierto, nunca bloquea por estar detenido |
| Configuración | `/etc/packetbl/packetbl.conf`; opciones del servicio en `/etc/default/packetbl` |
| Estadísticas | `packetbl_getstat`, por el socket `/run/packetbl/packetbl.sock` |

En `/etc/packetbl/packetbl.conf`, dentro del bloque `<host>`:

- `blacklistbl <zona>`: una lista DNS por línea (por ejemplo `zen.spamhaus.org`, que viene comentada).
  Revise las condiciones de uso de cada lista.
- `whitelist <red>` y `blacklist <red>`: redes CIDR que siempre pasan o siempre se rechazan. De
  fábrica pasan las redes privadas (10/8, 172.16/12, 192.168/16) y 169.254/16.
- Fuera del bloque, `Queueno 1` debe coincidir con la cola de la cadena `packetbl`, y `DryRun yes`
  sirve para probar sin rechazar nada.

Después de cambiarlo:

```sh
systemctl restart packetbl
nft list chain inet tlania packetbl       # la cadena con la regla de cola
```

**Informar bloqueos a una RBL (opcional).** `tlania-packetbl` agrega a la jaula `asterisk` de
fail2ban (`/etc/fail2ban/jail.d/packetbl.conf`) la acción `tlaniarbl`, que informa cada dirección
bloqueada a una RBL con `/usr/libexec/packetbl-rbl-report`. Está apagada mientras `url` siga vacío
en `/etc/fail2ban/action.d/tlaniarbl.conf`; solo usa `https` y nunca informa direcciones privadas,
locales ni de CGNAT.

<!-- CAPTURA PENDIENTE: salida de nft list chain inet tlania packetbl y de systemctl status packetbl en la central (S4) -->
