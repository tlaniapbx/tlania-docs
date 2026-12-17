<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Configuración del Call Center

**Para qué sirve.** Ajustar cómo trabaja el **marcador** (el programa que marca las campañas y reparte
las llamadas a los agentes) y detenerlo o volver a iniciarlo. Por ejemplo, si los agentes de la
Oficina Ejemplo se levantan a menudo sin tomar un receso, aquí se decide cuántos minutos sin actividad
se esperan antes de cerrar su sesión.

**Antes de empezar.** El paquete del Call Center instalado: el menú **Call Center** debe aparecer en la
barra de la izquierda.

**Dónde está.** Call Center › Configuración.

> **Consejo.** Los valores de fábrica sirven para casi cualquier oficina. Cambie solo lo que necesite y
> anote el valor anterior.

## Paso a paso: cerrar la sesión de un agente inactivo a los 30 minutos

1. Abra **Call Center › Configuración**.
2. En **Tiempo máximo de inactividad del agente** escriba `30`.
3. Pulse **Guardar**. La página vuelve a cargar con el valor nuevo.
4. El cambio aplica a cada agente la próxima vez que inicie sesión en la Consola de Agente.

## Cómo comprobar que funciona

Vuelva a abrir **Call Center › Configuración**:

- El campo que cambió muestra el valor nuevo.
- A la derecha, **Estado actual** dice **En ejecución**. Si dice **Detenido**, pulse **Iniciar**.

## Las opciones de la pantalla

### Conexión con Asterisk y estado del marcador

Asterisk es el programa de la central que maneja las llamadas; el marcador se conecta con él para
marcar y para saber qué pasa con cada llamada.

![Configuración: conexión y estado del marcador](../img/callcenter/cc-config-01-conexion.png)

1. **Servidor de Asterisk.** La dirección de la central donde corre Asterisk. Por omisión es la propia
   central. Normalmente se deja como está.
2. **Usuario de Asterisk.** Vacío por omisión: así el marcador usa la cuenta de conexión de la propia
   central y no hace falta escribir nada. Normalmente se deja vacío.
3. **Contraseña de Asterisk.** Solo se llena si escribió un usuario en el campo anterior. Por seguridad,
   la pantalla nunca muestra la contraseña guardada: el campo siempre aparece vacío.
4. **Contraseña de Asterisk (confirmación).** La misma contraseña otra vez.
5. **Estado del marcador.** Muestra si el marcador está **En ejecución** o **Detenido**, con el botón
   para cambiarlo: **Detener** o **Iniciar**.

   > **Importante.** Con el marcador detenido no salen las llamadas de las campañas y la Consola de
   > Agente no puede conectarse. Deténgalo solo cuando nadie esté trabajando.
6. **Guardar.** Guarda todos los campos de la pantalla, los de esta imagen y los de la siguiente.

### Parámetros del marcador

![Configuración: parámetros del marcador](../img/callcenter/cc-config-02-marcador.png)

1. **Umbral de llamada corta.** En segundos. Una llamada contestada que dura menos que esto se cuenta
   como fallida, por ejemplo cuando alguien contesta y cuelga de inmediato. Por omisión, 10.
2. **Retardo hasta la contestación.** En segundos. El tiempo aproximado que tarda un agente en tomar
   una llamada desde que se le asigna. El marcador lo usa para calcular cuántas llamadas puede marcar.
   Por omisión, 8.
3. **Porcentaje de servicio.** Qué tan seguro quiere estar el marcador de que habrá un agente libre
   cuando alguien conteste. Un número más alto marca con más cuidado. Por omisión, 97. Solo acepta
   números: si escribe letras, el valor no se guarda.
4. **Tiempo máximo de marcado por llamada.** En segundos. Si nadie contesta en ese tiempo, la llamada
   se cuenta como fallida. El 0 deja el tiempo normal de la central, unos 30 segundos.
5. **Tiempo máximo de inactividad del agente.** En minutos. Si un agente pasa ese tiempo sin llamadas y
   sin estar en receso, el marcador cierra su sesión. Se aplica desde el siguiente inicio de sesión del
   agente. Por omisión, 15.
6. **Activar la depuración del marcador.** Escribe mensajes detallados en el registro del marcador. Solo
   sirve para que un técnico revise un problema; normalmente se deja apagada.
7. **Registrar todos los eventos de Asterisk recibidos.** Agrega al registro todo lo que Asterisk avisa,
   aunque el marcador no lo use. Funciona solo con la depuración activada. Normalmente se deja apagada.
8. **Registrar los eventos de Asterisk relacionados.** Agrega al registro los avisos de Asterisk sobre
   las variables de cada llamada. Funciona solo con la depuración activada. Normalmente se deja apagada.
9. **Permitir sobrecargar las llamadas salientes.** El marcador marca más números de los que hay agentes
   libres, para compensar las llamadas que nadie contesta. Mantiene a los agentes ocupados, pero puede
   pasar que alguien conteste y tenga que esperar a un agente.
10. **Activar el comportamiento de marcado predictivo.** El marcador calcula cuándo quedará libre cada
    agente y marca antes. Si la apaga, marca solo según los agentes libres en ese momento y no usa los
    campos 1, 2 y 3. Viene encendida.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| **Estado actual** dice **Detenido** | Pulse **Iniciar**. Si vuelve a **Detenido**, avise al técnico. |
| Después de **Guardar**, un campo vuelve a su valor anterior | Los campos de números solo aceptan dígitos. Escriba el número sin letras ni espacios. |
| La Consola de Agente no se conecta | Revise que el marcador esté **En ejecución**. |

## Para el técnico

- El marcador es el servicio `tlania-dialer`: `systemctl status tlania-dialer`.
- Su registro está en `/opt/tlania/dialer/dialerd.log`; las tres casillas de registro escriben ahí.
- Con el usuario de Asterisk vacío, el marcador toma la cuenta AMI de `/etc/asterisk/manager.conf`.

---

[← Anterior](00-centro-de-llamadas.md) · [Inicio](../README.md) · [Centro de llamadas](00-centro-de-llamadas.md) · [Siguiente →](02-usuarios-eccp.md)
