#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""owners.py: qué repositorio es dueño de cada página de la interfaz web.

  python3 -I tools/manual-shots/owners.py --workspace <carpeta con los clones de Tlania> --json <archivo>

Las páginas de menú (index.php?menu=<id>) están en <repo>/modules/<id> (o <repo>/framework/html/modules/<id>);
las páginas de la PBX (config.php?display=<id>) son los elementos de menú declarados en el module.xml de un
módulo de tlaniaPBX.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SKIP = {"tlania-distro", "tlaniaPBX-ci"}
MENUID_RE = re.compile(r'menuid="([A-Za-z0-9_\-]+)"')
MENUITEMS_RE = re.compile(r"<menuitems>(.*?)</menuitems>", re.S)
ITEM_RE = re.compile(r"<([A-Za-z0-9_\-]+)(?:\s[^>]*)?>")


def scan(workspace):
    ws = Path(workspace)
    menu, pbx = {}, {}
    for repo in sorted(p for p in ws.iterdir() if p.is_dir() and p.name not in SKIP):
        for sub in ("modules", "framework/html/modules", "html/modules"):
            base = repo / sub
            if base.is_dir():
                for m in sorted(x for x in base.iterdir() if x.is_dir()):
                    menu.setdefault(m.name, []).append(repo.name)
    for repo in sorted(p for p in ws.iterdir() if p.is_dir() and p.name not in SKIP):
        mx = repo / "menu.xml"
        if mx.is_file():
            for mid in MENUID_RE.findall(mx.read_text(encoding="utf-8", errors="replace")):
                owners = menu.setdefault(mid, [])
                if repo.name not in owners:
                    owners.append(repo.name)
    pb = ws / "tlaniaPBX"
    if pb.is_dir():
        for mod in sorted(x for x in pb.iterdir() if (x / "module.xml").is_file()):
            text = (mod / "module.xml").read_text(encoding="utf-8", errors="replace")
            for block in MENUITEMS_RE.findall(text):
                for item in ITEM_RE.findall(block):
                    pbx.setdefault(item, f"tlaniaPBX/{mod.name}")
    if (pb / "framework" / "amp_conf" / "htdocs" / "admin").is_dir():
        for item in ("modules", "index"):  # páginas del propio framework de la PBX, no de un módulo
            pbx.setdefault(item, "tlaniaPBX/framework")
    return {"menu": menu, "pbx": pbx}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--workspace", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args(argv)
    out = scan(a.workspace)
    Path(a.json).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"owners: {len(out['menu'])} ids de menú, {len(out['pbx'])} pantallas de la PBX -> {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
