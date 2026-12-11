<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Superfecta CID

**Para qué sirve.** Es un buscador de nombres más completo: consulta varias fuentes a la vez (agendas,
servicios de internet, sistemas de clientes) para mostrar quién llama, y puede marcar llamadas de spam.
Muchas fuentes son de otros países y conservan su nombre original en inglés.

**Dónde está.** PBX › Configuración PBX › Administración › Superfecta CID.

## Paso a paso: crear un esquema básico

1. Pulse **Añadir**. En **Nombre del esquema** escriba un nombre.
2. En **Fuentes** pase a «Habilitado» las fuentes que quiera usar (por ejemplo, la agenda de Asterisk).
3. Pulse **Enviar** y **Aplicar Cambios**.
4. En la ruta entrante, active **Habilitar Superfecta CID** y elija el esquema.

## Las opciones de la pantalla

![Superfecta CID, parte 1](../img/pbx/superfecta-01.png)

1. **Nombre del esquema.** El nombre del esquema (un conjunto de fuentes y reglas). No puede repetirse.
2. **Tiempo máximo de búsqueda.** Segundos máximos que se espera a cada fuente. Si no responde a tiempo, se pasa a
   la siguiente. Normalmente se deja como está.
3. **Procesador Superfecta.** «MULTI» consulta todas las fuentes al mismo tiempo; «SINGLE» las consulta
   una por una, en orden. Normalmente se deja como está.
4. **Tiempo máximo para Multifecta.** Con «MULTI», segundos durante los cuales se respeta el orden de las fuentes.
   Pasado ese tiempo, se toma la primera que responda. Normalmente se deja como está.
5. **URL para prefijo CID.** Una dirección web opcional de la que se obtiene un texto para poner delante del
   nombre (máximo 10 caracteres). Normalmente se deja vacío.

![Superfecta CID, parte 2](../img/pbx/superfecta-02.png)

1. **Fuentes.** La lista de fuentes donde buscar el nombre. Cada una se activa con «Habilitado» o se
   apaga con «Deshabilitado», y se ordena arrastrándola. La primera, «Abandon lookup», pone un nombre fijo
   y detiene la búsqueda. «Asterisk Phonebook» y «Superfecta Cache» son agendas internas y muy
   rápidas. Las fuentes con nombre de país (AU, UK, DE, SE…) solo sirven para ese país, y varias
   requieren cuenta en un servicio externo. Las que empiezan con «Send to» no buscan: envían el aviso
   de la llamada a otro sistema. La fuente «OpenCNAM» consulta la versión 3 del servicio por HTTPS, con un máximo de 3 segundos
   por consulta, y usa la Cuenta SID y el Token que se escriben en sus ajustes. Deje apagado lo que no use.

![Superfecta CID, parte 3](../img/pbx/superfecta-03.png)

1. **Reglas DID.** Para qué números entrantes se usa este esquema. Vacío significa todos. Normalmente se
   deja vacío.
2. **Reglas CID.** Reglas para ajustar el número de quien llama antes de buscarlo (quitar o agregar un
   prefijo, como el código de país). Vacío significa cualquier número. Lo configura el técnico.
3. **Texto SPAM.** Texto que se agrega delante del nombre cuando la llamada se detecta como spam, por
   ejemplo «SPAM».
4. **Sustituir con texto SPAM.** Si se activa, el texto anterior reemplaza el nombre por completo en lugar
   de ir delante.
5. **Activar intercepción SPAM.** Si se activa, las llamadas de spam se pueden desviar o cortar.
6. **Número telefónico.** Sección **Test de búsqueda de número telefónico**: escriba un número y
   pulse **Depurar** para
   probar el esquema.
7. **Testear todos los esquemas CID.** Si se activa, la prueba usa todos los esquemas; si no, se
   detiene en el primero que encuentre un resultado.
8. **Nivel de depuración.** Cuánto detalle muestra la prueba. Normalmente se deja «INFO».

> **Importante.** En la 0.1.0-beta.1 el interruptor **Testear todos los esquemas CID** no hace su
> trabajo: al pulsarlo cambia **Activar intercepción SPAM**. Si lo toca, revise que **Activar
> intercepción SPAM** quedó como usted quiere antes de pulsar **Enviar**. La corrección llega con la
> versión siguiente.

---

[← Anterior](17-fuentes-de-identificador-de-llamante.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](19-establecer-identificador-de-llamante.md)
