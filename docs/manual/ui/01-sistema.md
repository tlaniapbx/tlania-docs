<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Interfaz web: menú Sistema

Esta página explica cada pantalla del menú **Sistema** de la interfaz web de Tlania, con una imagen por pantalla. Los
recuadros rojos numerados de cada imagen corresponden a la lista numerada que la sigue. Las direcciones, las
direcciones MAC y los números largos de las imágenes están tapados a propósito. El resultado de la prueba de cada
función está en [`pruebas/sistema.md`](pruebas/sistema.md) y los problemas encontrados en
[`fallas/sistema.md`](fallas/sistema.md).

Las pruebas se hicieron el 2026-12-02 sobre la ISO de la alpha.3 con DAHDI, instalada en una máquina virtual, con el
usuario `admin` y con un usuario de prueba para lo que cambia ajustes personales. Las imágenes se volvieron a tomar el
2026-12-06 con el tema `tlania`, en una central de laboratorio con los datos de la oficina de ejemplo. Donde una pantalla se ve mejor que en la ISO de
la alpha.3 es porque la imagen incluye una corrección que entra en la ISO siguiente; la lista de fallas lo indica.

## La cabecera y el menú lateral, comunes a todas las pantallas

La pantalla tiene dos zonas fijas. A la izquierda está el **menú lateral**, con el logotipo (vuelve al Panel de
control) y las siete categorías del menú; el botón **Contraer menú**, al pie, lo reduce a solo iconos. Arriba está la
cabecera, con el buscador de módulos (`Ctrl+K`), las **Notificaciones**, el botón **Información**, el botón
**TLANIA IA** (cuando el panel está disponible) y el menú del usuario. Bajo la cabecera se muestran la ruta de
navegación («Inicio / …») y el título de la pantalla, con los botones **Ayuda** y **Notas**.

### Menú del usuario

![Menú del usuario abierto](../img/ui/sistema/20-menu-usuario.png)

1. **Menú del usuario.** El nombre con la foto abre el menú; un clic fuera lo cierra.
2. **Cambiar clave de Tlania.** Abre el cuadro para cambiar la contraseña con la que el usuario entra a la interfaz web.
3. **Cerrar Sesión.** Termina la sesión y vuelve a la pantalla de entrada.

### Menú de información

![Menú de información abierto](../img/ui/sistema/21-menu-informacion.png)

1. **Botón Información** (signo de interrogación). Abre el menú.
2. **Opciones.** *Versión* muestra la versión instalada, *Sitio Web de Tlania* y *Documentación* abren esas direcciones en otra ventana y *Acerca de Tlania* muestra el aviso de licencia.

### Notificaciones

![Notificaciones abiertas](../img/ui/sistema/22-notificaciones.png)

1. **Campana.** Abre el panel de notificaciones.
2. **Panel.** Separa las notificaciones del *Sistema* y del *Usuario*; cuando no hay ninguna dice «No hay notificaciones».

### Otros controles de la cabecera

- **Buscador de módulos** (lupa o `Ctrl+K`): abre un cuadro que filtra las pantallas por nombre y lleva a la elegida.
- **TLANIA IA** (avatar de Tania, a la derecha del botón Información): abre el panel lateral de Tlania. Solo aparece
  si el panel está disponible en su central.
- **Tema claro u oscuro.** No hay un botón en la cabecera: el tema se elige en *Sistema › Preferencias › Temas*
  (`tlania`, claro, o `tlania3`, oscuro) y vale para todos los usuarios de la central (véase [Temas](#temas)).
- **Ayuda** y **Notas** (botones a la derecha del título de cada pantalla): *Ayuda* abre la ventana de ayuda de esa pantalla
  y *Notas* abre una nota adhesiva personal de la pantalla.

### Ventana de ayuda

![Ventana de ayuda](../img/ui/sistema/31-ayuda.png)

1. **Índice de la ayuda.** Árbol con las categorías del menú.
2. **Texto de ayuda.** Explica la pantalla desde la que se abrió el botón *Ayuda*.

La ayuda se abre en una ventana aparte. La ayuda de todos los módulos está en español y sus imágenes son capturas de Tlania (corrige la falla SIS-009). La captura de esta página puede ser anterior a ese cambio. El índice de la ayuda nombra la entrada «Panel de control», igual que el menú (corrige la falla SIS-026).

## Panel de control

El Panel de control (*Sistema › Panel de control*; en versiones anteriores, «Dashboard») es la primera pantalla después de entrar. La franja superior es la presentación de Tlania; el panel de applets está más abajo.

![Panel de control del sistema](../img/ui/sistema/01-dashboard.png)

1. **Menú lateral.** Las categorías de la interfaz: Sistema, Agenda, Correo Electrónico, PBX, Reportes, Mi extensión y Seguridad.
   La categoría *Extras* dejó de aparecer al retirarse Tlania Meet (véase [Extras](03-extras.md)).

2. **Cuadrícula de applets.** *Recursos del Sistema* (CPU, memoria y swap, tiempo de actividad), *Estado de Procesos* (servidores telefónico, de mensajería, de correo, de base de datos y web, con su estado), *Discos Duros*, *Gráfico de Rendimiento*, *Anuncios* y *Actividad de Comunicación* (llamadas, canales, extensiones y troncales registradas y tráfico de red). Cada applet tiene un icono para actualizarse y se puede arrastrar a otra posición.
3. **Obtener reporte de directorios.** Calcula el espacio que usan la configuración, los mensajes de voz, las grabaciones y los anuncios. Puede tardar y afectar el rendimiento mientras corre.

En *Estado de Procesos* se puede iniciar, detener o reiniciar cada servicio con la flecha de la derecha de su fila.

### Administrador de Applets

Elige qué applets ve cada usuario en su Panel de control.

![Administrador de Applets](../img/ui/sistema/02-applets.png)

1. **Seleccionar/Deseleccionar Todo.** Marca o desmarca todas las casillas.
2. **Lista de applets.** Cada fila es un applet; la casilla *Activado* decide si aparece en el Panel de control del usuario.
3. **Guardar.** Aplica la selección. El Panel de control cambia de inmediato.

La selección es personal: cada usuario tiene la suya.

## Apagar

Apaga o reinicia el servidor de forma controlada desde la web.

![Apagar o reiniciar el servidor](../img/ui/sistema/03-apagar.png)

1. **Apagar.** Deja el servidor apagado.
2. **Reiniciar.** Reinicia el servidor.
3. **Proceder...** Ejecuta la opción elegida después de pedir confirmación.

Esta pantalla no se ejecutó en la prueba para no detener el servidor de laboratorio.

## Detector de Hardware

Lista las tarjetas de telefonía que reconoce el sistema. Debajo de los controles hay una leyenda con los cuatro estados de un puerto (detectado y fuera de servicio, detectado y en servicio, no detectado y vacío) y un panel por cada *span*; en la imagen aparece el de la tarjeta Wildcard TDM410P con sus cuatro puertos FXO «Detectado por Asterisk».

![Detector de Hardware](../img/ui/sistema/04-detector-hardware.png)

1. **Detectar Nuevo Hardware.** Busca tarjetas de telefonía nuevas y actualiza el estado de los puertos.
2. **Avanzado.** Muestra opciones adicionales (siguiente figura).

Cada span tiene un enlace *Configuración de Span* con sus parámetros.

![Opciones avanzadas del detector de hardware](../img/ui/sistema/29-hardware-avanzado.png)

1. **Avanzado.** Con la casilla marcada aparecen: *Reemplazar el archivo chan_dahdi.conf*, *Detección de hardware Sangoma* y *Detección de hardware ISDN* (necesita el controlador mISDNuser, que no está instalado).

*Reemplazar el archivo chan_dahdi.conf* sobrescribe la configuración de canales: no la marque si ya la personalizó.

## Canal Beta

![Canal Beta](../img/ui/sistema/05-canal-beta.png)

1. **Activar canal beta.** Interruptor Sí/No. Activado, el sistema también ofrece actualizaciones de prueba. No lo active en un servidor de producción.

El interruptor no se cambió en la prueba porque modifica las fuentes de actualización.

## Actualizaciones

El menú **Sistema** no tiene pantallas de actualizaciones: las entradas *Actualizaciones*, *Paquetes* y
*Repositorios* de Issabel no se instalan, porque no existe un módulo web para ellas. El sistema se
actualiza con `apt` desde la consola del servidor, como explica [Actualizaciones](../14-actualizaciones.md);
la única opción de la web relacionada es el [Canal Beta](#canal-beta).

## Respaldar/Restaurar

Crea, descarga, programa, sube, restaura y elimina respaldos de la configuración. También hay un botón *Respaldo FTP* para enviarlos a un servidor FTP.

Esta pantalla restaura **solo respaldos de Tlania** (`tlaniabackup-*.tar`). No sirve para migrar: una central Issabel 5
se lleva a Tlania con `tlania-export` y `tlania-import`, como explica
[Migración desde Issabel](../07-migracion-desde-issabel.md). Los respaldos de Issabel 4, Elastix, FreePBX u otros
sistemas no tienen soporte en esta versión.

![Respaldar y restaurar](../img/ui/sistema/06-respaldar-restaurar.png)

1. **Crear un respaldo...** Abre la lista de componentes que se pueden respaldar (siguiente figura).
2. **Establecer Respaldo Automático.** Elija la frecuencia (Desactivado, Diario, Semanal o Mensual); el botón de al lado, que tiene el mismo nombre, guarda la programación.
3. **Borrar backups más antiguos que.** Borra automáticamente los respaldos con más de 1, 7, 30, 60, 120 o 365 días.
4. **Subir.** Sube un respaldo desde el equipo del usuario para poder restaurarlo.
5. **Lista de respaldos.** Nombre (un clic lo descarga), fecha y un botón de acción por archivo: *Restaurar* en los
   respaldos de Tlania; la casilla de la izquierda con **Eliminar** borra los marcados.

> **Aviso (falla SIS-034; se corrige en una compilación posterior).** Si en la carpeta de respaldos hay un archivo que
> no es de Tlania, esta versión todavía muestra en su fila un botón de migración en lugar de *Restaurar*: *Migrar desde
> Issabel 4* (también con un respaldo de Issabel 5), *Migrar desde Elastix*, *Migrar desde FreePBX* o *Desencriptar*
> (respaldo en la nube de Issabel). Esas vías no tienen soporte: no las use. Con un respaldo de Issabel 5 la página
> además puede quedarse en «--POR FAVOR ESPERE HASTA QUE FINALICE--» después del mensaje «Versión de Elastix no
> compatible o archivo de backup incorrecto» (falla SIS-035). En la compilación corregida, un respaldo de Issabel 5
> muestra un aviso para usar la importación y los de otros sistemas aparecen como «no compatible».

![Componentes del respaldo](../img/ui/sistema/23-respaldo-componentes.png)

1. **Seleccionar todas las opciones.** Marca todos los componentes.
2. **Ejemplo de componente.** Cada sección (Endpoint, Fax, Correo Electrónico, Asterisk y otros) tiene su casilla *Seleccionar todo en esta sección* y una por componente; aquí, los archivos de configuración de Asterisk.
3. **Procesar.** Crea el respaldo con lo marcado. Con el mensaje «¡Respaldo completado!» aparece el nombre del archivo, `tlaniabackup-AAAAMMDDhhmmss-xx.tar`.
4. **Cancelar.** Vuelve a la lista sin crear nada.

Si se procesa sin marcar ningún componente aparece el aviso «Seleccione una opción para respaldar» y no se crea ningún archivo (corrige la falla SIS-006).

> **Aviso (falla SIS-038; se corrige en una compilación posterior).** El respaldo no incluye las funciones
> ni los procedimientos almacenados de las bases de datos (por ejemplo `FIRST_DAY` de `asteriskcdrdb`). Al restaurar,
> las vistas que dependen de ellos no se pueden crear.

## Almacenamiento

Administra las unidades externas que se pueden usar para guardar las grabaciones.

![Almacenamiento](../img/ui/sistema/07-almacenamiento.png)

1. **Tabla de dispositivos.** Dispositivo, capacidad, usado, tipo y acción de cada unidad de almacenamiento externa (USB o tarjeta microSD), con botones para formatear y montar.

Esta pantalla no lista los discos internos: en un servidor sin unidades externas la tabla aparece vacía con el mensaje «No hay unidades externas conectadas. Aquí solo se listan unidades USB y microSD.».

**Qué pasa al usar una unidad.** *Formatear* borra la unidad completa y crea una sola partición FAT o EXT4. *Montar*
copia a la unidad el contenido de `/var/spool/asterisk` (grabaciones de llamadas, correo de voz, dictados y
grabaciones del sistema), la monta en esa misma carpeta y agrega su línea a `/etc/fstab`, para que se vuelva a montar
al arrancar; la copia anterior de `/etc/fstab` queda en `/etc/fstab.tlania-storage.bak`. *Desmontar* retira la unidad y
su línea de `/etc/fstab`: la central vuelve a usar el disco interno, con lo que había antes de montar la unidad. Lo
grabado mientras la unidad estuvo montada queda en la unidad.

**Para el técnico.** La página no ejecuta nada como administrador del sistema: deja la petición en
`/usr/share/tlania/storage/`, la unidad `storage.path` la detecta y arranca `storage.service`, que valida la petición y
llama al auxiliar `/usr/share/tlania/privileged/storage`. Si algo falla, el error aparece en la página; el detalle está
en `journalctl -u storage.service`.

<!-- CAPTURA PENDIENTE: Almacenamiento con una unidad USB conectada, antes y después de montarla (S4) -->

## Red

### Parámetros de Red

![Parámetros de red](../img/ui/sistema/08-parametros-de-red.png)

1. **Editar Parámetros de Red.** Aplica los valores escritos en los campos de arriba: nombre del equipo, DNS primario y secundario y puerta de enlace.
2. **Interfaces.** Dispositivo, tipo (DHCP o estática), dirección IP, máscara, MAC, información del hardware y estado de cada interfaz.

Cambiar la dirección, la puerta de enlace o el DNS puede cortar el acceso a la interfaz; esta pantalla se probó solo en modo lectura.

![Campos de los parámetros de red](../img/ui/sistema/30-red-editar.png)

1. **Host.** Nombre del equipo con su dominio, por ejemplo `equipo.ejemplo.com`.
2. **DNS Primario.** Servidor de nombres principal.
3. **Puerta de Enlace.** Dirección del router.
4. **DNS Secundario.** Servidor de nombres de respaldo (opcional).
5. **Dispositivo de puerta de enlace.** Interfaz de red por la que sale el tráfico hacia la puerta de enlace (por ejemplo `ens18`).

### Servidor DHCP

Configura el servidor DHCP interno para entregar direcciones a teléfonos y equipos. Los campos opcionales son DNS 1 y 2, WINS, puerta de enlace y servidor de arranque PXE.

![Servidor DHCP](../img/ui/sistema/09-servidor-dhcp.png)

1. **Inicio del rango de IPs.** Primera dirección que el servidor entrega; el final del rango está debajo.
2. **Tiempo de concesión.** Segundos que dura la dirección entregada, de 1 a 50000.
3. **Guardar/Actualizar.** Valida y guarda la configuración; si falta algo muestra el error («Formato incorrecto», «Valor fuera del rango (1-50000)»).
4. **Activar DHCP.** Inicia el servidor DHCP.

No active el servicio en una red que ya tiene otro servidor DHCP: habría conflictos. En la prueba se comprobaron la validación, el guardado, el arranque y la detención del servicio con un rango aislado.

**Cómo funciona.** El servidor DHCP de Tlania es Kea DHCPv4 (paquete `kea-dhcp4-server`). La página escribe su
configuración en `/etc/kea/kea-dhcp4.tlania`; el archivo de fábrica de Kea, `/etc/kea/kea-dhcp4.conf`, no se modifica.
Mientras el servidor no se configure desde esta página, ese archivo no existe y el servicio `kea-dhcp4-server` no
arranca (no es una falla). **Activar DHCP** inicia el servicio y lo deja habilitado para el siguiente arranque;
**Desactivar DHCP** lo detiene y lo deshabilita. Las concesiones entregadas se guardan en `/var/lib/kea/kea-leases4.csv` y son
las que muestra la *Lista de Clientes DHCP*. Si no indica un tiempo de concesión, se usan 7200 segundos.

![Servidor DHCP en ejecución](../img/ui/sistema/09-servidor-dhcp-activo.png)

Con el servicio en ejecución, la página muestra el estado **Activo** y el rango guardado.

### Lista de Clientes DHCP

![Lista de clientes DHCP](../img/ui/sistema/10-clientes-dhcp.png)

1. **Tabla de clientes.** Dirección IP, dirección MAC, si está activo y las acciones de cada cliente con una dirección entregada por el servidor.

### Asignar Dirección IP a Host

Reserva una dirección fija para un equipo según su MAC.

![Asignar dirección IP a host](../img/ui/sistema/11-asignar-ip-a-host.png)

1. **Asignar dirección IP.** Abre el formulario de una nueva reserva.
2. **Eliminar.** Borra las reservas marcadas (pide confirmación).
3. **Reservas.** Nombre del equipo, dirección IP y MAC de cada reserva.

![Nueva reserva de dirección](../img/ui/sistema/27-reserva-dhcp-nueva.png)

1. **Nombre de Host.** Nombre del equipo, por ejemplo `mitelefono`.
2. **Dirección IP.** La dirección que se le reserva.
3. **Dirección MAC.** La MAC del equipo, con el formato `xx:xx:xx:xx:xx:xx`.
4. **Guardar.** Crea la reserva.

### Ping y Tracepath

Herramientas de diagnóstico de red.

![Ping y Tracepath](../img/ui/sistema/12-ping-tracepath.png)

1. **Destino del ping.** Escriba un nombre o una dirección y pulse *Ping*.
2. **Destino del tracepath.** Escriba el destino y pulse *Trazar* para ver los saltos hasta él.

![Resultado de un ping](../img/ui/sistema/28-ping-resultado.png)

1. **Destino.** Aquí, la propia máquina (los números del destino están tapados en la imagen).
2. **Resultados.** La salida del comando en un marco debajo del formulario: respuestas, tiempos y el resumen de paquetes.

## Usuarios

### Usuarios

Crea, edita y elimina los usuarios que entran a la interfaz web.

![Usuarios de la interfaz](../img/ui/sistema/13-usuarios.png)

1. **Crear Nuevo Usuario.** Abre el formulario de alta.
2. **Eliminar Usuario.** Borra el usuario seleccionado en la lista (pide confirmación).
3. **Lista de usuarios.** Usuario, nombre, grupo y extensión asociada. Un clic en el nombre abre su edición.

![Formulario de nuevo usuario](../img/ui/sistema/24-usuario-nuevo.png)

1. **Usuario.** Nombre para entrar a la web. Obligatorio.
2. **Nombre.** Nombre completo, solo para mostrar.
3. **Contraseña.** Obligatoria; debajo se repite para confirmarla.
4. **Grupo.** Define a qué pantallas puede entrar (Administrador, Operator o Extensión, y los que se creen).
5. **Extensión.** Extensión de la PBX asociada al usuario, en *Perfil PBX*.
6. **Guardar.** Crea el usuario.

Debajo está *Perfil de Correo*, con el usuario, el dominio y la contraseña del correo web.

![Error de validación al crear un usuario](../img/ui/sistema/25-usuario-error.png)

1. **Mensaje de error.** Lista los campos que faltan o están mal.
2. **Guardar.** Con el formulario vacío muestra este mensaje, y si las dos contraseñas no coinciden, «Las contraseñas están vacías o no concuerdan».

### Grupos

![Grupos de usuarios](../img/ui/sistema/14-grupos.png)

1. **Crear Nuevo Grupo.** Abre el formulario de alta.
2. **Grupos.** Nombre y descripción; un clic en el nombre abre el grupo, donde también se elimina.

![Nuevo grupo](../img/ui/sistema/26-grupo-nuevo.png)

1. **Grupo.** Nombre del grupo. Obligatorio.
2. **Descripción.** Descripción corta. Obligatoria.
3. **Guardar.** Crea el grupo.

### Permisos de Grupo

Define a qué menús y pantallas puede entrar cada grupo.

![Permisos de grupo](../img/ui/sistema/15-permisos-de-grupo.png)

1. **Mostrar Filtro.** Elige el grupo cuyos permisos se ven.
2. **Recursos.** Cada fila es un menú principal, con cuántas opciones tiene disponibles y habilitadas; el botón **+** de su izquierda despliega sus pantallas, y la casilla de cada una decide si el grupo puede entrar. *Guardar selección como accesible*, arriba, aplica los cambios.

## Preferencias

### Idioma

![Idioma](../img/ui/sistema/16-idioma.png)

1. **Seleccionar idioma.** Lista de 29 idiomas; el cambio vale para toda la interfaz y para todos los usuarios, y se aplica al guardar.
2. **Guardar.** Guarda el idioma.

### Fecha/Hora

![Fecha y hora](../img/ui/sistema/17-fecha-hora.png)

1. **Nueva Fecha.** Selector de la fecha.
2. **Nueva Hora.** Hora, minutos y segundos.
3. **Nueva Zona Horaria.** Zona horaria del servidor.
4. **Aplicar cambios.** Cambia la fecha, la hora y la zona del servidor.

Arriba se ve la fecha y la hora actuales del servidor. No se aplicaron cambios en la prueba: afectan a todo el sistema.

### Temas

![Temas](../img/ui/sistema/18-temas.png)

1. **Temas.** Tema visual de la interfaz para todos los usuarios: `tlania` (el predeterminado, con fondo blanco), `tlania3` (el mismo diseño con fondo negro) o, si instaló el paquete de temas adicionales, `farsi_rtl`.
2. **Guardar.** Aplica el tema.

### Moneda

![Moneda](../img/ui/sistema/19-moneda.png)

1. **Moneda.** Símbolo de moneda que usan los reportes de facturación.
2. **Guardar.** Guarda la moneda para todo el sistema.

El valor es global; no se cambió en la prueba.

