#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# shellcheck disable=SC2015,SC2016,SC2126  # ok/bad siempre devuelven 0; patrones literales y conteos en las revisiones
# test_report_test.sh: docs/manual/ui/INFORME-PRUEBAS.md lo genera tools/manual-shots/test_report.py a partir de los
# archivos de la prueba de la interfaz web; sus totales deben coincidir con lo que dicen esos archivos.
#   bash tests/docs/test_report_test.sh
set -u
here=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
cd "$here" || exit 1
pass=0; failed=0
ok()  { echo "ok   - $1"; pass=$((pass + 1)); }
bad() { echo "FAIL - $1"; failed=$((failed + 1)); }
R=docs/manual/ui/INFORME-PRUEBAS.md

python3 -I tools/manual-shots/test_report.py --verify > /dev/null 2>&1 && ok "el informe está al día con sus fuentes" || bad "el informe está desactualizado: ejecute --write"

rows=$(cat docs/manual/ui/pruebas/*.md | grep -E '^\|' | grep -vE '^\|---' | grep -viE '^\| (Página|módulo) ' | wc -l)
total=$(grep -E '^\| \*\*Total\*\* \| \*\*[0-9]+\*\* \| \*\*[0-9]+\*\* \| \*\*[0-9]+\*\* \| \*\*[0-9]+\*\* \| \*\*[0-9]+\*\* \|$' "$R" | head -1 | sed -E 's/.*\| \*\*([0-9]+)\*\* \|$/\1/')
[ "$rows" = "$total" ] && ok "el total de funciones probadas ($total) es el número de filas de resultados de pruebas/*.md" || bad "total $total, filas $rows"

figs=$(cat docs/manual/ui/[0-9][0-9]-*.md | grep -c '^!\[')
grep -q "con \*\*$figs figuras\*\*" "$R" && ok "el número de figuras ($figs) es el número de imágenes de los capítulos" || bad "figuras: $figs no está en el informe"

merged=$(grep -c '^- \*\*tla.*\*\*En `main`\.\*\*[[:space:]]*$' docs/manual/ui/REPARACIONES.md)
if [ "$merged" -gt 0 ]; then
    grep -q "$merged ya fusionadas a \`main\`" "$R" && ok "el número de ramas fusionadas ($merged) sale de REPARACIONES.md" || bad "fusionadas: $merged no está en el informe"
else
    grep -q "ninguna fusionada todavía" "$R" && ok "ninguna rama está marcada como fusionada" || bad "fusionadas: 0, pero el informe dice otra cosa"
fi
png=$(find docs/manual/img/ui -name '*.png' | wc -l)
grep -q "tiene $png PNG" "$R" && ok "el número de PNG ($png) es el número de archivos de la carpeta de imágenes" || bad "png: $png no está en el informe"

echo "test_report_test: $pass correctas, $failed fallidas"
[ "$failed" = 0 ]
