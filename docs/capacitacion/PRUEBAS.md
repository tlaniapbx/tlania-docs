<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Matriz de pruebas de la guía (Tlania 0.1.0-beta.1)

Recorrido de la guía completa sobre Tlania 0.1.0-beta.1, el **2026-12-11**, en cuatro máquinas
virtuales instaladas ese día desde la ISO beta.1, sin otros cambios. Cada página de la guía se siguió
paso a paso; lo que la guía decía distinto de la pantalla se corrigió en la guía, y los defectos del
programa se repararon (sección 3) o quedaron anotados en la página como aviso.

Resultados:

- **funciona**: la pantalla y el resultado coinciden con la guía;
- **con nota**: funciona, con una diferencia menor que la página ya explica;
- **falla**: no funciona como dice la guía en la beta.1 (error de la guía, ya corregido en el texto,
  o defecto del programa, con su aviso en la página);
- **no probado**: no se pudo probar, con el motivo.

Las máquinas del recorrido no tienen tarjeta analógica ni teléfonos de verdad: las llamadas se
hicieron con teléfonos de software (baresip) y con llamadas generadas desde la consola. Lo que
necesita una línea analógica, un teléfono con teclado o un micrófono queda **no probado**.

## 1. Resultado por capítulo

Número de funciones revisadas en cada capítulo.

| Capítulo | Funciona | Con nota | Falla | No probado | Lo principal |
|---|---|---|---|---|---|
| [Antes de empezar](00-antes-de-empezar/00-antes-de-empezar.md) | 5 | 0 | 0 | 1 | Datos de la oficina de ejemplo: no probado (son datos ficticios) |
| [Instalación](01-instalacion/00-instalacion.md) | 4 | 3 | 1 | 12 | Instalación desatendida: 28 min (la guía decía 13; ahora da un rango). Las ventanas interactivas no aparecen en ese modo: no probado |
| [Primer arranque](02-primer-arranque/00-primer-arranque.md) | 2 | 5 | 0 | 6 | Con archivo de respuestas los diálogos salen como texto de consola; menos de 8 min |
| [Interfaz web](03-interfaz-web/00-interfaz-web.md) | 9 | 3 | 0 | 3 | Ejemplo de Ctrl+K corregido; ventana «Cambiar clave» sin estilo (reparada) |
| [PBX: primeros pasos](04-pbx-primeros-pasos/00-pbx-primeros-pasos.md) | 5 | 4 | 0 | 0 | Barra de botones bajo el borde y ayuda «?» poco legible (reparadas) |
| [Extensiones](05-extensiones/00-extensiones.md) | 17 | 11 | 0 | 4 | Reinicio de teléfonos: solo cinco marcas; aviso del lote ahora en verde |
| [Llamadas entrantes](07-llamadas-entrantes/00-llamadas-entrantes.md) | 34 | 10 | 1 | 7 | Superfecta ya en español; barra de botones (reparada) |
| [Llamadas salientes](08-llamadas-salientes/00-llamadas-salientes.md) | 15 | 4 | 2 | 4 | `9_outside` nace sin troncal a propósito (error de la guía, corregido) |
| [Línea analógica](09-linea-analogica/00-linea-analogica.md) | — | — | — | todas | No probado: VM con la tarjeta ocupada (la única del laboratorio con tarjeta analógica estaba en uso por otro trabajo) |
| [Funciones](10-funciones/00-funciones.md) | 36 | 23 | 3 | 6 | Texto a voz: la pantalla es «Mensajes de voz sintetizada» con Piper (guía reescrita) |
| [Ajustes avanzados](11-ajustes-avanzados/00-ajustes-avanzados.md) | 10 | 6 | 1 | 0 | Configuración PJSIP: Enviar borra los ajustes (reparada; aviso para la beta.1) |
| [Sistema](12-sistema/00-sistema.md) | 32 | 10 | 0 | 4 | Respaldar y restaurar de punta a punta; notas de la alpha retiradas |
| [Seguridad](13-seguridad/00-seguridad.md) | 18 | 9 | 2 | 5 | Puertos de las reglas nuevas en HTTP y jaula `cyrus` inexistente (reparadas); GeoIP descarga en las primeras 4 h |
| [Correo electrónico](14-correo/00-correo.md) | 9 | 7 | 0 | 1 | Gráfica por hora vacía sin tráfico SMTP; fecha de vacaciones y antispam (reparadas) |
| [Agenda](15-agenda/00-agenda.md) | 5 | 2 | 2 | 2 | Recordatorio por llamada y validación de la libreta (reparados) |
| [Reportes](16-reportes/00-reportes.md) | 7 | 5 | 0 | 2 | Notas de la alpha retiradas; tarifas sin troncal habilitada: no probado |
| [Extras](17-extras/00-extras.md) | 1 | 0 | 0 | 0 | El menú Extras ya no aparece, como dice la página |
| [Uso diario](18-uso-diario/00-uso-diario.md) | 23 | 9 | 2 | 2 | Duración del CDR y contadores del Panel del operador (reparados) |
| [Recetas](19-recetas/00-recetas.md) | 29 | 7 | 0 | 7 | IVR, cola, Sígueme, horario, buzón al correo y respaldo, de punta a punta |
| [Si algo falla](20-si-algo-falla/00-si-algo-falla.md) | 22 | 6 | 4 | 4 | Asterisk-Cli ahora solo admite comandos de consulta (guía corregida) |
| [README](README.md) | 4 | 1 | 0 | 0 | Los enlaces de la guía existen y llevan a la página correcta |

## 2. Pruebas de funcionamiento

Las pruebas de punta a punta de la guía, con su resultado en la beta.1. «Última prueba con llamada
real» indica, cuando la beta.1 no se pudo probar, cuándo pasó la prueba en una versión anterior.

| # | Prueba | Resultado (beta.1) | Nota |
|---|---|---|---|
| 1 | Instalación desde la ISO | con nota | Desatendida, 28 min con el servidor de máquinas virtuales cargado; ventanas interactivas no vistas |
| 2 | Primer arranque: contraseñas, idioma y dirección web | con nota | Con archivo de respuestas; la central quedó en marcha en menos de 8 min |
| 3 | Aviso de certificado y entrada a la interfaz web | funciona | |
| 4 | Cambiar la clave de admin desde el menú del usuario | con nota | Funciona; la ventana sale sin el estilo de la interfaz (reparada, ver sección 3) |
| 5 | Cerrar sesión y volver con «Atrás» | funciona | Pide otra vez el inicio de sesión |
| 6 | Extensión PJSIP registrada en un teléfono de software | funciona | Registradas con baresip |
| 7 | Extensión WebRTC: hablar desde el navegador | no probado | Sin micrófono; el puerto WebSocket responde. Última prueba con llamada real: alpha.4, 2026-12-04 |
| 8 | Llamada interna entre dos extensiones | funciona | Con baresip, contestada y en el CDR |
| 9 | Troncal DAHDi de la línea analógica | no probado | VM con la tarjeta ocupada. Última prueba: alpha.4, 2026-12-03 |
| 10 | Llamada saliente por la línea analógica | no probado | VM con la tarjeta ocupada. Última prueba: alpha.4, 2026-12-03 |
| 11 | Llamada entrante por la línea analógica | no probado | VM con la tarjeta ocupada |
| 12 | IVR «Menú principal» | funciona | Teclas 1, 2 y 0 llevan a la extensión, la cola y el grupo |
| 13 | Condición horaria «Horario de oficina» | funciona | |
| 14 | Grupo de timbrado «Sonar todos» | funciona | Sonaron las dos extensiones del grupo |
| 15 | Cola «Soporte» con música de espera | con nota | La llamada espera en la cola con la música asignada; el audio no se escuchó |
| 16 | Correo de voz: dejar y escuchar un mensaje | funciona | |
| 17 | Correo de voz enviado por correo electrónico | funciona | Aviso en español con el audio adjunto |
| 18 | Sala de conferencia con PIN | funciona | PIN de usuario y de administración entran; PIN equivocado rechazado |
| 19 | Grabación de llamadas con `*1` y su escucha | funciona | |
| 20 | Reporte de llamadas (CDR) | con nota | La duración queda oculta tras el «+» y no sale en el CSV (reparada) |
| 21 | Códigos de función | con nota | `*78`/`*79`, `*72`/`*73`, `*98` y `*68` funcionan; `**`, `##` y `*8` necesitan teléfono: no probado |
| 22 | Transferencia de llamadas | no probado | Necesita teléfono con teclado. Última prueba: alpha.4, 2026-12-04 |
| 23 | Lista de bloqueo | con nota | El número entra en la lista; la llamada con ese número no se pudo simular |
| 24 | Conjunto de PIN para llamadas salientes | con nota | Se crea y se asigna a la ruta; marcar el PIN necesita teléfono |
| 25 | Sígueme | funciona | |
| 26 | Eco de la línea analógica (`fxotune`) | funciona | Canal 3 en unos 50 segundos: los valores de fábrica ya eran los mejores. Con Asterisk usando la tarjeta, `fxotune` dice «Device or resource busy» |
| 27 | Panel del operador | funciona | Contadores y llamada en curso correctos (reparados; imagen retomada) |
| 28 | Agenda y calendario | con nota | Eventos y contactos sí; el recordatorio por llamada falla y la libreta pierde el apellido tras un error (reparados) |
| 29 | Servidor de correo: cuentas y correo web | funciona | La cuota es obligatoria al crear la cuenta |
| 30 | Respaldo y restauración | funciona | La extensión borrada volvió al restaurar |
| 31 | Cortafuegos, Fail2ban y golpeo de puertos | con nota | Reglas nuevas con los puertos en HTTP (reparada); el bloqueo real y el golpeo de puertos no se probaron (cortarían el acceso) |
| 32 | Cambio de parámetros de red | no probado | No se cambió la red; el campo Host ya llega con el nombre completo |
| 33 | Reinicio y apagado desde la interfaz | con nota | La pantalla y sus opciones son correctas; no se apagó la central |
| 34 | Extensión analógica (puerto FXS) | no disponible | La tarjeta del laboratorio no tiene puertos FXS |
| 35 | Nombre de ruta saliente con espacios | funciona | Se rechaza, como dice la guía: los nombres llevan solo letras, números, `_` y `-` |
| 36 | Zona de tonos de la línea analógica | funciona | Una instalación nueva ya nace con los tonos de México |
| 37 | Idioma de Texto a Voz en un anuncio nuevo | funciona | Propone español |
| 38 | Categoría propia de música en espera con un audio subido | funciona | |
| 39 | Interruptor día/noche «Cierre manual» con `*280` | funciona | |
| 40 | Grupo de voceo | con nota | El grupo llama a cada teléfono; el audio por el altavoz no se oyó |
| 41 | Llamada saliente por troncal SIP hacia la pasarela | no probado | Sin pasarela en este recorrido. Última prueba: 2026-12-04 |
| 42 | Colgar desde el número externo por la pasarela | no probado | Configuración de la pasarela, no de Tlania. Última prueba: 2026-12-04 |
| 43 | Mensaje de voz sintetizada (Piper) | funciona | Nueva en la beta.1: genera el audio y lo registra como grabación del sistema |

## 3. Defectos reparados el 2026-12-11

Defectos del programa encontrados en este recorrido y reparados el mismo día. Cada reparación se
probó primero en una de las máquinas virtuales y ya está en la rama `main` de su repositorio; llegan
con la versión siguiente a la beta.1. Mientras tanto, la página de la guía avisa qué hacer en la
beta.1.

| Defecto | Página de la guía | PR |
|---|---|---|
| Configuración PJSIP: Enviar deja la página en blanco y borra los ajustes | [Configuración PJSIP](11-ajustes-avanzados/02-configuracion-pjsip.md) | tlaniaPBX#115 |
| Superfecta: «Testear todos los esquemas CID» cambia «Activar intercepción SPAM» | [Superfecta CID](07-llamadas-entrantes/18-cid-superfecta.md) | tlaniaPBX#116 |
| Destinos personalizados: un destino ya usado se rechaza sin aviso | [Destinos personalizados](10-funciones/13-destinos-personalizados.md) | tlaniaPBX#117 |
| Grabaciones del sistema: audio que queda al borrar y botón «Delete» en inglés | [Grabaciones del sistema](07-llamadas-entrantes/05-grabaciones-del-sistema.md) | tlaniaPBX#118 |
| Directorio 411: no encuentra nombres con acentos, Ñ, guion o apóstrofo | [Agenda telefónica de Asterisk](10-funciones/17-agenda-telefonica-de-asterisk.md) | tlaniaPBX#119 |
| Encabezados verde sobre verde y ayuda «?» poco legible | [Configuración de extensiones](05-extensiones/05-configuracion-de-extensiones.md) | tlaniaPBX#120 |
| Ayuda de Rutas dinámicas en italiano | [Rutas dinámicas](07-llamadas-entrantes/14-rutas-dinamicas.md) | tlaniaPBX#121 |
| DIDs y Extensiones a granel: no aparece «Aplicar Cambios» | [DIDs a granel](10-funciones/18-dids-a-granel.md) | tlaniaPBX#122 |
| Barra Enviar/Restaurar/Volver bajo el borde en formularios largos | [La pantalla de Configuración PBX](04-pbx-primeros-pasos/02-la-pantalla-de-configuracion-pbx.md) | tlaniaPBX#123 |
| Ventana «Cambiar clave de Tlania» sin estilo | [Salir](03-interfaz-web/04-salir.md) | tlania-framework#65 |
| Libreta de direcciones: el apellido desaparece tras un error de validación | [Libreta de direcciones](15-agenda/02-libreta-de-direcciones.md) | tlania-agenda#26 |
| Calendario: el recordatorio por llamada no se puede guardar | [Calendario](15-agenda/01-calendario.md) | tlania-agenda#27 |
| Reporte CDR: duración oculta y CSV sin duración ni ID único | [Reporte de llamadas](18-uso-diario/04-reporte-de-llamadas-cdr.md) | tlania-reports#35 |
| Reglas del cortafuegos: los puertos de una regla nueva quedan en HTTP | [Reglas del cortafuegos](13-seguridad/03-reglas-del-cortafuegos.md) | tlania-security#43 |
| Fail2Ban: jaula `cyrus` que no existe mostrada como activa | [Fail2Ban](13-seguridad/07-fail2ban.md) | tlania-security#44 |
| Auditoría: tabla más ancha que su tarjeta | [Auditoría y claves débiles](13-seguridad/01-auditoria-y-claves-debiles.md) | tlania-security#45 |
| Estadísticas del correo: eje de la gráfica por hora en inglés | [Listas y estadísticas](14-correo/06-listas-y-estadisticas.md) | tlania-email_admin#30 |
| Vacaciones: la fecha de regreso sale con el mes en inglés | [Vacaciones](14-correo/03-vacaciones.md) | tlania-email_admin#31 |
| Antispam: no se puede apagar sin texto del asunto | [Antispam y relay](14-correo/04-antispam-y-relay.md) | tlania-email_admin#32 |
| Panel del operador: contadores vacíos | [Panel del operador](18-uso-diario/01-panel-del-operador.md) | tlania-control-panel#18 |
| Panel del operador: «s» en lugar del número al abrirlo con una llamada en curso | [Panel del operador](18-uso-diario/01-panel-del-operador.md) | tlania-control-panel#19 |
| Mi extensión: texto cortado en Desvíos | [Mi extensión](18-uso-diario/06-mi-extension.md) | tlania-my_extension#17 |
| Contraseñas visibles en Configuración avanzada y en el secreto de las extensiones | [Configuración avanzada](11-ajustes-avanzados/01-configuracion-avanzada.md) | tlania-theme#17 |

Pendientes al cerrar este recorrido:

- Otros campos de contraseña o PIN que siguen visibles (buzón de voz, colas, rutas salientes,
  grabaciones): reparación en curso, sin PR fusionado.
- Reporte CDR: el **Destino** de algunas llamadas entre extensiones sale como `s`; causa sin
  confirmar.
- Vacaciones: la respuesta que programa la tarea automática todavía escribe el mes en inglés.

No eran defectos del programa: la ruta `9_outside` sin troncal (es a propósito), el editor «Issabel
Foundation» en la lista de módulos (crédito del autor original), el lote de parqueo «Default Lot»
(clave interna), la espera de la primera descarga de GeoIP (hasta 4 horas) y la gráfica de correo
vacía sin tráfico SMTP.

## 4. Páginas del menú

Recorrido automático de la interfaz web de la beta.1 (solo navegación), el 2026-12-11: todas las
páginas del menú lateral y los 71 módulos de **PBX › Configuración PBX** abren sin errores de PHP ni
de JavaScript. «abre» significa que la página carga sin errores; la prueba de sus opciones está en la
sección 1 o en la página de la guía que la explica.

| Menú | Páginas | Resultado |
|---|---|---|
| Sistema | Apagar, Detector de Hardware, Canal Beta, Respaldar/Restaurar, Almacenamiento | abren |
| Sistema › Panel de control | Panel de control, Administrador de Applets | abren |
| Sistema › Red | Parámetros de Red, Servidor DHCP, Lista de Clientes DHCP, Asignar Dirección IP a Host, Ping y Tracepath | abren |
| Sistema › Usuarios | Usuarios, Grupos, Permisos de Grupo | abren |
| Sistema › Preferencias | Idioma, Fecha/Hora, Temas, Moneda | abren |
| Agenda | Calendario, Libreta de Direcciones | abren |
| Correo Electrónico | Dominios, Cuentas, Relay, Webmail, Antispam, SMTP Remoto, Listas de Correo, Estadísticas, Vacaciones | abren |
| PBX | Configuración PBX, Panel del Operador, Correo de Voz, Grabaciones, Conferencia, Configurador de Endpoint | abren |
| PBX › Configuración por Lotes | Configuración por Lotes, Lote de Extensiones, Configuraciones QR | abren |
| PBX › Herramientas | Asterisk-Cli, Editor Archivos Asterisk, Festival, Grabaciones | abren |
| Reportes | Reporte CDR, Uso de Canales, Logs de Asterisk, Reporte Gráfico, Resumen, Llamadas Perdidas | abren |
| Reportes › Facturación | Tarifas, Reporte de Facturación, Distribución de Destinos, Configuración de Facturación | abren |
| Mi extensión | Ajustes | abre |
| Seguridad | Auditoría, Claves Débiles, Configuraciones Avanzadas, Certificado HTTPS (Let's Encrypt) | abren |
| Seguridad › Cortafuegos | Reglas del Cortafuegos, Definir Puertos, Interfaces Golpeo de Puertos, Usuarios Golpeo de Puertos, Lista Blanca, Clave de GeoIP, Mapa GeoIP | abren |
| Seguridad › Fail2Ban | Administrador, IPs Bloqueadas | abren |

El menú **Extras** ya no aparece en la beta.1. El menú lateral trae además **Historia**, que la guía
todavía no explica.

## 5. Módulos de la configuración PBX

Los 71 módulos de **PBX › Configuración PBX** en la beta.1, por menú. Todos abren sin errores.

| Menú | Módulos |
|---|---|
| Administración (12) | Administración de módulos, Administrar clases de servicio, Agenda telefónica de Asterisk, Búsqueda DUNDi, Códigos de función, Destinos personalizados, Extensiones personalizadas, Fuentes de CallerID, Grabaciones del sistema, Lista de bloqueo, Reinicio de Teléfonos, Superfecta CID |
| Aplicaciones (27) | Anuncios, Aplicaciones varias, Colas, Condiciones horarias, Conferencias, Control de flujo de llamadas, Correo de Voz Masivo, DISA, Despertador de hotel, Destinos varios, Devolución de llamada, Directorio, Escribir en Queue Log, Establecer CallerID, Extensiones, Funcionalidades dinámicas, Grabación de llamadas, Grupos de extensiones, Grupos horarios, IVR, Idiomas, Intercom y Voceo, Jefe Secretaria, Mensajes de voz sintetizada, Parqueo, Prioridades de Cola, Sígueme |
| Conectividad (6) | Clase de servicio, Config Hardware DAHDi, DIDs de canales DAHDI, Líneas troncales, Rutas entrantes, Rutas salientes |
| Informes (6) | Archivos de registro de Asterisk, Configuración de extensiones, Detección de contraseñas débiles, Estado del sistema de TlaniaPBX, Imprimir extensiones, Información sobre Asterisk |
| Configuración (15) | Administración de Buzones de Voz, Configuración Asterisk Manager, Configuración IAX, Configuración PHPAGI, Configuración PJSIP, Configuración SIP, Configuración avanzada, Configuración de Fax, Configuración de archivos de registro, Conjunto de PIN, DIDs a granel, Extensiones a granel, Mensajes de Ruta Congestionada, Música en espera, QueueMetrics |
| Otros (5) | BBDD de clientes, Balanceo de troncal, Inventario, Inyección de dialplan, Rutas Dinámicas |

Ya no existen en la beta.1: **Texto al habla** y **Motores de texto al habla** (los sustituye
**Mensajes de voz sintetizada**) e **Informe PHP**.
