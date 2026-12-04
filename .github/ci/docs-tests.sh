#!/bin/bash
# Copyright (C) 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
#
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
# docs-tests.sh: ejecuta las pruebas de tlania-docs que no necesitan una central de laboratorio
# (tests/docs, tests/manual-pdf) y ShellCheck sobre los scripts del repositorio.
#   bash .github/ci/docs-tests.sh                 ejecuta las pruebas
#   bash .github/ci/docs-tests.sh --install       instala las herramientas (apt-get) y ejecuta
#   bash .github/ci/docs-tests.sh --install-only  solo instala (lo usa el workflow docs)
# Termina con "tests: pass=N fail=M" y sale con 1 si alguna falla.
set -uo pipefail
cd "$(dirname "$0")/../.." || exit 2

tools="git python3 python3-venv python3-pip shellcheck poppler-utils libpango-1.0-0 libpangoft2-1.0-0 fonts-dejavu-core"
case ${1:-} in
    '') install=0 ;;
    --install) install=1 ;;
    --install-only) install=2 ;;
    *) echo "usage: $0 [--install|--install-only]" >&2; exit 2 ;;
esac
if [ "$install" != 0 ]; then
    # shellcheck disable=SC2086  # la lista de paquetes se separa a propósito
    apt-get -qq update && apt-get -y -qq install --no-install-recommends $tools || exit 1
    [ "$install" = 2 ] && exit 0
fi

pass=0; fail=0; failed=()
out=$(mktemp -d "${TMPDIR:-/tmp}/docs-tests.XXXXXX")
trap 'rm -rf "$out"' EXIT

run() { # <nombre> <orden...>
    local name=$1 log rc
    shift
    log=$out/$(printf '%s' "$name" | tr '/' '_').log
    timeout -k 10 1800 "$@" > "$log" 2>&1 < /dev/null
    rc=$?
    if [ "$rc" = 0 ]; then
        echo "PASS $name"; pass=$((pass + 1))
    else
        echo "FAIL $name: exit $rc"; fail=$((fail + 1)); failed+=("$name")
        tail -40 "$log"
    fi
}

shopt -s nullglob
for t in tests/docs/*_test.sh tests/manual-pdf/*_test.sh; do run "$t" bash "$t"; done
for t in tests/docs/*_test.py; do run "$t" python3 -I "$t"; done
shopt -u nullglob

mapfile -t scripts < <(git ls-files '*.sh')
if command -v shellcheck > /dev/null; then
    run "shellcheck (${#scripts[@]} files)" shellcheck -x -S warning "${scripts[@]}"
else
    echo "SKIP shellcheck: not installed"
fi

[ "$fail" = 0 ] || printf 'failed: %s\n' "${failed[@]}"
echo "tests: pass=$pass fail=$fail"
[ "$fail" = 0 ]
