#!/bin/bash
# Copyright (C) 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
#
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# build.sh: construye docs/manual/Tlania-manual.pdf a partir de las páginas Markdown del manual, con el
# tema de Tlania (véase tools/manual-pdf/THEME.md).
#   bash tools/manual-pdf/build.sh                       construye con los valores por omisión
#   bash tools/manual-pdf/build.sh --check               construye y después verifica el PDF
#   bash tools/manual-pdf/build.sh --check-only FILE     verifica un PDF existente
#   bash tools/manual-pdf/build.sh --print-python        imprime el intérprete del venv de la herramienta
# Opciones (véase build.py --help): --manual-dir DIR --out FILE --version V --date AAAA-MM-DD
#   --audit-dir DIR (listas de términos y de permitidos de tools/audit-personal-data.sh; por omisión
#   $TLANIA_AUDIT_DIR y, si existe, ~/tlania-lab/audit).
# Los paquetes de Python están fijados en requirements.txt y se instalan una vez en
# $TLANIA_PDF_VENV (por omisión ~/.cache/tlania-manual-pdf/venv); ese paso necesita red. La construcción
# necesita pngquant (reduce las imágenes del PDF a 256 colores; véase README.md) y --check necesita las
# herramientas del sistema pdfinfo, pdffonts, pdftotext y pdfimages (poppler-utils).
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../.." && pwd)
venv=${TLANIA_PDF_VENV:-${XDG_CACHE_HOME:-$HOME/.cache}/tlania-manual-pdf/venv}
stamp=$venv/.requirements.sha256

want=$(sha256sum < "$here/requirements.txt" | cut -d' ' -f1)
if [ ! -x "$venv/bin/python" ] || [ "$(cat "$stamp" 2> /dev/null)" != "$want" ]; then
    python3 -m venv "$venv" > /dev/null 2>&1 || { echo "build.sh: no se puede crear el venv $venv (python3 -m venv)" >&2; exit 2; }
    "$venv/bin/pip" install -q --disable-pip-version-check -r "$here/requirements.txt" > /dev/null 2>&1 \
        || { echo "build.sh: pip no pudo instalar requirements.txt (se necesita red la primera vez)" >&2; exit 2; }
    printf '%s\n' "$want" > "$stamp"
fi
if [ "${1:-}" = "--print-python" ]; then echo "$venv/bin/python"; exit 0; fi
exec "$venv/bin/python" -I "$here/build.py" --repo "$repo" "$@"
