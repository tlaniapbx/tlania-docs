<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Registro de fallas de la interfaz web

Fallas encontradas al probar la interfaz web de Tlania en la ISO: primero en la central de laboratorio 205, con tarjeta DAHDI, y desde el 2026-12-04 también en una segunda central sin tarjeta, con una troncal SIP hacia una pasarela. Cada falla lleva los pasos para reproducirla, lo observado, lo esperado, la imagen de evidencia, la causa (con archivo y línea cuando se conoce), la reparación y su estado. Este archivo se genera con `tools/manual-shots/failures_register.py` a partir de `fallas/*.md` y `fallas/gestion.json`; no se edita a mano.

**Estados.** *En `main`*: la corrección está fusionada en `main` de su repositorio (con el enlace a su solicitud de cambios cuando la tiene) y entra en la ISO cuando se generen los paquetes y se reconstruya. *Reparada en rama*: la corrección existe, tiene prueba y se comprobó en la central de laboratorio, pero no estará en la ISO hasta que la rama se fusione a `main` (véase `REPARACIONES.md`). *Reparada en parte*: una parte está reparada y otra sigue abierta. *Abierta*: documentada para la próxima ISO. *No reproducible*: se vio una vez y no se pudo repetir.

**Gravedad.** Alta: pérdida de función, riesgo de datos, de seguridad o de privacidad, o bloqueo. Media: función degradada o contenido ilegible que afecta al uso. Baja: texto, ortografía o estética.

## Resumen

Total: **253** fallas (212 en `main`, 29 reparadas en rama, 1 reparada en parte, 8 abiertas, 3 no reproducibles).
SEG-000 solo remite a F-001 y no se cuenta dos veces.

| Área | Total | En `main` | Reparadas en rama | En parte | Abiertas | No reproducibles |
|---|---:|---:|---:|---:|---:|---:|
| Transversal | 39 | 31 | 3 | 1 | 4 | 0 |
| Sistema | 40 | 37 | 3 | 0 | 0 | 0 |
| Mi extensión | 2 | 2 | 0 | 0 | 0 | 0 |
| Extras | 2 | 1 | 0 | 0 | 0 | 1 |
| Menú PBX | 13 | 11 | 2 | 0 | 0 | 0 |
| Módulos PBX a-l | 55 | 52 | 2 | 0 | 1 | 0 |
| Módulos PBX m-z | 33 | 28 | 2 | 0 | 2 | 1 |
| Reportes | 18 | 16 | 2 | 0 | 0 | 0 |
| Agenda | 9 | 6 | 2 | 0 | 1 | 0 |
| Correo | 14 | 9 | 5 | 0 | 0 | 0 |
| Seguridad | 28 | 19 | 8 | 0 | 0 | 1 |
| **Total** | **253** | **212** | **29** | **1** | **8** | **3** |

| Gravedad | Total | En `main` | Reparadas en rama | En parte | Abiertas | No reproducibles |
|---|---:|---:|---:|---:|---:|---:|
| Alta | 21 | 21 | 0 | 0 | 0 | 0 |
| Media | 66 | 62 | 2 | 0 | 2 | 0 |
| Baja | 166 | 129 | 27 | 1 | 6 | 3 |

## Para la próxima ISO

Lo que sigue abierto (o abierto en parte), de más a menos grave y agrupado por repositorio. Una falla que afecta a dos repositorios aparece bajo los dos.

### Prioridad alta

- Ninguna.

### tlania-agenda

- **AGE-006** (media): Libreta de Direcciones (`menu=address_book`): mensaje de campos obligatorios — Quitar las llaves.

### tlania-distro

- **F-026** (baja): Primer arranque tras instalar desde la ISO: errores de `saslpasswd2` en el diario (reinstalación de la VM 110 con la ISO de `main`, 2026-12-05) — Localizar qué script llama a `saslpasswd2 -d` en el primer arranque y omitir el borrado cuando la entrada no exista.
- **F-038** (baja): Módulo TTS (`tlaniaPBX`, paquete `tlaniapbx-module-tts`) (Recorrido con el tema tlania (2026-12-06), R-26) — **Decidido por el responsable (2026-12-06):** «el modulo tts se va a cambias dejalo como deuda tecnica».

### tlania-docs

- **F-018** (baja): Instalación y primer arranque: textos, duraciones y pantallas de la guía y del manual (D7, D10 y D11) (Validación de beta.1 (2026-12-05)) — Faltan las capturas de las pantallas nuevas de D7, D10 y D11 (marcadas «CAPTURA PENDIENTE» en la guía).

### tlania-framework

- **F-036** (baja): Ayuda (botón *Ayuda*): ilustraciones con el tema oscuro (Recorrido con el tema tlania (2026-12-06), R-24) — Recapturar las imágenes de la ayuda con el tema `tlania` (claro) o servir dos juegos según `data-tl-mode`.

### tlania-system

- **F-034** (media): Respaldo de Issabel que desaparece de la carpeta de respaldos (Recorrido con el tema tlania (2026-12-06), R-06; por confirmar) — Reproducir: copiar el respaldo, intentar migrar, revisar la carpeta; luego ejecutar `tlania-import` y revisar de nuevo.

### tlania-theme

- **F-036** (baja): Ayuda (botón *Ayuda*): ilustraciones con el tema oscuro (Recorrido con el tema tlania (2026-12-06), R-24) — Recapturar las imágenes de la ayuda con el tema `tlania` (claro) o servir dos juegos según `data-tl-mode`.
- **PBA-048** (baja): Control de flujo (`display=daynight`) y Grupos horarios (`display=timegroups`) (Recorrido con el tema tlania (2026-12-06), R-23) — Hacer la barra `position: sticky; bottom: 0` dentro del marco, o ajustar la altura del contenedor.

### tlaniaPBX

- **F-038** (baja): Módulo TTS (`tlaniaPBX`, paquete `tlaniapbx-module-tts`) (Recorrido con el tema tlania (2026-12-06), R-26) — **Decidido por el responsable (2026-12-06):** «el modulo tts se va a cambias dejalo como deuda tecnica».
- **PBA-048** (baja): Control de flujo (`display=daynight`) y Grupos horarios (`display=timegroups`) (Recorrido con el tema tlania (2026-12-06), R-23) — Hacer la barra `position: sticky; bottom: 0` dentro del marco, o ajustar la altura del contenedor.
- **PBZ-004** (baja): `display=restart`, `sipsettings`, `weakpasswords` — Medir la espera en `restart` y `sipsettings` y confirmar la causa; `weakpasswords` espera la respuesta del servidor.
- **PBZ-030** (baja): Servidor PHPAGI y PIN Sets (`phpagiconf`, `pinsets`): erratas en la ayuda — Corregir las dos cadenas.

## Detalle de las fallas

### Transversal

#### F-001 · alta · En `main`

- **Página:** `index.php?menu=pbxadmin` (Configuración PBX)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Entrar como administrador. 2. Abrir Configuración PBX de 3 a 5 veces seguidas en unos minutos.
- **Observado:** Cada apertura dejaba dos líneas `AH01797: client denied by server configuration` en el registro de errores de Apache (`/admin/index.cgi` e `index.pl`). Fail2Ban las contaba en la jaula `apache-auth` y **bloqueaba la dirección del propio administrador durante 12 horas** (pérdida total de acceso web, SSH y ping a la central desde ese equipo).
- **Esperado:** Abrir la página no debe generar errores ni bloqueos.
- **Evidencia:** Registro de Apache y de Fail2Ban del 2026-12-02 (entradas a las 00:02, 00:04 y 00:06 y bloqueo a las 00:06:50). Tras la reparación: 6 aperturas en un minuto sin ninguna línea nueva de `AH01797` y sin bloqueo.
- **Causa:** Apache **suma** las directivas `DirectoryIndex` de un mismo contexto en lugar de sustituirlas. La lista de Debian (`index.html index.cgi index.pl index.php ...`) quedaba delante de la nuestra, y `admin/.htaccess` empieza con `Deny from all`: `index.cgi` e `index.pl` no existen, pero caen bajo la denegación y producen el error. `tlania.conf` sí alcanza a `/admin`; la sospecha inicial de que no llegaba era falsa.
- **Reparación:** `DirectoryIndex disabled` antes de la lista propia, en `additionals/etc/apache2/conf-available/tlania.conf` de `tlania-framework`. Se deja la jaula `apache-auth` como está: protege de escáneres y la causa ya no se produce.
- **Estado:** Reparada en la rama `fix/ui-admin-directoryindex` de `tlania-framework` (commit `c964644`), con la comprobación nueva de `tests/web_dropins_test.sh`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### F-002 · media · En `main`

- **Página:** Menú del usuario › Cambiar clave (`a.setadminpassword`, cualquier página)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Con la ventana a 1366x900, abrir el menú del usuario (arriba a la derecha). 2. Elegir cambiar la clave.
- **Observado:** El diálogo «Cambiar clave de Tlania» mide 160 px: el formulario necesita 209 px y solo se ven 140; el botón «Actualizar» queda 20 px por debajo del borde y solo se alcanza desplazando dentro del diálogo, cosa que nadie ve.
- **Esperado:** El diálogo muestra los tres campos y el botón sin desplazarse.
- **Evidencia:** Medido en la central de laboratorio alpha.4 (2026-12-03): botón a 572 px, borde del diálogo a 552 px. Con 240 px: botón a 532 px, borde a 592 px.
- **Causa:** `ShowModalPopUP(arrData['title'], 380, 160, ...)` en `framework/html/libs/js/base.js:212` fija la altura; el contenido usa `top:40px; bottom:20px` (base.js:134-135).
- **Reparación:** Altura 240 en esa llamada (o calcularla del contenido).
- **Estado:** Reparada en la rama `fix/ui-change-password-dialog` de `tlania-framework` (commit `f030ed1`), con la comprobación nueva de `tests/theme_modal_test.sh`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-framework #18](https://github.com/tlaniapbx/tlania-framework/pull/18).

#### F-003 · media · En `main`

- **Página:** `/admin/config.php` abierto directamente (fuera del marco de Tlania)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Entrar como administrador. 2. Abrir `https://<central>/admin/config.php` en una pestaña nueva.
- **Observado:** La PBX se ve con el tema morado y el logotipo de Issabel, no con el aspecto de Tlania. Dentro de *PBX › Configuración PBX* se ve bien.
- **Esperado:** El mismo aspecto de Tlania, entre por el menú o directo.
- **Evidencia:** Capturas de la guía de capacitación del 2026-12-03 (los pasos se rehicieron dentro del marco por esta razón).
- **Causa:** El aspecto de Tlania se inyecta solo en el marco (`tlania-framework/framework/html/themes/tania3/js/tania.js:60-70` carga `tania-pbx.css`, que depende de `html[data-tlania-theme]`). Sin el marco, `tlaniaPBX/framework/amp_conf/htdocs/admin/views/header.php:46-51` carga `assets/css/mainstyle.css` (morado) porque `BRAND_CSS_ALT_MAINSTYLE` está vacío (`framework/initial_settings.csv:127`), y el logotipo es `BRAND_IMAGE_TANGO_LEFT = images/tango.png` (`initial_settings.csv:136`).
- **Reparación:** Que `header.php` cargue `tania-fonts.css`, `tania-tokens.css` y `tania-pbx.css` y ponga `data-tlania-theme` cuando la página no está en el marco, o fijar `BRAND_CSS_ALT_MAINSTYLE` y `BRAND_IMAGE_TANGO_LEFT` a recursos de Tlania.
- **Estado:** Reparada. Decisión del responsable del proyecto (2026-12-04): «aplica el tema de tlania». `header.php` carga las hojas del tema de Tlania (`tania-fonts.css`, `tania-tokens.css`, `tania-pbx.css`) y aplica el modo claro u oscuro guardado, y `menu.php` muestra la marca de Tlania en lugar de `images/tango.png` (un logotipo propio del administrador se respeta). Rama `fix/pbx-admin-tlania-theme` de `tlaniaPBX` (commit `356bf4b5`), con la prueba nueva `tests/admin_tlania_theme_test.php`. **En `main`**: [tlaniaPBX #32](https://github.com/tlaniapbx/tlaniaPBX/pull/32).

#### F-004 · media · En `main`

- **Página:** API REST `pbxapi` (`/pbxapi/...`)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Pedir un token. 2. `PUT /extensions/<n>`, `POST /trunks` o `POST /inboundroutes` con datos válidos.
- **Observado:** `PUT /extensions` responde 500 «Undefined array key callerid_override.emergency» (después «voicemail.enabled») y deja la extensión a medio crear (usuario sin dispositivo); `POST /trunks` responde 409 «Field 'trunkid' doesn't have a default value»; `POST /inboundroutes` responde 500 «Undefined array key 0».
- **Esperado:** Las escrituras crean el objeto o devuelven un error de validación sin dejar datos a medias.
- **Evidencia:** Laboratorio alpha.4, 2026-12-03 (VM 205).
- **Causa:** Código de PHP 7 en PHP 8: el manejador de errores de `lib/base.php` convierte los avisos de claves faltantes en errores (`pbxapi/controllers/extensions.php`, `trunks.php`, `inboundroutes.php`, `pbxapi/models/rest.php:361`); `trunks` no asigna `trunkid`.
- **Reparación:** Dar valores por omisión a los campos opcionales, asignar `trunkid` y probar cada escritura de la API en PHP 8.
- **Estado:** Reparada en la rama `fix/pbxapi-php8-writes` de `tlania-framework` (commits `f4047b2`, `ba5a48b`, `90f5a76` y `23e844a`), con la prueba nueva `tests/pbxapi_writes_php8_test.php`, que falla sobre `main` y pasa en la rama. Además de PHP 8, la central usa MariaDB en modo estricto: la rama da valor a `trunkid`, `flags` y `mohclass`, corrige los borrados y quita filas viejas de un `trunkid` reutilizado. Verificada en la central de laboratorio: por la API se creó y borró una extensión, troncales y una ruta entrante, sin errores ni restos. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-framework #21](https://github.com/tlaniapbx/tlania-framework/pull/21).

#### F-005 · baja · En `main`

- **Página:** Ruta saliente sin troncal libre (`macro-outisbusy`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Marcar a la calle cuando todas las troncales de la ruta están ocupadas o con alarma.
- **Observado:** Se oye «todos los circuitos están ocupados» y luego nada: el aviso `pls-try-call-later` («intente más tarde») no existe en la central, ni en español ni en inglés.
- **Esperado:** Los dos avisos completos.
- **Evidencia:** `/etc/asterisk/extensions_additional.conf` (contexto `macro-outisbusy`) y búsqueda en `/var/lib/asterisk/sounds`, 2026-12-04.
- **Causa:** El generador del plan de marcado pide `pls-try-call-later` (`tlaniaPBX/core/functions.inc.php` en `macro-outisbusy` y seis lugares de `outroutemsg/functions.inc.php`), un aviso que ningún paquete de sonidos de la ISO trae. Los sonidos base de Asterisk lo llaman `please-try-call-later`, y ese sí está instalado en español y en inglés.
- **Reparación:** Usar `please-try-call-later` en los dos módulos.
- **Estado:** Reparada en la rama `fix/pbx-busy-prompt-name` de `tlaniaPBX` (commit `a8949205`), con la prueba nueva `tests/busy_prompt_test.php`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio: tras regenerar el plan de marcado, una llamada de prueba reprodujo `all-circuits-busy-now` y `please-try-call-later` en español. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlaniaPBX #28](https://github.com/tlaniapbx/tlaniaPBX/pull/28).

#### F-006 · alta · En `main`

- **Página:** Instalación desde la ISO en un equipo con BIOS (SeaBIOS)
- **Repositorio:** tlania-distro
- **Pasos:** 1. Arrancar la ISO 0.1.0-alpha.4 en una máquina virtual con firmware BIOS (SeaBIOS). 2. Elegir la instalación automática.
- **Observado:** La instalación se detiene en «Configuración de grub-pc» y pide el dispositivo donde instalar GRUB.
- **Esperado:** La instalación termina sin preguntas y deja GRUB en el disco principal.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** `iso/preseed/preseed.cfg` no responde `grub-installer/bootdev`; con BIOS (grub-pc) el instalador de Debian lo pregunta.
- **Reparación:** Agregar `d-i grub-installer/bootdev string default` al preseed.
- **Estado:** Reparada en la rama `fix/iso-preseed-grub-bootdev` de `tlania-distro` (commit `89d68c2`, PR #35), con la prueba nueva `tests/install/preseed_bootloader_test.sh`, que falla sobre `main` y pasa en la rama. Falta comprobarla con una ISO reconstruida. **En `main`**: [tlania-distro #35](https://github.com/tlaniapbx/tlania-distro/pull/35).

#### F-007 · media · En `main`

- **Página:** Plan de marcado: `/etc/asterisk/extensions_override_tlania.conf` y `extensions_additional.conf` (QA-005)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. En la central, buscar «macro-hangupcall» en `/var/log/asterisk/full`. 2. Ver las líneas 2648-2655 de `extensions_additional.conf`.
- **Observado:** `[macro-hangupcall]` está definido en los dos archivos. En cada carga del plan de marcado (21 en el registro) Asterisk avisa 5 veces «Unable to register extension 's' priority 1..5 in 'macro-hangupcall', already in use» y «Context 'macro-hangupcall-custom' already included», más 105 «Unable to register extension at line 2652..» de `extensions_additional.conf`. Hoy gana el primero y el segundo se descarta en silencio: los cambios del generador no surten efecto.
- **Esperado:** Un solo contexto, sin avisos en la carga.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `/var/log/asterisk/full`.
- **Causa:** El generador (`core/functions.inc.php` de tlaniaPBX) y el override de tlania-distro definen el mismo contexto.
- **Reparación:** Dejar un solo origen de `[macro-hangupcall]` (el override o el generador) y comprobar que la carga no avisa.
- **Estado:** Reparada en la rama `fix/dialplan-load-warnings` de `tlaniaPBX` (commit `51c62e3c`): el generador ya no escribe en `extensions_additional.conf` el plan de marcado que define `extensions_override_tlania.conf`, así que queda una sola copia de `[macro-hangupcall]` (la del override). Prueba: `framework/tests/dialplan_override_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04: junto con F-009, los avisos de una recarga del plan de marcado bajaron de 33 a 0. **En `main`**: [tlaniaPBX #39](https://github.com/tlaniapbx/tlaniaPBX/pull/39).

#### F-008 · media · En `main`

- **Página:** Registro de Asterisk (`/var/log/asterisk/full`): pila del plan de marcado (QA-006)
- **Repositorio:** tlania-asterisk
- **Pasos:** 1. Ejecutar `grep -c "Maximum PBX stack" /var/log/asterisk/full`.
- **Observado:** 513 avisos `pbx.c: Maximum PBX stack (512) exceeded. Too many includes?` (unos 24 por carga; el primero a las 11:29:17). Sugiere un ciclo de `include =>` entre contextos. Causa no confirmada.
- **Esperado:** Ningún aviso; sin ciclo de includes.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `/var/log/asterisk/full`.
- **Causa:** Probable ciclo de `include =>` en el plan de marcado generado; sin confirmar.
- **Reparación:** Localizar el ciclo (por ejemplo con `dialplan show` de los contextos que más se repiten) y romperlo.
- **Estado:** Causa hallada: no hay ciclo de `include =>` (el grafo de los 261 contextos de la central no tiene ciclos). Es un fallo de Asterisk 24.0.0 en `main/pbx.c`: al recargar, una sugerencia (*hint*) que ya no está en el plan nuevo se busca en modo *bypass*, y esa búsqueda sigue los `include` del mismo contexto sin reconocer que ya pasó por él, hasta llenar la pila de 512. Reparada en la rama `fix/pbx-bypass-include-recursion` de `tlania-asterisk` (commit `b2922b9b`) con el parche quilt `debian/patches/pbx-bypass-no-includes.patch` y la prueba `tests/pbx_hint_merge_test.sh`. Llega a las centrales con el paquete `tlania-asterisk` 24.0.0-13. **En `main`**: [tlania-asterisk #9](https://github.com/tlaniapbx/tlania-asterisk/pull/9).

#### F-009 · baja · En `main`

- **Página:** Registro de Asterisk: patrones `_.` (QA-007)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Buscar «strongly discouraged» en `/var/log/asterisk/full`.
- **Observado:** 448 avisos «The use of '_.' for an extension is strongly discouraged» (`extensions.conf` líneas 127, 139, 140, 141 y 364 en `extensions_additional.conf`).
- **Esperado:** Usar `_X.` o `_.` solo donde haga falta.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `/var/log/asterisk/full`.
- **Causa:** Patrones `_.` heredados en `extensions.conf` y en el generador.
- **Reparación:** Cambiar los patrones a `_X.` donde sea posible.
- **Estado:** Reparada en la rama `fix/dialplan-load-warnings` de `tlaniaPBX` (commit `e3f8f575`): `extensions.conf`, `targeted-chanspy`, `ext-did-catchall` y las troncales PJSIP dejan de usar el patrón `_.`. Prueba: `framework/tests/dialplan_wildcard_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04: junto con F-007, los avisos de una recarga del plan de marcado bajaron de 33 a 0. **En `main`**: [tlaniaPBX #39](https://github.com/tlaniapbx/tlaniaPBX/pull/39).

#### F-010 · baja · En `main`

- **Página:** Registro de Asterisk: archivos de configuración ausentes (QA-008)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Reiniciar o recargar Asterisk. 2. Leer `/var/log/asterisk/full`.
- **Observado:** En cada arranque o recarga hay ERROR/WARNING por archivos de configuración ausentes: `pjsip_wizard.conf` (231), `ari.conf` (99), `geolocation.conf` (42), `websocket_client.conf` (39), `pjproject.conf`, `chan_websocket.conf`, `aeap.conf`, `res_config_sqlite3.conf`, `res_ldap.conf`, `cli_aliases.conf`, `statsd.conf` y `minivm.conf` («Module activated with default settings»). Tapan errores reales.
- **Esperado:** Entregar los archivos (vacíos o de muestra) o descargar (`noload`) los módulos que no se usan.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `/var/log/asterisk/full`.
- **Causa:** El paquete de configuración no entrega esos archivos.
- **Reparación:** Agregar archivos de muestra al paquete o `noload` en `modules.conf`.
- **Estado:** Reparada en la rama `fix/asterisk-config-noise` de `tlaniaPBX` (commit `fc160780`): 13 archivos de configuración sin directivas (un comentario y `#tryinclude <nombre>_custom.conf`), que `install_amp` crea donde faltan sin tocar los que modifique el administrador. Prueba: `framework/tests/asterisk_config_noise_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04: los ERROR y WARNING del arranque de Asterisk bajaron de 162 a 10 (junto con F-011). **En `main`**: [tlaniaPBX #40](https://github.com/tlaniapbx/tlaniaPBX/pull/40).

#### F-011 · baja · En `main`

- **Página:** Módulos de Asterisk (`asterisk -rx 'module show'`) (QA-009)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Ejecutar `asterisk -rx "module show"`.
- **Observado:** 21 módulos «Not Running», entre ellos de clase `core`: `app_followme`, `cdr_custom`, `cel_custom`, `cdr_manager`, `app_agent_pool`, `res_stun_monitor`; `modules.conf` no tiene `noload` para ellos. Falta confirmar que no se usan (Find-Me/Follow-Me del módulo `findmefollow`).
- **Esperado:** Módulos necesarios cargados, o `noload` explícito para los que no se usan.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `asterisk -rx "module show"`.
- **Causa:** Faltan archivos de configuración de esos módulos (ver F-010).
- **Reparación:** Confirmar el uso de cada módulo; cargar los necesarios y poner `noload` a los demás.
- **Estado:** Reparada en la rama `fix/asterisk-config-noise` de `tlaniaPBX` (commit `fc160780`): `noload` en `modules.conf` para los 19 módulos que Tlania no usa y que siempre rechazaban cargar, y para `res_config_sqlite3` y `res_config_ldap`; `app_festival` y `pbx_dundi` siguen igual y arrancan cuando el administrador crea su archivo. Prueba: `framework/tests/asterisk_config_noise_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04: de 21 módulos «Not Running» quedan 2 (`app_festival` y `pbx_dundi`, a propósito). **En `main`**: [tlaniaPBX #40](https://github.com/tlaniapbx/tlaniaPBX/pull/40).

#### F-012 · baja · En `main`

- **Página:** Apache: certificado y nombre del servidor (`/var/log/apache2/error.log`) (QA-011)
- **Repositorio:** tlania-firstboot
- **Pasos:** 1. Reiniciar Apache. 2. Leer `/var/log/apache2/error.log`.
- **Observado:** En cada arranque: `AH01909: tlania.localdomain:443:0 server certificate does NOT include an ID which matches the server name` (9 veces en el historial).
- **Esperado:** Certificado con el nombre del servidor, o `ServerName` coherente con él.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `/var/log/apache2/error.log`.
- **Causa:** El certificado autofirmado no incluye el nombre que usa `tlania-ssl.conf`.
- **Reparación:** Generar el certificado con el nombre del servidor o ajustar `ServerName`.
- **Estado:** Reparada en la rama `fix/qa-dec04-cert-name` de `tlania-firstboot` (commit `0135a200`): el certificado autofirmado nombra también el nombre completo del equipo en `subjectAltName` (`DNS:tlania,DNS:tlania.localdomain`); un certificado que ya existe no se toca. Prueba: `tests/self_signed_test.sh`. **En `main`**: [tlania-firstboot #13](https://github.com/tlaniapbx/tlania-firstboot/pull/13).

#### F-013 · baja · En `main`

- **Página:** PHP-FPM (`/var/log/php8.4-fpm.log`): `asterisk -rnx` (QA-012)
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Leer `/var/log/php8.4-fpm.log`.
- **Observado:** `[pool tlania] child … said into stderr: "'n' option is not compatible with remote console mode and has no effect."` (13:03:33 y 13:03:46, antes del rastreo): algún script PHP llama a `asterisk -rnx`.
- **Esperado:** Sin avisos; quitar `-n`.
- **Evidencia:** Rastreo de QA de la segunda central de laboratorio (VM 110, 2026-12-04); sin imagen. `/var/log/php8.4-fpm.log`.
- **Causa:** Un script PHP usa `asterisk -rnx`. Por localizar (buscar `asterisk -rn` en `tlaniaPBX`, `tlania-reports` y `tlania-pbx`).
- **Reparación:** Localizar la llamada y quitar la opción `-n`.
- **Estado:** Reparada en la rama `fix/asterisk-cli-remote-option` de `tlania-pbx` (commit `4bdbe399`): la página *CLI de Asterisk* (`modules/asterisk_cli/index.php`) llama a `asterisk -rx` en lugar de `-rnx`; la salida es la misma. Prueba: `tests/modules_test.php`. **En `main`**: [tlania-pbx #18](https://github.com/tlaniapbx/tlania-pbx/pull/18).

#### F-014 · media · En `main`

- **Página:** Botones claros `is-light`, `is-info` y `is-link` de la PBX (`/admin`: Troncales, Anuncios, Lista negra, Callback, Reiniciar, Música en espera, Ruta dinámica y otras) (QA ronda 3, 2026-12-05, TEM-001)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar el tema a *tania* o *tania2* en modo claro. 2. Abrir PBX › Configuración PBX › Troncales (también `announcement`, `blacklist`, `callback`, `dynroute`, `music`, `restart`). 3. Mirar los botones «Duplicar Troncal», «Restaurar», «Volver» y similares. 1366 y 390 px.
- **Observado:** El texto de los botones claros es lila muy pálido sobre fondo lila pálido: contraste de 1.29:1 en *tania* (`rgb(226,198,255)` sobre `rgb(240,234,246)`), 1.31:1 en *tania2* (`rgb(120,231,221)` sobre `rgb(238,243,239)`) y 1.30:1 y 1.21:1 en Música en espera. Los botones casi no se leen y parecen deshabilitados. En *tania3* y en el modo oscuro no ocurre.
- **Esperado:** Botones legibles, con contraste de al menos 4.5:1 en todos los temas y modos.
- **Evidencia:** [qa3-f-014-trunks-tania-claro.png](../img/ui/pbx-m-z/fallas/qa3-f-014-trunks-tania-claro.png), [qa3-f-014-trunks-tania2-claro.png](../img/ui/pbx-m-z/fallas/qa3-f-014-trunks-tania2-claro.png). Medición del rastreo de la ronda 3.
- **Causa:** `tlania-framework/framework/html/themes/tania/css/tania-pbx.css:141` y la misma regla en `tania2`: los botones `.is-light` usan `color: var(--tl-lilac-light)`, un color claro fijo, sobre `--tl-surface-raised`, que en el modo claro también es claro.
- **Reparación:** Usar en el modo claro un color de texto oscuro (token de texto del tema) para `.button.is-light`, `.is-link.is-light` e `.is-info.is-light`, y comprobar 4.5:1 en *tania* y *tania2*.
- **Estado:** Reparada (QA ronda 3): los botones `.is-light` usan `var(--tl-link)` en *tania* y *tania2* (`tania-pbx.css`); contraste de al menos 4.5:1. Prueba `tests/theme_parity_contrast_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlania-framework #41](https://github.com/tlaniapbx/tlania-framework/pull/41).

#### F-015 · baja · En `main`

- **Página:** Texto de aviso ámbar en tema *tania* claro: Reglas del cortafuegos (`index.php?menu=sec_rules` y `sec_firewall`), Añadir IVR (`display=ivr&action=add`) y Configuración SIP (`display=sipsettings`) (QA ronda 3, 2026-12-05, TEM-004)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar el tema a *tania* en modo claro. 2. Abrir Seguridad › Cortafuegos › Reglas, PBX › IVR › Añadir y PBX › Configuración › Configuración SIP. 3. Mirar los textos de aviso sobre fondo ámbar. 1366 y 390 px.
- **Observado:** El texto de los avisos es marrón oscuro (`rgb(42,24,0)`) sobre ámbar (`rgb(161,92,0)`): contraste de 3.29:1, por debajo de 4.5:1. Se lee con esfuerzo, sobre todo a 390 px.
- **Esperado:** Contraste de al menos 4.5:1 en los avisos.
- **Evidencia:** [qa3-f-015-sec-rules-tania-claro.png](../img/ui/seguridad/fallas/qa3-f-015-sec-rules-tania-claro.png), [qa3-f-015-sipsettings-tania-claro.png](../img/ui/pbx-m-z/fallas/qa3-f-015-sipsettings-tania-claro.png), [qa3-f-015-ivr-add-tania-claro-390.png](../img/ui/pbx-a-l/fallas/qa3-f-015-ivr-add-tania-claro-390.png).
- **Causa:** `tlania-framework/framework/html/themes/tania/css/tania-tokens.css`: el tema *tania* claro no definía `--tl-on-warning` en blanco y el texto oscuro sobre `--tl-warning` daba 3.3:1 (*tania2* ya lo tenía).
- **Reparación:** Aclarar el fondo del aviso (o usar texto negro puro) en *tania* claro hasta llegar a 4.5:1.
- **Estado:** Reparada (QA ronda 3): `--tl-on-warning:#fff` en *tania* claro (5.2:1). Prueba `tests/theme_parity_contrast_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlania-framework #41](https://github.com/tlaniapbx/tlania-framework/pull/41).

#### F-016 · baja · En `main`

- **Página:** Instalación desde la ISO con BIOS: menú de arranque (D1) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Arrancar la ISO de beta.1 en una máquina virtual con BIOS (SeaBIOS). 2. Mirar el menú de arranque.
- **Observado:** El menú de BIOS (isolinux) dice «Install Tlania PBX 0.1.0 alpha.4», «(graphical)» y «Rescue», con el título «Tlania PBX 0.1.0 alpha.4» y la cuenta «Automatic boot in 9 seconds...»; la opción elegida va resaltada, sin asterisco. El manual (03) decía que «el mismo menú aparece con BIOS y con UEFI» y la guía solo mostraba el GRUB de UEFI («GNU GRUB version 2.12-…», opción con asterisco).
- **Esperado:** Las páginas describen cada menú (BIOS y UEFI) como se ve.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05). Desviación D1 del registro de la instalación.
- **Causa:** Texto del manual y de la guía escrito solo con el menú de UEFI a la vista.
- **Reparación:** Describir los dos menús y rotular la imagen actual como UEFI; tomar la captura del menú BIOS.
- **Estado:** Reparada (validación beta.1, D1): manual 03 y guía 01-instalacion describen los dos menús con una tabla de diferencias; la guía lleva una marca de captura pendiente del menú BIOS (se toma en la tarea de capturas). **En `main`**: [tlania-docs #13](https://github.com/tlaniapbx/tlania-docs/pull/13).

#### F-017 · media · En `main`

- **Página:** Primer arranque tras instalar desde la ISO: recuperación del diario y errores de `systemd-ssh-generator` en la consola (D8) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-distro
- **Pasos:** 1. Instalar la ISO de beta.1 en una máquina virtual. 2. Dejar que reinicie al terminar. 3. Mirar la consola del primer arranque.
- **Observado:** El primer arranque tarda unos 147 s en «/dev/mapper/debian--vg-root: recovering journal» (la raíz no se desmontó limpia). Además la consola muestra «systemd-ssh-generator[271]: Failed to query local AF_VSOCK CID: Cannot assign requested address» y «(sd-exec-[263]): /usr/lib/systemd/system-generators/systemd-ssh-generator failed with exit status 1.».
- **Esperado:** Primer arranque sin recuperación del diario y sin errores de generadores de systemd.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05). Desviación D8 del registro de la instalación.
- **Causa:** Algún proceso conserva archivos de `/target` abiertos al terminar la instalación y `umount -a` falla en silencio; `systemd-ssh-generator` intenta usar AF_VSOCK en una máquina virtual sin ese dispositivo.
- **Reparación:** Detener los procesos que usan `/target` antes de desmontar y enmascarar `systemd-ssh-generator`.
- **Estado:** Reparada (validación beta.1, D8): `iso/preseed/94tlania-quiesce` detiene los procesos con raíz en `/target` antes del desmontaje y el paso `ssh_generator` enmascara el generador. Comprobada en una reinstalación limpia de la VM 110 con la ISO de laboratorio construida desde `main` el 2026-12-05 (`tlania-distro` `407a4955c`): el diario de arranque no tiene «recovering journal»; la bitácora de la instalación registra «processes still running in /target, stopped before unmounting it: gpg-agent»; no hay errores de `systemd-ssh-generator` y `systemctl --failed` sale vacío. **En `main`**: [tlania-distro #56](https://github.com/tlaniapbx/tlania-distro/pull/56) (fusión `be164af`).

#### F-018 · baja · Reparada en parte

- **Página:** Instalación y primer arranque: textos, duraciones y pantallas de la guía y del manual (D7, D10 y D11) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Seguir la guía de capacitación (01-instalacion y 02-primer-arranque) y el manual 03 y 06 en una máquina virtual de 2 núcleos y 8 GB.
- **Observado:** D7: la instalación tarda unos 13 min (la guía decía de 30 a 40) y aparece la pantalla «Finalizando la instalación — Configurando el reloj...»; el paso 20 se ve en «Configurando dahdi-dkms (amd64)» y la guía dice `tlania-dahdi`. D10: la ventana dice «Updating TlaniaPBX admin password» (la guía, «Updating Tlania admin password») y después salen «Updating Asterisk Manager Interface password» y una ventanita con un teclado de puntos y «Tlania». D11: la consola dice «Tlania PBX 0.1.0 alpha.4 (basada en Issabel) - tlania», «Interfaz web: https://<ip>/» y «tlania login:» (el manual 06 dice `Tlania 0.1.0 alpha`); el primer arranque tarda unos 5 min, no 10; sale la pantalla nueva «Restarting amportal...» tras el idioma.
- **Esperado:** Las páginas dicen lo que se ve y lo que se mide.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05). Desviaciones D7, D10 y D11 del registro de la instalación.
- **Causa:** Las páginas se escribieron con la alpha.3 y alpha.4 anteriores.
- **Reparación:** Corregir los textos de las ventanas y de la consola y describir las pantallas nuevas; las duraciones ya están.
- **Estado:** Reparada en parte (validación beta.1): las duraciones de la instalación y del primer arranque ya están en `main` ([tlania-docs #13](https://github.com/tlaniapbx/tlania-docs/pull/13)); los textos de D7, D10 y D11 de la guía, en `main` ([tlania-docs #16](https://github.com/tlaniapbx/tlania-docs/pull/16)); el texto de D11 del manual 06 (nombre y versión de la consola, `tlania login:`) en la rama `docs/t3-block1-manual` de `tlania-docs` (recorrido del manual). Faltan las capturas de las pantallas nuevas de D7, D10 y D11.

#### F-019 · baja · En `main`

- **Página:** Manual 15 «Límites conocidos»: fallas ya corregidas anunciadas como pendientes (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Seguir las filas de «Problemas conocidos de esta alfa» en la central de beta.1.
- **Observado:** Ya corregidas en la ISO: el aviso «intente más tarde» (F-005; el plan de marcado ya no pide `pls-try-call-later`), el botón «Actualizar» del cambio de clave (F-002), el idioma de Texto a Voz (PBA-009; `page.announcement.php:31` propone `es-ES`) y `apt update` (el repositorio ya está publicado). La fila del primer arranque decía «esta versión lleva 5.0.0.19» y la central tiene `tlania-firstboot` 5.0.0.20; la fila de F-004 decía «todavía no incluida en la ISO».
- **Esperado:** La página solo lista problemas vigentes y las versiones de la ISO.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** La página se escribió con la alpha.4 y no se actualizó al fusionar las reparaciones.
- **Reparación:** Quitar las filas de F-002, F-005, PBA-009 y `apt-get update`; corregir la versión de `tlania-firstboot` y el estado de F-004.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: se quitaron las cuatro filas, la versión dice 5.0.0.20 y la fila de F-004 dice que está en `main` y en la ISO, todavía sin comprobar en la central (la validación no la probó).

#### F-020 · media · En `main`

- **Página:** `tlania-change-language`: Asterisk sigue en el idioma anterior (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-config_helpers
- **Pasos:** 1. Como root: `tlania-change-language en`. 2. `asterisk -rx 'core show settings' | grep 'Default language'`.
- **Observado:** `/etc/asterisk/asterisk.conf` queda en `defaultlanguage=en`, pero Asterisk sigue diciendo `es` hasta que se reinicia.
- **Esperado:** La comprobación del manual 06 da el idioma nuevo.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** `tlania-change-language` termina con `amportal a r`, que no relee `asterisk.conf`.
- **Reparación:** Pedir a Asterisk que se reinicie cuando no haya llamadas (`core restart when convenient`) si su idioma difiere, y decirlo en el manual 06.
- **Estado:** Reparada (validación beta.1): `tlania-change-language` reinicia Asterisk de forma diferida para que el idioma por omisión se aplique; prueba `tests/asterisk_language_test.sh`. El manual 06 ya describe el reinicio. **En `main`**: [tlania-config_helpers #12](https://github.com/tlaniapbx/tlania-config_helpers/pull/12) (fusión `fadae330`).

#### F-021 · baja · En `main`

- **Página:** Resumen al iniciar sesión (`/etc/profile.d/login-info.sh`): uso de swap vacío (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-framework
- **Pasos:** 1. Entrar por consola o SSH como root con el sistema en es_MX.
- **Observado:** «Swap usage:» sale vacío, aunque el equipo tiene 7,8 GB de swap.
- **Esperado:** El porcentaje de swap usado, como dice el manual 06.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** `additionals/etc/profile.d/login-info.sh:11` de `tlania-framework` busca la línea `/Swap/` en la salida de `free`, que en es_MX dice «Inter:»; además el `printf` recibe una cadena en lugar de un número.
- **Reparación:** Ejecutar `free` con `LC_ALL=C` (o leer `/proc/meminfo`) y calcular el porcentaje con aritmética real, también sin swap.
- **Estado:** Reparada (validación beta.1): `login-info.sh` ejecuta `free` con `LC_ALL=C` y calcula el porcentaje de swap con aritmética real, también sin swap. **En `main`**: [tlania-framework #44](https://github.com/tlaniapbx/tlania-framework/pull/44) (fusión `9c7444bf`).

#### F-022 · baja · En `main`

- **Página:** Rutas entrantes y salientes: orden de las secciones que agregan otros módulos (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir una ruta entrante y una saliente. 2. Anotar el orden de las secciones (Grabación de llamadas, Búsqueda de CID, Detectar Fax, Idioma, Superfecta, Conjunto de PIN). 3. Repetir tras reiniciar el servidor web.
- **Observado:** El orden de las secciones cambiaba entre instalaciones y entre capturas.
- **Esperado:** Orden estable.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, lote 3 de PR, 2026-12-05).
- **Causa:** `moduleHook::install_hooks()` (`framework/amp_conf/htdocs/admin/libraries/moduleHook.class.php`) recorre los módulos en el orden de `readdir()`, que no está definido.
- **Reparación:** Ordenar los ganchos por nombre del módulo al dibujarlos y al procesar el formulario, sin tocar `module_getinfo()`.
- **Estado:** Reparada (validación beta.1): ganchos ordenados con `ksort`; prueba `framework/tests/module_hook_order_test.php`. Verificada en la VM 110 (lote 3 de PR, 2026-12-05): ruta entrante Grabación de llamadas → Búsqueda de CID → Detectar Fax → Idioma → Superfecta; las rutas guardadas conservan todos los datos. **En `main`**: [tlaniaPBX #73](https://github.com/tlaniapbx/tlaniaPBX/pull/73) (fusión `49c479ca`). Las capturas `did-01`, `did-02` y `routing-01` de la guía deben volver a tomarse.

#### F-023 · baja · En `main`

- **Página:** Logotipo del encabezado (`index.php`) (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-framework
- **Pasos:** 1. Entrar como administrador y abrir Sistema › Usuarios. 2. Pulsar el logotipo de Tlania del encabezado.
- **Observado:** Vuelve a Usuarios, no al escritorio. El logotipo es `<a href="index.php">` y `index.php:312-313` toma `$_SESSION['menu']`.
- **Esperado:** Como dice la guía (03/02): el logotipo vuelve al escritorio desde cualquier pantalla.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** `tlania-framework` `index.php:312-313`: sin parámetro `menu`, la página abre el último menú de la sesión.
- **Reparación:** Apuntar el logotipo a `index.php?menu=dashboard` (o `sysdash`).
- **Estado:** Reparada (validación beta.1): el logotipo del encabezado lleva al escritorio (`index.php?menu=dashboard`) desde cualquier pantalla; se corrigieron `_menu.tpl` de los temas y, en una segunda corrección, el logotipo que construye el JS del tema (`tania-nav.js`; en `tania-os.js` el dock ya apuntaba al escritorio). Verificada en la VM 110 (lote 11, 2026-12-05) desde Usuarios y desde Cortafuegos; el inicio de sesión normal no cambia. **En `main`**: [tlania-framework #46](https://github.com/tlaniapbx/tlania-framework/pull/46) (fusión `c7db7f4a`).

#### F-024 · baja · Reparada en rama

- **Página:** Guía 03-interfaz-web/01: aviso de certificado del navegador (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Tlania por primera vez en Chrome en español. 2. Comparar el aviso con el paso 2 de la guía.
- **Observado:** El botón dice «Avanzado»; la guía decía «Configuración avanzada» (después de pulsarlo sí dice «Ocultar configuración avanzada»).
- **Esperado:** La guía nombra el botón como aparece.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Texto de la guía.
- **Reparación:** Decir «Avanzado» en el paso 2.
- **Estado:** Reparada en rama `docs/guia-final-walk` de `tlania-docs`: el paso 2 de 03-interfaz-web/01 dice «Avanzado» y explica el cambio a «Ocultar configuración avanzada».

#### F-025 · baja · Reparada en rama

- **Página:** Guía 03-interfaz-web/04: ventana «Cambiar clave de Tlania» (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir el menú del usuario › Cambiar clave de Tlania. 2. Mirar el botón «Actualizar».
- **Observado:** El botón ya se ve completo (F-002 corregida), pero la guía aún decía que queda escondido bajo el borde inferior.
- **Esperado:** La guía describe la ventana como se ve.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Nota de la guía anterior a la corrección de F-002.
- **Reparación:** Quitar la nota del botón escondido.
- **Estado:** Reparada en rama `docs/guia-final-walk` de `tlania-docs`: se quitó la nota del botón escondido de 03-interfaz-web/04; queda el aviso de clave incorrecta.

#### F-026 · baja · Abierta

- **Página:** Primer arranque tras instalar desde la ISO: errores de `saslpasswd2` en el diario (reinstalación de la VM 110 con la ISO de `main`, 2026-12-05)
- **Repositorio:** tlania-distro
- **Pasos:** 1. Instalar la ISO de laboratorio construida desde `main` en una máquina virtual. 2. Dejar que reinicie al terminar. 3. Ejecutar `journalctl -p err -b`.
- **Observado:** Tres líneas «error deleting entry from sasldb: DB_NOTFOUND» de `saslpasswd2` en el primer arranque. No impidieron ningún servicio: `systemctl --failed` sale vacío.
- **Esperado:** Primer arranque sin errores en el diario.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, reinstalación con la ISO de laboratorio, 2026-12-05). `journalctl -p err -b`.
- **Causa:** Sin diagnosticar. Por ahora parece un intento de borrar de `sasldb` una entrada que aún no existe, sin efecto.
- **Reparación:** Localizar qué script llama a `saslpasswd2 -d` en el primer arranque y omitir el borrado cuando la entrada no exista.
- **Estado:** Abierta, sin diagnosticar. Sin efecto visible en los servicios.

#### F-027 · alta · En `main`

- **Página:** `tlania-import --dry-run`, precondiciones (Recorrido con el tema tlania (2026-12-06), R-04)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Exportar con `tlania-export` una central Issabel 5 (Rocky 8) con varios kernels instalados. 2. Ejecutar `tlania-import --dry-run` en la central nueva.
- **Observado:** Se rechaza la exportación: «the export is not valid (manifest-v1): packages has a duplicate name: "kernel"» (también `kernel-core`, `kernel-devel` y `kernel-modules`). No se puede importar desde un Issabel 5 con más de un kernel.
- **Esperado:** Un nombre repetido con otra versión es válido; se rechaza solo el mismo nombre con la misma versión.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` `additionals/usr/share/tlania/import/export-validator.php`: en EL8 es normal tener varios kernels (paquetes «installonly») y `tlania-export` los anota todos; el validador exige nombres únicos.
- **Reparación:** Parche `R-04-tlania-framework-export-validator-installonly.patch`: con la exportación original, `--dry-run` termina con «preconditions: all met». Prueba por agregar en `tests/tlania_import_test.sh`: manifiesto con dos `kernel` de versión distinta es válido; mismo nombre y versión da el error «packages has a duplicate name and version».
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): el validador solo toma como duplicado el mismo nombre con la misma versión; dos `kernel` de versión distinta son válidos. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-028 · alta · En `main`

- **Página:** `tlania-import`, paso `schema` (Recorrido con el tema tlania (2026-12-06), R-07)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Ejecutar `tlania-import` con la exportación de una central Issabel 5. 2. Esperar el paso `schema`.
- **Observado:** El paso falla: «Parse error near line 22: duplicate column name: password_hash … tlania-framework update failed(dbprocess)».
- **Esperado:** Todos los módulos se actualizan y los pasos `sqlite` y `schema` terminan.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` `additionals/usr/share/tlania/import/TlaniaImport.class.php`: `schema` aplicaba los deltas SQLite de los módulos a las bases de la instalación limpia y después `sqlite` las reemplazaba por las del origen, que no tienen esos deltas.
- **Reparación:** Parche `R-07-tlania-framework-import-sqlite-before-schema.patch`: `sqlite` antes de `schema`. Probado con una importación nueva: `sqlite` y `schema` correctos (los 9 módulos «update ok»). Falta ajustar el orden en `tests/tlania_import_test.sh` (línea 445) y en `tlania-distro/tests/migration`, y una prueba de que tras importar una `acl.db` sin `password_hash` la columna existe.
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): el paso `sqlite` corre antes de `schema`, de modo que los deltas de los módulos no se aplican dos veces ni se pierden. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-029 · alta · En `main`

- **Página:** `tlania-import`, paso `mail` (Recorrido con el tema tlania (2026-12-06), R-08)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Ejecutar `tlania-import` con la exportación de una central Issabel 5. 2. Esperar el paso `mail`.
- **Observado:** El paso falla: «reading the exported sasldb failed: cannot open the sasldb as bdb: error».
- **Esperado:** El `sasldb2` exportado se lee y las cuentas se recrean.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` `TlaniaImport.class.php` (`sasldb()`): el `sasldb2` de Rocky 8 es Berkeley DB sin extensión y `dbm.ndbm` de Debian siempre abre `NOMBRE.db`.
- **Reparación:** Parche `R-08-tlania-framework-import-sasldb-bdb-suffix.patch` (sobre R-07, F-028): la copia de trabajo se renombra a `.db` antes de leerla. Probado: paso `mail` correcto. Prueba por agregar: un `sasldb2` Berkeley DB sin extensión (fixture creado con `db_load` o `saslpasswd2 -f`) se lee.
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): la copia de trabajo de un `sasldb2` Berkeley DB sin extensión se renombra a `.db` antes de leerla; si no se puede leer, el elemento se rechaza en su línea `ANALYSIS` y la importación sigue. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-030 · alta · En `main`

- **Página:** `tlania-import`, paso `dialplan` (Recorrido con el tema tlania (2026-12-06), R-09)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Ejecutar `tlania-import` con la exportación de una central Issabel 5 que tenga Superfecta. 2. Esperar el paso `dialplan`.
- **Observado:** `retrieve_conf` termina con error («retrieve_conf exited 1»); a mano: «Illegal mix of collations (utf8mb4_uca1400_ai_ci,IMPLICIT) and (utf8mb4_general_ci,IMPLICIT)» en el JOIN de `superfecta_to_incoming` con `incoming`.
- **Esperado:** El plan de marcado se genera sin errores de intercalación.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` `TlaniaImport.class.php`: Superfecta crea su tabla con `DEFAULT CHARSET=utf8mb4` sin `COLLATE` y MariaDB 11.8 le da `utf8mb4_uca1400_ai_ci`; las 126 tablas importadas usan `utf8mb4_general_ci`.
- **Reparación:** Parche `R-09-tlania-framework-import-align-collations.patch` (sobre R-08, F-029; `alignCollations()` al final de `stepSchema`): las tablas creadas durante la importación pasan a la intercalación de su base; compara por prefijo porque en MariaDB 10.10 y posteriores el nombre es «uca1400_ai_ci». Probado: `dialplan`, `firewall` y `services` correctos. Prueba por agregar: tabla creada con `DEFAULT CHARSET=utf8mb4` junto a una importada `general_ci` queda en `general_ci`; las importadas no cambian. Decisión abierta: después de migrar, cualquier módulo que se instale o actualice vuelve a crear tablas `uca1400`; de fondo, fijar `character_set_collations` en el MariaDB de Tlania o poner `COLLATE` en los `CREATE TABLE` de los módulos.
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): `alignCollations()` pasa las tablas creadas por los módulos a la intercalación de su base (además de [tlania-framework #53](https://github.com/tlaniapbx/tlania-framework/pull/53), que fija `utf8mb4_general_ci` en el servidor). Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-031 · media · En `main`

- **Página:** `tlania-import`, paso `verify` (Recorrido con el tema tlania (2026-12-06), R-10)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Ejecutar `tlania-import` con la exportación de una central Issabel 5. 2. Leer el resultado del paso `verify`.
- **Observado:** `verify` falla por diferencias que son migraciones normales de los módulos: `globals` 0/3 (`fax/install.php` las pasa a `fax_details`), `modules` 75/57, `admin` 7/5, `notifications`, `pjsipsettings`, modelos de endpointconfig, reglas de `iptables.db` y `email.db statistics` 650/649. Además `cidlookup_incoming` pasa de 4 a 0 filas (filas «sin búsqueda»; tres sin ruta las borra la limpieza de huérfanas de `cidlookup/install.php:196`; la cuarta sí tiene una ruta válida y no se encontró quién la borró).
- **Esperado:** `verify` compara contra lo esperado después de `schema` y falla solo con menos filas sin explicación.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` `TlaniaImport.class.php` (`stepVerify`) compara los conteos del origen con los finales sin descontar lo que los `install.php` de los módulos cambian.
- **Reparación:** Sin parche. Comparar contra el conteo esperado después de `schema` (o marcar como aviso las tablas que tocan los `install.php`) y fallar solo con menos filas sin explicación; investigar el borrado de la fila de `cidlookup_incoming` con ruta válida; decidir junto con F-034.
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): `verify` trata los cambios conocidos de los módulos como líneas `WARN:` con su motivo, comprueba qué filas siguen (no cuántas) y falla ante cualquier otra diferencia. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-032 · baja · En `main`

- **Página:** `/pbxapi/authenticate` tras importar (Recorrido con el tema tlania (2026-12-06), R-13)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Importar con `tlania-import` una exportación de otra central. 2. Iniciar sesión en la interfaz web. 3. Revisar el registro del servidor web.
- **Observado:** Cada inicio de sesión registra `POST /pbxapi/authenticate 403`. La API acepta solo `amiadminpwd` de `/etc/tlania.conf` (el de la central nueva) y la contraseña web de admin es la importada del origen. El token no lo usa ninguna página; la API REST deja de aceptar la contraseña web de admin.
- **Esperado:** La importación avisa de que la API usa otra contraseña, o la API valida contra la contraseña web de admin.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` (`tlania-import`, paso `sqlite`) y `pbxapi` `models/jwtauth.php`: compara con `amiadminpwd` en lugar de con el hash de `acl_user`.
- **Reparación:** Sin parche. Avisar en el informe de importación que la API usa `amiadminpwd`, o comparar en `jwtauth` contra el hash de `acl_user` (pbkdf2); documentarlo en el manual (migración).
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): `/pbxapi/authenticate` acepta la contraseña web de `admin` (con el campo `code` si tiene doble factor, fallando cerrado) además de `amiadminpwd`, y escribe los intentos fallidos en `audit.log` para Fail2Ban. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-033 · media · En `main`

- **Página:** Menú PBX › Panel de operador, `menu.db` y `acl.db` (Recorrido con el tema tlania (2026-12-06), R-14)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Restaurar o importar los datos de una central Issabel 5. 2. Abrir el menú PBX y buscar «Panel de operador». 3. Ejecutar `tlania-menumerge`.
- **Observado:** El menú `control_panel` está dos veces en `menu.db` y dos veces en `acl_resource` (ids 94 y 96, con los permisos repartidos); ya viene así de Issabel. La importación, Restaurar y la fusión de menús lo conservan, y el enlace sale duplicado.
- **Esperado:** Una fila por menú y un recurso por nombre, con la unión de los permisos.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-framework` `additionals/usr/bin/tlania-menumerge`: junta menús pero no quita los repetidos.
- **Reparación:** Parche `R-14-tlania-framework-menumerge-dedupe.patch` (`dedupe_menu_resources()`): deja una fila por menú y un recurso por nombre (el de id menor) y le pasa permisos, accesos directos, privilegios, notas y avisos. Probado: «1 repeated menu rows removed», un solo enlace en el menú PBX y segunda corrida sin cambios. Prueba por agregar: `menu.db` y `acl.db` con un menú y un recurso repetidos y permisos en los dos quedan en uno y uno con la unión de permisos; la corrida es idempotente.
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): `tlania-menumerge` deja una fila por menú y un recurso por nombre con la unión de permisos y privilegios; una segunda ejecución no cambia nada. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### F-034 · media · Abierta

- **Página:** Respaldo de Issabel que desaparece de la carpeta de respaldos (Recorrido con el tema tlania (2026-12-06), R-06; por confirmar)
- **Repositorio:** tlania-system
- **Pasos:** 1. Copiar un respaldo de Issabel a la carpeta de respaldos de la central. 2. Intentar migrar desde Sistema › Respaldar/Restaurar (falla). 3. Más tarde, ejecutar `tlania-import` y revisar la carpeta.
- **Observado:** El archivo del respaldo desapareció de la carpeta de respaldos entre el intento de migración y la importación. No se encontró quién lo borró; ni la migración ni `tlania_migration.sh` lo borran. Se vio una vez.
- **Esperado:** El respaldo sigue en su carpeta hasta que el administrador lo elimine.
- **Evidencia:** Sin imagen (se notó al faltar el archivo; sin captura).
- **Causa:** Por investigar: puede ser una limpieza de la importación o del propio flujo de migración. El repositorio indicado es provisional.
- **Reparación:** Reproducir: copiar el respaldo, intentar migrar, revisar la carpeta; luego ejecutar `tlania-import` y revisar de nuevo. Resolver antes de compilar y junto con F-031.
- **Estado:** Abierta, por confirmar. No reproducida todavía.

#### F-035 · media · En `main`

- **Página:** Tablas más anchas que su tarjeta: Resumen, Tarifas, Auditoría, Permisos de grupo y Fail2Ban (Recorrido con el tema tlania (2026-12-06), R-19)
- **Repositorio:** tlania-theme
- **Pasos:** 1. Con el tema `tlania`, abrir Reportes › Resumen, Reportes › Tarifas, Seguridad › Auditoría, Sistema › Usuarios › Permisos de grupo y Seguridad › Fail2Ban. 2. Mirar el borde derecho de la tarjeta.
- **Observado:** La tabla es más ancha que la tarjeta y se sale por la derecha, o la corta.
- **Esperado:** La tabla con desplazamiento horizontal dentro de la tarjeta.
- **Evidencia:** [06-resumen-filtro.png](../img/ui/reportes/06-resumen-filtro.png), [08-tarifas.png](../img/ui/reportes/08-tarifas.png), [01-auditoria.png](../img/ui/seguridad/01-auditoria.png), [15-permisos-de-grupo.png](../img/ui/sistema/15-permisos-de-grupo.png), [16-fail2ban-administrador.png](../img/ui/seguridad/16-fail2ban-administrador.png)
- **Causa:** `tlania-theme` `setup/var/www/html/themes/tlania/css/tlania-legacy.css` (tarjeta `.neo-table-*`, línea 98, `overflow: hidden` sin desplazamiento) y `css/tlania-modules.css`: la tarjeta recorta en lugar de desplazar. No confirmada la regla exacta.
- **Reparación:** Envolver la tabla en un contenedor con `overflow-x: auto` (o aplicarlo a la tarjeta en lugar de `hidden`). Prueba visual con las cinco capturas.
- **Estado:** **En `main`**: [tlania-theme #3](https://github.com/tlaniapbx/tlania-theme/pull/3) (fusionado el 2026-12-06). Causa confirmada: `form.tlania-standard-formgrid` tenía `overflow: hidden` en `css/tlania-legacy.css` y solo desplazaba por debajo de 768 px; ahora lleva `overflow-x: auto` en cualquier ancho (en `tlania` y `tlania3`). Prueba: `tests/ui_layout_test.sh`. Pendiente: comprobar en la VM 110 con los paquetes de `main` (a 1366 y 390 px, en claro y oscuro) y recapturar la imagen; no se ha verificado en la VM.

#### F-036 · baja · Abierta

- **Página:** Ayuda (botón *Ayuda*): ilustraciones con el tema oscuro (Recorrido con el tema tlania (2026-12-06), R-24)
- **Repositorio:** tlania-framework + tlania-theme
- **Pasos:** 1. Con el tema `tlania` (claro), pulsar *Ayuda* en cualquier pantalla. 2. Mirar las ilustraciones del texto.
- **Observado:** Las ilustraciones de la ayuda salen con el tema oscuro mientras la interfaz está en claro.
- **Esperado:** Ilustraciones del tema actual (claro u oscuro, según el modo).
- **Evidencia:** [31-ayuda.png](../img/ui/sistema/31-ayuda.png)
- **Causa:** `tlania-framework` `framework/html/help/` (imágenes de la ayuda, capturadas con el tema oscuro; véase SIS-009) y `tlania-theme` `_common/help.tpl` líneas 32-50 / `css/tlania-help.css`: el modo se copia al marco, pero las imágenes no cambian.
- **Reparación:** Recapturar las imágenes de la ayuda con el tema `tlania` (claro) o servir dos juegos según `data-tl-mode`. Prueba: ninguna imagen de la ayuda con fondo oscuro en el modo claro.
- **Estado:** Abierta. Sin reparación todavía: las imágenes de la ayuda de los módulos se capturaron con el tema oscuro; decidido (2026-12-06): recapturarlas con el tema claro, un solo juego; pendiente en la VM 110.

#### F-037 · baja · En `main`

- **Página:** Herramienta de capturas (`tools/manual-shots/capture.py`): versiones tapadas como IP (Recorrido con el tema tlania (2026-12-06), R-25)
- **Repositorio:** tlania-docs
- **Pasos:** 1. Capturar una página que muestre una versión de cuatro números, por ejemplo Sistema › Panel de control o la versión de IssabelPBX `2.12.0.51`. 2. Mirar el texto en la imagen.
- **Observado:** La versión se tapa como si fuera una dirección IP y sale como `x.x.x.x`.
- **Esperado:** Las versiones (`2.12.0.51`) se conservan; solo se tapan las direcciones IP.
- **Evidencia:** [01-dashboard.png](../img/ui/sistema/01-dashboard.png) (el «desde x.x.x.x» es correcto; la regla afecta también a las versiones)
- **Causa:** `tlania-docs` `tools/manual-shots/capture.py` línea 23: `/\b(?:\d{1,3}\.){3}\d{1,3}\b/g` casa con cualquier grupo de cuatro números.
- **Reparación:** Exigir que cada grupo sea de 0 a 255 y que no haya otro punto y número pegado (`(?<![\d.])`…`(?![\d.])`) o excluir los textos que siguen a «versión»; agregar una prueba en `tools/manual-shots` con `2.12.0.51` (se conserva) y `192.0.2.10` (se tapa).
- **Estado:** **En `main`**: [tlania-docs #48](https://github.com/tlaniapbx/tlania-docs/pull/48) (fusionado el 2026-12-06). `REDACT_JS` de `capture.py` solo tapa IPv4 de octetos 0 a 255 sin otro punto y número pegado, y conserva las versiones tras «versión», «version», «ver.» o «v» y las celdas de columnas o filas rotuladas «Versión». Prueba: clase `RedactTests` en `tests/docs/manual_shots_test.py`. Es una herramienta, no el producto: no necesita la VM; las imágenes capturadas antes siguen con `x.x.x.x` hasta recapturarlas.

#### F-038 · baja · Abierta

- **Página:** Módulo TTS (`tlaniaPBX`, paquete `tlaniapbx-module-tts`) (Recorrido con el tema tlania (2026-12-06), R-26)
- **Repositorio:** tlania-distro + tlaniaPBX
- **Pasos:** 1. Instalar la ISO. 2. Buscar PBX › Configuración PBX › TTS y Administración TTS. 3. Comparar con el manual (06, módulos m-z) y la guía.
- **Observado:** El módulo no viene en la ISO: es el paquete opcional `tlaniapbx-module-tts` (tlaniaPBX #45, tlania-distro #49), pero el manual 06 y las imágenes `28-tts` y `29-ttsadmin` lo describen como parte de la central.
- **Esperado:** Las páginas del manual y de la guía marcan el módulo como opcional y como deuda técnica: se va a sustituir en una versión posterior.
- **Evidencia:** [28-tts.png](../img/ui/pbx-m-z/28-tts.png), [29-ttsadmin.png](../img/ui/pbx-m-z/29-ttsadmin.png); ya lo avisa `../15-limites-conocidos.md`
- **Causa:** `tlaniaPBX` `debian/control` y `tlania-distro` (lista de paquetes de la ISO): `tlaniapbx-module-tts` no está entre los paquetes instalados.
- **Reparación:** **Decidido por el responsable (2026-12-06):** «el modulo tts se va a cambias dejalo como deuda tecnica». No se agrega a la ISO; el manual (06 y 15) y la guía (10, Texto a voz) lo marcan como opcional y deuda técnica. El reemplazo del módulo queda para una versión posterior.
- **Estado:** Abierta como deuda técnica. Documentación al día; sin cambios de código.

#### F-039 · media · Reparada en rama

- **Página:** PBX › Configuración PBX: grupos de opciones sin la opción marcada resaltada (Recaptura de la guía con el tema tlania (2026-12-06))
- **Repositorio:** tlania-theme
- **Pasos:** 1. Con el tema `tlania` (claro u oscuro), abrir PBX › Configuración PBX › Rutas entrantes y editar una ruta. 2. Marcar «Detectar Fax» = Sí. 3. Mirar el grupo No / Sí / Legado (y cualquier otro grupo de opciones de la PBX).
- **Observado:** La opción marcada se ve igual que las demás: el `input` está marcado, pero su etiqueta no cambia de estilo.
- **Esperado:** La opción marcada con el fondo primario y texto blanco, como los demás controles activos del tema.
- **Evidencia:** Guía de capacitación `docs/capacitacion/img/pbx/did-fax-destino.png` (rama `docs/recaptura-tema-guia-3`, tlania-docs #52): «Sí» marcado y sin resaltar
- **Causa:** `tlania-theme` `setup/var/www/html/themes/tlania/css/tlania-pbx.css` líneas 78-83 (igual en `tlania3`): pinta todas las etiquetas de `.radioset` y `.radiotoggle` con `background: var(--tl-surface) !important` y solo resalta `.ui-state-active` de jQuery UI, que `/admin/` no carga; el `!important` anula `.radiotoggle input:checked + label` de `mainstyle.css`.
- **Reparación:** Regla `html.tl-pbx .radiotoggle input:checked + label, html.tl-pbx .radioset input:checked + label` con fondo y borde primarios y texto blanco, en `tlania` y `tlania3`. Prueba: `tests/ui_layout_test.sh` (F-039) y banco local claro y oscuro a 1366 px.
- **Estado:** En revisión: reparada en rama en [tlania-theme #4](https://github.com/tlaniapbx/tlania-theme/pull/4), sin fusionar. Prueba `tests/ui_layout_test.sh` (RED 4 fallas, GREEN 26/26). Pendiente: comprobación en la VM de laboratorio.

### Sistema

#### SIS-001 · media · En `main`

- **Página:** `index.php?menu=hardware_detector`
- **Repositorio:** tlania-system
- **Pasos:** 1. Entrar como administrador. 2. Abrir Sistema → Detector de Hardware.
- **Observado:** Los paneles del span y de la leyenda salen con fondo claro y el texto claro del tema no se lee; el panel parece vacío.
- **Esperado:** Texto legible sobre el tema oscuro.
- **Evidencia:** [04-detector-hardware.png](../img/ui/sistema/04-detector-hardware.png) (con la corrección)
- **Causa:** `modules/hardware_detector/themes/default/listPorts.tpl` fija `background-color:white` y `#EFEFEF` en línea.
- **Reparación:** Fondos translúcidos que sirven para el tema claro y el oscuro, y tamaño de letra con unidad.
- **Estado:** corregida en rama `fix/ui-hardware-dark-panels` de tlania-system (ed4f8aa), con prueba `tests/hardware_detector_theme_test.sh`. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### SIS-002 · baja · En `main`

- **Página:** `index.php?menu=hardware_detector`
- **Repositorio:** tlania-system
- **Pasos:** Abrir la pantalla.
- **Observado:** El título «Estado de puertos» y el último elemento de la leyenda («Control de Hardware») salen cortados por el borde derecho y el inferior de su panel.
- **Esperado:** La leyenda completa dentro de su panel.
- **Evidencia:** [04-detector-hardware.png](../img/ui/sistema/04-detector-hardware.png)
- **Causa:** Altura y ancho fijos de la leyenda en `listPorts.tpl` (no investigado a fondo).
- **Reparación:** Quitar la altura fija o dejar que el panel crezca.
- **Estado:** Reparada en la rama `fix/system-ui-pending` de `tlania-system` (commits `6280e40` y `5e6c4d4`, PR #15), con la prueba `tests/hardware_detector_theme_test.sh`: la leyenda y el título «Estado de puertos» caben en su panel (ancho de la leyenda). Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15).

#### SIS-003 · baja · En `main`

- **Página:** `index.php?menu=backup_restore`
- **Repositorio:** tlania-system
- **Pasos:** Abrir la pantalla.
- **Observado:** Los botones *Upload* y *Establecer Respaldo Automático* y su lista de frecuencia se superponen en la barra de controles.
- **Esperado:** Controles alineados y sin tapar.
- **Evidencia:** [06-respaldar-restaurar.png](../img/ui/sistema/06-respaldar-restaurar.png)
- **Causa:** Hoja de estilos del módulo no adaptada al tema (no investigado).
- **Reparación:** Revisar el CSS de la barra del módulo.
- **Estado:** Reparada en la rama `fix/system-ui-pending` de `tlania-system` (commit `40d0f60`, PR #15), con la prueba `tests/backup_form_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15).

#### SIS-004 · baja · En `main`

- **Página:** `index.php?menu=ping`
- **Repositorio:** tlania-system
- **Pasos:** Escribir una dirección y pulsar *Ping*.
- **Observado:** El resultado aparece en un marco con fondo blanco y letra negra, distinto del tema oscuro.
- **Esperado:** Resultado con los colores del tema.
- **Evidencia:** [28-ping-resultado.png](../img/ui/sistema/28-ping-resultado.png)
- **Causa:** `modules/ping/generate.php` devuelve una página sin tema (no investigado).
- **Reparación:** Aplicar los estilos del tema al marco.
- **Estado:** Reparada en la rama `fix/system-ui-pending` de `tlania-system` (commits `0d1c3ab` y `7d401a3`, PR #15), con la prueba `tests/system_ui_test.php`: el marco del resultado sigue el tema de Tlania. Al comprobarlo salió que los bloques `<pre>` eran ilegibles en el tema claro; se repararon en la rama `fix/ui-pre-light-theme` de `tlania-framework` (commit `e63fbe0`, PR #24) y se comprobaron en las páginas de Ping y de la consola de Asterisk. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15), [tlania-framework #24](https://github.com/tlaniapbx/tlania-framework/pull/24).

#### SIS-005 · baja · En `main`

- **Página:** `index.php?menu=shutdown`
- **Repositorio:** tlania-system
- **Pasos:** Abrir la pantalla.
- **Observado:** Las opciones *Apagar* y *Reiniciar* salen con casillas diminutas dentro de una tabla clara y el botón *Proceder...* aparece encima de las opciones.
- **Esperado:** Opciones visibles y el botón después.
- **Evidencia:** [03-apagar.png](../img/ui/sistema/03-apagar.png)
- **Causa:** Plantilla heredada (no investigado).
- **Reparación:** Rediseñar la pantalla con los componentes del tema.
- **Estado:** Reparada en la rama `fix/system-ui-pending` de `tlania-system` (commit `0d1c3ab`, PR #15), con la prueba `tests/system_ui_test.php`: las opciones salen como tarjetas del tema antes del botón. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15).

#### SIS-006 · media · En `main`

- **Página:** `index.php?menu=backup_restore`
- **Repositorio:** tlania-system
- **Pasos:** 1. Pulsar *Crear un respaldo...*. 2. Pulsar *Procesar* sin marcar nada.
- **Observado:** Aparece el aviso «Hecho» y no se crea ningún archivo.
- **Esperado:** Un aviso de que hay que elegir al menos un componente.
- **Evidencia:** [23-respaldo-componentes.png](../img/ui/sistema/23-respaldo-componentes.png)
- **Causa:** `process_backup()` en `modules/backup_restore/index.php` no comprueba que haya componentes marcados.
- **Reparación:** Validar la selección y mostrar «Elija al menos una opción».
- **Estado:** Reparada en la rama `fix/system-ui-pending` de `tlania-system` (commit `40d0f60`, PR #15), con la prueba `tests/backup_form_test.php`: sin componentes marcados pide elegir una opción. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15).

#### SIS-007 · baja · En `main`

- **Página:** `index.php?menu=backup_restore`
- **Repositorio:** tlania-system
- **Pasos:** Pulsar *Crear un respaldo...*.
- **Observado:** La lista ofrece componentes de productos que Tlania no incluye: Call Center CE Database, Asterisk Call Center Stats Database, FOP2 User Settings, Base de Datos SugarCRM, Base de Datos VtigerCRM y EOP.
- **Esperado:** Solo componentes que existen en Tlania. Corrección del 2026-12-04: EOP sí existe, porque su base `eop_db` es `control_panel_design.db`, que Tlania instala.
- **Evidencia:** [23-respaldo-componentes.png](../img/ui/sistema/23-respaldo-componentes.png)
- **Causa:** Lista heredada de versiones anteriores (`Array_Options()`).
- **Reparación:** Quitar los componentes que no existen y comprobar que el respaldo no los pida.
- **Estado:** Reparada en la rama `fix/system-ui-pending` de `tlania-system` (commit `40d0f60`, PR #15), con la prueba `tests/backup_form_test.php`: ya no se ofrecen Call Center, Asternic, FOP2, SugarCRM, vtiger ni A2Billing. EOP se conserva a propósito: su base `eop_db` es `control_panel_design.db`, que Tlania instala, así que este registro se equivocaba al incluirla. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15).

#### SIS-008 · baja · En `main`

- **Página:** `index.php?menu=storage`
- **Repositorio:** tlania-storage
- **Pasos:** Abrir la pantalla en un servidor sin unidades externas.
- **Observado:** La tabla sale vacía con «Ningún registro coincide con el criterio de filtrado seleccionado», que parece un error de filtro.
- **Esperado:** Un mensaje como «No hay unidades externas conectadas» que explique que solo se listan unidades USB y microSD.
- **Evidencia:** [07-almacenamiento.png](../img/ui/sistema/07-almacenamiento.png)
- **Causa:** El módulo usa el mensaje genérico de la tabla.
- **Reparación:** Mensaje propio del módulo.
- **Estado:** Reparada en la rama `fix/storage-empty-table-message` de `tlania-storage` (commit `d88bc76`, PR #8), con la prueba `tests/storage_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-storage #8](https://github.com/tlaniapbx/tlania-storage/pull/8).

#### SIS-009 · baja · En `main`

- **Página:** `/help/` (botón *Ayuda*)
- **Repositorio:** tlania-framework
- **Pasos:** Pulsar *Ayuda* en cualquier pantalla.
- **Observado:** El índice de la ayuda está en inglés (System, Email, Reports…) aunque la interfaz esté en español, y el texto lleva imágenes de versiones anteriores del producto (por ejemplo de otra marca y otro hardware).
- **Esperado:** Ayuda en el idioma de la interfaz y con imágenes de Tlania.
- **Evidencia:** [31-ayuda.png](../img/ui/sistema/31-ayuda.png)
- **Causa:** Contenido de ayuda heredado de Issabel.
- **Reparación:** Regenerar la ayuda con capturas nuevas; este manual puede ser la base.
- **Estado:** Reparada. Decisión del responsable del proyecto (2026-12-04): «pon la ayuda en españpl y actualiza imagenes». La ayuda en línea se reescribió en español para Tlania y sus capturas se cambiaron por imágenes de Tlania en cada repositorio con ayuda. **En `main`**: [tlania-framework #26](https://github.com/tlaniapbx/tlania-framework/pull/26), [tlania-system #17](https://github.com/tlaniapbx/tlania-system/pull/17), [tlania-system #18](https://github.com/tlaniapbx/tlania-system/pull/18), [tlania-storage #9](https://github.com/tlaniapbx/tlania-storage/pull/9), [tlania-storage #10](https://github.com/tlaniapbx/tlania-storage/pull/10), [tlania-control-panel #9](https://github.com/tlaniapbx/tlania-control-panel/pull/9), [tlania-control-panel #10](https://github.com/tlaniapbx/tlania-control-panel/pull/10), [tlania-agenda #10](https://github.com/tlaniapbx/tlania-agenda/pull/10), [tlania-agenda #11](https://github.com/tlaniapbx/tlania-agenda/pull/11), [tlania-email_admin #10](https://github.com/tlaniapbx/tlania-email_admin/pull/10), [tlania-my_extension #9](https://github.com/tlaniapbx/tlania-my_extension/pull/9), [tlania-my_extension #10](https://github.com/tlaniapbx/tlania-my_extension/pull/10), [tlania-reports #14](https://github.com/tlaniapbx/tlania-reports/pull/14), [tlania-pbx #13](https://github.com/tlaniapbx/tlania-pbx/pull/13), [tlania-security #16](https://github.com/tlaniapbx/tlania-security/pull/16).

#### SIS-010 · baja · En `main`

- **Página:** `index.php?menu=dashboard`; `index.php?menu=group_permission`
- **Repositorio:** tlania-system + tlania-framework
- **Pasos:** Abrir las pantallas.
- **Observado:** En el Dashboard se lee «Ultimo acceso» sin acento y el applet *Anuncios* dice «No está instalado el soporte de noticias (SimplePie)» en una instalación nueva. En Permisos de Grupo las casillas de las filas de grupo son cuadrados blancos grandes distintos de las demás.
- **Esperado:** Texto correcto y estilo uniforme.
- **Evidencia:** [01-dashboard.png](../img/ui/sistema/01-dashboard.png), [15-permisos-de-grupo.png](../img/ui/sistema/15-permisos-de-grupo.png)
- **Causa:** Cadenas de idioma y CSS (no investigado).
- **Reparación:** Corregir la cadena, ocultar o resolver el applet de noticias y unificar el estilo de las casillas.
- **Estado:** Reparada en rama en sus tres partes. «Último acceso» y el applet de noticias (sin SimplePie muestra un enlace a las versiones publicadas) están reparados en la rama `fix/system-ui-pending` de `tlania-system` (commit `0d1c3ab`, PR #15), con la prueba `tests/system_ui_test.php`. Decisión del responsable del proyecto (2026-12-04): «Recommends». `libphp-simplepie` pasa de *Suggests* a *Recommends* en la rama `fix/system-recommend-simplepie` de `tlania-system` (commit `a1f2e115`). Los botones para desplegar las filas de grupo de Permisos de Grupo están reparados en la rama `fix/ui-group-permission-checkboxes` de `tlania-framework` (commit `36c5a55`, PR #23), con la prueba `tests/group_permission_theme_test.sh`: botones +/− con los colores del tema y las filas se despliegan y pliegan. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-system #16](https://github.com/tlaniapbx/tlania-system/pull/16), [tlania-system #15](https://github.com/tlaniapbx/tlania-system/pull/15), [tlania-framework #23](https://github.com/tlaniapbx/tlania-framework/pull/23).

#### SIS-011 · alta · En `main`

- **Página:** `index.php?menu=network_parameters`
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema → Red → Parámetros de Red. 2. Pulsar *Editar Parámetros de Red*. 3. Cambiar el DNS secundario y pulsar *Guardar*.
- **Observado:** El campo Host llega con el nombre corto (`tlania`) y el guardado siempre responde «Error de Validación… Host (Ex. host.example.com)»: en una instalación nueva no se puede cambiar ningún dato de red sin escribir antes el nombre completo.
- **Esperado:** El formulario propone el nombre completo (`tlania.localdomain`) y guarda.
- **Evidencia:** `docs/capacitacion/img/pasos/red-01-editar.png` (con la corrección)
- **Causa:** `paloNetwork::obtener_configuracion_red()` lee `/proc/sys/kernel/hostname`, que en Debian guarda el nombre corto; el nombre completo está en la línea `127.0.1.1` de `/etc/hosts`.
- **Reparación:** Completar el nombre corto con su entrada de `/etc/hosts`.
- **Estado:** corregida en rama `fix/system-network-fqdn` de tlania-system (c06c9c6), con prueba en `tests/network_dhcp_test.php`. Verificado en la central: el formulario trae `tlania.localdomain` y guarda. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-system #14](https://github.com/tlaniapbx/tlania-system/pull/14).

#### SIS-012 · media · En `main`

- **Página:** `index.php?menu=network_parameters`
- **Repositorio:** tlania-system
- **Pasos:** 1. Guardar los Parámetros de Red. 2. En la central, ejecutar `hostname -f`.
- **Observado:** Después de guardar, `hostname -f` responde `localhost`: el nombre completo quedó en la línea `127.0.0.1` de `/etc/hosts`, detrás de `localhost`.
- **Esperado:** `hostname -f` sigue respondiendo el nombre completo.
- **Evidencia:** Consola de la central de laboratorio, 2026-12-04.
- **Causa:** `nc_set_hostname()` de `netconfig` reescribía la línea `127.0.0.1` con el nombre.
- **Reparación:** Usar la forma de Debian: `127.0.0.1` solo para `localhost` y `127.0.1.1 <nombre completo> <nombre corto>`, reemplazando la línea `127.0.1.1` que ya exista.
- **Estado:** corregida en rama `fix/system-network-fqdn` de tlania-system (51ace09), con prueba en `tests/network_dhcp_test.php`. Verificado en la central: `hostname -f` da `tlania.localdomain`; Asterisk y Postfix siguen activos. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`): se guardaron los parámetros de red sin cambios, la red siguió activa y `hostname -f` respondió `tlania.localdomain`. Efectos secundarios observados: `hostname` pasó a dar el nombre completo, `/etc/hosts` ganó `localhost.localdomain` y la búsqueda de DNS quedó en `localdomain`. **En `main`**: [tlania-system #14](https://github.com/tlaniapbx/tlania-system/pull/14).

#### SIS-013 · baja · En `main`

- **Página:** Canal Beta (`menu=betachannel`) y Antispam (`menu=antispam`), tema claro (QA-018)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir Sistema › Canal Beta y Correo › Antispam.
- **Observado:** La etiqueta «On» del interruptor tiene contraste 1.0:1: blanco sobre blanco.
- **Esperado:** Etiqueta legible.
- **Evidencia:** [qa-018-canalbeta-claro.png](../img/ui/sistema/fallas/qa-018-canalbeta-claro.png), [qa-018-antispam-claro.png](../img/ui/sistema/fallas/qa-018-antispam-claro.png). Después: [qa-018-canalbeta-claro-despues.png](../img/ui/sistema/fallas/qa-018-canalbeta-claro-despues.png), [qa-018-antispam-claro-despues.png](../img/ui/sistema/fallas/qa-018-antispam-claro-despues.png)
- **Causa:** El estilo `onoff-switch` fija texto blanco sobre fondo claro en el tema claro.
- **Reparación:** Dar a la etiqueta un color del tema con contraste suficiente.
- **Estado:** Reparada en la rama `fix/qa-dec04-ui` de `tlania-framework` (commit `7f3e6175`): en el tema claro la etiqueta del interruptor usa `--tl-text`. Prueba: `tests/theme_light_contrast_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-framework #31](https://github.com/tlaniapbx/tlania-framework/pull/31).

#### SIS-014 · baja · En `main`

- **Página:** Respaldar/Restaurar > Crear un respaldo (`menu=backup_restore`) (QA-024)
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldar/Restaurar. 2. Pulsar Crear un respaldo.
- **Observado:** La cuadrícula de opciones se desordena: dos cuadros titulados «Otros» con alturas distintas y el segundo desplazado hacia abajo; las casillas quedan pegadas al borde.
- **Esperado:** Cuadrícula alineada y títulos distintos.
- **Evidencia:** [qa-024-respaldo-cuadricula.png](../img/ui/sistema/fallas/qa-024-respaldo-cuadricula.png). Después: [qa-024-respaldo-cuadricula-despues.png](../img/ui/sistema/fallas/qa-024-respaldo-cuadricula-despues.png)
- **Causa:** Cuadros de alturas distintas en una cuadrícula sin alineación fija.
- **Reparación:** Alinear la cuadrícula con la misma altura por fila, separar las casillas del borde y dar títulos distintos.
- **Estado:** Reparada en la rama `fix/qa-dec04-ui` de `tlania-system` (commit `aa08ec1a`): los seis cuadros van en una cuadrícula de tres columnas sin alturas fijas, con margen interior, y el segundo grupo se llama «Agenda, conferencias y EOP». Prueba: `tests/backup_form_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-system #23](https://github.com/tlaniapbx/tlania-system/pull/23).

#### SIS-015 · baja · En `main`

- **Página:** Panel de control (`index.php?menu=sysdash`; también `dashboard` y `system`), tema claro (QA ronda 2, NUEVA-8)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir Sistema › Panel de control.
- **Observado:** La frase «con identidad» del titular (texto grande) es turquesa `rgb(18,184,176)` sobre crema `rgb(247,243,233)`: 2.2:1 frente al mínimo de 3:1 para texto grande.
- **Esperado:** Un turquesa más oscuro en el tema claro.
- **Evidencia:** [qa2-sis-015-titular-claro.png](../img/ui/sistema/fallas/qa2-sis-015-titular-claro.png)
- **Causa:** `tlania-framework/framework/html/themes/tania3/css/tania-tokens.css` (color de acento en `[data-tlania-theme=light]`).
- **Reparación:** Definir un acento más oscuro para el titular en el tema claro.
- **Estado:** Reparada (QA ronda 2, NUEVA-8): en el tema claro el acento del titular («con identidad») usa `--tl-primary` (`#086f6b`, de 5.0:1 a 5.8:1); el tema oscuro conserva el turquesa. Prueba `tests/theme_qa2_dialog_hero_mobile_test.php`. **En `main`**: [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35).

#### SIS-016 · baja · En `main`

- **Página:** Registro de Asterisk (`/var/log/asterisk/full`), arranque (QA ronda 2, NUEVA-11)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Ver el último arranque de Asterisk (línea «Asterisk Ready»). Servidor.
- **Observado:** Es el único WARNING que queda en el arranque (0 ERROR): `res_smdi.c: No SMDI interfaces were specified to listen on, not starting SDMI listener.`
- **Esperado:** Sin avisos.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, 2026-12-04).
- **Causa:** `tlaniaPBX` (archivos vacíos de F-010 en `install_amp`) o `modules.conf` de `tlania-asterisk`.
- **Reparación:** Entregar un `smdi.conf` vacío o `noload => res_smdi.so`.
- **Estado:** Reparada (QA ronda 2, NUEVA-11): `modules.conf` lleva `noload => res_smdi.so`, con un comentario que explica cómo activar SMDI; el arranque de Asterisk ya no emite el WARNING de `res_smdi.c`. Prueba `framework/tests/modules_smdi_test.sh`. Requiere reiniciar Asterisk. **En `main`**: [tlaniaPBX #42](https://github.com/tlaniapbx/tlaniaPBX/pull/42).

#### SIS-017 · baja · En `main`

- **Página:** Respaldo y restauración (`index.php?menu=backup_restore`): «close» (QA ronda 3, 2026-12-05, TXT-003)
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldo y restauración. 2. Pulsar *Crear un respaldo...* y mirar el botón de cerrar del cuadro de diálogo.
- **Observado:** El botón de cerrar del cuadro de diálogo dice «close» en inglés.
- **Esperado:** «Cerrar».
- **Evidencia:** [qa3-sis-017-backup-restore.png](../img/ui/sistema/fallas/qa3-sis-017-backup-restore.png).
- **Causa:** `jquery1.facebox.js:103` (biblioteca Facebox de terceros, copia en `tlania-system/modules/backup_restore/` y en `tlania-storage/modules/storage/`): el icono de cierre llevaba `title="close"` literal.
- **Reparación:** Pasar a la biblioteca de diálogos el texto «Cerrar».
- **Estado:** Reparada (QA ronda 3): el título del icono de cierre dice «Cerrar» en `jquery1.facebox.js`. Prueba `tests/facebox_close_title_test.sh`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlania-system #28](https://github.com/tlaniapbx/tlania-system/pull/28) y [tlania-storage #15](https://github.com/tlaniapbx/tlania-storage/pull/15).

#### SIS-018 · baja · En `main`

- **Página:** Canal Beta (`menu=betachannel`): interruptor «ON» (NEW-01) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Canal Beta, en tema claro y oscuro. 2. Mirar la etiqueta del interruptor.
- **Observado:** La etiqueta del interruptor dice «ON» en inglés.
- **Esperado:** «Sí» (como en Antispam y SMTP Remoto).
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `modules/betachannel/themes/default/js/onoff_switch.js:41` fija `labelOn: 'ON'` y `labelOff: 'OFF'`; la página no pasa las etiquetas del catálogo.
- **Reparación:** Tomar «Sí»/«No» del catálogo, como las otras páginas con interruptor.
- **Estado:** Reparada (validación beta.1, NEW-01): Canal Beta toma «Sí»/«No» del catálogo. Prueba `tests/betachannel_onoff_labels_test.php`. **En `main`**: [tlania-system #29](https://github.com/tlaniapbx/tlania-system/pull/29).

#### SIS-019 · baja · En `main`

- **Página:** Respaldar/Restaurar y otros mensajes: «Respaldo Completado!» sin «¡» (NEW-04) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-system + tlania-security + tlania-framework + tlania-reports + tlania-pbx
- **Pasos:** 1. Abrir Sistema › Respaldo y restauración. 2. Crear un respaldo y leer el aviso final; también el aviso de restaurar y el de eliminar.
- **Observado:** «Respaldo Completado!» y «Proceso de restauración Completado!» salen sin «¡»; «Esta seguro de eliminar el(los) backup(s)?» sin «¿». Una revisión de todos los `es.lang` halló más mensajes iguales en seguridad, reportes, usuarios, buzón de voz, monitoreo y conferencias.
- **Esperado:** Exclamaciones y preguntas abiertas con «¡» y «¿».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `es.lang` de `backup_restore` y de otros módulos con el cierre «!» o «?» sin su signo de apertura.
- **Reparación:** Abrir los signos y añadir una prueba que revise todos los `es.lang`.
- **Estado:** Reparada (validación beta.1, NEW-04): «¡Respaldo completado!», «¡Proceso de restauración completado!» y «¿Está seguro de eliminar los respaldos seleccionados?»; la misma revisión corrigió los demás repositorios. Pruebas `tests/lang_es_punctuation_test.php`. **En `main`**: [tlania-system #29](https://github.com/tlaniapbx/tlania-system/pull/29), [tlania-security #30](https://github.com/tlaniapbx/tlania-security/pull/30), [tlania-framework #42](https://github.com/tlaniapbx/tlania-framework/pull/42), [tlania-reports #22](https://github.com/tlaniapbx/tlania-reports/pull/22), [tlania-pbx #26](https://github.com/tlaniapbx/tlania-pbx/pull/26).

#### SIS-020 · baja · En `main`

- **Página:** Manual y guía citan «Respaldo Completado» (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir `docs/manual/ui/01-sistema.md` (Respaldo y restauración, paso Procesar) y `docs/capacitacion/12-sistema/03-respaldar-y-restaurar.md`.
- **Observado:** Las dos páginas citan el aviso «Respaldo Completado», que desde la corrección de SIS-019 dice «¡Respaldo completado!».
- **Esperado:** Las páginas citan el aviso tal como sale.
- **Evidencia:** Sin imagen (texto de las páginas).
- **Causa:** El aviso cambió de texto y las páginas no se actualizaron.
- **Reparación:** Citar «¡Respaldo completado!» y revisar si alguna captura muestra el aviso anterior.
- **Estado:** Reparada en rama `docs/fix-sis020-pbz025` de `tlania-docs`: el manual (`ui/01-sistema.md`) y la guía (`12-sistema/03-respaldar-y-restaurar.md`, `19-recetas/09-respaldar-y-restaurar.md`) citan «¡Respaldo completado!» y «¡Proceso de restauración completado!», como en `modules/backup_restore/lang/es.lang` de `tlania-system`. Las capturas `resp-02-completado.png` y `resp-06-restaurado.png` muestran el texto anterior: quedan marcadas «CAPTURA PENDIENTE» para tomarlas de nuevo. **En `main`**: [tlania-docs #15](https://github.com/tlaniapbx/tlania-docs/pull/15).

#### SIS-021 · media · En `main`

- **Página:** Respaldar/Restaurar (`menu=backup_restore`): subir un respaldo hecho en otro equipo (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldar/Restaurar. 2. Subir un `.tar` cuyo nombre no tenga la forma `x-<14 dígitos>-y.tar` (por ejemplo `respaldo.tar`).
- **Observado:** La página lo rechaza con la alerta en inglés «Invalid file name» antes de enviarlo; solo un nombre como `x-20261123101530-y.tar` se acepta y se guarda como `tlaniabackup-<fecha y hora>-up.tar`. Las alertas «Are you sure?» y «Maximum allowed file size is 3 GB» también salen en inglés.
- **Esperado:** Como dice el manual 08: cualquier `.tar` subido desde otro equipo se guarda como `tlaniabackup-<fecha y hora>-up.tar`; las alertas en español.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** `modules/backup_restore/themes/default/js/jquery3.upload.js:39-44` exige el patrón `([^-]*)-(\d{14})-([^\.]*).tar` en el navegador, aunque el servidor ya renombra la subida (`libs/backupFiles.lib.php:104-113`); las alertas son textos fijos sin `_tr`.
- **Reparación:** Quitar la comprobación del nombre en el navegador (el servidor valida y renombra) y tomar las alertas del catálogo.
- **Estado:** Reparada (validación beta.1): `jquery3.upload.js` acepta cualquier `.tar` y las alertas salen traducidas; el servidor ya guardaba la subida como `tlaniabackup-<fecha>-up.tar`. Prueba `tests/backup_upload_delete_test.php`. **En `main`**: [tlania-system #31](https://github.com/tlaniapbx/tlania-system/pull/31) (fusión `00d1f48b`).

#### SIS-022 · baja · En `main`

- **Página:** Respaldar/Restaurar: respaldo creado desde la terminal con un nombre sin fecha (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Como root: `backupengine --backup --backupfile tlaniabackup-manual-01.tar --tmpdir /var/www/backup --components all` (el ejemplo que daba el manual 08). 2. Abrir Sistema › Respaldar/Restaurar. 3. Marcarlo junto con otros respaldos y pulsar «Eliminar».
- **Observado:** El respaldo aparece en la lista sin fecha y «Eliminar» rechaza toda la selección con «Los archivos seleccionados para eliminar no son válidos».
- **Esperado:** La página muestra y elimina cualquier respaldo que el motor acepta, o el motor rechaza los nombres que la página no maneja; un nombre no válido no bloquea el borrado de los demás.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** El motor acepta cualquier nombre simple (`--backupfile`), pero la página solo reconoce los nombres con fecha (`BACKUP_RESTORE_ENGINE_NAME_REGEX` en `libs/backupFiles.lib.php`) y rechaza la selección completa si uno no coincide.
- **Reparación:** Alinear las dos reglas de nombre (o hacer que el motor exija la forma con fecha) y borrar los válidos de una selección mixta. Mientras tanto, el manual 08 usa en su ejemplo un nombre con fecha.
- **Estado:** Reparada (validación beta.1): `backup_restore_delete_files()` elimina cualquier respaldo de nombre seguro dentro del directorio de respaldos, sin seguir enlaces simbólicos. Prueba `tests/backup_upload_delete_test.php`. El ejemplo del manual 08 ya usa un nombre con fecha. **En `main`**: [tlania-system #31](https://github.com/tlaniapbx/tlania-system/pull/31) (fusión `00d1f48b`).

#### SIS-023 · baja · Reparada en rama

- **Página:** Manual 08: archivos de trabajo del motor de respaldo (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Restaurar un respaldo desde Sistema › Respaldar/Restaurar. 2. Listar `/var/lib/tlania/backupengine`.
- **Observado:** Queda `safety/` con `etc.asterisk.tgz`, `var.lib.asterisk.moh.tgz` (28 MB) y `sounds.custom.tgz`; el manual decía que los archivos de trabajo «se borran al terminar».
- **Esperado:** El manual dice qué queda y por qué.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** Es a propósito: `privileged/backupengine` (función de restauración, líneas 2979-2994 en `main`) guarda el contenido anterior de cada directorio que reemplaza, por si la restauración sale mal; la siguiente restauración del mismo directorio lo sobrescribe. El manual no lo decía.
- **Reparación:** Describir la copia de seguridad `safety/` en el manual 08.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: el manual 08 explica que `/var/lib/tlania/backupengine/safety/` se conserva con el contenido anterior de cada directorio reemplazado, que la siguiente restauración lo sobrescribe y que se puede borrar.

#### SIS-024 · baja · En `main`

- **Página:** Respaldar/Restaurar (`index.php?menu=backup_restore`): la ayuda tutea («Selecciona todas las opciones») (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldar/Restaurar. 2. Abrir la ayuda.
- **Observado:** La ayuda trata de «tú» («Selecciona todas las opciones»).
- **Esperado:** Trato de «usted»: «Seleccionar todas las opciones».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `backup_restore/help/es.hlp` usa la forma de «tú».
- **Reparación:** Pasar la ayuda a «usted» y fijarlo con una prueba.
- **Estado:** Reparada (validación beta.1): ayuda en «usted»; prueba `tests/help_es_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05): el archivo instalado dice «Seleccionar todas las opciones». **En `main`**: [tlania-system #30](https://github.com/tlaniapbx/tlania-system/pull/30).

#### SIS-025 · alta · En `main`

- **Página:** `index.php?menu=dhcp_server` (Servidor DHCP)
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Red › Servidor DHCP. 2. Escribir un rango válido de la red de la central. 3. Pulsar Guardar/Actualizar.
- **Observado:** El guardado falla con «ERR: kea-dhcp4 rejected the generated configuration: … Unable to open file /etc/kea/.tlania-dhcp4.conf.<id>» y no se crea `/etc/kea/tlania-dhcp4.conf`. (Lote 4 de PR en la VM, 2026-12-05: con `tlania-system #34` el guardado funciona y se crea el archivo, pero `kea-dhcp4-server` no arranca.) Al iniciar el servicio, AppArmor niega su archivo PID `/run/kea/tlania-dhcp4.kea-dhcp4.pid`.
- **Esperado:** El rango se guarda, `kea-dhcp4-server` arranca y se crea el archivo de configuración.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** AppArmor de `kea-dhcp4` no permite abrir el archivo temporal que genera la página en `/etc/kea/`. El archivo PID toma el nombre de la configuración y el perfil de fábrica (`usr.sbin.kea-dhcp4:29`) solo permite `kea-dhcp4.kea-dhcp4.pid`.
- **Reparación:** Guardar la configuración como `/etc/kea/kea-dhcp4.tlania` para que el PID sea `kea-dhcp4.kea-dhcp4.pid`, que el perfil ya permite; el `postinst` renombra el archivo anterior con `mv -T` (si falla, el renombrado no se deshace). Probarlo con un rango válido e iniciar el servicio. Revisión nativa aprobada.
- **Estado:** Reparada (validación beta.1): la configuración se guarda en `/etc/kea/kea-dhcp4.tlania` y el servicio arranca. Verificada en la VM 110 (lote 5 de PR, 2026-12-05): con un rango aislado el archivo existe, un rango fuera de la red se rechaza sin cambiar el archivo, el servicio queda activo con su PID y arrendamientos, y al desactivar DHCP queda inactivo; sin nuevos rechazos de AppArmor. Imagen: `img/ui/sistema/09-servidor-dhcp-activo.png`. Revisión nativa aprobada. **En `main`**: [tlania-system #34](https://github.com/tlaniapbx/tlania-system/pull/34) (fusión `4ea2ea31`).

#### SIS-026 · baja · En `main`

- **Página:** Ayuda (`/help/`): índice
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir Sistema › Panel de control. 2. Pulsar *Ayuda* y mirar el índice de la ayuda.
- **Observado:** El índice muestra «Dashboard» y el menú dice «Panel de control».
- **Esperado:** El índice usa los mismos nombres que el menú, en español.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** `framework/html/help/frameLeft.php:110` toma el nombre del menú sin pasarlo por el catálogo (la entrada viene de `desc="Dashboard"` en `tlania-system/menu.xml`). No es texto del manual.
- **Reparación:** Traducir el nombre de cada entrada en el índice de la ayuda con el catálogo del menú.
- **Estado:** Reparada. **En `main`**: tlania-framework #45 (commit `e1d037b`, `load_language_menu()` también en `help/frameLeft.php`), con la prueba `tests/help_es_test.php`. El manual ya no lleva el aviso.

#### SIS-027 · baja · Reparada en rama

- **Página:** Canal Beta (`menu=betachannel`)
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Sistema › Canal Beta. 2. Leer el texto del interruptor.
- **Observado:** El manual dice «Interruptor ON/OFF»; la pantalla muestra «Sí»/«No» (desde SIS-018).
- **Esperado:** El manual cita «Sí»/«No».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** El manual no se actualizó cuando se reparó SIS-018.
- **Reparación:** Citar «Sí/No».
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 01 dice «Interruptor Sí/No».

#### SIS-028 · baja · Reparada en rama

- **Página:** Sistema: Respaldar/Restaurar, Parámetros de Red y Ping y Tracepath
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Respaldar/Restaurar y mirar el botón de la programación. 2. Abrir Parámetros de Red › Editar. 3. Abrir Sistema › Red › Ping y Tracepath.
- **Observado:** El manual dice «Respaldo automático», cuatro campos de red y «Ping & Tracepath»; la pantalla dice «Establecer Respaldo Automático», tiene un quinto campo «Dispositivo de puerta de enlace» y el menú dice «Ping y Tracepath».
- **Esperado:** El manual usa los nombres de la pantalla y describe todos los campos.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Textos del manual escritos antes de los cambios del producto.
- **Reparación:** Usar los nombres de la pantalla y añadir el campo.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 01 usa «Establecer Respaldo Automático», describe «Dispositivo de puerta de enlace» y titula «Ping y Tracepath».

#### SIS-029 · baja · En `main`

- **Página:** Parámetros de Red (`menu=network_parameters`): etiqueta Host
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Red › Parámetros de Red › Editar. 2. Leer la etiqueta del campo Host.
- **Observado:** La etiqueta dice «Host (Ex. host.example.com)», con «Ex.» en inglés.
- **Esperado:** «Host (p. ej. equipo.ejemplo.com)», como el manual.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** `modules/network_parameters/index.php:71` arma la etiqueta con el ejemplo fijo en inglés.
- **Reparación:** Pasar la etiqueta completa por el catálogo.
- **Estado:** Reparada (validación beta.1): la etiqueta completa pasa por `_tr()` y sale «Host (p. ej. equipo.ejemplo.com)». Prueba `tests/lang_es_coverage_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 3 de PR, 2026-12-05). **En `main`**: [tlania-system #32](https://github.com/tlaniapbx/tlania-system/pull/32) (fusión `0c06223d`). El manual ya usa `equipo.ejemplo.com`.

#### SIS-030 · baja · En `main`

- **Página:** Respaldar/Restaurar (`menu=backup_restore`): subir un archivo con extensión `.TAR` en mayúsculas (B2-01) (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldar/Restaurar. 2. Subir un archivo llamado `RESPALDO.TAR`.
- **Observado:** El navegador lo acepta, pero el servidor lo rechaza con «Nombre de archivo de respaldo no válido».
- **Esperado:** Se guarda como `tlaniabackup-<fecha>-up.tar`, como con `.tar`.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, lote 3 de PR, 2026-12-05).
- **Causa:** `backup_restore_upload_target_name()` en `modules/backup_restore/libs/backupFiles.lib.php` no distinguía mayúsculas de forma distinta a la expresión del navegador (`/\.tar$/i`).
- **Reparación:** Pasar a minúsculas la extensión `.tar` final antes de validar, sin cambiar la validación.
- **Estado:** Reparada (validación beta.1): prueba `tests/backup_upload_delete_test.php`. Verificada en la VM 110 (lote 3 de PR, 2026-12-05): `RESPALDO.TAR` se guarda como `-up.tar` y los nombres con `../` se rechazan. **En `main`**: [tlania-system #33](https://github.com/tlaniapbx/tlania-system/pull/33) (fusión `d7bc2189`).

#### SIS-031 · baja · En `main`

- **Página:** Menú Sistema: entradas de actualizaciones, paquetes y repositorios que ya no existen (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Actualizar una central desde una compilación que creó las entradas `updates`, `packages` y `repositories`. 2. Abrir el menú Sistema.
- **Observado:** Aparecían Actualizaciones, Repositorios y Paquetes sin módulo que las respalde.
- **Esperado:** El menú solo muestra módulos que existen.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, lote 3 de PR, 2026-12-05).
- **Causa:** `menu.xml` de `tlania-system` conservaba las entradas comentadas y `module.conf` dejaba `menu_obsolete=` vacío.
- **Reparación:** Borrar el bloque comentado y declarar `menu_obsolete=updates packages repositories`.
- **Estado:** Reparada (validación beta.1, hallazgo B3): prueba `tests/packaging_test.sh`. Verificada en la VM 110 (lote 3 de PR, 2026-12-05): con las filas sembradas desaparecen tras `tlania-module-sync` y las bases de menús quedan como antes. **En `main`**: [tlania-system #32](https://github.com/tlaniapbx/tlania-system/pull/32) (fusión `0c06223d`).

#### SIS-032 · media · En `main`

- **Página:** Respaldar/Restaurar (`menu=backup_restore`): «Seleccionar todas las opciones»
- **Repositorio:** tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldar/Restaurar. 2. Pulsar la etiqueta «Seleccionar todas las opciones».
- **Observado:** La etiqueta no marca las casillas (0 marcadas). Al marcarlas por script, Procesar funciona.
- **Esperado:** La etiqueta marca todas las casillas de su grupo.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía de capacitación).
- **Causa:** Las etiquetas de los siete «seleccionar todo» de la plantilla no están asociadas a su casilla (`<label for>`).
- **Reparación:** Asociar cada etiqueta con su casilla en los siete casos. Prueba: 7 casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): las etiquetas «Seleccionar todas las opciones» y «Seleccionar todo en esta sección» marcan y desmarcan sus casillas. Verificada en la VM 110 (lote 6 de PR, 2026-12-05): 26/26 marcadas y 0/26 al segundo clic; cada sección marca su grupo y el respaldo se completa. Imagen: `img/ui/sistema/23-respaldo-componentes.png`. Nota: el texto de cada casilla individual sigue siendo un `<span>` (fuera del alcance de este cambio). **En `main`**: [tlania-system #35](https://github.com/tlaniapbx/tlania-system/pull/35) (fusión `85867e99`).

#### SIS-033 · baja · En `main`

- **Página:** Panel de control, applet «Correos» de un usuario sin cuenta de webmail (`index.php?menu=dashboard`) (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-system
- **Pasos:** 1. Crear un usuario (grupo Operator, sin cuenta de webmail). 2. Entrar con ese usuario. 3. Mirar el applet «Correos» del Panel de control.
- **Observado:** El applet dice «You don't have a webmail account» en inglés.
- **Esperado:** El aviso en español: «No hay cuenta de email asociada con este usuario.»
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** `tlania-system` `modules/dashboard/applets/Emails/lang/es.lang` no tiene la clave; está en `applets/System/lang/es.lang:25` y se usa en `applets/System/index.php:68,83,88,94`, pero `dashboard/index.php:65-66` carga solo el catálogo del applet pedido.
- **Reparación:** Agregar la clave al catálogo del applet «Correos».
- **Estado:** Reparada (validación beta.1): el applet «Correos» muestra «No hay cuenta de email asociada con este usuario.» Verificada en la VM 110 (2026-12-05) con un usuario del grupo Operator sin webmail; sin errores de PHP ni de JS. **En `main`**: [tlania-system #36](https://github.com/tlaniapbx/tlania-system/pull/36) (fusión `d0d97745`).

#### SIS-034 · alta · En `main`

- **Página:** `index.php?menu=backup_restore` (Recorrido con el tema tlania (2026-12-06), R-02)
- **Repositorio:** tlania-system
- **Pasos:** 1. Copiar a la carpeta de respaldos de la central un respaldo hecho en un Issabel 5 (`issabelbackup-AAAAMMDDHHMMSS-al.tar`). 2. Abrir Sistema › Respaldar/Restaurar.
- **Observado:** La lista muestra el respaldo solo con el botón «Migrar desde Issabel 4»; no hay «Restaurar» y el nombre solo descarga. Un respaldo de Issabel 5 (mismo PBX 2.12) no se puede restaurar desde la interfaz.
- **Esperado:** Decisión del responsable (2026-12-06): esta versión solo migra desde Issabel 5 con `tlania-export` y `tlania-import`, y Respaldar/Restaurar solo restaura respaldos de Tlania. Un respaldo de Issabel 5 **no** se restaura: su fila muestra, sin botón de acción, un aviso que remite a la importación (manual 07). Un respaldo de otro sistema (Issabel 4, Elastix, FreePBX) se muestra como «no compatible», sin botón de migración.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-system` `modules/backup_restore/index.php:203-216` busca el programa `tlaniapbx` en `backup/versions.xml`; el respaldo de Issabel trae `issabelpbx` (2.12.0), la versión queda vacía y `version_compare('', actual, '!=')` es verdadero, así que se ofrece la migración.
- **Reparación:** Cambiada por la decisión del 2026-12-06 (R-27): en `modules/backup_restore/index.php`, ofrecer «Restaurar» solo si `versions.xml` nombra `tlaniapbx`; si nombra `issabelpbx`, mostrar el aviso «Este respaldo es de Issabel 5: para migrar use `tlania-export` y `tlania-import`» sin botón; en cualquier otro caso, «no compatible», sin los botones *Migrar desde Elastix*, *Migrar desde Issabel 4* ni *Migrar desde FreePBX*. El parche anterior `R-02-tlania-system-backup-restore-issabelpbx.patch` (ofrecía «Restaurar») queda descartado. Pruebas por agregar en `tests/`: `versions.xml` con `tlaniapbx` → «Restaurar»; con `issabelpbx` 5.x → aviso de importación y sin botón; sin `tlaniapbx` ni `issabelpbx` → «no compatible».
- **Estado:** **En `main`**: [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41) (fusionado el 2026-12-06). Respaldar/Restaurar ofrece «Restaurar» solo en un respaldo de Tlania; uno de Issabel 5 muestra el aviso de usar `tlania-export` y `tlania-import`, sin botón, y el servidor rechaza restaurarlo; uno de otro sistema (Issabel 4, Elastix, FreePBX) muestra «no compatible». Verificada en la VM 110 (2026-12-06): aviso sin botón, un POST falsificado de restauración vuelve a la lista y `--restore-status` sigue en `STATE none`.

#### SIS-035 · baja · En `main`

- **Página:** `index.php?menu=backup_restore`, botón «Migrar desde Issabel 4» (Recorrido con el tema tlania (2026-12-06), R-03)
- **Repositorio:** tlania-system
- **Pasos:** 1. Pulsar «Migrar desde Issabel 4» sobre un respaldo cuya versión no es compatible. 2. Esperar el resultado.
- **Observado:** Salen «Abriendo archivo de respaldo...OK», «Versión de Elastix no compatible o archivo de backup incorrecto» y «Error!», pero la página sigue mostrando «--POR FAVOR ESPERE HASTA QUE FINALICE--» (3 minutos observados). La etiqueta del botón dice «Issabel 4» con un respaldo de Issabel 5.
- **Esperado:** La vista de progreso muestra el estado final (error) y quita el aviso de espera; la etiqueta nombra la versión real del respaldo.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-system` `modules/backup_restore` (vista de progreso y textos): no quita el aviso de espera tras el error. Sin diagnosticar a fondo.
- **Reparación:** Mostrar el estado final y quitar el aviso de espera. La etiqueta deja de importar: con la reparación de SIS-034 (decisión del 2026-12-06) se retiran los botones de migración. Sin parche. Prueba por agregar: tras «Versión no compatible… Error!» el aviso de espera no queda en pantalla.
- **Estado:** **En `main`**: [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41) (fusionado el 2026-12-06). Se quitaron los botones «Migrar desde Issabel 4», «Migrar desde Elastix» y «Migrar desde FreePBX», su vista de progreso y los auxiliares de migración. Verificada en la VM 110 (2026-12-06): `restore.php`, `migration.tpl` y `tlania_migration*.sh` ya no existen tras instalar el paquete.

#### SIS-036 · media · En `main`

- **Página:** Importación con `tlania-import`, paso `mariadb`, base `asteriskcdrdb` (Recorrido con el tema tlania (2026-12-06), R-05)
- **Repositorio:** tlania-system
- **Pasos:** 1. Exportar con `tlania-export` una central Issabel 5 cuya base de CDR tiene rutinas propias. 2. Ejecutar `tlania-import` en la central nueva.
- **Observado:** La carga se detiene: «ERROR 1370 (42000): alter routine command denied to user … for routine 'asteriskcdrdb.FIRST_DAY'». Las tablas ya estaban cargadas (750 mil registros de CDR).
- **Esperado:** La importación carga las rutinas y termina el paso.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-system` `setup/usr/share/tlania/privileged/backupengine` (lo usa `tlania-import`): el volcado de `asteriskcdrdb` trae más de 15 rutinas propias (`FIRST_DAY`, `AUDIO`, `Encuesta*`) con `DEFINER=root@localhost`, y la cuenta temporal de la importación no tiene `CREATE/ALTER ROUTINE`.
- **Reparación:** La cuenta temporal recibe `CREATE/ALTER ROUTINE` y `EXECUTE`, el `DEFINER` de funciones y procedimientos pasa a `CURRENT_USER` y al final quedan con `SQL SECURITY INVOKER`. Parche `R-11a-tlania-system-backupengine-view-definers.patch` (incluye R-05 y reemplaza a `R-05-tlania-system-backupengine-routine-definers.patch`): en la central de laboratorio se cargaron y quedaron las 21 rutinas. Prueba por agregar: un volcado con una función y un procedimiento con `DEFINER=root@localhost` se carga con la cuenta temporal, queda como `SECURITY INVOKER` y la cuenta se borra.
- **Estado:** **En `main`**: [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41) (fusionado el 2026-12-06): el `DEFINER` de rutinas y vistas pasa a `CURRENT_USER` con `SQL SECURITY INVOKER`, la cuenta temporal recibe `CREATE/ALTER ROUTINE` y `EXECUTE`, y las vistas van en un segundo archivo con aviso por cada una que falla. Verificada en la VM 110 (2026-12-06) con la importación del paquete de prueba: 54 vistas y 21 rutinas en `asteriskcdrdb`.

#### SIS-037 · alta · En `main`

- **Página:** Respaldar/Restaurar (`menu=backup_restore`) y `tlania-import`: vistas de `asteriskcdrdb` (Recorrido con el tema tlania (2026-12-06), R-11)
- **Repositorio:** tlania-system + tlania-framework
- **Pasos:** 1. Restaurar desde Sistema › Respaldar/Restaurar el respaldo de una central Issabel 5 cuya base `asteriskcdrdb` tiene 54 vistas propias. 2. Repetir con `tlania-import`.
- **Observado:** «Restaurar» falla con tres errores seguidos: «ERROR 1227 … SET USER» (vistas con `DEFINER=root`), «execute command denied … FIRST_DAY» y «FUNCTION asteriskcdrdb.FIRST_DAY does not exist» (el respaldo de Issabel no trae rutinas y la vista `LLAMADASCONTESTADAS` usa esa función). `tlania-import` quitaba las 54 vistas sin avisar: quedaban tablas vacías.
- **Esperado:** La restauración termina, las vistas existen y, si una no se puede crear, se avisa con su nombre; ninguna vista se pierde en silencio.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-system` `backupengine` (`be_run`, `be_mysql_restore_account`, `be_mysql_routine_definers`, `be_mysql_load_untrusted`): `DEFINER` de las vistas, falta de `EXECUTE` y función ausente. `tlania-framework` `additionals/usr/share/tlania/import/TlaniaImport.class.php` (`stepMariadb`): llama a `be_mysql_strip_definer_views`, pensada para el esquema `mysql`, sobre todas las bases.
- **Reparación:** Dos parches. `R-11a-tlania-system-backupengine-view-definers.patch`: `DEFINER` de las vistas a `CURRENT_USER` con `SQL SECURITY INVOKER`, `EXECUTE` para la cuenta temporal y vistas en un segundo archivo cargado con `--force`, con un aviso con el nombre de cada vista que falla. `R-11b-tlania-framework-import-keep-views.patch` (sobre R-09, F-030): solo el esquema `mysql` pierde sus vistas. Probados en una central de laboratorio: «Restaurar» terminó con 53 de 54 vistas y el aviso con el nombre de la que falta; `tlania-import` dejó las 54 vistas y 21 rutinas. Pruebas por agregar: vista con `DEFINER` (se crea como `INVOKER`); vista que llama a una función del mismo volcado (se crea); vista que llama a una función ausente (aviso con el nombre y restauración correcta); vistas de una base importada existen después.
- **Estado:** **En `main`**: [tlania-framework #52](https://github.com/tlaniapbx/tlania-framework/pull/52) (fusionado el 2026-12-06): el paso `mariadb` solo quita las vistas del esquema `mysql`; las demás se cargan con `DEFINER=CURRENT_USER` y `SQL SECURITY INVOKER` mediante el `backupengine` de [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41); una vista que no se crea queda como `WARN:` del informe. Pendiente: comprobarlo en la VM 110 con los paquetes de `main` (la prueba con parches de laboratorio ya se hizo).

#### SIS-038 · media · En `main`

- **Página:** Respaldar/Restaurar: contenido del respaldo de MariaDB (Recorrido con el tema tlania (2026-12-06), R-12)
- **Repositorio:** tlania-system
- **Pasos:** 1. Crear un respaldo en una central cuya base de CDR tiene funciones o procedimientos propios. 2. Restaurarlo en otra central.
- **Observado:** El respaldo de Tlania no incluye las funciones ni los procedimientos (igual que el de Issabel), así que las vistas que dependen de ellos no se restauran.
- **Esperado:** El respaldo incluye las rutinas y la restauración las recrea.
- **Evidencia:** Sin imagen (se vio en el código del respaldo; sin prueba en la central).
- **Causa:** `tlania-system` `setup/usr/share/tlania/privileged/backupengine` (respaldo de MariaDB, cerca de la línea 2448): llama a `mysqldump` sin `--routines`.
- **Reparación:** Agregar `--routines` al volcado de esquema. Sin parche. Prueba por agregar: respaldar y restaurar una base con una función propia; comprobar en el recorrido de Respaldar.
- **Estado:** **En `main`**: [tlania-system #41](https://github.com/tlaniapbx/tlania-system/pull/41) (fusionado el 2026-12-06): el respaldo de MariaDB llama a `mysqldump` con `--routines`. Verificada en la VM 110 (2026-12-06): el respaldo web trae `asteriskcdrdb.sql` con 21 rutinas y su restauración termina con «¡Proceso de restauración completado!» (54 vistas, 21 rutinas).

#### SIS-039 · media · En `main`

- **Página:** Respaldar/Restaurar (`menu=backup_restore`): botón «Subir» (Recorrido con el tema tlania (2026-12-06), R-20)
- **Repositorio:** tlania-theme + tlania-system
- **Pasos:** 1. Abrir Sistema › Respaldar/Restaurar con el tema `tlania`. 2. Mirar el botón «Subir» junto a «Respaldo FTP».
- **Observado:** El botón «Subir» queda cortado y tapado: se ve solo la mitad de su caja (recuadro 4 de la imagen).
- **Esperado:** El botón «Subir» completo y visible, con el mismo alto que sus vecinos.
- **Evidencia:** [06-respaldar-restaurar.png](../img/ui/sistema/06-respaldar-restaurar.png)
- **Causa:** `tlania-theme` `setup/var/www/html/themes/tlania/css/tlania-modules.css` líneas 163-167 (`div.jfilestyle label`, alto de 36 px) frente al complemento `jquery-filestyle` de `tlania-system` `modules/backup_restore/themes/default/css/jquery-filestyle.css`, que fija alto y posición del contenedor. No confirmada la regla exacta.
- **Reparación:** Dar al contenedor `div.jfilestyle` el mismo alto que los botones y quitar el posicionamiento absoluto del complemento dentro del tema. Prueba visual con la captura de la página.
- **Estado:** **En `main`**: [tlania-theme #3](https://github.com/tlaniapbx/tlania-theme/pull/3) (fusionado el 2026-12-06). Causa confirmada: la hoja `jquery-filestyle.css` del módulo se carga después del tema con el mismo selector y su `display: inline-block` sustituía al `inline-flex` del tema; ahora `div.jfilestyle label` usa `inline-flex !important` con el texto centrado. Prueba: `tests/ui_layout_test.sh`. Pendiente: comprobar en la VM 110 con los paquetes de `main` (a 1366 y 390 px, en claro y oscuro) y recapturar la imagen; no se ha verificado en la VM.

#### SIS-040 · media · En `main`

- **Página:** Panel de control (`menu=dashboard`) (Recorrido con el tema tlania (2026-12-06), R-22)
- **Repositorio:** tlania-theme + tlania-system
- **Pasos:** 1. Abrir Sistema › Panel de control. 2. Mirar el applet «Discos Duros» y «Gráfico de Rendimiento».
- **Observado:** (a) En «Gráfico de Rendimiento» la leyenda (Llam. Sim., Uso CPU, Uso mem.) se dibuja encima de la gráfica y tapa las curvas. (b) En «Discos Duros» el enlace «Obtener reporte de directorios» no se ve: el texto de aviso llega al borde de la tarjeta y debajo queda un hueco vacío (recuadro 3 de la imagen).
- **Esperado:** (a) La leyenda fuera del área del gráfico. (b) El enlace «Obtener reporte de directorios» visible bajo el aviso, dentro de la tarjeta.
- **Evidencia:** [01-dashboard.png](../img/ui/sistema/01-dashboard.png)
- **Causa:** (a) `tlania-theme` `css/tlania-modules.css` líneas 75-80 (`#dashboard-applet-performancegraph`, `.legend`): la leyenda de flot queda posicionada sobre el lienzo. (b) `tlania-system` `modules/dashboard/applets/HardDrives/` (`harddrives.tpl`, cadena «Fetch directory report» en `index.php` línea 117): el enlace queda fuera de la altura fija de la tarjeta del tema, recortado. No confirmadas.
- **Reparación:** (a) Reservar un margen para la leyenda (`legend.container` de flot o una columna aparte). (b) Dejar que la tarjeta crezca con su contenido o mover el enlace arriba del aviso. Prueba visual con la captura del panel.
- **Estado:** **En `main`**, en dos partes, fusionadas el 2026-12-06: (a) la leyenda de «Gráfico de Rendimiento» se dibuja en un contenedor propio debajo de la gráfica, con las tres series en una fila ([tlania-system #43](https://github.com/tlaniapbx/tlania-system/pull/43), prueba `tests/dashboard_perf_legend_test.php`); (b) el applet de Discos Duros ya no queda recortado: `.appletwindow` pasa a `height: auto` con `min-height: 300px` y su contenido vuelve al flujo normal ([tlania-theme #3](https://github.com/tlaniapbx/tlania-theme/pull/3), prueba `tests/ui_layout_test.sh`). Pendiente: comprobar en la VM 110 con los paquetes de `main` (a 1366 y 390 px, en claro y oscuro) y recapturar la imagen; no se ha verificado en la VM.

### Mi extensión

#### MIE-001 · media · En `main`

- **Página:** `index.php?menu=myex_config`
- **Repositorio:** tlania-framework
- **Pasos:** 1. Entrar con un usuario sin extensión asociada. 2. Abrir Mi extensión → Ajustes. 3. Pulsar el enlace «aquí».
- **Observado:** La ventana abre la lista de usuarios y no el formulario para asociar una extensión: el servidor responde 302 a `?menu=userlist`.
- **Esperado:** El formulario de edición del usuario que entró.
- **Evidencia:** [01-ajustes.png](../img/ui/mi-extension/01-ajustes.png), [02-formulario-extension.png](../img/ui/mi-extension/02-formulario-extension.png)
- **Causa:** `editUser_userExtension()` guarda el identificador del usuario como entero y `editUser()` lo valida con `ctype_digit()`, que en PHP 8 es falso para un entero (`framework/html/modules/userlist/index.php`).
- **Reparación:** Guardar el identificador como cadena de dígitos.
- **Estado:** corregida en rama `fix/ui-userextension-id` de tlania-framework (9586af0), con prueba `tests/userlist_userextension_test.php`; comprobada en la VM. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### MIE-002 · baja · En `main`

- **Página:** `index.php?menu=userlist&action=edit_userExtension&rawmode=yes`
- **Repositorio:** tlania-framework
- **Pasos:** Abrir el formulario desde el enlace «aquí».
- **Observado:** La ventana se ve sin el tema de Tlania: fondo blanco, tipografía y controles antiguos.
- **Esperado:** La ventana con el tema.
- **Evidencia:** [02-formulario-extension.png](../img/ui/mi-extension/02-formulario-extension.png)
- **Causa:** La plantilla `edit_userExtension.tpl` no carga la hoja de estilos del tema (no investigado).
- **Reparación:** Cargar los estilos del tema en esa plantilla.
- **Estado:** Reparada en la rama `fix/ui-framework-dates-and-popups` de `tlania-framework` (commits `72b2a18`, `a1f513e`, `6d8cc2e` y `60dd418`, PR #22), con las pruebas `tests/form_date_widget_i18n_test.php` y `tests/userlist_userextension_theme_test.php`: la ventana va dentro del contenedor de contenido del tema y sigue el tema claro u oscuro; en los dos, «Guardar» ya no se superpone. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-framework #22](https://github.com/tlaniapbx/tlania-framework/pull/22).

### Extras

#### EXT-001 · alta · En `main`

- **Página:** `index.php?menu=meet`
- **Repositorio:** tlania-extras
- **Pasos:** Pulsar *Iniciar* (aun con la lista de correos vacía).
- **Observado:** Se abre una ventana nueva en servidores externos de terceros (un dominio de videoconferencias y el MiroTalk público) con una sala nueva. Hace falta Internet y la reunión pasa por ese servicio.
- **Esperado:** Una sala en un servidor propio, o un aviso claro de que usa un servicio externo y que se puede desactivar.
- **Evidencia:** sin imagen: la captura se quitó con el módulo
- **Causa:** El módulo apunta a servidores públicos (*Powered by MiroTalk*).
- **Reparación:** Permitir configurar la dirección de un MiroTalk propio, avisar al usuario y mantenerlo desactivado por defecto en instalaciones sin Internet.
- **Estado:** Resuelta quitando el módulo. Decisiones del responsable del proyecto (2026-12-04): «quita el de meet no va para esta vercion», «el meet tambien se quita del proyecto revisa» y «quitalo en la nueva iso ya no se incluira a meet». Tlania Meet se retiró del proyecto: el módulo, sus restos de licencia, la dependencia del metapaquete `tlania`, las pruebas que lo recorrían, la configuración de Let's Encrypt que copiaba la suya, el menú que volvía al restaurar un respaldo y `meet.db` en la exportación, la importación y la migración. **En `main`**: [tlania-extras #8](https://github.com/tlaniapbx/tlania-extras/pull/8), [tlania-extras #9](https://github.com/tlaniapbx/tlania-extras/pull/9), [tlania-release #9](https://github.com/tlaniapbx/tlania-release/pull/9), [tlania-distro #37](https://github.com/tlaniapbx/tlania-distro/pull/37), [tlaniaPBX #34](https://github.com/tlaniapbx/tlaniaPBX/pull/34), [tlania-security #18](https://github.com/tlaniapbx/tlania-security/pull/18), [tlania-system #19](https://github.com/tlaniapbx/tlania-system/pull/19), [tlania-framework #28](https://github.com/tlaniapbx/tlania-framework/pull/28), [tlania-distro #40](https://github.com/tlaniapbx/tlania-distro/pull/40). **En `main`** (fusionadas el 2026-12-04): [tlaniaPBX #36](https://github.com/tlaniapbx/tlaniaPBX/pull/36), [tlania-system #21](https://github.com/tlaniapbx/tlania-system/pull/21), [tlania-extras #10](https://github.com/tlaniapbx/tlania-extras/pull/10) y [tlania-distro #41](https://github.com/tlaniapbx/tlania-distro/pull/41) (la ISO nueva deja fuera `tlania-extras`; el repositorio APT lo conserva como paquete de transición).

#### EXT-002 · baja · No reproducible

- **Página:** `index.php?menu=meet`
- **Repositorio:** tlania-extras
- **Pasos:** Abrir la pantalla.
- **Observado:** Las etiquetas «Enviar emails de invitación a:» e «Id de Conferencia:» quedan tapadas en parte por sus campos.
- **Esperado:** Etiquetas completas.
- **Evidencia:** sin imagen: la captura se quitó con el módulo
- **Causa:** CSS del módulo (no investigado).
- **Reparación:** Ajustar el diseño del formulario.
- **Estado:** No reproducible: revisado el 2026-12-04, en la imagen de evidencia lo que tapa las etiquetas son los números de la anotación, no los campos. El módulo ya no existe (véase EXT-001).

### Menú PBX

#### PBX-001 · baja · En `main`

- **Página:** Panel del Operador (`menu=control_panel`)
- **Repositorio:** tlania-control-panel
- **Pasos:** 1. Abrir Panel del Operador.
- **Observado:** Parte del texto aparece en inglés: «Connected», «Extensions Online» y «Extensions Offline».
- **Esperado:** Toda la pantalla en español, como el resto de la interfaz.
- **Evidencia:** [02-panel-del-operador.png](../img/ui/pbx-menu/02-panel-del-operador.png).
- **Causa:** Cadenas fijas en `tlania-control-panel`, `control_panel/themes/default/panel.tpl` (líneas 11, 17 y 21), sin pasar por el catálogo de idiomas.
- **Reparación:** Pasar esas cadenas por el sistema de traducción del panel.
- **Estado:** **Reparada** en la rama `fix/ui-control-panel-spanish` de `tlania-control-panel` (commit `635eb7f`), con la prueba nueva `tests/panel_spanish_test.php`, que falla sobre `main` y pasa en la rama. También quedaron en español «Line1/Line2», «Queue», «Agents», «Answered», «Abandoned» y las áreas 4 a 9. Verificada en la central de laboratorio con una llamada 103 → 105. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-control-panel #8](https://github.com/tlaniapbx/tlania-control-panel/pull/8).

#### PBX-002 · baja · En `main`

- **Página:** Configurador de Endpoint (`menu=endpoint_configurator`)
- **Repositorio:** tlania-endpointconfig2
- **Pasos:** 1. Abrir la página y esperar a que cargue.
- **Observado:** La tabla (aplicación en el navegador) tarda unos segundos en dibujarse y no hay indicador de carga.
- **Esperado:** Un indicador de carga mientras se construye la tabla.
- **Evidencia:** [06-configurador-de-endpoint.png](../img/ui/pbx-menu/06-configurador-de-endpoint.png).
- **Causa:** No verificada: la tabla se pinta tras cargar la aplicación del cliente.
- **Reparación:** Añadir un indicador de carga.
- **Estado:** Reparada en la rama `fix/endpoint-loading-indicator` de `tlania-endpointconfig2` (commits `1d5a9eb` y `b12289b`, PR #9), con la prueba `tests/web_loading_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-endpointconfig2 #9](https://github.com/tlaniapbx/tlania-endpointconfig2/pull/9).

#### PBX-003 · baja · En `main`

- **Página:** Grabaciones (`menu=monitoring`)
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Tener al menos una llamada grabada. 2. Abrir PBX › Grabaciones en el tema oscuro.
- **Observado:** Debajo de la tabla, la gráfica de llamadas sale en un recuadro blanco brillante que rompe el tema oscuro.
- **Esperado:** La gráfica con el fondo y los colores de texto del tema.
- **Evidencia:** Central de laboratorio alpha.4 (2026-12-04), con dos grabaciones del código `*1`.
- **Causa:** `tlania-pbx/modules/monitoring/themes/default/datatables.tpl:59` fija `#myChart { background-color: white }`; las etiquetas de Chart.js usan su gris por omisión, pensado para fondo blanco.
- **Reparación:** Quitar el fondo fijo y tomar del tema el fondo del lienzo y el color de las etiquetas y la cuadrícula de Chart.js (`Chart.defaults`), en los dos temas.
- **Estado:** Reparada en la rama `fix/ui-monitoring-chart-dark` de `tlania-pbx` (commits `85277fe` y `f15dc2f`), con la prueba nueva `tests/chart_theme_test.sh`. Verificada en la central de laboratorio con el tema oscuro y al cambiar de tema sin recargar. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-pbx #11](https://github.com/tlaniapbx/tlania-pbx/pull/11).

#### PBX-004 · baja · En `main`

- **Página:** Grabaciones (`menu=monitoring`)
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Abrir PBX › Grabaciones. 2. Mirar la gráfica, la barra de botones, la tabla vacía y la línea del filtro aplicado.
- **Observado:** La leyenda de la gráfica dice «Deleted» y «ALL», el botón «Delete» y la fecha del filtro («04 Dec 2026») salen en inglés, la tabla vacía dice «1 al 1 de 1», el filtro muestra el campo crudo «src» y se recorta la primera letra de «Mostrar» y «Mostrando».
- **Esperado:** Todo en español, la tabla vacía sin filas contadas y los controles completos.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** Textos fijos en `modules/monitoring/themes/default/js/javascript.js`; `index.php` pasaba `null` como datos (DataTables contaba una fila vacía), mostraba el nombre interno del campo y la fecha con el mes del selector; los controles de DataTables desbordaban el contenedor.
- **Reparación:** Pasar a JavaScript las etiquetas traducidas, enviar un arreglo vacío, traducir el campo y el mes, y ajustar el CSS de los controles.
- **Estado:** Reparada en la rama `fix/ui-monitoring-legend-spanish` de `tlania-pbx` (commits `59179e7` y `12263f6`, PR #12, apilada sobre la PR #11), con la prueba nueva `tests/monitoring_legend_es_test.sh`. Verificada en la segunda central de laboratorio (VM 110). **En `main`**: [tlania-pbx #12](https://github.com/tlaniapbx/tlania-pbx/pull/12).

#### PBX-005 · baja · En `main`

- **Página:** Festival (`menu=festival`) (QA-025)
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Abrir PBX › Herramientas › Festival sin el paquete festival instalado.
- **Observado:** El aviso «Festival no está instalado Instale el paquete festival…» no tiene punto entre las dos frases.
- **Esperado:** «…no está instalado. Instale…».
- **Evidencia:** [qa-025-festival-aviso.png](../img/ui/pbx-menu/fallas/qa-025-festival-aviso.png). Después: [qa-025-festival-aviso-despues.png](../img/ui/pbx-menu/fallas/qa-025-festival-aviso-despues.png)
- **Causa:** Dos cadenas unidas sin signo de puntuación.
- **Reparación:** Agregar el punto.
- **Estado:** Reparada en la rama `fix/festival-notice-period` de `tlania-pbx` (commit `a4773577`): el aviso de la página y el de la respuesta AJAX unen las dos frases con punto. Prueba: `tests/modules_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-pbx #15](https://github.com/tlaniapbx/tlania-pbx/pull/15).

#### PBX-006 · baja · En `main`

- **Página:** Conferencia > Nueva Conferencia (`menu=conference`) (QA-026)
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Abrir PBX › Conferencia. 2. Pulsar Nueva Conferencia.
- **Observado:** Las opciones de usuario («Anuncio», «Sólo Escuchar», «Esperar por Líder») se apiñan y la última se parte en dos líneas junto al campo de duración.
- **Esperado:** Casillas con espacio suficiente.
- **Evidencia:** [qa-026-conferencia-opciones.png](../img/ui/pbx-menu/fallas/qa-026-conferencia-opciones.png). Después: [qa-026-conferencia-opciones-despues.png](../img/ui/pbx-menu/fallas/qa-026-conferencia-opciones-despues.png)
- **Causa:** Las casillas comparten una celda estrecha de la tabla.
- **Reparación:** Dar a la celda más ancho o apilar las casillas.
- **Estado:** Reparada en la rama `fix/qa-dec04-ui` de `tlania-pbx` (commit `6e41e205`): cada casilla va con su texto en una etiqueta que no se parte, separada por un margen; el texto también marca la casilla. Prueba: `tests/conference_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-pbx #17](https://github.com/tlaniapbx/tlania-pbx/pull/17).

#### PBX-007 · baja · En `main`

- **Página:** Estado del sistema de TlaniaPBX (`/admin`): notificaciones en UTC y «Aceptar» en lugar de «OK» (D12 y NEW-06) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir la página inicial de `/admin`. 2. Mirar la hora de «Notificaciones» y el estado de Asterisk, Servidor web y SSH en «Estado del servidor».
- **Observado:** La notificación «Symlink Conflict Resolved» sale con la hora UTC (10:20 con hora local 04:20) aunque el sistema y PHP usan America/Mexico_City; el estado de Asterisk, Servidor web y Servidor SSH dice «Aceptar» (el botón «OK» de `amp.po`).
- **Esperado:** Hora en la zona horaria configurada y estado «OK».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `show_syslog()` usaba `gmdate()`; `__()` toma la traducción «OK» igual al texto original como pendiente y recurre a `amp.po`, donde «OK» es el botón «Aceptar».
- **Reparación:** Usar `date()` y traducir las palabras de estado solo con el catálogo del panel.
- **Estado:** Reparada (validación beta.1, D12 y NEW-06): `dashboard_notice_date()` usa la zona horaria de PHP y `draw_status_box()` traduce las palabras de estado con `_gettext()`. Prueba `framework/tests/dashboard_status_time_test.php`. **En `main`**: [tlaniaPBX #54](https://github.com/tlaniapbx/tlaniaPBX/pull/54). Seguimiento: «OK» → «Aceptar» también en los catálogos `es_ES` del panel y de `cidlookup`, para que el estado no dependa de `amp.po`; prueba `tests/es_ok_aceptar_test.php`. **En `main`**: [tlaniaPBX #67](https://github.com/tlaniapbx/tlaniaPBX/pull/67).

#### PBX-008 · baja · En `main`

- **Página:** Festival (`menu=festival`): interruptor con «On» fijo en inglés (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Abrir PBX › Herramientas › Festival con el paquete instalado. 2. Mirar la etiqueta del interruptor de estado.
- **Observado:** La etiqueta del interruptor dice «On» en inglés.
- **Esperado:** «Sí» en español (como Canal Beta, SIS-018).
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `modules/festival/themes/default/js/javascript.js:4` fija `labelOn: "On"`.
- **Reparación:** Tomar la etiqueta del catálogo, como se hizo en Canal Beta.
- **Estado:** Reparada (validación beta.1): el interruptor de Festival usa las etiquetas `LBL_SWITCH_ON/OFF` («Sí»/«No»); prueba `tests/festival_onoff_labels_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05), con un binario de Festival simulado (el estado «activado» real no se probó: la VM no tiene el servicio). **En `main`**: [tlania-pbx #27](https://github.com/tlaniapbx/tlania-pbx/pull/27).

#### PBX-009 · baja · Reparada en rama

- **Página:** Manual 12: sección «Conexiones» del menú de la PBX (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir PBX › Configuración PBX en español. 2. Buscar las troncales y las rutas.
- **Observado:** La sección se llama «Conectividad» (y la página «Rutas salientes», con minúscula); el manual 12 decía **Conexiones → Líneas troncales / Rutas Salientes / Rutas entrantes**.
- **Esperado:** El manual cita los nombres tal como salen.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** Los catálogos `es_ES` de `tlaniaPBX` traen dos traducciones de *Connectivity* («Conectividad» y «Conexiones»); la interfaz muestra «Conectividad».
- **Reparación:** Usar «Conectividad» y «Rutas salientes» en el manual 12.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: el manual 12 y `TRACE.md` dicen **Conectividad → Líneas troncales / Rutas salientes / Rutas entrantes**.

#### PBX-010 · baja · Reparada en rama

- **Página:** Menú PBX: Panel del Operador, Configuraciones QR y Grabaciones del sistema
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir PBX › Panel del Operador. 2. Abrir Configuraciones QR. 3. Abrir Grabaciones del sistema.
- **Observado:** El manual dice que el texto del Panel del Operador sale en inglés; que el QR pide «Dirección del servidor»; y que la grabación usa «Grabar con el teléfono», «Subir archivo» y «Nombre de la grabación». La pantalla está en español, pide «Dirección IP/Host del servidor Tlania» y tiene las pestañas «Grabar» y «Subir Archivo» y el campo «Nombre de Grabación». El menú tiene dos entradas «Grabaciones» (llamadas y sistema).
- **Esperado:** El manual cita los textos de la pantalla.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Textos del manual anteriores a la traducción del producto.
- **Reparación:** Usar los textos de la pantalla y explicar las dos entradas «Grabaciones».
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 04 cita las etiquetas de la pantalla y aclara las dos entradas «Grabaciones».

#### PBX-011 · baja · En `main`

- **Página:** Paquete `tlania-pbx`: dependencia de `php-pear` (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Revisar `debian/control` de `tlania-pbx`. 2. Buscar quién carga `Console/Getopt.php`.
- **Observado:** `hangup.agi` carga `Console/Getopt.php` (de `php-pear`) y el paquete no declara la dependencia; hoy llega solo por `tlania-framework`.
- **Esperado:** El paquete declara lo que sus archivos cargan.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, lote 3 de PR, 2026-12-05).
- **Causa:** `debian/control` sin `php-pear` en `Depends`.
- **Reparación:** Declarar `php-pear` y comprobar en la prueba del paquete que todo archivo que carga una biblioteca PEAR la exige.
- **Estado:** Reparada (validación beta.1): prueba `tests/packaging_test.sh`. **En `main`**: [tlania-pbx #29](https://github.com/tlaniapbx/tlania-pbx/pull/29) (fusión `a8b313ef`).

#### PBX-012 · baja · En `main`

- **Página:** Paquete `tlania-pbx`: entradas de menú comentadas de otros paquetes en `menu.xml` (hallazgo B4) (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-pbx
- **Pasos:** 1. Abrir `menu.xml` de `tlania-pbx`. 2. Buscar `control_panel`, `endpoint_configurator` y `endpoints_batch`.
- **Observado:** Las tres entradas seguían dentro de comentarios XML. No se insertaban en la base de menús: el duplicado era solo aparente, pero confundía las revisiones.
- **Esperado:** Cada entrada solo en el `menu.xml` de su paquete dueño.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, lote 3 de PR, 2026-12-05).
- **Causa:** Bloques comentados heredados.
- **Reparación:** Borrar los bloques; `module.conf` conserva `menu_obsolete=endpoints_batch`.
- **Estado:** Reparada (validación beta.1): prueba `tests/packaging_test.sh`. Verificada en la VM 110 (lote 3 de PR, 2026-12-05): tras `tlania-module-sync` las bases de menús no cambian. **En `main`**: [tlania-pbx #28](https://github.com/tlaniapbx/tlania-pbx/pull/28) (fusión `bccb7678`).

#### PBX-013 · media · En `main`

- **Página:** Menú de Configuración PBX: Despertador (`hotelwakeup`), Altas masivas de DIDs (`bulkdids`), Extensiones a granel (`bulkextensions`) y Libreta telefónica (`phonebook`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Revisar que los módulos están habilitados (`module_admin list`). 2. Buscarlos en Configuración PBX. 3. Abrir `config.php?display=hotelwakeup` (también `bulkdids`, `bulkextensions` y `phonebook`).
- **Observado:** Los cuatro módulos están habilitados y `module_getinfo` devuelve su `menuitems`, pero no salen en el menú y sus páginas responden «No encontrado».
- **Esperado:** Los cuatro aparecen en Configuración PBX y abren.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía de capacitación).
- **Causa:** El puente de inicio de sesión (`tlania_tlaniapbx_auth.php:223`) solo da secciones a los módulos con `<embedcategory>` y los `module.xml` de estos cuatro no lo declaran.
- **Reparación:** Agregar `<embedcategory>` a los cuatro `module.xml` y una prueba en `packaged_modules_test` (los módulos con página deben declararla). Prueba: 4 casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): los cuatro módulos declaran `<embedcategory>` y aparecen en el menú. Verificada en la VM 110 (lote 6 de PR, 2026-12-05): se ven «Despertador de hotel», «DIDs a granel», «Extensiones a granel» y «Agenda telefónica de Asterisk», y cada página abre sin errores de PHP ni de JavaScript. Imágenes: `img/ui/pbx-a-l/{hotelwakeup,bulkdids,bulkextensions,phonebook}-01.png`. **En `main`**: [tlaniaPBX #79](https://github.com/tlaniapbx/tlaniaPBX/pull/79) (fusión `5f979dce`).

### Módulos PBX a-l

#### PBA-001 · media · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir Configuración PBX. 2. Abrir Config Hardware DAHDi.
- **Observado:** Cada carga deja cuatro avisos de PHP por puerto en `/var/log/asterisk/tlaniapbx.log`: `Undefined variable $span` y `Trying to access array offset on null`.
- **Esperado:** La página no debe generar avisos.
- **Evidencia:** Registro `tlaniapbx.log` de la VM 205 (8 repeticiones de cada aviso tras dos cargas).
- **Causa:** `dahdiconfig/views/dahdi_analog_settings.php:44-46`: un bloque de ganancia (`rxgain`/`txgain`) está dentro de un comentario HTML `<!-- -->`; PHP ejecuta el código aunque esté dentro de ese comentario.
- **Reparación:** Eliminar el bloque muerto.
- **Estado:** Reparada en `tlaniaPBX`, rama `fix/ui-pbx-a-l`, commit `175f3bbc`, con la prueba `tests/dahdiconfig_analog_view_test.php`. Verificada en la VM 205: 0 avisos al recargar. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### PBA-002 · baja · En `main`

- **Página:** Configuración de extensiones (`display=extensionsettings`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir el módulo en una central sin extensiones.
- **Observado:** Solo aparece el título; el cuerpo de la página queda vacío, sin mensaje. Con una extensión creada la tabla aparece.
- **Esperado:** Un aviso del tipo «No hay extensiones» o la tabla vacía con sus encabezados.
- **Evidencia:** [34-extensionsettings.png](../img/ui/pbx-a-l/34-extensionsettings.png) (vacía) y `38-extensionsettings-con-extensiones.png` (con datos).
- **Causa:** `extensionsettings/page.extensionsettings.php` construye la tabla dentro del bucle de extensiones del módulo `core`; sin extensiones no escribe nada.
- **Reparación:** Mostrar un mensaje cuando la lista de extensiones esté vacía.
- **Estado:** Reparada en la rama `fix/pbx-admin-layout` de `tlaniaPBX` (commit `66b11dd4`, PR #31), con la prueba `tests/extensionsettings_empty_test.php`: sin extensiones, la página dice «Todavía no hay extensiones.». Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #31](https://github.com/tlaniapbx/tlaniaPBX/pull/31).

#### PBA-003 · baja · En `main`

- **Página:** Módulos con panel lateral (Lista de bloqueo, Extensiones y otros)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir un módulo con lista con la ventana a 1366 píxeles de ancho.
- **Observado:** El panel lateral derecho (Añadir, buscador y lista) se dibuja encima del formulario y tapa la parte derecha de los campos y del título; el botón `»` lo pliega.
- **Esperado:** Formulario y panel sin superposición; el panel debería abrir plegado en pantallas medianas.
- **Evidencia:** [07-blacklist.png](../img/ui/pbx-a-l/07-blacklist.png), `37-extensions-edit.png`. Regresión (2026-12-04): [qa2-pba-003-trunks-390.png](../img/ui/pbx-a-l/fallas/qa2-pba-003-trunks-390.png), [qa2-pba-003-logfiles-settings-390.png](../img/ui/pbx-a-l/fallas/qa2-pba-003-logfiles-settings-390.png), [qa2-pba-003-advancedsettings-390.png](../img/ui/pbx-a-l/fallas/qa2-pba-003-advancedsettings-390.png)
- **Causa:** No verificada: la hoja de estilos que posiciona `nav.rnav` no se revisó.
- **Reparación:** Plegar el panel por defecto por debajo de cierto ancho, o reservarle una columna.
- **Estado:** Reparada (REGRESIÓN-4 de la segunda ronda de QA del 2026-12-04): a 390 px el panel lateral pasa al flujo de la página con el ancho del marco, `div.content` pierde su ancho mínimo y las tablas se desplazan dentro de sí mismas (tlania-framework #35 y tlaniaPBX #44); además `.rnav { float: none }` en Líneas troncales y los controles de Grabaciones se ajustan al marco (tlaniaPBX #50). Pruebas `tests/theme_qa2_dialog_hero_mobile_test.php` y `tests/pbx_qa2_ui_test.php`. **En `main`**: [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35), [tlaniaPBX #44](https://github.com/tlaniapbx/tlaniaPBX/pull/44), [tlaniaPBX #50](https://github.com/tlaniapbx/tlaniaPBX/pull/50). **Antes:** Reparada en la rama `fix/pbx-admin-layout` de `tlaniaPBX` (commit `827944c4`, PR #31), con la prueba `tests/rnav_layout_test.php`: el contenido reserva el ancho del panel y el panel se sigue plegando. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #31](https://github.com/tlaniapbx/tlaniaPBX/pull/31).

#### PBA-004 · alta · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir el módulo.
- **Observado:** (a) La ventana decía «DAHDI esta desactivado» sin tilde. (b) Remite a `dahdi_genconfig`, que Tlania no usa; pulsar **Habilitar** sobrescribiría `chan_dahdi.conf` y `system.conf`, de los que depende el servicio `tlania-dahdi`.
- **Esperado:** (a) Texto sin errores. (b) Una advertencia que explique la convivencia con `tlania-dahdi`; por defecto el módulo no escribe.
- **Evidencia:** [04-dahdi.png](../img/ui/pbx-a-l/04-dahdi.png).
- **Causa:** (a) `dahdiconfig/i18n/es_ES/LC_MESSAGES/dahdiconfig.po:373`. (b) Texto de `dahdiconfig/page.dahdi.php:186`, heredado.
- **Reparación:** (a) Corregir la tilde. (b) Añadir a la ventana la advertencia sobre `tlania-dahdi` y decidir si el módulo debe ofrecer habilitar la escritura en Tlania.
- **Estado:** (a) Reparada en `tlaniaPBX`, rama `fix/ui-pbx-a-l`, commit `151ab064`, con la prueba `tests/dahdiconfig_es_catalog_test.php`. (b) El texto de la ventana advierte de `tlania-dahdi` y de DKMS: rama `fix/pbx-trunk-list-and-texts` de `tlaniaPBX` (commit `a8c0e426`), con la prueba `tests/pbx_es_texts_test.php`; verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. Decisión del responsable del proyecto (2026-12-04) sobre la escritura: «si la pantalla ofrece eso por si alguin mete targetas de ese tipo». La pantalla de DAHDI sigue ofreciendo escribir su configuración, para quien instale tarjetas de ese tipo; no hace falta cambiar código. **En `main`**: [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29), [tlaniaPBX #30](https://github.com/tlaniapbx/tlaniaPBX/pull/30) y la rama `fix/ui-pbx-a-l`, fusionada sin solicitud de cambios.

#### PBA-005 · media · En `main`

- **Página:** Control de flujo de llamadas (`display=daynight`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear un control de flujo (el primero tiene índice 0). 2. Abrirlo desde el panel lateral.
- **Observado:** La barra de acciones muestra Enviar, Restaurar y Volver, sin botón Eliminar: el elemento de índice 0 no se puede borrar desde la interfaz.
- **Esperado:** Botón Eliminar en todo elemento guardado.
- **Evidencia:** Pantalla de edición del control de flujo (botones: Enviar, Restaurar, Volver).
- **Causa:** `daynight/page.daynight.php` pasa `$extdisplay` a `form_action_bar()`, que lee el valor `"0"` como falso («elemento nuevo») y dibuja Restaurar en lugar de Eliminar.
- **Reparación:** Pasar una clave no vacía para todo índice guardado, sin tocar el ayudante compartido (74 llamadas).
- **Estado:** Reparada en `tlaniaPBX`, rama `fix/ui-pbx-a-l`, commit `cc52dfd6`, con la prueba `tests/daynight_action_bar_test.php`. Verificada en la VM 205: el elemento se eliminó desde la interfaz. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### PBA-006 · baja · En `main`

- **Página:** Aviso de extensión en uso (visto en Conferencias)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una extensión personalizada 9990. 2. Crear una conferencia con el mismo número.
- **Observado:** El aviso dice «La extensión 9990 ya está siendo utilizada por: Extensión personalizada: %suitest exten», con un `%s` literal.
- **Esperado:** «… Extensión personalizada: uitest exten».
- **Evidencia:** Ventana de aviso al guardar la conferencia.
- **Causa:** `customappsreg/i18n/es_ES/LC_MESSAGES/customappsreg.po`: `"Custom Extension: "` (sin `%s`) está traducido como `"Extensión personalizada: %s"`; el código solo concatena la descripción.
- **Reparación:** Quitar el `%s` de la traducción.
- **Estado:** Reparada en `tlaniaPBX`, rama `fix/ui-pbx-a-l`, commit `a2e2e28e`, con la prueba `tests/customappsreg_es_catalog_test.php`. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### PBA-007 · media · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`), `/etc/dahdi/system.conf`
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Instalar alpha.4 con una tarjeta analógica. 2. Leer `/etc/dahdi/system.conf`.
- **Observado:** `loadzone = us` y `defaultzone = us`: la central genera los tonos de Estados Unidos (invitación a marcar, ocupado, llamada en espera) aunque la instalación es para México.
- **Esperado:** Tonos del país de la instalación (`mx` para México).
- **Evidencia:** Central de laboratorio alpha.4 con TDM410P (2026-12-03). Se cambió a mano a `mx` y se aplicó con `dahdi_cfg`; la tarjeta siguió en `OK`.
- **Causa:** El valor por omisión es `us` en `dahdiconfig/includes/dahdi_cards.class.php:39-41` y `dahdiconfig/install.php:36` y `:292`; la prueba `framework/tests/dahdiconfig_default_language_test.php:88` lo fija a propósito. La opción `mx` ya existe en la pantalla (`views/dahdi_system_settings.php:47`).
- **Reparación:** Decidir el valor por omisión: `mx` fijo, o tomarlo del país elegido en la instalación o el primer arranque. En sistemas existentes hay que actualizar la fila `tone_region` de `dahdi_advanced`. Mientras tanto, la guía explica cómo cambiarlo.
- **Estado:** Reparada en la rama `fix/pbx-tonezone-mx` de `tlaniaPBX` (commit `9d37e904`), con la prueba nueva `tests/tonezone_mx_default_test.php`. Decisión del responsable del proyecto (2026-12-04): «ponlos para mx y has la anotacion de como cambiarlos a us o a otras». En una instalación nueva `TONEZONE` nace con `mx`; en una actualización se conserva el valor guardado, y la descripción del ajuste explica cómo volver a `us` u otro país desde Configuración avanzada. **En `main`**: [tlaniaPBX #33](https://github.com/tlaniapbx/tlaniaPBX/pull/33) (comprobado el 2026-12-04). **En `main`**: [tlaniaPBX #95](https://github.com/tlaniapbx/tlaniaPBX/pull/95) (2026-12-09): `tone_region` nace en `mx` en `dahdiconfig`; en la VM 110 una actualización conservó `us`. Segunda parte en **`main`**: [tlania-system #47](https://github.com/tlaniapbx/tlania-system/pull/47) (2026-12-09): `dahdi_genconf` escribía `us` porque la semilla de `genconf_parameters` no traía `lc_country`; ahora trae `lc_country mx`. Comprobada en la VM 110 con la ISO 0.1.0-alpha.6 LAB ONLY: `loadzone = mx`, `defaultzone = mx` y `tone_region = mx` en una instalación nueva.

#### PBA-008 · baja · En `main`

- **Página:** Conferencias (`display=conferences`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear la sala 800 con PIN. 2. Llamar a la sala desde una extensión y escribir el PIN.
- **Observado:** Quien llama oye los avisos en español, pero el aviso de entrada de la sala (`confbridge-join`, canal anunciador) sale en inglés.
- **Esperado:** Todos los avisos de la sala en español.
- **Evidencia:** Registro de Asterisk de la central de laboratorio (2026-12-03 23:51): `<CBAnn/800-...> Playing 'confbridge-join.gsm' (language 'en')`. Tras la reparación (23:58): `language 'es'`.
- **Causa:** ConfBridge toma el idioma del anunciador del perfil de sala, no del canal de quien llama (`app_confbridge.c:1653-1655`), y su valor por omisión es `en`. El generador deja `[default_bridge]` sin `language` (`conferences/functions.inc.php:25`).
- **Reparación:** Escribir `language = es` en `[default_bridge]`, como `asterisk.conf` `defaultlanguage = es`.
- **Estado:** Reparada en la rama `fix/pbx-spanish-defaults` de `tlaniaPBX` (commit `4e6e6f70`), con la prueba nueva `tests/spanish_defaults_test.sh`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlaniaPBX #26](https://github.com/tlaniapbx/tlaniaPBX/pull/26).

#### PBA-009 · baja · En `main`

- **Página:** Anuncios (`display=announcement`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir Anuncios para crear uno nuevo. 2. Mirar *Texto a Voz › Idioma*.
- **Observado:** El idioma propuesto es `en-US` en una central en español.
- **Esperado:** `es-ES` por omisión; al editar, el idioma guardado.
- **Evidencia:** Formulario de la central de laboratorio (2026-12-03). Tras la reparación propone `es-ES`.
- **Causa:** `page.announcement.php:18` deja `$tts_lang` vacío en un registro nuevo y la lista muestra su primera opción, `en-US`.
- **Reparación:** Proponer `es-ES` cuando no viene del formulario; la edición sigue leyendo el valor guardado (`page.announcement.php:76`).
- **Estado:** Reparada en la rama `fix/pbx-spanish-defaults` de `tlaniaPBX` (commit `4e6e6f70`), con la prueba nueva `tests/spanish_defaults_test.sh`. Verificada en la central de laboratorio. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlaniaPBX #26](https://github.com/tlaniapbx/tlaniaPBX/pull/26).

#### PBA-010 · media · En `main`

- **Página:** Grabación al momento (código de función `*1`, módulo `core`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Llamar de la 103 a la 104 y contestar. 2. Marcar `*1` durante la llamada.
- **Observado:** No se graba nada: no aparece archivo en `/var/spool/asterisk/monitor` ni se oye el pitido de inicio.
- **Esperado:** Un pitido y la grabación de la llamada, que después se escucha en *Reportes*.
- **Evidencia:** Central de laboratorio alpha.4 (2026-12-04 01:03), con softphones baresip. `core show application Macro`: no registrada. Con la línea cambiada a `Gosub(macro-one-touch-record,s,1)` el código responde; la primera prueba no grabó porque la extensión 103 tenía *Grabación a Demanda* en *Deshabilitar* (el script contesta `ON_DEMAND_SETTING_DISABLED`). Con *Habilitar*, sonó el pitido y quedó `exten-104-103-….wav` en *PBX › Grabaciones*.
- **Causa:** `core/functions.inc.php:2224` escribe `apprecord => *1,caller,Macro,one-touch-record`, y Asterisk 21 y posteriores no tienen `app_macro` (el resto del dialplan ya usa `Gosub`, ver `ext_macro` en `libraries/extensions.class.php:971`).
- **Reparación:** Escribir `Gosub(macro-one-touch-record,s,1)` en ese `addApplicationMap`.
- **Estado:** Reparada en la rama `fix/pbx-one-touch-record` de `tlaniaPBX` (commit `4731399a`), con la prueba nueva `tests/one_touch_record_test.php`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio: `retrieve_conf` escribe la línea nueva y `*1` grabó. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`): solo la configuración, sin llamada. **En `main`**: [tlaniaPBX #25](https://github.com/tlaniapbx/tlaniaPBX/pull/25).

#### PBA-011 · baja · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`), tabla *Hardware análogo*
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir Config Hardware DAHDi y pulsar *Deshabilitar*. 2. Mirar la fila *Puertos FXS*.
- **Observado:** En el tema oscuro la fila sale con fondo lila claro y letras color crema: casi no se lee.
- **Esperado:** La fila con el rayado del tema, legible en los dos temas.
- **Evidencia:** Central de laboratorio alpha.4 (2026-12-04). Fondo calculado `rgb(238, 230, 255)` y texto `rgb(247, 235, 221)`.
- **Causa:** `mainstyle.css:434` del PBX pinta `.alt_table tr:nth-child(even)` de `#eee6ff`, y el tema `tania3` solo cambiaba las tablas `.table.is-striped`.
- **Reparación:** Darle a `.alt_table` el rayado del tema en `tania-pbx.css`.
- **Estado:** Reparada en la rama `fix/ui-pbx-alt-table-stripe` de `tlania-framework` (commits `4341cfb` y `a043ea8`), con la prueba nueva `tests/theme_tables_test.sh`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio. En la segunda central de laboratorio (VM 110, 2026-12-04) no se pudo probar del todo porque no tiene tarjeta DAHDI; la fila vacía «Puertos FXS» se lee bien en el tema oscuro. **En `main`**: [tlania-framework #19](https://github.com/tlaniapbx/tlania-framework/pull/19).

#### PBA-012 · media · En `main`

- **Página:** Extensiones (`display=extensions`), correo del buzón de voz
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Poner una *Dirección de email* en el buzón de una extensión y *Enviar mensajes adjuntos* en *sí*. 2. Dejarle un mensaje de voz. 3. Abrir el correo.
- **Observado:** El correo llega con el audio, pero en inglés: asunto «[PBX]: New message 2 in mailbox 300», remitente «Asterisk PBX» y el enlace literal `http://AMPWEBADDRESS/index.php?menu=voicemail`, que no abre nada.
- **Esperado:** El aviso en español, con remitente de Tlania y sin enlaces rotos.
- **Evidencia:** Central de laboratorio alpha.4 (2026-12-04): buzón 300 → `recepcion@oficina.example`, entregado por postfix a Cyrus y visto en el Webmail.
- **Causa:** `tlaniaPBX/framework/amp_conf/astetc/vm_email.inc` es la plantilla original en inglés; `apply_conf.sh` solo reescribe enlaces que terminan en `/recordings`, así que `AMPWEBADDRESS` queda sin cambiar.
- **Reparación:** Plantilla en español con `charset=utf-8`, `fromstring`, `emailsubject` y `emaildateformat`, sin el enlace.
- **Estado:** Reparada en la rama `fix/pbx-voicemail-email-es` de `tlaniaPBX` (commit `c2630a22`), con la prueba nueva `tests/voicemail_email_template_test.php`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio: el correo llegó en español con acentos y el audio adjunto. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`): solo la plantilla, sin enviar un correo real. **En `main`**: [tlaniaPBX #27](https://github.com/tlaniapbx/tlaniaPBX/pull/27).

#### PBA-013 · baja · En `main`

- **Página:** Extensiones (`display=extensions`) y otros formularios del PBX
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir una extensión y bajar a *Buzón de voz*.
- **Observado:** Los interruptores dicen «si / no»; sin tilde, «si» significa otra cosa. Lo mismo pasa con «Si» en Ajustes SIP e IAX, Estacionamiento, Voceo, Fax, DAHDI y Archivos de registro.
- **Esperado:** «sí / no».
- **Evidencia:** Central de laboratorio alpha.4 (2026-12-04).
- **Causa:** Nueve catálogos `es_ES` traducen `yes`/`Yes` como `si`/`Si`.
- **Reparación:** Corregir esas traducciones.
- **Estado:** Reparada en la rama `fix/pbx-es-yes-accent` de `tlaniaPBX` (commits `ba31a48c` y `17b8016f`), con la prueba nueva `tests/es_yes_accent_test.php`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio con `amp.po` compilado. En la segunda central de laboratorio (VM 110, 2026-12-04) seguía «Si» en Archivos de registro (`logfiles.po`, `msgid "On"`); se corrigió en el commit `1214d9fb` de la misma rama y la prueba se amplió. Verificada allí: 0 «Si» y 22 «Sí». **En `main`**: [tlaniaPBX #24](https://github.com/tlaniapbx/tlaniaPBX/pull/24). Seguimiento (validación beta.1): tres «Si» sin acento que quedaban en `amp.po`, `queues.po` y `fax.po` (por ejemplo, la opción «Sí + (ringinuse=no)» de colas); la prueba `tests/es_yes_accent_test.php` se amplió. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05). **En `main`**: [tlaniaPBX #68](https://github.com/tlaniapbx/tlaniaPBX/pull/68).

#### PBA-014 · baja · En `main`

- **Página:** Control de flujo de llamadas (`display=daynight`)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir Aplicaciones › Control de flujo de llamadas. 2. Desplegar **Modo actual**.
- **Observado:** La segunda opción dice «Anulado (Rojo/BLF encencido)».
- **Esperado:** «Anulado (Rojo/BLF encendido)».
- **Evidencia:** `docs/capacitacion/img/pasos/diaynoche-04-anulado.png` (con la corrección)
- **Causa:** Errata en `daynight/i18n/es_ES/LC_MESSAGES/daynight.po`.
- **Reparación:** Corregir la traducción.
- **Estado:** **reparado en rama** `fix/pbx-daynight-typo` (tlaniaPBX, 24599e17), con prueba en `tests/daynight_spanish_test.php`. Verificado en la central. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlaniaPBX #23](https://github.com/tlaniapbx/tlaniaPBX/pull/23).

#### PBA-015 · baja · En `main`

- **Página:** Ajustes IAX (`display=iaxsettings`) (QA-013)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Ajustes IAX. 2. Leer las etiquetas.
- **Observado:** Errata: «Puerto de **Enalce**».
- **Esperado:** «Puerto de Enlace».
- **Evidencia:** [qa-013-iaxsettings.png](../img/ui/pbx-a-l/fallas/qa-013-iaxsettings.png)
- **Causa:** Errata en `iaxsettings/i18n/es_ES`. La captura muestra la página (la etiqueta queda debajo de la parte visible).
- **Reparación:** Corregir la traducción.
- **Estado:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`): «Puerto de Enlace» en `iaxsettings` y `sipsettings`. Prueba: `tests/pbx_qa_ui_test.php`. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBA-016 · baja · En `main`

- **Página:** Base de datos de clientes (`display=customerdb`) (QA-015)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Base de datos de clientes. 2. Abrir Añadir cliente. 3. Desplegar Provincia y bajar al botón.
- **Observado:** Botón «Submit Changes» en inglés; la lista de estados del formulario es la de Estados Unidos y Australia (MS, MT, NC, … TAS, VIC, NSW).
- **Esperado:** Botón en español; estados de México o campo libre.
- **Evidencia:** [qa-015-customerdb.png](../img/ui/pbx-a-l/fallas/qa-015-customerdb.png). Después: [qa-015-customerdb-despues.png](../img/ui/pbx-a-l/fallas/qa-015-customerdb-despues.png)
- **Causa:** Módulo `customerdb` sin traducir y con lista de estados fija. La captura muestra el formulario con el campo Provincia.
- **Reparación:** Traducir el botón y sustituir la lista por los estados de México o por un campo libre.
- **Estado:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`): botón traducido y los 32 estados de México al principio de la lista; los códigos de EE. UU. y Australia se conservan para los registros que ya existen. Prueba: `tests/pbx_qa_ui_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBA-017 · baja · En `main`

- **Página:** Varias páginas PBX: `dynroute`, `daynight`, `cidlookup`, `asteriskinfo`; Antispam, SMTP Remoto y Configuraciones Avanzadas (QA-016)
- **Repositorio:** tlaniaPBX + tlania-email_admin + tlania-security
- **Pasos:** 1. Abrir Añadir ruta dinámica y Añadir control de flujo. 2. Abrir Añadir fuente (CID Lookup). 3. Abrir Asterisk Info › Registros. 4. Abrir Antispam.
- **Observado:** Textos sueltos en inglés: `dynroute` y `daynight` (botón/atributo «save»; select «choose...»), `cidlookup` (opción «CallerID Name»), `asteriskinfo` pestaña Registros («No objects found.»), «ON/OFF» en los interruptores de Antispam, SMTP Remoto y Configuraciones Avanzadas.
- **Esperado:** Todo en español.
- **Evidencia:** [qa-016-dynroute-choose.png](../img/ui/pbx-a-l/fallas/qa-016-dynroute-choose.png), [qa-016-daynight-form.png](../img/ui/pbx-a-l/fallas/qa-016-daynight-form.png), [qa-016-cidlookup-callerid.png](../img/ui/pbx-a-l/fallas/qa-016-cidlookup-callerid.png), [qa-016-antispam-on.png](../img/ui/pbx-a-l/fallas/qa-016-antispam-on.png). Después: [qa-016-antispam-despues.png](../img/ui/pbx-a-l/fallas/qa-016-antispam-despues.png)
- **Causa:** Cadenas sin traducir en los catálogos de esos módulos y en el interruptor `onoff-switch` de tlania-email_admin.
- **Reparación:** Traducir las cadenas; el interruptor debe decir «Sí/No» o usar un texto localizado.
- **Estado:** Reparada en tres ramas: `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`: `dynroute`, `daynight`, `cidlookup` y `asteriskinfo`, con la prueba `tests/pbx_qa_ui_test.php`), `fix/qa-dec04-ui` de `tlania-email_admin` (commit `db1976bb`: interruptores «Sí/No» de Antispam y SMTP Remoto, con `tests/onoff_labels_spanish_test.php`) y `fix/qa-dec04-ui` de `tlania-security` (commit `508c86cf`: interruptores de Configuraciones Avanzadas, con `tests/sec_onoff_labels_test.php`). Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37), [tlania-email_admin #12](https://github.com/tlaniapbx/tlania-email_admin/pull/12), [tlania-security #21](https://github.com/tlaniapbx/tlania-security/pull/21).

#### PBA-018 · baja · En `main`

- **Página:** Contextos personalizados (`display=customcontextsadmin`) (QA-017)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Contextos personalizados.
- **Observado:** Los contextos de fábrica se listan en inglés («Default Internal Context», «Outbound Routes», «Internal Dialplan»).
- **Esperado:** Nombres en español.
- **Evidencia:** [qa-017-customcontexts-ingles.png](../img/ui/pbx-a-l/fallas/qa-017-customcontexts-ingles.png). Después: [qa-017-customcontexts-despues.png](../img/ui/pbx-a-l/fallas/qa-017-customcontexts-despues.png)
- **Causa:** Los nombres de los contextos de fábrica se guardan en inglés en la base del módulo `customcontexts`.
- **Reparación:** Traducirlos al mostrarlos o sembrarlos en español.
- **Estado:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`): la lista y la edición muestran la descripción guardada traducida. Prueba: `tests/pbx_qa_ui_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBA-019 · baja · En `main`

- **Página:** Configuraciones avanzadas (`display=advancedsettings`), tema claro (QA-019)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir PBX › Configuración PBX › Configuraciones avanzadas.
- **Observado:** El botón flotante «Refrescar Página» tiene contraste 1.3:1.
- **Esperado:** Botón legible.
- **Evidencia:** [qa-019-advancedsettings-claro.png](../img/ui/pbx-a-l/fallas/qa-019-advancedsettings-claro.png). Después: [qa-019-advancedsettings-claro-despues.png](../img/ui/pbx-a-l/fallas/qa-019-advancedsettings-claro-despues.png)
- **Causa:** Estilo del botón en `tania-pbx.css` sin variante para el tema claro.
- **Reparación:** Usar tokens del tema claro para el texto del botón.
- **Estado:** Reparada en la rama `fix/pbx-light-button-contrast` de `tlania-framework` (commit `99d225f7`): los botones claros de las páginas PBX usan `--tl-link` (5.35:1 en el tema claro). Prueba: `tests/theme_light_button_contrast_test.sh`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-framework #29](https://github.com/tlaniapbx/tlania-framework/pull/29).

#### PBA-020 · baja · En `main`

- **Página:** Fax (`display=fax`) (QA-021)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Fax con la consola del navegador abierta.
- **Observado:** Consola del navegador: `JQMIGRATE: jQuery.fn.click() event shorthand is deprecated` (única entrada de consola de todo el rastreo).
- **Esperado:** Sin avisos de consola.
- **Evidencia:** Rastreo de QA de la VM 110 (2026-12-04): `c2light.out` y `crawl.json` del rastreo; sin imagen.
- **Causa:** El módulo `fax` usa `.click()` sin argumentos, que jQuery Migrate marca como obsoleto.
- **Reparación:** Sustituir `.click()` por `.trigger('click')`.
- **Estado:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`): `fax.js` usa `.on('click', …)`. Prueba: `tests/pbx_qa_ui_test.php`. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBA-021 · baja · En `main`

- **Página:** Añadir en `callback`, `callrecording`, `customcontexts`, `customcontextsadmin`, `dialplaninjection`, `dynamicfeatures`, `tts` y `ttsadmin` (QA ronda 2, NUEVA-2)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › el módulo. 2. Pulsar «Añadir». 3. Pulsar «Enviar» con el formulario vacío. Tema oscuro, 1366 px.
- **Observado:** El aviso sale en inglés: «Please enter a valid Description» (callback); «Invalid description specified» (callrecording, tts, ttsadmin); «Class may not be left blank and must contain only letters, numbers and a few select characters!» (customcontexts y customcontextsadmin); «Description must be alpha-numeric and may not be left blank!» (dialplaninjection); «Invalid name specified» (dynamicfeatures). El resto de los módulos ya avisa en español.
- **Esperado:** Los mismos avisos en español.
- **Evidencia:** [qa2-pba-021-callback.png](../img/ui/pbx-a-l/fallas/qa2-pba-021-callback.png), [qa2-pba-021-customcontexts.png](../img/ui/pbx-a-l/fallas/qa2-pba-021-customcontexts.png), [qa2-pba-021-dialplaninjection.png](../img/ui/pbx-a-l/fallas/qa2-pba-021-dialplaninjection.png) (muestran tres de los ocho módulos).
- **Causa:** `tlaniaPBX/dialplaninjection/functions.inc.php:219`, `tlaniaPBX/customcontexts/functions.inc.php:447,610`, `tlaniaPBX/dynamicfeatures/page.dynamicfeatures.php:132`, `tlaniaPBX/customappsreg/functions.inc.php:111`; las cadenas no están traducidas en los `.po` de `es_ES`.
- **Reparación:** Agregar las cadenas al catálogo `es_ES` de cada módulo y pasarlas por la función de traducción de la PBX.
- **Estado:** Reparada (QA ronda 2, NUEVA-2): los avisos de validación de callback y customcontexts pasan por `__()` y los catálogos `es_ES` de los ocho módulos traen la traducción. Prueba `tests/pbx_qa2_i18n_test.php`. **En `main`**: [tlaniaPBX #43](https://github.com/tlaniapbx/tlaniaPBX/pull/43).

#### PBA-022 · baja · En `main`

- **Página:** Información de Asterisk (`display=asteriskinfo`, Resumen) (QA ronda 2, NUEVA-5)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Informes › Información de Asterisk. Tema oscuro, 1366 px.
- **Observado:** Los valores de «No disponibles», «Desconocido» y similares salen en negro (`rgb(0,0,0)`) sobre el fondo azul oscuro: contraste 1.4:1.
- **Esperado:** Texto con el color del tema.
- **Evidencia:** [qa2-pba-022-asteriskinfo-oscuro.png](../img/ui/pbx-a-l/fallas/qa2-pba-022-asteriskinfo-oscuro.png)
- **Causa:** `tlaniaPBX/asteriskinfo/` (estilo en línea) y `tania-pbx.css`.
- **Reparación:** Quitar el color fijo del estilo en línea y heredar el del tema.
- **Estado:** Reparada (QA ronda 2, NUEVA-5): los valores en cero de Información de Asterisk heredan el color del texto del tema. Prueba `tests/pbx_qa2_ui_test.php`. **En `main`**: [tlaniaPBX #44](https://github.com/tlaniapbx/tlaniaPBX/pull/44).

#### PBA-023 · baja · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`), diálogo de escritura (QA ronda 2, NUEVA-6)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Conectividad › Config Hardware DAHDi. 2. Esperar el aviso «¿Desea habilitar las escrituras de configuración?». Tema oscuro, 1366 px.
- **Observado:** El botón «Habilitar» del diálogo es blanco sobre turquesa (2.5:1) y el texto «DAHDI está desactivado…» es rojo puro (3.7:1).
- **Esperado:** Botón y aviso legibles (4.5:1).
- **Evidencia:** [qa2-pba-023-dahdi-oscuro.png](../img/ui/pbx-a-l/fallas/qa2-pba-023-dahdi-oscuro.png)
- **Causa:** `tlaniaPBX/dahdi/` (SweetAlert2) y `tania-pbx.css`.
- **Reparación:** Estilar el botón de confirmación y el texto de alerta con los tokens del tema oscuro.
- **Estado:** Reparada (QA ronda 2, NUEVA-6): el aviso «DAHDI está desactivado…» usa `var(--tl-danger, red)` (tlaniaPBX #44); el botón de confirmación de SweetAlert2 usa `--tl-on-royal` (tlania-framework #35); y los botones por omisión dicen «Aceptar» y «Cancelar» en lugar de «OK» y «Cancel» (tlaniaPBX #50). **En `main`**: [tlaniaPBX #44](https://github.com/tlaniapbx/tlaniaPBX/pull/44), [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35), [tlaniaPBX #50](https://github.com/tlaniapbx/tlaniaPBX/pull/50).

#### PBA-024 · baja · En `main`

- **Página:** Panel lateral de la PBX: botón «Añadir» (todas las páginas con lista a la derecha, por ejemplo `display=trunks`) (QA ronda 2, NUEVA-7)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › un módulo con lista. Tema oscuro y claro, 1366 px.
- **Observado:** El botón «Añadir» del panel lateral usa una letra mucho menor que el resto y su contraste es bajo (texto oscuro sobre turquesa en oscuro; blanco sobre turquesa pálido en claro, cerca de 2:1).
- **Esperado:** Botón del mismo tamaño que los demás y legible.
- **Evidencia:** [qa2-pba-024-panel-oscuro.png](../img/ui/pbx-a-l/fallas/qa2-pba-024-panel-oscuro.png), [qa2-pba-024-panel-claro.png](../img/ui/pbx-a-l/fallas/qa2-pba-024-panel-claro.png)
- **Causa:** `tlaniaPBX/framework/amp_conf/htdocs/admin/assets/css/tania-pbx.css`, regla del panel `#rnav`.
- **Reparación:** Igualar el tamaño de letra del botón al de los demás y usar colores con contraste de 4.5:1.
- **Estado:** Reparada (QA ronda 2, NUEVA-7): el botón «Añadir» del panel lateral recupera el tamaño y el relleno de un botón normal y, deshabilitado, queda opaco con contraste suficiente. Prueba `tests/pbx_qa2_ui_test.php`. **En `main`**: [tlaniaPBX #44](https://github.com/tlaniapbx/tlaniaPBX/pull/44).

#### PBA-025 · media · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`): celdas `TD` en tema oscuro (QA ronda 3, 2026-12-05, PBX-001)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Cambiar el tema a *tania* o *tania2* en modo oscuro. 2. Abrir PBX › Conectividad › Config Hardware DAHDi (tras el aviso de PBA-023). 3. Mirar la tabla de canales. 1366 y 390 px.
- **Observado:** Las celdas `TD` tienen texto claro (`rgb(251,248,255)` en *tania*, `rgb(247,235,221)` en *tania2*) sobre fondo lila casi blanco (`rgb(238,230,255)`): 1.15:1 y 1.03:1. La tabla es ilegible. La captura muestra el aviso encima y la tabla queda detrás.
- **Esperado:** Celdas legibles (4.5:1) en el modo oscuro.
- **Evidencia:** [qa3-pba-025-dahdi-tania-oscuro.png](../img/ui/pbx-a-l/fallas/qa3-pba-025-dahdi-tania-oscuro.png), [qa3-pba-025-dahdi-tania2-oscuro.png](../img/ui/pbx-a-l/fallas/qa3-pba-025-dahdi-tania2-oscuro.png).
- **Causa:** `tlania-framework/framework/html/themes/tania/css/tania-pbx.css`: el rayado de filas del tema no incluía `.alt_table`, así que las filas pares conservaban el fondo claro fijo con el texto claro del modo oscuro.
- **Reparación:** Quitar el fondo fijo de las celdas o usar el token de superficie del tema.
- **Estado:** Reparada (QA ronda 3): el rayado del tema incluye `.alt_table` en el modo oscuro y en el claro (*tania* y *tania2*). Prueba `tests/theme_parity_contrast_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlania-framework #41](https://github.com/tlaniapbx/tlania-framework/pull/41).

#### PBA-026 · baja · En `main`

- **Página:** Añadir IVR (`display=ivr&action=add`, página de aviso de seguridad): desbordamiento horizontal a 390 px (QA ronda 3, 2026-12-05, MOV-001)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › IVR › Añadir con la ventana a 390 px. Cualquier tema, claro y oscuro.
- **Observado:** Un elemento `B` (texto en negrita) mide 362 px en un marco de 336 px en *tania* (26 px de desbordamiento; el marco mide 352 px en *tania2* y 328 px en *tania3*). Aparece barra horizontal y se corta el texto.
- **Esperado:** Ningún desbordamiento horizontal a 390 px.
- **Evidencia:** [qa3-f-015-ivr-add-tania-claro-390.png](../img/ui/pbx-a-l/fallas/qa3-f-015-ivr-add-tania-claro-390.png).
- **Causa:** `tlaniaPBX/framework/amp_conf/htdocs/admin/views/bad_refferer.php:23`: la URL sospechosa (texto en negrita) no partía la línea y desbordaba 26 px a 390 px.
- **Reparación:** Permitir que el texto parta línea (`overflow-wrap: anywhere`) o quitar el ancho fijo.
- **Estado:** Reparada (QA ronda 3): la URL lleva `overflow-wrap:anywhere` en `bad_refferer.php`. Prueba `tests/pbx_qa3_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlaniaPBX #52](https://github.com/tlaniapbx/tlaniaPBX/pull/52).

#### PBA-027 · baja · En `main`

- **Página:** Configuración avanzada (`display=advancedsettings`) y Administración de módulos (`display=modules`, capítulo m-z): desbordamiento de 2 px (QA ronda 3, 2026-12-05, MOV-002)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración › Configuración avanzada y PBX › Administración de módulos. Cualquier tema, 1366 y 390 px.
- **Observado:** Una fila `div.columns` (y el encabezado `modulelist-header` de módulos) mide 2 px más que el marco (963 contra 961 en *tania* a 1366 px; 338 contra 336 a 390 px): aparece una barra de desplazamiento horizontal de 2 px.
- **Esperado:** Sin desplazamiento horizontal.
- **Evidencia:** [qa3-pba-027-advancedsettings-390.png](../img/ui/pbx-a-l/fallas/qa3-pba-027-advancedsettings-390.png).
- **Causa:** `tlaniaPBX/framework/amp_conf/htdocs/admin/assets/css/mainstyle.css`: el margen negativo de `.columns` (Bulma) no estaba compensado en `#page_body`.
- **Reparación:** Compensar el margen de `.columns` en esas dos páginas o recortar el desbordamiento en el marco.
- **Estado:** Reparada (QA ronda 3): `#page_body .columns { margin-inline: 0 }` en `mainstyle.css:640`. Prueba `tests/pbx_qa3_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlaniaPBX #52](https://github.com/tlaniapbx/tlaniaPBX/pull/52).

#### PBA-028 · baja · En `main`

- **Página:** Opciones de Registros de archivo (`display=logfiles_settings`): «Date Format» (QA ronda 3, 2026-12-05, TXT-001)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración › Registros de archivo › Configuración. 2. Mirar el campo del formato de fecha.
- **Observado:** El marcador de posición del campo dice «Date Format» en inglés; el resto de la página está en español.
- **Esperado:** «Formato de fecha».
- **Evidencia:** [qa3-pba-028-logfiles-settings.png](../img/ui/pbx-a-l/fallas/qa3-pba-028-logfiles-settings.png).
- **Causa:** `tlaniaPBX/logfiles/views/settings.php:18`: el `placeholder` es un literal en inglés, sin pasar por `__()`.
- **Reparación:** Envolver el literal en `__()` y agregar «Formato de fecha» al catálogo es_ES de `logfiles`.
- **Estado:** Reparada (QA ronda 3): el marcador de `logfiles/views/settings.php` pasa por `__()` y el catálogo trae «Formato de fecha». Prueba `tests/pbx_qa3_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlaniaPBX #52](https://github.com/tlaniapbx/tlaniaPBX/pull/52).

#### PBA-029 · baja · En `main`

- **Página:** Etiquetas con «?» sin «¿» y nombre anterior del producto en los catálogos es_ES: buzón de voz, PIN, condiciones horarias, contextos, jefe-secretaria, avisos de actualización, Anuncios y CID Superfecta (NEW-02) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Anuncios, Extensiones y CID Superfecta. 2. Leer las etiquetas («Nombre del esquema?», «Tiempo máximo de búsqueda?», «No contestar canal?», «No Atiende?»).
- **Observado:** Varias traducciones cierran la pregunta con «?» sin abrirla con «¿» y tres dicen el nombre anterior del producto mal escrito. El rastreo también vio «Default» y «Open79XX?» en CID Superfecta.
- **Esperado:** Preguntas con «¿…?» y el nombre «TlaniaPBX».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** Catálogos `es_ES` de `tlaniaPBX`. Los «?» de «Nombre del esquema?», «No contestar canal?» o «No Atiende?» vienen del icono de ayuda de cada etiqueta (el rastreo lo leyó como texto); «Default» y «Open79XX» son nombres de esquema y de fuente (datos), no se traducen.
- **Reparación:** Completar los signos y el nombre del producto en los catálogos.
- **Estado:** Reparada (validación beta.1, NEW-02): catálogos con «¿…?» completos y «TlaniaPBX». Prueba `tests/es_strings_qa_beta1_test.php`. **En `main`**: [tlaniaPBX #57](https://github.com/tlaniapbx/tlaniaPBX/pull/57).

#### PBA-030 · baja · En `main`

- **Página:** Configuración avanzada (`display=advancedsettings`) y Ajustes IAX (`display=iaxsettings`): palabras en inglés dentro de frases en español (NEW-05) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración › Configuración avanzada y Ajustes IAX. 2. Leer las etiquetas y las listas.
- **Observado:** «Módulo de Grupo de extensions» y los valores de las listas sin traducir (`yes`, `disabled`, `FILE`, `host`, `caller`, `regonly`, `extensions`).
- **Esperado:** Etiquetas en español; el valor guardado no cambia.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `core/page.advancedsettings.php` e `iaxsettings/page.iaxsettings.php` mostraban la palabra clave tal cual.
- **Reparación:** Mostrar el texto en español seguido de la palabra clave y conservar el `value`.
- **Estado:** Reparada (validación beta.1, NEW-05): `advancedsettings_option_label()` muestra «extensiones (extensions)» y Ajustes IAX traduce la prioridad de códecs; el `value` no cambia. Prueba `tests/es_strings_qa_beta1_test.php`. **En `main`**: [tlaniaPBX #57](https://github.com/tlaniapbx/tlaniaPBX/pull/57).

#### PBA-031 · baja · En `main`

- **Página:** CID Superfecta (`display=superfecta`): «NONE» en inglés (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Herramientas › CID Superfecta. 2. Mirar el valor «NONE» en la lista de esquemas o de fuentes.
- **Observado:** El valor sale como «NONE» en inglés.
- **Esperado:** «Ninguno».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** Por localizar en `tlaniaPBX/superfecta/`; puede ser un dato del esquema y no una etiqueta.
- **Reparación:** Traducir la etiqueta si es un texto de la interfaz.
- **Estado:** Reparada (validación beta.1): la lista «Nivel de depuración» de CID Superfecta muestra Ninguno / INFO / WARN / ALL; prueba `tests/superfecta_debug_level_i18n_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05). **En `main`**: [tlaniaPBX #62](https://github.com/tlaniapbx/tlaniaPBX/pull/62).

#### PBA-032 · baja · En `main`

- **Página:** Configuración avanzada (`display=advancedsettings`): países de «Tonos de indicación de país» en inglés (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Configuración › Configuración avanzada. 2. Buscar «Tonos». 3. Abrir la lista **Tonos de indicación de país**.
- **Observado:** Los países salen en inglés (por ejemplo, «Mexico», «United States»).
- **Esperado:** Los nombres en español (por ejemplo, «México», «Estados Unidos»).
- **Evidencia:** Sin imagen del error; la imagen corregida es [39-advancedsettings-tonos-pais.png](../img/ui/pbx-a-l/39-advancedsettings-tonos-pais.png).
- **Causa:** `core/install.php` llena la tabla `indications_zonelist` con los nombres originales en inglés en cada instalación y actualización.
- **Reparación:** Instalar los nombres en español sin cambiar los códigos `iso` ni los tonos, y conservar los nombres que cambió el administrador.
- **Estado:** Reparada (validación beta.1): `_initialize_zonelist()` instala los 54 nombres en español; al actualizar solo se traducen las filas que conservan el nombre original en inglés; prueba `tests/zonelist_es_names_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05): 35 nombres pasan a español, una fila renombrada queda intacta, `iso` y tonos iguales y una segunda ejecución no cambia nada. **En `main`**: [tlaniaPBX #66](https://github.com/tlaniapbx/tlaniaPBX/pull/66).

#### PBA-033 · media · En `main`

- **Página:** Fuentes de CallerID (`display=cidlookup`) y CID Superfecta (`display=superfecta`): OpenCNAM desactivado o con la API anterior (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Administración › Fuentes de CallerID y pulsar Añadir. 2. Abrir la lista **Tipo de fuente**. 3. En CID Superfecta, revisar la fuente OpenCNAM.
- **Observado:** Fuentes de CallerID no ofrecía OpenCNAM (la opción estaba comentada) y su código generaba la API v2, ya obsoleta, con el SID y el token dentro del plan de marcado; la variante «CDR userfield» escribía en un campo inexistente. La fuente OpenCNAM de Superfecta también usaba la API anterior.
- **Esperado:** OpenCNAM disponible con la API vigente (v3), solo por HTTPS, sin credenciales en el plan de marcado y con un tiempo de espera corto.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `cidlookup/views/main.html.php` (opción comentada), `cidlookup/functions.inc.php` (URL v2 en `CURL()`) y `superfecta/sources/source-OpenCNAM.module`.
- **Reparación:** Reactivar OpenCNAM con la API v3 por medio de un AGI que lea las credenciales de la base de datos, y pasar la fuente de Superfecta a la v3.
- **Estado:** Reparada (validación beta.1): AGI `tlaniapbx-opencnam-lookup.php` (solo HTTPS, sin seguir redirecciones, sin credenciales en el log) y fuente de Superfecta en la v3; pruebas `framework/tests/opencnam_lookup_test.php` y `framework/tests/superfecta_opencnam_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05), sin cuenta real (solo la ruta de error). Observación: con un DNS lento (~5 s en la VM) la consulta vuelve a los 5,2 s en lugar de 3 s; la llamada no se cuelga ni falla. **En `main`**: [tlaniaPBX #69](https://github.com/tlaniapbx/tlaniaPBX/pull/69) y [tlaniaPBX #70](https://github.com/tlaniapbx/tlaniaPBX/pull/70). Seguimiento (lote 3 de PR, 2026-12-05): ambas consultas añaden `CURLOPT_QUICK_EXIT` y con DNS lento terminan a los 2 s (antes 5,2 s); prueba `framework/tests/opencnam_timeout_test.php`. Verificada en la VM 110: 2059/2058/2058 ms frente a 5214/5162/5349 ms antes, sin cambiar el identificador de llamada y sin credenciales en el log. **En `main`**: [tlaniaPBX #71](https://github.com/tlaniapbx/tlaniaPBX/pull/71) (fusión `a7f5b5bf`).

#### PBA-034 · alta · En `main`

- **Página:** CID Superfecta (`display=superfecta`): nombre en caché sin escapar en la depuración del esquema (XSS) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Guardar en la caché de Superfecta un nombre con HTML (por ejemplo `<img src=x onerror=alert(1)>`). 2. Ejecutar la depuración de un esquema con el procesador single o multi.
- **Observado:** El navegador ejecuta el código del nombre (salta el `alert`).
- **Esperado:** El nombre se muestra como texto, escapado.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `superfecta_single.php` y `superfecta_multi.php` imprimen el nombre de la caché sin escapar.
- **Reparación:** Escapar el nombre con `htmlspecialchars()` en la salida de depuración y añadir una prueba.
- **Estado:** Reparada (validación beta.1): salida de depuración escapada; prueba `framework/tests/superfecta_debug_xss_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05): con el código anterior salta el `alert` (2 de 2); con el nuevo no hay diálogos. **En `main`**: [tlaniaPBX #70](https://github.com/tlaniapbx/tlaniaPBX/pull/70).

#### PBA-035 · baja · Reparada en rama

- **Página:** Manual 05 (módulos A-L): botón superior y etiquetas
- **Repositorio:** tlania-docs
- **Pasos:** 1. Guardar un elemento en cualquier módulo y mirar el botón de la barra superior. 2. Comparar etiquetas, títulos y botones con el manual 05.
- **Observado:** El manual dice «Aplicar configuración» y nombres que la pantalla no usa: «Número de identificador de llamante», «Configuración de hardware DAHDI», «Recargar módulo», «Regresar al IVR», «No contestar la llamada», «Jefes superiores», «Guardar en caché», «Clases de servicio (contextos)», «Base de datos de clientes», «Tiempo de espera entre dígitos», «Estadísticas de la PBX», «Número de líneas», «o ninguno» entre los tipos de dispositivo; omite los campos Modo de Grabación y Destino de Grabación de llamadas; y repite el párrafo «Cómo se usa» (Añadir/panel) en páginas sin panel (DAHDI, Búsqueda DUNDi, Códigos de función, Estado, Asterisk Info, Configuración avanzada). Con la central sin extensiones, Configuración de extensiones dice «Todavía no hay extensiones.».
- **Esperado:** El manual cita los textos de la pantalla.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Textos del manual anteriores a los cambios de traducción y de pantalla.
- **Reparación:** Usar «Aplicar Cambios», «Número de Identificador CID», «Config Hardware DAHDi», «Recargar módulo Dahdi en Asterisk», «Volver al IVR», «No contestar canal», «Subjefes», «Cachear resultados», «Clase de servicio», «BBDD de clientes», «Tiempo de espera de marcado», «Estadísticas de TlaniaPBX» y describir las páginas sin panel como tales.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 05 usa esos nombres, añade los campos omitidos y reemplaza el párrafo «Cómo se usa» en las páginas sin panel. «Inventario» se conserva: el menú se traduce en [tlaniaPBX #72](https://github.com/tlaniapbx/tlaniaPBX/pull/72).

#### PBA-036 · baja · En `main`

- **Página:** Menú PBX: nombres de módulos sin traducir (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir el menú PBX. 2. Buscar Inventario, Superfecta CID y las entradas de Copias de seguridad.
- **Observado:** El menú mostraba «Inventory», «CID Superfecta» y, en copias de seguridad, nombres en inglés.
- **Esperado:** Todos los nombres de menú en español: «Inventario», «Superfecta CID», «Copias de seguridad - Servidores/Plantillas/Restaurar».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, lote 3 de PR, 2026-12-05).
- **Causa:** `views/menu.php` traduce el nombre con el catálogo del módulo y luego `amp.po`; `inventorydb.po`, `backup.po`, `superfecta.po` y `digium_phones.po` no tenían la traducción (o estaba obsoleta).
- **Reparación:** Completar los catálogos y comprobar el nombre de menú de todos los módulos.
- **Estado:** Reparada (validación beta.1): catálogos corregidos; prueba `tests/modules_i18n_test.php` (revisa el menú de todos los módulos; «QueueMetrics» se conserva por ser nombre de producto). Verificada en la VM 110 (lote 3 de PR, 2026-12-05): «Inventario» y «Superfecta CID» en el menú. **En `main`**: [tlaniaPBX #72](https://github.com/tlaniapbx/tlaniaPBX/pull/72) (fusión `160096cf`).

#### PBA-037 · media · En `main`

- **Página:** Rutas entrantes (`display=did`), sección Detectar Fax: destino de la detección
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Rutas entrantes y crear una ruta. 2. En Detectar Fax elegir Sí, tipo SIP y espera 4. 3. Elegir como destino Terminar llamada › Colgar y guardar. 4. Volver a abrir la ruta.
- **Observado:** El destino de la detección de fax queda vacío: `fax_incoming.destination` se guarda sin valor y al reabrir la ruta el campo `gotoFAX` está vacío.
- **Esperado:** El destino elegido se guarda y se usa al detectar un fax.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; lote 4 de PR en la VM, comprobado a mano en la interfaz).
- **Causa:** `admin/helpers/tlaniapbx_helpers.php:226` ya agrega el sufijo «FAX» al valor del selector y `fax/functions.inc.php:757` (`fax_hookProcess_core`) lo agrega otra vez, así que busca `$_REQUEST['…FAXFAX']`; el resto de los módulos lee `$_REQUEST[$_REQUEST['goto0']]` sin agregar nada.
- **Reparación:** Leer `$_REQUEST[$_REQUEST['gotoFAX']]` como los demás módulos. Prueba con 2 casos que fallan antes del cambio.
- **Estado:** Reparada (validación beta.1): el destino de la detección de fax se guarda y se muestra al reabrir la ruta. Verificada en la segunda central de laboratorio (VM 110, lote 5 de PR, 2026-12-05): `fax_incoming.destination` queda en `app-blackhole,hangup,1` y, al cambiarlo a una cola, en `ext-queues,400,1`; guardar sin cambios lo conserva. Imagen: `capacitacion/img/pbx/did-fax-destino.png`. **En `main`**: [tlaniaPBX #75](https://github.com/tlaniapbx/tlaniaPBX/pull/75) (fusión `6c88dee3`).

#### PBA-038 · media · En `main`

- **Página:** Rutas entrantes y salientes: borrar una ruta (grabación de llamadas, fuente de CallerID, idioma, Superfecta, conjuntos de PIN)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una fuente de CallerID y un conjunto de PIN. 2. Crear una ruta entrante con grabación, fuente de CallerID, idioma y Superfecta, y una ruta saliente con grabación y conjunto de PIN. 3. Borrar las dos con Eliminar › Sí. 4. Revisar las tablas de los módulos.
- **Observado:** Las rutas desaparecen pero quedan filas huérfanas en `callrecording_module`, `cidlookup_incoming`, `language_incoming`, `superfecta_to_incoming` y `pinset_usage`. Solo `fax_incoming` se limpia.
- **Esperado:** Al borrar una ruta se borran también sus filas de los módulos que la usan.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; lote 4 de PR en la VM, comprobado a mano en la interfaz).
- **Causa:** La interfaz envía `action=delete` (`core/page.did.php:55`) pero los ganchos de esos módulos esperan `delIncoming` o `delroute`, y nada limpia las filas cuya ruta ya no existe.
- **Reparación:** Aceptar `action=delete` en los ganchos de `cidlookup`, `superfecta`, `languages`, `callrecording` y `pinsets`, y limpiar en `install.php` las filas cuya ruta ya no existe (solo si la tabla de rutas tiene filas). Prueba: 31 casos, 5 fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): al eliminar una ruta se limpian las filas de grabación, fuente de CallerID, idioma, Superfecta, conjuntos de PIN y fax. Verificada en la VM 110 (lote 5 de PR, 2026-12-05): tras eliminar una ruta entrante y una saliente las seis tablas quedan en 0 y las huérfanas sembradas a mano se borran con `module_admin -f install`, sin tocar las vivas. Revisión nativa y verificador independiente aprobados (toca datos guardados). **En `main`**: [tlaniaPBX #76](https://github.com/tlaniapbx/tlaniaPBX/pull/76) (fusión `71ee6287`).

#### PBA-039 · media · En `main`

- **Página:** Extensiones: borrar una extensión desde la barra de acciones
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una extensión y agregarla a una cola, a un grupo de timbrado, a un Correo de Voz Masivo, al directorio y a un grupo de voceo. 2. Borrarla con el botón Eliminar de la barra de acciones. 3. Revisar la cola, el grupo, `voicemail.conf`, vmblast, el directorio, el voceo y la lista de usuarios (userman).
- **Observado:** La extensión desaparece pero sigue en colas, grupos de timbrado, `voicemail.conf`, vmblast, directorio, voceo y userman.
- **Esperado:** Al borrar la extensión se quita de todos esos módulos.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; hallazgo del escritor de PBA-038, comprobado en el código).
- **Causa:** Los módulos que guardan la extensión (colas, grupos de timbrado, buzón, vmblast, directorio, voceo y userman) solo reconocen `action=del`, pero el botón Eliminar de la barra de acciones envía `action=delete`.
- **Reparación:** Aceptar la acción de borrado de la barra en esos módulos. El buzón se borra como `del`, con protección contra nombres vacíos, «/» y «.»; los miembros ya guardados en las colas no se limpian porque no se distinguen de números externos. Prueba: 2 casos más de seguridad del borrado del buzón.
- **Estado:** Reparada (validación beta.1): al eliminar una extensión se retira de colas, grupos de timbrado, voceo, Correo de Voz Masivo y directorio, y se borra su buzón. Verificada en la VM 110 (lote 5 de PR, 2026-12-05) con la extensión 199: fuera de usuarios, dispositivos, `voicemail.conf` y todos esos módulos, y el resto de las extensiones intactas; `userman` no está instalado en la VM y no se probó. Revisión nativa aprobada (toca datos guardados). **En `main`**: [tlaniaPBX #77](https://github.com/tlaniapbx/tlaniaPBX/pull/77) (fusión `b833055f`).

#### PBA-040 · alta · En `main`

- **Página:** Extensión DAHDI (`display=extensions`): campo «Canal»
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir Configuración PBX › Extensiones y crear una extensión DAHDI. 2. Pulsar Enviar sin tocar el campo «Canal».
- **Observado:** El campo «Canal» (`devinfo_channel`) no se ve (la lista está vacía y oculta el campo de texto) pero es obligatorio: «Por favor, introduzca el canal para este dispositivo». Sin tarjeta la extensión no se puede crear desde la interfaz.
- **Esperado:** Una lista con los canales FXS libres, o el campo de texto si no hay ninguno.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía de capacitación).
- **Causa:** `dahdiconfig` dibujaba la lista de canales vacía y ocultaba el campo de texto.
- **Reparación:** Mostrar la lista solo con canales FXS libres y dejar visible el campo de texto cuando no hay canales. Prueba: 4 casos que fallaban antes del cambio. Queda por probar el guardado con un canal escrito (extensión 198 del lote 6).
- **Estado:** Reparada (validación beta.1): la lista de canales solo muestra canales FXS libres y, si no hay ninguno, el campo de texto «Canal» queda visible con el aviso «No hay canales DAHDI libres». Verificada en la VM 110 (lote 6 de PR, 2026-12-05): la extensión 198 con canal 7 guarda `DAHDI/7`; los formularios PJSIP e IAX2 no muestran el campo. Imagen: `capacitacion/img/pbx/extensions-dahdi-canal.png`. Revisión nativa aprobada. Queda abierta, aparte, la edición de una extensión DAHDI (el «Canal» llega vacío). **En `main`**: [tlaniaPBX #80](https://github.com/tlaniapbx/tlaniaPBX/pull/80) (fusión `8e962340`).

#### PBA-041 · media · En `main`

- **Página:** Extensiones y dispositivos: contraseña (secret) débil
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear o editar una extensión SIP o PJSIP. 2. Escribir un secret débil como `12345` o `ab12`. 3. Pulsar Enviar.
- **Observado:** La interfaz rechaza el secret con «Por favor, introduzca una contraseña para este dispositivo», como si el campo estuviera vacío.
- **Esperado:** Un aviso que diga que la contraseña es débil y por qué no se guarda.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía de capacitación, observación).
- **Causa:** El rechazo usa el mensaje de campo obligatorio; `weakSecret()` solo se aplica en el navegador, no en el servidor (limitación previa, no cambia).
- **Reparación:** Aviso propio y fijo, protegido contra `json_encode` inválido, con la misma condición `!isEmpty && weakSecret()`; sigue sin guardar. Prueba: 26 casos, 9 fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): un secret débil se rechaza con el aviso propio «La contraseña es débil: use al menos seis caracteres, con al menos dos números y dos letras.» y no se guarda; un secret vacío conserva el aviso anterior. Verificada en la VM 110 (lote 6 de PR, 2026-12-05): «ab1» no guarda, uno fuerte guarda. Revisión nativa aprobada y verificador independiente sin bloqueadores. Limitación previa: la validación solo corre en el navegador. **En `main`**: [tlaniaPBX #81](https://github.com/tlaniapbx/tlaniaPBX/pull/81) (fusión `707c239f`).

#### PBA-042 · alta · En `main`

- **Página:** Directorio (`display=directory`): botón Eliminar y identificador no numérico
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Directorio y crear un directorio con entradas. 2. Abrir ese directorio y pulsar Eliminar. 3. Aparte, enviar el guardado o el borrado con un identificador como `1 OR 1=1`.
- **Observado:** Eliminar en la página del propio directorio da el error fatal de PHP `DELETE FROM directory_entries WHERE id =` (identificador vacío). Un identificador no numérico llegaba sin comillas a las sentencias SQL: guardar con `1 OR 1=1` borraba las entradas de todos los directorios y borrar con él borraba todos los directorios.
- **Esperado:** Eliminar borra solo el directorio abierto y un identificador que no sea un número se ignora.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; lote 5 de PR, hallazgo en la interfaz).
- **Causa:** `directory/functions.inc.php:196` (`directory_delete`) usaba `$vars['id']`, que no llega en la petición real (llega `extdisplay`), y los identificadores se concatenaban sin validar ni entrecomillar en guardar, leer y borrar.
- **Reparación:** Tomar `id` o `extdisplay` y aceptar solo identificadores numéricos (`directory_clean_id`) al guardar, leer y borrar. Prueba: 19 casos que fallaban antes del cambio. Seguimiento: `directory_get_dir_entries` y `directory_get_dir_details` usan `escapeSimple` sin comillas.
- **Estado:** Reparada (validación beta.1): Eliminar borra el directorio sin error y los identificadores como `1 OR 1=1`, `1' OR '1'='1` o vacío no borran nada. Verificada en la VM 110 (lote 7 de PR, 2026-12-05): el borrado real envía `extdisplay` e `id`; se borraron directorios de prueba (con entradas y el predeterminado) sin error y los demás quedaron intactos; guardar con una entrada nueva funciona. Verificador independiente y revisión nativa aprobados (toca datos guardados y valida entrada). **En `main`**: [tlaniaPBX #82](https://github.com/tlaniapbx/tlaniaPBX/pull/82) (fusión `168d4ed0`).

#### PBA-043 · alta · En `main`

- **Página:** Extensión DAHDI (`display=extensions`): canal al crear y al editar
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una extensión DAHDI con un canal (por ejemplo 7). 2. Abrirla de nuevo para editarla. 3. Pulsar Enviar o Eliminar.
- **Observado:** El canal no se guarda al crear: el `INSERT` en la tabla `dahdi` omite la columna obligatoria `flags`, MariaDB en modo estricto lo rechaza («error adding to DAHDi table») y la tabla queda vacía. Al editar, «Canal» sale vacío y bloquea Enviar y Eliminar con «Por favor, introduzca el canal para este dispositivo».
- **Esperado:** El canal se guarda al crear, se muestra al editar y Eliminar funciona.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; lote 6 de PR, hallazgo al probar PBA-040).
- **Causa:** `core_devices_adddahdi` (`core/functions.inc.php`) insertaba en `dahdi` sin `flags`, que es NOT NULL; sin fila, el formulario de edición no tenía canal que mostrar.
- **Reparación:** Incluir `flags` en el `INSERT`; si falta la fila, tomar el canal de `devices.dial` (`DAHDI/<n>`); Eliminar (`action=delete`) omite la validación del navegador en el formulario de edición. Prueba con casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): la extensión DAHDI guarda su canal y lo muestra al editar. Verificada en la VM 110 (lote 7 de PR, 2026-12-05): una extensión existente muestra «Canal» con valor; una nueva con canal 7 crea las filas de `dahdi` (`channel`, `dial` y `flags`) sin nuevos errores; re-guardar sin cambios funciona; con el canal vacío Enviar queda bloqueado y Eliminar borra la extensión y sus filas. Verificador independiente y revisión nativa aprobados (toca datos guardados). **En `main`**: [tlaniaPBX #83](https://github.com/tlaniapbx/tlaniaPBX/pull/83) (fusión `442beaff`).

#### PBA-044 · media · En `main`

- **Página:** Extensiones: borrar una extensión desde la barra de acciones (fax, dictado e idioma)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una extensión con fax, dictado e idioma propios. 2. Borrarla con el botón Eliminar de la barra de acciones. 3. Revisar `fax_users`, los datos de dictado y de idioma y los ajustes de teléfonos Digium.
- **Observado:** La extensión desaparece pero quedan sus filas de `fax_users`, de dictado y de idioma, y el módulo de teléfonos Digium escribe ajustes vacíos al borrar.
- **Esperado:** Al borrar la extensión se limpian esos datos y no se escribe nada vacío.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; auditoría del código, seguimiento de PBA-039; aún sin prueba en la VM).
- **Causa:** Los ganchos `fax_configprocess` (`fax/functions.inc.php:159-171`), `dictate_configprocess` (`:209`), `languages_configprocess` (`:232`) y `digium_phones_configprocess` solo reconocen `action=del`, pero la barra envía `action=delete`.
- **Reparación:** Aceptar `action=delete` en esos cuatro ganchos. Prueba: 10 casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): al borrar una extensión desde la barra no quedan datos de fax, dictado ni idioma, y la edición los conserva. Verificada en la VM 110 (lote 8 de PR, 2026-12-05): una extensión con fax, dictado e idioma se borró por la interfaz sin filas residuales y otra, editada, conservó sus datos. Verificador independiente y revisión nativa aprobados. **En `main`**: [tlaniaPBX #84](https://github.com/tlaniapbx/tlaniaPBX/pull/84) (fusión `08e77b10`).

#### PBA-045 · baja · Reparada en rama

- **Página:** Guía 11-ajustes-avanzados/13: Inventario (`inventorydb`) (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir PBX › Configuración PBX › Otros. 2. Comparar el nombre del menú con la guía.
- **Observado:** El menú se llama «Inventario» (tlaniaPBX #72); la guía decía «Inventory».
- **Esperado:** La guía usa el nombre del menú.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Texto de la guía anterior a tlaniaPBX #72.
- **Reparación:** Decir «Inventario» en la ruta y en el paso 1.
- **Estado:** Reparada en rama `docs/guia-final-walk` de `tlania-docs`: 13-inventario dice «Inventario» en la ruta y en el paso 1.

#### PBA-046 · baja · En `main`

- **Página:** Extensiones: aviso «La extensión *500 ya está siendo utilizada por: …» (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › Extensiones. 2. Crear una extensión con un número que ya usa un código de función (por ejemplo `*500`). 3. Mirar el aviso.
- **Observado:** El aviso sale con el botón «OK» en inglés (`Swal.fire` en línea en `core/functions.inc.php:9648`; el mixin de `pbxlib.js:1411` no lo alcanza).
- **Esperado:** El botón dice «Aceptar».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; cierre del recorrido).
- **Causa:** `tlaniaPBX` `core/functions.inc.php:9648`: el diálogo se crea en línea, sin el texto del botón en español.
- **Reparación:** Dar al diálogo el texto de botón en español.
- **Estado:** Reparada (validación beta.1): el aviso «La extensión *500 ya está siendo utilizada por: …» muestra el botón «Aceptar». Verificada en la VM 110 (lote 10, 2026-12-05). Nota: el texto del aviso se escapa como HTML antes de pasarlo a Swal, de modo que si la descripción lleva comillas se ven las entidades; es un comportamiento previo que no se cambió. **En `main`**: [tlaniaPBX #86](https://github.com/tlaniapbx/tlaniaPBX/pull/86) (fusión `259c75d5`).

#### PBA-047 · baja · En `main`

- **Página:** Config Hardware DAHDi (`display=dahdi`), tema `tlania` (Recorrido con el tema tlania (2026-12-06), R-21)
- **Repositorio:** tlaniaPBX + tlania-theme
- **Pasos:** 1. Abrir PBX › Configuración PBX › Config Hardware DAHDi con el tema `tlania`.
- **Observado:** Los encabezados de la tabla quedan encimados unos sobre otros y no se leen.
- **Esperado:** Encabezados legibles, cada uno en su columna.
- **Evidencia:** [04-dahdi-hardware.png](../img/ui/pbx-a-l/04-dahdi-hardware.png)
- **Causa:** No confirmada: la tabla del módulo en `tlaniaPBX` (`dahdi`) con anchos fijos y la regla `html.tl-pbx .table thead th` de `tlania-theme` (`css/tlania-pbx.css` líneas 111-116).
- **Reparación:** Quitar los anchos fijos de los encabezados o permitir salto de línea; confirmar en la VM. Prueba visual con la captura.
- **Estado:** **En `main`**: [tlaniaPBX #92](https://github.com/tlaniapbx/tlaniaPBX/pull/92) (fusionado el 2026-12-06). Causa confirmada: `mainstyle.css` fija `table-layout: fixed` a toda `table.table`; la tabla de hardware digital tiene siete columnas iguales en unos 450 px. Ahora lleva la clase `notfixed` y va dentro de un `.table-container` que desplaza en horizontal. Prueba: `tests/dahdiconfig_digital_view_test.php`. Pendiente: comprobar en la VM 110 con los paquetes de `main` (a 1366 y 390 px, en claro y oscuro) y recapturar la imagen; no se ha verificado en la VM.

#### PBA-048 · baja · Abierta

- **Página:** Control de flujo (`display=daynight`) y Grupos horarios (`display=timegroups`) (Recorrido con el tema tlania (2026-12-06), R-23)
- **Repositorio:** tlaniaPBX + tlania-theme
- **Pasos:** 1. Abrir PBX › Configuración PBX › Control de flujo de llamadas y abrir un elemento. 2. Repetir con Grupos horarios. 3. Mirar la barra Enviar / Restaurar / Volver.
- **Observado:** La barra de acciones queda debajo del borde inferior del marco y hay que desplazar la página para verla.
- **Esperado:** La barra visible sin desplazar, o pegada al borde inferior de la ventana.
- **Evidencia:** [18-daynight.png](../img/ui/pbx-a-l/18-daynight.png), [25-timegroups.png](../img/ui/pbx-m-z/25-timegroups.png)
- **Causa:** No confirmada: `form_action_bar()` en `tlaniaPBX` `framework/amp_conf/htdocs/admin/helpers/tlaniapbx_helpers.php` línea 346 y la altura del contenedor del marco en `tlania-theme` (`css/tlania-pbx.css`, `css/tlania-layout.css` línea 131, `min-height: 100vh`).
- **Reparación:** Hacer la barra `position: sticky; bottom: 0` dentro del marco, o ajustar la altura del contenedor. Prueba visual en las dos páginas. Relacionada con PBA-005 (otra falla de la misma barra, ya reparada).
- **Estado:** Abierta. Sin reparación todavía: pendiente de una medición en la VM 110 (2026-12-06), que compare `calcHeight` de `iframe.js` con `positionActionBar` de `pbxlib.js` para decidir dónde se repara; no hay rama ni PR.

#### PBA-049 · media · En `main`

- **Página:** Información sobre Asterisk (`display=asteriskinfo`, Registros, Pares, Canales…) (plan de pruebas alpha.5, 2026-12-06)
- **Repositorio:** tlania-theme
- **Pasos:** 1. Crear una troncal PJSIP con registro (netelip) y aplicar. 2. Abrir PBX › Configuración PBX › Informes › Información sobre Asterisk › Registros.
- **Observado:** La salida de texto queda recortada a 488 px de 971–1114: no se ve la columna «Status» del registro (*Registered*) y no hay forma de desplazarla.
- **Esperado:** Ver toda la salida, o desplazarla dentro de su recuadro.
- **Evidencia:** [pba-049-registros-antes.png](../img/ui/pbx-a-l/fallas/pba-049-registros-antes.png). Después: [pba-049-registros-despues.png](../img/ui/pbx-a-l/fallas/pba-049-registros-despues.png)
- **Causa:** `tlania-theme` `css/tlania-pbx.css`: la regla de las tarjetas (`.box { overflow: hidden }`) se aplica también a la salida monoespaciada (`div.box.is-family-monospace`, `white-space: pre`) de `tlaniaPBX/asteriskinfo/page.asteriskinfo.php`.
- **Reparación:** `html.tl-pbx .box.is-family-monospace { overflow-x: auto; }` en los temas `tlania` y `tlania3`; prueba `tests/ui_layout_test.sh`.
- **Estado:** Reparada y comprobada en la VM 208 con el paquete del CI (2026-12-06): la salida se desplaza y se ve *Registered*. **En `main`**: [tlania-theme #5](https://github.com/tlaniapbx/tlania-theme/pull/5). Llega a la ISO siguiente a la alpha.5.

#### PBA-050 · baja · En `main`

- **Página:** Rutas salientes (`display=routing`), ayuda de «Identificador CID de Ruta» (plan de pruebas alpha.5, P1.12, 2026-12-06)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir una ruta saliente. 2. Leer la ayuda de «Identificador CID de Ruta». 3. Llamar por la ruta con CID en la extensión y en la ruta, con «Anular Extensión» sin marcar y marcada.
- **Observado:** La ayuda decía que el CID de la ruta reemplaza a todos «excepto … CID de Extensión/Usuario si se marca», y tenía la errata «torncal». En la central pasa lo contrario de lo que se entiende: sin marcar gana la extensión; marcada, gana la ruta.
- **Esperado:** Una ayuda que diga qué hace la casilla «Anular Extensión».
- **Evidencia:** Prueba P1.12 (CDR de la 208 por cada combinación) en el PR
- **Causa:** Traducción en `es_ES/amp.po` de `tlaniaPBX` (`framework/amp_conf/htdocs/admin/i18n`).
- **Reparación:** Traducción nueva: «…el CID de la extensión o del usuario, salvo que marque «Anular Extensión»», sin la errata; prueba `tests/route_cid_help_i18n_test.php`.
- **Estado:** Reparada y comprobada en la VM 208 con el paquete del CI (2026-12-06). **En `main`**: [tlaniaPBX #93](https://github.com/tlaniapbx/tlaniaPBX/pull/93). Llega a la ISO siguiente a la alpha.5.

#### PBA-051 · media · En `main`

- **Página:** Colas (`display=queues`), «Entrar si la cola está vacía» y «Salir si la cola está vacía» (plan de pruebas alpha.5, P2.5, 2026-12-06)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir una cola. 2. Abrir cualquiera de las dos listas.
- **Observado:** Además de Sí, Estricto, Ultra Estricto, No y Tolerante, ofrecían «Yes in all queues» (valor `all`), que Asterisk no acepta en esos campos y que se guardaba tal cual.
- **Esperado:** Solo las opciones que describe la ayuda.
- **Evidencia:** `casos/P2.5` del plan alpha.5 y el PR
- **Causa:** `tlaniaPBX` `queues/page.queues.php`: las dos listas se armaban sobre el `$items` de «Pausa Automática» sin vaciarlo.
- **Reparación:** `$items = array();` antes de cada lista; prueba `tests/queues_empty_options_test.php`. Una cola que ya tenga `all` muestra «Sí» y queda en `yes` al guardarla.
- **Estado:** Reparada y comprobada en la VM 208 con el paquete del CI (2026-12-06). **En `main`**: [tlaniaPBX #94](https://github.com/tlaniapbx/tlaniaPBX/pull/94). Llega a la ISO siguiente a la alpha.5.

#### PBA-052 · baja · En `main`

- **Página:** Colas (`display=queues`), «Pausa Automática» (plan de pruebas alpha.5, 2026-12-06)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir una cola. 2. Abrir la lista «Pausa Automática».
- **Observado:** Opciones en inglés: «Yes in this queue only», «Yes in all queues».
- **Esperado:** «Sí, solo en esta cola», «Sí, en todas las colas».
- **Evidencia:** El PR
- **Causa:** Faltaban en `queues/i18n/es_ES/LC_MESSAGES/queues.po`.
- **Reparación:** Traducciones nuevas; la misma prueba.
- **Estado:** Reparada y comprobada en la VM 208 (2026-12-06). **En `main`**: [tlaniaPBX #94](https://github.com/tlaniapbx/tlaniaPBX/pull/94).

#### PBA-053 · media · En `main`

- **Página:** Códigos de función de desvío: `*720`, `*900` y `*520` (plan de pruebas alpha.5, P4.6, VM 208, 2026-12-06)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Desde una extensión marcar `*720`.
- **Observado:** No pide nada: guarda el desvío al «0» y dice «desvío a la extensión 0». Lo mismo con `*900` (si está ocupado) y `*520` (si no está disponible).
- **Esperado:** Pide el número y lo guarda, como dice la pantalla de códigos de función.
- **Evidencia:** `casos/P4.6/codigos.log` del plan alpha.5; en la VM 110, `dialplan show *720@from-internal` caía en `app-cf-on`
- **Causa:** `tlaniaPBX` `callforward/functions.inc.php`: el include de `app-cf-on` (patrón `_*72.`) iba antes que el de `app-cf-prompting-on`, y Asterisk se queda con el primero que coincide.
- **Reparación:** Generar los códigos del más largo al más corto; prueba `tests/callforward_include_order_test.php`.
- **Estado:** Reparada y comprobada en la VM 110 con el paquete del CI (2026-12-09): `*720`, `*900` y `*520` llegan a su contexto y `*72101` sigue en `app-cf-on`. **En `main`**: [tlaniaPBX #97](https://github.com/tlaniapbx/tlaniaPBX/pull/97).

#### PBA-054 · baja · En `main`

- **Página:** Reporte CDR (`menu=cdrreport`), paginación de la tabla (plan de pruebas alpha.5, P3.1, 2026-12-06)
- **Repositorio:** tlania-theme
- **Pasos:** 1. Abrir Reportes › Reporte CDR con más de 50 registros. 2. Bajar al pie de la tabla.
- **Observado:** Después del botón 5 salen unos diez círculos vacíos; «Siguiente» y «Último» bajan a otras líneas y tapan «(filtrado de un total de …)».
- **Esperado:** Primero, Anterior, 1 a 5, …, Siguiente y Último en una línea.
- **Evidencia:** `casos/P3.1/img/cdr-paginacion.png` del plan alpha.5; reproducida en Chromium con el DataTables del módulo y la hoja del tema
- **Causa:** `tlania-theme` `tlania-modules.css`: con el estilo de Bootstrap la clase `paginate_button` va en el `<li>` (el botón es su `<a>` flotante) y el tema le daba borde y 34 px de ancho mínimo.
- **Reparación:** El `<li>` de esa paginación ya no se dibuja (dos temas); 6 revisiones nuevas en `tests/ui_layout_test.sh`.
- **Estado:** Reparada (2026-12-09); comprobada en la reproducción local, antes y después. **En `main`**: [tlania-theme #7](https://github.com/tlaniapbx/tlania-theme/pull/7).

#### PBA-055 · media · En `main`

- **Página:** Troncales (`display=trunks`), **Deshabilitar troncal** en una troncal PJSIP (anotada en tlania-framework #57, 2026-12-07)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Deshabilitar una troncal PJSIP. 2. Aplicar Cambios. 3. `pjsip show endpoints` y `pjsip show registrations`.
- **Observado:** La troncal sigue en `pjsip.conf`: se registra con el proveedor y recibe llamadas; solo se bloquea la salida (`OUTDISABLE`). Una troncal chan_sip deshabilitada sí desaparece.
- **Esperado:** Una troncal deshabilitada no se registra ni recibe llamadas.
- **Evidencia:** VM 110: `trunk2` (PJSIP) con 4 entradas en `pjsip show endpoints` antes, 0 al deshabilitarla y 4 al habilitarla otra vez
- **Causa:** `tlaniaPBX` `core/functions.inc.php`, `generate_pjsip_additional()`: la consulta de troncales PJSIP no miraba `trunks.disabled`.
- **Reparación:** Excluir `disabled='on'` en los dos SELECT y en los dos motores; prueba `framework/tests/pjsip_disabled_trunk_test.php`.
- **Estado:** Reparada y comprobada en la VM 110 (2026-12-09). **En `main`**: [tlaniaPBX #98](https://github.com/tlaniapbx/tlaniaPBX/pull/98).

### Módulos PBX m-z

#### PBZ-001 · media · En `main`

- **Página:** Cualquier módulo con lista a la derecha (`music`, `ringgroups`, `queues`, `parking`...)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir el módulo con la ventana a 1366x900.
- **Observado:** El panel de la derecha (Añadir, Buscar y la lista) queda encima del formulario y tapa la parte derecha de los campos y de las filas.
- **Esperado:** El formulario se ve entero y el panel queda a su lado, o se pliega.
- **Evidencia:** [05-music.png](../img/ui/pbx-m-z/05-music.png), `19-ringgroups.png` Regresión (2026-12-04): [qa2-pba-003-trunks-390.png](../img/ui/pbx-a-l/fallas/qa2-pba-003-trunks-390.png), [qa2-pba-003-logfiles-settings-390.png](../img/ui/pbx-a-l/fallas/qa2-pba-003-logfiles-settings-390.png), [qa2-pba-003-advancedsettings-390.png](../img/ui/pbx-a-l/fallas/qa2-pba-003-advancedsettings-390.png)
- **Causa:** `nav.rnav` va pegado a la derecha sobre un contenido que ocupa todo el ancho; el tema no reserva margen.
- **Reparación:** Reservar margen derecho en el contenido mientras la lista está visible, o plegarla por debajo de 1500 px.
- **Estado:** Reparada (REGRESIÓN-4 de la segunda ronda de QA del 2026-12-04): misma reparación que PBA-003; a 390 px el panel lateral ya no se abre sobre el formulario ni desborda el marco. **En `main`**: [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35), [tlaniaPBX #44](https://github.com/tlaniapbx/tlaniaPBX/pull/44), [tlaniaPBX #50](https://github.com/tlaniapbx/tlaniaPBX/pull/50). **Antes:** Reparada en la rama `fix/pbx-admin-layout` de `tlaniaPBX` (commit `827944c4`, PR #31), con la prueba `tests/rnav_layout_test.php`: el contenido reserva el ancho del panel y el panel se sigue plegando. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #31](https://github.com/tlaniapbx/tlaniaPBX/pull/31).

#### PBZ-002 · alta · En `main`

- **Página:** Todas las páginas del marco de la PBX
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir cualquier página y mirar las peticiones de red.
- **Observado:** La página pide Font Awesome a `maxcdn.bootstrapcdn.com` y la fuente Noto Sans a `fonts.googleapis.com`.
- **Esperado:** Ninguna petición a internet: una central puede no tener salida y no debe avisar a terceros.
- **Evidencia:** Peticiones de red de la prueba de borrado (no hay imagen).
- **Causa:** `framework/amp_conf/htdocs/admin/views/header.php:43` y `:54-56`.
- **Reparación:** Incluir Font Awesome 4.7 y Noto Sans en `assets/` con su licencia y apuntar el encabezado a esos archivos; el test `no_external_endpoints_test.sh` ya existe.
- **Estado:** Reparada en la rama `fix/pbx-admin-layout` de `tlaniaPBX` (commit `c97ca7a4`, PR #31), con las pruebas `tests/admin_header_local_assets_test.php` y `tests/no_external_endpoints_test.sh`: ninguna petición a Internet; Font Awesome se carga de los archivos locales y se quitó Noto Sans, porque el tema usa sus propias fuentes locales. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. Decisión del responsable del proyecto (2026-12-04): «fuentes del thema»; se conservan las fuentes locales del tema y no se incluye Noto Sans. **En `main`**: [tlaniaPBX #31](https://github.com/tlaniapbx/tlaniaPBX/pull/31).

#### PBZ-003 · baja · En `main`

- **Página:** `display=modules`
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir Administración de módulos.
- **Observado:** «Online module updates are disabled: modules are updated with apt.» aparece en inglés en una interfaz en español.
- **Esperado:** Mensaje en español.
- **Evidencia:** [04-modules.png](../img/ui/pbx-m-z/04-modules.png)
- **Causa:** `framework/amp_conf/htdocs/admin/page.modules.php:1235`: la cadena no tiene traducción al español en `i18n`; `framework/tests/module_repo_offline_test.php:117` fija la cadena en inglés.
- **Reparación:** Añadir la traducción en el catálogo español y dejar que el test compare la cadena original.
- **Estado:** Reparada en la rama `fix/pbx-trunk-list-and-texts` de `tlaniaPBX` (commit `a8c0e426`, PR #30, apilada sobre `fix/pbx-trunk-form-secret`, PR #29), con la prueba `tests/pbx_es_texts_test.php`: el aviso de los módulos actualizados con apt sale en español. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #30](https://github.com/tlaniapbx/tlaniaPBX/pull/30), [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-004 · baja · Abierta

- **Página:** `display=restart`, `sipsettings`, `weakpasswords`
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir la página y mirar durante unos segundos.
- **Observado:** Una capa gris con la mascota cubre la página varios segundos antes de mostrar el contenido (en `weakpasswords` el análisis ocurre al cargar).
- **Esperado:** El contenido aparece enseguida, o se avisa de que se está trabajando.
- **Evidencia:** Capturas hechas con espera: `18-restart.png`, `22-sipsettings.png`, `32-weakpasswords.png`.
- **Causa:** La capa de carga del tema se mantiene hasta que acaba la carga de la página, incluidas peticiones lentas.
- **Reparación:** Quitar la capa en cuanto el marco carga, y mover el análisis de contraseñas a una llamada aparte.
- **Estado:** Abierta, sin causa confirmada (revisada el 2026-12-04): `weakpasswords` espera la respuesta del servidor; falta medir `restart` y `sipsettings`.

#### PBZ-005 · media · En `main`

- **Página:** `display=recordings`, pestaña Subir grabación
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Elegir la pestaña Subir grabación. 2. Elegir un archivo WAV. 3. Buscar el campo del nombre.
- **Observado:** El campo del nombre de la grabación no es visible en esa pestaña, así que la subida no se pudo completar en la prueba automática.
- **Esperado:** Un campo de nombre a la vista junto al archivo.
- **Evidencia:** Sin imagen: no se pudo reproducir con certeza.
- **Causa:** Sin determinar: el campo `rname` está en otra pestaña.
- **Reparación:** Comprobar a mano si un usuario puede subir un archivo; si no, mostrar el campo en la pestaña de subida.
- **Estado:** Reparada en la rama `fix/pbx-admin-layout` de `tlaniaPBX` (commits `f858b929` y `ebb91e3a`, PR #31), con la prueba `tests/recordings_upload_name_test.php`. Causa: la subida va en dos pasos y el nombre que se tomaba del archivo se borraba en el segundo; ahora se conserva y se escapa, y el aviso de subida también se escapa. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #31](https://github.com/tlaniapbx/tlaniaPBX/pull/31).

#### PBZ-006 · baja · En `main`

- **Página:** `display=managersettings` y otras
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir y leer los textos de ayuda.
- **Observado:** Erratas en la ayuda: «via http/https», «on el Epoch».
- **Esperado:** Texto correcto en español.
- **Evidencia:** [01-managersettings.png](../img/ui/pbx-m-z/01-managersettings.png)
- **Causa:** Catálogos de traducción heredados.
- **Reparación:** Corregir las cadenas en el catálogo español.
- **Estado:** Reparada en la rama `fix/pbx-trunk-list-and-texts` de `tlaniaPBX` (commit `a8c0e426`, PR #30, apilada sobre `fix/pbx-trunk-form-secret`, PR #29), con la prueba `tests/pbx_es_texts_test.php`: erratas corregidas en el catálogo español. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #30](https://github.com/tlaniapbx/tlaniaPBX/pull/30), [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-007 · baja · En `main`

- **Página:** `display=trunks&tech=PJSIP`
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Rellenar solo el nombre de la troncal. 2. Enviar.
- **Observado:** «Nombre de línea troncal no válido» sin decir qué campo falta: hay dos campos de nombre y el que falla es el nombre interno.
- **Esperado:** Un aviso que nombre el campo, o que el nombre interno se rellene solo con el de la troncal.
- **Evidencia:** [27-trunks.png](../img/ui/pbx-m-z/27-trunks.png)
- **Causa:** `core/page.trunks.php:2027` y `:2040`: `warnInvalid(theForm.channelid, msgInvalidTrunkName)` también para PJSIP.
- **Reparación:** Copiar el nombre al campo interno o mejorar el mensaje.
- **Estado:** Reparada en la rama `fix/pbx-trunk-list-and-texts` de `tlaniaPBX` (commit `904b8831`, PR #30, apilada sobre `fix/pbx-trunk-form-secret`, PR #29), con la prueba `tests/trunk_pjsip_name_and_list_test.php`: el aviso nombra el campo del nombre interno. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #30](https://github.com/tlaniapbx/tlaniaPBX/pull/30), [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-008 · media · En `main`

- **Página:** `display=music&extdisplay=<categoría>`
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir PBX › Configuración PBX › Configuración › Música en espera. 2. Elegir una categoría. 3. Mirar el selector «Enviar archivo WAV o MP3».
- **Observado:** El botón «Escoja un archivo...» sale con fondo casi blanco y el texto crema del tema: no se lee, y no se entiende cómo elegir el audio.
- **Esperado:** Botón con el fondo y el texto del tema.
- **Evidencia:** `docs/capacitacion/img/pasos/moh-02-archivo.png` (con la corrección)
- **Causa:** El tema `tania3` no pinta el `.file-cta` de Bulma, que conserva su fondo `#f5f5f5`.
- **Reparación:** Pintar `.file-cta` y `.file-name` con los colores del tema en `tania-pbx.css`.
- **Estado:** corregida en rama `fix/ui-pbx-file-input` de tlania-framework (44996db), con prueba en `tests/theme_file_input_test.sh`. Verificado en la central. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-framework #20](https://github.com/tlaniapbx/tlania-framework/pull/20).

#### PBZ-009 · media · En `main`

- **Página:** `display=trunks` (troncal PJSIP)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir una troncal PJSIP. 2. Mirar el campo «Contraseña».
- **Observado:** La contraseña de la troncal se ve en claro mientras se escribe y al abrir el formulario.
- **Esperado:** Un campo de contraseña, que oculte el valor.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** `core/page.trunks.php:1177`: `<input type="text" … name="pjsip_secret">`.
- **Reparación:** Usar `type="password"` (con opción de mostrarla, si se quiere).
- **Estado:** Reparada en la rama `fix/pbx-trunk-form-secret` de `tlaniaPBX` (commits `8ddbc344` y `a2198034`, PR #29), con las pruebas nuevas `tests/trunk_form_secret_test.php` y `tests/trunk_route_es_catalog_test.php`. Verificada en la segunda central de laboratorio (VM 110): el campo es `type=password` y conserva su valor. **En `main`**: [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-010 · baja · En `main`

- **Página:** `display=trunks`
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Guardar una troncal sin CallerID saliente.
- **Observado:** La confirmación termina en «…Desea continuar?», sin el signo de apertura.
- **Esperado:** «¿Desea continuar?».
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** `framework/amp_conf/htdocs/admin/i18n/es_ES/LC_MESSAGES/amp.po:2117` (`msgstr` de «Do you still want to continue?»).
- **Reparación:** Agregar «¿» en la traducción.
- **Estado:** Reparada en la rama `fix/pbx-trunk-form-secret` de `tlaniaPBX` (commits `8ddbc344` y `a2198034`, PR #29), con las pruebas nuevas `tests/trunk_form_secret_test.php` y `tests/trunk_route_es_catalog_test.php`. Verificada en la segunda central de laboratorio (VM 110): «¿Desea continuar?». **En `main`**: [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-011 · baja · En `main`

- **Página:** `display=trunks` (lista lateral)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una troncal de nombre largo, por ejemplo «Pasarela Grandstream». 2. Mirar la lista de troncales a la derecha.
- **Observado:** La lista corta el nombre: «Pasarela Grands (pjsip)».
- **Esperado:** El nombre completo, o cortado con «…» y el nombre entero al pasar el puntero.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** Sin investigar: la lista lateral de troncales recorta el nombre.
- **Reparación:** Mostrar el nombre completo o recortarlo con «…» y un `title`.
- **Estado:** Reparada en la rama `fix/pbx-trunk-list-and-texts` de `tlaniaPBX` (commit `904b8831`, PR #30, apilada sobre `fix/pbx-trunk-form-secret`, PR #29), con la prueba `tests/trunk_pjsip_name_and_list_test.php`: la lista muestra el nombre completo de la troncal. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlaniaPBX #30](https://github.com/tlaniapbx/tlaniaPBX/pull/30), [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-012 · baja · En `main`

- **Página:** `display=routing` (ruta saliente)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir o crear una ruta saliente. 2. Buscar la opción de grabación.
- **Observado:** Dice «Grabación de LLamadas», con dos mayúsculas.
- **Esperado:** «Grabación de llamadas».
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** `callrecording/i18n/es_ES/LC_MESSAGES/callrecording.po:111`.
- **Reparación:** Corregir la traducción.
- **Estado:** Reparada en la rama `fix/pbx-trunk-form-secret` de `tlaniaPBX` (commits `8ddbc344` y `a2198034`, PR #29), con las pruebas nuevas `tests/trunk_form_secret_test.php` y `tests/trunk_route_es_catalog_test.php`. Verificada en la segunda central de laboratorio (VM 110): «Grabación de llamadas». **En `main`**: [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-013 · baja · En `main`

- **Página:** `display=trunks` (troncal PJSIP)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Desactivar la autenticación de una troncal PJSIP. 2. Mirar el campo de usuario.
- **Observado:** El texto de ayuda del campo usa la cadena de origen 'Authetication disabled', mal escrita, que no encuentra traducción.
- **Esperado:** «Autenticación desactivada».
- **Evidencia:** Código fuente, 2026-12-04; sin imagen.
- **Causa:** `core/page.trunks.php:1834`: `__('Authetication disabled')`.
- **Reparación:** Corregir la cadena de origen a 'Authentication disabled' y agregar su traducción.
- **Estado:** Reparada en la rama `fix/pbx-trunk-form-secret` de `tlaniaPBX` (commits `8ddbc344` y `a2198034`, PR #29), con las pruebas nuevas `tests/trunk_form_secret_test.php` y `tests/trunk_route_es_catalog_test.php`. Verificada en la segunda central de laboratorio (VM 110): la cadena de origen es «Authentication disabled» y sigue traducida como «Autenticación desactivada». **En `main`**: [tlaniaPBX #29](https://github.com/tlaniapbx/tlaniaPBX/pull/29).

#### PBZ-014 · media · En `main`

- **Página:** CID Superfecta (`display=superfecta`) (QA-001)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX. 2. Abrir CID Superfecta y pulsar Añadir.
- **Observado:** Toda la interfaz del módulo está en inglés: «General Settings», «Scheme Name», «Lookup Timeout», «Sources», «Enable SPAM Interception?», «Disabled/Enabled» y los nombres de las fuentes con «?».
- **Esperado:** Textos en español.
- **Evidencia:** [qa-001-superfecta-ingles.png](../img/ui/pbx-m-z/fallas/qa-001-superfecta-ingles.png). Después: [qa-001-superfecta-despues.png](../img/ui/pbx-m-z/fallas/qa-001-superfecta-despues.png) Regresión (2026-12-04): [qa2-pbz-014-superfecta-oscuro.png](../img/ui/pbx-m-z/fallas/qa2-pbz-014-superfecta-oscuro.png)
- **Causa:** El módulo `superfecta` no tiene catálogo `es_ES` completo.
- **Reparación:** Traducir las cadenas del módulo al catálogo `es_ES`.
- **Estado:** Reparada (REGRESIÓN-5 de la segunda ronda de QA del 2026-12-04): los nombres de las fuentes de CID Superfecta pasan por `__()` y `superfecta.po` trae el español de los nombres descriptivos («Enviar a …»); los nombres de producto o de servicio (Can411, Telco Data…) no se traducen. Prueba `tests/pbx_qa2_i18n_test.php`. **En `main`**: [tlaniaPBX #43](https://github.com/tlaniapbx/tlaniaPBX/pull/43). **Antes:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commits `ba50488a` y `a9fb1b17`): las plantillas usan `__()` y `_dgettext()` de la PBX en lugar del gettext de PHP, y `superfecta.po` trae el español de las descripciones de las fuentes. Prueba: `tests/pbx_qa_ui_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBZ-015 · media · En `main`

- **Página:** Líneas troncales (`display=trunks`), tema claro (QA-004)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir PBX › Configuración PBX › Líneas troncales.
- **Observado:** Los botones «Añadir línea troncal PJSIP/DAHDI/IAX2/ENUM/DUNDi/personalizada» tienen contraste 1.3:1 (cian muy pálido sobre crema).
- **Esperado:** Botones legibles en el tema claro.
- **Evidencia:** [qa-004-troncales-claro-botones.png](../img/ui/pbx-m-z/fallas/qa-004-troncales-claro-botones.png). Después: [qa-004-troncales-claro-despues.png](../img/ui/pbx-m-z/fallas/qa-004-troncales-claro-despues.png)
- **Causa:** Estilo de los botones en `tania-pbx.css` (o en el tema del marco) sin variante para el tema claro.
- **Reparación:** Definir el color del texto de esos botones con tokens del tema claro.
- **Estado:** Reparada en la rama `fix/pbx-light-button-contrast` de `tlania-framework` (commit `99d225f7`): los botones claros de las páginas PBX usan `--tl-link` (5.35:1 en el tema claro; el oscuro no cambia). Prueba: `tests/theme_light_button_contrast_test.sh`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-framework #29](https://github.com/tlaniapbx/tlania-framework/pull/29).

#### PBZ-016 · baja · En `main`

- **Página:** Todas las páginas del marco PBX (`/admin/...` dentro de `menu=pbxadmin`) (QA-010)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir cualquier página de PBX › Configuración PBX. 2. Medir el ancho del documento del marco.
- **Observado:** El pie (`#footer`, `#footer_content`) mide 1175 px en un marco de 1165 px: aparece un desplazamiento horizontal de 10 px en cada página del marco.
- **Esperado:** Sin desplazamiento horizontal.
- **Evidencia:** Medido en `display=trunks` en la VM 110: `innerWidth=1165`, `scrollWidth=1175`; sin imagen.
- **Causa:** El pie del marco de `/admin/views` no limita su ancho al del marco.
- **Reparación:** Limitar el ancho del pie (`max-width: 100%` y `box-sizing: border-box`).
- **Estado:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`): `#footer { left: 0 }` en `mainstyle.css`. Prueba: `tests/pbx_qa_ui_test.php`. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBZ-017 · baja · En `main`

- **Página:** Pie de todas las páginas del marco PBX (QA-014)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir cualquier página de PBX › Configuración PBX. 2. Bajar al pie.
- **Observado:** Aparece «Source code (tlaniaPBX 2.12.0.50+lab1)» en inglés junto a «Código fuente», y el pie dice «TlaniaPBX 2.12.0.3 está licenciado bajo la GPL», con otra versión que el enlace (2.12.0.50).
- **Esperado:** Pie en español y una sola versión.
- **Evidencia:** Rastreo de QA de la VM 110 (2026-12-04); sin imagen (el pie queda fuera de la parte visible).
- **Causa:** `footer.php` tiene cadenas sin traducir y una versión escrita a mano.
- **Reparación:** Traducir el pie y tomar la versión de un solo origen.
- **Estado:** Reparada en la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `ba50488a`): el pie dice solo «Código fuente» y muestra una sola versión, la del paquete. Prueba: `tests/pbx_qa_ui_test.php` y `framework/tests/agpl_source_offer_test.php`. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBZ-018 · baja · En `main`

- **Página:** PHP Info (`display=phpinfo`), tema oscuro (QA-020)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración PBX › PHP Info.
- **Observado:** Los encabezados de las tablas («Directive», «Local Value», «Master Value», «PHP Version») tienen contraste 1.7:1–2.3:1. Además la página (toda en inglés, con rutas y variables del servidor) está accesible como entrada del menú.
- **Esperado:** Encabezados legibles; valorar si la página debe estar expuesta.
- **Evidencia:** [qa-020-phpinfo-oscuro.png](../img/ui/pbx-m-z/fallas/qa-020-phpinfo-oscuro.png)
- **Causa:** `phpinfo()` imprime su propia hoja de estilos, que no sigue el tema.
- **Reparación:** Estilar los encabezados con el tema y decidir si se deja `phpinfo` en el menú (revela rutas y variables del servidor).
- **Estado:** Reparada por decisión del responsable del proyecto (2026-12-04): «Quitarla del menú (Recomendado)». En la rama `fix/pbx-qa-ui` de `tlaniaPBX` (commit `5299298c`) el módulo `phpinfo` ya no declara elemento de menú y `display=phpinfo` responde «noaccess»; la versión del módulo sube a 2.12.0.1 para que se reinstale al actualizar. Prueba: `tests/pbx_qa_ui_test.php`. El manual y la guía ya no describen la página. **En `main`**: [tlaniaPBX #37](https://github.com/tlaniapbx/tlaniaPBX/pull/37).

#### PBZ-019 · baja · En `main`

- **Página:** Trunk Balance (`display=trunkbalance`) y Módulos (`display=modules`) (QA ronda 2, NUEVA-4)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Conectividad › Trunk Balance. 2. Abrir PBX › Administración › Módulos. Tema oscuro, 1366 px.
- **Observado:** Trunk Balance: «Trunk Balance module version 1.1.6 is maintained by the developer community at the PBX Open Source Software Alliance». Módulos: nombres «DUNDi Lookup Registry» y «TlaniaPBX Localization Updates» en inglés.
- **Esperado:** Textos en español.
- **Evidencia:** [qa2-pbz-019-trunkbalance.png](../img/ui/pbx-m-z/fallas/qa2-pbz-019-trunkbalance.png), [qa2-pbz-019-modulos.png](../img/ui/pbx-m-z/fallas/qa2-pbz-019-modulos.png)
- **Causa:** `tlaniaPBX/trunkbalance/` y el campo `name` del `module.xml` de los módulos.
- **Reparación:** Traducir el aviso de Trunk Balance y los nombres de los módulos.
- **Estado:** Reparada (QA ronda 2, NUEVA-4): el pie de Trunk Balance pasa por `__()` y «TlaniaPBX Localization Updates» se traduce con `amp.po`. Prueba `tests/pbx_qa2_i18n_test.php`. **En `main`**: [tlaniaPBX #43](https://github.com/tlaniapbx/tlaniaPBX/pull/43).

#### PBZ-020 · baja · En `main`

- **Página:** Administración TTS, Añadir (`display=ttsadmin`), tema claro (QA ronda 2, NUEVA-9)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir PBX › Administración TTS › Añadir.
- **Observado:** El editor de la plantilla (CodeMirror) sigue con fondo oscuro y los números de línea y las llaves casi no se distinguen del fondo (1.05:1 a 2.5:1; `"language"` marrón sobre azul oscuro).
- **Esperado:** Editor con el tema claro, o colores legibles sobre el fondo oscuro.
- **Evidencia:** [qa2-pbz-020-ttsadmin-claro.png](../img/ui/pbx-m-z/fallas/qa2-pbz-020-ttsadmin-claro.png)
- **Causa:** `tlaniaPBX/ttsadmin/` y `tania-pbx.css` (CodeMirror).
- **Reparación:** Estilar CodeMirror con los tokens del tema claro.
- **Estado:** Reparada (QA ronda 2, NUEVA-9): el editor CodeMirror usa `--tl-surface` en lugar de `--tl-obsidian`, que no se redefine en el tema claro. Prueba `tests/theme_qa2_dialog_hero_mobile_test.php`. **En `main`**: [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35).

#### PBZ-021 · baja · En `main`

- **Página:** Imprimir extensiones (`display=printextensions`): «Default Lot» (QA ronda 3, 2026-12-05, TXT-001)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Herramientas › Imprimir extensiones. 2. Mirar las filas de estacionamiento.
- **Observado:** Las filas dicen «ParkCall Default Lot» y «PickupSlot Default Lot» (con el número de cada ranura, de 71 a 78) en inglés.
- **Esperado:** «Lote por omisión» u otro texto en español.
- **Evidencia:** [qa3-pbz-021-printextensions.png](../img/ui/pbx-m-z/fallas/qa3-pbz-021-printextensions.png).
- **Causa:** `tlaniaPBX/core/functions.inc.php:8593`: el nombre del lote por omisión se compara y se guarda como literal `'Default Lot'`; solo el elemento de lista se traduce con `__()`.
- **Reparación:** Mostrar el nombre mediante `__()` al imprimir, sin cambiar el valor guardado.
- **Estado:** Reparada (QA ronda 3): `parking_lot_label()` (`parking/functions.inc/registries.php`) traduce el nombre al mostrarlo sin cambiar el valor guardado; Imprimir extensiones dice «Lote predeterminado». La página de Estacionamiento sigue mostrando el nombre guardado «Default Lot» (fuera del alcance de esta falla, que se registró solo para Imprimir extensiones). Prueba `tests/pbx_qa3_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlaniaPBX #52](https://github.com/tlaniapbx/tlaniaPBX/pull/52).

#### PBZ-022 · baja · En `main`

- **Página:** Configuración de PHPAGI (`display=phpagiconf`) y Troncal PJSIP (`display=trunks&tech=PJSIP`): «Nombre del server?», «Dominio From?» y «Usuario From?» (QA ronda 3, 2026-12-05, TXT-002)
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración › Configuración PHPAGI. 2. Abrir una troncal PJSIP y mirar los campos de dominio y usuario *From*.
- **Observado:** Las etiquetas mezclan inglés y llevan un signo de interrogación de cierre sin el de apertura: «Nombre del server?», «Dominio From?» y «Usuario From?».
- **Esperado:** «¿Nombre del servidor?», «¿Dominio de origen (From)?» y «¿Usuario de origen (From)?», o sin signos de interrogación.
- **Evidencia:** [qa3-pbz-022-phpagiconf.png](../img/ui/pbx-m-z/fallas/qa3-pbz-022-phpagiconf.png).
- **Causa:** Catálogos es_ES de `phpagiconf` y de las troncales (`tlaniaPBX/framework/amp_conf/htdocs/admin/i18n/es_ES/LC_MESSAGES/amp.po`): las cadenas mezclaban inglés y llevaban un signo de interrogación sin el de apertura.
- **Reparación:** Corregir las cadenas es_ES con signos ¿? completos y sin mezcla de idiomas.
- **Estado:** Reparada (QA ronda 3): el catálogo dice «Nombre del servidor», «Dominio de origen» y «Usuario de origen». Prueba `tests/pbx_qa3_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlaniaPBX #52](https://github.com/tlaniapbx/tlaniaPBX/pull/52).

#### PBZ-023 · baja · En `main`

- **Página:** Música en espera (`display=music`), panel derecho: enlace «Añadir categoría de música en dire…» cortado (NEW-08) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Música en espera. 2. Mirar el panel derecho a 1366 px.
- **Observado:** El enlace «Añadir categoría de música en directo» sale cortado.
- **Esperado:** El texto largo pasa a la línea siguiente.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `mainstyle.css`: `.rnav li` tenía `white-space: nowrap` dentro de un panel de 275 px.
- **Reparación:** Permitir el salto de línea en los textos del panel.
- **Estado:** Reparada (validación beta.1, NEW-08): `.rnav li` usa `white-space: normal` y `overflow-wrap: anywhere`; afecta a todos los paneles laterales de `/admin`. Prueba `tests/rnav_long_labels_test.php`. Falta comprobarlo en la VM con los tres temas. **En `main`**: [tlaniaPBX #60](https://github.com/tlaniapbx/tlaniaPBX/pull/60).

#### PBZ-024 · alta · En `main`

- **Página:** Troncales PJSIP con registro «Receive» y «Match (Permit)» sin servidor: no se genera `identify` (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Crear una troncal PJSIP con «Registration: Receive» y «Match (Permit)» con la IP de la pasarela. 2. Aplicar. 3. Ejecutar `asterisk -rx "pjsip show identifies"`.
- **Observado:** La coincidencia se guarda, pero `pjsip show identifies` responde «No objects found»: las llamadas que llegan de la pasarela no se asocian al endpoint de la troncal.
- **Esperado:** Una sección `type=identify` con `endpoint=<troncal>` y `match=<IP>`.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05). Se halló al configurar la troncal de la prueba de llamada real.
- **Causa:** Con «Receive» la página deshabilita el campo del servidor y no se guarda; `core_conf::generate_pjsip_additional()` (`core/functions.inc.php`) solo recorría las troncales con `server`.
- **Reparación:** Recorrer también las troncales que solo tienen `match`.
- **Estado:** Reparada (validación beta.1): el bloque de identify recorre las troncales con servidor (salida idéntica) y después las que solo tienen `match`; una coincidencia vacía sigue sin generar sección. Prueba `framework/tests/pjsip_trunk_port_test.php`; probada en la VM. **En `main`**: [tlaniaPBX #56](https://github.com/tlaniapbx/tlaniaPBX/pull/56).

#### PBZ-025 · media · En `main`

- **Página:** Troncal SIP hacia la pasarela: el manual (12) y la guía (08/13) no coinciden (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Comparar `docs/manual/12-troncales.md` con `docs/capacitacion/08-llamadas-salientes/13-troncal-sip-pasarela-en-la-red.md`.
- **Observado:** El manual exige «Match (Permit)» con la IP de la pasarela para las entrantes, crea una segunda troncal `gw-salida` para las salientes y pide un respaldo de las páginas de la pasarela antes de cambiarla; la guía no menciona ninguno de los tres puntos.
- **Esperado:** Las dos páginas piden los mismos pasos.
- **Evidencia:** Sin imagen (texto de las páginas); comparación hecha al configurar la troncal de la prueba.
- **Causa:** La guía se escribió antes de la prueba con la pasarela real.
- **Reparación:** Alinear la guía con el manual (o al revés) y marcar el orden de los pasos.
- **Estado:** Reparada en rama `docs/fix-sis020-pbz025` de `tlania-docs`: la guía pide el respaldo de las páginas de la pasarela (parte A) y «Coincidencia (permitir)» con la IP de la pasarela (parte B, paso 3 nuevo, con «CAPTURA PENDIENTE»). El manual y la guía usan una sola troncal, `trunk2`, también para salir, como en la llamada real de validación (ruta `Por_pasarela` → `PJSIP/trunk2`, 2026-12-05); la segunda troncal `gw-salida` queda en el manual solo como alternativa cuando la pasarela no está registrada. En el recorrido del manual (2026-12-05) se señaló de nuevo la troncal `gw-salida` porque se leyó el texto anterior a esa solicitud; el texto de `main` ya coincide con la llamada real por `trunk2`. **En `main`**: [tlania-docs #15](https://github.com/tlaniapbx/tlania-docs/pull/15).

#### PBZ-026 · baja · No reproducible

- **Página:** Pinsets y Ring Groups: «?» doble en «¿Registrar en el CDR?:?» (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Pinsets y PBX › Ring Groups. 2. Leer la etiqueta «¿Registrar en el CDR?».
- **Observado:** Después de la etiqueta sale «?:?» (el signo se repite).
- **Esperado:** Un solo «?».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** Por confirmar: puede ser el icono de ayuda de la etiqueta leído como texto (véase PBA-029) o el texto de la etiqueta con «?» propio más el de la plantilla.
- **Reparación:** Quitar el signo repetido si viene del catálogo.
- **Estado:** No reproducible (lote 1 de PR en la VM 110, 2026-12-05): la etiqueta es «¿Registrar en el CDR?:» con un solo «?»; el segundo «?» es el icono de ayuda de la etiqueta, no texto (como en PBA-029). Sin cambio en el código.

#### PBZ-027 · alta · En `main`

- **Página:** Grabaciones (`display=recordings`): `$_SERVER['PHP_SELF']` sin escapar en el `action` de los formularios (XSS reflejado, anterior a beta.1) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Entrar como administrador. 2. Abrir `/admin/config.php/"><script>…` seguido de `?display=recordings` y abrir la pestaña de subir una grabación.
- **Observado:** `recordings/page.recordings.php:360` escribe `action="<?php echo $_SERVER['PHP_SELF'] ?>"` sin escapar; `PHP_SELF` incluye la ruta adicional de la dirección, así que un enlace preparado puede cerrar el atributo e inyectar código. Igual en las líneas 406, 522, 649 y 947 del mismo archivo.
- **Esperado:** El `action` escapa el valor con `htmlspecialchars()` (o usa una ruta fija).
- **Evidencia:** Sin imagen (revisión del código en `origin/main` de `tlaniaPBX`, 2026-12-05).
- **Causa:** `recordings/page.recordings.php:360` (y las líneas 406, 522, 649 y 947) usan `$_SERVER['PHP_SELF']` directamente.
- **Reparación:** Escapar `PHP_SELF` con `htmlspecialchars(..., ENT_QUOTES)` en cada uso y añadir una prueba.
- **Estado:** Reparada (validación beta.1): `recordings/page.recordings.php` y `popup.php` escapan `PHP_SELF` en los `action` y en los enlaces de reproducción; prueba `framework/tests/recordings_php_self_xss_safety_test.php`. Seguimientos con el mismo patrón: `PHP_SELF`, `QUERY_STRING` y `REQUEST_URI` escapados en los formularios, enlaces y scripts de 13 módulos más ([tlaniaPBX #63](https://github.com/tlaniapbx/tlaniaPBX/pull/63), prueba `framework/tests/modules_php_self_xss_safety_test.php`) y en las vistas compartidas del marco, la redirección y los avisos del panel ([tlaniaPBX #65](https://github.com/tlaniapbx/tlaniaPBX/pull/65), prueba `framework/tests/framework_php_self_xss_safety_test.php`). Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05): 0 de 20 cargas hostiles reflejadas y 0 diálogos en el navegador. **En `main`**: [tlaniaPBX #61](https://github.com/tlaniapbx/tlaniaPBX/pull/61), [tlaniaPBX #63](https://github.com/tlaniapbx/tlaniaPBX/pull/63) y [tlaniaPBX #65](https://github.com/tlaniapbx/tlaniaPBX/pull/65).

#### PBZ-028 · baja · En `main`

- **Página:** Líneas troncales (`display=trunks`, troncal PJSIP): errata «Frecunecia Qualify» (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Conectividad › Líneas troncales. 2. Añadir una troncal PJSIP. 3. Leer la sección Configuración PJSIP Avanzada.
- **Observado:** La etiqueta dice «Frecunecia Qualify».
- **Esperado:** «Frecuencia Qualify».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** Errata en la traducción de `amp.po` (`es_ES`; la misma en `pt_BR` y en `sipsettings` `pt_BR`).
- **Reparación:** Corregir la cadena en los catálogos y fijarla con una prueba.
- **Estado:** Reparada (validación beta.1): catálogos corregidos; pruebas `tests/es_strings_qa_beta1_test.php` y `tests/strings_typos_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05): «Frecuencia Qualify» presente y «Frecunecia» ausente. **En `main`**: [tlaniaPBX #64](https://github.com/tlaniapbx/tlaniaPBX/pull/64).

#### PBZ-029 · baja · Reparada en rama

- **Página:** Manual 06 (módulos m-z): textos y fallas ya reparadas
- **Repositorio:** tlania-docs
- **Pasos:** 1. Comparar el manual 06 con Administración de módulos, Rutas de Emergencia, Redes Locales, Grabaciones del sistema, Superfecta CID y Troncales.
- **Observado:** El manual cita «Actualización automática», el texto de ayuda en inglés de Rutas de Emergencia y de Superfecta CID («Scheme Name», «Lookup Timeout», «Superfecta Processor», «Multifecta Timeout», «CID Prefix URL»), «x.x.x.x.255.255.0» como formato de Redes Locales y «Origen de la grabación»; da por abiertas PBZ-002, PBZ-003, PBZ-005 y PBZ-007; dice «CID Superfecta»; y no dice que Motif no se instala por omisión.
- **Esperado:** El manual cita lo que sale en la pantalla y describe las fallas reparadas como reparadas.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Textos del manual anteriores a los cambios del producto.
- **Reparación:** Usar los textos de la pantalla («Nombre del esquema», «Tiempo máximo de búsqueda», etc.), «Superfecta CID», y actualizar los pasos de las fallas reparadas.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 06 y la guía (`07-llamadas-entrantes/18-cid-superfecta.md`) dicen «Superfecta CID»; el manual describe PBZ-002, PBZ-003, PBZ-005 y PBZ-007 como reparadas y aclara que Motif no se instala por omisión.

#### PBZ-030 · baja · Abierta

- **Página:** Servidor PHPAGI y PIN Sets (`phpagiconf`, `pinsets`): erratas en la ayuda
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir PBX › Configuración › PHPAGI y leer la ayuda de «Nombre del servidor». 2. Abrir PIN Sets y leer la ayuda de «¿Registrar en el CDR?».
- **Observado:** La ayuda de PHPAGI dice «Nombre de este server.» y la de PIN Sets «registrarel PIN» (sin espacio).
- **Esperado:** «Nombre de este servidor.» y «registrar el PIN».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** `phpagiconf/i18n/es_ES/LC_MESSAGES/phpagiconf.po:92` y `pinsets/i18n/es_ES/LC_MESSAGES/pinsets.po:124`.
- **Reparación:** Corregir las dos cadenas.
- **Estado:** Abierta; repositorio: `tlaniaPBX`. El manual 06 conserva el texto correcto.

#### PBZ-031 · baja · En `main`

- **Página:** Detección de contraseñas débiles (`weakpasswords`): texto de la fila
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Poner `aaaa11bb` como secret de una extensión. 2. Abrir Configuración PBX › Detección de contraseñas débiles.
- **Observado:** La fila dice «La contraseña tiene digitos consecutivosa»: sin tilde y con la letra pegada.
- **Esperado:** «dígitos consecutivos: a».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía de capacitación).
- **Causa:** `weakpasswords/functions.inc.php:82-83` y su catálogo `weakpasswords.po`.
- **Reparación:** Corregir la cadena del catálogo. Prueba: 5 casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): la fila dice «La contraseña tiene dígitos consecutivos». Verificada en la VM 110 (lote 6 de PR, 2026-12-05) con una extensión de contraseña `kkkk7391`. **En `main`**: [tlaniaPBX #78](https://github.com/tlaniapbx/tlaniaPBX/pull/78) (fusión `8cab6a5d`).

#### PBZ-032 · baja · En `main`

- **Página:** `/admin/config.php` (marco), parámetro `extdisplay` como arreglo
- **Repositorio:** tlaniaPBX
- **Pasos:** 1. Abrir `/admin/config.php?display=extensions&extdisplay[]=3`.
- **Observado:** La página responde 500: `urldecode()` recibe un arreglo y lanza `TypeError`. No borra nada.
- **Esperado:** La petición se atiende sin error (el parámetro inválido se ignora).
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; lote 7 de PR, comprobado por petición directa; entrada de `tlania-php/error.log`).
- **Causa:** `admin/config.php:39` pasa `$_REQUEST['extdisplay']` a `urldecode()` sin comprobar que sea una cadena.
- **Reparación:** Aceptar solo cadenas en ese parámetro.
- **Estado:** Reparada (validación beta.1): con `extdisplay[]=3` la página responde 200 y muestra la lista o el formulario «Añadir»; con una cadena abre el objeto como antes. Verificada en la VM 110 (lote 8 de PR, 2026-12-05). **En `main`**: [tlaniaPBX #85](https://github.com/tlaniapbx/tlaniaPBX/pull/85) (fusión `2bf8f5c3`).

#### PBZ-033 · baja · Reparada en rama

- **Página:** Guía 07-llamadas-entrantes/06: Música en espera (`music`) (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir PBX › Configuración PBX › Música en espera. 2. Escribir un nombre y pulsar «Enviar». 3. Después pulsar «Eliminar» en una categoría.
- **Observado:** «Enviar» crea la categoría y la agrega a la lista, pero la pantalla sigue en «Añadir categoría…» y no abre su página (la guía decía que sí). «Eliminar» pide antes «¿Está seguro?», que la guía no mencionaba.
- **Esperado:** La guía describe lo que pasa.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; cierre del recorrido).
- **Causa:** Texto de la guía.
- **Reparación:** Describir la categoría agregada a la lista, la pantalla que no cambia y la pregunta de «Eliminar».
- **Estado:** Reparada en rama `docs/guia-final-walk` de `tlania-docs`: 07-llamadas-entrantes/06 dice que la categoría se agrega a la lista, que la pantalla sigue en «Añadir categoría…», que se abre pulsando su nombre y que «Eliminar» pregunta «¿Está seguro?».

### Reportes

#### REP-001 · media · En `main`

- **Página:** Resumen, Llamadas Perdidas, Logs de Asterisk, Reporte de Facturación, Libreta de Direcciones y otras páginas con tabla
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir la página. 2. Pulsar el botón *Mostrar Filtro*.
- **Observado:** No pasa nada: el panel de filtro solo se abre con la flechita de al lado.
- **Esperado:** El botón *Mostrar Filtro* abre y cierra el filtro.
- **Evidencia:** [ev-rep-001.png](../img/ui/reportes/ev-rep-001.png)
- **Causa:** `framework/html/themes/tania3/_common/_list.tpl`: el manejador de clic estaba solo en `#neo-table-filter-button-arrow`.
- **Reparación:** Dar id al botón y enlazar ambos controles al mismo manejador (hecho en las cuatro plantillas del tema).
- **Estado:** **Corregida** en tlania-framework, rama `fix/ui-filter-button`, commit `bf0de96`, con prueba `tests/grid_filter_button_test.php`; comprobada en la VM de pruebas. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### REP-002 · baja · En `main`

- **Página:** Reporte CDR
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir el Reporte CDR con la interfaz en español.
- **Observado:** El botón rojo de la barra dice *Delete* y el aviso sin filas seleccionadas dice *No row(s) selected*.
- **Esperado:** Los textos salen en español.
- **Evidencia:** [02-cdr-resultados.png](../img/ui/reportes/02-cdr-resultados.png)
- **Causa:** `modules/cdrreport/themes/default/js/javascript.js` línea 51: textos escritos en inglés aunque `lang/es.lang` los traduce.
- **Reparación:** Pasar los textos desde la plantilla, como ya se hace con el mensaje de confirmación.
- **Estado:** **Corregida** en tlania-reports, rama `fix/ui-cdr-i18n`, commit `e89837d`, con prueba `tests/cdr_toolbar_i18n_test.php`; comprobada en la VM. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### REP-003 · baja · En `main`

- **Página:** Reporte CDR
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir el Reporte CDR con datos.
- **Observado:** Las palabras *Mostrar* y *Mostrando registros...* aparecen cortadas por el borde izquierdo (*ostrar*).
- **Esperado:** Texto completo.
- **Evidencia:** [02-cdr-resultados.png](../img/ui/reportes/02-cdr-resultados.png)
- **Causa:** Hoja de estilos de DataTables del módulo (`modules/cdrreport/themes/default/css/1_datatables.min.css`) frente a `tania.css` línea 431: el contenedor recorta su primer carácter.
- **Reparación:** Revisar el relleno izquierdo de `.dataTables_length` y `.dataTables_info`.
- **Estado:** Reparada como REP-011, de la que es duplicada: rama `fix/ui-cdr-length-clip` de `tlania-reports` (commit `f29da5f`, PR #12). Revisado el 2026-12-04. **En `main`**: [tlania-reports #12](https://github.com/tlaniapbx/tlania-reports/pull/12).

#### REP-004 · media · En `main`

- **Página:** Resumen, Llamadas Perdidas, Logs de Asterisk y demás páginas con filtro
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir el filtro con la flechita.
- **Observado:** El panel es una caja blanca casi transparente que tapa la tabla; sus etiquetas claras no se leen y queda cortado por la tarjeta.
- **Esperado:** Panel con los colores del tema, dentro del flujo de la página.
- **Evidencia:** [ev-rep-004.png](../img/ui/reportes/ev-rep-004.png)
- **Causa:** `framework/html/themes/tania3/table.css` líneas 94-106: `#neo-table-header-filterrow` es una caja flotante blanca del tema claro (`position: absolute`, `background-color: #fff`, `opacity: 0.94`).
- **Reparación:** Sobrescribirla en `tania.css` con los colores del tema y `position: static`.
- **Estado:** **Corregida** en tlania-framework, rama `fix/ui-filter-button`, commit `c085a7b`, con prueba; comprobada en el navegador. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### REP-005 · baja · En `main`

- **Página:** Todas las páginas con selector de fecha
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir cualquier filtro de fechas (Reporte CDR, Vacaciones, Reporte Gráfico).
- **Observado:** Las fechas salen con el mes en inglés: *02 Dec 2026*.
- **Esperado:** Mes en español: *02 dic 2026*.
- **Evidencia:** [12-vacaciones.png](../img/ui/correo/12-vacaciones.png) Regresión (2026-12-04): [qa2-rep-005-filtro-aplicado-resumen.png](../img/ui/reportes/fallas/qa2-rep-005-filtro-aplicado-resumen.png), [qa2-rep-005-filtro-aplicado-facturacion.png](../img/ui/reportes/fallas/qa2-rep-005-filtro-aplicado-facturacion.png), [qa2-rep-005-filtro-aplicado-correo-de-voz.png](../img/ui/reportes/fallas/qa2-rep-005-filtro-aplicado-correo-de-voz.png)
- **Causa:** `framework/html/libs/paloSantoForm.class.php` línea 515: formato `dd M yy` y el selector de fechas no tiene los nombres de mes en español.
- **Reparación:** Cargar los nombres de mes del selector de fechas desde el idioma activo, o usar un formato numérico.
- **Estado:** Reparada (REGRESIÓN-1 de la segunda ronda de QA del 2026-12-04): la línea «Filtro aplicado» de Resumen, Reporte de Facturación y Correo de voz muestra el mes abreviado en español («04 dic 2026») con el catálogo del módulo. Pruebas `tests/report_filter_date_i18n_test.php` (tlania-reports) y `tests/voicemail_filter_date_i18n_test.php` (tlania-pbx). **En `main`**: [tlania-reports #18](https://github.com/tlaniapbx/tlania-reports/pull/18), [tlania-pbx #21](https://github.com/tlaniapbx/tlania-pbx/pull/21). **Antes:** Reparada. El calendario del selector de fechas sale en español y «Mayo» va con mayúscula: rama `fix/ui-framework-dates-and-popups` de `tlania-framework` (commits `72b2a18`, `a1f513e`, `6d8cc2e` y `6f42e40`), con las pruebas `tests/form_date_widget_i18n_test.php` y `tests/userlist_userextension_theme_test.php`. Decisión del responsable del proyecto (2026-12-04) sobre el mes del campo: «que todo muestre en español». El campo de fecha muestra el mes en el idioma activo («01 dic 2026»): rama `fix/ui-date-field-spanish` de `tlania-framework` (commit `b1668436`). **En `main`**: [tlania-framework #22](https://github.com/tlaniapbx/tlania-framework/pull/22), [tlania-framework #25](https://github.com/tlaniapbx/tlania-framework/pull/25).

#### REP-006 · baja · En `main`

- **Página:** Reporte Gráfico
- **Repositorio:** tlania-reports
- **Pasos:** 1. Elegir una extensión con llamadas. 2. Pulsar *Mostrar*.
- **Observado:** El pastel ocupa todo el ancho de la tarjeta y es más alto que la pantalla.
- **Esperado:** Gráfica de tamaño acotado.
- **Evidencia:** [ev-rep-006.png](../img/ui/reportes/ev-rep-006.png)
- **Causa:** El lienzo de la gráfica toma el ancho completo del contenedor sin altura máxima.
- **Reparación:** Limitar el alto del lienzo (por ejemplo `max-height` o la opción `maintainAspectRatio`).
- **Estado:** Reparada en la rama `fix/reports-pending-ui` de `tlania-reports` (commit `30e528c`, PR #13), con la prueba `tests/r3_graphs_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-reports #13](https://github.com/tlaniapbx/tlania-reports/pull/13).

#### REP-007 · baja · En `main`

- **Página:** Reporte de Facturación
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir la página sin troncales habilitadas.
- **Observado:** El aviso remite a *Reportes > Tarifación > Configuración*.
- **Esperado:** El aviso nombra el menú real: *Reportes > Facturación > Configuración de Facturación*.
- **Evidencia:** [09-reporte-de-facturacion.png](../img/ui/reportes/09-reporte-de-facturacion.png)
- **Causa:** Texto del aviso en el módulo `billing_report` de tlania-reports con el nombre antiguo del menú.
- **Reparación:** Cambiar el texto del aviso y su traducción.
- **Estado:** Reparada en la rama `fix/reports-pending-ui` de `tlania-reports` (commit `30e528c`, PR #13), con la prueba `tests/r3_billing_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-reports #13](https://github.com/tlaniapbx/tlania-reports/pull/13).

#### REP-008 · baja · En `main`

- **Página:** Facturación: Tarifas
- **Repositorio:** tlania-reports
- **Pasos:** 1. Pulsar *Crear Nueva Tarifa*. 2. Llenar prefijo, tarifa y nombre. 3. Guardar.
- **Observado:** La lista *Línea Troncal* está vacía y al guardar sale *La troncal no está habilitada para tarifación*.
- **Esperado:** Un aviso que explique que primero hay que habilitar una troncal para facturar, o la forma de hacerlo desde ahí.
- **Evidencia:** [08-tarifas.png](../img/ui/reportes/08-tarifas.png)
- **Causa:** Validación del formulario sin un caso específico para «no hay troncales habilitadas».
- **Reparación:** Mostrar el motivo cuando la lista de troncales esté vacía y enlazar a *Configuración de Facturación*.
- **Estado:** Reparada en la rama `fix/reports-pending-ui` de `tlania-reports` (commit `30e528c`, PR #13), con la prueba `tests/r3_rates_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-reports #13](https://github.com/tlaniapbx/tlania-reports/pull/13).

#### REP-009 · baja · En `main`

- **Página:** Reporte CDR (`menu=cdrreport`)
- **Repositorio:** tlania-reports
- **Pasos:** 1. Tener llamadas en el periodo. 2. Abrir Reportes › Reporte CDR en el tema oscuro.
- **Observado:** Debajo de la tabla, la gráfica de llamadas sale en un recuadro blanco brillante que rompe el tema oscuro.
- **Esperado:** La gráfica con el fondo y los colores de texto del tema.
- **Evidencia:** Central de laboratorio alpha.4 (2026-12-04), [02-cdr-resultados.png](../img/ui/reportes/02-cdr-resultados.png).
- **Causa:** `tlania-reports/modules/cdrreport/themes/default/datatables.tpl:61` fija `#myChart{background-color:white}`; es la misma regla que PBX-003 en Grabaciones. Quitarla sola no basta: Chart.js dibuja ejes y leyendas en gris oscuro, que no se leerían sobre el fondo oscuro.
- **Reparación:** Quitar el fondo fijo y dar a Chart.js los colores del tema (texto y rejilla) en los dos módulos; conviene repararla junto con PBX-003.
- **Estado:** Reparada en la rama `fix/ui-cdr-chart-dark` de `tlania-reports` (commits `5bde65a` y `93cdcae`), con la prueba nueva `tests/chart_theme_test.sh`. Verificada en la central de laboratorio con el tema oscuro y al cambiar de tema sin recargar. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-reports #10](https://github.com/tlaniapbx/tlania-reports/pull/10).

#### REP-010 · baja · En `main`

- **Página:** Reporte CDR (`menu=cdrreport`)
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir Reportes › Reporte CDR. 2. Mirar la línea del filtro aplicado.
- **Observado:** La fecha del filtro sale con el mes en inglés (por ejemplo, «04 Dec 2026»).
- **Esperado:** El mes abreviado en español.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen. Regresión (2026-12-04): [qa2-rep-005-filtro-aplicado-resumen.png](../img/ui/reportes/fallas/qa2-rep-005-filtro-aplicado-resumen.png), [qa2-rep-005-filtro-aplicado-facturacion.png](../img/ui/reportes/fallas/qa2-rep-005-filtro-aplicado-facturacion.png), [qa2-rep-005-filtro-aplicado-correo-de-voz.png](../img/ui/reportes/fallas/qa2-rep-005-filtro-aplicado-correo-de-voz.png)
- **Causa:** `modules/cdrreport/index.php:347` escribe la fecha tal como la entrega el selector (`d M Y`); es el mismo caso que PBX-004 en Grabaciones.
- **Reparación:** Traducir el mes con el catálogo de idioma, como en Grabaciones.
- **Estado:** Reparada (REGRESIÓN-1 de la segunda ronda de QA del 2026-12-04): la línea «Filtro aplicado» de los reportes hermanos del CDR muestra el mes en español («04 dic 2026»), con las mismas funciones y pruebas de REP-005. **En `main`**: [tlania-reports #18](https://github.com/tlaniapbx/tlania-reports/pull/18), [tlania-pbx #21](https://github.com/tlaniapbx/tlania-pbx/pull/21). **Antes:** Reparada en la rama `fix/ui-cdr-filter-date-spanish` de `tlania-reports` (commit `5d69426`, PR #11), con la prueba nueva `tests/cdr_filter_date_i18n_test.php`. Verificada en la segunda central de laboratorio (VM 110): «04 dic 2026». **En `main`**: [tlania-reports #11](https://github.com/tlaniapbx/tlania-reports/pull/11).

#### REP-011 · baja · En `main`

- **Página:** Reporte CDR (`menu=cdrreport`)
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir Reportes › Reporte CDR. 2. Mirar los controles de la tabla.
- **Observado:** Se corta la primera letra de «Mostrar 10 registros» y de «Mostrando registros…».
- **Esperado:** Los textos completos.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** Filas `.row` de Bootstrap (margen de -15px) dentro de columnas `.nopadding`; es la misma causa que en PBX-004.
- **Reparación:** Quitar el margen negativo de esas filas en el módulo.
- **Estado:** Reparada en la rama `fix/ui-cdr-length-clip` de `tlania-reports` (commit `f29da5f`, PR #12, apilada sobre `fix/ui-cdr-chart-dark`, PR #10), con la prueba nueva `tests/cdr_length_clip_test.php`. Verificada en la segunda central de laboratorio (VM 110). **En `main`**: [tlania-reports #12](https://github.com/tlaniapbx/tlania-reports/pull/12), [tlania-reports #10](https://github.com/tlaniapbx/tlania-reports/pull/10).

#### REP-012 · media · En `main`

- **Página:** Resumen (`menu=summary_by_extension`), tema claro (QA-003)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir Reportes › Resumen.
- **Observado:** Los encabezados de la tabla («Extensión», «Nombre Usuario», «# Llamadas Entrantes»…) tienen contraste 1.1:1 (blanco sobre crema); no se leen.
- **Esperado:** Encabezados legibles en el tema claro.
- **Evidencia:** [qa-003-resumen-claro-encabezados.png](../img/ui/reportes/fallas/qa-003-resumen-claro-encabezados.png). Después: [qa-003-resumen-claro-despues.png](../img/ui/reportes/fallas/qa-003-resumen-claro-despues.png)
- **Causa:** Los estilos `link_summary_on/off` fijan el color del texto en blanco sin considerar el tema.
- **Reparación:** Dar a esos encabezados colores del tema (tokens) con contraste mínimo de 4.5:1.
- **Estado:** Reparada en la rama `fix/qa-dec04-ui` de `tlania-framework` (commit `7f3e6175`): en el tema claro los encabezados ordenables usan `--tl-text` y `--tl-gold-text`. Prueba: `tests/theme_light_contrast_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-framework #31](https://github.com/tlaniapbx/tlania-framework/pull/31).

#### REP-013 · baja · Reparada en rama

- **Página:** Reporte CDR (`menu=cdrreport`)
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Reportes › Reporte CDR. 2. Mirar los botones de exportación y el botón rojo.
- **Observado:** El manual dice «CSV y Excel» y «Eliminar»; la pantalla exporta CSV, Excel y PDF y el botón rojo dice «Eliminar CDR(s) mostrado(s)».
- **Esperado:** El manual cita los tres formatos y el nombre del botón.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Texto del manual anterior al botón PDF y al cambio de nombre.
- **Reparación:** Citar «CSV, Excel y PDF» y «Eliminar CDR(s) mostrado(s)».
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 07 los cita.

#### REP-014 · media · En `main`

- **Página:** Tarifas (`menu=billing_rates`)
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir Reportes › Facturación › Tarifas en una central nueva.
- **Observado:** Hay dos filas «*» Predeterminada idénticas (0.5, interconexión 1, misma hora).
- **Esperado:** Una sola tarifa predeterminada.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** `libs/paloSantoBillingRates.class.php:217-229` hace un SELECT y después un INSERT sin índice único: dos peticiones simultáneas la crean dos veces.
- **Reparación:** Crear la tarifa predeterminada de forma atómica y eliminar los duplicados.
- **Estado:** Reparada (validación beta.1): la tarifa predeterminada se crea con una sola sentencia `INSERT … SELECT … WHERE NOT EXISTS` y el listado borra las copias exactas que ya existan; prueba `tests/r3_default_rate_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 3 de PR, 2026-12-05): con dos «*» idénticas queda una y las tarifas del usuario no cambian. **En `main`**: [tlania-reports #23](https://github.com/tlaniapbx/tlania-reports/pull/23) (fusión `a6ee5303`). El manual ya describe una sola fila.

#### REP-015 · media · En `main`

- **Página:** Logs de Asterisk (`menu=asterisk_log`): botón «Mostrar Filtro» (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-reports
- **Pasos:** 1. Abrir Reportes › Logs de Asterisk. 2. Pulsar «Mostrar Filtro».
- **Observado:** El filtro no se abre (no aparecen la fecha ni la búsqueda); la flecha junto al botón sí lo abre.
- **Esperado:** «Mostrar Filtro» abre el filtro, como en Resumen, Facturación, Llamadas perdidas, Libreta de Direcciones y Reporte CDR.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** La plantilla `loglist.tpl` del módulo no tiene el identificador ni el manejador del botón.
- **Reparación:** Dar al botón de `loglist.tpl` el identificador y el manejador de los demás reportes. Prueba: 2 casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): «Mostrar Filtro» abre y cierra el filtro. Verificada en la VM 110 (lote 8 de PR, 2026-12-05). **En `main`**: [tlania-reports #24](https://github.com/tlaniapbx/tlania-reports/pull/24) (fusión `0ca6de24`).

#### REP-016 · baja · Reparada en rama

- **Página:** Uso de Canales (`menu=channelusage`): texto de la guía (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Reportes › Uso de Canales y comparar con la guía de capacitación, 16-reportes/01.
- **Observado:** La guía dice «Muestra minuto a minuto cuántos canales estuvieron en uso»; el muestreador (`/etc/cron.d/tlania`, `sampler.php`) corre cada 5 minutos y la escala marca cada 10 minutos.
- **Esperado:** Las páginas dicen lo que mide el reporte.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Texto de la guía y del manual anterior al muestreo cada 5 minutos.
- **Reparación:** Decir que se muestrea cada 5 minutos, en la guía y en el manual 07.
- **Estado:** Reparada en rama `docs/guia-walk2-fixes` de `tlania-docs`: la guía y el manual 07 dicen que el reporte muestrea cada 5 minutos.

#### REP-017 · alta · En `main`

- **Página:** Llamadas perdidas (`menu=missed_calls`) con un mes de datos (Recorrido con el tema tlania (2026-12-06), R-15)
- **Repositorio:** tlania-reports
- **Pasos:** 1. Con una central que tenga más de 100 mil llamadas en el CDR (127 mil en el mes), abrir Reportes › Llamadas perdidas. 2. Filtrar un mes.
- **Observado:** «Gateway Timeout» a los 300 segundos; las consultas siguen en MariaDB hasta 12 minutos después. Cinco días tardan 138 s.
- **Esperado:** El reporte de un mes carga en pocos segundos.
- **Evidencia:** Sin imagen en el repositorio (segunda central de laboratorio, VM 110, 2026-12-06; las capturas y las salidas quedan en el laboratorio).
- **Causa:** `tlania-reports` `modules/missed_calls/libs/paloSantoMissedCalls.class.php` (`_notMemberLegCondition`): `EXISTS` correlacionado sobre `leg.dstchannel` (sin índice) por cada `Local/%;2`.
- **Reparación:** Parche `R-15-tlania-reports-missed-calls-in-subquery.patch`: `IN` sin correlación, que se materializa una vez. Probado con los mismos datos: cinco días de 138 s a 0,15 s con el mismo resultado; un mes en la página, 72 s. Prueba por agregar: un CDR con pares Local ;1/;2 da el mismo conteo que la consulta anterior. Decisión abierta: índice en `asteriskcdrdb.cdr.dstchannel` (cambia el esquema de datos existentes) para bajar los 72 s a pocos segundos.
- **Estado:** **En `main`**: [tlania-reports #28](https://github.com/tlaniapbx/tlania-reports/pull/28) y [#30](https://github.com/tlaniapbx/tlania-reports/pull/30) (consulta sin `EXISTS` correlacionado) y [tlaniaPBX #91](https://github.com/tlaniapbx/tlaniaPBX/pull/91) (índice en `cdr.dstchannel`), fusionados el 2026-12-06. En un banco de 752 mil llamadas la consulta bajó de 66,9 s a 1,4 s. En la VM 110 solo se probó la consulta de #28, sin #30 ni el índice: un mes tardó 72,9 s, sin «Gateway Timeout». Pendiente: comprobar el tiempo con #30 y #91 en la VM.

#### REP-018 · baja · En `main`

- **Página:** Llamadas perdidas (`menu=missed_calls`) (Recorrido con el tema tlania (2026-12-06), R-18)
- **Repositorio:** tlania-reports + tlania-theme
- **Pasos:** 1. Abrir Reportes › Llamadas perdidas con llamadas en el CDR. 2. Mirar la columna de fecha.
- **Observado:** La columna de fecha corta el texto y la hora no se ve completa.
- **Esperado:** Fecha y hora completas en la columna.
- **Evidencia:** [07-llamadas-perdidas.png](../img/ui/reportes/07-llamadas-perdidas.png)
- **Causa:** No confirmada: ancho fijo o `overflow` de la columna en la tabla del módulo (`tlania-reports` `modules/missed_calls/`) o regla de celdas de `tlania-theme` (`tlania-legacy.css`, `tlania-standard-table`).
- **Reparación:** Quitar el ancho fijo de la columna de fecha o permitir que la celda crezca (`white-space: nowrap` con `min-width`). Prueba visual: capturar la página con una llamada y ver la hora completa.
- **Estado:** **En `main`**: [tlania-framework #55](https://github.com/tlaniapbx/tlania-framework/pull/55) (fusionado el 2026-12-06). Causa confirmada: no era la tabla de resultados sino el campo del filtro; `_form_widget_DATE()` de `paloSantoForm.class.php` fijaba `width: 10em` y con hora (17 caracteres) no cabe. Un campo de fecha con hora mide ahora 13em; el de solo fecha sigue en 10em. Prueba: `tests/form_datetime_width_test.php`. Pendiente: comprobar en la VM 110 con los paquetes de `main` (a 1366 y 390 px, en claro y oscuro) y recapturar la imagen; no se ha verificado en la VM.

### Agenda

#### AGE-001 · media · En `main`

- **Página:** Calendario
- **Repositorio:** tlania-agenda
- **Pasos:** 1. Abrir *Agenda > Calendario*. 2. Abrir un evento y pulsar *Eliminar*.
- **Observado:** Meses, días y botones en inglés (*December 2026*, *MON*, *today*, *month*, *week*, *day*), y el aviso de eliminar dice *Are you sure this event should be removed?*.
- **Esperado:** Todo en español.
- **Evidencia:** [ev-age-001.png](../img/ui/agenda/ev-age-001.png)
- **Causa:** `modules/calendar/themes/default/js/fullcalendar.js` líneas 63-69 (nombres de meses y días fijos en inglés) y `javascript.js` línea 365 (aviso escrito en inglés).
- **Reparación:** Pasar los nombres de meses y días y los textos de los botones desde el archivo de idioma, y traducir el aviso.
- **Estado:** **Reparada** en la rama `fix/agenda-calendar-spanish` de `tlania-agenda` (commit `427cca9`), con la prueba nueva `tests/calendar_spanish_test.php`, que falla sobre `main` y pasa en la rama. Verificada en la central de laboratorio: calendario grande y pequeño en español y aviso «¿Seguro que desea eliminar este evento?». Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-agenda #8](https://github.com/tlaniapbx/tlania-agenda/pull/8).

#### AGE-002 · baja · En `main`

- **Página:** Libreta de Direcciones
- **Repositorio:** tlania-agenda
- **Pasos:** 1. Marcar un contacto. 2. Pulsar *Eliminar*.
- **Observado:** El aviso dice *Estás seguro de eliminar el contacto.* sin signos de interrogación.
- **Esperado:** *¿Estás seguro de eliminar el contacto?*
- **Evidencia:** Texto del aviso.
- **Causa:** `modules/address_book/lang/es.lang` línea 27.
- **Reparación:** Corregir la frase.
- **Estado:** Reparada en la rama `fix/agenda-address-book-ui` de `tlania-agenda` (commit `db97393`, PR #9), con la prueba `tests/gui_fixes_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-agenda #9](https://github.com/tlaniapbx/tlania-agenda/pull/9).

#### AGE-003 · baja · En `main`

- **Página:** Libreta de Direcciones
- **Repositorio:** tlania-agenda
- **Pasos:** 1. Elegir *Externo* en el filtro.
- **Observado:** La dirección de la barra queda en `select_directory_type=internal` aunque se vea el directorio externo.
- **Esperado:** La dirección refleja el directorio mostrado.
- **Evidencia:** Observación en pantalla.
- **Causa:** El formulario se envía por POST con el valor externo mientras la dirección conserva el valor anterior.
- **Reparación:** Enviar el filtro por GET o actualizar la dirección. Solo es estético.
- **Estado:** Reparada en la rama `fix/agenda-address-book-ui` de `tlania-agenda` (commit `db97393`, PR #9), con la prueba `tests/gui_fixes_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-agenda #9](https://github.com/tlaniapbx/tlania-agenda/pull/9).

#### AGE-004 · baja · En `main`

- **Página:** Calendario > Crear Nuevo Evento (`menu=calendar`) (QA-023)
- **Repositorio:** tlania-agenda + tlania-framework
- **Pasos:** 1. Abrir Agenda › Calendario. 2. Pulsar Crear Nuevo Evento.
- **Observado:** El diálogo es claro sobre el tema oscuro, con botones blancos sobre blanco («Configure llamadas de recordatorio», «Notificar a Invitados por Correo Electrónico») y «Close»/«Next» en inglés. Mismo patrón que SEG-001.
- **Esperado:** Diálogo con el tema de Tlania.
- **Evidencia:** [qa-023-calendario-dialogo.png](../img/ui/agenda/fallas/qa-023-calendario-dialogo.png). Después: [qa-023-calendario-dialogo-despues.png](../img/ui/agenda/fallas/qa-023-calendario-dialogo-despues.png) Regresión (2026-12-04): [qa2-age-004-evento-oscuro.png](../img/ui/agenda/fallas/qa2-age-004-evento-oscuro.png)
- **Causa:** Bootstrap pinta el diálogo de blanco y el tema no lo sobrescribe en este módulo (ver SEG-001).
- **Reparación:** Aplicar los estilos de diálogo del tema y traducir «Close»/«Next».
- **Estado:** Reparada (REGRESIÓN-3 de la segunda ronda de QA del 2026-12-04): las etiquetas del diálogo «Nuevo Evento» (`.ui-dialog .letra12`) usan `--tl-text` y los campos de texto toman los tokens de la página. Prueba `tests/theme_qa2_dialog_hero_mobile_test.php`. **En `main`**: [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35). **Antes:** Reparada en dos ramas: `fix/qa-dec04-ui` de `tlania-agenda` (commit `564d8426`: «Cerrar», «Anterior» y «Siguiente» traducidos, con la prueba `tests/calendar_spanish_test.php`) y `fix/qa-dec04-ui` de `tlania-framework` (commit `7f3e6175`: los botones de jQuery UI 1.12+ toman los colores del tema, con `tests/theme_light_contrast_test.php`). Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-agenda #13](https://github.com/tlaniapbx/tlania-agenda/pull/13), [tlania-framework #31](https://github.com/tlaniapbx/tlania-framework/pull/31).

#### AGE-005 · baja · Reparada en rama

- **Página:** Calendario y Libreta de Direcciones: textos del manual
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir un evento y pulsar Eliminar. 2. Abrir Libreta de Direcciones › Nuevo Contacto y mirar las dos opciones.
- **Observado:** El manual dice que el aviso de eliminar sale en inglés (AGE-001) y llama las opciones «Un contacto» y «Desde un archivo CSV»; la pantalla pide «¿Seguro que desea eliminar este evento?» y dice «Nuevo Contacto» y «Libreta de Direcciones desde CSV».
- **Esperado:** El manual cita lo que sale en la pantalla.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Textos del manual anteriores a la reparación de AGE-001 y a los nombres del producto.
- **Reparación:** Actualizar los textos.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 08 los cita y describe AGE-001 como reparada.

#### AGE-006 · media · Abierta

- **Página:** Libreta de Direcciones (`menu=address_book`): mensaje de campos obligatorios
- **Repositorio:** tlania-agenda
- **Pasos:** 1. Abrir Agenda › Libreta de Direcciones › Nuevo Contacto. 2. Pulsar Guardar con el formulario vacío.
- **Observado:** El mensaje de error sale con llaves literales: «{Los siguientes …}».
- **Esperado:** El mensaje sin llaves.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Cadena de error con marcas de posición sin sustituir en el módulo `address_book`.
- **Reparación:** Quitar las llaves. Nombre, Apellido y Teléfono de trabajo siguen siendo obligatorios (importación CSV, API SOAP/REST, nombre en AstDB y detección de duplicados dependen de ellos).
- **Estado:** Abierta; repositorio: `tlania-agenda`, rama `fix/addressbook-required`, [tlania-agenda #18](https://github.com/tlaniapbx/tlania-agenda/pull/18) (en pruebas).

#### AGE-007 · baja · Reparada en rama

- **Página:** Libreta de Direcciones: campos obligatorios
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Agenda › Libreta de Direcciones › Nuevo Contacto. 2. Guardar sin Apellido o sin Teléfono de trabajo.
- **Observado:** El manual marca solo Nombre como obligatorio; la pantalla exige también Apellido y Teléfono de trabajo (la ayuda del módulo ya lo dice).
- **Esperado:** El manual marca los tres campos.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** El manual no lo decía.
- **Reparación:** Marcar los tres campos como obligatorios.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 08 marca Nombre, Apellido y Teléfono de trabajo como obligatorios.

#### AGE-008 · baja · En `main`

- **Página:** Libreta de Direcciones (`menu=address_book`) y selector de contactos del Calendario: «Filtro aplicado» (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-agenda
- **Pasos:** 1. Abrir Agenda › Libreta de Direcciones. 2. Elegir «Externo» en el filtro y aplicarlo. 3. Mirar la línea «Filtro aplicado».
- **Observado:** La línea dice «Directorio Telefónico = external» (o «internal»), con el valor sin traducir.
- **Esperado:** «Directorio Telefónico = Externo» (o «Interno»).
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** `tlania-agenda` `modules/address_book/index.php:463-464` y `modules/calendar/index.php:350-358`: pegaban `$directory_type` y `$field` tal cual en la etiqueta («external», `telefono`, `last_name`).
- **Reparación:** Mostrar el valor traducido en las etiquetas del filtro aplicado.
- **Estado:** Reparada (validación beta.1): la Libreta muestra «Directorio Telefónico = Externo»; la búsqueda por teléfono, «Teléfono de trabajo = …», y por nombre, «Nombre = …». El selector de contactos del Calendario (`action=phone_numbers`) muestra «Directorio Telefónico = Externo» y «Teléfono = …». Verificada en la VM 110 (2026-12-05); sin errores de PHP ni de JS. **En `main`**: [tlania-agenda #19](https://github.com/tlaniapbx/tlania-agenda/pull/19) (fusión `64f86f59`).

#### AGE-009 · media · En `main`

- **Página:** Libreta de Direcciones (`menu=address_book`), directorio externo (Recorrido con el tema tlania (2026-12-06), R-17)
- **Repositorio:** tlania-agenda + tlania-theme
- **Pasos:** 1. Abrir Agenda › Libreta de Direcciones. 2. Elegir el directorio «Externo». 3. Mirar la fila del contacto.
- **Observado:** La fila se sale de la tarjeta por el borde derecho (el recuadro 3 de la imagen cruza el marco) y el nombre sale al revés: «del Centro Papelería» en lugar de «Papelería del Centro».
- **Esperado:** La fila queda dentro de la tarjeta y el nombre se lee con el nombre primero y el apellido después.
- **Evidencia:** [03-libreta-de-direcciones.png](../img/ui/agenda/03-libreta-de-direcciones.png)
- **Causa:** Nombre: `tlania-agenda` `modules/address_book/index.php` línea 545 (`$adress_book['last_name']." ".$adress_book['name']` en el directorio externo). Desborde: la tabla del módulo es más ancha que la tarjeta del tema (misma causa que F-035; `tlania-theme`, `tlania-modules.css`).
- **Reparación:** Armar el nombre como `name` + espacio + `last_name`. Para el desborde, ver F-035. Prueba: un contacto con nombre «Papelería» y apellido «del Centro» se muestra «Papelería del Centro».
- **Estado:** **En `main`**: el nombre se arma como `name` + espacio + `last_name` en [tlania-agenda #23](https://github.com/tlaniapbx/tlania-agenda/pull/23) (la línea citada es la de `modules/address_book/index.php`), y el desborde de la fila se corrige con `overflow-x: auto` en la tarjeta de la tabla ([tlania-theme #3](https://github.com/tlaniapbx/tlania-theme/pull/3), como F-035); fusionados el 2026-12-06, con prueba automática. Pendiente: comprobar en la VM 110 con los paquetes de `main` (a 1366 y 390 px, en claro y oscuro) y recapturar la imagen; no se ha verificado en la VM.

### Correo

#### COR-001 · baja · En `main`

- **Página:** Listas de Correo
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Abrir *Correo Electrónico > Listas de Correo*.
- **Observado:** El aviso dice *Mailman no está empaquetado para EL10*, un sistema que Tlania no usa.
- **Esperado:** Un aviso que no nombre otro sistema operativo.
- **Evidencia:** [10-listas-de-correo.png](../img/ui/correo/10-listas-de-correo.png)
- **Causa:** `modules/email_list/index.php` línea 84 y los archivos de idioma.
- **Reparación:** Quitar el nombre del sistema del aviso.
- **Estado:** **Corregida** en tlania-email_admin, rama `fix/ui-email-list-message`, commit `19c208d`, con prueba `tests/email_list_message_test.php`. La función sigue sin estar disponible (Mailman no está empaquetado). **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### COR-002 · baja · En `main`

- **Página:** Vacaciones
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Abrir *Correo Electrónico > Vacaciones*.
- **Observado:** El enlace *Escoger otra cuenta de correo* aparece con el texto recortado y un contorno extraño.
- **Esperado:** Enlace legible.
- **Evidencia:** [12-vacaciones.png](../img/ui/correo/12-vacaciones.png)
- **Causa:** Estilo del enlace `#getEmails` dentro de la celda del formulario.
- **Reparación:** Quitar el contorno y el recorte del enlace.
- **Estado:** Reparada en la rama `fix/email-ui-pending` de `tlania-email_admin` (commit `c825df2`, PR #9), con la prueba `tests/e4_vacations_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-email_admin #9](https://github.com/tlaniapbx/tlania-email_admin/pull/9).

#### COR-003 · baja · En `main`

- **Página:** Vacaciones
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Habilitar la respuesta. 2. Pulsar *Desactivar mensaje de vacaciones*.
- **Observado:** El aviso dice *Mensaje de vacaciones ha sido desabilitado*.
- **Esperado:** *deshabilitado*.
- **Evidencia:** Texto del aviso.
- **Causa:** `modules/vacations/lang/es.lang` línea 42.
- **Reparación:** Corregir la palabra.
- **Estado:** **Corregida** en tlania-email_admin, rama `fix/ui-vacations-typo`, commit `d592153`, con prueba `tests/vacations_message_test.php`. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### COR-004 · baja · En `main`

- **Página:** Estadísticas
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Entregar un mensaje a una cuenta. 2. Abrir *Estadísticas*.
- **Observado:** Las dos gráficas dicen *Nada que mostrar todavía*.
- **Esperado:** Mostrar el mensaje entregado, o explicar cuándo habrá datos.
- **Evidencia:** [11-estadisticas.png](../img/ui/correo/11-estadisticas.png)
- **Causa:** No investigada: puede que las estadísticas se calculen a partir de un registro que se procesa más tarde.
- **Reparación:** Investigar de dónde salen los datos y cuándo se actualizan.
- **Estado:** Reparada en la rama `fix/email-ui-pending` de `tlania-email_admin` (commit `c825df2`, PR #9), con la prueba `tests/e4_modules_test.php`. No era un defecto: el temporizador horario necesita muestras antes de dibujar. Ahora las gráficas vacías explican cuándo aparecerán los datos. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-email_admin #9](https://github.com/tlaniapbx/tlania-email_admin/pull/9).

#### COR-005 · baja · En `main`

- **Página:** Webmail (`menu=webmail`) (QA-022)
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Abrir Correo Electrónico › Webmail, en tema oscuro y en tema claro.
- **Observado:** Roundcube se incrusta como una tarjeta blanca sobre el tema oscuro, pide iniciar sesión otra vez y su botón «Iniciar sesión» tiene contraste 2.1:1 en los dos temas.
- **Esperado:** Tema coherente o inicio de sesión único.
- **Evidencia:** [qa-022-webmail-oscuro.png](../img/ui/correo/fallas/qa-022-webmail-oscuro.png). Después: [qa-022-webmail-oscuro-despues.png](../img/ui/correo/fallas/qa-022-webmail-oscuro-despues.png)
- **Causa:** Roundcube se muestra en un marco con su propio tema.
- **Reparación:** Aplicar un tema de Roundcube acorde con Tlania y valorar el inicio de sesión único.
- **Estado:** Reparada por decisión del responsable del proyecto (2026-12-04): «Aviso y tema Tlania (Recomendado)». En la rama `fix/qa-dec04-ui` de `tlania-email_admin` (commits `b8418520` y `bad101d5`), el complemento de Roundcube `tlania_webmail` pone sobre el formulario el aviso «Inicie sesión con su cuenta de correo (por ejemplo, usuario@dominio). No es el usuario de la consola de Tlania.» y aplica los colores de Tlania en los dos temas (contraste de 4.5:1 o más). El inicio de sesión único queda fuera. Prueba: `tests/webmail_tlania_plugin_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. **En `main`**: [tlania-email_admin #12](https://github.com/tlaniapbx/tlania-email_admin/pull/12).

#### COR-006 · baja · En `main`

- **Página:** Antispam (`index.php?menu=antispam`) y CID Superfecta (`display=superfecta`), tema claro (QA ronda 2, NUEVA-10)
- **Repositorio:** tlania-email_admin + tlaniaPBX
- **Pasos:** 1. Cambiar al tema claro. 2. Abrir Correo › Antispam. 3. Abrir PBX › Aplicaciones › CID Superfecta › Añadir.
- **Observado:** Antispam: el valor «Nivel: 1» es naranja sobre blanco (2.3:1). Superfecta: «Abandon lookup» y «Asterisk Phonebook» en gris `#999` sobre blanco (2.85:1).
- **Esperado:** Texto de 4.5:1 como mínimo.
- **Evidencia:** [qa2-cor-006-antispam-claro.png](../img/ui/correo/fallas/qa2-cor-006-antispam-claro.png), [qa2-cor-006-superfecta-claro.png](../img/ui/correo/fallas/qa2-cor-006-superfecta-claro.png)
- **Causa:** `tlania-email_admin` (módulo antispam, `#amount`) y `tlaniaPBX/superfecta/`.
- **Reparación:** Usar colores del tema con contraste de 4.5:1 en esos textos.
- **Estado:** Reparada (QA ronda 2, NUEVA-10): en Antispam el valor del nivel usa `var(--tl-gold-text, #8a5a00)` (prueba `tests/antispam_level_contrast_test.php`) y en CID Superfecta las fuentes deshabilitadas usan `var(--tl-text-3, #666)` (tlaniaPBX #44). **En `main`**: [tlania-email_admin #14](https://github.com/tlaniapbx/tlania-email_admin/pull/14), [tlaniaPBX #44](https://github.com/tlaniapbx/tlaniaPBX/pull/44).

#### COR-007 · baja · En `main`

- **Página:** Webmail en tema claro: «Tlania Webmail» con contraste de 4.13:1 (NEW-03) (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Cambiar el tema a tania, tania2 o tania3 en modo claro. 2. Abrir Correo › Webmail y mirar el texto bajo el botón de acceso.
- **Observado:** El texto «Tlania Webmail» mide 4.13:1 (`#737677` sobre `#f7f3e9`), por debajo del mínimo de 4.5:1.
- **Esperado:** Contraste de al menos 4.5:1.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** Color heredado del tema Elastic en `#login-footer`.
- **Reparación:** Dar al pie el color `--tl-text-2` del tema.
- **Estado:** Reparada (validación beta.1, NEW-03): el complemento `tlania_webmail` da al pie `--tl-text-2` (`#3f5450` en claro y `#c3cfcc` en oscuro). Prueba `tests/webmail_tlania_plugin_test.php`. **En `main`**: [tlania-email_admin #18](https://github.com/tlaniapbx/tlania-email_admin/pull/18).

#### COR-008 · media · En `main`

- **Página:** Antispam: `spamconfig` escribe `/etc/cron.d/checkSpamFolder.cron` y el borrado de spam nunca corre (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Activar la limpieza automática de la carpeta Spam en Correo › Antispam. 2. Ver `/etc/cron.d/`.
- **Observado:** El archivo se llama `checkSpamFolder.cron`; el cron de Debian ignora en silencio los nombres de `/etc/cron.d` que no cumplen run-parts (`[A-Za-z0-9_-]+`), así que la limpieza no se ejecuta.
- **Esperado:** Un archivo con nombre válido que cron sí lea.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `spamconfig` escribía y leía el nombre con punto.
- **Reparación:** Renombrar a `tlania-checkspamfolder` y migrar el archivo anterior.
- **Estado:** Reparada (validación beta.1): el archivo es `/etc/cron.d/tlania-checkspamfolder`; `spamconfig` y `postinst` renombran el anterior y `postrm` borra ambos. Prueba `tests/e2_spam_vacation_test.php`. Entra en la próxima ISO. **En `main`**: [tlania-email_admin #17](https://github.com/tlaniapbx/tlania-email_admin/pull/17).

#### COR-009 · baja · Reparada en rama

- **Página:** Manual 11: aviso del formulario de webmail «no está en la alpha.4» (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir `https://<servidor>/mail/`.
- **Observado:** El formulario ya muestra «Inicie sesión con su cuenta de correo (por ejemplo, usuario@dominio). No es el usuario de la consola de Tlania.»; el manual decía que en la 0.1.0-alpha.4 no lo tenía.
- **Esperado:** El manual no anuncia como futuro lo que ya trae la ISO.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** El complemento `tlania_webmail` ya viene en la ISO; la frase del manual era de la alpha.4.
- **Reparación:** Quitar la frase del manual 11.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: se quitó la frase «Llega con los paquetes de la próxima versión; en la 0.1.0-alpha.4 el formulario no tiene el aviso».

#### COR-010 · baja · Reparada en rama

- **Página:** Manual 11: el menú se llama «Email» (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Con la interfaz en español, buscar el menú de correo.
- **Observado:** El menú es «Correo Electrónico»; el manual 11 decía **Email → Dominios**, **Cuentas**, **Webmail**, **Antispam** y **SMTP Remoto**.
- **Esperado:** El manual usa los nombres en español, como `ui/09-correo.md`.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** El manual 11 citaba el nombre en inglés.
- **Reparación:** Usar «Correo Electrónico» en el manual 11.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: el manual 11 dice **Correo Electrónico** (*Email*) y **Correo Electrónico → Dominios / Cuentas / Webmail / Antispam / SMTP Remoto**.

#### COR-011 · baja · Reparada en rama

- **Página:** Antispam y SMTP Remoto: interruptor de estado
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Correo › Antispam y SMTP Remoto y leer el interruptor de estado.
- **Observado:** El manual dice ON/OFF; la pantalla muestra «Sí»/«No» (de fábrica «No» en SMTP Remoto).
- **Esperado:** El manual cita «Sí»/«No».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Texto del manual anterior al cambio de etiquetas.
- **Reparación:** Citar «Sí»/«No».
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 09 los cita.

#### COR-012 · baja · Reparada en rama

- **Página:** Cuentas y Estadísticas: etiquetas
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Correo › Cuentas › Crear una nueva cuenta. 2. Abrir Correo › Estadísticas.
- **Observado:** El manual dice «Una cuenta», «Subir archivo» y «Nombre de la cuenta»; la pantalla dice «Cuenta», «Subir Archivo» y «Dirección de correo electrónico» con el dominio al lado («Nombre de la cuenta» solo al abrir una cuenta). Estadísticas tiene también la gráfica por hora, que el manual no menciona.
- **Esperado:** El manual cita las etiquetas y las tres gráficas.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Textos del manual anteriores a los del producto.
- **Reparación:** Actualizar los textos.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 09 los cita y añade la gráfica por hora.

#### COR-013 · media · En `main`

- **Página:** Antispam (`index.php?menu=antispam`): «Texto del asunto» (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-email_admin
- **Pasos:** 1. Abrir Correo › Antispam. 2. Con «Marcar Asunto…» y «Texto del asunto» vacío, pulsar Guardar. 3. Elegir «Capturar Spam» (el campo se oculta) y pulsar Guardar.
- **Observado:** Con «Marcar Asunto…» y el texto vacío sale «Error / Encabezado de reescritura inválido», sin nombrar el campo. Con «Capturar Spam» el campo se oculta y aun así el servidor exige el texto y da el mismo error.
- **Esperado:** El error nombra el campo «Texto del asunto»; con «Capturar Spam» no se pide ni se valida el asunto.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Con «Capturar Spam» el formulario enviaba el asunto y `spamconfig` lo validaba; el mensaje no nombraba el campo.
- **Reparación:** No enviar ni validar el asunto con «Capturar Spam» y nombrar el campo en los mensajes. Prueba: 13 casos que fallaban antes del cambio.
- **Estado:** Reparada (validación beta.1): con «Capturar Spam» ya no se exige el «Texto del asunto» y con «Marcar Asunto» vacío el mensaje nombra el campo. Verificada en la VM 110 (lote 8 de PR, 2026-12-05). Verificador independiente y revisión nativa aprobados. **En `main`**: [tlania-email_admin #19](https://github.com/tlaniapbx/tlania-email_admin/pull/19) (fusión `200910cd`).

#### COR-014 · baja · Reparada en rama

- **Página:** Guía 05-extensiones/07 y 14-correo/02: entrada al Webmail (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Correo Electrónico › Webmail. 2. Mirar el primer campo del inicio de sesión.
- **Observado:** El webmail (Roundcube) dice «Nombre de usuario»; la guía decía «Usuario».
- **Esperado:** La guía nombra el campo como aparece.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Texto de la guía.
- **Reparación:** Decir «Nombre de usuario» en los dos lugares.
- **Estado:** Reparada en rama `docs/guia-final-walk` de `tlania-docs`: 05-extensiones/07 y 14-correo/02 dicen «Nombre de usuario».

### Seguridad

#### SEG-000 · alta · En `main`

- **Página:** Configuración PBX (F-001)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Entrar como administrador. 2. Abrir Configuración PBX de 3 a 5 veces.
- **Observado:** Cada carga dejaba `AH01797` para `/admin/index.cgi` e `index.pl` y Fail2Ban bloqueaba al administrador 12 horas.
- **Esperado:** Abrir la página no debe generar errores ni bloqueos.
- **Evidencia:** Registro de Apache y de Fail2Ban del 2026-12-02.
- **Causa:** Apache **suma** las directivas `DirectoryIndex` de un mismo contexto: la lista de Debian (`index.html index.cgi index.pl index.php …`) quedaba delante de la de `tlania.conf`, y `admin/.htaccess` niega esos archivos. (La causa sospechada en F-001, que `tlania.conf` no llegaba a `/admin`, no era cierta.)
- **Reparación:** `DirectoryIndex disabled` antes de la lista propia en `tlania.conf`.
- **Estado:** **reparado en rama** `fix/ui-admin-directoryindex` (tlania-framework, c964644), con prueba en `tests/web_dropins_test.sh`. Verificado: 6 aperturas en un minuto, 0 líneas nuevas, 0 bloqueos. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### SEG-001 · media · En `main`

- **Página:** Reglas del cortafuegos > Nueva Regla (todos los diálogos Bootstrap)
- **Repositorio:** tlania-framework
- **Pasos:** 1. Abrir Reglas del Cortafuegos. 2. Pulsar Nueva Regla.
- **Observado:** El diálogo tiene fondo blanco y las etiquetas (Tráfico, Interfaz, Dirección Origen…) son crema sobre blanco: casi no se leen.
- **Esperado:** Diálogo con el tema oscuro y texto legible.
- **Evidencia:** [seg-001-dialogo-antes.png](../img/ui/seguridad/fallas/seg-001-dialogo-antes.png) Regresión (2026-12-04): [qa2-seg-001-dialogo-oscuro.png](../img/ui/seguridad/fallas/qa2-seg-001-dialogo-oscuro.png)
- **Causa:** `bootstrap.css` pinta `.modal-content` de blanco; el tema `tania3` solo cambia el color del texto y no sobrescribe `.modal-content` (sí sobrescribe el `.modal-card-body` de Bulma).
- **Reparación:** Sobrescribir `.modal-content`, `.modal-header` y `.modal-footer` con los tokens del tema.
- **Estado:** Reparada (REGRESIÓN-3 de la segunda ronda de QA del 2026-12-04): las etiquetas del diálogo «Nueva Regla» (`.modal-content .letra12`) usan `--tl-text` en lugar de `#666666`. Prueba `tests/theme_qa2_dialog_hero_mobile_test.php`. **En `main`**: [tlania-framework #35](https://github.com/tlaniapbx/tlania-framework/pull/35). **Antes:** **reparado en rama** `fix/ui-theme-modal-content` (tlania-framework, b42da6c y ae1de5d), con prueba en `tests/theme_modal_test.sh`. **En `main`** (fusionada sin solicitud de cambios; comprobado el 2026-12-04).

#### SEG-002 · alta · En `main`

- **Página:** Reglas del cortafuegos > Nueva Regla y Editar
- **Repositorio:** tlania-framework + tlania-security
- **Pasos:** 1. Abrir una regla. 2. Intentar pulsar Guardar o Cancelar.
- **Observado:** El diálogo se ve atenuado, aparece 283 px más abajo y su capa oscura **intercepta todos los clics**: no se podía guardar ni cancelar con el ratón.
- **Esperado:** El diálogo debe poder usarse.
- **Evidencia:** Prueba automática: `<div class="modal-backdrop fade in"> intercepts pointer events` al pulsar Guardar.
- **Causa:** `.neo-module-content` conserva una `transform` (la animación `tl-rise` usa `fill-mode: both`) y un `container-type: inline-size`: es un contexto de apilamiento y el bloque contenedor de los hijos `position: fixed`, así que el diálogo quedaba bajo la capa que Bootstrap añade al `body`. Además `sec_rules` desplaza el diálogo con `.css('top', $(window).scrollTop())`, un truco de Bootstrap antiguo.
- **Reparación:** Mover cada diálogo al `body` al abrirlo (`tlania-shell.js`), darle estilos propios fuera de `.main-content` y quitar el desplazamiento por `scrollTop` en `sec_rules`.
- **Estado:** **reparado en rama** `fix/ui-theme-modal-content` (tlania-framework, ae1de5d) y `fix/ui-sec-rules-modal-top` (tlania-security, 567311c). Los dos cambios van juntos. Verificado con clics reales: crear, editar, cancelar, activar y borrar. **En `main`**: las dos ramas, fusionadas sin solicitud de cambios (comprobado el 2026-12-04).

#### SEG-003 · baja · En `main`

- **Página:** Reglas del cortafuegos (mensajes)
- **Repositorio:** tlania-security
- **Pasos:** 1. Desplazar la página hacia abajo. 2. Borrar o activar una regla.
- **Observado:** Sin verificar: los mensajes de confirmación (`toastr`) podrían salir fuera de la pantalla.
- **Esperado:** El mensaje debe verse.
- **Evidencia:** 
- **Causa:** `sec_rules/themes/default/js/javascript.js` usa `toastr[...](...).css('top', $(window).scrollTop())` en 11 lugares: el mismo truco que SEG-002.
- **Reparación:** Quitar esos desplazamientos y comprobar que el mensaje se ve con la página desplazada.
- **Estado:** Reparada en la rama `fix/security-ui-pending` de `tlania-security` (commit `b6c4bc5`, PR #15), con las pruebas `tests/sec_rules_modal_test.sh` y `tests/sec_spanish_notices_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-security #15](https://github.com/tlaniapbx/tlania-security/pull/15).

#### SEG-004 · baja · En `main`

- **Página:** Definir puertos, IPs bloqueadas, GeoIP KEY
- **Repositorio:** tlania-security
- **Pasos:** Eliminar un puerto; desbloquear una IP; abrir GeoIP KEY.
- **Observado:** Las confirmaciones salen en inglés (*Are you sure you wish to delete the port(s).?*, *…unban the record(s).?*). En GeoIP KEY hay texto mezclado (*License Key obtenida de maxmind.com*) y las erratas *obteber* y *aqui*.
- **Esperado:** Todo en español.
- **Evidencia:** [14-geoip-clave.png](../img/ui/seguridad/14-geoip-clave.png)
- **Causa:** Cadenas sin traducir o escritas a mano en el módulo.
- **Reparación:** Añadirlas al archivo de idioma `es` y corregir las erratas.
- **Estado:** Reparada en las ramas `fix/security-ui-pending` de `tlania-security` (commits `b6c4bc5`, `694b40e` y la fusión `fc75743` con la PR #14, PR #15), con las pruebas `tests/sec_rules_modal_test.sh` y `tests/sec_spanish_notices_test.php`: la confirmación para desbloquear dice «¿Seguro que desea desbloquear las direcciones marcadas?» y las de la lista blanca y de las reglas llevan «¿». Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-security #15](https://github.com/tlaniapbx/tlania-security/pull/15).

#### SEG-005 · media · En `main`

- **Página:** Fail2Ban > Administrador
- **Repositorio:** tlania-security + tlania-firstboot
- **Pasos:** Abrir la lista de cárceles.
- **Observado:** La lista blanca de fábrica solo tiene `127.0.0.1` y `::1`. La dirección del administrador no está protegida, y por eso F-001 lo bloqueaba. Regresión (Recorrido con el tema tlania (2026-12-06), R-01): tras instalar desde la ISO, los jails de Fail2Ban vuelven a quedar con `127.0.0.1 ::1`.
- **Esperado:** La dirección de administración debería poder protegerse con facilidad.
- **Evidencia:** [16-fail2ban-administrador.png](../img/ui/seguridad/16-fail2ban-administrador.png)
- **Causa:** Valor por defecto del módulo. Regresión: `fb_client localnets` solo corre en el postinst del paquete, que en la instalación desde la ISO se ejecuta sin red, y `tlania-firstboot` (`start_fail2ban`) no lo llama.
- **Reparación:** Documentarlo en el manual y valorar que el primer arranque pida una red de confianza. Regresión (R-01): que `start_fail2ban` de `tlania-firstboot` llame a `fb_client localnets` antes de arrancar fail2ban (ya lo recarga y cubre `sshd`); parche `R-01-tlania-firstboot-fail2ban-localnets.patch`. Prueba por agregar en `tests/`: con `fb_client` simulado, `start_fail2ban` lo llama con `localnets`; comprobar en una instalación desde la ISO.
- **Estado:** **En `main`**: [tlania-firstboot #18](https://github.com/tlaniapbx/tlania-firstboot/pull/18) (fusionado el 2026-12-06): `start_fail2ban` llama a `fb_client localnets` antes de arrancar Fail2Ban, con un límite de 60 s (`TLANIA_FB_CLIENT_TIMEOUT`) y un mensaje en el registro del sistema si falla. Verificada en la VM 110 (2026-12-06) con el paquete de la solicitud: 15 de 15 líneas `ignoreip` con la red local y 15 de 16 cárceles activas con ella (`roundcube-auth` no tiene línea en `jail.d/tlania.conf`). Antes: reparada con [tlania-security #17](https://github.com/tlaniapbx/tlania-security/pull/17) (decisión del 2026-12-04: «si agrega la red local»), que solo actuaba al instalar o actualizar el paquete.

#### SEG-006 · baja · En `main`

- **Página:** Mapa GeoIP
- **Repositorio:** tlania-security
- **Pasos:** Abrir la página sin clave de GeoIP.
- **Observado:** Panel vacío, sin mapa ni mensaje.
- **Esperado:** Un mensaje que diga que falta la clave o los datos de GeoIP.
- **Evidencia:** [15-geoip-mapa.png](../img/ui/seguridad/15-geoip-mapa.png)
- **Causa:** La página no comprueba que exista la base de datos de GeoIP.
- **Reparación:** Mostrar un aviso con el enlace a GeoIP KEY.
- **Estado:** Reparada en la rama `fix/security-ui-pending` de `tlania-security` (commit `b6c4bc5`, PR #15), con las pruebas `tests/sec_rules_modal_test.sh` y `tests/sec_spanish_notices_test.php`: sin la base de datos de GeoIP la página muestra un aviso. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-security #15](https://github.com/tlaniapbx/tlania-security/pull/15).

#### SEG-007 · baja · En `main`

- **Página:** Diálogo de reglas
- **Repositorio:** tlania-security
- **Pasos:** Abrir Nueva Regla.
- **Observado:** Los desplegables de Chosen (tráfico, interfaz, protocolo, acción) siguen claros sobre el diálogo oscuro. Es solo estético.
- **Esperado:** Desplegables con el tema oscuro.
- **Evidencia:** [06-regla-nueva.png](../img/ui/seguridad/06-regla-nueva.png)
- **Causa:** El estilo de Chosen no usa los tokens del tema.
- **Reparación:** Estilar `.chosen-container` y `.chosen-single` con los tokens.
- **Estado:** Reparada en la rama `fix/security-ui-pending` de `tlania-security` (commit `b6c4bc5`, PR #15), con las pruebas `tests/sec_rules_modal_test.sh` y `tests/sec_spanish_notices_test.php`: los desplegables de Chosen usan los colores del tema. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-04. **En `main`**: [tlania-security #15](https://github.com/tlaniapbx/tlania-security/pull/15).

#### SEG-008 · baja · No reproducible

- **Página:** Reglas del cortafuegos > Nueva Regla
- **Repositorio:** tlania-security
- **Pasos:** Elegir TCP y guardar enseguida.
- **Observado:** Una vez se guardó la regla con los puertos HTTP/HTTP en vez de CUALQUIERA.
- **Esperado:** Los puertos que muestra el formulario.
- **Evidencia:** 
- **Causa:** No se reprodujo: la base de datos guarda lo que envía el formulario (otra regla creada igual guardó `ANY`/`ANY`). Probable carrera de mi guion al rellenar el formulario mientras se cargaba la lista de puertos.
- **Reparación:** Comprobar si al elegir el protocolo la lista de puertos se rellena de forma asíncrona y cambia el valor elegido.
- **Estado:** no reproducible

#### SEG-009 · baja · En `main`

- **Página:** Fail2Ban > IPs Bloqueadas
- **Repositorio:** tlania-security
- **Pasos:** 1. Provocar un bloqueo (5 registros SIP con contraseña equivocada). 2. Abrir IPs Bloqueadas. 3. Marcar la IP y pulsar Desbloquear.
- **Observado:** La columna dice «Country» y la confirmación «Are you sure you wish to unban the record(s).?», en inglés.
- **Esperado:** Columna «País» y confirmación en español.
- **Evidencia:** `docs/capacitacion/img/pasos/f2b-01-bloqueada.png`
- **Causa:** `es.lang` traducía «Country» como «Country» y no tenía la cadena de la confirmación, que `deleteList` pasa por `_tr()`.
- **Reparación:** Agregar las dos cadenas a `es.lang` (y la confirmación a `en.lang`).
- **Estado:** **reparado en rama** `fix/security-fail2ban-spanish` (tlania-security, 808e479), con prueba en `tests/fb_banned_spanish_test.php`. Verificado en la central: «País» y «¿Seguro que desea desbloquear las direcciones marcadas?». Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-security #11](https://github.com/tlaniapbx/tlania-security/pull/11).

#### SEG-010 · media · En `main`

- **Página:** Usuarios Golpeo de Puertos
- **Repositorio:** tlania-security
- **Pasos:** 1. Autorizar al usuario admin para HTTPS. 2. Proteger la interfaz. 3. Tocar con la clave de admin antes de que admin vuelva a iniciar sesión.
- **Observado:** El toque se rechaza: `acl_user.md5_password` de admin sigue vacío hasta su siguiente inicio de sesión.
- **Esperado:** Que la autorización baste, o que la pantalla avise que el usuario debe entrar una vez o cambiar su clave.
- **Evidencia:** `acl.db` antes y después del inicio de sesión (longitud 0 → 32)
- **Causa:** `paloSantoACL::_storePassword` solo guarda `md5(password)` al iniciar sesión o cambiar la clave de un usuario ya autorizado; autorizar no puede calcularlo porque no conoce la clave.
- **Reparación:** Mostrar el aviso al autorizar (la guía ya lo explica).
- **Estado:** Reparada en la rama `fix/security-knock-authorize-notice` de `tlania-security` (commit `c7cc8ef`), con la prueba nueva `tests/portknock_authorize_notice_test.php`. Verificada en la central de laboratorio: con un usuario autorizado sin clave, la lista muestra el aviso con su nombre. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`). **En `main`**: [tlania-security #12](https://github.com/tlaniapbx/tlania-security/pull/12).

#### SEG-011 · media · En `main`

- **Página:** Cliente de ejemplo del golpeo de puertos
- **Repositorio:** tlania-security
- **Pasos:** 1. Compilar `/usr/src/portknock-client-sample/portknock-client.go`. 2. Tocar desde una computadora de la red local.
- **Observado:** El cliente obtiene su dirección de `http://checkip.dyndns.com/` (la IP pública) y la pone en el paquete; el validador exige que sea la dirección de origen, así que en la red local el toque se rechaza. Además consulta un servicio externo.
- **Esperado:** Un cliente que use la dirección local de salida, o que permita indicarla, sin servicios externos.
- **Evidencia:** `setup/usr/src/portknock-client-sample/portknock-client.go` líneas 37-56; `tlania-portknock-validate`: `$ipFuente !== $params[1]`
- **Causa:** Diseño heredado para tocar desde internet.
- **Reparación:** Opción `-ip` y, por omisión, la dirección local del socket hacia el servidor. Probado con un cliente equivalente: el toque desde la LAN abrió HTTPS.
- **Estado:** Reparada en la rama `fix/security-knock-client-local-ip` de `tlania-security` (commits `f5af06f`, `868b91d` y `4e0ea54`): opción `-ip` y, por omisión, la dirección local del socket; ya no consulta `checkip.dyndns.com`. Pruebas nuevas `tests/portknock_client_test.sh` y `portknock-client_test.go` (descifran el paquete como el validador). El toque real con este cliente no se repitió en la central, porque exige activar el golpeo de puertos en una interfaz; el cliente equivalente sí abrió HTTPS desde la LAN. Verificada de nuevo el 2026-12-04 en la segunda central de laboratorio (VM 110, alpha.4 reinstalada desde la ISO, con paquetes de laboratorio `+lab1`): solo el código instalado, sin un toque real. **En `main`**: [tlania-security #13](https://github.com/tlaniapbx/tlania-security/pull/13).

#### SEG-012 · baja · En `main`

- **Página:** Fail2Ban > IPs Bloqueadas
- **Repositorio:** tlania-security
- **Pasos:** 1. Abrir IPs Bloqueadas. 2. Leer la nota al pie de la tabla.
- **Observado:** La nota «Geolocation data provided either by…» sale en inglés.
- **Esperado:** La nota en español.
- **Evidencia:** Segunda central de laboratorio (VM 110, alpha.4, 2026-12-04); sin imagen.
- **Causa:** `modules/sec_fb_banned/index.php` escribía la nota sin pasarla por `_tr()`.
- **Reparación:** Pasar la nota por `_tr()` y agregarla a `es.lang` y `en.lang`.
- **Estado:** Reparada en la rama `fix/security-geoip-note-spanish` de `tlania-security` (commit `9a0d08d`, PR #14, apilada sobre la PR #11), con la comprobación nueva en `tests/fb_banned_spanish_test.php`. Verificada en la segunda central de laboratorio (VM 110). **En `main`**: [tlania-security #14](https://github.com/tlaniapbx/tlania-security/pull/14).

#### SEG-013 · media · En `main`

- **Página:** Auditoría (`menu=sec_accessaudit`) (QA-002)
- **Repositorio:** tlania-security
- **Pasos:** 1. Iniciar sesión como administrador. 2. Abrir Seguridad › Auditoría.
- **Observado:** La columna Tipo (`LOGIN`, `NAVIGATION`) y todos los mensajes salen en inglés: «Web Interface login successful. Accepted password for admin from …», «User admin visited "PBX >> Configuración PBX" from …».
- **Esperado:** Tipos y mensajes en español.
- **Evidencia:** [qa-002-auditoria-ingles.png](../img/ui/seguridad/fallas/qa-002-auditoria-ingles.png). Después: [qa-002-auditoria-despues.png](../img/ui/seguridad/fallas/qa-002-auditoria-despues.png)
- **Causa:** Sin confirmar: las cadenas las genera el registro de acceso; si las produce `acl`, el responsable es `tlania-framework`.
- **Reparación:** Traducir los tipos y los mensajes de auditoría.
- **Estado:** Reparada (REGRESIÓN-2 de la segunda ronda de QA del 2026-12-04): el tipo «PBX» de la Auditoría se traduce («El usuario %s aplicó cambios desde %s.») con el formato `User %s applied changes from %s.` en `translateAuditEntry()`; `audit.log` no cambia. Prueba nueva en `tests/` de `tlania-security`. **En `main`**: [tlania-security #24](https://github.com/tlaniapbx/tlania-security/pull/24). **Antes:** Reparada en la rama `fix/qa-dec04-ui` de `tlania-security` (commit `9069e73a`): la página traduce al mostrarlos el tipo y los mensajes conocidos; `audit.log` no cambia, porque Fail2Ban lo lee en inglés. Prueba: `tests/sec_accessaudit_spanish_test.php`. Comprobada en la segunda central de laboratorio (VM 110) el 2026-12-04; la imagen *después* es de esa central. Queda la fecha en inglés: SEG-014. **En `main`**: [tlania-security #21](https://github.com/tlaniapbx/tlania-security/pull/21).

#### SEG-014 · baja · En `main`

- **Página:** Auditoría (`menu=sec_accessaudit`), columna Fecha
- **Repositorio:** tlania-security
- **Pasos:** 1. Iniciar sesión como administrador. 2. Abrir Seguridad › Auditoría.
- **Observado:** La columna Fecha muestra el mes en inglés: «Dec 04».
- **Esperado:** El mes en español («dic 04»), como el campo de fecha de los filtros (REP-005).
- **Evidencia:** [qa-002-auditoria-despues.png](../img/ui/seguridad/fallas/qa-002-auditoria-despues.png)
- **Causa:** Sin confirmar: la fecha se toma tal como la escribe `audit.log` y no se traduce al mostrarla.
- **Reparación:** Mostrar el mes en el idioma activo, igual que los tipos y mensajes de SEG-013.
- **Estado:** Reparada: [tlania-security #22](https://github.com/tlaniapbx/tlania-security/pull/22) (`fix/seg-014-audit-month-es`); la columna Fecha muestra el mes en español («dic 04») al mostrarla y en la exportación, y `audit.log` no cambia (fail2ban lo lee en inglés). Prueba `tests/sec_accessaudit_spanish_test.php` (40/0) y comprobación en la central de laboratorio. **En `main`.**

#### SEG-015 · media · En `main`

- **Página:** Mapa GeoIP (`index.php?menu=sec_geoip_map`) (QA ronda 2, NUEVA-1)
- **Repositorio:** tlania-framework + tlania-security
- **Pasos:** 1. Entrar como administrador. 2. Abrir Seguridad › Cortafuegos › Mapa GeoIP. 3. Esperar a que cargue. Tema oscuro y claro, 1366 px.
- **Observado:** El panel mide unos 70 px y está vacío. El mapa sí se dibuja (176 regiones, `#chartdiv` de 1165x780) pero con `position:absolute` dentro de `div.neo-module-content`, que mide 0 px y recorta el contenido; los botones de zoom quedan fuera de la vista. La base GeoIP existe (`/usr/share/GeoIP/GeoIP.dat`), así que no es el caso del aviso de SEG-006.
- **Esperado:** El mapa a la vista con su leyenda «Atacantes bloqueados por Fail2ban».
- **Evidencia:** [qa2-seg-015-geoip-mapa-oscuro.png](../img/ui/seguridad/fallas/qa2-seg-015-geoip-mapa-oscuro.png), [qa2-seg-015-geoip-mapa-claro.png](../img/ui/seguridad/fallas/qa2-seg-015-geoip-mapa-claro.png)
- **Causa:** `tlania-security/modules/sec_geoip_map/themes/default/css/geo.css:1` (`#chartdiv` absoluto) y `tlania-framework/framework/html/themes/tania3/content.css:113` (`div.neo-module-content` con el desbordamiento oculto).
- **Reparación:** Dar altura al contenedor del mapa (o quitar `position:absolute`) y comprobar que `div.neo-module-content` no lo recorte.
- **Estado:** Reparada (QA ronda 2, NUEVA-1): el fondo y el mapa van dentro de `div.tlania-geomap` (relativo, en flujo, `min-height: 400px`), así que `div.neo-module-content` ya no mide 0 px ni recorta el mapa. Prueba `tests/sec_geoip_map_layout_test.php`. **En `main`**: [tlania-security #24](https://github.com/tlaniapbx/tlania-security/pull/24).

#### SEG-016 · baja · En `main`

- **Página:** Reglas del cortafuegos (`index.php?menu=sec_rules`; también `sec_firewall` y `security`) (QA ronda 2, NUEVA-3)
- **Repositorio:** tlania-security
- **Pasos:** 1. Abrir Seguridad › Cortafuegos › Reglas del Cortafuegos. 2. Mirar la tabla GeoIP. Tema oscuro y claro, 1366 px.
- **Observado:** La tabla sin datos muestra el texto por omisión de DataTables en inglés, «No data available in table», mientras la tabla de reglas está en español.
- **Esperado:** «Ningún registro coincide con el criterio de filtrado seleccionado» o un texto propio en español.
- **Evidencia:** [qa2-seg-016-geoip-tabla-vacia.png](../img/ui/seguridad/fallas/qa2-seg-016-geoip-tabla-vacia.png)
- **Causa:** `tlania-security/modules/sec_rules/themes/default/js/dataTables.1.min.js:161` (`sEmptyTable`); a la tabla le falta la opción `language`.
- **Reparación:** Pasar a la tabla GeoIP la opción `language` que ya usa la tabla de reglas.
- **Estado:** Reparada (QA ronda 2, NUEVA-3): ambas tablas de Reglas del cortafuegos reciben la opción `language` (función `dtLanguage()`), de modo que la tabla GeoIP vacía ya no dice «No data available in table». **En `main`**: [tlania-security #24](https://github.com/tlaniapbx/tlania-security/pull/24).

#### SEG-017 · media · En `main`

- **Página:** Mapa GeoIP (`index.php?menu=sec_geoip_map`): botones de zoom y de inicio (QA ronda 3, 2026-12-05, TEM-002)
- **Repositorio:** tlania-security
- **Pasos:** 1. Abrir Seguridad › Cortafuegos › Mapa GeoIP. 2. Mirar los botones de acercar, alejar e inicio del mapa. Cualquier tema en modo claro, 1366 y 390 px.
- **Observado:** Los botones de zoom (`.jvm-zoom-btn`) son casi del mismo color que el fondo: texto `rgb(33,21,47)` sobre `rgb(41,41,41)`, 1.19:1 en *tania*, y 1.08:1 en *tania2* y *tania3*. Casi no se ven.
- **Esperado:** Botones visibles, con contraste de al menos 3:1 (componente de interfaz) y su símbolo a 4.5:1.
- **Evidencia:** [qa3-seg-017-geoip-zoom-tania-claro.png](../img/ui/seguridad/fallas/qa3-seg-017-geoip-zoom-tania-claro.png), [qa3-seg-017-geoip-zoom-tania2-claro.png](../img/ui/seguridad/fallas/qa3-seg-017-geoip-zoom-tania2-claro.png).
- **Causa:** `tlania-security/modules/sec_geoip_map/themes/default/vendor/jsvectormap/jsvectormap.min.css` (`.jvm-zoom-btn`): sin regla del tema claro en `themes/default/css/`.
- **Reparación:** Dar a `.jvm-zoom-btn` fondo y color de los tokens del tema (claro y oscuro).
- **Estado:** Reparada (QA ronda 3, TEM-002): `#chartdiv .jvm-zoom-btn { color: #fff; }` en `themes/default/css/geo.css`, porque el tema aplica `.main-content div{color:inherit}`. Prueba `tests/sec_geoip_zoom_contrast_test.sh`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlania-security #29](https://github.com/tlaniapbx/tlania-security/pull/29).

#### SEG-018 · media · En `main`

- **Página:** Auditoría de acceso (`index.php?menu=sec_accessaudit`): bloque `PRE` (QA ronda 3, 2026-12-05, TEM-003)
- **Repositorio:** tlania-security
- **Pasos:** 1. Abrir Seguridad › Auditoría de acceso. 2. Mirar el bloque de texto con el registro. Temas *tania* y *tania2* en modo claro, 1366 y 390 px.
- **Observado:** El bloque `PRE` usa texto casi igual a su fondo: 1.22:1 en *tania* (`rgb(33,21,47)` sobre `rgb(51,31,88)`) y 1.05:1 en *tania2* (`rgb(19,38,42)` sobre `rgb(12,34,43)`). El contenido es ilegible.
- **Esperado:** Texto legible, de al menos 4.5:1.
- **Evidencia:** [qa3-seg-018-accessaudit-tania-claro.png](../img/ui/seguridad/fallas/qa3-seg-018-accessaudit-tania-claro.png), [qa3-seg-018-accessaudit-tania2-claro.png](../img/ui/seguridad/fallas/qa3-seg-018-accessaudit-tania2-claro.png).
- **Causa:** `tlania-framework/framework/html/themes/tania/css/tania.css` (y *tania2*): el fondo del `PRE` era oscuro y el texto tomaba el color del tema claro; la causa estaba en el tema, no en `tlania-security`.
- **Reparación:** Fijar para el `PRE` un par de colores de contraste suficiente en ambos modos.
- **Estado:** Reparada (QA ronda 3): el fondo del `PRE` usa `var(--tl-sidebar)` en *tania* y *tania2* (`tania.css`). Prueba `tests/theme_parity_contrast_test.php`. Verificada en la segunda central de laboratorio (VM 110) el 2026-12-05. **En `main`**: [tlania-framework #41](https://github.com/tlaniapbx/tlania-framework/pull/41).

#### SEG-019 · baja · En `main`

- **Página:** Fail2Ban (`menu=sec_fb_admin`): interruptores con «On» fijo en inglés (Validación de beta.1 (2026-12-05))
- **Repositorio:** tlania-security
- **Pasos:** 1. Abrir Seguridad › Fail2Ban › Administrador. 2. Mirar las etiquetas de los interruptores.
- **Observado:** Las etiquetas dicen «On» en inglés.
- **Esperado:** «Sí» en español.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05).
- **Causa:** `modules/sec_fb_admin/themes/default/js/fb_allowed.js:3` y `remote.js:16`, `24` y `33` fijan `labelOn: "On"`.
- **Reparación:** Tomar las etiquetas del catálogo, como se hizo en Canal Beta.
- **Estado:** Reparada (validación beta.1): se quitaron de Fail2Ban › Administrador y › IP bloqueadas las copias de `fb_allowed.js` y `remote.js` que fijaban «On» en inglés; pruebas `tests/fb_admin_switch_labels_test.php` y `tests/fb_banned_switch_labels_test.php`. Verificada en la segunda central de laboratorio (VM 110, lote 1 de PR, 2026-12-05): ambas páginas cargan sin errores. **En `main`**: [tlania-security #31](https://github.com/tlaniapbx/tlania-security/pull/31).

#### SEG-020 · media · Reparada en rama

- **Página:** Manual 09: una regla nueva del cortafuegos «tiene efecto de inmediato» (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Seguridad › Cortafuegos › Reglas. 2. Crear una regla y pulsar «Guardar». 3. Mirar `nft list table inet tlania`.
- **Observado:** La regla aparece en la tabla de la página, pero no en nftables hasta pulsar «Aplicar Cambios»; entonces queda justo antes del `reject` de su cadena.
- **Esperado:** El manual dice que hace falta «Aplicar Cambios».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** `modules/sec_rules/index.php` de `tlania-security`: «Guardar» solo escribe la regla en la base (`saveRule`/`updateRule`); `activateRules` corre solo con «Aplicar Cambios». Comportamiento heredado y correcto.
- **Reparación:** Corregir el manual 09.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: el manual 09 dice que la regla nueva o modificada (y el cambio de orden o el borrado) tiene efecto al pulsar «Aplicar Cambios».

#### SEG-021 · baja · Reparada en rama

- **Página:** Manual 10: perfiles de AppArmor en modo enforce (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. En la central, ejecutar `aa-status` y `ps -eZ`.
- **Observado:** 9 perfiles en modo enforce (`man`, `chronyd`, `kea-dhcp4`, `kea-lfc`, `lsb_release`, `nvidia_modprobe` y subperfiles) y `chronyd` confinado (2 procesos); el manual decía 3 perfiles, «0 processes have profiles defined» y ningún proceso confinado.
- **Esperado:** El manual describe lo que muestra una central instalada desde la ISO.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** El manual se escribió con una prueba de viabilidad sobre Debian 13 sin los paquetes de hora y DHCP que trae la ISO. Ningún servicio de Tlania está confinado.
- **Reparación:** Actualizar el manual 10 con los valores de la ISO.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: el manual 10 dice que algunos programas de Debian (como `chronyd`) tienen perfil en enforce, da los valores medidos en la ISO de la beta.1 y quita «0 processes have profiles defined»; `TRACE.md` actualizado.

#### SEG-022 · baja · Reparada en rama

- **Página:** Manual 15: GeoIP «necesita los datos de MaxMind» (Validación del manual en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Comparar la fila GeoIP de `15-limites-conocidos.md` con la sección GeoIP de `09-firewall-fail2ban-portknock.md`. 2. En la central sin clave de MaxMind, ejecutar `systemctl start tlania-geoip-update.service`.
- **Observado:** Sin clave, la central descarga la base de DB-IP y carga los países; el manual 15 decía que hacía falta la clave gratuita de MaxMind y que sin ella se omitían las reglas por país.
- **Esperado:** El manual 15 coincide con el 09 y con el paquete.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual 01-15).
- **Causa:** `tlania-geoip` (`geoip-update`) usa DB-IP cuando no hay `LICENSE_KEY`; la fila del manual 15 era anterior a ese cambio.
- **Reparación:** Corregir la fila del manual 15 y enlazar la sección GeoIP del 09.
- **Estado:** Reparada en rama `docs/t3-block1-manual` de `tlania-docs`: la fila GeoIP del manual 15 explica DB-IP sin clave y MaxMind con clave, y enlaza el capítulo 09.

#### SEG-023 · baja · Reparada en rama

- **Página:** Auditoría y Claves débiles: filtros
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Seguridad › Auditoría › Mostrar Filtro. 2. Abrir Claves débiles › Mostrar Filtro.
- **Observado:** El manual dice que Auditoría filtra por fecha, tipo y usuario y que el filtro de Claves débiles «funciona igual». Auditoría solo tiene Fecha y Cadena de Búsqueda; Claves débiles solo filtra por extensión y no revisa usuarios, solo dispositivos SIP e IAX.
- **Esperado:** El manual describe los filtros que existen.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Texto del manual escrito antes de revisar los filtros.
- **Reparación:** Corregir las descripciones.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 10 describe los filtros reales.

#### SEG-024 · baja · Reparada en rama

- **Página:** Fail2Ban: «jaula» y «Modificar»
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Seguridad › Fail2Ban › Administrador › Ver. 2. Pulsar Modificar y después Guardar.
- **Observado:** El manual usa «cárcel» y dice que «Modificar» guarda; la pantalla usa «jaula» y «Modificar» abre la edición, donde «Guardar» graba («Modificado correctamente») y «Cancelar» descarta. La prueba de la VM solo abrió «Ver», y los campos deshabilitados se ven como editables en el tema (observación del tema de `tlania-framework`, no es una falla a reparar ahora). No hay falla del producto.
- **Esperado:** El manual usa «jaula» y el flujo Modificar, Guardar o Cancelar.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Texto del manual.
- **Reparación:** Corregir los términos y el flujo.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 10 dice «jaula» y describe Modificar, Guardar y Cancelar. Prueba del flujo: [tlania-security #32](https://github.com/tlaniapbx/tlania-security/pull/32).

#### SEG-025 · baja · Reparada en rama

- **Página:** Manual 10 (Seguridad): registro «usted»
- **Repositorio:** tlania-docs
- **Pasos:** 1. Leer `docs/manual/ui/10-seguridad.md`.
- **Observado:** Varias frases usan «tú» («reconoces», «usa el filtro», «avanzas», «hazlo», «administras»).
- **Esperado:** Registro de «usted» en todo el capítulo (es-MX).
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido del manual).
- **Causa:** Redacción del capítulo.
- **Reparación:** Pasar las frases a «usted».
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el capítulo 10 usa «usted».

#### SEG-026 · baja · Reparada en rama

- **Página:** Golpeo de puertos: descripción
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Seguridad › Cortafuegos › Interfaces Golpeo de Puertos y Usuarios Golpeo de Puertos › Autorizar nuevo usuario.
- **Observado:** El manual dice que se «toca una secuencia previa» y que solo aparecen los usuarios sin autorización; el producto usa un toque cifrado con usuario y clave y la lista incluye a todos los usuarios.
- **Esperado:** El manual describe el toque cifrado y la lista completa.
- **Evidencia:** Sin imagen (revisión estática del manual contra `origin/main` de los repositorios, 2026-12-05).
- **Causa:** Descripción anterior al diseño actual de `tlania-portknock`.
- **Reparación:** Corregir las dos frases.
- **Estado:** Reparada en rama `docs/t3-block2-manual` de `tlania-docs`: el manual 10 las corrige.

#### SEG-027 · baja · Reparada en rama

- **Página:** Reglas del cortafuegos: texto de la guía y del manual 10 (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-docs
- **Pasos:** 1. Abrir Seguridad › Cortafuegos › Reglas del Cortafuegos. 2. Crear una regla y pulsar «Guardar». 3. Comparar con la guía de capacitación, 13-seguridad/03.
- **Observado:** La guía no menciona «Aplicar Cambios» y aún remitía a SEG-001 y SEG-002 como no instaladas; la regla guardada no entra al cortafuegos hasta pulsar «Aplicar Cambios». El manual 10 tampoco lo decía.
- **Esperado:** Las páginas dicen que los cambios de reglas se aplican con «Aplicar Cambios».
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; recorrido de la guía).
- **Causa:** Texto de la guía y del manual; el comportamiento es el heredado (SEG-020).
- **Reparación:** Explicar «Aplicar Cambios» en la guía y en el manual 10 y quitar la nota de SEG-001 y SEG-002, ya en `main`.
- **Estado:** Reparada en rama `docs/guia-walk2-fixes` de `tlania-docs`: la guía 13-seguridad/03 y el manual 10 dicen que la regla nueva o modificada, el orden, el interruptor y el borrado se aplican con «Aplicar Cambios»; se quitó la nota de SEG-001 y SEG-002.

#### SEG-028 · baja · En `main`

- **Página:** Cortafuegos › Nueva regla, protocolo GeoIP (`index.php?menu=sec_rules`) (Validación de la guía en beta.1 (2026-12-05))
- **Repositorio:** tlania-security
- **Pasos:** 1. Abrir Seguridad › Cortafuegos › Reglas del Cortafuegos. 2. Pulsar Nueva regla. 3. Elegir el protocolo GeoIP y abrir la lista de continentes y países.
- **Observado:** Los continentes y países salen en inglés (Africa, Algeria…).
- **Esperado:** Los nombres en español.
- **Evidencia:** Sin imagen (segunda central de laboratorio, VM 110, ISO de laboratorio de beta.1, 2026-12-05; cierre del recorrido).
- **Causa:** `tlania-security`: la lista usa los nombres de la base GeoIP, sin traducir.
- **Reparación:** Traducir los nombres de continentes y países.
- **Estado:** Reparada (validación beta.1): en Cortafuegos › Nueva regla › GeoIP los continentes y los países salen en español, agrupados por continente y ordenados sin acentos. Verificada en la VM 110 (lote 10, 2026-12-05) guardando y borrando una regla de prueba; no se pulsó «Aplicar Cambios». La interfaz en inglés no se verificó. **En `main`**: [tlania-security #33](https://github.com/tlaniapbx/tlania-security/pull/33) (fusión `0309d27b`).
