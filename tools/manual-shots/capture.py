# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Lado del navegador de tools/manual-shots: Playwright maneja el Chromium del sistema.

Se usa Playwright para Python con el Chromium que trae el sistema (executable_path), así que no se
descarga ningún navegador. La contraseña se lee de un archivo y se escribe en el formulario de ingreso;
nunca se imprime, se registra ni se escribe en una especificación o en un registro JSON.
"""
import os
import io
from pathlib import Path

from PIL import Image

import annotate

VIEWPORT = {"width": 1366, "height": 900}

# Reescribe la página antes de la imagen para que direcciones y secretos nunca lleguen a los píxeles:
# IPv4, direcciones MAC y series largas de dígitos (números de teléfono) en nodos de texto y en valores
# de campos, y la longitud de cualquier campo de contraseña. Devuelve cuántos reemplazos hizo.
# F-037: una IPv4 son cuatro números de 0 a 255 sin otro punto y número pegado (1.2.3.4.5 no lo es), y una
# versión de cuatro números (2.12.0.51) se conserva cuando sigue a «versión»/«version»/«v» o está en una celda
# cuya columna o fila se rotula «Versión».
REDACT_JS = r"""() => {
  const OCTET = '(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)';
  const IPV4 = new RegExp('(?<![\\d.])(?:' + OCTET + '\\.){3}' + OCTET + '(?!\\.?\\d)', 'g');
  const VERSION_BEFORE = /(?:\bv|\bver\.?|versi[oó]n|release)\s*:?\s*$/i;
  const VERSION_LABEL = /versi[oó]n|release/i;
  // Celda de tabla rotulada como versión: el encabezado de su columna o una celda anterior de la misma fila.
  const inVersionCell = (el) => {
    const cell = el && el.closest ? el.closest('td, th') : null;
    if (!cell) return false;
    for (let c = cell.previousElementSibling; c; c = c.previousElementSibling) {
      if (VERSION_LABEL.test(c.textContent)) return true;
    }
    const table = cell.closest('table');
    const head = table && table.tHead && table.tHead.rows[0];
    const h = head && head !== cell.parentElement ? head.cells[cell.cellIndex] : null;
    return !!(h && VERSION_LABEL.test(h.textContent));
  };
  const rules = [
    [/\b[0-9a-f]{2}(?:[:-][0-9a-f]{2}){5}\b/gi, 'xx:xx:xx:xx:xx:xx'],
    [/\b\d{10,}\b/g, '##########'],
  ];
  let count = 0;
  const fix = (s, el) => {
    const versionCell = inVersionCell(el);
    let out = s.replace(IPV4, (m, offset, whole) => {
      if (versionCell || VERSION_BEFORE.test(whole.slice(0, offset))) return m;
      count++; return 'x.x.x.x';
    });
    for (const [re, rep] of rules) {
      out = out.replace(re, () => { count++; return rep; });
    }
    return out;
  };
  const walker = document.createTreeWalker(document.body || document, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const n of nodes) {
    const p = n.parentElement;
    if (p && /^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.tagName)) continue;
    const t = fix(n.nodeValue, p);
    if (t !== n.nodeValue) n.nodeValue = t;
  }
  for (const el of document.querySelectorAll('input, textarea')) {
    if (el.type === 'password') {
      if (el.value) { el.value = '••••••••'; count++; }
      continue;
    }
    if (el.value) {
      const v = fix(el.value, el);
      if (v !== el.value) el.value = v;
    }
  }
  return count;
}"""

# Campos de texto que guardan un PIN o la contraseña numérica de un buzón, una conferencia, un DISA, un
# conjunto de PIN, una cola, un modo día/noche o un mensaje masivo de buzón: el PIN nunca aparece en una
# imagen. Cada uno con valor recibe una máscara sólida (como el modo "fill" de las especificaciones), aunque
# la especificación no la pida; un campo vacío queda a la vista para que se vea dónde se escribe. También la
# contraseña (secret) de un dispositivo PJSIP, SIP o IAX2 (devinfo_secret): es un campo de texto con el valor
# que el sistema genera al crear la extensión, y nunca aparece en claro.
PIN_FIELDS = (
    "textarea[name=passwords]",
    "input[name=userpin]",
    "input[name=adminpin]",
    "input[name=pin]",
    "#vmpwd",
    "input[type=text][name=password]",
    "input[name=devinfo_secret]",
)

# Con el tema tlania las filas de los formularios de la PBX (páginas bajo /admin/) miden unos 42 px y la etiqueta empieza
# en el borde izquierdo de la fila; la insignia numerada (24 px, encima de la esquina superior izquierda del
# recuadro) tapaba las primeras letras de la etiqueta o del valor de la fila anterior. Este estilo deja un margen
# izquierdo en la celda de la etiqueta y en la del campo para que la insignia caiga en espacio vacío. Solo se aplica
# dentro de la PBX.
PBX_BADGE_ROOM_JS = r"""() => {
  if (!/^\/admin\//.test(location.pathname) || document.getElementById('manual-shots-badge-room')) return 0;
  const st = document.createElement('style');
  st.id = 'manual-shots-badge-room';
  st.textContent = 'form table tr > td:first-child, form table tr > td:nth-child(2) { padding-left: 30px !important; }';
  document.head.appendChild(st);
  return 1;
}"""


# elige un valor de un select (también uno que «chosen» oculta) y avisa el cambio a la página, como si lo eligiera una persona
SET_VALUE_JS = r"""(el, value) => {
  el.value = value;
  const $ = window.jQuery;
  if ($) { try { $(el).trigger('chosen:updated'); } catch (e) { /* sin «chosen» */ } }
  el.dispatchEvent(new Event('change', {bubbles: true}));
}"""


class LoginError(Exception):
    pass


class CheckError(Exception):
    pass


class Session:
    def __init__(self, base, user, pw_file, chromium="/usr/bin/chromium"):
        self.base = base.rstrip("/")
        self.user = user
        self.pw_file = Path(pw_file)
        self.chromium = chromium

    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self._pw = sync_playwright().start()
        self.browser = self._pw.chromium.launch(executable_path=self.chromium, headless=True,
                                                args=["--no-sandbox", "--force-device-scale-factor=1"])
        self.context = self.browser.new_context(viewport=VIEWPORT, ignore_https_errors=True,
                                                locale="es-MX", device_scale_factor=1)
        self.page = self.context.new_page()
        self.login()
        return self

    def __exit__(self, *exc):
        self.browser.close()
        self._pw.stop()

    def login(self):
        typed = self.pw_file.read_text(encoding="utf-8").rstrip("\r\n")
        self.page.goto(self.base + "/", wait_until="load")
        if self.page.locator("#input_user").count() == 0:
            return  # ya hay sesión iniciada
        self.page.fill("#input_user", self.user)
        self.page.fill("#input_pass", typed)
        self.page.click("button[name=submit_login]")
        self.page.wait_for_load_state("load")
        if self.page.locator("#input_user").count() > 0:
            raise LoginError("falló el inicio de sesión (login): el formulario volvió a aparecer tras enviar las credenciales")

    # ---- una página -------------------------------------------------------------------------
    def _scope(self, spec):
        frame = spec.get("frame")
        return self.page.frame_locator(frame) if frame else self.page

    def prepare(self, spec):
        """Abre la página, espera, ejecuta las acciones y oculta los datos. Devuelve el número de ocultaciones."""
        self.page.goto(self.base + spec["url"], wait_until="load")
        wait = spec.get("wait") or {}
        scope = self._scope(spec)
        if spec.get("frame_goto"):
            # abre otra página dentro del iframe (los módulos de la PBX viven en un iframe de la página principal)
            handle = self.page.locator(spec["frame"]).first
            handle.wait_for(state="attached", timeout=15000)
            inner = handle.element_handle().content_frame()
            inner.goto(self.base + spec["frame_goto"], wait_until="load")
        if wait.get("selector"):
            scope.locator(wait["selector"]).first.wait_for(state="visible", timeout=int(wait.get("timeout", 15000)))
        else:
            try:
                self.page.wait_for_load_state(wait.get("state", "networkidle"), timeout=8000)
            except Exception:  # noqa: BLE001  una consulta larga no importa, la imagen se toma igual
                pass
        for action in spec["actions"]:
            (kind, arg), = action.items()
            if kind == "click":
                scope.locator(arg).first.click()
            elif kind == "fill":
                scope.locator(arg[0]).first.fill(str(arg[1]))
            elif kind == "select":
                scope.locator(arg[0]).first.select_option(str(arg[1]))
            elif kind == "press":
                self.page.keyboard.press(arg)
            elif kind == "wait_ms":
                self.page.wait_for_timeout(int(arg))
            elif kind == "scroll_to":
                scope.locator(arg).first.scroll_into_view_if_needed()
            elif kind == "upload":
                # el archivo se busca en MANUAL_SHOTS_UPLOAD_DIR (fuera del repositorio)
                scope.locator(arg[0]).first.set_input_files(os.path.join(os.environ.get("MANUAL_SHOTS_UPLOAD_DIR", "."), arg[1]))
            elif kind == "scroll_by":
                scope.locator("body").first.evaluate("(el, n) => window.scrollBy(0, n)", int(arg))
            elif kind == "set":
                scope.locator(arg[0]).first.evaluate(SET_VALUE_JS, str(arg[1]))
            elif kind == "dialog":
                # responde el siguiente cuadro confirm()/alert(); sin esta acción el navegador lo cancela
                self.page.once("dialog", (lambda d: d.accept()) if arg == "accept" else (lambda d: d.dismiss()))
            elif kind == "drag":
                # arrastra con el ratón (p. ej. un teléfono a «Seleccionados» en un grupo de voceo)
                scope.locator(arg[0]).first.drag_to(scope.locator(arg[1]).first)
        for fr in self.page.frames:
            try:
                fr.evaluate(PBX_BADGE_ROOM_JS)
            except Exception:  # noqa: BLE001  un marco desconectado o de otro origen no cambia
                pass
        self.page.wait_for_timeout(200)
        count = 0
        for fr in self.page.frames:
            try:
                count += int(fr.evaluate(REDACT_JS))
            except Exception:  # noqa: BLE001  un marco desconectado o de otro origen no tiene nada que ocultar
                pass
        return count

    def _bbox(self, spec, selector, full_page):
        loc = self._scope(spec).locator(selector)
        n = loc.count()
        if n == 0:
            raise CheckError(f"no se encontró el selector: {selector}")
        el = loc.first
        if not el.is_visible():
            raise CheckError(f"el selector no está visible: {selector}")
        box = el.bounding_box()
        if not box:
            raise CheckError(f"el selector no tiene recuadro: {selector}")
        x, y, w, h = box["x"], box["y"], box["width"], box["height"]
        if full_page:
            sx, sy = self.page.evaluate("[window.scrollX, window.scrollY]")
            x, y = x + sx, y + sy
        elif x < 0 or y < 0 or x + w > VIEWPORT["width"] + 1 or y + h > VIEWPORT["height"] + 1:
            raise CheckError(f"el selector queda fuera del viewport (use full_page o scroll_to): {selector}")
        return (x, y, w, h)

    def resolve(self, spec):
        """Recuadros y máscaras de la página como rectángulos en píxeles; lanza CheckError con la lista de problemas."""
        full = bool(spec.get("full_page"))
        problems, boxes, masks = [], [], []
        for b in spec["boxes"]:
            try:
                boxes.append({"selector": b["selector"], "label": b.get("label", ""),
                              "box": self._bbox(spec, b["selector"], full)})
            except CheckError as exc:
                problems.append(str(exc))
        for m in spec["masks"]:
            try:
                if m.get("selector"):
                    box = self._bbox_any(spec, m["selector"], full)
                else:
                    box = tuple(m["region"])
                masks.append((box, m.get("mode", "fill")))
            except CheckError as exc:
                problems.append(str(exc))
        if problems:
            raise CheckError("; ".join(problems))
        masks.extend((box, "fill") for box in self._pin_boxes(spec, full))
        return boxes, masks

    def _pin_boxes(self, spec, full):
        """Recuadros de los campos de PIN visibles y con valor (PIN_FIELDS); no exige que la página tenga alguno."""
        found = []
        for el in self._scope(spec).locator(", ".join(PIN_FIELDS)).all():
            try:
                if not el.is_visible() or not el.input_value():
                    continue
                box = el.bounding_box()
            except Exception:  # noqa: BLE001  un elemento que desaparece no tiene nada que ocultar
                continue
            if not box:
                continue
            x, y = box["x"], box["y"]
            if full:
                sx, sy = self.page.evaluate("[window.scrollX, window.scrollY]")
                x, y = x + sx, y + sy
            found.append((x, y, box["width"], box["height"]))
        return found

    def _bbox_any(self, spec, selector, full):
        """Una máscara puede quedar en parte fuera del viewport: solo se exige que exista y tenga recuadro."""
        loc = self._scope(spec).locator(selector)
        if loc.count() == 0:
            raise CheckError(f"no se encontró el selector: {selector}")
        box = loc.first.bounding_box()
        if not box:
            raise CheckError(f"el selector no tiene recuadro: {selector}")
        x, y = box["x"], box["y"]
        if full:
            sx, sy = self.page.evaluate("[window.scrollX, window.scrollY]")
            x, y = x + sx, y + sy
        return (x, y, box["width"], box["height"])

    def check(self, spec):
        self.prepare(spec)
        self.resolve(spec)

    def _fit_viewport(self):
        """Agranda el viewport al alto de la página. Con el tema tlania la imagen de página completa se tomaba con
        otro diseño (la barra lateral crecía unos 28 px) y los recuadros, medidos con el viewport de 900 px, quedaban
        corridos a la izquierda; con el viewport del alto de la página se mide y se fotografía el mismo diseño."""
        for _ in range(3):
            height = int(self.page.evaluate(
                "Math.ceil(Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0))"))
            size = {"width": VIEWPORT["width"], "height": max(VIEWPORT["height"], height)}
            if self.page.viewport_size == size:
                return
            self.page.set_viewport_size(size)
            self.page.wait_for_timeout(300)

    def capture(self, spec, out_dir):
        redactions = self.prepare(spec)
        full = bool(spec.get("full_page"))
        try:
            if full:
                self._fit_viewport()
            boxes, masks = self.resolve(spec)
            shot = self.page.screenshot(full_page=full, type="png")
        finally:
            if self.page.viewport_size != VIEWPORT:
                self.page.set_viewport_size(VIEWPORT)
        img = Image.open(io.BytesIO(shot)).convert("RGB")
        for box, mode in masks:
            img = annotate.apply_mask(img, box, mode)
        img = annotate.draw_boxes(img, [b["box"] for b in boxes], spec.get("badge", "top"))
        out_dir = Path(out_dir)
        png = out_dir / spec["area"] / f"{spec['id']}.png"
        annotate.save_clean(img, png)
        side = annotate.sidecar(spec["id"], spec["area"], spec["title"], boxes, redactions, img.size)
        side["url"] = spec["url"]
        if spec.get("menu"):
            side["menu"] = spec["menu"]
        if spec.get("frame_goto"):
            side["frame_goto"] = spec["frame_goto"]
        import json
        png.with_suffix(".json").write_text(json.dumps(side, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return png
