#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Genera docs/manual/ui/FALLAS.md, el registro único de fallas, a partir de docs/manual/ui/fallas/*.md.

Cada archivo de área guarda las filas que escribió su equipo; la gravedad y el repositorio responsable están
en docs/manual/ui/fallas/gestion.json. El registro tiene un resumen, la lista "Para la próxima ISO"
agrupada por repositorio y un bloque por falla.

  python3 -I tools/manual-shots/failures_register.py --write    # regenera FALLAS.md
  python3 -I tools/manual-shots/failures_register.py --check    # ids, gravedad, responsables, enlaces de evidencia
  python3 -I tools/manual-shots/failures_register.py --verify   # FALLAS.md está al día con sus fuentes
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UI = ROOT / "docs" / "manual" / "ui"
MANUAL = ROOT / "docs" / "manual"

AREAS = [  # nombre de archivo, nombre que se muestra
    ("transversales", "Transversal"),
    ("sistema", "Sistema"),
    ("mi-extension", "Mi extensión"),
    ("extras", "Extras"),
    ("pbx-menu", "Menú PBX"),
    ("pbx-a-l", "Módulos PBX a-l"),
    ("pbx-m-z", "Módulos PBX m-z"),
    ("reportes", "Reportes"),
    ("agenda", "Agenda"),
    ("correo", "Correo"),
    ("seguridad", "Seguridad"),
]
FIELDS = ["id", "area", "pagina", "pasos", "observado", "esperado", "evidencia", "causa", "propuesta", "estado"]
POINTERS = {"SEG-000": "F-001"}  # una fila que solo remite a otra no se cuenta dos veces
STATES = ["main", "reparada", "parcial", "abierta", "no reproducible"]
STATE_LABEL = {"main": "En `main`", "reparada": "Reparada en rama", "parcial": "Reparada en parte", "abierta": "Abierta",
               "no reproducible": "No reproducible"}
STATE_COUNT = {"main": ("en `main`", "en `main`"), "reparada": ("reparada en rama", "reparadas en rama"), "parcial": ("reparada en parte", "reparadas en parte"),
               "abierta": ("abierta", "abiertas"), "no reproducible": ("no reproducible", "no reproducibles")}
SEVERITIES = ["alta", "media", "baja"]
ROW = re.compile(r"^\| (F|[A-Z]{2,3})-\d+ ")
EVIDENCE = re.compile(r"(?:\.\./)*(img/ui/[^\s`)\]|]+?\.png)")


def split_row(line):
    cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
    return cells


def load_rows():
    rows = []
    for slug, name in AREAS:
        path = UI / "fallas" / (slug + ".md")
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if ROW.match(line):
                cells = split_row(line)
                if len(cells) != len(FIELDS):
                    raise SystemExit("%s: fila con %d celdas, se esperaban %d: %s" % (path.name, len(cells), len(FIELDS), cells[0]))
                row = dict(zip(FIELDS, cells))
                row["archivo"] = slug
                row["area_nombre"] = name
                rows.append(row)
    return rows


def classify(row, gestion):
    low = row["estado"].lower()
    if row["id"] in gestion["estado_parcial"]:
        return "parcial"
    if "no reproducible" in low:
        return "no reproducible"
    if "en `main`" in low:
        return "main"
    if re.search(r"repar|corregid", low) and not low.lstrip("*( ").startswith("abierta"):
        return "reparada"
    return "abierta"


def evidence_paths(row):
    return sorted(set(EVIDENCE.findall(row["evidencia"])))


def check(rows, gestion):
    errors = []
    ids = [r["id"] for r in rows]
    for i in sorted({x for x in ids if ids.count(x) > 1}):
        errors.append("id repetido %s" % i)
    for r in rows:
        meta = gestion["ids"].get(r["id"])
        if not meta:
            errors.append("%s: sin gravedad/repositorio en gestion.json" % r["id"])
        elif meta[0] not in SEVERITIES:
            errors.append("%s: gravedad desconocida %r" % (r["id"], meta[0]))
        for rel in evidence_paths(r):
            if not (MANUAL / rel).is_file():
                errors.append("%s: falta la imagen de evidencia: %s" % (r["id"], rel))
    for i in gestion["ids"]:
        if i not in ids:
            errors.append("gestion.json tiene %s pero ninguna fila lo define" % i)
    return errors


def pending_text(r, gestion):
    return gestion.get("pendiente", {}).get(r["id"]) or first_sentence(r["propuesta"])


def first_sentence(text, limit=170):
    text = re.sub(r"\s+", " ", text).strip()
    m = re.match(r"(.+?\.)(\s|$)", text)
    s = m.group(1) if m else text
    return s if len(s) <= limit else s[: limit - 1].rstrip() + "…"


def link_evidence(text):
    """Convierte cada ruta de imagen en un enlace; una ruta entre comillas invertidas las pierde, para que el enlace no se muestre como código."""
    link = lambda m: "[%s](../%s)" % (Path(m.group(1)).name, m.group(1))
    text = re.sub(r"`" + EVIDENCE.pattern + r"`", link, text)
    return EVIDENCE.sub(lambda m: m.group(0) if m.string[max(0, m.start() - 2):m.start()] == "](" else link(m), text)


def build(rows, gestion):
    counted = [r for r in rows if r["id"] not in POINTERS]
    for r in rows:
        r["gravedad"], r["repo"] = gestion["ids"][r["id"]]
        r["estado_norm"] = classify(r, gestion)

    def count(sel):
        return sum(1 for r in counted if sel(r))

    out = []
    w = out.append
    # REUSE-IgnoreStart
    w("<!--\nSPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>\n"
      "SPDX-License-Identifier: GPL-3.0-or-later\n-->")
    # REUSE-IgnoreEnd
    w("# Registro de fallas de la interfaz web\n")
    w("Fallas encontradas al probar la interfaz web de Tlania en la ISO: primero en la central de laboratorio 205, con tarjeta DAHDI, y desde el 2026-12-04 también en una segunda central sin tarjeta, con una troncal SIP hacia una pasarela. "
      "Cada falla lleva los pasos para reproducirla, lo observado, lo esperado, la imagen de evidencia, la causa "
      "(con archivo y línea cuando se conoce), la reparación y su estado. Este archivo se genera con "
      "`tools/manual-shots/failures_register.py` a partir de `fallas/*.md` y `fallas/gestion.json`; no se edita a mano.\n")
    w("**Estados.** *En `main`*: la corrección está fusionada en `main` de su repositorio (con el enlace a su solicitud de "
      "cambios cuando la tiene) y entra en la ISO cuando se generen los paquetes y se reconstruya. "
      "*Reparada en rama*: la corrección existe, tiene prueba y se comprobó en la central de laboratorio, "
      "pero no estará en la ISO hasta que la rama se fusione a `main` (véase `REPARACIONES.md`). *Reparada en parte*: "
      "una parte está reparada y otra sigue abierta. *Abierta*: documentada para la próxima ISO. "
      "*No reproducible*: se vio una vez y no se pudo repetir.\n")
    crit = gestion["criterios"]
    w("**Gravedad.** Alta: %s. Media: %s. Baja: %s.\n" % (crit["alta"], crit["media"], crit["baja"]))
    w("## Resumen\n")
    parts = []
    for st in STATES:
        n = count(lambda r, st=st: r["estado_norm"] == st)
        parts.append("%d %s" % (n, STATE_COUNT[st][0 if n == 1 else 1]))
    w("Total: **%d** fallas (%s)." % (len(counted), ", ".join(parts)))
    w("SEG-000 solo remite a F-001 y no se cuenta dos veces.\n")
    w("| Área | Total | En `main` | Reparadas en rama | En parte | Abiertas | No reproducibles |")
    w("|---|---:|---:|---:|---:|---:|---:|")
    for slug, name in AREAS:
        sel = [r for r in counted if r["archivo"] == slug]
        if not sel:
            continue
        cells = [str(len(sel))] + [str(sum(1 for r in sel if r["estado_norm"] == s)) for s in STATES]
        w("| %s | %s |" % (name, " | ".join(cells)))
    w("| **Total** | **%d** | %s |" % (len(counted), " | ".join("**%d**" % count(lambda r, s=s: r["estado_norm"] == s) for s in STATES)))
    w("")
    w("| Gravedad | Total | En `main` | Reparadas en rama | En parte | Abiertas | No reproducibles |")
    w("|---|---:|---:|---:|---:|---:|---:|")
    for sev in SEVERITIES:
        sel = [r for r in counted if r["gravedad"] == sev]
        cells = [str(len(sel))] + [str(sum(1 for r in sel if r["estado_norm"] == s)) for s in STATES]
        w("| %s | %s |" % (sev.capitalize(), " | ".join(cells)))
    w("")

    pend = [r for r in counted if r["estado_norm"] in ("abierta", "parcial")]
    order = {s: i for i, s in enumerate(SEVERITIES)}
    pend.sort(key=lambda r: (order[r["gravedad"]], r["id"]))
    w("## Para la próxima ISO\n")
    w("Lo que sigue abierto (o abierto en parte), de más a menos grave y agrupado por repositorio. "
      "Una falla que afecta a dos repositorios aparece bajo los dos.\n")
    w("### Prioridad alta\n")
    alta = [r for r in pend if r["gravedad"] == "alta"]
    for r in alta:
        w("- **%s** (%s): %s %s" % (r["id"], r["repo"], r["pagina"], "— " + pending_text(r, gestion)))
    if not alta:
        w("- Ninguna.")
    w("")
    repos = {}
    for r in pend:
        for repo in [x.strip() for x in r["repo"].split("+")]:
            repos.setdefault(repo, []).append(r)
    for repo in sorted(repos):
        w("### %s\n" % repo)
        for r in repos[repo]:
            w("- **%s** (%s): %s — %s" % (r["id"], r["gravedad"], re.sub(r"\s+", " ", r["pagina"]).strip(), pending_text(r, gestion)))
        w("")

    w("## Detalle de las fallas\n")
    for slug, name in AREAS:
        sel = [r for r in rows if r["archivo"] == slug]
        if not sel:
            continue
        w("### %s\n" % name)
        for r in sel:
            w("#### %s · %s · %s\n" % (r["id"], r["gravedad"], STATE_LABEL[r["estado_norm"]]))
            w("- **Página:** %s" % r["pagina"])
            w("- **Repositorio:** %s" % r["repo"])
            w("- **Pasos:** %s" % r["pasos"])
            w("- **Observado:** %s" % r["observado"])
            w("- **Esperado:** %s" % r["esperado"])
            w("- **Evidencia:** %s" % link_evidence(r["evidencia"]))
            w("- **Causa:** %s" % r["causa"])
            w("- **Reparación:** %s" % r["propuesta"])
            w("- **Estado:** %s" % r["estado"])
            w("")
    return "\n".join(out).rstrip("\n") + "\n"


def main(argv):
    mode = argv[1] if len(argv) > 1 else "--check"
    gestion = json.loads((UI / "fallas" / "gestion.json").read_text(encoding="utf-8"))
    rows = load_rows()
    errors = check(rows, gestion)
    if errors:
        print("\n".join(errors))
        return 1
    text = build(rows, gestion)
    target = UI / "FALLAS.md"
    if mode == "--write":
        target.write_text(text, encoding="utf-8")
        print("escrito %s: %d filas" % (target.relative_to(ROOT), len(rows)))
        return 0
    if mode == "--verify":
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            print("FALLAS.md no está al día: ejecute --write")
            return 1
    print("ok: %d filas, %d imágenes de evidencia encontradas" % (len(rows), sum(len(evidence_paths(r)) for r in rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
