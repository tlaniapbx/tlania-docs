#!/bin/bash
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# manual_shots_test.sh: pruebas de tools/manual-shots.
#   bash tests/docs/manual_shots_test.sh
# MANUAL_SHOTS_PYTHON indica un Python con Pillow, PyYAML y Playwright (por omisión, el venv del laboratorio y,
# si no existe, python3). Sin Playwright o Chromium se omiten las pruebas del navegador y las de imagen se
# ejecutan igual; sin Pillow se omite toda la prueba (sale con 0), como en una imagen de CI sin biblioteca de imágenes.
d=$(cd "$(dirname "$0")/../.." && pwd)
py=${MANUAL_SHOTS_PYTHON:-}
if [ -z "$py" ]; then
    if [ -x "$HOME/tlania-lab/venv-shots/bin/python" ]; then py=$HOME/tlania-lab/venv-shots/bin/python; else py=python3; fi
fi
"$py" -I -c 'import PIL' 2>/dev/null || { echo "manual_shots_test: SKIP (Pillow no está instalado para $py)"; exit 0; }
exec "$py" -I "$d/tests/docs/manual_shots_test.py"
