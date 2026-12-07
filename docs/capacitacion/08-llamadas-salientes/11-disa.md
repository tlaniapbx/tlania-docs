<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# DISA

**Para qué sirve.** DISA permite llamar a la oficina desde fuera, marcar un PIN y obtener tono
para hacer llamadas como si estuviera en su escritorio. Ejemplo: un vendedor de viaje llama a la
oficina, marca su PIN y llama a un cliente usando las líneas de la empresa.

**Dónde está.** PBX › Configuración PBX › Aplicaciones › DISA.

> **Importante.** Un DISA sin PIN, o con un PIN fácil, permite que extraños hagan llamadas a costa
> de la empresa. Use siempre un PIN difícil de adivinar.

## Paso a paso: un DISA para los vendedores

En el ejemplo, los vendedores llaman a la oficina, marcan el PIN y obtienen tono para llamar a
clientes o a otras extensiones. Use un PIN propio: el de la imagen es solo de ejemplo.

### Paso 1. Crear el DISA

Entre a **Aplicaciones › DISA** y pulse **Añadir**.

![Nuevo DISA](../img/pasos/disa-01-nuevo.png)

1. **Nombre de DISA.** Escriba «Acceso vendedores».
2. **PIN.** La clave del DISA. Si quiere una por persona, sepárelas con comas.
3. **Tiempo de espera para la respuesta.** Déjelo en 10.
4. **Tiempo de espera de marcado.** Déjelo en 5.
5. **Enviar.** Púlselo.

### Paso 2. Llegar al DISA desde una extensión (para probarlo)

Para probar el DISA sin una línea externa, dele un código en **Aplicaciones › Aplicaciones
Misceláneas** y pulse **Añadir**.

![Aplicación que lleva al DISA](../img/pasos/disa-02-aplicacion.png)

1. **Descripción.** Escriba «Acceso vendedores».
2. **Código de función.** El número que se marca desde una extensión, por ejemplo `3472`.
3. **Destino.** Elija **DISA** y luego «Acceso vendedores».
4. **Enviar.** Púlselo.

### Paso 3. Llegar al DISA desde fuera

Para que los vendedores lo usen desde la calle, abra en **Conectividad › Rutas entrantes** la ruta
del número al que van a llamar (o cree una con ese **Número DID**) y cambie su destino.

![Ruta entrante que lleva al DISA](../img/pasos/disa-03-entrante.png)

1. **Destino.** Elija **DISA** y luego «Acceso vendedores».
2. **Enviar.** Púlselo y luego pulse **Aplicar Cambios**.

> **Importante.** Si la ruta entrante es la de su número principal, todas las llamadas de clientes
> llegarán al DISA. Use un número aparte para el DISA.

### Paso 4. Probarlo

Desde una extensión, marque `3472`. La central pide la contraseña: marque el PIN y la tecla `#`.
Escuchará «gracias» y tono; marque el número (por ejemplo, otra extensión) y la tecla `#`.

> **Cómo comprobar que funciona.** En la central de prueba (versión 0.1.0 alpha.5):
>
> - Con el PIN correcto, la central dio tono y la llamada a otra extensión sonó.
> - Con un PIN equivocado, la central dijo «contraseña incorrecta», pidió el PIN de nuevo y, tras
>   tres intentos, dijo «adiós» y colgó sin dar tono.
> - Sin marcar nada, colgó sola después de 30 a 50 segundos (tres intentos sin respuesta).
> - Con el PIN correcto y sin marcar ningún número, colgó al pasar el **Tiempo de espera para la
>   respuesta**.

## Las opciones de la pantalla

![DISA, parte 1](../img/pbx/disa-01.png)

1. **Nombre de DISA.** Un nombre corto para reconocerlo, por ejemplo «Acceso vendedores».
2. **PIN.** La clave que se pide para usar el DISA. Si quiere varias, sepárelas con comas.
3. **Tiempo de espera para la respuesta.** Segundos que espera antes de colgar si el número marcado
   está incompleto o no es válido. Viene en 10. Normalmente se deja como está.
4. **Tiempo de espera de marcado.** Segundos máximos entre una tecla y la siguiente al marcar.
   Viene en 5. Normalmente se deja como está.
5. **Pedir confirmación.** Pide una confirmación antes de pedir el PIN. Útil si la línea contesta
   de inmediato. Normalmente se deja como está.
6. **Identificador de llamante.** Opcional. El CallerID que se usará en las llamadas hechas desde
   el DISA, con el formato `"Nombre" <número>`.
7. **Contexto.** Solo para expertos: desde dónde se hacen las llamadas. Normalmente se deja como
   está.
8. **Permitir colgar.** Permite terminar la llamada actual marcando `**` y recibir de nuevo tono
   para hacer otra.
9. **Anulación de CallerID.** Decide si se conserva el CallerID de quien llama o se reemplaza. Viene
   activado. Normalmente se deja como está.

---

[← Anterior](10-administrar-clases-de-servicio.md) · [Inicio](../README.md) · [El PBX: llamadas que salen](00-llamadas-salientes.md) · [Siguiente →](12-devolucion-de-llamada.md)
