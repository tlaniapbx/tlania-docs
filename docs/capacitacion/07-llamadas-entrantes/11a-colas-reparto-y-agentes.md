<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Colas: cómo reparte las llamadas y cómo entran los agentes

**Para qué sirve.** Una [cola](11-colas.md) decide a qué agente (la persona o extensión que atiende)
le pasa cada llamada. Esta página explica cómo elegir esa regla, cómo dejar a un agente «de
respaldo», cómo entran y salen los agentes que cambian de turno y cómo darles un descanso entre
llamadas. Ejemplo: en soporte, las llamadas se reparten por turnos para que nadie atienda todas; la
gerente solo contesta si los demás están ocupados.

**Antes de empezar.** Una cola creada, como «Soporte» 400 en [Colas](11-colas.md), y las extensiones
103 Ventas, 104 Soporte y 105 Gerencia de la [oficina de ejemplo](../00-antes-de-empezar/02-oficina-de-ejemplo.md).

**Dónde está.** PBX › Configuración PBX › Aplicaciones › Colas, eligiendo la cola en la lista de la
derecha.

## Paso a paso: repartir por turnos

La cola de ejemplo «Reparto» 410 tiene los agentes fijos 103, 104 y 105.

![Estrategia de timbrado](../img/pasos/cola-10-estrategia.png)

1. **Estrategia de Timbrado.** Elija **Con memoria**: cada llamada va al siguiente agente de la lista,
   y la cola recuerda a quién le tocó la última. Pulse **Enviar** y **Aplicar Cambios**.

> **¿Qué es la estrategia de timbrado?** Es la regla con la que la cola elige al agente. Solo importa
> cuando hay más de un agente libre.

Lo que hace cada estrategia, probado con seis llamadas seguidas a la cola 410:

| Estrategia | Qué hace | Lo que pasó en la prueba (quién contestó) |
|---|---|---|
| **Sonar todos** | Suenan todos los agentes libres; contesta el primero que levanta. | Al azar, según quién contestó antes: 104, 103, 105, 103, 103, 105. |
| **Agente con última llamada más antigua** | Llama al agente que hace más tiempo terminó una llamada de esta cola. | Por turnos: 105, 103, 104, 105, 103, 104. |
| **Agente con menos llamadas** | Llama al que menos llamadas ha atendido en esta cola. | 103 recibió tres seguidas porque llevaba menos llamadas; después se emparejó con 104. |
| **Aleatorio** | Elige un agente al azar. | 104, 104, 103, 104, 103, 104. |
| **Con memoria** | Por turnos, recordando a quién le tocó la última. | 103, 104, 105, 103, 104, 105. |
| **Con memoria ordenado** | Igual, respetando el orden de la lista de agentes. | 103, 104, 105, 103, 104, 105. |
| **Lineal** | Siempre empieza por el primero de la lista; pasa al siguiente solo si el primero no contesta. | 103 en las seis llamadas (cola creada ya como «Lineal»). |
| **Aleatorio con Peso** | Al azar, pero los agentes con penalidad más alta salen menos. | 105, 104, 103, 105, 104, 105 (todos con penalidad 0). |

> **Importante.** Si cambia una cola que ya existe a **Lineal**, la central no respeta el orden de la
> lista hasta que se reinicia: en la prueba, la cola «Reparto» pasó a «Lineal» y las seis llamadas
> fueron a 105, el último de la lista. Cree la cola desde el principio con **Lineal** (como «Lineal»
> 416 del ejemplo) o pida al técnico que reinicie la central después del cambio.

> **Consejo.** La central cuenta las llamadas de cada agente por cola desde que la cola se cargó, o
> desde el último **Resetear Estadísticas de Cola**. Por eso «Agente con menos llamadas» puede mandarle
> varias seguidas al agente que lleva menos, hasta que se empareja con los demás.

## Paso a paso: un agente de respaldo (penalidad)

La cola «Respaldo» 420 tiene a 103 y 104 como agentes principales y a 105 de respaldo.

![Agentes fijos con penalidad](../img/pasos/cola-11-penalidad.png)

1. **Agentes fijos con penalidad.** Escriba `103,0`, `104,0` y `105,1`. El número después de la coma
   es la **penalidad**: la cola llama primero a los de penalidad más baja y solo pasa a los de
   penalidad 1 cuando no hay ninguno de 0 que pueda contestar.

**Cómo comprobar que funciona.** Con los tres libres, llame cuatro veces al `420` desde la 101:
contestan 103 o 104, nunca 105. Apague (o desconecte) los teléfonos 103 y 104 y vuelva a llamar:
ahora contesta 105.

> **Importante.** Un agente que ya está hablando **no** cuenta como ocupado para la cola si su
> teléfono acepta una segunda llamada: en la prueba, con 103 y 104 hablando entre sí, la cola siguió
> llamándolos y contestaron en la segunda línea. Para que la cola pase al de respaldo cuando los
> principales hablan, ponga **Saltear Agentes Ocupados** en **Sí + (ringinuse=no)** (ver más abajo):
> con ese valor contestó 105 las dos veces.

## Paso a paso: agentes que entran y salen de la cola

Un **agente dinámico** no recibe llamadas hasta que entra a la cola desde su teléfono, y deja de
recibirlas al salir. Sirve para turnos: quien llega entra, quien se va sale.

La cola de ejemplo «Turno» 412 no tiene agentes fijos; 103 y 104 son agentes dinámicos.

![Miembros dinámicos](../img/pasos/cola-12-dinamicos.png)

1. **Miembros Dinámicos.** Escriba `103,0` y `104,0`, una por renglón.

![Restringir Agentes Dinámicos](../img/pasos/cola-12b-restringir.png)

1. **Restringir Agentes Dinámicos.** Elija **Sí**: solo pueden entrar las extensiones de la lista
   **Miembros Dinámicos**. Pulse **Enviar** y **Aplicar Cambios**.

**Cómo entra y sale el agente.** Desde su teléfono:

| Marque | Qué hace |
|---|---|
| `412*` | Entra a la cola 412. La central dice «agente» y espera: pulse `#` para entrar con su propia extensión. |
| `412**` | Sale de la cola 412. Igual que al entrar, pulse `#` cuando la central lo pida. |
| `*45` | Entra o sale (alterna) de todas las colas donde es agente dinámico, sin pedir nada más. |

**Cómo comprobar que funciona.** En la prueba, 103 marcó `412*` y `#`: entró a la cola y la siguiente
llamada de la 101 al `412` la contestó 103. Después marcó `412**` y `#` y dejó de recibir llamadas. La
104 entró y salió con `*45`. La 105, que no está en la lista, marcó `412*` y `#` y la central no la
dejó entrar; con **Restringir Agentes Dinámicos** en **No**, sí entró.

> **Importante.** Si cuelga en cuanto la central dice «agente», no entra: la central espera a que
> pulse `#` (o escriba otra extensión y `#`).

## Paso a paso: no llamar a quien ya está hablando

![Saltear Agentes Ocupados](../img/pasos/cola-13-saltar-ocupados.png)

1. **Saltear Agentes Ocupados.** Elija **Sí** para que la cola no llame a un agente que ya está en
   otra llamada.

Lo que hace cada valor, probado en la cola «Reparto» 410 con **Sonar todos**, mientras 103 y 104
hablaban entre sí y 105 estaba libre (tres llamadas de la 101 con cada valor):

| Valor | Qué hace | Quién contestó en la prueba |
|---|---|---|
| **No** | La cola llama también a quien está hablando; si su teléfono acepta otra llamada, puede contestar. | 105, 103, 105 |
| **Sí** | No llama a quien está hablando. | 105, 105, 105 |
| **Sí + (ringinuse=no)** | Igual que **Sí**, y además no le manda una segunda llamada de cola a quien ya atiende una, aunque sea un agente de fuera (un celular, por ejemplo). | 105, 105, 105 |
| **Solo llamadas en cola (ringinuse=no)** | Solo cuenta como ocupado a quien atiende una llamada **de una cola**. Quien habla en una llamada directa (como 103 con 104) sigue recibiendo llamadas. | 103, 103, 105 |

> **Consejo.** Para una oficina con teléfonos de escritorio, **Sí** es lo más sencillo: nadie recibe
> una llamada de la cola mientras habla.

## Paso a paso: descanso entre llamadas

![Tiempo Wrap-up](../img/pasos/cola-14-descanso.png)

1. **Tiempo Wrap-up.** Segundos de descanso después de cada llamada, para que el agente termine sus
   notas. En el ejemplo, «Espera» 413 con **15 segundos**.

**Cómo comprobar que funciona.** La 101 llamó dos veces seguidas al `413`, que atiende la 105. Con
**Tiempo Wrap-up** en **0 segundos**, la segunda llamada se conectó en cuanto entró a la fila (1
segundo). Con **15 segundos**, la segunda llamada esperó en la fila y la 105 la recibió justo 15
segundos después de colgar la primera.

## Si algo falla

| Lo que pasa | Qué revisar |
|---|---|
| La cola sigue llamando en el orden de antes después de cambiar la estrategia a **Lineal** | Es un límite de la central: cree la cola desde el principio con **Lineal** o pida que se reinicie la central. |
| El agente marca `412*` y no entra | Que pulse `#` cuando la central diga «agente», que su extensión esté en **Miembros Dinámicos** si **Restringir Agentes Dinámicos** está en **Sí**, y que escriba la contraseña de la cola si tiene una. |
| La cola llama a un agente que está hablando | Ponga **Saltear Agentes Ocupados** en **Sí**. |
| El agente de respaldo nunca recibe llamadas | Es lo esperado mientras haya un agente de penalidad más baja libre. |
| Un agente recibe varias llamadas seguidas con **Agente con menos llamadas** | La cola le manda llamadas hasta que se empareja con los demás; vea el consejo de la tabla de estrategias. |

---

[← Anterior](11-colas.md) · [Inicio](../README.md) · [El PBX: llamadas que entran](00-llamadas-entrantes.md) · [Siguiente →](11b-colas-espera-y-anuncios.md)
