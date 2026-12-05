#!/usr/bin/env python3
# Copyright (C) 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
#
# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Construye el manual de Tlania como un PDF con el tema de Tlania.

Se ejecuta mediante tools/manual-pdf/build.sh, que prepara el venv con versiones fijadas. Páginas: las
enlazadas desde el README.md de la carpeta del manual, en ese orden; después, las páginas numeradas de ui/
que no estén en esa lista, y al final ui/FALLAS.md si existe. El propio README.md es el primer capítulo
("Presentación").
"""
import argparse
import datetime
import hashlib
import html
import io
import ipaddress
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify as md_slugify
from pygments.style import Style
from pygments.token import (Comment, Error, Generic, Keyword, Name, Number, Operator, String, Token)
from pygments.formatters import HtmlFormatter
import pydyf
from PIL import Image
from weasyprint import CSS, HTML
from weasyprint.images import RasterImage
from weasyprint.text.fonts import FontConfiguration

HERE = Path(__file__).resolve().parent
# Tope de tamaño del PDF: GitHub avisa desde 50 MB y rechaza archivos de más de 100 MB. .github/ci/docs-tests.sh
# aplica el mismo límite a los PDF versionados.
MAX_PDF_BYTES = 40_000_000
LINK_RE = re.compile(r"\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")


class TlaniaLight(Style):
    """Estilo de Pygments con la paleta clara del tema de Tlania."""
    background_color = "#eef3ef"
    styles = {
        Token: "#13262a",
        Comment: "italic #536763",
        Keyword: "bold #086f6b",
        Keyword.Type: "#12505a",
        Operator: "#3f5450",
        String: "#8a4f12",
        Number: "#963fca",
        Name.Builtin: "#14613a",
        Name.Function: "#12505a",
        Name.Class: "bold #12505a",
        Name.Variable: "#9f2c27",
        Name.Tag: "bold #086f6b",
        Name.Attribute: "#14613a",
        Generic.Prompt: "bold #536763",
        Generic.Output: "#3f5450",
        Generic.Heading: "bold #086f6b",
        Generic.Deleted: "#9f2c27",
        Generic.Inserted: "#14613a",
        Error: "#9f2c27",
    }


def die(msg: str, code: int = 1) -> "None":
    print(f"build.py: {msg}", file=sys.stderr)
    raise SystemExit(code)


def slug(text: str) -> str:
    return md_slugify(text, "-")


# ----------------------------------------------------------------------------- descubrimiento de páginas
def discover(manual: Path) -> list[Path]:
    readme = manual / "README.md"
    if not readme.is_file():
        die(f"no se encontró {readme}")
    pages = [readme]
    seen = {readme.resolve()}

    def add(p: Path) -> None:
        r = p.resolve()
        if r not in seen and p.is_file():
            seen.add(r)
            pages.append(p)

    for m in LINK_RE.finditer(readme.read_text(encoding="utf-8")):
        target = (manual / m.group(1)).resolve()
        if target.name in ("TRACE.md", "README.md"):
            continue
        if manual.resolve() in target.parents:
            add(target)
    ui = manual / "ui"
    if ui.is_dir():
        for p in sorted(ui.glob("[0-9][0-9]-*.md")):
            add(p)
        add(ui / "FALLAS.md")
    return pages


# ----------------------------------------------------------------------------- de markdown a html
def render_page(path: Path, prefix: str, md_ids: dict, is_readme: bool):
    text = path.read_text(encoding="utf-8")
    if is_readme:
        text = re.sub(r"^# .*$", "# Presentación", text, count=1, flags=re.M)

    def sl(value, sep, *_):
        return f"{prefix}-{md_slugify(value, sep)}"

    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "attr_list", "sane_lists", "codehilite", "toc"],
        extension_configs={
            "codehilite": {"css_class": "codehilite", "guess_lang": False, "noclasses": False},
            "toc": {"slugify": sl},
        },
    )
    body = md.convert(text)
    heads = []

    def walk(tokens):
        for t in tokens:
            heads.append((t["level"], t["id"], html.unescape(re.sub(r"<[^>]+>", "", t["name"]))))
            walk(t.get("children", []))

    walk(md.toc_tokens)
    md_ids[path.resolve()] = {h[1] for h in heads}
    return body, heads


def callout_class(strong: str) -> str:
    s = strong.lower()
    if re.search(r"peligro|riesgo|cuidado|no use|error", s):
        return "danger"
    if re.search(r"advertencia|importante|atenci|versión alfa|alfa|precauci|aviso", s):
        return "warn"
    if re.search(r"listo|resultado|correcto", s):
        return "ok"
    return ""


def transform(body: str, path: Path, ctx: dict) -> str:
    """Reescribe enlaces, imágenes y avisos, y numera las figuras de una página ya convertida."""
    page_dir = path.resolve().parent
    pages = ctx["pages"]
    chap_id = ctx["chap_id"]
    ids = ctx["ids"]
    stats = ctx["stats"]

    def link(m):
        attrs, inner = m.group(1), m.group(2)
        hm = re.search(r'href="([^"]*)"', attrs)
        if not hm:
            return m.group(0)
        href = html.unescape(hm.group(1))
        if re.match(r"(https?:|mailto:)", href):
            return f'<a class="ext" href="{html.escape(href)}">{inner}</a>'
        if href.startswith("#"):
            frag = href[1:]
            tid = f"{chap_id[path.resolve()]}-{md_slugify(frag, '-')}"
            if tid in ids.get(path.resolve(), set()):
                return f'<a href="#{tid}">{inner}</a>'
            stats["unresolved"] += 1
            return f'<a href="#{chap_id[path.resolve()]}">{inner}</a>'
        base, _, frag = href.partition("#")
        target = (page_dir / base).resolve()
        if target in chap_id:
            tid = chap_id[target]
            if frag:
                cand = f"{tid}-{md_slugify(frag, '-')}"
                if cand in ids.get(target, set()):
                    tid = cand
                else:
                    stats["unresolved"] += 1
            title = ctx["titles"][target]
            plain = re.sub(r"<[^>]+>", "", inner).strip()
            if plain.endswith(".md") or plain.endswith(".md`"):
                inner = html.escape(title)
            return f'<a href="#{tid}">{inner}</a>'
        stats["unlinked"] += 1
        plain = re.sub(r"<[^>]+>", "", inner)
        return plain if not plain.endswith(".md") else html.escape(Path(base).stem)

    body = re.sub(r"<a ([^>]*)>(.*?)</a>", link, body, flags=re.S)

    def resolve_img(src: str) -> str:
        src = html.unescape(src)
        if re.match(r"(https?:|data:)", src):
            die(f"{path}: no se permite la imagen remota {src}")
        f = (page_dir / src).resolve()
        if not f.is_file():
            die(f"{path}: no se encontró la imagen: {src} (se buscó {f})")
        stats["images"].add(f)
        return f.as_uri()

    def img_parts(tag: str):
        am = re.search(r'alt="([^"]*)"', tag)
        sm = re.search(r'src="([^"]*)"', tag)
        if not sm:
            die(f"{path}: etiqueta de imagen sin src")
        return (am.group(1) if am else ""), resolve_img(sm.group(1))

    def fig(m):
        alt, uri = img_parts(m.group(1))
        ctx["fig"] += 1
        n = ctx["fig"]
        return (f'<figure id="fig-{n}"><img alt="{alt}" src="{uri}"/>'
                f'<figcaption><span class="fig">Figura {n}.</span>{alt}</figcaption></figure>')

    body = re.sub(r"<p>\s*(<img [^>]*/?>)\s*</p>", fig, body)

    def inline_img(m):
        if 'src="file:' in m.group(0):
            return m.group(0)
        alt, uri = img_parts(m.group(0))
        return f'<img alt="{alt}" src="{uri}"/>'

    body = re.sub(r"<img [^>]*/?>", inline_img, body)

    def quote(m):
        cls = callout_class(m.group(1))
        return f'<blockquote class="{cls}"><p><strong>{m.group(1)}</strong>' if cls else m.group(0)

    body = re.sub(r"<blockquote>\s*<p><strong>([^<]+)</strong>", quote, body)
    return body


# ----------------------------------------------------------------------------- armado del documento
def number_headings(body: str, chap_no: int, nums: dict) -> str:
    sec = {"n": 0}

    def h2(m):
        sec["n"] += 1
        label = f"{chap_no}.{sec['n']}"
        nums[m.group(1)] = label
        return f'<h2 id="{m.group(1)}"><span class="num">{label}</span>{m.group(2)}</h2>'

    return re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', h2, body, flags=re.S)


COVER_DEFAULT = {"kicker": "Manual de usuario", "title": "Manual de Tlania", "footer": "Manual",
                 "subtitle": "Central telefónica IP de software libre, en español, con Asterisk 24 LTS sobre Debian 13."}


def build_html(manual: Path, pages: list[Path], version: str, date: str, repo: Path,
               cover_text: dict | None = None):
    cover_text = {**COVER_DEFAULT, **(cover_text or {})}
    ctx = {"pages": pages, "chap_id": {}, "ids": {}, "titles": {}, "fig": 0,
           "stats": {"unresolved": 0, "unlinked": 0, "images": set()}}
    for i, p in enumerate(pages):
        ctx["chap_id"][p.resolve()] = f"ch{i:02d}"
    rendered = []
    for i, p in enumerate(pages):
        body, heads = render_page(p, ctx["chap_id"][p.resolve()], ctx["ids"], i == 0)
        title = heads[0][2] if heads else p.stem
        ctx["titles"][p.resolve()] = title
        rendered.append((p, body, heads))

    chapters, toc = [], []
    for i, (p, body, heads) in enumerate(rendered):
        cid = ctx["chap_id"][p.resolve()]
        body = transform(body, p, ctx)
        title = ctx["titles"][p.resolve()]
        # el H1 de la página pasa a ser el título del capítulo en su apertura
        n = i  # el capítulo 0 es la presentación
        label = "Presentación" if i == 0 else f"Capítulo {n}"
        nums: dict = {}
        body = number_headings(body, n, nums) if i else body
        m = re.search(r'<h1 id="([^"]+)">(.*?)</h1>', body, flags=re.S)
        if not m:
            die(f"{p}: la página no tiene encabezado de nivel 1")
        h1_id, h1_html = m.group(1), m.group(2)
        body = body.replace(m.group(0), "", 1)
        opener = (f'<div class="opener"><span class="label">{html.escape(label)}</span>'
                  f'<h1 id="{h1_id}">{h1_html}</h1></div>')
        chapters.append(f'<section class="chapter" id="{cid}">{opener}{body}</section>')
        # índice: capítulo y encabezados de nivel 2
        toc.append(f'<li class="ch"><a href="#{h1_id}">'
                   + (f'<span class="num">{n}</span>' if i else "")
                   + f'{h1_html}</a></li>')
        for level, hid, name in heads[1:]:
            if level == 2:
                num = nums.get(hid, "")
                toc.append(f'<li class="sec"><a href="#{hid}"><span class="num">{html.escape(num)}</span>{html.escape(name)}</a></li>')

    alfa = "alpha" in version.lower() or "alfa" in version.lower()
    cover = f"""
<section class="cover">
  <div class="ribbon top"><span></span><span></span><span></span><span></span><span></span><span></span></div>
  <img class="wordmark" alt="Tlania" src="{(HERE / 'assets/brand/tlania-wordmark-light.svg').as_uri()}"/>
  <div class="kicker">{html.escape(cover_text["kicker"])}</div>
  <h1>{html.escape(cover_text["title"])}</h1>
  <div class="subtitle">{html.escape(cover_text["subtitle"])}</div>
  <div class="meta">Versión {html.escape(version)} &middot; {html.escape(date)}
    {'<span class="note">Versión alfa: prueba de concepto, no apta para producción.</span>' if alfa else ''}
  </div>
  <div class="ribbon bottom"><span></span><span></span><span></span><span></span><span></span><span></span></div>
</section>"""
    toc_html = f'<section class="toc"><h1 class="toc-title">Contenido</h1><ol>{"".join(toc)}</ol></section>'
    style = f'body {{ string-set: footer "Tlania {version} \\00B7  {cover_text["footer"]}"; }}'
    fmt = HtmlFormatter(style=TlaniaLight, cssclass="codehilite")
    doc = (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"/>'
           f'<title>{html.escape(cover_text["title"])} {html.escape(version)}</title>'
           f'<meta name="author" content="Tlania"/>'
           f'<meta name="description" content="{html.escape(cover_text["kicker"])} de Tlania {html.escape(version)}"/>'
           f'<meta name="generator" content="tools/manual-pdf"/>'
           f'<meta name="dcterms.created" content="{date}T00:00:00+00:00"/>'
           f'<meta name="dcterms.modified" content="{date}T00:00:00+00:00"/>'
           f'<style>{style}</style><style>{fmt.get_style_defs(".codehilite")}</style></head>'
           f'<body>{cover}{toc_html}{"".join(chapters)}</body></html>')
    return doc, ctx


def default_version(manual: Path) -> str:
    m = re.search(r"^# .*?(\d+\.\d+\.\d+[-\w.]*)", (manual / "README.md").read_text(encoding="utf-8"), flags=re.M)
    return m.group(1) if m else "0.0.0"


def default_date(repo: Path) -> str:
    try:
        out = subprocess.run(["git", "-C", str(repo), "log", "-1", "--format=%cs"], capture_output=True, text=True, timeout=20)
        if out.returncode == 0 and re.match(r"\d{4}-\d{2}-\d{2}$", out.stdout.strip()):
            return out.stdout.strip()
    except Exception:
        pass
    return datetime.date.today().isoformat()


def build(args) -> Path:
    manual = Path(args.manual_dir).resolve()
    pages = discover(manual)
    version = args.version or default_version(manual)
    date = args.date or default_date(Path(args.repo))
    cover_text = {k: getattr(args, k) for k in ("title", "kicker", "subtitle", "footer")
                  if getattr(args, k, None)}
    doc, ctx = build_html(manual, pages, version, date, Path(args.repo), cover_text)
    out = Path(args.out) if args.out else manual / "Tlania-manual.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    ident = hashlib.sha256(doc.encode("utf-8")).digest()[:16]
    # fontTools pone la hora actual en head.modified salvo que SOURCE_DATE_EPOCH esté definida
    os.environ["SOURCE_DATE_EPOCH"] = str(int(datetime.datetime.fromisoformat(date + "T00:00:00+00:00").timestamp()))
    random.seed(ident)  # WeasyPrint sortea el prefijo de cada subconjunto de fuente: misma entrada, mismos bytes
    if not shutil.which("pngquant"):
        die("falta pngquant, que reduce las imágenes del PDF a 256 colores (instálelo: apt-get install pngquant)", 2)
    RasterImage.get_x_object = indexed_x_object  # imágenes con paleta; véase indexed_x_object
    fonts = FontConfiguration()  # necesario para que surtan efecto las reglas @font-face de manual.css
    HTML(string=doc, base_url=str(manual) + "/").write_pdf(
        str(out), stylesheets=[CSS(filename=str(HERE / "manual.css"), font_config=fonts)],
        font_config=fonts, pdf_identifier=ident, pdf_tags=True)
    print(f"imágenes: {IMAGE_STATS['indexed']} de {IMAGE_STATS['images']} RGB guardadas con paleta, "
          f"{IMAGE_STATS['rgb_bytes']} -> {IMAGE_STATS['pdf_bytes']} bytes")
    st = ctx["stats"]
    print(f"construido {out} ({out.stat().st_size} bytes): {len(pages)} capítulos, {ctx['fig']} figuras, "
          f"{len(st['images'])} archivos de imagen, {st['unlinked']} enlaces al repositorio pasados a texto, "
          f"{st['unresolved']} fragmentos sin resolver")
    return out


# ----------------------------------------------------------------------------- compresión de imágenes
def png_parts(data: bytes):
    """Devuelve (profundidad de bits, paleta PLTE, datos IDAT) de un PNG con paleta (de Pillow o de pngquant)."""
    pos, depth, plte, idat = 8, None, b"", []
    while pos < len(data):
        n = int.from_bytes(data[pos:pos + 4], "big")
        kind, body = data[pos + 4:pos + 8], data[pos + 8:pos + 8 + n]
        if kind == b"IHDR":
            depth = body[8]
        elif kind == b"PLTE":
            plte = body
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"tRNS":  # no se espera: el origen es RGB sin transparencia
            return None, b"", b""
        pos += 12 + n
    return depth, plte, b"".join(idat)


class HexString(pydyf.Object):
    """Cadena binaria de PDF en hexadecimal (en una cadena literal, un byte 0x0d se leería como 0x0a)."""
    def __init__(self, raw: bytes):
        super().__init__()
        self.raw = raw

    @property
    def data(self):
        return b"<" + self.raw.hex().encode() + b">"


# 256 colores, sin tramado (--nofs), sin metadatos; lee y escribe por la entrada y la salida estándar
PNGQUANT = ["pngquant", "--nofs", "--strip", "256", "-"]
IMAGE_STATS = {"images": 0, "indexed": 0, "rgb_bytes": 0, "pdf_bytes": 0}
_rgb_x_object = RasterImage.get_x_object


def indexed_x_object(self, interpolate, dpi_ratio):
    """RasterImage.get_x_object de WeasyPrint 70, pero con las imágenes RGB guardadas con paleta (/Indexed).

    WeasyPrint incrusta cada PNG como RGB de 24 bits; las capturas de la interfaz tienen pocos colores y con
    paleta ocupan cerca de un tercio. Si la imagen tiene 256 colores o menos, la paleta son sus colores exactos
    y no se pierde nada; si tiene más, pngquant la reduce a 256 sin tramado (el tramado ensucia el texto). Solo
    cambia lo que se escribe en el PDF: los PNG de docs/ no se tocan. Las imágenes con transparencia, JPEG o en
    gris, y las que no se reducen, quedan como las deja WeasyPrint.
    """
    stream = _rgb_x_object(self, interpolate, dpi_ratio)
    extra = stream.extra
    if self.format != "PNG" or self.mode != "RGB" or "SMask" in extra or extra.get("ColorSpace") != "/DeviceRGB":
        return stream
    rgb_size = sum(len(part.data if isinstance(part, pydyf.Object) else part) for part in stream.stream)
    im = Image.open(io.BytesIO(self.image_data.data)).convert("RGB")
    colors = im.getcolors(256)
    if colors:  # sin pérdida: la paleta son exactamente los colores de la imagen
        # se asigna el índice a mano: Image.quantize(palette=...) aproxima y puede mover un color unos niveles
        palette = sorted(bytes(c) for _, c in colors)
        index = {c: i for i, c in enumerate(palette)}
        raw = im.tobytes()
        q = Image.frombytes("P", im.size, bytes(index[raw[i:i + 3]] for i in range(0, len(raw), 3)))
        q.putpalette(b"".join(palette))
        buf = io.BytesIO()
        q.save(buf, format="PNG", optimize=True)
        png = buf.getvalue()
    else:
        buf = io.BytesIO()
        im.save(buf, format="PNG")
        res = subprocess.run(PNGQUANT, input=buf.getvalue(), capture_output=True)
        if res.returncode != 0:
            die(f"pngquant falló ({res.returncode}): {res.stderr.decode(errors='replace').strip()}")
        png = res.stdout
    depth, plte, idat = png_parts(png)
    IMAGE_STATS["images"] += 1
    IMAGE_STATS["rgb_bytes"] += rgb_size
    if not idat or len(idat) >= rgb_size:
        IMAGE_STATS["pdf_bytes"] += rgb_size
        return stream
    IMAGE_STATS["indexed"] += 1
    IMAGE_STATS["pdf_bytes"] += len(idat)
    extra = pydyf.Dictionary(extra)
    extra["ColorSpace"] = pydyf.Array(["/Indexed", "/DeviceRGB", len(plte) // 3 - 1, HexString(plte)])
    extra["BitsPerComponent"] = depth
    extra["DecodeParms"] = pydyf.Dictionary({"Predictor": 15, "Colors": 1, "BitsPerComponent": depth,
                                             "Columns": im.width})
    return pydyf.Stream([idat], extra)


# ----------------------------------------------------------------------------- comprobaciones
def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def check(pdf: Path, args) -> int:
    from pypdf import PdfReader
    errors = []
    info = run(["pdfinfo", str(pdf)])
    if info.returncode != 0:
        die(f"pdfinfo falló con {pdf}")
    pages = int(re.search(r"^Pages:\s+(\d+)", info.stdout, flags=re.M).group(1))
    title = re.search(r"^Title:\s+(.+)$", info.stdout, flags=re.M)
    print(f"check: {pages} páginas, título {'definido' if title else 'FALTA'}")
    if pages < 3:
        errors.append("menos de 3 páginas")
    if not title:
        errors.append("el PDF no tiene título")
    size = pdf.stat().st_size
    print(f"check: {size} bytes (tope {MAX_PDF_BYTES})")
    if size > MAX_PDF_BYTES:
        errors.append(f"el PDF pesa {size} bytes, más que el tope de {MAX_PDF_BYTES} (tamaño)")

    def count(o):
        return sum(count(x) if isinstance(x, list) else 1 for x in o)

    reader = PdfReader(str(pdf))
    marks = count(reader.outline)
    print(f"check: {marks} marcadores")
    if marks < 3:
        errors.append("faltan los marcadores (outline) o son muy pocos")

    fonts = run(["pdffonts", str(pdf)]).stdout.splitlines()[2:]
    notemb = [f for f in fonts if f.split()[-5] != "yes"]
    print(f"check: {len(fonts)} fuentes, {len(notemb)} sin incrustar")
    if not fonts or notemb:
        errors.append("hay una fuente sin incrustar")

    text = run(["pdftotext", "-layout", str(pdf), "-"]).stdout
    manual = Path(args.manual_dir).resolve()
    audit_dir = args.audit_dir
    if not audit_dir:
        audit_dir = os.environ.get("TLANIA_AUDIT_DIR") or str(Path.home() / "tlania-lab" / "audit")
    terms, allow = Path(audit_dir) / "audit-terms.txt", Path(audit_dir) / "audit-allow.txt"

    # IPv4 en el texto: nunca de redes de hosts (RFC 1918, compartida 100.64/10, enlace local), salvo que estén
    # en un rango de documentación o en la lista de permitidos revisada; y nada que el Markdown no contenga.
    reviewed = []
    if allow.is_file():
        for line in allow.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2 and parts[0] == "IP_PRIVATE":
                reviewed.append(re.compile(parts[1]))
    docs_nets = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]
    host_nets = [ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "100.64.0.0/10", "169.254.0.0/16")]
    src_ips = set()
    for pg in manual.rglob("*.md"):
        src_ips |= set(re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", pg.read_text(encoding="utf-8")))
    bad_priv = new_ip = 0
    for ip in set(re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", text)):
        try:
            a = ipaddress.IPv4Address(ip)
        except ValueError:
            continue
        if any(a in n for n in host_nets) and not any(a in n for n in docs_nets) and not any(r.search(ip) for r in reviewed):
            bad_priv += 1
        elif ip not in src_ips:
            new_ip += 1
    print(f"check: direcciones IPv4 en el texto: {bad_priv} privadas y sin revisar, {new_ip} que no están en las fuentes")
    if bad_priv:
        errors.append("hay una dirección IPv4 privada en el texto del PDF (ipv4)")
    if new_ip:
        errors.append("una dirección IPv4 del texto del PDF no está en las fuentes Markdown (ipv4)")

    # auditoría de datos personales (tools/audit-personal-data.sh): el texto no puede tener más hallazgos por clase
    # que el Markdown del que sale, y las clases del laboratorio deben ser cero
    script = Path(args.repo) / "tools" / "audit-personal-data.sh"
    if terms.is_file() and script.is_file():
        def counts(tree: Path, label: str) -> dict:
            cmd = ["bash", str(script), "--tree", str(tree), "--terms", str(terms), "--label", label]
            if allow.is_file():
                cmd += ["--allow", str(allow)]
            res = run(cmd)
            return {m.group(1): int(m.group(2)) for m in re.finditer(r"SUMMARY %s (\S+) findings=(\d+)" % re.escape(label), res.stdout + res.stderr)}

        tmp = Path(tempfile.mkdtemp(prefix="manual-pdf-audit."))
        try:
            (tmp / "pdf").mkdir()
            (tmp / "md").mkdir()
            (tmp / "pdf" / "manual.txt").write_text(text, encoding="utf-8")
            for pg in manual.rglob("*.md"):
                dst = tmp / "md" / pg.relative_to(manual)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(pg, dst)
            got, base = counts(tmp / "pdf", "pdf"), counts(tmp / "md", "md")
            worse = sorted(c for c, n in got.items() if c != "TOTAL" and n > base.get(c, 0))
            lab = sorted(c for c, n in got.items() if c in ("LAB-IP", "LAB-HOST", "PVE", "HOME") and n > 0)
            print(f"check: auditoría de datos personales: texto {got.get('TOTAL', 0)} hallazgos, Markdown {base.get('TOTAL', 0)} (los valores nunca se imprimen)")
            if worse or lab:
                errors.append("la auditoría de datos personales del texto del PDF tiene hallazgos que no están en el Markdown: " + ", ".join(worse + lab))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    else:
        print("check: auditoría de datos personales omitida (no hay lista de términos)")

    for e in errors:
        print(f"check FALLÓ: {e}", file=sys.stderr)
    print("check: OK" if not errors else f"check: {len(errors)} problema(s)")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True, help="raíz del repositorio (la pone build.sh)")
    ap.add_argument("--manual-dir", default=None, help="carpeta con README.md y las páginas (por omisión docs/manual)")
    ap.add_argument("--out", default=None, help="PDF que se escribe (por omisión MANUAL_DIR/Tlania-manual.pdf)")
    ap.add_argument("--version", default=None, help="versión en la portada (por omisión, la de README.md)")
    ap.add_argument("--date", default=None, help="fecha en la portada, AAAA-MM-DD (por omisión, la fecha de HEAD)")
    ap.add_argument("--title", default=None, help="título de la portada (por omisión: Manual de Tlania)")
    ap.add_argument("--kicker", default=None, help="línea sobre el título de la portada (por omisión: Manual de usuario)")
    ap.add_argument("--subtitle", default=None, help="línea bajo el título de la portada")
    ap.add_argument("--footer", default=None, help="palabra del pie de página (por omisión: Manual)")
    ap.add_argument("--check", action="store_true", help="verifica el PDF después de construirlo")
    ap.add_argument("--check-only", metavar="FILE", help="verifica un PDF existente y termina")
    ap.add_argument("--audit-dir", default=None, help="carpeta con audit-terms.txt y audit-allow.txt")
    args = ap.parse_args()
    if args.manual_dir is None:
        args.manual_dir = str(Path(args.repo) / "docs" / "manual")
    if args.check_only:
        return check(Path(args.check_only), args)
    pdf = build(args)
    return check(pdf, args) if args.check else 0


if __name__ == "__main__":
    sys.exit(main())
