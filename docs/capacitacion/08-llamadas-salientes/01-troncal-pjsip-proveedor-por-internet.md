<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Troncal PJSIP (proveedor por Internet)

**Para qué sirve.** Conecta la central con un proveedor de telefonía por Internet. Ejemplo: la
oficina contrata diez líneas con un proveedor SIP para no depender de líneas físicas; con esta
troncal, las llamadas a celulares salen por Internet.

**Dónde está.** PBX › Configuración PBX › Conectividad › Líneas troncales › **Añadir línea troncal PJSIP**.

## Paso a paso: conectar un proveedor por Internet (ejemplo con netelip)

Este ejemplo usa una **Línea SIP** de netelip, un proveedor por Internet que se probó en la central
de laboratorio. Con otro proveedor los pasos son los mismos; cambian los datos.

**Antes de empezar.** Tenga a mano lo que le entregó el proveedor. En el panel de netelip están en
el **Configurador de Dispositivos** de la Línea SIP:

| Dato | En este ejemplo |
|---|---|
| Usuario | el usuario de la Línea SIP (un número largo) |
| Contraseña | la contraseña de la Línea SIP |
| Servidor | `sip-am.netelip.com` (servidor de netelip para América) |
| Llamadas simultáneas contratadas | 10 |

Entre a **PBX › Configuración PBX › Conectividad › Líneas troncales** y pulse **Añadir línea
troncal PJSIP**.

### Paso 1. Nombre de la troncal

![Nombre de la troncal del proveedor](../img/pasos/netelip-01-nombre.png)

1. **Nombre de la línea troncal.** Escriba `netelip`.
2. **CallerID Saliente.** Déjelo vacío: netelip muestra el número de su cuenta. Al guardar, el
   navegador pregunta si desea continuar sin CallerID; pulse **Aceptar**.
3. **Canales máximos.** Escriba `10`, las llamadas simultáneas que contrató. Así la central nunca
   intenta una llamada que el proveedor va a rechazar.

### Paso 2. Reglas de marcado: el formato que pide netelip

netelip solo acepta los números de México en formato internacional, con `0052` delante de los 10
dígitos. Baje a **Reglas de Manipulación Número Marcado**.

![Reglas de marcado de la troncal del proveedor](../img/pasos/netelip-01b-reglas.png)

1. **anteponer.** Escriba `0052`.
2. **prefijo.** Déjelo vacío.
3. **patrón de coincidencia.** Escriba `NXXXXXXXXX`: diez dígitos.

> **Si su proveedor pide otro prefijo.** Cualquier prefijo que el proveedor exija (por ejemplo
> `0052` más los 10 dígitos, o el que indique su contrato) se escribe en estas mismas **Reglas de
> Manipulación Número Marcado** de la troncal, en **anteponer**, con el **patrón de coincidencia**
> de los números a los que se aplica. Así la ruta no cambia.

> **Importante.** Ponga el `0052` aquí, en la troncal, y no en la ruta. Lo que se antepone en la ruta
> se manda a todas sus troncales: si netelip falla y la ruta pasa a otra troncal (por ejemplo, la
> línea analógica u otra central), esa troncal recibiría el número con `0052` y no podría marcarlo.
> En la central de prueba, con el `0052` en la troncal, las llamadas salieron por netelip y, con
> netelip deshabilitada, pasaron a la otra central con los 10 dígitos y salieron por su línea
> analógica.
>
> Con otro formato, netelip no deja pasar la llamada: con los 10 dígitos solos no contesta, y con
> `52` o `521` delante responde «número no encontrado».

### Paso 3. Datos de la conexión

Baje hasta **Configuración PJSIP**.

> **Importante: escriba primero 4 y 5, y el Usuario después.** Los números de la imagen siguen el
> orden de la pantalla, pero llene los campos en este orden: **Autenticación** (4), **Registro**
> (5), **Usuario** (2) y **Contraseña** (3). En algunas versiones, al cambiar **Autenticación** la
> pantalla borra el **Usuario** y la central se registraría con el nombre de la troncal; el proveedor
> responde «403» y el registro queda **Rejected**. Antes de pulsar **Enviar**, compruebe que el
> **Usuario** sigue escrito.

![Datos PJSIP del proveedor](../img/pasos/netelip-02-pjsip.png)

1. **Nombre de la línea troncal.** Un nombre corto sin espacios: `netelip`.
2. **Usuario.** El usuario de la Línea SIP. En la imagen está difuminado.
3. **Contraseña.** La contraseña de la Línea SIP. La pantalla la muestra con puntos.
4. **Autenticación.** Déjela en **Saliente**: la central se identifica ante el proveedor.
5. **Registro.** Déjelo en **Enviar**: la central avisa al proveedor dónde está.
6. **Servidor SIP.** Escriba `sip-am.netelip.com`.
7. **Puerto Servidor SIP.** Escriba `5060`.
8. **Enviar.** Guarda la troncal.

Más abajo, en **Codecs de Audio**, deje marcados solo los dos que usa la telefonía en México.

![Códecs de la troncal del proveedor](../img/pasos/netelip-02b-codecs.png)

1. **ulaw.** Marcado.
2. **alaw.** Marcado.
3. **gsm.** Desmárquelo, y también **g726** y **g722**.

> **Importante.** Si la troncal ofrece **gsm**, netelip lo elige y en la central de prueba la persona
> del celular no se oyó: a la oficina solo llegó un tono fijo. Con **ulaw** y **alaw** se oyó en los
> dos sentidos.

### Paso 4. Aplique los cambios

![Aplicar la troncal del proveedor](../img/pasos/netelip-03-aplicar.png)

1. **Aplicar Cambios.** Púlselo.
2. **netelip (pjsip).** La troncal ya está en la lista.

> **¿Qué es el registro?** Es el «aviso» que la central envía al proveedor para decirle «aquí
> estoy, mándame las llamadas». Si el registro falla, no entran ni salen llamadas por esa troncal.

### Paso 5. Compruebe el registro

Entre a **PBX › Herramientas › Asterisk-Cli**.

![La troncal registrada con el proveedor](../img/pasos/netelip-04-registro.png)

1. **Comando.** Escriba `pjsip show registrations`.
2. **Ejecutar.** Púlselo.
3. **Registered.** La línea de `netelip` dice **Registered** (registrada). Si dice **Rejected** o
   **Unregistered**, revise el usuario, la contraseña y el servidor del paso 3.

> **Consejo.** El estado también se ve en **Información sobre Asterisk › Registros**. Si la tabla no
> cabe, desplácela hacia la derecha dentro de su recuadro para ver la columna del estado.

## Paso a paso: la ruta «Por_netelip»

Entre a **Conectividad › Rutas salientes** y pulse **Añadir**.

### Paso 1. Nombre de la ruta

![Nombre de la ruta por el proveedor](../img/pasos/netelip-05-ruta-nombre.png)

1. **Nombre de Ruta.** Escriba `Por_netelip` (sin espacios ni acentos).

### Paso 2. Qué números usan la ruta

![Patrón de la ruta por el proveedor](../img/pasos/netelip-06-ruta-patron.png)

1. **anteponer.** Déjelo vacío.
2. **prefijo.** Déjelo vacío.
3. **patrón de coincidencia.** Escriba `NXXXXXXXXX`: diez dígitos, como los celulares y fijos de
   México.

### Paso 3. Por dónde salen

![Troncal de la ruta por el proveedor](../img/pasos/netelip-07-ruta-troncal.png)

1. **Secuencia de troncal.** Elija `netelip`.
2. **Enviar.** Guarda la ruta. Después pulse **Aplicar Cambios**: mientras no lo haga, la ruta no
   entra al plan de marcado de la central y las llamadas no salen por ella.

![Ruta por el proveedor creada](../img/pasos/netelip-08-ruta-aplicada.png)

1. **Por_netelip.** La ruta ya está en la lista.

> **¿Qué es `9_outside`?** Una ruta que Tlania trae de fábrica para marcar `9` antes del número. Nace
> **sin troncal**, a propósito: así ninguna troncal nueva queda conectada a ella sin que usted lo
> decida. Mientras no tenga troncal, una llamada que empiece con `9` no sale y se oye el aviso de que
> todas las líneas están ocupadas. Si quiere usarla, ábrala y elija la troncal en **Secuencia de
> troncal**.

## Cómo comprobar que funciona

- **Salida.** Desde una extensión, marque un celular de 10 dígitos. Debe sonar, y en **Reportes ›
  Reporte CDR** la llamada aparece con el canal `PJSIP/netelip`.
- **Entrada.** Llame desde un celular al número que le dio el proveedor. Para que la llamada llegue
  por el registro, en el panel de netelip el número debe estar **asociado a la Línea SIP**. Si está
  en **SIP Trunking**, netelip lo manda a la dirección IP pública de la oficina y el router tiene
  que pasar esas llamadas a la central.

> **Importante.** Cada llamada de salida usa minutos o saldo del proveedor. En el laboratorio la
> cuenta tiene una bolsa de minutos solo para celulares de México; las llamadas de entrada no se
> descuentan.

## Las opciones de la pantalla

![Troncal PJSIP (proveedor por Internet), parte 1](../img/pbx/trunks-pjsip-01.png)

1. **Nombre de la línea troncal.** Nombre descriptivo para reconocer la troncal en las listas.
   Use algo claro, como «Proveedor Internet».
2. **CallerID Saliente.** El número que verá la persona a la que usted llama, para las llamadas que
   salen por esta troncal. Si escribe la palabra «hidden» delante del número, se oculta el número,
   siempre que la línea lo permita. Normalmente se pone el número principal de la empresa.
3. **Opciones CID.** Decide qué número de identificación puede salir por esta troncal.
   **Permitir Cualquier CID** deja pasar todos. **Bloquear CID Foráneos** bloquea los números de
   llamadas desviadas desde fuera de la central. **Remover CNAM** quita el nombre y deja solo el
   número. **Forzar CID del Troncal** usa siempre el CallerID de esta troncal, salvo en rutas de
   emergencia. Normalmente se deja en **Permitir Cualquier CID**.
4. **Canales máximos.** Cuántas llamadas salientes pueden ir a la vez por esta troncal. Las
   entrantes no cuentan. Vacío significa sin límite. Póngale el número de líneas que contrató.
5. **Opciones Dial de Asterisk.** Opciones técnicas de marcación para esta troncal. Solo cambian
   si marca **Invalidar**. Normalmente se deja como está.
6. **Continuar si da Ocupado.** Si la troncal responde «ocupado» o «número inválido», la central
   prueba con la siguiente troncal de la ruta. Sin marcar, solo pasa a la siguiente cuando hay
   congestión (todas las líneas ocupadas). Normalmente se deja sin marcar.
7. **Deshabilitar línea troncal.** Apaga esta troncal en todas las rutas donde se usa, sin
   borrarla. Útil si el proveedor tiene una falla.
8. **Reglas de Manipulación Número Marcado.** Cambian el número antes de enviarlo por esta
   troncal, con los cuadros **anteponer**, **prefijo** y **patrón de coincidencia** (vea la tabla
   de símbolos al inicio del capítulo). La primera regla que coincide se aplica y las demás se
   ignoran. Todo es opcional; si no hay reglas, el número sale igual.
9. **Asistente de reglas de marcación.** Una lista con reglas listas para usar, por ejemplo
   «marcar siempre con prefijo» o «subir desde CSV» (cargar los patrones desde una hoja de
   cálculo). Algunas opciones solo sirven para Norteamérica. Normalmente no se usa.
10. **Prefijo de marcación externa.** Dígitos que se agregan a todas las llamadas de esta troncal.
    Sirve, por ejemplo, si la troncal está detrás de otra central que pide un 9. En la mayoría de
    los casos se deja en blanco.
11. **Nombre de la línea troncal** (Configuración PJSIP). Nombre técnico único de la troncal, sin
    espacios. Ejemplo: «proveedor-internet».
12. **Usuario.** El usuario que le dio el proveedor para conectarse.
13. **Contraseña.** La contraseña que le dio el proveedor. No la comparta.
14. **Autenticación.** Cuándo se pide usuario y contraseña. Con un proveedor, lo habitual es
    **Saliente** (la central se identifica ante el proveedor).
15. **Registro.** Cuándo se usa el registro. Con un proveedor, lo habitual es **Enviar**.

![Troncal PJSIP (proveedor por Internet), parte 2](../img/pbx/trunks-pjsip-02.png)

1. **Servidor SIP.** El nombre o la dirección del servidor de su proveedor, por ejemplo
   «proveedor.ejemplo». Lo indica el proveedor.
2. **Puerto Servidor SIP.** El puerto en el que escucha el proveedor. Lo indica el proveedor.
3. **Contexto.** Dónde entran en la central las llamadas que llegan por esta troncal. Viene con
   «from-pstn». Normalmente se deja como está.
4. **Transporte.** La forma de conexión: **UDP**, **TCP** o **TLS** (cifrada). Use la que indique
   el proveedor; casi siempre es **UDP**.
5. **Modo DTMF.** Cómo se envían los tonos de las teclas (por ejemplo, cuando marca una opción de
   un menú). **Automático** funciona con la mayoría de los proveedores.
6. **Dominio de origen.** Dominio que la central pone como remitente al llamar. Solo si el proveedor lo
   pide.
7. **Usuario de origen.** Usuario que la central pone como remitente al llamar. Solo si el proveedor lo
   pide.
8. **Usuario de contacto.** Extensión o usuario con que se identifican las llamadas que entran.
   Si se deja vacío, vale «s». Normalmente se deja como está.
9. **Intervalo de Reintento General.** Segundos que espera la central antes de volver a intentar
   el registro. Viene en 60. Normalmente se deja como está.
10. **Reintentos Máximos.** Cuántas veces reintenta el registro antes de rendirse. Viene en 10.
    Normalmente se deja como está.
11. **Expiración.** Cada cuántos segundos se renueva el registro. Viene en 3600. Normalmente se
    deja como está.
12. **Frecuencia Qualify.** Cada cuántos segundos la central comprueba que el proveedor responde.
    Viene en 60. Normalmente se deja como está.
13. **Activar o no Encriptación de Medios.** Cifra la voz (SRTP). Actívelo solo si el proveedor
    lo ofrece.
14. **RTP Simétrico.** Ajuste técnico del envío de la voz. Casi siempre debe estar en **Sí**.
15. **Reescribir Contacto.** Corrige la dirección de la central cuando está detrás de un router.
    Normalmente se deja en **Sí**.
16. **Progreso Inband.** Cómo se indica que el teléfono de destino está sonando. Normalmente se
    deja en **No**.
17. **Rechazo Auth Permanente.** Si es **Sí**, un error de usuario o contraseña se trata como
    definitivo y la central deja de intentar. Normalmente se deja en **No**.

![Troncal PJSIP (proveedor por Internet), parte 3](../img/pbx/trunks-pjsip-03.png)

1. **Medios Directos.** Permite que la voz viaje directamente entre los equipos sin pasar por la
   central. Normalmente se deja en **No**.
2. **Confiar RPID/PAI.** Acepta el número de identificación que envía el proveedor en ciertos
   datos técnicos. Normalmente se deja en **No**, salvo que el proveedor lo pida.
3. **Soporte T.38 UDPTL.** Activa T.38, una forma especial de enviar faxes por Internet. Solo si
   usa fax y el proveedor lo admite.
4. **T.38 UDPTL NAT.** Ajuste de T.38 para cuando la central está detrás de un router. Normalmente
   se deja como está.
5. **Corrección Errores T.38 UDPTL.** Método para corregir errores en los faxes T.38. Normalmente
   se deja en **Ninguno**.
6. **Detección de Fax.** Si detecta el tono de un fax, envía la llamada a la extensión de fax.
   Actívelo solo si recibe faxes por esta troncal.
7. **Coincidencia (permitir).** Las direcciones desde las que se aceptan llamadas de esta troncal.
   Si se deja en blanco, la central lo llena sola. Normalmente se deja en blanco.
8. **Admitir Path.** Ajuste técnico del registro para ciertos servidores intermedios.
   Normalmente se deja en **No**.
9. **Proxy saliente.** Un servidor intermedio por el que deben pasar las llamadas. Solo si el
   proveedor lo indica.
10. **Usuario igual a teléfono (user=phone).** Marca el número como número telefónico en los datos
    que se envían. Solo si el proveedor lo pide; normalmente se deja en **No**.
11. **Stir/Shaken.** Sistema de verificación del número que llama, usado por algunos proveedores
    contra las llamadas falsas. Normalmente se deja como está.

![Troncal PJSIP (proveedor por Internet), parte 4](../img/pbx/trunks-pjsip-04.png)

1. **Códecs.** El códec es la forma en que se «empaqueta» la voz para enviarla. Marque los que
   acepte su proveedor; los demás se desactivan. Arrastre para cambiar el orden de preferencia.
   Si no sabe, deje los que vienen marcados.

---

[← Anterior](00-llamadas-salientes.md) · [Inicio](../README.md) · [El PBX: llamadas que salen](00-llamadas-salientes.md) · [Siguiente →](02-troncal-dahdi-linea-analogica.md)
