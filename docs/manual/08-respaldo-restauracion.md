# Respaldo y restauración

Tlania respalda la configuración y los datos de la central desde la interfaz web, en
**Sistema → Respaldar/Restaurar** (*System → Backup/Restore*). Un respaldo es un archivo `.tar` que
se guarda en el servidor y que conviene copiar fuera de él.

## Ruta rápida

1. Entre como `admin` y abra **Sistema → Respaldar/Restaurar**.
2. Pulse **Crear un respaldo...**, elija qué incluir (o todo) y créelo; el archivo aparece en el
   **Listado de Respaldos**.
3. Descargue el archivo `tlaniabackup-<AAAAMMDDhhmmss>-<xx>.tar` y guárdelo fuera del servidor.

Para restaurar: en la misma página, elija un respaldo del servidor (o súbalo) y restáurelo.

## Qué conviene saber

| Tema | Detalle |
|---|---|
| Dónde quedan | `/var/www/backup` en el servidor |
| Nombre de los archivos | `tlaniabackup-` + fecha y hora (`AAAAMMDDhhmmss`) + dos caracteres + `.tar`, por ejemplo `tlaniabackup-20261123101530-a7.tar`. Un `.tar` subido desde otro equipo se guarda como `tlaniabackup-<fecha y hora>-up.tar` |
| Tamaño máximo de una subida | 3 GB |
| Respaldos de otros sistemas | Esta página solo **restaura** respaldos de Tlania. En la lista, un respaldo de Tlania muestra **Restaurar**; uno de Issabel 5 (`issabelbackup-*.tar`) muestra **Importar**, que lo pasa a este Tlania con `tlania-import` (vea [Importar un respaldo de Issabel 5](#importar-un-respaldo-de-issabel-5)), y el servidor rechaza restaurarlo; los de Issabel 4, Elastix, FreePBX u otros sistemas aparecen como «Respaldo no compatible» (fallas SIS-034 y SIS-035, reparadas en [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41); **Importar**, en [tlania-system #44](https://github.com/tlaniapbx/tlania-system/pull/44)) |
| Durante una importación | Mientras corre una importación (web o `tlania-import` en la consola) no se puede crear un respaldo ni restaurar: la página muestra «Hay una importación en curso. Espere a que termine e inténtelo de nuevo.» |
| Correo | El respaldo incluye la base de contraseñas de los buzones (`/etc/sasldb2`); al restaurar, los buzones entran con su contraseña y conservan el correo |
| Respaldos programados | En la misma página: **Establecer Respaldo Automático** crea un respaldo diario, semanal o mensual, y **Borrar backups más antiguos que** borra los respaldos con más de 1, 7, 30, 60, 120 o 365 días |

## Importar un respaldo de Issabel 5

Para pasar una central Issabel 5 a un Tlania nuevo basta su respaldo web, sin consola:

1. **Subir** el `issabelbackup-<fecha>-<xx>.tar` (conserva su nombre).
2. **Importar** en su fila: primero se analiza el respaldo (`tlania-import --dry-run`, no cambia nada)
   y la página muestra el informe.
3. Si se cumplen las condiciones (un Tlania recién instalado), **Importar ahora**. Asterisk se
   detiene y la página muestra el avance hasta «Importación terminada».

Las troncales importadas llegan activas: revíselas antes de conectar la central al proveedor. Para
deshacer la importación, `tlania-import --rollback` como `root`. Detalles, límites y tiempos en
[Importar desde la web](07-migracion-desde-issabel.md#importar-desde-la-web-respaldarrestaurar); el
paso a paso con capturas, en la guía:
[Importar desde Issabel 5](../capacitacion/12-sistema/09-importar-desde-issabel.md). La
[migración por consola](07-migracion-desde-issabel.md) (`tlania-export` y `tlania-import`) copia
además lo que el respaldo de Issabel 5 no incluya.

## El motor de respaldo (`backupengine`)

La página de la interfaz no respalda por sí misma: llama, como `root` y a través de
`tlania-helper`, al motor `/usr/share/tlania/privileged/backupengine` (paquete `tlania-system`).
El mismo motor sirve desde la terminal, como `root`:

```sh
/usr/share/tlania/privileged/backupengine --backup --backupfile tlaniabackup-20261123101530-mn.tar --tmpdir /var/www/backup --components all
```

| Opción | Qué hace |
|---|---|
| `--backup` | Crea un respaldo con `--backupfile`, `--tmpdir` y `--components` |
| `--restore` | Restaura los componentes de `--components` del respaldo `--backupfile` que está en `--tmpdir` |
| `--restore --detach` | Igual, pero como la unidad temporal de systemd `tlania-restore` (una sola a la vez); así la usa la interfaz web para que una restauración larga no corte la página. La salida va a `/run/tlania-restore.log` |
| `--restore-status` | Estado de la última restauración con `--detach`: primera línea `STATE running`, `ok`, `failed` o `none`, y después la salida |
| `--automatic` | El respaldo programado: crea `tlaniabackup-<AAAAMMDDhhmmss>-ab.tar` en `/var/www/backup` |
| `--autobackup off\|daily\|weekly\|monthly` | Escribe o borra la tarea del respaldo automático (abajo) |
| `--tmpdir DIR` | Directorio del respaldo; solo se acepta `/var/www/backup` |
| `--backupfile NOMBRE` | Nombre simple (letras, números, `.`, `_`, `-`) terminado en `.tar`, `.tgz` o `.tar.gz`. Para que la página **Respaldar/Restaurar** lo muestre con su fecha y lo pueda eliminar, use la forma `tlaniabackup-<AAAAMMDDhhmmss>-<dos caracteres>.tar` |
| `--components LISTA` | Lista separada por comas: `all`, un grupo o un componente (tabla siguiente). Un nombre desconocido detiene el motor |

| Grupo | Componentes |
|---|---|
| `asterisk` | `as_db` (bases `asterisk` y `asteriskcdrdb`), `as_config_files`, `as_monitor` (grabaciones), `as_voicemail`, `as_sounds`, `as_mohmp3` (música en espera), `as_dahdi` |
| `fax` | `fx_db`, `fx_pdf` |
| `email` | `em_db` (cuentas), `em_mailbox` (buzones) |
| `endpoint` | `ep_db`, `ep_config_files` |
| `otros` | `callcenter_db`, `asternic_db`, `FOP2_settings_db`, `sugar_db`, `vtiger_db`, `a2billing_db`, `mysql_db`, `menus_permissions`, `fop_config` |
| `otros_new` | `calendar_db`, `address_db`, `conference_db`, `eop_db` |

- Dentro del `.tar` van, además de los componentes, `a_options.xml` (lo que se eligió) y
  `versions.xml` (los paquetes instalados).
- Los archivos de trabajo van a `/var/lib/tlania/backupengine`, solo de `root`, y se borran al
  terminar. Se conserva a propósito `/var/lib/tlania/backupengine/safety/`: antes de reemplazar
  un directorio, la restauración guarda ahí su contenido anterior (por ejemplo,
  `etc.asterisk.tgz` o `var.lib.asterisk.moh.tgz`) por si algo sale mal. La siguiente restauración
  del mismo directorio sobrescribe esa copia; si ya no la necesita, puede borrar la carpeta.
- La restauración del correo necesita el paquete `tlania-email-admin`; sin él, `em_db` y
  `em_mailbox` se omiten con un aviso.
- Al restaurar desde **Respaldar/Restaurar** se conserva la contraseña actual del usuario web
  `admin`; `tlania-import` (la [migración](07-migracion-desde-issabel.md)), en cambio, usa la del
  origen, salvo con `--keep-admin-password`.
- Los respaldos de las bases de datos **incluyen funciones y procedimientos almacenados**
  (`mysqldump --routines`; falla SIS-038, reparada en [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41)) y la restauración los recrea con las
  vistas que dependen de ellos; si una vista no se puede crear, la restauración sigue y avisa con su
  nombre. En la VM 110 una restauración recreó 21 rutinas y 54 vistas.

<!-- CAPTURA PENDIENTE: Sistema → Respaldar/Restaurar durante una restauración, con la salida de backupengine en la página (S4) -->

## Tareas programadas

Las dos opciones de la página escriben tareas de `cron`:

| Opción de la página | Archivo | Qué ejecuta |
|---|---|---|
| **Establecer Respaldo Automático**: diario, semanal o mensual | `/etc/cron.d/tlania-automatic-backup` | `backupengine --automatic` como `root` a las 23:59: cada día, cada domingo o el día 30 de cada mes (en febrero no hay respaldo mensual). Apagado, el archivo se borra |
| **Borrar backups más antiguos que** N días | `/etc/cron.daily/rm_backups` | Borra, como `asterisk`, los `*.tar` de `/var/www/backup` con más de N días. Con 0 se quita la tarea |

El respaldo automático incluye `as_db`, `as_config_files`, `as_sounds`, `as_mohmp3`, `as_dahdi` y
los grupos `email`, `fax`, `endpoint`, `otros` y `otros_new`: **no incluye las grabaciones
(`as_monitor`) ni los buzones de voz (`as_voicemail`)**. Para guardarlos, haga un respaldo a mano
que los incluya.

La tarea de borrado la escribe `/usr/share/tlania/privileged/create_rm_crons`, que también sabe
crear `/etc/cron.daily/rm_recordings` (grabaciones de `/var/spool/asterisk/monitor`) y
`/etc/cron.daily/rm_faxes` (`/var/www/faxes`):

```sh
/usr/share/tlania/privileged/create_rm_crons --backups 30
```

| Opción | Días (0 a 36500; 0 quita la tarea) |
|---|---|
| `--backups DÍAS` | Respaldos `*.tar` de `/var/www/backup` |
| `--recordings DÍAS` | Grabaciones de `/var/spool/asterisk/monitor` |
| `--faxes DÍAS` | Faxes de `/var/www/faxes` |

Una versión anterior escribía el respaldo automático en `/etc/cron.d/automatic_backup.cron`, que
el `cron` de Debian ignora por el punto en el nombre; al instalar o actualizar `tlania-system` ese
archivo se pasa al nombre nuevo cuando solo contiene órdenes del motor, y el motor lo borra cada
vez que escribe el horario.

## Recomendaciones

- Copie los respaldos a otro equipo: un respaldo que solo vive en el servidor se pierde con él.
- Antes de actualizar o migrar, haga un respaldo completo.
- Pruebe una restauración de vez en cuando en un equipo aparte.
- Si usa el respaldo automático, copie también a mano las grabaciones y los buzones de voz, que
  ese respaldo no incluye.
