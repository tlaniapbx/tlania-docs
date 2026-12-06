# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Especificaciones de página de tools/manual-shots: un archivo JSON o YAML por página.

Campos: id (nombre del archivo sin extensión, "NN-slug"), area (carpeta), title, url (ruta en el sitio, sin
host), menu (ruta informativa), wait ({selector} o {state}), actions, frame (selector de un iframe), frame_goto
(una ruta que se abre dentro de ese iframe antes de la imagen), full_page,
boxes ([{selector, label}]), masks ([{selector|region, mode}]); el viewport lo fija la herramienta.
Acciones: {click: sel}, {fill: [sel, texto]}, {select: [sel, valor]}, {press: tecla}, {wait_ms: n}, {scroll_to: sel}, {set: [sel, valor]}, {scroll_by: píxeles}, {upload: [sel, archivo]},
{drag: [sel_origen, sel_destino]}, {dialog: accept|dismiss}
(set elige el valor de un select, también uno oculto por «chosen», y avisa el cambio a la página).
"""
import json
import re
from pathlib import Path

ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
AREA_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ACTIONS = {"click", "fill", "select", "press", "wait_ms", "scroll_to", "set", "scroll_by", "upload", "drag", "dialog"}


class SpecError(Exception):
    pass


def load(path):
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        data = json.loads(text)
    else:
        try:
            import yaml
        except ImportError as exc:  # pragma: no cover
            raise SpecError(f"{path.name}: se necesita PyYAML para las especificaciones YAML") from exc
        data = yaml.safe_load(text)
    return validate(data, path.name)


def validate(data, name="spec"):
    if not isinstance(data, dict):
        raise SpecError(f"{name}: una especificación debe ser un mapeo (objeto)")
    for key in ("id", "area", "url"):
        if not data.get(key):
            raise SpecError(f"{name}: falta {key}")
    if not ID_RE.match(data["id"]):
        raise SpecError(f"{name}: el id {data['id']!r} debe tener la forma 02-dashboard (o ext-101-01-tipo en la guía)")
    if not AREA_RE.match(data["area"]):
        raise SpecError(f"{name}: el área {data['area']!r} solo admite minúsculas, dígitos y guiones")
    if "://" in data["url"] or not data["url"].startswith("/"):
        raise SpecError(f"{name}: url debe ser una ruta que empiece con / (sin host)")
    spec = dict(data)
    spec.setdefault("title", data["id"])
    spec["boxes"] = list(data.get("boxes") or [])
    spec["masks"] = list(data.get("masks") or [])
    spec["actions"] = list(data.get("actions") or [])
    if spec.get("frame_goto") and not spec.get("frame"):
        raise SpecError(f"{name}: frame_goto necesita frame")
    if spec.get("frame_goto") and not str(spec["frame_goto"]).startswith("/"):
        raise SpecError(f"{name}: frame_goto debe ser una ruta que empiece con / (sin host)")
    for b in spec["boxes"]:
        if not isinstance(b, dict) or not b.get("selector"):
            raise SpecError(f"{name}: cada recuadro necesita un selector")
    for m in spec["masks"]:
        if not isinstance(m, dict) or not (m.get("selector") or m.get("region")):
            raise SpecError(f"{name}: cada máscara necesita un selector o una región")
        if m.get("mode", "fill") not in ("fill", "blur"):
            raise SpecError(f"{name}: el modo de la máscara debe ser fill o blur")
    for a in spec["actions"]:
        if not isinstance(a, dict) or len(a) != 1 or next(iter(a)) not in ACTIONS:
            raise SpecError(f"{name}: una acción debe ser una de {sorted(ACTIONS)}")
        if "drag" in a and not (isinstance(a["drag"], list) and len(a["drag"]) == 2):
            raise SpecError(f"{name}: drag necesita [selector de origen, selector de destino]")
        if "dialog" in a and a["dialog"] not in ("accept", "dismiss"):
            raise SpecError(f"{name}: dialog debe ser accept o dismiss")
    return spec
