<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/logo-horizontal-fondo-oscuro-640.png">
    <img src="docs/images/logo-horizontal-640.png" alt="Logotipo de Tlania PBX: emblema de la T con greca y el nombre TLANIA PBX" width="420">
  </picture>
</p>

# tlania-docs

Documentación de usuario de [Tlania PBX](https://github.com/tlaniapbx), el sistema de comunicaciones
basado en Issabel 5 para Debian 13.

<p align="center">
  <img src="docs/images/greca_escalonada_piramide.png" alt="" width="820">
</p>

| Ruta | Contenido |
| --- | --- |
| `docs/manual/` | Manual de instalación y uso, con la interfaz web ilustrada (`docs/manual/ui/`), el registro de fallas (`FALLAS.md`), las ramas que las reparan (`REPARACIONES.md`) y el PDF del manual |
| `docs/capacitacion/` | Guía de capacitación paso a paso, con imágenes, y su PDF |
| `tools/manual-shots/` | Herramienta que toma y anota las capturas de pantalla y genera los registros de fallas |
| `tools/manual-pdf/` | Herramienta que construye los PDF del manual y de la guía |
| `tests/docs/`, `tests/manual-pdf/` | Pruebas de las páginas, los registros y las herramientas |

Estos archivos vivían antes en [`tlania-distro`](https://github.com/tlaniapbx/tlania-distro), en las
mismas rutas; el historial de cada archivo se conserva aquí.

## Pruebas

```sh
bash .github/ci/docs-tests.sh            # todas las pruebas que no necesitan una central
bash .github/ci/docs-tests.sh --install  # instala antes las herramientas (Debian, como root)
```

El workflow `docs` ejecuta lo mismo en Debian 13 y revisa todo el historial con gitleaks.

## Sobre este repositorio

Este repositorio contiene la documentación de usuario de Tlania PBX: el manual de instalación y uso
(`docs/manual/`), la guía de capacitación (`docs/capacitacion/`) y las herramientas que toman las
capturas y construyen los PDF (`tools/`). No produce ningún paquete Debian.

Sus pruebas están en `tests/` y se ejecutan con `.github/ci/docs-tests.sh`, como se indica en la sección
anterior. Si encuentra un error en el manual o en la guía, repórtelo en los
[Issues](https://github.com/tlaniapbx/tlania-docs/issues) del repositorio.

## Licencia

El texto, las herramientas y las capturas originales de Tlania son GPL-3.0-or-later (`LICENSE`). Las
excepciones (páginas sin licencia determinada, capturas del instalador de Debian, tipografías OFL-1.1 de
los PDF) están anotadas en `REUSE.toml`; los textos de licencia están en `LICENSES/`.
