<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Troncal IAX2: salir a la calle por un Issabel

Esta guía une Tlania con una central Issabel que ya tiene salida a la calle (un proveedor SIP, líneas
analógicas o cualquier otra troncal). Las dos centrales se conectan con una troncal IAX2, y las
llamadas a la calle que se marcan en Tlania salen por las troncales del Issabel. Sirve para
migrar poco a poco de Issabel a Tlania o para probar Tlania sin contratar otra línea.

Todo se configura desde la interfaz web de las dos centrales. Probado con Tlania 0.1.0-alpha.6
(ISO de laboratorio) e Issabel 5 (issabelPBX 2.12, Asterisk 18) en la misma red, el 2026-12-09.

Valores de ejemplo (reemplácelos por los suyos):

| Valor | En esta guía |
|---|---|
| IP de Tlania | `<IP-de-Tlania>` |
| IP del Issabel | `<IP-del-Issabel>` |
| Troncal en el Issabel | `Tlania 110`, par `tlania110` |
| Troncal en Tlania | `Issabel`, par `issabel` |
| Usuario con que Tlania llama al Issabel | `desde-tlania` |
| Usuario con que el Issabel llama a Tlania | `desde-issabel` |
| Contraseña | la misma en las dos troncales: larga y generada al azar |
| Prefijo de salida del Issabel | `9` (en el ejemplo, `9` + 10 dígitos sale por el proveedor) |

## Ruta rápida

1. Issabel: respaldo; revise sus rutas salientes y el prefijo con que salen a la calle.
2. Issabel: troncal IAX2 `Tlania 110`; **Aplicar Cambios**.
3. Tlania: troncal IAX2 `Issabel`; **Aplicar Cambios**.
4. Tlania: ruta saliente `Por_Issabel` (patrón `NXXXXXXXXX`, anteponer `9`, troncal `Issabel`);
   **Aplicar Cambios**.
5. Comprobar: `iax2 show peers` con estado **OK** en las dos centrales; después, una llamada a la calle.

## 1. Antes de tocar el Issabel

Si el Issabel está en producción, haga primero un respaldo: **Sistema › Respaldar/Restaurar**. Si
tiene acceso por SSH, guarde también una copia de `/etc/asterisk`.

Después revise en **PBX › Configuración PBX › Conectividad › Rutas salientes** por dónde sale hoy a
la calle y con qué prefijo. En el ejemplo, la ruta del proveedor acepta `9` seguido de 10 dígitos.
La ruta de Tlania (paso 4) debe mandar los números en ese formato.

> **Importante.** Fíjese si el Issabel tiene una ruta con el patrón `.` (cualquier número). Con ella,
> cualquier número que mande Tlania, incluso uno equivocado o un código como `*43`, sale a la calle
> por esa ruta. Dé a Tlania solo los patrones que necesita.

## 2. Troncal en el Issabel

En el Issabel entre a **PBX › Configuración PBX › Conectividad › Líneas troncales** y pulse
**Añadir línea troncal IAX2**.

![Nombre de la troncal en el Issabel](img/ui/iax2-issabel/01-troncal-nombre.png)

1. **Nombre de la línea troncal.** Escriba `Tlania 110`.
2. **CallerID Saliente.** Déjelo vacío. Al guardar, el navegador pregunta si desea continuar sin
   CallerID; pulse **Aceptar**.

![Cómo llama el Issabel a Tlania](img/ui/iax2-issabel/02-troncal-saliente.png)

1. **Nombre de la línea troncal** (en **Opciones salientes**). Escriba `tlania110`.
2. **Detalles del par.** Borre la plantilla y escriba, una por línea: `host=<IP-de-Tlania>`,
   `username=desde-issabel`, `secret=` y la contraseña, `type=peer` y `qualify=yes`.

![Cómo recibe el Issabel las llamadas de Tlania](img/ui/iax2-issabel/03-troncal-entrante.png)

1. **Contexto del usuario.** Escriba `desde-tlania`: el usuario con que Tlania llama.
2. **Detalles del usuario.** Escriba, una por línea: `secret=` y la misma contraseña, `type=user`,
   `context=from-internal`, `deny=0.0.0.0/0.0.0.0` y `permit=<IP-de-Tlania>/255.255.255.255`.
3. **Enviar.** Guarda la troncal. Después pulse **Aplicar Cambios**.

Con `context=from-internal`, Tlania puede usar las rutas salientes del Issabel igual que una
extensión. Las líneas `deny` y `permit` hacen que solo la IP de Tlania pueda usar ese usuario.

![La troncal en la lista del Issabel](img/ui/iax2-issabel/04-troncal-lista.png)

1. **Tlania 110 (iax).** La troncal ya está en la lista.

## 3. Troncal en Tlania

En Tlania entre a **PBX › Configuración PBX › Conectividad › Líneas troncales** y pulse
**Añadir línea troncal IAX2**. Los campos son los mismos, con los datos al revés.

![Nombre de la troncal en Tlania](img/ui/iax2-tlania/01-troncal-nombre.png)

1. **Nombre de la línea troncal.** Escriba `Issabel`.
2. **CallerID Saliente.** Déjelo vacío y pulse **Aceptar** cuando el navegador pregunte.

![Cómo llama Tlania al Issabel](img/ui/iax2-tlania/02-troncal-saliente.png)

1. **Nombre de la línea troncal** (en **Opciones salientes**). Escriba `issabel`.
2. **Detalles del par.** Escriba `host=<IP-del-Issabel>`, `username=desde-tlania`, `secret=` y la
   contraseña, `type=peer` y `qualify=yes`.

![Cómo recibe Tlania las llamadas del Issabel](img/ui/iax2-tlania/03-troncal-entrante.png)

1. **Contexto del usuario.** Escriba `desde-issabel`.
2. **Detalles del usuario.** Escriba `secret=` y la misma contraseña, `type=user`,
   `context=from-internal`, `deny=0.0.0.0/0.0.0.0` y `permit=<IP-del-Issabel>/255.255.255.255`.
3. **Enviar.** Guarda la troncal. Después pulse **Aplicar Cambios**.

![La troncal en la lista de Tlania](img/ui/iax2-tlania/04-troncal-lista.png)

1. **Issabel (iax2).** La troncal ya está en la lista.

> **Importante.** El **Contexto del usuario** debe ser distinto del **Nombre de la línea troncal**
> de las **Opciones salientes**. Si son iguales, la página no guarda la troncal.

> **Importante.** Si es la primera troncal de Tlania, la ruta de fábrica `9_outside` también queda
> apuntando a ella: marcar `9` y un número lo manda al Issabel sin el `9`. Si no la quiere, bórrela
> o cambie su troncal en **Rutas salientes**.

## 4. Ruta saliente en Tlania

Entre a **Conectividad › Rutas salientes** y pulse **Añadir**.

![Patrón de la ruta por el Issabel](img/ui/iax2-tlania/05-ruta-patron.png)

1. **Nombre de la ruta.** Escriba `Por_Issabel`.
2. **anteponer.** Escriba `9`, el prefijo con que el Issabel sale a la calle.
3. **prefijo.** Déjelo vacío.
4. **patrón de coincidencia.** Escriba `NXXXXXXXXX`: los números de 10 dígitos de México.

![Troncal de la ruta por el Issabel](img/ui/iax2-tlania/06-ruta-troncal.png)

1. **Secuencia de troncal.** Elija `Issabel`.
2. **Enviar.** Guarda la ruta. Después pulse **Aplicar Cambios**.

Así, una extensión de Tlania que marca `5512345678` manda `95512345678` al Issabel, y el Issabel la
saca por su proveedor.

## 5. Comprobar

En Tlania entre a **PBX › Herramientas › Asterisk-Cli**.

![El Issabel responde a Tlania](img/ui/iax2-tlania/07-estado.png)

1. **Comando.** Escriba `iax2 show peers`.
2. **Ejecutar.** Púlselo.
3. **OK.** El par `issabel` aparece con estado **OK** y el tiempo de respuesta.

En el Issabel, en **PBX › Herramientas › Asterisk-Cli**:

![Tlania responde al Issabel](img/ui/iax2-issabel/05-estado.png)

1. **Comando.** Escriba `iax2 show peers like tlania`.
2. **Ejecutar.** Púlselo.
3. **OK.** El par `tlania110` aparece con estado **OK**.

Después, desde una extensión de Tlania marque un número de 10 dígitos. Debe oírse en los dos
sentidos. En **Reportes › Reporte CDR** de las dos centrales queda la llamada: en Tlania por
`IAX2/issabel`, y en el Issabel entrando por `IAX2/desde-tlania` y saliendo por su proveedor.

## Si algo falla

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `UNREACHABLE` en `iax2 show peers` | La otra central no responde por UDP 4569 | Revise la IP en `host=` y que el firewall de las dos centrales deje pasar UDP 4569 entre ellas |
| `Unmonitored` en `iax2 show peers` | Falta `qualify=yes` | Agréguelo en **Detalles del par** |
| La llamada se corta al marcar | Contraseña o usuario distintos en las dos centrales | Compare `username=` de un lado con **Contexto del usuario** del otro, y la contraseña |
| La llamada se rechaza en el Issabel | `permit=` con otra IP | Ponga la IP real de Tlania en **Detalles del usuario** del Issabel |
| La llamada sale por otro proveedor o a otro número | El número no tiene el prefijo que espera la ruta del Issabel | Ajuste **anteponer** en la ruta de Tlania |
| El firewall del Issabel bloquea UDP 4569 | Regla de entrada sin el puerto | Abra UDP 4569 solo para la IP de Tlania; si el firewall tiene reglas agregadas a mano, no lo guarde desde la web sin revisarlas |
