#!/usr/bin/env python3
# Copyright (C) 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
#
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Revisiones de estructura de la guía de capacitación (docs/capacitacion), tal como la describe su ESTILO.md.

    python3 -I tests/docs/capacitacion_guide_test.py [GUIDE_DIR]

- cada página está en una carpeta NN-parte/, tiene la cabecera SPDX, exactamente un título "# ", 300 líneas
  como máximo y el pie de navegación; el README enlaza cada página, en el orden de las carpetas, una sola vez;
- cada parte tiene su índice 00-*.md, cuyo "## En esta parte" lista en orden las demás páginas de la parte;
- existe cada enlace relativo y cada imagen;
- cada página de módulo (no 00-*.md ni 00-antes-de-empezar/) tiene al menos una imagen;
- la lista numerada justo debajo de una imagen tiene tantos elementos como recuadros tiene el registro JSON
  de la imagen (img/<area>/<slug>.json "strips", o <imagen>.json "boxes"); se omiten las imágenes sin
  registro JSON o cuyo registro no tiene elementos.
Imprime una línea por falla y sale con 1 cuando alguna revisión falla.
"""
import json
import re
import sys
from pathlib import Path

GUIDE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "docs/capacitacion"
MAX_LINES = 300
NO_IMAGES_NEEDED = {"00-antes-de-empezar"}
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
IMG_RE = re.compile(r"^!\[[^\]]*\]\(([^)]+)\)")
fails = []


def fail(msg):
    fails.append(msg)
    print("FAIL", msg)


def sidecar_count(img: Path):
    own = img.with_suffix(".json")
    if own.is_file():
        try:
            data = json.loads(own.read_text(encoding="utf-8"))
        except ValueError:
            fail(f"{own}: el registro JSON no es JSON válido")
            return None
        if isinstance(data, dict) and isinstance(data.get("boxes"), list):
            return len(data["boxes"])
    for js in sorted(img.parent.glob("*.json")):
        try:
            data = json.loads(js.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for strip in data.get("strips", []) if isinstance(data, dict) else []:
            if strip.get("image") == img.name:
                return len(strip.get("items", [])) or None  # una página sin campos de formulario no registra elementos
    return None


def list_after(lines, i):
    """Número de elementos de la lista numerada que empieza justo después de la línea i (se admiten líneas en blanco)."""
    j = i + 1
    while j < len(lines) and not lines[j].strip():
        j += 1
    n = 0
    while j < len(lines):
        ln = lines[j]
        if re.match(r"\d+\. ", ln):
            n += 1
        elif ln.strip() and not ln.startswith((" ", "\t")):
            break
        elif not ln.strip():
            k = j + 1
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k >= len(lines) or not re.match(r"\d+\. |\s", lines[k]):
                break
        j += 1
    return n


parts = sorted(d for d in GUIDE.iterdir() if d.is_dir() and re.match(r"\d\d-", d.name))
if not parts or not (GUIDE / "README.md").is_file():
    fail(f"{GUIDE}: no hay carpetas NN-parte/ o no hay README.md; ¿es esta la carpeta de la guía?")
all_pages = []
for part in parts:
    pages = sorted(part.glob("*.md"))
    idx = [p for p in pages if p.name.startswith("00-")]
    if len(idx) != 1:
        fail(f"{part.name}: necesita exactamente un índice 00-*.md, hay {len(idx)}")
        continue
    index_text = idx[0].read_text(encoding="utf-8")
    if "## En esta parte" not in index_text:
        fail(f"{idx[0].relative_to(GUIDE)}: falta '## En esta parte'")
        index_text = "## En esta parte"
    listed = re.findall(r"\]\(([^)]+\.md)\)", index_text.split("## En esta parte", 1)[1].split("\n---", 1)[0])
    expected = [p.name for p in pages if p != idx[0]]
    if listed != expected:
        fail(f"{idx[0].relative_to(GUIDE)}: 'En esta parte' lista {listed}, la carpeta tiene {expected}")
    if (part / "README.md").exists():
        fail(f"{part.name}/README.md: las partes usan 00-*.md; el PDF omite README.md")
    all_pages += [idx[0]] + [p for p in pages if p != idx[0]]

readme = (GUIDE / "README.md").read_text(encoding="utf-8") if (GUIDE / "README.md").is_file() else ""
if "## Contenido" not in readme:
    fail("README.md: falta '## Contenido'")
readme_links = [(GUIDE / m).resolve() for m in LINK_RE.findall(readme.split("## Contenido", 1)[-1])]
want = [p.resolve() for p in all_pages]
if readme_links != want:
    missing = sorted(str(p.relative_to(GUIDE.resolve())) for p in set(want) - set(readme_links))
    extra = sorted(str(p) for p in set(readme_links) - set(want))
    fail(f"README.md 'Contenido' debe enlazar cada página una vez, en el orden de las carpetas "
         f"(faltan: {missing[:5]}, no son páginas: {extra[:5]}, mismas páginas en otro orden: {not missing and not extra})")

for page in all_pages:
    rel = page.relative_to(GUIDE)
    text = page.read_text(encoding="utf-8")
    lines = text.split("\n")
    if not text.startswith("<!--\nSPDX-FileCopyrightText:"):
        fail(f"{rel}: falta la cabecera SPDX")
    if sum(1 for ln in lines if ln.startswith("# ")) != 1:
        fail(f"{rel}: necesita exactamente un título '# '")
    if len(lines) > MAX_LINES:
        fail(f"{rel}: {len(lines)} líneas (máximo {MAX_LINES})")
    footer = [ln for ln in lines if ln.strip()][-1:]
    if not footer or "[Inicio](../README.md)" not in footer[0]:
        fail(f"{rel}: falta el pie de navegación")
    body = [ln.strip() for ln in lines if ln.strip()]
    if len(body) < 2 or body[-2] != "---":
        fail(f"{rel}: la línea '---' debe ir justo antes del pie de navegación")
    for target in LINK_RE.findall(text):
        if re.match(r"[a-z]+:", target):
            continue
        if not (page.parent / target).exists():
            fail(f"{rel}: enlace roto {target}")
    images = [(i, IMG_RE.match(ln).group(1)) for i, ln in enumerate(lines) if IMG_RE.match(ln)]
    if not images and not page.name.startswith("00-") and page.parent.name not in NO_IMAGES_NEEDED:
        fail(f"{rel}: página de módulo sin imágenes")
    for i, target in images:
        img = page.parent / target
        if not img.is_file():
            continue
        want = sidecar_count(img)
        if want is None:
            continue
        got = list_after(lines, i)
        if got != want:
            fail(f"{rel}:{i + 1}: {img.name} tiene {want} recuadros, la lista de abajo tiene {got} elementos")

print(f"capacitacion_guide_test: {len(all_pages)} páginas, {len(fails)} fallas")
sys.exit(1 if fails else 0)
