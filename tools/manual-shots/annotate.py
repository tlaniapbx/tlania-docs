# SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Lado de la imagen de tools/manual-shots: recuadros rojos numerados, máscaras, PNG sin metadatos y registro JSON.

Solo Pillow, sin navegador. Un recuadro es (x, y, ancho, alto) en píxeles de la imagen final.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RED = (220, 30, 30)
WHITE = (255, 255, 255)
MASK_GRAY = (90, 90, 90)
FRAME_WIDTH = 3
BADGE_MIN = 24
MOSAIC_BLOCK = 12


def _font(size=16):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow anterior a 10.1 solo tiene una fuente de mapa de bits fija
        return ImageFont.load_default()


def draw_boxes(img, boxes, badge="top"):
    """Devuelve una copia de img con un marco rojo por recuadro y una insignia numerada (1, 2, ...) en su esquina
    superior izquierda: tan arriba del recuadro como lo permita la imagen (dentro solo cuando toca el borde superior)."""
    out = img.convert("RGB").copy()
    draw = ImageDraw.Draw(out)
    font = _font(16)
    for number, (x, y, w, h) in enumerate(boxes, start=1):
        x, y, w, h = int(round(x)), int(round(y)), int(round(w)), int(round(h))
        w, h = max(w, 1), max(h, 1)
        # un elemento diminuto (una casilla, un icono) también recibe un marco visible: el recuadro crece desde su centro
        min_side = 2 * FRAME_WIDTH + 2
        if w < min_side:
            x, w = x - (min_side - w) // 2, min_side
        if h < min_side:
            y, h = y - (min_side - h) // 2, min_side
        for i in range(FRAME_WIDTH):
            # un recuadro más delgado que el doble del marco (un botón de opción, un control de 1 px) recibe un marco más fino, nunca un error
            if w - 1 - i < i or h - 1 - i < i:
                break
            draw.rectangle([x + i, y + i, x + w - 1 - i, y + h - 1 - i], outline=RED)
        text = str(number)
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        tw, th = right - left, bottom - top
        bw = max(BADGE_MIN, tw + 12)
        bh = BADGE_MIN
        # tan arriba de la esquina superior izquierda como lo permita la imagen, para que el contenido bajo el recuadro se siga leyendo
        by = max(0, y - bh)
        bx = x
        if badge == "left":
            # filas apretadas: la insignia va a la izquierda del recuadro, centrada, para no invadir la fila vecina
            bx, by = max(0, x - bw - 2), max(0, y + (h - bh) // 2)
        draw.rounded_rectangle([bx, by, bx + bw - 1, by + bh - 1], radius=5, fill=RED)
        draw.text((bx + (bw - tw) / 2 - left, by + (bh - th) / 2 - top), text, font=font, fill=WHITE)
    return out


def apply_mask(img, box, mode="fill"):
    """Devuelve una copia de img con el recuadro oculto: "fill" es un color sólido, "blur" es un mosaico grueso."""
    out = img.convert("RGB").copy()
    x, y, w, h = (int(round(v)) for v in box)
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(out.width, x + w), min(out.height, y + h)
    if x1 <= x0 or y1 <= y0:
        return out
    if mode == "fill":
        ImageDraw.Draw(out).rectangle([x0, y0, x1 - 1, y1 - 1], fill=MASK_GRAY)
    elif mode == "blur":
        region = out.crop((x0, y0, x1, y1))
        small = region.resize((max(1, (x1 - x0) // MOSAIC_BLOCK), max(1, (y1 - y0) // MOSAIC_BLOCK)), Image.BOX)
        out.paste(small.resize(region.size, Image.NEAREST), (x0, y0))
    else:
        raise ValueError(f"modo de máscara desconocido {mode!r} (fill o blur)")
    return out


def save_clean(img, path):
    """Guarda img como PNG solo con píxeles: sin bloques de texto, EXIF, hora, perfil de color ni resolución."""
    rgb = img.convert("RGB")
    clean = Image.frombytes("RGB", rgb.size, rgb.tobytes())
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    clean.save(path, format="PNG", optimize=True)


def sidecar(page_id, area, title, boxes, redactions, size):
    """El registro JSON junto a una imagen: qué significa cada número, para contrastar con él el texto del manual."""
    return {
        "id": page_id,
        "area": area,
        "title": title,
        "image": f"{area}/{page_id}.png",
        "size": [int(size[0]), int(size[1])],
        "redactions": int(redactions),
        "boxes": [
            {"number": n, "selector": b["selector"], "label": b.get("label", ""),
             "box": [int(round(v)) for v in b["box"]]}
            for n, b in enumerate(boxes, start=1)
        ],
    }
