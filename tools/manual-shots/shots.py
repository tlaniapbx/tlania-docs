#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""shots.py: capturas de pantalla de la interfaz web de Tlania para el manual ilustrado, guiadas por especificaciones.

  <python con Pillow, PyYAML y Playwright> -I tools/manual-shots/shots.py check   SPEC...
  <python ...> -I tools/manual-shots/shots.py capture SPEC... [--out DIR]
  <python ...> -I tools/manual-shots/shots.py crawl   --json ARCHIVO

Entorno (nada del sitio se guarda en un archivo del repositorio):
  MANUAL_SHOTS_URL      dirección base del sitio, por ejemplo https://host
  MANUAL_SHOTS_PW_FILE  archivo con la contraseña del administrador (una línea); nunca se imprime
  MANUAL_SHOTS_USER     usuario, por omisión admin
  MANUAL_SHOTS_CHROMIUM navegador, por omisión /usr/bin/chromium
`check` abre cada página y falla cuando un selector falta, está oculto o queda fuera de la imagen; no
escribe nada. `capture` escribe docs/manual/img/ui/<area>/<id>.png y <id>.json (--out por omisión).
Salida: 0 correcto, 1 problema de especificación o de selector, 2 error de uso o de inicio de sesión.
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import spec as specmod  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUT = ROOT / "docs" / "manual" / "img" / "ui"


def env_or_die(name):
    value = os.environ.get(name)
    if not value:
        print(f"shots: {name} no está definida", file=sys.stderr)
        sys.exit(2)
    return value


def main(argv=None):
    ap = argparse.ArgumentParser(prog="shots.py", description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "capture"):
        p = sub.add_parser(name)
        p.add_argument("specs", nargs="+")
        p.add_argument("--out", default=str(DEFAULT_OUT))
    pc = sub.add_parser("crawl")
    pc.add_argument("--json", required=True, help="dónde escribir el mapa de menús (JSON)")
    args = ap.parse_args(argv)

    base = env_or_die("MANUAL_SHOTS_URL")
    pw_file = env_or_die("MANUAL_SHOTS_PW_FILE")
    user = os.environ.get("MANUAL_SHOTS_USER", "admin")
    chromium = os.environ.get("MANUAL_SHOTS_CHROMIUM", "/usr/bin/chromium")

    import capture  # se importa tarde: necesita Playwright

    specs, bad = [], 0
    if args.cmd in ("check", "capture"):
        for path in args.specs:
            try:
                specs.append(specmod.load(path))
            except (specmod.SpecError, OSError, ValueError) as exc:
                print(f"FAIL {path}: {exc}")
                bad += 1
        if bad:
            return 1
    try:
        with capture.Session(base, user, pw_file, chromium) as s:
            if args.cmd == "crawl":
                import crawl
                return crawl.run(s, args.json)
            for sp in specs:
                try:
                    if args.cmd == "check":
                        s.check(sp)
                        print(f"OK   {sp['id']}")
                    else:
                        png = s.capture(sp, args.out)
                        print(f"OK   {sp['id']} -> {png.relative_to(Path(args.out)) if Path(args.out) in png.parents else png}")
                except Exception as exc:  # noqa: BLE001  CheckError o un tiempo de espera del navegador: se informa y se sigue
                    first = str(exc).splitlines()[0] if str(exc) else type(exc).__name__
                    print(f"FAIL {sp['id']}: {first}")
                    bad += 1
    except capture.LoginError as exc:
        print(f"shots: {exc}", file=sys.stderr)
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
