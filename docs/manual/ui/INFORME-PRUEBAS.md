<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Informe de la prueba de la interfaz web

Este informe resume la prueba completa de la interfaz web de Tlania hecha el 2026-12-02 en una central de laboratorio con la ISO con DAHDI de la versión 0.1.0-alpha.3. Sus cifras se calculan con `tools/manual-shots/test_report.py` a partir de los archivos de esta carpeta; no se escriben a mano.

## Alcance

- **Recorrido:** 7 menús, 75 páginas de menú y 69 páginas de módulos de la PBX (véase el [mapa](map.md)).
- **Manual:** 10 capítulos ilustrados, con **167 figuras** (cuadros rojos numerados y lista que explica cada uno). La carpeta de imágenes tiene 250 PNG y 165 archivos con los recuadros de cada figura.
- **Cómo se probó:** con el usuario administrador, sin llamadas reales (PSTN=0: ninguna troncal se registró contra un proveedor), con una instantánea de la central tomada antes. Todo objeto de prueba lleva el prefijo `uitest` y se borró al terminar.

## Funciones probadas

| Área | Funciona | Con nota | Falla | Sin probar | Total |
|---|---:|---:|---:|---:|---:|
| Sistema | 40 | 8 | 1 | 15 | 64 |
| Mi extensión | 1 | 1 | 1 | 2 | 5 |
| Menú PBX | 12 | 0 | 0 | 0 | 12 |
| Módulos PBX a-l | 102 | 0 | 0 | 10 | 112 |
| Módulos PBX m-z | 32 | 6 | 0 | 4 | 42 |
| Reportes | 14 | 9 | 2 | 8 | 33 |
| Agenda | 11 | 1 | 1 | 3 | 16 |
| Correo | 14 | 3 | 1 | 4 | 22 |
| Seguridad | 22 | 4 | 2 | 9 | 37 |
| **Total** | **248** | **32** | **8** | **55** | **343** |

El detalle por función está en `pruebas/<área>.md`. «Falla» incluye las que ya están reparadas en una rama.

## Fallas

Hay **235** fallas registradas ([registro](FALLAS.md)):

| Gravedad | Total | En `main` | Reparadas en rama | En parte | Abiertas | No reproducibles |
|---|---:|---:|---:|---:|---:|---:|
| Alta | 21 | 14 | 0 | 0 | 7 | 0 |
| Media | 57 | 49 | 1 | 0 | 7 | 0 |
| Baja | 157 | 120 | 27 | 1 | 6 | 3 |

Hay **212** fallas resueltas o reparadas. Las ramas de reparación son **114**, de 16 repositorios, con 175 commits: las 114 ya fusionadas a `main` ([ramas de reparación](REPARACIONES.md)).

## Nota de la ronda 3 de QA (2026-12-05)

La central de laboratorio (VM 110) corre paquetes más antiguos que `main`, así que la ronda 3 mostró elementos que solo existen en lo desplegado: la página PHP Info (retirada en `main`) y PBZ-018, PBA-022, COR-006, PBZ-014, PBA-016, PBA-017 y PBA-018. **No son fallas de `main`**: se resuelven al instalar los paquetes nuevos. Las fallas reales de `main` de esa ronda están en el [registro](FALLAS.md) con la marca *Abierta (reparación en curso)*.

## Lo que no se pudo probar

55 de las 343 filas de prueba quedaron sin probar, siempre con el motivo escrito en su fila. Los motivos se repiten:

- **Acciones que cortan la central o la dejan inservible:** apagar o reiniciar el servidor, cambiar la dirección de red, activar el DHCP, cambiar la hora o apagar el cortafuegos y Fail2Ban.
- **Acciones con efectos fuera de la central:** pedir un certificado, guardar una clave de GeoIP, usar un servidor SMTP real, enviar correo al exterior y restaurar un respaldo.
- **Lo que exige llamadas o troncales reales (PSTN=0):** las llamadas, las tarifas y la facturación, y parte de los reportes de llamadas.
- **Lo que exige datos que la central de prueba no tenía:** buzones de voz con mensajes, teléfonos para reiniciar, extensión asociada al administrador (Llamadas Perdidas y Resumen salieron vacías).

## Qué debe decidir el responsable

1. **Las ramas de reparación ya están fusionadas** en `main` de su repositorio (véase [REPARACIONES.md](REPARACIONES.md)); las solicitudes de cambios que siguen abiertas están marcadas **En revisión** allí.
2. **Generar los paquetes y reconstruir la ISO**: hasta entonces la ISO no lleva lo que las ramas fusionadas reparan.
3. **Las decisiones de gravedad alta ya se tomaron** (véase *Decisiones del responsable del proyecto* en [REPARACIONES.md](REPARACIONES.md)): Tlania Meet se retiró (EXT-001) y la pantalla de DAHDI sigue ofreciendo escribir su configuración (PBA-004). Las fallas abiertas están ordenadas por repositorio en la sección *Para la próxima ISO* del [registro](FALLAS.md).
4. **La central de laboratorio** tiene copiados a mano los archivos corregidos para comprobar las reparaciones; no hay que tratarla como referencia de la ISO.

## Cómo reconstruir el manual

```
python3 -I tools/manual-shots/failures_register.py --write   # registro de fallas
python3 -I tools/manual-shots/test_report.py --write         # este informe
bash tools/manual-pdf/build.sh --check                       # PDF del manual
```

Las imágenes se vuelven a sacar con `tools/manual-shots/shots.py` (véase su `README.md`).

<!-- pdf:start -->
## Tamaño del manual y del PDF

- **Texto:** unos 660 KB de Markdown en `docs/manual/` (con las páginas ilustradas y el registro de fallas) y unos 36 MB de imágenes en `docs/manual/img/ui/`.
- **PDF** (`docs/manual/Tlania-manual.pdf`, construido con `tools/manual-pdf/build.sh --check`): 312 páginas, 29 capítulos, 433 marcadores, fuentes incrustadas y ninguna dirección privada en el texto. Pesa **unos 36 MB** (35,8), casi todo por las 161 figuras: recomprimir los PNG sin pérdida no ahorra nada, porque ya están al máximo.
- **Para publicarlo:** al ser reproducible, conviene adjuntarlo a la release en lugar de guardar en git un archivo de 36 MB cada vez que cambie el manual.
<!-- pdf:end -->
