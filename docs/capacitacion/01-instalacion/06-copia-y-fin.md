<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Copia de los programas y fin

Después de la última confirmación del disco, el instalador trabaja solo. No pulse nada ni apague el
equipo hasta que aparezca la pantalla «Terminar la instalación». Toda la instalación tarda entre 15 y
40 minutos, según la velocidad del disco y del procesador (en el laboratorio, 28 minutos en una
máquina virtual de 4 núcleos y 8 GB con el servidor cargado). Lo más largo es el paso 20.

## Paso 19. Sistema base

![Instalación del sistema base](../img/instalacion/19-sistema-base.png)

1. **Ventana «Instalando el sistema base».** Copia el sistema operativo (Debian) desde la ISO.
2. **Barra de avance.** Abajo se ve el nombre del programa que se está instalando en ese momento.

Al terminar el sistema base aparece unos segundos la ventana «Configurando apt» con el texto
«Ejecutando tlania-pool...». Prepara la lista de programas de Tlania que trae la ISO. No pulse
**<Cancelar>**.

![Configurando apt](../img/instalacion/19b-configurando-apt.png)

1. **Ventana «Configurando apt».** Prepara la lista de programas de Tlania que trae la ISO.
2. **Texto «Ejecutando tlania-pool...».** Dura pocos segundos; no pulse **<Cancelar>**.

## Paso 20. Programas de Tlania

![Instalación de los programas de Tlania](../img/instalacion/20-programas-de-tlania.png)

1. **Ventana «Seleccionar e instalar programas».** Instala la central telefónica, la página web de
   administración, el correo y los demás programas de Tlania. Es la parte más larga.
2. **Barra de avance.** Cerca del 94 % configura el soporte para tarjetas analógicas; abajo se lee
   «Configurando dahdi-dkms (amd64)». Ahí prepara los controladores de la tarjeta para este equipo y puede quedarse
   varios minutos (en el laboratorio, unos 6) en el mismo programa: es normal.

## Paso 21. Cargador de arranque

![Instalación del cargador de arranque](../img/instalacion/21-cargador-de-arranque.png)

1. **Ventana «Instalar el cargador de arranque GRUB».** El cargador de arranque es el programa que
   enciende el sistema cada vez que se prende el equipo.
2. **Barra de avance.** Se instala solo, sin preguntas.

Después aparece unos segundos la ventana «Finalizando la instalación». Abajo pasan textos como
«Configurando usuarios y contraseñas…», «Ejecutando preseed…» y «Ejecutando update-initramfs…»; si
el equipo tiene red, también puede salir «Configurando el reloj...». Tampoco hay que pulsar nada.

![Ventana Finalizando la instalación](../img/instalacion/21-finalizando-la-instalacion.png)

1. **Ventana «Finalizando la instalación».** Termina de preparar el sistema recién copiado.
2. **Texto de avance.** Cambia solo; en la imagen dice «Ejecutando update-initramfs...».

## Paso 22. Fin de la instalación

![Instalación completada](../img/instalacion/22-terminado.png)

1. **Ventana «Terminar la instalación».** Dice «Instalación completada». Antes de seguir, retire la
   memoria USB (o la ISO de la máquina virtual): si no la retira, el equipo puede volver a arrancar
   el instalador.
2. **Botón Continuar.** Pulse **Intro**. El equipo se reinicia.

## Cómo comprobar que funciona

Después de reiniciar, el equipo ya no muestra el menú del instalador: arranca Tlania y empieza el
**primer arranque**, que prepara la central y pide dos contraseñas más. Siga en
[Primer arranque](../02-primer-arranque/00-primer-arranque.md).

---

[← Anterior](05-zona-horaria-y-disco.md) · [Inicio](../README.md) · [Instalación](00-instalacion.md) · [Siguiente →](07-si-algo-falla.md)
