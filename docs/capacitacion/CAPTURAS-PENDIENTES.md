<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Capturas pendientes de la guía

Imágenes de la guía que ya no coinciden con la pantalla y hay que volver a tomar. Salen del recorrido
de la guía con Tlania 0.1.0-beta.1 del 2026-12-11 (vea [PRUEBAS.md](PRUEBAS.md)). No forma parte
del PDF.

Al sustituir una imagen se toma igual que las demás (vea [ESTILO.md](ESTILO.md)): misma ruta y
nombre de archivo, con su registro `.json`, y se revisa que la lista numerada de la página tenga los
mismos números que la imagen nueva. Después se borra su fila de esta lista.

## 1. No coinciden con la beta.1

La pantalla de la beta.1 ya es distinta de la imagen.

| Página | Imagen | Motivo |
|---|---|---|
| [Antes de empezar la instalación](01-instalacion/01-antes-de-empezar.md) y [Si algo falla en la instalación](01-instalacion/07-si-algo-falla.md) | `img/instalacion/01-menu-arranque.png` | El menú dice «Install Tlania PBX 0.1.0 alpha.4»; en la beta.1 dice «0.1.0 beta.1» |
| [Copia de los programas y fin](01-instalacion/06-copia-y-fin.md) | `img/instalacion/20-programas-de-tlania.png` | Dice `tlania-dahdi`; la beta.1 muestra «Configurando dahdi-dkms (amd64)» al 94 % |
| [Lote de extensiones](05-extensiones/14-lote-de-extensiones.md) | `img/pasos/lote-02-cargado.png` | El aviso «Total de extensiones actualizadas» sale en rojo con ícono de error; en la beta.1 sale en verde |
| [Nueva extensión PJSIP](05-extensiones/01-nueva-extension-pjsip.md) | `img/pasos/ext-101-06-aplicado.png` | Tras **Enviar** la beta.1 vuelve al selector de tipo de dispositivo, no a «Modificar extensión: 101» (comprobar al retomar) |
| [Superfecta CID](07-llamadas-entrantes/18-cid-superfecta.md) | `img/pbx/superfecta-01.png`, `superfecta-02.png`, `superfecta-03.png` | Etiquetas en inglés; en la beta.1 la pantalla está en español |
| [Troncal DAHDI](08-llamadas-salientes/02-troncal-dahdi-linea-analogica.md) | `img/pasos/troncal-04-aplicado.png` | Dice «En uso por 2 rutas» (con `9_outside`); en la beta.1 la troncal nueva no se asigna a `9_outside`. Necesita la VM con la tarjeta |
| [Texto a voz: mensajes de voz sintetizada](10-funciones/08-texto-a-voz.md) | `img/pbx/tts-01.png` | Pantalla «Texto al habla» del tema oscuro anterior. Tomar **Aplicaciones › Mensajes de voz sintetizada** con Descripción, Motor, Voz, Texto y Destino, y pasar la lista de la página a cinco números |
| [Listas y estadísticas](14-correo/06-listas-y-estadisticas.md) | `../manual/img/ui/correo/11-estadisticas.png` | La gráfica por hora muestra el aviso «unas 3 horas»; en la beta.1 se dibuja vacía, sin aviso |
| [Fail2Ban](13-seguridad/07-fail2ban.md) | `img/pasos/f2b-03-administrador.png` | Comprobar si muestra la fila `cyrus`, que el texto ya no nombra (la jaula no existe) |

## 2. Cambian con las reparaciones del 2026-12-11

La imagen coincide con la beta.1, pero la pantalla cambia con las reparaciones de ese día (vea la
sección 3 de [PRUEBAS.md](PRUEBAS.md)). Se toman de nuevo en una central con la versión siguiente.

| Página | Imagen | Motivo |
|---|---|---|
| [Configuración PJSIP](11-ajustes-avanzados/02-configuracion-pjsip.md) | `img/pbx/pjsipsettings-01.png` a `03.png` | Volver a tomar en una central con la reparación de tlaniaPBX#115 y quitar el aviso de la beta.1 |
| [Configuración de extensiones](05-extensiones/05-configuracion-de-extensiones.md) | `../manual/img/ui/pbx-a-l/34-extensionsettings.png` | Encabezados verde sobre verde, ilegibles; corregido en tlaniaPBX#120 |
| [Rutas dinámicas](07-llamadas-entrantes/14-rutas-dinamicas.md) | `img/pbx/dynroute-01.png` | Comprobar que la ayuda ya no sale en italiano (tlaniaPBX#121) |
| [Grabaciones del sistema](07-llamadas-entrantes/05-grabaciones-del-sistema.md) | `../manual/img/ui/pbx-m-z/17-recordings.png` | Botón «Delete» en inglés (tlaniaPBX#118) |
| [Salir](03-interfaz-web/04-salir.md) | Ventana «Cambiar clave de Tlania» (sin imagen propia hoy) | Con tlania-framework#65 la ventana tiene el estilo de la interfaz: conviene agregar su imagen |
| [Reglas del cortafuegos](13-seguridad/03-reglas-del-cortafuegos.md) | `../manual/img/ui/seguridad/06-regla-nueva.png` | Con tlania-security#43 los puertos proponen «CUALQUIERA»; quitar el aviso de la beta.1 |
| [Calendario](15-agenda/01-calendario.md) | Recordatorio por llamada (sin imagen hoy) | Con tlania-agenda#27 se puede guardar: agregar la imagen del recordatorio y quitar el aviso de la beta.1 |
| [Panel del operador](18-uso-diario/01-panel-del-operador.md) y [El teléfono no funciona](20-si-algo-falla/04-el-telefono-no-funciona.md) | `img/pasos/panel-01-llamada.png` | La imagen trae los contadores; comprobar con tlania-control-panel#18 y #19 y quitar los avisos de la beta.1 |

## 3. Ya marcadas en las páginas

Capturas que faltan desde antes y siguen marcadas con un comentario `CAPTURA PENDIENTE` en la página.
El modo desatendido de la instalación no muestra estas ventanas: hay que tomarlas en una instalación
atendida.

| Página | Lo que falta |
|---|---|
| [Antes de empezar la instalación](01-instalacion/01-antes-de-empezar.md) | Menú de arranque con BIOS |
| [Red, nombre y dominio](01-instalacion/03-red-nombre-y-dominio.md) | Ventana «Configurando la red con DHCPv6» |
| [Contraseñas y usuario](01-instalacion/04-contrasenas-y-usuario.md) | Nombre de usuario propuesto por el instalador |
| [Zona horaria y disco](01-instalacion/05-zona-horaria-y-disco.md) | Ventana «Configurando el reloj» |
| [Copia de los programas y fin](01-instalacion/06-copia-y-fin.md) | «Configurando apt», paso 20 al 94 % y «Finalizando la instalación» |
| [Contraseñas del primer arranque](02-primer-arranque/02-contrasenas.md) | Ventanas «Status» de MariaDB y «Warning» de contraseña débil |
| [Idioma del primer arranque](02-primer-arranque/03-idioma.md) | Ventana «Status» — «Restarting amportal...» |
| [Códigos de función](10-funciones/01-codigos-de-funcion.md) | Prueba de `*68` (teléfono o reporte de llamadas) |

## 4. Imágenes sin usar

| Imagen | Motivo |
|---|---|
| `img/pbx/ttsadmin-01.png` y `img/pbx/ttsadmin.json` | La página «Motores de texto a voz» se quitó: la pantalla ya no existe en la beta.1. Borrar en la tarea de imágenes |
