<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Menú PBX

El menú **PBX** del menú lateral reúne la administración de la central telefónica. **Configuración PBX** es la entrada principal y contiene la mayoría de los módulos; el resto son herramientas independientes: panel del operador, correo de voz, grabaciones, conferencias, configuración de teléfonos, carga por lotes y herramientas de Asterisk. Las figuras tienen recuadros rojos numerados que corresponden a la lista que las sigue.

> Las entradas **Configuración por Lotes** y **Herramientas** son solo agrupadores: al elegirlas se abre su primera página (**Lote de Extensiones** y **Asterisk-Cli**), por lo que la pantalla es la misma que la de esa página.

## Configuración PBX

Marco que contiene la administración completa de la central. Su menú interno agrupa Administración, Aplicaciones, Conectividad, Informes, Configuración y Otros, y trae un buscador de módulos. Al abrirlo muestra el estado del sistema.

![Configuración PBX: elementos marcados](../img/ui/pbx-menu/01-configuracion-pbx.png)

1. **Título de la página.** Nombre de la sección. Debajo se carga el marco con los módulos de la PBX.
2. **Marco de la PBX.** Aquí se abre cada módulo de la central. Tiene su propia barra de menús y su propio buscador.

## Panel del Operador

Estado en vivo de las extensiones, agrupadas en áreas, con las extensiones conectadas y desconectadas.

![Panel del Operador: elementos marcados](../img/ui/pbx-menu/02-panel-del-operador.png)

1. **Título de la página.** Panel del Operador.
2. **Extensiones en línea.** Resumen de extensiones registradas.
3. **Extensiones fuera de línea.** Resumen de extensiones sin registrar.

> **Nota (falla F-033, corregida en `main`).** El `menu.db` de un Issabel 5 puede traer la entrada *Panel del Operador*
> repetida, con los permisos repartidos entre las dos. Al importar, `tlania-menumerge` deja una sola entrada de cada
> menú y de cada recurso, reúne en ella los permisos de las dos (también los de usuario y de grupo de cada privilegio).
> Una segunda ejecución no cambia nada. Con una compilación anterior a esa corrección, la entrada sigue apareciendo dos veces.

## Correo de Voz

Lista los mensajes del correo de voz de la extensión asociada al usuario, con fecha, duración e identificador de llamada, y permite escucharlos, descargarlos y borrarlos.

![Correo de Voz: elementos marcados](../img/ui/pbx-menu/03-correo-de-voz.png)

1. **Título de la página.** Correo de Voz.
2. **Lista de mensajes.** Un renglón por mensaje: fecha, hora, identificador de llamada, extensión y duración.

## Grabaciones de llamadas

Busca, escucha, descarga y elimina las grabaciones de llamadas por fecha, origen y destino.

![Grabaciones de llamadas: elementos marcados](../img/ui/pbx-menu/04-grabaciones-de-llamadas.png)

1. **Título de la página.** Grabaciones.
2. **Renglones por página.** Cantidad de grabaciones que se muestran a la vez.
3. **Tabla de grabaciones.** Fecha, hora, origen, destino y duración de cada grabación.

## Conferencia

Muestra las salas de conferencia, sus participantes y duración, y permite supervisarlas.

![Conferencia: elementos marcados](../img/ui/pbx-menu/05-conferencia.png)

1. **Título de la página.** Conferencia.
2. **Salas de conferencia.** Nombre y número de cada sala, periodo y cantidad de participantes.

## Configurador de Endpoint

Descubre teléfonos IP en la red y los provisiona con plantillas por fabricante y modelo.

![Configurador de Endpoint: elementos marcados](../img/ui/pbx-menu/06-configurador-de-endpoint.png)

1. **Título de la página.** Configurador de Endpoint.
2. **Buscador de teléfonos.** Filtra la lista de teléfonos descubiertos. La lista (estado, dirección MAC, IP, fabricante, modelo y opciones) está vacía hasta que se descubre alguno.

**Para el técnico.** Al aplicar o borrar la configuración de los teléfonos, la página ejecuta el programa
`tlania-endpointconfig` (paquete `tlania-endpointconfig2`). Toma de la base de datos del configurador los teléfonos
marcados, con su fabricante, modelo y extensiones; escribe sus archivos de aprovisionamiento y configura hasta 32
teléfonos a la vez. Tiene dos acciones: `tlania-endpointconfig --applyconfig` (aplicar la configuración a todos los
teléfonos marcados) y `tlania-endpointconfig --clearconfig` (borrar sus archivos de configuración); `--progressfile`
indica el archivo donde se escribe el avance que la página muestra. Lo normal es usarlo desde la página; desde la
consola solo sirve para diagnosticar, como administrador del sistema.

<!-- CAPTURA PENDIENTE: Configurador de Endpoint con un teléfono descubierto y el avance de la configuración (S4) -->

## Lote de Extensiones

Da de alta o modifica muchas extensiones a la vez desde un archivo CSV. El botón **Descargar las extensiones actuales en
formato CSV** genera un archivo con las extensiones del servidor, que sirve como plantilla. Si el archivo que carga trae
extensiones que ya existen, se actualizan; si repite una extensión, la página no carga nada y muestra las líneas
repetidas.

![Lote de Extensiones: elementos marcados](../img/ui/pbx-menu/07-lote-de-extensiones.png)

1. **Título de la página.** Lote de Extensiones.
2. **Archivo a cargar.** Archivo CSV con una extensión por renglón.
3. **Cargar archivo CSV.** Procesa el archivo y crea o modifica las extensiones.
4. **Eliminar todas las Extensiones.** Borra **todas** las extensiones del servidor, no solo las creadas por lote; la
   página pide confirmación. Úselo con mucho cuidado y haga antes un respaldo.

## Configuraciones QR

Genera códigos QR de configuración para que un softphone se registre en la extensión sin escribir datos.

![Configuraciones QR: elementos marcados](../img/ui/pbx-menu/08-configuraciones-qr.png)

1. **Título de la página.** Configuraciones QR.
2. **Modelo de teléfono.** Plantilla del softphone para el que se genera el código.
3. **Dirección IP/Host del servidor Tlania.** Dirección con la que el softphone se conecta a la central.
4. **Botón Generar.** Genera los códigos QR de todas las extensiones.

## Asterisk-Cli

Consola de consulta de Asterisk dentro de la web, solo para administradores. Por seguridad solo acepta comandos de lectura que empiecen con prefijos como `core show`, `pjsip show`, `dialplan show`, `queue show` o `confbridge list`; si escribe otro, la página lo rechaza y muestra la lista de prefijos permitidos.

![Asterisk-Cli: elementos marcados](../img/ui/pbx-menu/09-asterisk-cli.png)

1. **Título de la página.** Asterisk-Cli.
2. **Comando.** Comando de Asterisk, por ejemplo «core show version».
3. **Botón Ejecutar.** Envía el comando a Asterisk.

## Editor Archivos Asterisk

Lista los archivos de configuración de Asterisk y permite abrirlos, editarlos y crear nuevos.

![Editor Archivos Asterisk: elementos marcados](../img/ui/pbx-menu/10-editor-de-archivos-asterisk.png)

1. **Título de la página.** Editor Archivos Asterisk.
2. **Nuevo archivo.** Crea un archivo de configuración nuevo.
3. **Lista de archivos.** Nombre y tamaño de cada archivo de /etc/asterisk. Un clic abre el archivo.

## Festival

Activa o desactiva el servidor de síntesis de voz Festival, que convierte texto en audio para los módulos de texto a
voz. El paquete `festival` no viene en la ISO: solo se sugiere. Mientras no esté instalado, la página muestra el aviso
de la figura y no ofrece nada más.

![Festival: elementos marcados](../img/ui/pbx-menu/11-festival.png)

1. **Título de la página.** Festival.
2. **Aviso.** Indica que hay que instalar el paquete festival para usar texto a voz.

**Con Festival instalado.** Después de instalar el paquete con `apt install festival`, la página muestra el campo
**Estado** para activarlo o desactivarlo y el botón **Guardar**. Al activarlo, Tlania habilita e inicia el servicio
`festival.service`, que viene con `tlania-pbx`, se instala deshabilitado y no hace nada mientras falte
`/usr/bin/festival`. El servicio corre como usuario `asterisk`, solo acepta conexiones del propio servidor y usa su
archivo de inicio, `/etc/tlania/festival/tlania.scm`; los archivos de configuración del paquete `festival` no se tocan.
Desactivarlo detiene el servicio y lo deshabilita.

<!-- CAPTURA PENDIENTE: Festival instalado, con el campo Estado activado (S4) -->

## Grabaciones del sistema

Graba o sube los avisos y mensajes de sistema que usan anuncios, IVR y colas.

![Grabaciones del sistema: elementos marcados](../img/ui/pbx-menu/12-grabaciones-del-sistema.png)

1. **Título de la página.** Grabaciones. El menú tiene dos entradas con este nombre: la de las llamadas grabadas (*Grabaciones*, arriba, que este manual llama *Grabaciones de llamadas*) y esta, la de los avisos del sistema.
2. **Grabar** (pestaña). La central llama a una extensión para grabar el mensaje.
3. **Subir Archivo** (pestaña). Sube un archivo de audio ya grabado.
4. **Nombre de Grabación.** Nombre con el que se guarda el mensaje.

