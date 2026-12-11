<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Nueva extensión analógica (DAHDI)

**Para qué sirve.** Crea una extensión para un teléfono analógico (el teléfono tradicional de cable)
conectado a una tarjeta telefónica dentro de la central. Por ejemplo: el teléfono de la caseta de
vigilancia o una máquina de fax antigua.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Extensiones. Elija el tipo de dispositivo
DAHDI y pulse **Enviar**. Solo sirve si la central tiene una tarjeta con puertos para teléfonos.

> **¿Qué es FXS?** Es el tipo de puerto de la tarjeta donde se conecta un teléfono analógico. Cada
> puerto FXS es un «canal», y cada canal se asigna a una sola extensión.

## Paso a paso: crear la extensión 150 de Vigilancia

1. Entre a Extensiones, elija el tipo DAHDI y pulse **Enviar**.
2. Escriba `150` en **Extensión del usuario** y `Vigilancia` en **Nombre para mostrar**.
3. En **Canal** (está en la sección **Opciones del dispositivo**), elija el puerto donde está conectado el teléfono. Si la central no tiene puertos FXS libres,
   la lista no aparece: escriba el número del canal en el campo de texto **Canal**, que muestra el aviso
   «No hay canales DAHDI libres».
4. Pulse **Enviar** y luego **Aplicar Cambios**.
5. Descuelgue el teléfono y llame a otra extensión para comprobarlo.

## Las opciones de la pantalla

Los campos son los mismos que en la extensión PJSIP, salvo **Canal**, **Grupo de llamada** y
**Grupo de captura**, que son propios de los teléfonos analógicos y están en la sección **Opciones
del dispositivo**. Esta extensión no tiene contraseña de dispositivo.

![Nueva extensión analógica (DAHDI), parte 1](../img/pbx/extensions-dahdi-01.png)

1. **Extensión del usuario.** El número interno de la extensión, por ejemplo 150. Debe ser único.
2. **Nombre para mostrar.** El nombre que verán los demás en su pantalla. Solo un nombre, no un número.
3. **Alias de CallerID numérico.** Otro número para mostrar en llamadas internas. Normalmente vacío.
4. **Alias SIP.** Un nombre fácil para llamar a la extensión por dirección SIP. Normalmente vacío.
5. **Detección de Estado en Cola.** Si la cola revisa si la extensión está libre. Deje **Usar Estado**.
6. **CID saliente.** El identificador que se envía al llamar hacia afuera. Vacío para usar el de la troncal.
7. **Opciones de marcado de Asterisk.** Ajustes técnicos de cómo suena la extensión. Normalmente se deja como está.
8. **Duración de timbrado.** Cuánto suena antes de ir al buzón de voz. Normalmente **Por defecto**.
9. **Duración de Timbrado Redirección de Llamada.** Cuánto suena una llamada desviada. Normalmente **Por defecto**.
10. **Límite Llamadas Salientes Simultáneas.** Máximo de llamadas hacia afuera al mismo tiempo; un número bajo protege contra abusos.
11. **Llamada en espera.** Si avisa de una segunda llamada mientras habla. Normalmente **Habilitar**.
12. **Auto Contestar Internas.** Con **Intercomunicador**, las llamadas internas se contestan solas. Normalmente **Deshabilitar**.
13. **Filtrado de llamadas.** Pide a quien llama su nombre antes de pasar la llamada. Normalmente **Deshabilitar**.
14. **Marcado sin Pin.** Evita que esta extensión tenga que escribir el PIN de las rutas de salida. Normalmente **Deshabilitar**.
15. **CID de emergencia.** El número que se envía al marcar a emergencias. Solo si su proveedor lo indica.

![Nueva extensión analógica (DAHDI), parte 2](../img/pbx/extensions-dahdi-02.png)

1. **Descripción del DID.** Un nombre para la línea directa, por ejemplo «Fax».
2. **Añadir DID entrante.** El número directo (DID) que llega a esta extensión, tal como lo entrega su proveedor. Vacío si no tiene.
3. **Añadir CID saliente.** Opcional: limita la línea directa a llamadas de cierto número. Normalmente vacío.
4. **Estado.** Enciende o apaga el buzón de voz de esta extensión.
5. **Contraseña del buzón de voz.** Clave numérica para escuchar los mensajes; se cambia con *98.
6. **Dirección de email.** El correo al que se envían los mensajes de voz.
7. **Dirección Email Secundaria.** Un correo adicional que recibe un aviso corto de cada mensaje.
8. **Enviar mensajes del buzón de voz adjuntos en el email.** Con **sí**, el mensaje llega como archivo de audio en el correo.
9. **Decir CID.** Con **sí**, se dice el número de quien llamó antes de cada mensaje.
10. **Decir fecha y hora.** Con **sí**, se dice la fecha y la hora de cada mensaje.
11. **Eliminar mensaje de voz.** Con **sí**, borra el mensaje después de enviarlo por correo. Normalmente **no**.
12. **Opciones del buzón de voz.** Ajustes avanzados separados por «|». Normalmente vacío.
13. **Contexto del buzón de voz.** Ajuste interno; normalmente «default». Normalmente se deja como está.

![Nueva extensión analógica (DAHDI), parte 3](../img/pbx/extensions-dahdi-03.png)

1. **Código de idioma.** El idioma de las grabaciones de voz, por ejemplo «es». Vacío usa el idioma general.
2. **Canal.** El canal FXS: el puerto de la tarjeta telefónica donde está conectado el teléfono analógico. Elija el puerto donde conectó el cable del teléfono. En esta versión el campo está antes, en **Opciones del dispositivo** (vea la imagen de abajo), no después de **Código de idioma**.
3. **Llamadas Entrantes Externas.** Grabar las llamadas recibidas desde afuera: **Siempre**, **Indistinto** (deciden las reglas generales) o **Nunca**.
4. **Llamadas Salientes Externas.** Grabar las llamadas hechas hacia afuera. Normalmente **Indistinto**.
5. **Llamadas Entrantes Internas.** Grabar las llamadas recibidas de otras extensiones. Normalmente **Indistinto**.
6. **Llamadas Salientes Internas.** Grabar las llamadas hechas a otras extensiones. Normalmente **Indistinto**.
7. **Grabación a Demanda.** Permite empezar a grabar una llamada con una tecla. Viene en **Deshabilitar**.
8. **Política de Prioridad de Grabación.** Quién gana si dos extensiones tienen reglas de grabación distintas. Normalmente 10.
9. **Servicio de Dictado.** Enciende o apaga el dictado (notas de voz enviadas por correo). Viene **Deshabilitado**.
10. **Formato de Dictado.** Tipo de archivo de los dictados. Normalmente se deja como está.
11. **Dirección de Email.** El correo al que se envían los dictados.
12. **Localizador VmX™.** Menú en el saludo del buzón para que quien llama marque 0, 1 o 2 y vaya a otro destino. Viene **Deshabilitado**.
13. **Usar cuando.** En qué saludo aparece ese menú: **No disponible**, **Ocupado** o ambos.
14. **Instrucciones del buzón de voz.** Si se oyen las instrucciones normales del buzón tras el saludo, o solo un tono.

Cuando la central no tiene canales FXS libres, **Canal** es un campo de texto, visible y obligatorio, donde se escribe
el número del puerto (por ejemplo `7`).

![Campo de texto Canal de una extensión DAHDI](../img/pbx/extensions-dahdi-canal.png)

1. **Canal.** Escriba el número del puerto (en el ejemplo, `7`). Se encuentra en la sección
   **Opciones del dispositivo**, junto con los dos campos siguientes, y el aviso «No hay canales
   DAHDI libres» se repite en esa sección.

Justo debajo de **Canal** están dos campos más, que normalmente se dejan vacíos: **Grupo de
llamada** (agrupa extensiones para que una pueda contestar la llamada que suena en otra del mismo
grupo) y **Grupo de captura** (los grupos de llamada cuyas llamadas puede contestar esta extensión).

![Nueva extensión analógica (DAHDI), parte 4](../img/pbx/extensions-dahdi-04.png)

1. **Al pulsar 0.** Destino al marcar 0 en el saludo; con **Ir al operador**, la operadora.
2. **Al pulsar 1.** Destino al marcar 1, por ejemplo el celular de la persona. Pruébelo.
3. **Al pulsar 2.** Destino al marcar 2. Grabe un saludo que lo explique y pruébelo.
4. **No Atiende.** Adónde va la llamada si nadie contesta. Normalmente el buzón de voz.
5. **Prefijo CID.** Texto que se agrega al nombre de quien llama al enviarlo a **No Atiende**. Normalmente vacío.
6. **Ocupado.** Adónde va la llamada si la extensión está ocupada o la rechaza. Normalmente el buzón de voz.
7. **Prefijo CID.** Texto que se agrega al nombre al enviarlo a **Ocupado**. Normalmente vacío.
8. **Inalcanzable.** Adónde va la llamada si el dispositivo está desconectado. Normalmente el buzón de voz.
9. **Prefijo CID.** Texto que se agrega al nombre al enviarlo a **Inalcanzable**. Normalmente vacío.

---

[← Anterior](02-nueva-extension-webrtc.md) · [Inicio](../README.md) · [El PBX: extensiones y teléfonos](00-extensiones.md) · [Siguiente →](04-nueva-extension-virtual.md)
