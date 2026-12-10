# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Recorrido de menús de tools/manual-shots: lee la navegación de la interfaz web y abre cada página una vez.

Solo se siguen los enlaces del menú (navegación GET); no se pulsa, llena ni envía nada. De cada página
registra el estado, el título, el encabezado, los errores de PHP y de JavaScript y el tiempo de carga. La
salida solo contiene rutas, nunca la dirección del sitio.
"""
import json
import re
import time
from datetime import date
from urllib.parse import urlparse

# El menú es la barra lateral del tema (nav.tl-nav): cada categoría es un li.tl-nav__group con su enlace
# de cabecera; sus páginas directas forman un grupo sin rótulo y cada submenú (li.has-sub) un grupo rotulado.
TREE_JS = r"""() => {
  const link = a => ({name: a.textContent.trim(), href: a.getAttribute('href')});
  const kids = li => { const ul = li.querySelector(':scope > ul'); return ul ? [...ul.children].filter(c => c.tagName === 'LI') : []; };
  const own = li => li.querySelector(':scope > a');
  return [...document.querySelectorAll('nav.tl-nav > ul > li.tl-nav__group')].map(li => {
    const head = own(li);
    const direct = kids(li).filter(c => !c.classList.contains('has-sub') && own(c)).map(c => link(own(c)));
    const groups = direct.length ? [{eyebrow: null, links: direct}] : [];
    for (const sub of kids(li).filter(c => c.classList.contains('has-sub') && own(c))) {
      const a = own(sub);
      groups.push({eyebrow: a.textContent.trim(), links: [link(a), ...kids(sub).filter(own).map(c => link(own(c)))]});
    }
    return {name: head ? head.textContent.trim() : null, head: head ? head.getAttribute('href') : null, groups};
  });
}"""

PAGE_JS = r"""() => {
  const t = (document.body && document.body.innerText) || '';
  const h = document.querySelector('h1, h2, .tl-page-title, .tl-title');
  return {text: t.slice(0, 20000), heading: h ? h.textContent.trim().slice(0, 120) : '',
          iframes: document.querySelectorAll('iframe').length, forms: document.querySelectorAll('form').length,
          tables: document.querySelectorAll('table').length, inputs: document.querySelectorAll('input, select, textarea').length,
          loginForm: !!document.querySelector('#input_user')};
}"""

PHP_ERR = re.compile(r"(Fatal error|Parse error|Warning:|Notice:|Deprecated:|Uncaught |Stack trace|Traceback \(most recent|"
                     r"Internal Server Error|Service Unavailable|Call to undefined|Undefined (variable|index|array key))")


def norm(href):
    """Solo ruta y consulta: un enlace absoluto se recorta a su ruta para que nunca se registre un host."""
    p = urlparse(href)
    out = p.path.lstrip("/") or "index.php"
    return out + (("?" + p.query) if p.query else "")


def menu_id(path):
    m = re.search(r"[?&]menu=([A-Za-z0-9_\-]+)", path)
    return m.group(1) if m else None


MODULE_LINKS_JS = r"""() => [...document.querySelectorAll('a[href*="display="]')].map(a => [a.getAttribute('href'), a.textContent.trim().slice(0, 60)])"""


def crawl_pbx(session, messages):
    """Las páginas de la PBX son un iframe de index.php?menu=pbxadmin: abre en él cada config.php?display=..."""
    page = session.page
    page.goto(session.base + "/index.php?menu=pbxadmin", wait_until="load")
    page.wait_for_timeout(2500)
    frame = next((f for f in page.frames if f != page.main_frame and "config.php" in f.url), None)
    if frame is None:
        return []
    seen, order = {}, []
    for href, text in frame.evaluate(MODULE_LINKS_JS):
        key = norm(href)
        if key not in seen:
            seen[key] = text
            order.append(key)
    out = []
    for key in order:
        messages.clear()
        t0 = time.time()
        try:
            path = "/admin/" + key.split("/")[-1]
            frame.goto(session.base + path, wait_until="domcontentloaded", timeout=20000)
            try:
                frame.wait_for_load_state("load", timeout=6000)
            except Exception:  # noqa: BLE001  una página que nunca avisa que cargó se lee igual
                pass
            info = frame.evaluate(PAGE_JS)
            note = "navigation ok"
        except Exception as exc:  # noqa: BLE001
            info = {"text": "", "heading": "", "iframes": 0, "forms": 0, "tables": 0, "inputs": 0, "loginForm": False}
            note = f"navigation failed: {str(exc)[:120]}"
        m = re.search(r"display=([A-Za-z0-9_\-]+)", key)
        print(f"  pbx {m.group(1) if m else key}: {note} {int((time.time() - t0) * 1000)} ms", flush=True)
        out.append({"display": m.group(1) if m else key, "href": "admin/" + key.split("/")[-1], "link_text": seen[key],
                    "heading": info["heading"], "forms": info["forms"], "tables": info["tables"], "inputs": info["inputs"],
                    "php_errors": sorted({x.group(0) for x in PHP_ERR.finditer(info["text"])}),
                    "js_errors": [f"{k}: {v}" for k, v in messages][:5], "note": note, "ms": int((time.time() - t0) * 1000)})
    return out


def run(session, json_path):
    page = session.page
    page.goto(session.base + "/index.php", wait_until="load")
    tree = page.evaluate(TREE_JS)
    for cat in tree:
        cat["head"] = norm(cat["head"]) if cat["head"] else None
        for g in cat["groups"]:
            g["links"] = [{"name": l["name"], "href": norm(l["href"])} for l in g["links"] if menu_id(l["href"] or "")]
    hrefs = []
    for cat in tree:
        for h in [cat["head"]] + [l["href"] for g in cat["groups"] for l in g["links"]]:
            if h and menu_id(h) and h not in hrefs:
                hrefs.append(h)
    messages = []
    page.on("console", lambda m: messages.append(("console", m.text[:200])) if m.type == "error" else None)
    page.on("pageerror", lambda e: messages.append(("pageerror", str(e)[:200])))
    pages = []
    for href in hrefs:
        messages.clear()
        t0 = time.time()
        status = None
        try:
            resp = page.goto(session.base + "/" + href, wait_until="load", timeout=45000)
            status = resp.status if resp else None
            try:
                page.wait_for_load_state("networkidle", timeout=6000)
            except Exception:  # noqa: BLE001
                pass
            info = page.evaluate(PAGE_JS)
            err = "navigation ok"
        except Exception as exc:  # noqa: BLE001
            info = {"text": "", "heading": "", "iframes": 0, "forms": 0, "tables": 0, "inputs": 0, "loginForm": False}
            err = f"navigation failed: {str(exc)[:120]}"
        php = sorted({m.group(0) for m in PHP_ERR.finditer(info["text"])})
        pages.append({
            "href": href, "menu": menu_id(href), "status": status, "title": page.title(), "heading": info["heading"],
            "iframes": info["iframes"], "forms": info["forms"], "tables": info["tables"], "inputs": info["inputs"],
            "php_errors": php, "js_errors": [f"{k}: {v}" for k, v in messages][:5],
            "session_lost": info["loginForm"], "note": err, "ms": int((time.time() - t0) * 1000),
        })
        if info["loginForm"]:
            session.login()
    pbx = crawl_pbx(session, messages)
    out = {"generated": date.today().isoformat(), "tree": tree, "pages": pages, "pbx_modules": pbx}
    from pathlib import Path
    Path(json_path).parent.mkdir(parents=True, exist_ok=True)
    Path(json_path).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    bad = [p for p in pages if p["php_errors"] or (p["status"] or 0) >= 400 or p["session_lost"] or p["note"] != "navigation ok"]
    bad += [p for p in pbx if p["php_errors"] or p["note"] != "navigation ok"]
    print(f"crawl: {len(tree)} menús, {len(pages)} páginas, {len(pbx)} páginas de módulos de la PBX, {len(bad)} con algún problema -> {json_path}")
    return 0
