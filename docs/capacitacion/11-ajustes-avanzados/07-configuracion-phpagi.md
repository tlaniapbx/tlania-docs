<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Configuración PHPAGI

**Para qué sirve.** Ajusta PHPAGI, la herramienta con la que algunos programas internos de la central
toman decisiones durante una llamada. Solo para el técnico; normalmente no se toca.

**Dónde está.** PBX › Configuración PBX › Configuración › Configuración PHPAGI.

## Las opciones de la pantalla

![Configuración PHPAGI, parte 1](../img/pbx/phpagiconf-01.png)

1. **Depurar.** Activa los mensajes de depuración (detalle técnico) de PHPAGI. Normalmente apagado.
2. **Manejador de errores.** Usa el manejador interno de errores de PHPAGI. Normalmente se deja como
   está.
3. **Correo de errores a.** Correo al que se envían los errores.
4. **Nombre del servidor.** Nombre de esta central.
5. **Directorio temporal.** Carpeta donde se guardan archivos temporales. Normalmente se deja como está.
6. **Ruta a text2wave.** Campo heredado de un programa de texto a voz que Tlania ya no usa; las
   versiones recientes ya no lo muestran. Déjelo como está. Para mensajes hablados vea
   [Texto a voz](../10-funciones/08-texto-a-voz.md).
7. **Servidor.** Servidor de la puerta de control (Asterisk Manager) al que se conecta PHPAGI.
8. **Puerto.** Puerto para conectarse a la puerta de control.
9. **Usuario.** Usuario para conectarse a la puerta de control.
10. **Contraseña.** Contraseña de ese usuario.
11. **Seleccione gestor.** Elige el usuario de la puerta de control que usará PHPAGI; llena los datos de
    arriba.
12. **SetUID.** Hace que los programas se ejecuten con los permisos de su dueño. Normalmente se deja
    como está.
13. **Ruta base.** Carpeta donde están los programas que usa PHPAGI. Normalmente se deja como está.

![Configuración PHPAGI, parte 2](../img/pbx/phpagiconf-02.png)

1. **Ruta Swift.** Ubicación del programa de texto a voz Cepstral, si está instalado.
2. **Voz Cepstral.** La voz que usa ese programa.

---

[← Anterior](06-configuracion-de-registros.md) · [Inicio](../README.md) · [El PBX: ajustes avanzados](00-ajustes-avanzados.md) · [Siguiente →](08-inyeccion-de-plan-de-marcado.md)
