<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Cómo contribuir a tlania-docs

## Ramas y commits

- Parta de `main` actualizado y trabaje en una rama `docs/…`, `fix/…` o `feat/…`.
- Mensajes de commit en formato Conventional Commits y en inglés, por ejemplo
  `docs(capacitacion): add the SIP trunk page`.
- Cada cambio entra por una pull request hacia `main` con el workflow `docs` en verde.

## Idioma

- Las páginas, los comentarios y los textos para personas van en español (es-MX), con trato de «usted».
- Los identificadores, los nombres de pruebas y los mensajes de commit van en inglés.

## Capturas de pantalla

- Se toman con `tools/manual-shots/` contra una central de laboratorio; su README explica cómo.
- Ninguna captura muestra contraseñas, PIN, direcciones IP del laboratorio ni números de teléfono reales:
  la herramienta los reemplaza al tomar la captura. Revise cada imagen antes de subirla.

## Cabeceras y licencias

- Los archivos nuevos copian la cabecera de un archivo vecino del mismo tipo, con
  <!-- REUSE-IgnoreStart -->
  `SPDX-FileCopyrightText: <año> Evert Daniel Romero Garrido <tlaniapbx@gmail.com>` y
  `SPDX-License-Identifier: GPL-3.0-or-later`.
  <!-- REUSE-IgnoreEnd -->
- Las imágenes y los PDF no llevan cabecera: se anotan en `REUSE.toml`.

## Pruebas

Antes de abrir una pull request ejecute `bash .github/ci/docs-tests.sh`.
