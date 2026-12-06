<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Troncal IAX2

**Para qué sirve.** IAX2 es otra forma de conectar la central por Internet, usada sobre todo
para unir dos centrales Asterisk entre sí. Ejemplo: la oficina central y una sucursal, cada una
con su propia central, se llaman entre extensiones sin pagar llamadas.

**Dónde está.** PBX › Configuración PBX › Conectividad › Líneas troncales › **Añadir línea troncal IAX2**.

## Paso a paso: unir dos centrales Tlania

Ejemplo: la **oficina** tiene una central con las extensiones 101 a 199 y la **sucursal** tiene otra
con las 201 a 299. Con una troncal IAX2 en cada una, desde la oficina se marca `201` y suena en la
sucursal, sin pagar llamadas. Las dos centrales deben verse por la red (la misma red, o una red
privada virtual entre las dos oficinas).

**Antes de empezar.** Decida estos datos; se usan en las dos centrales:

| Dato | En la oficina | En la sucursal |
|---|---|---|
| Dirección IP de la otra central | la de la sucursal, por ejemplo `192.0.2.20` | la de la oficina, por ejemplo `192.0.2.10` |
| Nombre de la troncal | `sucursal208` | `oficina205` |
| Usuario con que llama a la otra | `desde205` | `desde208` |
| Usuario con que la otra le llama | `desde208` | `desde205` |
| Contraseña | la misma, larga, en las dos | la misma, larga, en las dos |

Los pasos 1 a 4 son de la oficina. En la sucursal se hacen igual, con los datos de su columna.

Entre a **PBX › Configuración PBX › Conectividad › Líneas troncales** y pulse **Añadir línea
troncal IAX2**.

### Paso 1. Nombre de la troncal

![Nombre de la troncal IAX2](../img/pasos/iax-01-nombre.png)

1. **Nombre de la línea troncal.** Escriba `Sucursal 208`.
2. **CallerID Saliente.** Déjelo vacío: la otra central ve el número de la extensión que llama. Al
   guardar, el navegador pregunta si desea continuar sin CallerID; pulse **Aceptar**.

### Paso 2. Cómo llama a la otra central

Baje hasta **Opciones salientes**.

![Datos para llamar a la otra central](../img/pasos/iax-02-saliente.png)

1. **Nombre de la línea troncal.** Escriba `sucursal208`.
2. **Detalles del par.** Borre la plantilla y escriba, una por línea: `host=` y la dirección IP de
   la otra central; `username=desde205`; `secret=` y la contraseña; `type=peer`; y `qualify=yes`,
   para que la central revise cada minuto que la otra responde.

### Paso 3. Cómo recibe las llamadas de la otra central

![Datos para recibir llamadas de la otra central](../img/pasos/iax-03-entrante.png)

1. **Contexto del usuario.** Escriba `desde208`: el usuario con que la otra central le llama.
2. **Detalles del usuario.** Escriba `secret=` y la misma contraseña, `type=user` y
   `context=from-internal`. Con `from-internal`, la otra central puede marcar directamente las
   extensiones de esta.
3. **Enviar.** Guarda la troncal. Después pulse **Aplicar Cambios**.

> **Importante.** El **Contexto del usuario** debe ser distinto del **Nombre de la línea troncal**
> de las **Opciones salientes**. Si son iguales, la página avisa «El nombre de la línea troncal y el
> contexto del usuario no pueden tener el mismo valor» y no guarda la troncal.

> **Importante.** `context=from-internal` le da a la otra central el mismo permiso que a una
> extensión propia. Úselo solo entre centrales de la misma empresa.

### Paso 4. La troncal en la lista

![La troncal IAX2 en la lista](../img/pasos/iax-04-troncal.png)

1. **Sucursal 208 (iax2).** La troncal ya está en la lista.

### Paso 5. La ruta hacia la otra central

Entre a **Conectividad › Rutas salientes**, pulse **Añadir** y escriba el nombre `A_sucursal_208`.

![Patrón de la ruta hacia la sucursal](../img/pasos/iax-05-ruta-patron.png)

1. **anteponer.** Déjelo vacío.
2. **prefijo.** Déjelo vacío.
3. **patrón de coincidencia.** Escriba `2XX`: los números de tres cifras que empiezan con 2, las
   extensiones de la sucursal.

![Troncal de la ruta hacia la sucursal](../img/pasos/iax-06-ruta-troncal.png)

1. **Secuencia de troncal.** Elija `Sucursal 208`.
2. **Enviar.** Guarda la ruta. Después pulse **Aplicar Cambios**.

En la sucursal, la ruta se llama `A_oficina_205`, usa el patrón `1XX` y la troncal `Oficina 205`.

## Cómo comprobar que funciona

Entre a **PBX › Herramientas › Asterisk-Cli**.

![Las dos centrales conectadas](../img/pasos/iax-07-estado.png)

1. **Comando.** Escriba `iax2 show peers`.
2. **Ejecutar.** Púlselo.
3. **OK.** La troncal `sucursal208` aparece con estado **OK** y el tiempo que tarda la otra central
   en responder. Si dice **UNREACHABLE**, revise la dirección IP y la contraseña en las dos centrales.

Después, desde la extensión 101 de la oficina marque `201`: debe sonar en la sucursal. Y desde la
201 de la sucursal marque `101`. En **Reportes › Reporte CDR** de la oficina se ven las dos llamadas:

![Llamadas entre las dos centrales](../img/pasos/iax-08-cdr.png)

1. **Llamada a la 201.** Salió de la oficina hacia la sucursal y fue **Contestada**.
2. **Llamada desde la 208.** Entró por la troncal, con el canal `IAX2/desde208`, y fue **Contestada**.

## Las opciones de la pantalla

![Troncal IAX2, parte 1](../img/pbx/trunks-iax2-01.png)

1. **Nombre de la línea troncal.** Nombre descriptivo de la troncal.
2. **CallerID Saliente.** El número que verá la persona a la que usted llama.
3. **Opciones CID.** Qué número de identificación puede salir. Normalmente se deja en
   **Permitir Cualquier CID**.
4. **Canales máximos.** Cuántas llamadas salientes a la vez. Vacío significa sin límite.
5. **Opciones Dial de Asterisk.** Opciones técnicas de marcación. Normalmente se deja como está.
6. **Continuar si da Ocupado.** Si da «ocupado», prueba la siguiente troncal. Normalmente se deja
   sin marcar.
7. **Deshabilitar línea troncal.** Apaga la troncal en todas las rutas, sin borrarla.
8. **Reglas de Manipulación Número Marcado.** Cambian el número antes de enviarlo, con
   **anteponer**, **prefijo** y **patrón de coincidencia**. Todo es opcional.
9. **Asistente de reglas de marcación.** Reglas listas para usar. Normalmente no se usa.
10. **Prefijo de marcación externa.** Dígitos que se agregan a todas las llamadas. Normalmente se
    deja en blanco.
11. **Nombre de la línea troncal** (Opciones salientes). Nombre técnico único, sin espacios.
12. **Detalles del par.** Los datos de conexión con el otro lado: dirección del servidor, usuario,
    contraseña y tipo. Vienen como plantilla con asteriscos; reemplácelos con los datos que le
    entregue el técnico o el proveedor.

![Troncal IAX2, parte 2](../img/pbx/trunks-iax2-02.png)

1. **Contexto del usuario.** Casi siempre es el nombre o número de cuenta que le dio el proveedor.
   Con él se definen los detalles del usuario de abajo.
2. **Detalles del usuario.** Los datos para recibir llamadas desde el otro lado: contraseña, tipo
   y contexto. Vienen como plantilla; los completa el técnico.

---

[← Anterior](02-troncal-dahdi-linea-analogica.md) · [Inicio](../README.md) · [El PBX: llamadas que salen](00-llamadas-salientes.md) · [Siguiente →](04-troncal-personalizada.md)
