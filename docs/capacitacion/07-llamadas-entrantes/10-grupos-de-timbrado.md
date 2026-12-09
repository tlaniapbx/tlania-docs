<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Grupos de timbrado

**Para qué sirve.** Un grupo de timbrado hace sonar varios teléfonos a la vez (o uno tras otro) con un
solo número. Por ejemplo, el grupo «Recepción» hace sonar los dos teléfonos de la entrada; atiende el
primero que conteste. En la pantalla se llama **grupo de extensiones**.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Grupos de extensiones.

## Paso a paso: grupo «Sonar todos»

En el ejemplo, el grupo es de la [sucursal](../00-antes-de-empezar/02-oficina-de-ejemplo.md#la-sucursal)
y hace sonar los teléfonos 202, 203 y 204. Entre a **PBX › Configuración PBX › Aplicaciones › Grupos de extensiones**.

### Paso 1. Número y nombre

![Número y nombre del grupo](../img/pasos/grupo-01-numero-y-nombre.png)

1. **Número del grupo de extensiones.** Acepte el que propone la central (`600`).
2. **Descripción del grupo de extensiones.** Escriba «Sonar todos».
3. **Estrategia de Timbrado.** Deje **Sonar todos**: todos los teléfonos suenan a la vez.

### Paso 2. Qué teléfonos suenan

![Lista de extensiones del grupo](../img/pasos/grupo-02-extensiones.png)

1. **Lista de extensiones.** Aquí quedan los números, uno por renglón.
2. **Selector rápido de extensiones.** Elija cada extensión en la lista y se agrega sola arriba. En
   el ejemplo: 202, 203 y 204.

### Paso 3. Si nadie contesta

![Destino si no hay respuesta](../img/pasos/grupo-03-destino.png)

1. **Tipo de destino.** Elija **Buzón de voz**.
2. **Buzón.** Elija **<201> Recepción 208 (no disponible)**: el buzón de la recepción guarda el
   mensaje.
3. **Enviar.** Pulse **Enviar** y después **Aplicar Cambios**.

![Grupo creado](../img/pasos/grupo-04-aplicado.png)

1. **600: Sonar todos.** El grupo ya está en la lista. Para probarlo, marque `600` desde cualquier
   extensión: deben sonar todos los teléfonos del grupo.

## Cómo comprobar que funciona

Marque `600` desde la recepción (201): los teléfonos 202, 203 y 204 deben sonar a la vez y hablar con
el primero que conteste. Si nadie contesta en 20 segundos, la llamada pasa al buzón de la 201. Las
llamadas quedan en **Reportes › Reporte CDR**; escriba «Sonar todos» en **Buscar** y pulse Intro:

![Llamadas al grupo en el reporte de llamadas](../img/pasos/grupo-05-cdr.png)

1. **Teléfono que contestó.** Cada teléfono del grupo tiene su renglón. La columna **Grupo de
   timbrado** dice «Sonar todos», **Canal destino** dice el teléfono y **Estado** dice «CONTESTADO».
2. **Teléfono que sonó sin contestar.** Los demás teléfonos de la misma llamada dicen «NO
   CONTESTADO». Si ninguno contestó, todos los renglones de esa llamada lo dicen.

### Cómo suena cada estrategia

En el laboratorio se hicieron llamadas al grupo con cada estrategia, con **Tiempo Timbre** en 6
segundos, sin que nadie contestara, y se anotó en qué orden sonaron los teléfonos. Después se repitió
con la 202 ocupada en otra llamada. Así se comportan:

| Estrategia | Con todos libres | Con la 202 (la primera de la lista) ocupada |
|---|---|---|
| Sonar todos | 202, 203 y 204 a la vez | — |
| ringall-prim | 202, 203 y 204 a la vez | Solo la 202 (con llamada en espera); las demás no suenan |
| Búsqueda | 202, luego 203, luego 204 (6 s cada una) | — |
| hunt-prim | 202, luego 203, luego 204 | Solo la 202 |
| Búsqueda con memoria | 202; luego 202 y 203; luego las tres | — |
| memoryhunt-prim | 202; luego 202 y 203; luego las tres | Solo la 202 |
| Primero disponible | Solo la 202 | Solo la 202: un teléfono con llamada en espera cuenta como disponible |
| Primero que no esté al teléfono | Solo la 202 | Solo la 203: se salta al que está hablando |

> **Consejo.** Si quiere que un teléfono ocupado no reciba una segunda llamada, use **Primero que no
> esté al teléfono** o active **Ignorar agentes ocupados** (vea las opciones).

## Las opciones de la pantalla

![Grupos de timbrado, parte 1](../img/pbx/ringgroups-01.png)

1. **Número del grupo de extensiones.** El número que se marca para llamar al grupo, también desde
   dentro de la oficina.
2. **Descripción del grupo de extensiones.** Un nombre para reconocer el grupo, por ejemplo
   «Recepción».
3. **Estrategia de Timbrado.** Cómo suenan los teléfonos. «Sonar todos» (el habitual) hace sonar a
   todos hasta que uno conteste. «Búsqueda» los hace sonar de uno en uno. «Búsqueda con memoria»
   suena el primero, luego el primero y el segundo, y así sumando. Las variantes terminadas en «-prim»
   («ringall-prim», «hunt-prim» y «memoryhunt-prim», sin traducir en la pantalla) funcionan igual,
   pero dependen del primer teléfono de la lista: si está ocupado o en «No molestar», no suenan los
   demás. «Primero disponible» hace sonar solo el primero disponible (uno que ya está en una llamada pero
   tiene llamada en espera cuenta como disponible). «Primero que no esté al teléfono» hace sonar el
   primero que no esté hablando.
4. **Tiempo Timbre (máximo 300 segundos).** Segundos que suenan los teléfonos antes de pasar al
   siguiente paso. En «Búsqueda» y «Búsqueda con memoria» es el tiempo de cada vuelta: con 6 segundos
   y tres teléfonos, el grupo suena 18 segundos en total. Lo habitual es entre 20 y 30.
5. **Lista de extensiones.** Los teléfonos del grupo, uno por línea. También puede añadir un número
   externo con `#` al final (por ejemplo un celular), siempre que haya una ruta saliente para él.
6. **Selector rápido de extensiones.** Una lista para añadir extensiones al final de la lista anterior
   sin escribirlas.
7. **Anuncio.** Mensaje que escucha quien llama antes de que suenen los teléfonos. Normalmente se deja
   en «Ninguno».
8. **¿Reproducir música en espera?** Si lo elige, quien llama escucha música en lugar del tono de
   llamada mientras espera. Normalmente se deja «Sonar».
9. **Prefijo de Identificador de Nombre.** Texto que se agrega delante del nombre de quien llama en los
   teléfonos del grupo. Con «Ventas:», se verá «Ventas:Juan Pérez».
10. **Información de alerta.** Timbre distinto en algunos teléfonos SIP. Por ejemplo, con `Bellcore-dr2`
    la central agrega al aviso de llamada la línea `Alert-Info: <http://127.0.0.1>;info=Bellcore-dr2`,
    que muchos teléfonos convierten en un timbre especial. Normalmente se deja vacío.
11. **Ignorar Desvíos.** Qué pasa con un miembro que desvió sus llamadas (con `*72`). Apagado, la
    llamada del grupo sigue el desvío: en la prueba, la 203 desviada a la 204 hizo sonar la 204 en su
    lugar. Marcado, ese miembro se salta: la 203 no suena y la llamada no se desvía. Normalmente se deja
    apagado.
12. **Ignorar agentes ocupados.** Si se marca, un teléfono que ya está en una llamada se trata como
    ocupado y no recibe la nueva llamada. Útil para que no suene una segunda llamada a quien está
    hablando. En la prueba, con la 202 en una llamada, el grupo hizo sonar solo la 203 y la 204.
13. **Habilitar Captura de Llamada.** Si se marca, se puede contestar desde otro teléfono una llamada
    que suena en el grupo, usando el número del grupo. Normalmente se deja como está.
14. **Confirmar llamadas.** Para números externos (como un celular): la persona debe pulsar 1 antes de
    recibir la llamada, para que no la tome su buzón de voz. Solo funciona con «Sonar todos». A las
    extensiones internas no les pide el 1: la central las confirma sola.
15. **Anuncio remoto.** Mensaje que escucha quien recibe la llamada cuando **Confirmar llamadas** está
    activo. Normalmente se deja «Por defecto».
16. **Anuncio Demasiado Tarde.** Mensaje que escucha quien pulsa 1 cuando otro ya contestó.
    Normalmente se deja «Por defecto».
17. **Modo.** Sección **Cambio de Identificador Externo**: qué número de origen se muestra cuando el
    grupo llama a un número externo. «Por defecto» envía el número de quien llama (si la troncal lo
    permite); las otras opciones envían un número fijo o el número que se marcó. Normalmente se deja
    «Por defecto».
18. **Valor de Identificador Fijo.** El número fijo que se usa con los modos de número fijo del punto
    17. Solo dígitos, con «+» opcional al inicio.

![Grupos de timbrado, parte 2](../img/pbx/ringgroups-02.png)

1. **Grabar llamadas.** Si las llamadas de este grupo se graban siempre, nunca, o si la persona que
   contesta puede grabar a pedido. Si se deniega, tampoco se puede grabar con una tecla. Con
   «Siempre», cada llamada al grupo queda en **PBX › Grabaciones** con un nombre que empieza con
   `rg-600`.
2. **Destino si no hay respuesta.** A dónde va la llamada si nadie contesta. Lo habitual es un buzón
   de voz o otro grupo.

---

[← Anterior](09-control-de-flujo-de-llamadas-dia-noche.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](11-colas.md)
