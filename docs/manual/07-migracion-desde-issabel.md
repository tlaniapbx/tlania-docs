# Migración desde Issabel

Los datos de un Issabel (o de un Tlania anterior) pasan a un
Tlania nuevo sobre Debian 13 en dos pasos: `tlania-export` en el sistema antiguo y `tlania-import`
en el Tlania nuevo. **No hay actualización en sitio**: el sistema antiguo solo se
lee, nunca se modifica, y volver atrás consiste en seguir usándolo.

> **Ensayado en laboratorio, no en producción.** El procedimiento se ensayó con un sistema Tlania de
> desarrollo y con los respaldos de un Issabel 5 de laboratorio con PHP 8. Después se ensayó la
> importación de un Issabel 5 real sobre Rocky Linux 8, que con esta versión falla (vea el aviso
> siguiente). Issabel 4 es de mejor esfuerzo: la exportación se probó en contenedores, la
> importación no se ha ensayado. Haga primero una prueba completa en un equipo aparte.

> **Importante.** Fallas conocidas de `tlania-import` en esta versión (0.1.0-alpha.4), corregidas
> para una compilación posterior. Con la exportación de un Issabel 5 sobre Rocky Linux 8 la
> importación se detiene:
>
> - rechaza la exportación si el origen tiene varios kernels instalados («packages has a duplicate
>   name: "kernel"»);
> - no carga `asteriskcdrdb` si la base trae funciones o procedimientos propios («alter routine
>   command denied»);
> - falla en el paso `schema` («duplicate column name: password_hash»), en el paso `mail` («cannot
>   open the sasldb as bdb: error») y en el paso `dialplan` («Illegal mix of collations»);
> - las vistas propias de `asteriskcdrdb` (por ejemplo, las de los reportes) se pierden sin aviso:
>   quedan como tablas vacías;
> - el paso `verify` termina con error por diferencias que son migraciones normales de los módulos
>   (vea [Comprobaciones](#4-comprobaciones-después-de-importar)).
>
> Hasta que instale una compilación posterior, no importe un origen real en una central en uso:
> pruebe en un equipo aparte y, si un paso falla, vuelva al estado anterior con
> `tlania-import --rollback`.

## Ruta rápida

1. Instale un Tlania nuevo ([ISO](03-instalacion-iso.md) o [netinstall](04-netinstall.md)),
   complete el [primer arranque](06-primer-arranque.md) y ponga **la misma zona horaria** que el
   sistema antiguo.
2. Copie `tlania-export` al sistema antiguo y, como `root` allí, compruebe y exporte:
   `tlania-export --output /root/tlania-export --dry-run` y después
   `tlania-export --output /root/tlania-export`.
3. Compruebe la exportación: `(cd /root/tlania-export && sha256sum -c SHA256SUMS)`.
4. Llévela al Tlania nuevo: `scp -rp /root/tlania-export <usuario>@<servidor>:`.
5. En Tlania, como `root`: `tlania-import --dry-run /home/<usuario>/tlania-export`, lea el informe
   y después `tlania-import /home/<usuario>/tlania-export`.
6. Haga las [comprobaciones](#4-comprobaciones-después-de-importar) y borre las copias de la
   exportación en los dos equipos: contiene contraseñas.

## Sistemas de origen

| Origen | Estado |
|---|---|
| Tlania de desarrollo (anterior a Debian 13) | Ensayado de extremo a extremo (exportación, importación, comprobaciones) |
| Issabel 5 de laboratorio con PHP 8 | Ensayado a partir de sus respaldos (bases de datos, SQLite y `/etc/asterisk`); `tlania-export` no se ejecutó en ese sistema |
| Issabel 5 sobre Rocky Linux 8 | `tlania-export` probado en contenedores y en un Issabel 5 real; la importación de ese sistema real falla con esta versión (vea el aviso al inicio de la página) |
| Issabel 4 sobre CentOS 7 | Mejor esfuerzo: `tlania-export` probado en contenedores; importación no ensayada |
| Elastix u otros sistemas | No admitido: `tlania-export` se niega si no encuentra `/etc/issabel.conf` ni `/etc/tlania.conf` |

## Qué se migra y qué no

| Qué | Cómo |
|---|---|
| Bases de datos MariaDB `asterisk`, `asteriskcdrdb`, `endpointconfig`, `meetme`, `roundcubedb` (y `asteriskrealtime` si existe) | Se cargan; los nombres `issabelpbx_*` y las filas con nombres de Issabel se renombran; los módulos aplican sus actualizaciones de esquema desde la versión de origen |
| Bases SQLite de `/var/www/db` con datos (usuarios y permisos de la interfaz web, menús, correo, firewall, troncales, ajustes, agenda, calendario, panel de control, tarifas, red, FTP de respaldos, reuniones, fax) | Se sustituyen; los menús se ajustan a los módulos instalados en Tlania y los de módulos ausentes se eliminan y se listan |
| `/etc/asterisk`: solo los archivos del administrador (`*_custom*.conf`, `voicemail.conf` y otros que la interfaz edita en su sitio) | Se copian; los archivos generados nunca se copian: el plan de marcación se regenera |
| astdb, buzón de voz, grabaciones (`monitor`), sonidos personalizados, música en espera, scripts AGI propios, PDF de fax | Se copian con el propietario por nombre |
| Correo: cuentas y contraseñas (sasldb), buzones de Cyrus, redes de reenvío, SMTP remoto | Se recrean las cuentas y se reconstruyen los buzones |
| Certificado TLS y clave (también Let's Encrypt) | Se copian a `/etc/ssl/tlania/` |
| Reglas del firewall, usuarios de port-knock, lista blanca, `ignoreip` de fail2ban | Se aplican con el modelo de nftables de Tlania |
| Archivos de aprovisionamiento de teléfonos (`/tftpboot`) | Se copian a `/srv/tftp` |
| `/etc/tlania.conf`, `/etc/issabel.conf`, `manager.conf`, contraseñas de MariaDB, de AMI/ARI y de Cyrus, secreto de la API | **No se copian**: Tlania conserva los suyos |
| Módulos fuera de alcance (call center, Asternic, SugarCRM, vtiger, A2Billing), DAHDI, identidad de red, tareas cron propias, firewall de serie (firewalld o iptables), módulos de la interfaz sin paquete | **Solo se informan** en `report/` de la exportación y en el informe de la importación |
| Usuarios del sistema operativo, políticas de seguridad del sistema, lista de paquetes, configuración de PHP, Apache y MariaDB, sesiones, registros | **No se migran** |

La lista completa, con las rutas de origen y destino de cada elemento, está en el
[inventario del estado](https://github.com/tlaniapbx/tlania-distro/blob/main/docs/migration/state-inventory.md) y en el
[mapa de rutas](https://github.com/tlaniapbx/tlania-distro/blob/main/docs/migration/path-map.tsv).

## Antes de empezar

- **Un Tlania nuevo.** `tlania-import` solo acepta un sistema sin extensiones, dispositivos ni
  troncales, sin más usuario web que `admin`, sin buzones de correo y con el primer arranque
  terminado. No hay modo de fusión.
- **Versiones.** Un origen más nuevo que el destino se rechaza. Ponga Tlania al día
  ([Actualizaciones](14-actualizaciones.md)) antes de importar.
- **La misma zona horaria en los dos equipos.** Ninguna de las dos herramientas migra la zona
  horaria y los registros de llamadas (CDR) guardan la hora local sin zona: con zonas distintas, las
  llamadas importadas quedan desplazadas. Compare la línea `Time zone` de `timedatectl` en los dos
  equipos y, si difieren, ajuste Tlania con `timedatectl set-timezone <zona>` antes de importar.
- **MariaDB en marcha en el origen.** `tlania-export` no arranca ni detiene ningún servicio.
- **Espacio libre.** En el origen, el doble de los datos que se exportan junto al directorio de
  salida. En Tlania, el doble de la exportación bajo `/var/tmp`, más el punto de restauración en
  `/var/lib/tlania/import/restore-point`.
- **Una ventana sin llamadas en Tlania.** Asterisk se detiene durante la importación.
- **`tlania-export` en el sistema antiguo.** Es un único script de bash sin dependencias de Tlania.
  Cópielo desde el Tlania nuevo (`/usr/bin/tlania-export`, paquete `tlania-framework`):
  `scp <usuario>@<servidor>:/usr/bin/tlania-export /usr/local/sbin/` y
  `chmod 0700 /usr/local/sbin/tlania-export` (un directorio que está en el `PATH` de `root`; no lo
  copie a `/root/tlania-export`, que es el directorio de salida de los ejemplos). Se ejecuta como
  `root`.

## 1. Exportar en el sistema antiguo

Primero, una prueba que no escribe nada: lista cada elemento con su ruta de origen, su tamaño y las
advertencias que tendría, y comprueba todas las condiciones.

```sh
tlania-export --output /root/tlania-export --dry-run
```

Después, la exportación:

```sh
tlania-export --output /root/tlania-export
```

El directorio de salida no debe existir (o debe estar vacío) y su directorio padre debe existir. La
exportación se construye en `/root/tlania-export.partial` y se renombra al final; si se interrumpe,
solo queda el `.partial`, que la siguiente ejecución borra. El resultado es un directorio 0700 con
`manifest.json`, `SHA256SUMS` y un archivo por elemento (`mariadb/`, `sqlite/`, `astdb/`, `files/`,
`report/`). Los informes `report/*.txt` (dialplan propio, restos de configuración, tareas cron,
etc.) conviene leerlos antes de importar.

> **La exportación contiene secretos en claro** (contraseñas de extensiones, troncales, buzones y
> usuarios web). Manténgala privada, llévela al sistema nuevo y bórrela.

Opciones de `tlania-export` (texto de `tlania-export --help`):

| Opción | Qué hace |
|---|---|
| `--output DIR` | Dónde escribir la exportación (obligatoria) |
| `--dry-run` | Lista cada elemento, comprueba las condiciones y no escribe nada |
| `--passphrase-file FILE` | Cifra: `DIR` contiene solo `tlania-export-<UTC>.tar.gpg` (gpg simétrico, AES256); la frase de paso es la primera línea de `FILE` y nunca aparece en la línea de comandos ni en la salida |
| `--skip ITEM` | No exporta `ITEM` (un elemento del mapa de rutas, como `mail-spool` o `asterisk-monitor`; también vale un sufijo único como `monitor`); queda en el manifiesto como omitido. Se repite para varios elementos. Útil con buzones o grabaciones muy grandes |
| `-h`, `--help` | La ayuda |

### Exportación cifrada

Cree el archivo de la frase de paso sin escribirla en la línea de comandos: ejecute
`(umask 077; cat > /root/frase-export)`, escriba la frase, pulse Enter y después Ctrl+D. Luego:

```sh
tlania-export --output /root/tlania-export --passphrase-file /root/frase-export
```

En Tlania hará falta un archivo con la misma frase. Una exportación cifrada no tiene `SHA256SUMS`
a la vista: `tlania-import` comprueba las sumas después de descifrar.

## 2. Comprobar y llevar la exportación

En el sistema antiguo:

```sh
(cd /root/tlania-export && sha256sum -c SHA256SUMS)
```

Cada línea debe terminar en `OK` (o `La suma coincide` con el sistema en español). Copie el
directorio a Tlania; el acceso SSH como `root` suele estar cerrado en Debian, así que cópielo a un
usuario normal:

```sh
scp -rp /root/tlania-export <usuario>@<servidor>:
```

En Tlania, repita la comprobación en `/home/<usuario>/tlania-export`. `tlania-import` acepta un
directorio de otro usuario (lo lee como ese usuario); uno de `root` se rechaza si otro usuario puede
escribir en él o en sus directorios padre.

## 3. Importar en Tlania

Como `root`. Primero la prueba, que no cambia nada: comprueba la exportación y las condiciones e
imprime por elemento lo que haría (cargar, renombrar, copiar a una ruta con su propietario,
regenerar, solo informar, omitir), las advertencias de la exportación y las sentencias de renombre.

```sh
tlania-import --dry-run /home/<usuario>/tlania-export
```

Lea las líneas `WARNING` y `ITEM`. Después, la importación:

```sh
tlania-import /home/<usuario>/tlania-export
```

Con una exportación cifrada:

```sh
tlania-import --passphrase-file /root/frase-export /home/<usuario>/tlania-export/tlania-export-<UTC>.tar.gpg
```

Opciones de `tlania-import` (texto de `tlania-import --help`):

| Opción | Qué hace |
|---|---|
| `--dry-run` | Comprueba la exportación y las condiciones e imprime lo que haría; no cambia nada |
| `--passphrase-file FILE` | Frase de paso de una exportación cifrada (se descifra solo bajo `/var/tmp`) |
| `--keep-admin-password` | Conserva la contraseña del usuario web `admin` de este sistema en lugar de la del origen |
| `--status` | Muestra los pasos de la importación registrada |
| `--rollback` | Vuelve al punto de restauración (bases de datos, archivos, reglas de nftables), reinicia los servicios que estaban en marcha y borra el estado |
| `-h`, `--help` | La ayuda |

Qué hace, en orden. La exportación se trata como entrada no confiable: primero se copia a
`/var/tmp/tlania-import` (solo `root`) y cada archivo se comprueba contra el manifiesto y
`SHA256SUMS`, cada miembro de los archivos contra el mapa de rutas y cada volcado de base de datos
contra órdenes del cliente de MariaDB, antes de cambiar nada. Después:

| Paso | Qué hace |
|---|---|
| `restore-point` | Detiene Asterisk y guarda volcados y copias de todo lo que la importación va a escribir en `/var/lib/tlania/import/restore-point` |
| `mariadb` | Borra y carga cada base de datos |
| `names` | Sentencias de renombre de Issabel a Tlania, antes del esquema |
| `schema` | Actualizaciones de los módulos desde las versiones de origen, `install_amp` |
| `sqlite` | `/var/www/db`; menús ajustados a los módulos instalados aquí |
| `files` | Archivos según el mapa de rutas, propietario por nombre |
| `mail` | Cuentas de sasldb, buzones, `reconstruct` |
| `dialplan` | Regenerado, nunca copiado |
| `firewall` | `iptables.db` aplicado, salvo que cortara esta conexión SSH; `ignoreip` de fail2ban |
| `services` | Arranque de servicios |
| `verify` | Informe en `/var/lib/tlania/import/report` |

Asterisk se arranca al final solo si estaba en marcha. La salida estándar tiene líneas separadas
por tabuladores: `STEP <paso> <done|failed|skipped|would-run>`, `ITEM`, `REMOVED <menú>
not-installed` y `WARNING <código> <elemento> <texto>`. El registro está en
`/var/log/tlania/import.log` (0600); nada secreto se imprime.

## 4. Comprobaciones después de importar

1. `tlania-import --status`: todos los pasos `done`. En esta versión, `verify` puede terminar con
   error por diferencias que son migraciones normales de los módulos (por ejemplo, `globals`, que
   pasa a `fax_details`, `modules` o el conteo de `cidlookup_incoming`). Si solo falla `verify`,
   compare las diferencias del informe con el origen antes de darlas por buenas.
2. Lea el informe `/var/lib/tlania/import/report/import-<UTC>.txt`: advertencias, menús eliminados
   (`REMOVED`) y elementos que solo se informan.
3. Entre a la interfaz web como `admin` con la contraseña **del sistema antiguo** (o la de Tlania si
   usó `--keep-admin-password`). Las sesiones abiertas en el origen no pasan: todos los usuarios
   vuelven a iniciar sesión.
4. `systemctl --failed` no debe listar ninguna unidad.
5. Llamada entre dos extensiones, buzón de voz con el PIN de origen, una troncal, un buzón de correo
   por IMAP y un teléfono que se aprovisione por TFTP.
6. Firewall: `nft list table inet tlania`. Si el firewall del origen estaba desactivado, las reglas
   importadas no se cargan: actívelo y revise el orden de las reglas
   ([Firewall](09-firewall-fail2ban-portknock.md)).
7. Revise `report/custom-dialplan.txt` de la exportación: el dialplan propio que usa `chan_sip`,
   `Macro()` o nombres antiguos se informa, nunca se edita. Asterisk 24 no tiene `chan_sip`: las
   extensiones y troncales `chan_sip` deben recrearse como PJSIP
   ([equivalencias](12-troncales.md#equivalencias-chan_sip--pjsip)).
8. Borre la exportación en los dos equipos (y los archivos de frase de paso). La copia comprobada de
   `/var/lib/tlania/import/export-copy` se borra sola al terminar la importación.

## Si falla o quiere volver atrás

- **Un paso falló** (`STEP <paso> failed`, código de salida 1): corrija la causa y ejecute otra vez
  `tlania-import` con la misma exportación; continúa en el primer paso no terminado. Mientras haya
  una importación registrada, otra exportación se rechaza.
- **Deshacer la importación en Tlania:** `tlania-import --rollback` restaura el punto de
  restauración (bases de datos, archivos y reglas de nftables), reinicia los servicios que estaban
  en marcha y borra el estado. El punto de restauración se conserva hasta la siguiente importación.
  Después se puede importar de nuevo. En el ensayo, la reversión tras un fallo provocado dejó el
  sistema idéntico al de antes (62 de 62 elementos comparados).
- **Volver al sistema antiguo:** siga usándolo; la exportación no lo cambió. También puede
  reinstalar Tlania y repetir.

## Tiempos y espacio medidos

Medidos en el ensayo de migración (equipos virtuales, datos de prueba pequeños); los tiempos
crecen con el tamaño de los buzones, las grabaciones y los CDR.

| Paso | Tlania de desarrollo (máquina virtual, disco mecánico) | El mismo, contenedor (SSD) | Respaldos de Issabel 5 de laboratorio (máquina virtual) |
|---|---|---|---|
| Instalación de Tlania + primer arranque | — | ~11 min | — |
| `tlania-export` | 27 s, 70 926 975 bytes (71 MB) | 31 s, 71 MB | 104 s con el auxiliar del ensayo, 3,2 MB |
| Transferencia | 1 s + 1 s | 1 s + 7 s | 0 s |
| `tlania-import` | 59 s, 11 pasos | 111 s | 50 s, 11 pasos |
| `tlania-import --rollback` | — | segundos | — |

## Límites conocidos

| Tema | Qué pasa | Qué hacer |
|---|---|---|
| Zona horaria | No se migra; los CDR quedan desplazados si las zonas difieren | La misma zona en los dos equipos antes de importar |
| Contraseña del administrador de la PBX en `ampusers` | Toma el secreto AMI/ARI de Tlania; la del origen deja de valer | Esperado; use la de Tlania |
| Ajustes de la PBX | `install_amp` actualiza las descripciones y agrega los ajustes que falten (por ejemplo 240 → 241) | Esperado |
| Cuota de Cyrus | El archivo de cuota cambia de formato entre versiones de Cyrus | Esperado; los mensajes no cambian |
| Firewall | Se conserva su estado: desactivado en el origen, desactivado en Tlania | Actívelo después de migrar y revise el orden de las reglas |
| Base `roundcube` vacía | El paquete de Debian crea `roundcube`; Tlania usa la importada `roundcubedb` | Ninguna |
| Juego de caracteres | Las tablas `latin1` o `utf8mb3` del origen siguen así; no se convierten (se listan en el informe) | Ninguna en esta versión |
| `chan_sip`, `Macro()`, dialplan propio | Se informan, no se convierten | Recrear como PJSIP; revisar el dialplan propio |
| API REST (`/pbxapi`) | Tras importar, la API rechaza (403) la contraseña web de `admin` importada: valida contra `amiadminpwd` de `/etc/tlania.conf` | Sin efecto en la interfaz web; para la API use como contraseña de `admin` el valor de `amiadminpwd`. Se corrige en una compilación posterior |
| Issabel 4 e Issabel 5 | Issabel 4 sin ensayo de importación; Issabel 5, con las fallas del aviso al inicio de la página. Además, sin confirmar: `chan_sip`, MyISAM, juegos de caracteres antiguos, spool de Cyrus 2.4, iptables y astdb Berkeley sin confirmar | Pruebe primero en un equipo aparte |
| Firewall de serie (firewalld, iptables) | Solo se informa | Recrear las reglas en el firewall de Tlania |

Detalle y registro del ensayo: [límites conocidos de la migración](https://github.com/tlaniapbx/tlania-distro/blob/main/docs/migration/known-limits.md).

## Solución de problemas

| Mensaje o síntoma | Causa | Qué hacer |
|---|---|---|
| `tlania-export` termina con 1 y dice que es un sistema Debian | Se ejecutó en Tlania | Ejecútelo en el sistema antiguo |
| `MariaDB does not answer` | MariaDB está detenido en el origen | Arránquelo; `tlania-export` nunca arranca servicios |
| Falta de espacio (exportación) | Menos del doble de los datos libre junto a `DIR` | Libere espacio, use otro `--output` o `--skip` para buzones o grabaciones grandes y llévelos aparte |
| `DIR` existe y no está vacío | Ya hay una exportación ahí | Use otro directorio o bórrelo |
| Código de salida 2 | Opción desconocida, valor ausente o no se ejecutó como `root` | Revise la orden; ejecútela como `root` |
| `tlania-import` rechaza el sistema | No es un Tlania nuevo: el mensaje nombra cada condición no cumplida | Reinstale Tlania o retire lo que nombra |
| `tlania-import` rechaza el origen | El origen es más nuevo que Tlania | Actualice Tlania |
| Rechazo de la comprobación de la exportación | Un archivo no coincide con `SHA256SUMS` o el manifiesto, o un miembro de archivo o un volcado no es válido | Vuelva a copiar o a exportar; nunca edite la exportación |
| Las llamadas recientes no aparecen arriba en los CDR | Zonas horarias distintas | `--rollback`, ajuste la zona e importe otra vez |
| `STEP <paso> failed` | Fallo de ese paso (detalle en `/var/log/tlania/import.log`) | Corrija y ejecute de nuevo, o `--rollback` |

## Vía heredada: migrar un respaldo desde Respaldar/Restaurar

Tlania conserva, heredada de Issabel, otra vía: cargar un respaldo de un sistema antiguo en
**Sistema → Respaldar/Restaurar** (*System → Backup/Restore*) y migrarlo desde ahí. Esa vía
**no se ha ensayado** en Tlania y escribe sobre la configuración actual de la PBX; la vía
recomendada es la de arriba (`tlania-export` y `tlania-import`). Úsela solo en un Tlania de prueba.

En el **Listado de Respaldos** (los archivos de `/var/www/backup`), la columna de acción muestra un
botón según el tipo de archivo:

| Botón | Respaldo que lo muestra | Script que se ejecuta |
|---|---|---|
| **Migrar desde Elastix** (*Migrate from Elastix*) | `.tar` cuyo `backup/versions.xml` nombra FreePBX | `/usr/sbin/tlania_migration.sh` |
| **Migrar desde Issabel 4** (*Migrate from Issabel 4*) | `.tar` cuyo `backup/versions.xml` no trae la versión instalada del programa `tlaniapbx`. En esta versión también lo muestra un respaldo de Issabel 5 (programa `issabelpbx`) | `/usr/sbin/tlania_migration.sh` |
| **Migrar desde FreePBX** (*Migrate from FreePBX*) | `.tgz` de FreePBX cuyo `manifest` trae `pbx_framework_version` | `/usr/sbin/tlania_migration_fpbx.sh` |
| **Desencriptar** (*Decrypt*) | `AAAAMMDDhhmmss….tar.aes256` del respaldo en la nube de Issabel | Pide la frase de paso y deja una entrada `cloudbackup-*` en el listado |

> **Importante.** Falla conocida de esta versión: un respaldo de Issabel 5 muestra **Migrar desde
> Issabel 4** en lugar de **Restaurar**, porque la página solo reconoce la versión del programa
> `tlaniapbx`. `tlania_migration.sh` solo acepta Elastix 2.5 o 4 y la PBX 2.11, así que con ese
> respaldo termina con «Versión de Elastix no compatible o archivo de backup incorrecto», y la
> página puede seguir mostrando «--POR FAVOR ESPERE HASTA QUE FINALICE--» aunque el proceso ya
> terminó: vuelva a abrir **Respaldar/Restaurar**. No use esta vía con un respaldo de Issabel 5
> hasta una compilación posterior.

<!-- CAPTURA PENDIENTE: Sistema → Respaldar/Restaurar con un respaldo antiguo y el botón «Migrar desde Elastix» o «Migrar desde Issabel 4» (S4) -->

Al pulsar el botón, la página muestra la salida del script mientras trabaja. La interfaz lo lanza
como `root` con `tlania-helper migration <archivo>`, que solo acepta un nombre de archivo simple
(letras, números, `.`, `_` y `-`, terminado en `.tar`, `.tgz` o `.tar.gz`) de un archivo regular
dentro de `/var/www/backup`; un `.tgz` va a `tlania_migration_fpbx.sh` y lo demás a
`tlania_migration.sh`. Desde la terminal se usan así:

```sh
tlania_migration.sh -b /var/www/backup/<respaldo>.tar
tlania_migration_fpbx.sh -b /var/www/backup/<respaldo>.tgz
```

| Opción | Qué hace |
|---|---|
| `-b`, `--backup-file ARCHIVO` | Respaldo que se migra |
| `-d`, `--dahdi` | Restaura también `/etc/dahdi` del respaldo. Sin ella (como lo hace la interfaz web) se conservan los archivos DAHDI actuales |
| `-h`, `--help` | Muestra la ayuda |

Qué hace `tlania_migration.sh`, en orden:

1. Abre el respaldo en un directorio de trabajo `/var/spool/tlania_migration.<fecha>.<sufijo>` y
   comprueba las versiones: solo acepta respaldos de Elastix 2.5 o 4 o de la PBX 2.11; con otra
   versión se detiene (`Wrong Elastix Version or Backup File`).
2. Guarda en ese directorio una copia de lo actual: volcados de `asterisk` y `asteriskcdrdb`
   (`*.sql.pre`), `/etc/asterisk`, `/etc/dahdi`, los sonidos propios y los archivos de
   aprovisionamiento (`*.tgz.pre`). Esa copia **no se restaura sola**: es para volver atrás a mano.
3. Carga la base de la PBX en una base temporal y copia a `asterisk` solo las columnas que existen
   en las dos; luego los CDR (`asteriskcdrdb`).
4. Copia los archivos `*_custom.conf` de `/etc/asterisk` (nunca `manager.conf` ni los de conexión a
   la base), las bases SQLite de `/var/www/db` (sin `menu.db`; de `acl.db` agrega los usuarios que
   no son `admin`, sus grupos y los grupos propios, sin permisos), sonidos, astdb, música en espera,
   aprovisionamiento de teléfonos, faxes, correo (buzones de Cyrus y la base del webmail),
   grabaciones (`monitor`) y buzones de voz. Cada paso dice `OK` o `SKIP`.
5. Pone en `/etc/tlania.conf` la contraseña AMI que trae el respaldo, reinicia Asterisk, intenta
   reinstalar los módulos de la PBX que queden rotos o deshabilitados, regenera la configuración
   (`retrieve_conf`) y recarga la PBX (`amportal a r`).

`tlania_migration_fpbx.sh` hace lo mismo con un respaldo de FreePBX 2.11, 12, 13 o 14 (bases de
la PBX y de CDR, astdb, archivos propios de Asterisk, música en espera, sonidos, buzones de voz,
grabaciones y aprovisionamiento) y avisa que **convierte los dispositivos PJSIP en SIP**. En
Tlania, con Asterisk 24, el canal `chan_sip` está deshabilitado ([Troncales](12-troncales.md)):
esas extensiones habrá que recrearlas como PJSIP.

Límites de esta vía: no migra la zona horaria, el firewall, fail2ban ni el certificado; los
módulos de la PBX no se descargan de Internet (Tlania los actualiza con `apt`), así que un módulo
que el respaldo usa y Tlania no trae queda roto; y no tiene reversión: si sale mal, reinstale
Tlania o restaure un respaldo de Tlania hecho antes.

## Fuentes

| Dato o comando | Fuente |
|---|---|
| Opciones, salida, pasos, códigos de salida, espacio, rechazos de `tlania-export` y `tlania-import` | `tlania-export --help` y `tlania-import --help` ejecutados desde tlania-framework `a39f7e0` (`additionals/usr/bin/tlania-export`, `additionals/usr/bin/tlania-import`) |
| Sin actualización en sitio; el sistema antiguo solo se lee | `docs/migration/manifest-v1.md` y `docs/migration/state-inventory.md` (la exportación solo lee el origen) |
| Fuentes admitidas, mejor esfuerzo para Issabel 4/5 | `docs/migration/known-limits.md` (fuentes ensayadas y fuente sin ensayo completo) |
| Qué se migra, se regenera, se informa o no se migra | `docs/migration/state-inventory.md` §2-§14; `docs/migration/path-map.tsv` |
| Orden de los pasos, reversión, informe, `prosodygroup`, `need_reload` | tlania-framework `additionals/usr/share/tlania/import/README.md` |
| Zona horaria | `docs/migration/known-limits.md` (límite de la zona horaria) |
| Contraseña de `admin` del origen tras importar | `docs/migration/known-limits.md` (repetición en QEMU, fuente (a)); `tlania-import --help` (`--keep-admin-password`) |
| Límites sobre Roundcube, la cuota de Cyrus, los textos de `tlaniapbx_settings`, el cortafuegos, `ampusers.password_sha1` y `module_xml.time` | `docs/migration/known-limits.md` |
| Juego de caracteres sin conversión | `docs/migration/state-inventory.md` §2, "Política de juego de caracteres y modo estricto (v1)" |
| Tiempos y tamaños | `docs/migration/known-limits.md` ("Medidas", "Repetición del ensayo en QEMU local") |
| Reversión idéntica (62 de 62) | `docs/migration/known-limits.md` ("Medidas") |
| Sesiones que no pasan | `docs/migration/state-inventory.md` §14 |
| `chan_sip` deshabilitado en Asterisk 24 | [Troncales](12-troncales.md#equivalencias-chan_sip--pjsip) |
| `nft list table inet tlania` | [Primer arranque](06-primer-arranque.md#comprobaciones) |
| `tlania_migration.sh`, `tlania_migration_fpbx.sh`, botones de migración de Respaldar/Restaurar | tlania-system `setup/usr/sbin/tlania_migration.sh` (`parse_args`, `check_versions`, `keep_files`, pasos `restore_*`), `setup/usr/sbin/tlania_migration_fpbx.sh` (`check_versions`), `setup/usr/share/tlania/privileged/migration` (`migration_resolve_backup`, `migration_command`), `modules/backup_restore/index.php` (columna de acción), `modules/backup_restore/restore.php` |

Órdenes del ensayo: `tlania-export --output DIR --dry-run`, `tlania-export --output DIR`,
`sha256sum -c` en los dos lados, `tlania-import --dry-run`, `tlania-import` y
`tlania-import --rollback` tras un fallo provocado (`tests/migration/rehearse.sh`). La copia como
usuario normal con `scp`, `--passphrase-file` y `--status` no constan en los registros del ensayo:
vienen de `--help` y de las pruebas de las herramientas.

## Marcadores pendientes

| Marcador | Lo completa |
|---|---|
| Ensayo con un Issabel 5 real (fuente (c)) | hecho con esta versión: la importación falló (vea el aviso al inicio de la página); falta repetirlo con la compilación que trae las correcciones |
| Cada orden de esta página ejecutada tal como está escrita | una verificación posterior de la página completa, aún pendiente |
