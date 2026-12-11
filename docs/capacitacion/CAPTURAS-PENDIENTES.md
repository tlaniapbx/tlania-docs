<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Capturas pendientes de la guía

Imágenes de la guía que ya no coinciden con la pantalla y hay que volver a tomar. Salen del recorrido
de la guía con Tlania 0.1.0-beta.1 del 2026-12-11 (vea [PRUEBAS.md](PRUEBAS.md)). No forma parte
del PDF.

Al sustituir una imagen se toma igual que las demás (vea [ESTILO.md](ESTILO.md)): misma ruta y
nombre de archivo, con su registro `.json`, y se revisa que la lista numerada de la página tenga los
mismos números que la imagen nueva. Después se borra su fila de esta lista.

## 1. No coinciden con la beta.1

| Página | Imagen | Motivo |
|---|---|---|
| [Troncal DAHDI](08-llamadas-salientes/02-troncal-dahdi-linea-analogica.md) | `img/pasos/troncal-04-aplicado.png` | Dice «En uso por 2 rutas» (con `9_outside`); en la beta.1 la troncal nueva no se asigna a `9_outside`. Necesita la central con la tarjeta (VM 205, en uso por otro trabajo) |
| [Listas y estadísticas](14-correo/06-listas-y-estadisticas.md) | `../manual/img/ui/correo/11-estadisticas.png` | La gráfica por hora sale vacía: la central de laboratorio no tiene al menos dos horas con correo. Volver a tomar cuando haya tráfico |

## 2. Cambian con las reparaciones del 2026-12-11

| Página | Imagen | Motivo |
|---|---|---|
| [Panel del operador](18-uso-diario/01-panel-del-operador.md) y [El teléfono no funciona](20-si-algo-falla/04-el-telefono-no-funciona.md) | `img/pasos/panel-01-llamada.png` | La imagen muestra una llamada activa y los contadores; tomarla exige una llamada en curso. Con tlania-control-panel#18 y #19 volver a tomarla y quitar los avisos de la beta.1 |

## 3. Ya marcadas en las páginas

Capturas que faltan desde antes y siguen marcadas con un comentario `CAPTURA PENDIENTE` en la página.
El modo desatendido de la instalación no muestra estas ventanas (solo líneas de texto en la consola):
hay que tomarlas en una instalación atendida.

| Página | Lo que falta |
|---|---|
| [Antes de empezar la instalación](01-instalacion/01-antes-de-empezar.md) | Menú de arranque con BIOS (la máquina de laboratorio es UEFI) |
| [Red, nombre y dominio](01-instalacion/03-red-nombre-y-dominio.md) | Ventana «Configurando la red con DHCPv6» |
| [Contraseñas y usuario](01-instalacion/04-contrasenas-y-usuario.md) | Nombre de usuario propuesto por el instalador |
| [Zona horaria y disco](01-instalacion/05-zona-horaria-y-disco.md) | Ventana «Configurando el reloj» |
| [Copia de los programas y fin](01-instalacion/06-copia-y-fin.md) | «Configurando apt» (dura pocos segundos y no quedó en ninguna captura) |
| [Contraseñas del primer arranque](02-primer-arranque/02-contrasenas.md) | Ventanas «Status» de MariaDB y «Warning» de contraseña débil |
| [Idioma del primer arranque](02-primer-arranque/03-idioma.md) | Ventana «Status» — «Restarting amportal...» |
| [Códigos de función](10-funciones/01-codigos-de-funcion.md) | Prueba de `*68` (teléfono o reporte de llamadas) |
