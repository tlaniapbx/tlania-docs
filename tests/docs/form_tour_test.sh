#!/usr/bin/env bash
# Copyright (C) 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
#
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# tools/manual-shots/form_tour.py: la agrupación en franjas conserva todas las filas, en orden, y ninguna franja
# mide más de STRIP_MAX píxeles salvo que una sola fila sea más alta que eso.
set -u
here=$(cd "$(dirname "$0")/../.." && pwd)
PY=${MANUAL_SHOTS_PY:-python3}
"$PY" -I - "$here/tools/manual-shots" <<'P'
import sys
sys.path.insert(0, sys.argv[1])
try:
    import form_tour
except ImportError as e:  # falta Pillow o Playwright: la herramienta tampoco puede ejecutarse aquí
    print(f"SKIP: {e}"); sys.exit(0)
fail = 0
def check(name, ok):
    global fail
    print(("ok: " if ok else "FAIL: ") + name); fail += 0 if ok else 1
rows = [{"box": [0, y, 100, 40]} for y in range(100, 3000, 50)]
g = form_tour.strips(rows, 860)
check("se conservan todas las filas en orden", [r for s in g for r in s] == rows)
check("ninguna franja mide más de 860", all(s[-1]["box"][1] + 40 - s[0]["box"][1] <= 860 for s in g))
check("más de una franja para un formulario alto", len(g) > 1)
tall = [{"box": [0, 0, 100, 2000]}, {"box": [0, 2100, 100, 30]}]
check("una fila más alta que el límite tiene su propia franja", [len(s) for s in form_tour.strips(tall, 860)] == [1, 1])
check("sin filas no hay franjas", form_tour.strips([], 860) == [])
print("PASS" if not fail else "FAILED"); sys.exit(1 if fail else 0)
P
