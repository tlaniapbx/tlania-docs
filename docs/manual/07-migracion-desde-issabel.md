# Migración desde Issabel

Los datos de un Issabel 5 (o de un Tlania anterior) pasan a un
Tlania nuevo sobre Debian 13 en dos pasos: `tlania-export` en el sistema antiguo y `tlania-import`
en el Tlania nuevo. **No hay actualización en sitio**: el sistema antiguo solo se
lee, nunca se modifica, y volver atrás consiste en seguir usándolo.

Esta versión **solo migra desde Issabel 5**, de dos maneras que terminan en el mismo `tlania-import`:

- **Desde la web, con el respaldo de Issabel 5** (`issabelbackup-<fecha>-<xx>.tar`, el que crea su
  módulo Respaldar/Restaurar): se sube en **Sistema → Respaldar/Restaurar** y se pulsa **Importar**
  (vea [Importar desde la web](#importar-desde-la-web-respaldarrestaurar)). No hace falta entrar al
  sistema antiguo.
- **Por consola**, con `tlania-export` en el sistema antiguo y `tlania-import` en Tlania (el resto de
  esta página). Copia además lo que el respaldo de Issabel 5 no trae (vea
  [Qué se migra y qué no](#qué-se-migra-y-qué-no)).

Issabel 4, Elastix, FreePBX y otros sistemas no tienen soporte. Un respaldo de Issabel 5 no se
**restaura**: se importa.

> **Ensayado en laboratorio, no en producción.** El procedimiento se ensayó con un sistema Tlania de
> desarrollo, con los respaldos de un Issabel 5 de laboratorio con PHP 8 y con el respaldo real de un
> Issabel 5 sobre Rocky Linux 8. El primer ensayo de ese sistema real se detuvo en varios pasos (fallas
> F-027 a F-033 y SIS-037, corregidas en tlania-framework
> [#52](https://github.com/tlaniapbx/tlania-framework/pull/52)). Con `main` de tlania-framework
> ([#56](https://github.com/tlaniapbx/tlania-framework/pull/56)) y de tlania-system
> ([#44](https://github.com/tlaniapbx/tlania-system/pull/44)), fusionadas el 2026-12-06, la importación
> de ese respaldo (657 MB) desde la web terminó en la máquina virtual de laboratorio (alpha.5 con esos
> cambios): 79 extensiones, troncales, 8 buzones, música en espera y 750 316 registros de llamadas, los
> mismos del origen. Llega a los paquetes en la próxima compilación; con una instalación anterior la
> fila del respaldo no ofrece **Importar** y la importación por consola puede detenerse como en el
> primer ensayo (por ejemplo, «packages has a duplicate name: "kernel"»). Haga primero una prueba
> completa en un equipo aparte y, si un paso falla, vuelva al estado anterior con
> `tlania-import --rollback`.

## Ruta rápida

Desde la web, con el respaldo de Issabel 5:

1. Instale un Tlania nuevo, complete el primer arranque y ponga la misma zona horaria que el sistema
   antiguo.
2. En Issabel 5, cree un respaldo con todo marcado en **Sistema → Respaldar/Restaurar** y descárguelo.
3. En Tlania, **Sistema → Respaldar/Restaurar → Subir**, elija el `issabelbackup-….tar` y pulse
   **Importar** en su fila: primero se analiza (no cambia nada), después **Importar ahora**.
4. Revise las troncales (llegan activas) y haga las
   [comprobaciones](#4-comprobaciones-después-de-importar). Borre el respaldo del servidor cuando ya
   no lo necesite: contiene contraseñas.

Por consola, con `tlania-export`:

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
| Issabel 5 sobre Rocky Linux 8 | `tlania-export` probado en contenedores y en un Issabel 5 real. Su respaldo web (`issabelbackup-*.tar`, issabelpbx 2.12) se importó de extremo a extremo desde la web en la máquina virtual de laboratorio con `main` (próxima compilación); vea el aviso al inicio de la página |
| Issabel 4 sobre CentOS 7 | Sin soporte en esta versión: `tlania-import` rechaza la exportación (vea [Análisis por elemento](#análisis-por-elemento)) |
| Elastix, FreePBX u otros sistemas | Sin soporte: `tlania-export` se niega si no encuentra `/etc/issabel.conf` ni `/etc/tlania.conf` |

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

Lea las líneas `WARNING`, `ITEM` y `ANALYSIS`. Después, la importación:

```sh
tlania-import /home/<usuario>/tlania-export
```

`EXPORT` también puede ser el respaldo de Issabel 5 (`issabelbackup-<fecha>-<xx>.tar`): se convierte
en una exportación dentro de `/var/tmp/tlania-import` y sigue igual. Es lo que hace la web (vea
[Importar desde la web](#importar-desde-la-web-respaldarrestaurar)).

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

Qué hace, en este orden (`restore-point`, `mariadb`, `names`, `sqlite`, `schema`, `files`, `mail`, `dialplan`, `firewall`, `services`, `verify`). La exportación se trata como entrada no confiable: primero se copia a
`/var/tmp/tlania-import` (solo `root`) y cada archivo se comprueba contra el manifiesto y
`SHA256SUMS`, cada miembro de los archivos contra el mapa de rutas y cada volcado de base de datos
contra órdenes del cliente de MariaDB, antes de cambiar nada. Después:

| Paso | Qué hace |
|---|---|
| `restore-point` | Detiene Asterisk y guarda volcados y copias de todo lo que la importación va a escribir en `/var/lib/tlania/import/restore-point` |
| `mariadb` | Borra y carga cada base de datos; las vistas de cada base (por ejemplo, las de los reportes en `asteriskcdrdb`) se conservan, solo se quitan las de la base `mysql` |
| `names` | Sentencias de renombre de Issabel a Tlania, antes del esquema |
| `sqlite` | `/var/www/db`; menús ajustados a los módulos instalados aquí (los menús repetidos se juntan en uno) |
| `schema` | Actualizaciones de los módulos desde las versiones de origen, `install_amp`; después, las tablas que crearon los módulos pasan a la intercalación de su base |
| `files` | Archivos según el mapa de rutas, propietario por nombre |
| `mail` | Cuentas de sasldb, buzones, `reconstruct` |
| `dialplan` | Regenerado, nunca copiado |
| `firewall` | `iptables.db` aplicado, salvo que cortara esta conexión SSH; `ignoreip` de fail2ban |
| `services` | Arranque de servicios |
| `verify` | Compara con el manifiesto e imprime el informe en `/var/lib/tlania/import/report` |

### Análisis por elemento

Antes de cambiar nada, `tlania-import` analiza la exportación elemento por elemento: **adapta lo que se
puede y rechaza lo que no**, y un elemento rechazado no detiene lo demás. Cada elemento queda en una de
tres categorías, y `--dry-run`, la salida de la importación y el informe la dicen en una línea
`ANALYSIS<TAB>elemento<TAB>categoría<TAB>detalle`:

| Categoría | Qué significa | Ejemplos |
|---|---|---|
| `imported` | Se importa tal cual | Una base de datos o un archivo con ruta en el mapa |
| `adapted` | Se importa con un cambio, que el detalle dice | Nombres de Issabel a Tlania, ruta del origen a la de Debian, cuentas del `sasldb2` recreadas con `saslpasswd2`, buzones reconstruidos, listas `ignoreip` de cada jail |
| `rejected` | No se importa; este sistema conserva el suyo, y el detalle dice por qué | Sin fila en el mapa de rutas, solo informe, lo regenera este sistema, astdb en otro formato, `sasldb2` que no es GNU dbm ni Berkeley DB |

Un elemento rechazado nunca se descarta en silencio: queda en las líneas `ANALYSIS` y en el informe.

Una excepción: el elemento **esencial** `mariadb-asterisk` (la configuración de la central: extensiones,
troncales, rutas, colas y buzones, a la que se refieren los demás datos). Si viene en la exportación y no
se puede adaptar, la importación se detiene en las condiciones previas, antes de cambiar nada («essential
item mariadb-asterisk cannot be adapted: …»). Es el caso de una exportación de Issabel 4 (familia `el7`):
esta versión importa desde Issabel 5.

Asterisk se arranca al final solo si estaba en marcha. La salida estándar tiene líneas separadas
por tabuladores: `STEP <paso> <done|failed|skipped|would-run>`, `ITEM`, `ANALYSIS`, `REMOVED <menú>
not-installed` y `WARNING <código> <elemento> <texto>`; el informe agrega líneas `WARN:`. El registro está en
`/var/log/tlania/import.log` (0600); nada secreto se imprime.

## 4. Comprobaciones después de importar

1. `tlania-import --status`: todos los pasos `done`. `verify` compara con el manifiesto; los cambios
   que son migraciones normales de los módulos no lo hacen fallar, sino que quedan como líneas `WARN:`
   del informe, cada una con su motivo: `globals` (las variables de fax pasan a `fax_details`), `modules`,
   `admin`, `notifications`, `pjsipsettings`, los modelos de `endpointconfig`, las reglas de `iptables.db`
   (solo pueden crecer), las estadísticas de `email.db` y `cidlookup_incoming` (los módulos borran las
   filas sin fuente de búsqueda o sin ruta entrante). En esas tablas `verify` comprueba **qué filas**
   siguen, no cuántas hay: perder una fila de una variable que no es de fax, una búsqueda con fuente y
   ruta o una regla del cortafuegos sigue haciendo fallar `verify`, y el informe nombra las claves
   perdidas. Cualquier otra diferencia también lo hace fallar.
2. Lea el informe `/var/lib/tlania/import/report/import-<UTC>.txt`: líneas `ANALYSIS` (qué se importó,
   adaptó o rechazó), advertencias (`WARN:`; por ejemplo, una vista que no se pudo crear), menús
   eliminados (`REMOVED`) y elementos que solo se informan.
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
8. Si usa la API REST (`/pbxapi`), pruebe el acceso con la contraseña web de `admin` (vea
   [API REST](#api-rest-pbxapi-tras-importar)).
9. Borre la exportación en los dos equipos (y los archivos de frase de paso). La copia comprobada de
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
| API REST (`/pbxapi`) | La API acepta la contraseña web de `admin` importada, además de `amiadminpwd` (vea [API REST](#api-rest-pbxapi-tras-importar)) | Nada que hacer; si `admin` tiene doble factor, la API pide el campo `code` |
| Issabel 5 | Importado desde la web en la máquina virtual de laboratorio con `main` (aviso al inicio de la página). Sin confirmar: spool de Cyrus 2.4, iptables y astdb Berkeley | Pruebe primero en un equipo aparte |
| Troncales importadas | Llegan activas, como en el origen | Deshabilítelas hasta conectar la central al proveedor correcto |
| Módulos que Tlania no trae (por ejemplo, `tts`) | Pueden quedar como «módulo roto» | Ninguna; no afectan al resto |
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

## API REST (`/pbxapi`) tras importar

`POST /pbxapi/authenticate` entrega el token de la API (campos `user` o `username`, `password` y, con doble factor, `code`). Acepta dos credenciales:

- El usuario `admin` con **su contraseña web**, comprobada contra `acl.db` igual que el inicio de sesión
  web. Después de importar, es la contraseña del sistema antiguo (o la de Tlania si usó
  `--keep-admin-password`). Ningún otro usuario obtiene token.
- La contraseña de AMI (`amiadminpwd` de `/etc/tlania.conf`), como antes.

**Doble factor.** Si `admin` tiene activado el doble factor (módulo de seguridad de dos factores), la
contraseña web solo emite token si la solicitud trae además el campo `code` con el código vigente, como
en la interfaz web. Sin código, con un código errado, o si el módulo o su licencia no están disponibles,
la API responde 403 y no entrega token (falla cerrado). Si la contraseña de AMI coincide con la contraseña
web de `admin` (lo habitual en una instalación nueva), el código también se exige. A diferencia de la
interfaz web, la API no bloquea tras 5 códigos errados: la protege Fail2Ban por dirección.

**Intentos fallidos.** Contraseña errónea, usuario desconocido o código errado dan el mismo 403, sin
revelar nada, y cada intento escribe en `/var/log/tlania/audit.log` la misma línea que un inicio de
sesión web fallido (`Failed password for …`, `Invalid user …` o `Failed two factore code`), con la
dirección de `REMOTE_ADDR` y sin la contraseña. El filtro `tlania-gui` de Fail2Ban cuenta esas líneas,
de modo que los intentos repetidos por la API también bloquean la dirección
([Cortafuegos y Fail2Ban](09-firewall-fail2ban-portknock.md)). Si `acl.db` falta o está dañada, la API
responde 403 sin cuerpo.

Ejemplo (dirección de documentación; omita `code` si `admin` no tiene doble factor):

```sh
curl -s -X POST http://192.0.2.10/pbxapi/authenticate -d 'user=admin' -d 'password=<contraseña web>' -d 'code=<código>'
```

## Importar desde la web (Respaldar/Restaurar)

**Sistema → Respaldar/Restaurar** importa el respaldo web de un Issabel 5 sin usar la consola. El
paso a paso, con capturas, está en la guía:
[Importar desde Issabel 5](../capacitacion/12-sistema/09-importar-desde-issabel.md).

1. **Subir** el `issabelbackup-<fecha>-<xx>.tar` (conserva su nombre; tamaño máximo de una subida,
   3 GB). En el **Listado de Respaldos** su fila muestra **Importar** en lugar de **Restaurar**.
2. **Importar** lanza el análisis (`tlania-import --dry-run`, no cambia nada) y muestra su informe:
   qué se importa, qué se adapta y qué no.
3. Si se cumplen todas las condiciones aparece **Importar ahora**, con la casilla **Conservar la
   contraseña de admin de este sistema** (marcada: `--keep-admin-password`). La importación corre
   como `root` mediante el ayudante privilegiado del módulo y la página muestra el avance y el
   resultado (`tlania-import --status`, `/var/log/tlania/import.log`).

Lo que la página distingue en el listado:

- **Respaldo de Tlania:** **Restaurar**, como siempre.
- **Respaldo de Issabel 5:** **Importar**. Si se intenta restaurarlo, el servidor lo rechaza («Los
  respaldos de Issabel 5 no se restauran: impórtelos con el botón «Importar» de la lista.»).
- **Respaldo de otro sistema** (Issabel 4, Elastix, FreePBX): «Respaldo no compatible: esta versión solo
  restaura respaldos de Tlania».

Qué hay que saber:

| Tema | Detalle |
|---|---|
| Qué no trae el respaldo | El respaldo web de Issabel 5 no incluye todo lo que copia `tlania-export` (por ejemplo, el correo o las reglas del firewall si no se marcaron). Lo que no trae queda como omitido (`absent`) en el informe |
| Qué no se importa | El código web del origen (`var.www.html.admin.tgz`), la base `mysql` (cuentas y permisos de MariaDB), la configuración de FOP2 (`fop2settings.db`), `a_options.xml` y los enlaces simbólicos: se listan como `WARNING` |
| Una sola a la vez | No se acepta una importación ni `--rollback` mientras corre otra (web o consola), un respaldo o una restauración; mientras corre, los respaldos y las restauraciones se rechazan con el motivo en la página. Varios análisis pueden correr a la vez, pero no con una importación |
| Asterisk | Se detiene durante la importación: las llamadas se cortan |
| Troncales | Llegan **activas**, como en el origen. Revíselas y deshabilite las que no deban usarse antes de conectar la central al proveedor |
| `chan_sip` | El análisis avisa de los dispositivos y troncales `tech=sip` («convert them: sip2pjsip»): no tienen endpoint en Asterisk 24 hasta convertirlos a PJSIP |
| Módulos ausentes | Un módulo que el origen tenía y Tlania no trae (por ejemplo, `tts`) puede aparecer como «módulo roto» en Administración de módulos |
| Deshacer | `tlania-import --rollback` como `root`, en la consola (vea [Si falla o quiere volver atrás](#si-falla-o-quiere-volver-atrás)) |
| Tiempos medidos | Respaldo real de 657 MB en la máquina virtual de laboratorio: análisis de 3,5 a 4 minutos (208 y 240 s), importación de 38 a 43 minutos (2300 y 2570 s) (la mayor parte, 750 316 registros de llamadas y la comprobación final) |

Los botones *Migrar desde Issabel 4*, *Migrar desde Elastix* y *Migrar desde FreePBX* y sus auxiliares ya no existen.

## Fuentes

| Dato o comando | Fuente |
|---|---|
| Opciones, salida, pasos, códigos de salida, espacio, rechazos de `tlania-export` y `tlania-import` | `tlania-export --help` y `tlania-import --help` ejecutados desde tlania-framework `a39f7e0` (`additionals/usr/bin/tlania-export`, `additionals/usr/bin/tlania-import`) |
| Sin actualización en sitio; el sistema antiguo solo se lee | `docs/migration/manifest-v1.md` y `docs/migration/state-inventory.md` (la exportación solo lee el origen) |
| Fuentes admitidas: solo Issabel 5; Issabel 4 sin soporte | Decisión del responsable del proyecto (2026-12-06); `docs/migration/known-limits.md` (fuentes ensayadas) |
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
| Importar desde la web | tlania-framework [#56](https://github.com/tlaniapbx/tlania-framework/pull/56) (`IssabelBackup.class.php`, `tlania-import --help`) y tlania-system [#44](https://github.com/tlaniapbx/tlania-system/pull/44) (`modules/backup_restore`, ayuda del módulo, ayudante `tlaniaimport`); ensayo en la máquina virtual de laboratorio del 2026-12-06 |
| Botones de migración de Respaldar/Restaurar | tlania-system `modules/backup_restore/index.php` (columna de acción); fallas SIS-034 y SIS-035 del [registro](ui/FALLAS.md) |

Órdenes del ensayo: `tlania-export --output DIR --dry-run`, `tlania-export --output DIR`,
`sha256sum -c` en los dos lados, `tlania-import --dry-run`, `tlania-import` y
`tlania-import --rollback` tras un fallo provocado (`tests/migration/rehearse.sh`). La copia como
usuario normal con `scp`, `--passphrase-file` y `--status` no constan en los registros del ensayo:
vienen de `--help` y de las pruebas de las herramientas.

## Marcadores pendientes

| Marcador | Lo completa |
|---|---|
| Ensayo con un Issabel 5 real (fuente (c)) | hecho: el primer ensayo falló; la importación de su respaldo web desde la web terminó con `main` en la máquina virtual de laboratorio (2026-12-06). Falta repetirlo con la compilación que trae las correcciones |
| Cada orden de esta página ejecutada tal como está escrita | una verificación posterior de la página completa, aún pendiente |
