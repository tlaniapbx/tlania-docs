#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# shellcheck disable=SC2015,SC2016  # ok/bad siempre devuelven 0; patrones literales y conteos en las revisiones
# failures_register_test.sh: tools/manual-shots/failures_register.py genera docs/manual/ui/FALLAS.md a partir
# de docs/manual/ui/fallas/*.md y rechaza un registro con un id repetido, sin gravedad o sin responsable, o con
# una imagen de evidencia que no existe. Se ejecuta sobre un árbol de prueba pequeño y sobre los archivos reales.
#   bash tests/docs/failures_register_test.sh
set -u
here=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
pass=0; failed=0
ok()  { echo "ok   - $1"; pass=$((pass + 1)); }
bad() { echo "FAIL - $1"; failed=$((failed + 1)); }
W=$(mktemp -d "${TMPDIR:-/tmp}/failreg.XXXXXX"); trap 'rm -rf "$W"' EXIT

mk() {  # mk <dir>: un árbol de prueba con el script copiado dentro
    local d=$1
    mkdir -p "$d/tools/manual-shots" "$d/docs/manual/ui/fallas" "$d/docs/manual/img/ui/sistema"
    cp "$here/tools/manual-shots/failures_register.py" "$d/tools/manual-shots/"
    : > "$d/docs/manual/img/ui/sistema/01-a.png"
    cat > "$d/docs/manual/ui/fallas/sistema.md" <<'MD'
# Fallas
| id | área | página | pasos | observado | esperado | evidencia | causa sospechosa | reparación propuesta | estado |
|---|---|---|---|---|---|---|---|---|---|
| SIS-001 | Sistema | `a` | p | o | e | `img/ui/sistema/01-a.png` | c | Se cambia el CSS. Segunda frase. | corregida en rama `fix/x` de tlania-system (abc1234) |
| SIS-002 | Sistema | `b` | p | o | e | sin imagen | c | Se traduce el texto. | abierta |
| SIS-003 | Sistema | `c` | p | o | e | sin imagen | c | pp | no reproducible |
MD
    cat > "$d/docs/manual/ui/fallas/seguridad.md" <<'MD'
# Fallas
| id | área | página | pasos | observado | esperado | evidencia | causa sospechosa | reparación propuesta | estado |
|---|---|---|---|---|---|---|---|---|---|
| SEG-000 | Seguridad | `f` | p | o | e | sin imagen | c | pp | véase F-001 (reparada) |
MD
    cat > "$d/docs/manual/ui/fallas/transversales.md" <<'MD'
# Fallas
| id | área | página | pasos | observado | esperado | evidencia | causa sospechosa | reparación propuesta | estado |
|---|---|---|---|---|---|---|---|---|---|
| F-001 | Transversal | `t` | p | o | e | `../../img/ui/sistema/01-a.png` | c | regex `a\|b` | Reparada en la rama `fix/y` |
MD
    cat > "$d/docs/manual/ui/fallas/gestion.json" <<'JS'
{"criterios":{"alta":"A","media":"M","baja":"B"},"estado_parcial":[],
 "ids":{"SIS-001":["media","tlania-system"],"SIS-002":["baja","tlania-system"],"SIS-003":["baja","tlania-system"],
        "SEG-000":["alta","tlania-framework"],"F-001":["alta","tlania-framework"]}}
JS
}
run() { (cd "$1" && python3 -I tools/manual-shots/failures_register.py "${@:2}" 2>&1); }

mk "$W/a"
out=$(run "$W/a" --check); rc=$?
[ "$rc" = 0 ] && grep -q 'ok: 5 filas, 2 imágenes de evidencia encontradas' <<< "$out" && ok "un árbol de prueba correcto pasa --check y cuenta sus imágenes de evidencia (también con prefijos ../../)" || bad "revisión del árbol de prueba rc=$rc: $out"
run "$W/a" --write >/dev/null; f="$W/a/docs/manual/ui/FALLAS.md"
grep -q 'Total: \*\*4\*\* fallas' "$f" && ok "SEG-000 es una remisión: no se cuenta dos veces (4 de 5 filas)" || bad "línea del total: $(grep -m1 Total "$f")"
grep -q '| \*\*Total\*\* | \*\*4\*\* | \*\*0\*\* | \*\*2\*\* | \*\*0\*\* | \*\*1\*\* | \*\*1\*\* |' "$f" && ok "los estados se clasifican: 0 en main, 2 reparadas, 1 abierta, 1 no reproducible" || bad "fila del total: $(grep -m1 'Total\*\* |' "$f")"
grep -q '^#### SIS-001 · media · Reparada en rama' "$f" && grep -q '^### tlania-system' "$f" && ok "cada falla tiene su bloque y las abiertas se agrupan por repositorio" || bad "faltan bloques o grupos"
grep -q 'regex `a|b`' "$f" && ok "una barra vertical escapada dentro de una celda se queda dentro de la celda" || bad "se perdió la barra vertical escapada"
grep -q '\[01-a.png\](../img/ui/sistema/01-a.png)' "$f" && ok "las imágenes de evidencia pasan a enlaces que se resuelven desde docs/manual/ui" || bad "enlace de evidencia"
grep -q '\*\*Evidencia:\*\* \[01-a.png\]' "$f" && ! grep -q '`\[01-a.png\]' "$f" && ok "una ruta entre comillas invertidas pasa a un enlace simple, no a un enlace dentro de código" || bad "enlace de evidencia dentro de código: $(grep -m1 Evidencia "$f")"
run "$W/a" --verify >/dev/null && ok "--verify pasa justo después de --write" || bad "--verify después de --write"
echo "edited" >> "$f"; run "$W/a" --verify >/dev/null; [ $? = 1 ] && ok "--verify falla cuando FALLAS.md se editó a mano" || bad "--verify no falló"

mk "$W/m"; sed -i 's/(abc1234) |$/(abc1234). **En `main`**: [tlania-system #1](https:\/\/example.invalid\/1). |/' "$W/m/docs/manual/ui/fallas/sistema.md"
run "$W/m" --write >/dev/null; f="$W/m/docs/manual/ui/FALLAS.md"
grep -q '^#### SIS-001 · media · En `main`' "$f" && grep -q '| \*\*Total\*\* | \*\*4\*\* | \*\*1\*\* | \*\*1\*\* | \*\*0\*\* | \*\*1\*\* | \*\*1\*\* |' "$f" && ok "una falla marcada En main se cuenta aparte de las reparadas en rama" || bad "En main: $(grep -m1 'Total\*\* |' "$f")"

mk "$W/b"; rm "$W/b/docs/manual/img/ui/sistema/01-a.png"
out=$(run "$W/b" --check); [ $? = 1 ] && grep -q 'SIS-001: falta la imagen de evidencia' <<< "$out" && ok "una imagen de evidencia que falta hace fallar --check y nombra la falla" || bad "imagen faltante: $out"

mk "$W/c"; sed -i 's/"SIS-002":\["baja","tlania-system"\],//' "$W/c/docs/manual/ui/fallas/gestion.json"
out=$(run "$W/c" --check); [ $? = 1 ] && grep -q 'SIS-002: sin gravedad/repositorio' <<< "$out" && ok "una falla sin gravedad ni repositorio hace fallar --check" || bad "sin gravedad: $out"

mk "$W/d"; echo '| SIS-001 | Sistema | `z` | p | o | e | sin | c | pp | abierta |' >> "$W/d/docs/manual/ui/fallas/sistema.md"
out=$(run "$W/d" --check); [ $? = 1 ] && grep -q 'id repetido SIS-001' <<< "$out" && ok "un id repetido hace fallar --check" || bad "id repetido: $out"

mk "$W/e"; sed -i 's/"baja","tlania-system"\]/"critica","tlania-system"]/' "$W/e/docs/manual/ui/fallas/gestion.json"
out=$(run "$W/e" --check); [ $? = 1 ] && grep -q 'gravedad desconocida' <<< "$out" && ok "una gravedad desconocida hace fallar --check" || bad "gravedad desconocida: $out"

out=$(cd "$here" && python3 -I tools/manual-shots/failures_register.py --verify 2>&1); rc=$?
[ "$rc" = 0 ] && ok "el FALLAS.md real está al día con docs/manual/ui/fallas" || bad "registro real rc=$rc: $out"

echo "failures_register_test: $pass correctas, $failed fallidas"
[ "$failed" = 0 ]
