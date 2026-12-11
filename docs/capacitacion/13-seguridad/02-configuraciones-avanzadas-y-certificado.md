<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Configuraciones avanzadas y certificado HTTPS

**Para qué sirve.** Aquí se cambian opciones que afectan la forma de entrar a la central y la
contraseña de la base de datos y de la administración web. También se prepara el certificado HTTPS (el
«candado» que cifra la conexión del navegador y quita el aviso de «sitio no seguro»).

**Dónde está.** Seguridad › Configuraciones Avanzadas y Seguridad › Certificado HTTPS.

## Configuraciones avanzadas

![Configuraciones avanzadas](../../manual/img/ui/seguridad/03-configuraciones-avanzadas.png)

1. **Guarda los cambios de esta página.**
2. **Habilita el acceso directo y las llamadas SIP anónimas.** Son opciones que abren la central; normalmente se dejan como están.
3. **Nueva contraseña de la base de datos y de la administración web.** Es una sola contraseña para ambas cosas.
4. **Confirmación de la contraseña.** Si no coincide con la anterior, la página avisa y no cambia nada.

> **Importante.** Cambie la contraseña solo cuando tenga la nueva anotada en un lugar seguro: sirve
> para la base de datos y para entrar como administrador.

> **Nota.** Con PJSIP (el tipo de extensión actual) la opción de llamadas SIP anónimas no aplica y
> la página lo indica.

## Certificado HTTPS

![Certificado HTTPS (Let's Encrypt)](../../manual/img/ui/seguridad/04-certificado-https.png)

1. **Aviso: se debe entrar por un nombre de dominio válido, no por la dirección IP.** Let's Encrypt (el servicio gratuito que emite el certificado) solo valida nombres de dominio. El aviso aparece solo cuando usted entró a la interfaz por la dirección IP.

La pantalla ofrece dos caminos:

- **Pedirlo directamente.** Sirve si la central se puede alcanzar desde internet por los puertos 80 y
  443. Entre a la interfaz con un nombre de dominio que apunte a la central, escriba el **Dominio** y
  su **Email** y pulse **Instalar**. Cuando ya hay un certificado emitido aparece además **Renovar**,
  para renovarlo; para ensayar sin emitir un
  certificado real, marque **Certificado de Pruebas**.
- **Validar por DNS.** Más abajo está el asistente **Configurar la validación del certificado por DNS
  (DNS-01 con acme-dns)**. Sirve aunque la central no sea accesible desde internet y aunque usted
  haya entrado por la dirección IP.

> **¿Qué es el DNS?** El «directorio» de internet que traduce un nombre (`pbx.suempresa.com`) en la
> dirección IP de un equipo. Lo modifica quien administra su dominio. Un **registro A** une el nombre
> con una dirección IP; un **registro CNAME** hace que un nombre apunte a otro nombre.

### Preparar la validación por DNS

> **Importante.** Este asistente **solo guarda la configuración; no solicita el certificado.**

1. **Paso 1. Dominio e IP.** Escriba el **Dominio** (por ejemplo `pbx.suempresa.com`) y pulse
   **Comprobar registro A**. Si el mensaje dice «El dominio apunta a esta central», siga. Si dice que
   el dominio todavía no tiene registro A o que no apunta a la IP de esta central, pida a quien
   administra su dominio que cree o corrija el registro que muestra la página.
2. **Paso 2. acme-dns y CNAME.** Escriba la dirección del **Servidor acme-dns** (empieza con
   `https://`) y pulse **Generar CNAME**; si ya tiene una cuenta de acme-dns, pegue sus datos en
   **Importar cuenta existente** y pulse **Importar cuenta**. Pida que creen en su DNS el registro
   CNAME que muestra la página y pulse **Comprobar CNAME**: debe decir «El registro CNAME apunta a la
   cuenta de acme-dns».
3. **Paso 3. Correo, prueba y Telegram.** Escriba su correo; marque **Certificado de prueba
   (staging)** si solo quiere ensayar; si quiere avisos por Telegram, escriba el **Token del bot de
   Telegram** y el **chat_id de Telegram** y pulse **Probar Telegram**. Al final pulse **Guardar
   configuración**: debe aparecer «Se guardó la configuración.» y el cuadro **Configuración
   guardada** muestra lo que quedó guardado.

> **¿Qué es acme-dns?** Un servicio auxiliar que permite a Let's Encrypt comprobar que el dominio es
> suyo sin abrir puertos en la central. Usted crea una sola vez en su DNS un registro CNAME que apunta
> a una cuenta de ese servicio.

## Para el técnico

- El asistente guarda la configuración en `/etc/tlania/acme` mediante el ayudante `acme_config`; no
  emite certificados.
- **Probar Telegram** necesita el paquete `tlania-acme-client` (programa `tlania-notify`); sin él, la
  página lo indica.
- Pedir el certificado directamente necesita los paquetes `certbot` y `python3-certbot-apache`; si
  faltan, la página lo indica.

---

[← Anterior](01-auditoria-y-claves-debiles.md) · [Inicio](../README.md) · [Seguridad](00-seguridad.md) · [Siguiente →](03-reglas-del-cortafuegos.md)
