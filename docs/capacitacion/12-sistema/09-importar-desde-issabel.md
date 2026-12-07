<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Importar desde Issabel 5

**Para qué sirve.** Pasa a un Tlania recién instalado todo lo que tenía una central Issabel 5:
extensiones, troncales (las conexiones de la central con la compañía telefónica), rutas, buzones de
voz, música en espera, grabaciones del sistema y el registro de llamadas. Ejemplo: la oficina cambia
el equipo viejo con Issabel 5 por uno nuevo con Tlania y quiere que todo siga igual, sin volver a dar
de alta cada extensión a mano.

**Antes de empezar.**

- **Un Tlania nuevo.** La importación solo se acepta en un Tlania recién instalado, con el primer
  arranque terminado y sin extensiones, troncales ni buzones propios. No mezcla dos centrales: lo que
  hubiera en Tlania se reemplaza.
- **El respaldo de Issabel 5.** Es el archivo `issabelbackup-<fecha>-<xx>.tar` que crea el módulo
  Respaldar/Restaurar de Issabel 5. Hágalo con todas las opciones marcadas y descárguelo a su
  computadora.
- **Una ventana sin llamadas.** Mientras dura la importación la central no atiende llamadas.
- **La misma zona horaria** en los dos equipos; si no, el registro de llamadas queda con la hora
  corrida. Revísela en [Preferencias](07-preferencias.md).

**Dónde está.** Sistema › Respaldar/Restaurar, botón **Importar** de la fila del respaldo.

> **¿Qué es importar?** Restaurar devuelve una central Tlania a como estaba en un respaldo de Tlania.
> Importar lee el respaldo de **otro** sistema (Issabel 5), lo adapta a Tlania y lo carga. Un
> respaldo de Issabel 5 no se restaura: se importa.

> **Importante.** La importación detiene la central y reemplaza su configuración. Hágala fuera del
> horario de llamadas y nunca sobre una central Tlania que ya está en uso.

## Paso a paso: importar el respaldo de Issabel 5

### Paso 1. Subir el respaldo y pulsar Importar

Entre a **Sistema › Respaldar/Restaurar**.

![Respaldo de Issabel 5 en la lista](../img/pasos/importar-01-lista.png)

1. **Subir.** Elija el archivo `issabelbackup-….tar` de su computadora. Un archivo grande tarda
   varios minutos en subir; espere a que vuelva a aparecer la lista.
2. **Respaldo de Issabel 5.** El archivo aparece en la lista con su nombre original (en la captura,
   la fecha del nombre aparece tapada con `#`).
3. **Importar.** Los respaldos de Issabel 5 muestran este botón en lugar de **Restaurar**. Púlselo.

### Paso 2. Esperar el análisis

Antes de cambiar nada, la central revisa el respaldo: comprueba que esté completo y que este Tlania
sea nuevo, y prepara un informe de lo que va a hacer. Este análisis **no cambia nada**.

![Análisis en curso](../img/pasos/importar-02-analisis.png)

1. **Análisis en curso.** La página se actualiza sola. Con un respaldo de 657 MB el análisis tardó
   unos 4 minutos en la central de prueba.
2. **Regresar.** Vuelve a la lista sin importar nada.

### Paso 3. Revisar el informe y pulsar Importar ahora

![Análisis terminado](../img/pasos/importar-03-analizado.png)

1. **Análisis terminado.** Se cumplen todas las condiciones: ya puede importar.
2. **Informe.** Dice, elemento por elemento, qué se importa, qué se adapta y qué **no** se importa
   (por ejemplo, el código web y la configuración de FOP2 del sistema anterior). En la captura el
   informe aparece borroso porque trae nombres de la central de prueba. Léalo antes de seguir y fíjese
   en los avisos de la lista de [Después de importar](#después-de-importar).
3. **Conservar la contraseña de admin de este sistema.** Déjela marcada para seguir entrando a la web
   con la contraseña actual de `admin`; desmárquela para usar la del sistema anterior.
4. **Importar ahora.** Empieza la importación. El navegador pregunta «¿Importar este respaldo ahora?
   Se reemplazará la configuración de este sistema.»: pulse **Aceptar**.

### Paso 4. Esperar la importación

![Importación en curso](../img/pasos/importar-04-en-curso.png)

1. **Importación en curso.** Asterisk (el programa que atiende las llamadas) está detenido y las
   llamadas se cortan hasta que termine. Deje la página abierta (se actualiza sola) y no apague el
   equipo. En la central de prueba, con 657 MB y unos 750 000 registros de llamadas, tardó entre 38 y
   43 minutos en dos ensayos.

> **Nota.** Mientras corre una importación no se puede crear un respaldo, restaurar otro ni empezar
> otra importación; la página dice por qué. Espere a que termine.

### Paso 5. Confirmar el resultado

![Importación terminada](../img/pasos/importar-05-terminado.png)

1. **Importación terminada.** La central ya tiene la configuración del sistema anterior y Asterisk
   vuelve a estar en marcha.
2. **Informe.** El resumen de cada paso y los avisos (borroso en la captura). Si quiere guardarlo,
   pida al técnico una copia (vea [Para el técnico](#para-el-técnico)).

## Después de importar

> **Importante.** Las troncales importadas llegan **activas**, como estaban en el sistema anterior.
> Antes de conectar la central al proveedor, revise cada troncal en **PBX › Configuración PBX ›
> Conectividad › Líneas troncales** y marque
> **Deshabilitar línea troncal** en las que todavía no deban usarse (vea
> [Troncal PJSIP con un proveedor por internet](../08-llamadas-salientes/01-troncal-pjsip-proveedor-por-internet.md)).
> Así evita llamadas por dos equipos a la vez o con el proveedor equivocado.

- **Teléfonos con el canal viejo (chan_sip).** Tlania usa PJSIP. Si el análisis avisa de
  extensiones o troncales `chan_sip`, hay que convertirlas a PJSIP; mientras tanto no registran.
  Pida ayuda al técnico.
- **Módulos que Tlania no trae.** Si el sistema anterior tenía módulos que Tlania no incluye (por
  ejemplo, el de texto a voz, `tts`), pueden aparecer como «módulo roto» en
  [Administración de módulos](../11-ajustes-avanzados/14-administracion-de-modulos.md). No afectan a
  lo demás.

## Cómo comprobar que funciona

En la central de prueba se importó el respaldo real de un Issabel 5 (657 MB): llegaron las 79
extensiones, las troncales, los buzones de voz, la música en espera y los 750 316 registros de
llamadas, los mismos que tenía el sistema anterior. Compruebe usted lo mismo:

1. **PBX › Configuración PBX › Aplicaciones › Extensiones:** están todas las extensiones del sistema
   anterior.
2. **PBX › Configuración PBX › Conectividad › Líneas troncales:** están las troncales; deshabilite las
   que no deban usarse todavía.
3. **Reportes › Reporte CDR:** aparecen las llamadas antiguas.
4. Registre un teléfono y llame a otra extensión.

## Si algo falla

Si el análisis no se puede completar, la página dice «El análisis rechazó el respaldo: vea el informe
de abajo. No se cambió nada.» y no aparece **Importar ahora**. Las últimas líneas del informe dicen
qué condición no se cumple.

| Lo que pasa | Qué revisar |
|---|---|
| La fila del respaldo no muestra **Importar** | El archivo no es un respaldo de Issabel 5 (por ejemplo, es de Issabel 4 o de otro sistema): esos no se importan |
| «El análisis rechazó el respaldo» | El informe dice por qué; lo más común es que este Tlania ya tenga extensiones, troncales o buzones. La importación solo se acepta en un Tlania nuevo |
| «Ya hay una importación en curso» o no deja crear un respaldo | Hay una importación en marcha; espere a que termine |
| «La importación falló» | Pulse **Importar ahora** otra vez para seguir desde el paso que falló, o pida al técnico que la deshaga |
| Después de importar no salen llamadas | Revise las troncales: pueden estar deshabilitadas o ser `chan_sip` sin convertir |

## Para el técnico

- La página usa `tlania-import`. El análisis es `tlania-import --dry-run` y la importación,
  `tlania-import` con el `.tar` del respaldo; `tlania-import --status` muestra los pasos.
- Antes de cambiar nada se guarda un punto de restauración. Para deshacer la importación, como
  `root`: `tlania-import --rollback` (vuelve al punto de restauración, reinicia los servicios que
  estaban en marcha y borra el estado).
- Registro: `/var/log/tlania/import.log`. Informe y punto de restauración: `/var/lib/tlania/import`.
- Los detalles (qué se migra, pasos, límites) están en la
  [migración desde Issabel](../../manual/07-migracion-desde-issabel.md) del manual.

---

[← Anterior](08-apagar.md) · [Inicio](../README.md) · [Sistema](00-sistema.md) · [Siguiente →](../13-seguridad/00-seguridad.md)
