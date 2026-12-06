# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Recorrido de formularios de los módulos de la PBX para la guía de capacitación: cada campo de un formulario, numerado.

De cada página de módulo (TlaniaPBX `config.php?display=...`) se captura la página completa, se divide en
franjas de no más de STRIP_MAX píxeles de alto, cortadas entre dos filas, y cada fila del formulario
(etiqueta + control) recibe un recuadro rojo numerado. Junto a las imágenes, <slug>.json lista por franja el
número, la sección, la etiqueta y el texto de ayuda que el propio TlaniaPBX muestra en la ayuda emergente
"?" de ese campo, para que el manual explique cada número con la ayuda del propio producto.

    form_tour.py --out DIR [--pages ARCHIVO] [--layout-from DIR] [display ...]

MANUAL_SHOTS_URL, MANUAL_SHOTS_PW_FILE y MANUAL_SHOTS_CHROMIUM, como en shots.py. Una página es "display" o
"display&extra=1" (una consulta adicional, p. ej. un formulario que solo aparece tras elegir un tipo de
dispositivo). --pages lee una por línea ("slug<TAB>consulta<TAB>título<TAB>capítulo"). Solo navegación GET:
no se envía nada y nada cambia en el sistema.
"""
import argparse
import io
import json
import os
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import annotate  # noqa: E402
from capture import PIN_FIELDS, REDACT_JS, Session  # noqa: E402

STRIP_MAX = 860      # franja más alta, para que una imagen quepa en una página del PDF con su pie
MARGIN = 14

# Recuadros, en coordenadas de la página completa, de los campos de PIN_FIELDS visibles y con valor: se
# tapan con la misma máscara gris que usa capture.py antes de cortar las franjas.
SECRET_BOXES_JS = r"""(sel) => {
  const sx = window.scrollX, sy = window.scrollY;
  return [...document.querySelectorAll(sel)].filter(el => el.value).map(el => el.getBoundingClientRect())
      .filter(r => r.width > 0 && r.height > 0).map(r => [r.left + sx, r.top + sy, r.width, r.height]);
}"""

ROWS_JS = r"""() => {
  const out = [];
  const sx = window.scrollX, sy = window.scrollY;
  const visible = (el) => { const r = el.getBoundingClientRect(); return r.width > 4 && r.height > 4 &&
      getComputedStyle(el).visibility !== 'hidden'; };
  const headers = [...document.querySelectorAll('h5, h4, .section-title, td.section h5')].filter(visible)
      .map(h => ({y: h.getBoundingClientRect().top + sy, text: h.textContent.replace(/\s+/g, ' ').trim()}));
  for (const tr of document.querySelectorAll('tr')) {
    if (!visible(tr)) continue;
    if (!tr.querySelector('input:not([type=hidden]), select, textarea, .chosen-container')) continue;
    if (tr.querySelector('tr')) continue;               // una fila externa de maquetación: cuentan sus filas internas
    const cells = tr.querySelectorAll(':scope > td, :scope > th');
    if (!cells.length) continue;
    const first = cells[0];
    let label = '', help = '';
    const clone = first.cloneNode(true);
    const ih = clone.querySelector('.infohelp, a.info');
    if (ih) { const sp = ih.querySelector('span'); help = sp ? sp.innerText.replace(/\s+/g, ' ').trim() : '';
              ih.remove(); }
    label = clone.innerText.replace(/\s+/g, ' ').replace(/[:?]\s*$/, '').trim();
    if (!label && cells.length === 1) continue;
    const r = tr.getBoundingClientRect();
    const y = r.top + sy;
    let section = '';
    for (const h of headers) if (h.y <= y) section = h.text;
    out.push({label, help, section, box: [r.left + sx, y, r.width, r.height]});
  }
  const h2 = document.querySelector('h2');
  return {title: h2 ? h2.innerText.replace(/\s+/g, ' ').trim() : document.title, rows: out,
          width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight};
}"""


def strips(rows, max_h=STRIP_MAX):
    """Agrupa las filas (ordenadas por y) en franjas: el alto de cada franja no pasa de max_h cuando se puede."""
    groups, cur = [], []
    for r in rows:
        top = cur[0]["box"][1] if cur else r["box"][1]
        bottom = r["box"][1] + r["box"][3]
        if cur and bottom - top > max_h:
            groups.append(cur)
            cur = []
        cur.append(r)
    if cur:
        groups.append(cur)
    return groups


GUTTER = 44          # margen izquierdo que lleva los números, para que ninguna insignia tape una etiqueta


def draw_tour(img, boxes):
    """Marco rojo por recuadro; su número en una insignia roja en el margen izquierdo, centrada en el recuadro."""
    from PIL import ImageDraw
    out = Image.new("RGB", (img.width + GUTTER, img.height), (255, 255, 255))
    out.paste(img, (GUTTER, 0))
    draw = ImageDraw.Draw(out)
    font = annotate._font(16)
    for n, (x, y, w, h) in enumerate(boxes, start=1):
        x, y, w, h = int(x) + GUTTER, int(y), int(w), int(h)
        for i in range(annotate.FRAME_WIDTH):
            if w - 1 - 2 * i <= 0 or h - 1 - 2 * i <= 0:
                break
            draw.rectangle([x + i, y + i, x + w - 1 - i, y + h - 1 - i], outline=annotate.RED)
        t = str(n)
        l, tp, r, b = draw.textbbox((0, 0), t, font=font)
        bw, bh = max(annotate.BADGE_MIN, r - l + 12), annotate.BADGE_MIN
        bx, by = 6, max(0, min(img.height - bh, y + h // 2 - bh // 2))
        draw.rounded_rectangle([bx, by, bx + bw - 1, by + bh - 1], radius=5, fill=annotate.RED)
        draw.text((bx + (bw - (r - l)) / 2 - l, by + (bh - (b - tp)) / 2 - tp), t, font=font, fill=annotate.WHITE)
    return out


THEME_JS = r"""(base) => new Promise((done) => {
  // el mismo estilo que el tema tlania pone en el marco de la PBX (tlania-theme.js): clase + cuatro hojas
  document.documentElement.classList.add('tl-pbx');
  const sheets = ['tlania-fonts.css', 'tlania-tokens.css', 'tlania-dark.css', 'tlania-pbx.css'];
  let left = sheets.length;
  for (const f of sheets) {
    const l = document.createElement('link');
    l.rel = 'stylesheet'; l.href = base + '/themes/tlania/css/' + f;
    l.onload = l.onerror = () => { if (--left === 0) done(true); };
    document.head.appendChild(l);
  }
})"""


def strips_like(rows, counts):
    """Agrupa las filas con el mismo reparto por franja (counts) de una captura anterior: así la lista numerada de la
    página sigue valiendo cuando solo cambió la altura de las filas. Si el total no coincide devuelve None."""
    if sum(counts) != len(rows):
        return None
    groups, i = [], 0
    for n in counts:
        groups.append(rows[i:i + n])
        i += n
    return groups


def tour(sess, slug, query, title, out, chapter="", layout_from=None):
    """Abre la página del módulo sola (todo el formulario en una página), le aplica el tema de Tlania que el
    shell da al iframe de la PBX y la captura a toda su altura."""
    base = sess.base
    page = sess.page
    page.goto(base + "/admin/config.php?display=" + query, wait_until="load")
    try:
        page.wait_for_load_state("networkidle", timeout=8000)
    except Exception:  # noqa: BLE001  una consulta larga no importa
        pass
    page.evaluate(THEME_JS, base)
    page.wait_for_timeout(600)
    page.evaluate(REDACT_JS)
    frame = page
    info = frame.evaluate(ROWS_JS)
    rows = sorted(info["rows"], key=lambda r: (r["box"][1], r["box"][0]))
    secrets = frame.evaluate(SECRET_BOXES_JS, ", ".join(PIN_FIELDS))
    shot = Image.open(io.BytesIO(page.screenshot(full_page=True, type="png"))).convert("RGB")
    for box in secrets:
        shot = annotate.apply_mask(shot, box, "fill")
    record = {"slug": slug, "chapter": chapter, "query": query, "title": title or info["title"], "page_title": info["title"],
              "strips": []}
    if not rows:  # una página sin formulario (un reporte, una página de estado): una imagen de la parte de arriba
        img = shot.crop((0, 0, shot.width, min(shot.height, STRIP_MAX + 40)))
        name = f"{slug}-01.png"
        annotate.save_clean(img, out / name)
        record["strips"].append({"image": name, "items": []})
    groups = None
    if rows and layout_from and (Path(layout_from) / f"{slug}.json").is_file():
        old = json.loads((Path(layout_from) / f"{slug}.json").read_text(encoding="utf-8"))
        groups = strips_like(rows, [len(s["items"]) for s in old["strips"]])
    for i, grp in enumerate(groups or strips(rows), start=1):
        top = max(0, int(min(r["box"][1] for r in grp)) - MARGIN)
        bottom = min(shot.height, int(max(r["box"][1] + r["box"][3] for r in grp)) + MARGIN)
        crop = shot.crop((0, top, shot.width, bottom))
        boxes = [(r["box"][0], r["box"][1] - top, r["box"][2], r["box"][3]) for r in grp]
        img = draw_tour(crop, boxes)
        name = f"{slug}-{i:02d}.png"
        annotate.save_clean(img, out / name)
        record["strips"].append({"image": name, "items": [
            {"number": n, "section": r["section"], "label": r["label"], "help": r["help"]}
            for n, r in enumerate(grp, start=1)]})
    (out / f"{slug}.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", required=True)
    p.add_argument("--pages")
    p.add_argument("--layout-from", help="carpeta con los <slug>.json de una captura anterior: se conserva su reparto de campos por franja")
    p.add_argument("display", nargs="*")
    a = p.parse_args(argv)
    pages = []
    if a.pages:
        for ln in Path(a.pages).read_text(encoding="utf-8").splitlines():
            if ln.strip() and not ln.startswith("#"):
                parts = ln.split("\t")
                pages.append((parts[0], parts[1], parts[2] if len(parts) > 2 else "", parts[3] if len(parts) > 3 else ""))
    pages += [(d.split("&")[0], d, "", "") for d in a.display]
    base, pw = os.environ.get("MANUAL_SHOTS_URL"), os.environ.get("MANUAL_SHOTS_PW_FILE")
    if not base or not pw:
        p.error("se requieren MANUAL_SHOTS_URL y MANUAL_SHOTS_PW_FILE")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    failed = 0
    chromium = os.environ.get("MANUAL_SHOTS_CHROMIUM", "/usr/bin/chromium")
    with Session(base, os.environ.get("MANUAL_SHOTS_USER", "admin"), pw, chromium) as sess:
        for slug, query, title, chapter in pages:
            try:
                rec = tour(sess, slug, query, title, out, chapter, a.layout_from)
                n = sum(len(s["items"]) for s in rec["strips"])
                print(f"ok {slug}: {len(rec['strips'])} franja(s), {n} campo(s) — {rec['page_title']}")
            except Exception as exc:  # noqa: BLE001  se informa y se sigue con las demás páginas
                failed += 1
                print(f"FAIL {slug}: {exc}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
