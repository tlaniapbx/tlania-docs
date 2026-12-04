#!/bin/bash
# Copyright (C) 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
#
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# shellcheck disable=SC2015  # ok/bad siempre devuelven 0; patrones literales y conteos en las revisiones
# manual_pdf_test.sh: tools/manual-pdf/build.sh construye un PDF con el tema de Tlania a partir de un manual.
#   bash tests/manual-pdf/manual_pdf_test.sh
# Construye tests/manual-pdf/fixture (copiado a una carpeta temporal, con un PNG generado) y comprueba
# en el PDF: número de páginas, título, marcadores, fuentes incrustadas, una imagen, el pie de figura,
# el índice con números de página, la reescritura de enlaces, y que --check falla ante una dirección
# IPv4 privada o ante una imagen que falta. Necesita python3 con venv y pip (los requisitos fijados se
# instalan en un venv de caché la primera vez, lo que necesita red) y poppler-utils; imprime SKIP y
# sale con 0 cuando no están disponibles.
d=$(cd "$(dirname "$0")/../.." && pwd)
pass=0; failed=0
ok() { pass=$((pass + 1)); echo "ok   - $1"; }
bad() { failed=$((failed + 1)); echo "FAIL - $1"; }

for c in python3 pdfinfo pdffonts pdftotext pdfimages; do
    command -v "$c" > /dev/null || { echo "SKIP: $c no está disponible"; exit 0; }
done
build=$d/tools/manual-pdf/build.sh
[ -x "$build" ] || { bad "tools/manual-pdf/build.sh no existe o no es ejecutable"; echo "manual_pdf_test: $pass correctas, $failed fallidas"; exit 1; }
py=$("$build" --print-python 2> /dev/null) || { echo "SKIP: no se puede preparar el entorno de Python (¿sin red?)"; exit 0; }

W=$(mktemp -d "${TMPDIR:-/tmp}/manual-pdf-test.XXXXXX")
trap 'rm -rf "$W"' EXIT
mkdir -p "$W/m/img/ui"
cp -r "$d/tests/manual-pdf/fixture/." "$W/m/"
"$py" -I - "$W/m/img/ui/pantalla.png" << 'PY'
import sys
from PIL import Image, ImageDraw
im = Image.new("RGB", (800, 450), (240, 244, 246))
dr = ImageDraw.Draw(im)
for i, x in enumerate((60, 300, 540), 1):
    dr.rectangle((x, 80, x + 200, 200), outline=(200, 30, 30), width=4)
im.save(sys.argv[1])
PY

out=$W/test.pdf
log=$W/build.log
"$build" --manual-dir "$W/m" --out "$out" --version 0.0.1-test --date 2026-01-02 --check > "$log" 2>&1
rc=$?
[ "$rc" = 0 ] && [ -s "$out" ] && ok "la construcción y --check funcionan con el manual de prueba" || { bad "construcción rc=$rc: $(tail -5 "$log" | tr '\n' ' ')"; echo "manual_pdf_test: $pass correctas, $failed fallidas"; exit 1; }

pages=$(pdfinfo "$out" | awk '/^Pages:/ {print $2}')
[ "${pages:-0}" -ge 5 ] && ok "el PDF tiene portada, índice y capítulos ($pages páginas)" || bad "páginas=$pages"
pdfinfo "$out" | grep -q '^Title:.*Manual' && ok "el PDF tiene título" || bad "el PDF no tiene título"
pdfinfo "$out" | grep -qi '^Producer:' && ok "hay productor (Producer)" || bad "no hay productor (Producer)"

# --title, --kicker, --subtitle y --footer cambian la portada, el título del PDF y el pie de página
out2=$W/cover.pdf
"$build" --manual-dir "$W/m" --out "$out2" --version 0.0.1-test --date 2026-01-02 --title "Guía de prueba" \
    --kicker "Capacitación" --subtitle "Subtítulo de prueba" --footer "Guía" > "$W/build2.log" 2>&1
pdfinfo "$out2" | grep -q '^Title:.*Guía de prueba' && ok "--title define el título del PDF" || bad "--title: $(pdfinfo "$out2" 2>&1 | grep Title)"
t1=$(pdftotext -f 1 -l 1 "$out2" - 2> /dev/null | tr '\n' ' ')
case $t1 in *"Guía de prueba"*"Subtítulo de prueba"*) ok "la portada muestra el título y el subtítulo" ;; *) bad "texto de la portada: $t1" ;; esac
# la línea sobre el título va espaciada en la portada: se compara sin espacios
case $(printf '%s' "$t1" | tr -d ' ' | tr '[:lower:]' '[:upper:]') in *"CAPACITACIÓN"*|*"CAPACITACION"*) ok "la portada muestra la línea sobre el título" ;; *) bad "la portada no muestra la línea sobre el título" ;; esac
pdftotext -f 3 -l 3 "$out2" - 2> /dev/null | grep -q "Guía" && ok "--footer cambia el pie de página" || bad "falta la palabra del pie de página"
pdftotext -f 1 -l 1 "$out" - 2> /dev/null | grep -q "Manual de Tlania" && ok "sin las opciones la portada no cambia" || bad "cambió la portada por omisión"

n=$("$py" -I - "$out" << 'PY'
import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
def count(o):
    return sum(count(x) if isinstance(x, list) else 1 for x in o)
print(count(r.outline))
PY
)
[ "${n:-0}" -ge 6 ] && ok "los marcadores (outline) tienen $n entradas" || bad "entradas de marcadores: $n"

notemb=$(pdffonts "$out" | awk 'NR > 2 && $(NF-4) != "yes" {c++} END {print c + 0}')
[ "$notemb" = 0 ] && [ "$(pdffonts "$out" | wc -l)" -gt 2 ] && ok "todas las fuentes están incrustadas" || bad "fuentes sin incrustar: $notemb"
pdffonts "$out" | grep -qiE 'Inter|SpaceGrotesk|Space.Grotesk|IBMPlexMono|IBM.Plex' && ok "se usan las fuentes de Tlania" || bad "no se encontraron las fuentes de Tlania en el PDF"

[ "$(pdfimages -list "$out" | awk 'NR > 2' | wc -l)" -ge 1 ] && ok "el PDF lleva la figura y el logotipo de la portada como imágenes" || bad "no hay imágenes en el PDF"

txt=$W/out.txt
pdftotext -layout "$out" "$txt"
grep -q 'Figura 1' "$txt" && grep -q 'Pantalla de inicio con tres elementos marcados' "$txt" && ok "la figura tiene su pie numerado" || bad "falta el pie de figura"
grep -qE 'Contenido|Índice' "$txt" && grep -E 'Introducción.*[0-9]+$' "$txt" | grep -q '[.…]' && ok "el índice lista los capítulos con números de página" || bad "no hay índice con números de página"
grep -q 'configuración, teléfono, año' "$txt" && ok "se conservan los acentos y las eñes" || bad "se perdieron los acentos"
! grep -q '\.md' "$txt" && ok "no queda en el texto ningún texto ni destino de enlace *.md" || bad "un nombre .md quedó en el texto del PDF"
grep -q '0.0.1-test' "$txt" && grep -q '2026' "$txt" && ok "la portada muestra la versión y la fecha" || bad "a la portada le falta la versión o la fecha"

# determinismo: la misma entrada da los mismos bytes
out2=$W/test2.pdf
"$build" --manual-dir "$W/m" --out "$out2" --version 0.0.1-test --date 2026-01-02 > /dev/null 2>&1
[ "$(sha256sum < "$out" | cut -c1-64)" = "$(sha256sum < "$out2" | cut -c1-64)" ] && ok "la construcción es reproducible (mismo sha256)" || bad "dos construcciones difieren"

# --check rechaza una dirección IPv4 privada en el texto
cp -r "$W/m" "$W/m2"
# una dirección de rango privado, armada aquí para que ningún literal así viva en el repositorio
private_ip="192.168.$((70 + 7)).5"
printf '\nLa central responde en %s en la red de prueba.\n' "$private_ip" >> "$W/m2/02-uso.md"
"$build" --manual-dir "$W/m2" --out "$W/bad.pdf" --version 0.0.1-test --date 2026-01-02 --check > "$W/bad.log" 2>&1
rc=$?
[ "$rc" != 0 ] && grep -qi 'ipv4' "$W/bad.log" && ok "--check falla ante una dirección IPv4 privada" || bad "se aceptó una IPv4 privada rc=$rc"
grep -qF "$private_ip" "$W/bad.log" && bad "se imprimió el valor de la dirección" || ok "--check no imprime el valor que encontró"

# una imagen que falta detiene la construcción
cp -r "$W/m" "$W/m3"; rm "$W/m3/img/ui/pantalla.png"
"$build" --manual-dir "$W/m3" --out "$W/bad3.pdf" --version 0.0.1-test --date 2026-01-02 > "$W/bad3.log" 2>&1
rc=$?
[ "$rc" != 0 ] && grep -q 'pantalla.png' "$W/bad3.log" && ok "una imagen que falta detiene la construcción y nombra el archivo" || bad "se aceptó una imagen faltante rc=$rc"

echo "manual_pdf_test: $pass correctas, $failed fallidas"
[ "$failed" = 0 ]
