"""Generate the ten 1200 × 630 sharing images and the 128 × 128 favicon.

Run python tools/build_covers.py with Pillow built with FreeType WOFF2 support.
All fonts, source photographs and the brand mark are included in the project.
"""

from functools import lru_cache
from itertools import groupby
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PAPER = "#fbf8f2"
INK = "#2d372f"
WINE = "#713c49"
BRAND_INK = "#1b332a"
BRAND_CLAY = "#a04730"
LENGTHS = {"Короткая": "Короткая стрижка", "Средняя": "Средняя длина", "Длинная": "Длинные волосы"}
LANCZOS = Image.Resampling.LANCZOS


@lru_cache(maxsize=40)
def font(family, script, size, weight):
    face = ImageFont.truetype(str(ASSETS / "fonts" / f"{family}-{script}.woff2"), size)
    if family == "manrope":
        face.set_variation_by_axes([weight])
    return face


def script_for(char):
    return "cyr" if "\u0400" <= char <= "\u04ff" else "latin"


def lettering(canvas, text, left, baseline, size, family="manrope", weight=500, color=INK):
    # The project ships separate Cyrillic and Latin font subsets.
    x = left
    for script, chars in groupby(text, key=script_for):
        run = "".join(chars)
        face = font(family, script, size, weight)
        if canvas is not None:
            canvas.text((round(x), baseline), run, font=face, fill=color, anchor="ls")
        x += face.getlength(run)
    return x - left


def short_name(product):
    name = product["name"]
    return {"Фантазия и стиль": ["Фантазия", "и стиль"],
            "Основа под стрижку": ["Основа", "под стрижку"]}.get(name, [name])


def paste_mark(image, mark, bounds):
    scaled = ImageOps.contain(mark, bounds[2:], LANCZOS)
    x = bounds[0] + (bounds[2] - scaled.width) // 2
    y = bounds[1] + (bounds[3] - scaled.height) // 2
    image.paste(scaled, (x, y), scaled)


def render_cover(product, mark, logo):
    store = product is None
    source = ASSETS / "img" / "project.webp" if store else ROOT / product["image"]
    with Image.open(source) as original:
        portrait = ImageOps.fit(ImageOps.exif_transpose(original).convert("RGB"), (500, 630),
                                method=LANCZOS, centering=(.42, .48) if store else (.5, .5))
    cover = Image.new("RGB", (1200, 630), PAPER)
    cover.paste(portrait, (700, 0))
    draw = ImageDraw.Draw(cover)
    if store:
        paste_mark(cover, mark, (51, 33, 88, 88))
        lettering(draw, "Организация «Великан»", 158, 86, 29, weight=650, color=BRAND_INK)
    else:
        paste_mark(cover, logo, (55, 33, 423, 88))

    title = ["Лавка", "Великана"] if store else short_name(product)
    kicker = "БЛАГОТВОРИТЕЛЬНЫЙ МАГАЗИН" if store else "НАТУРАЛЬНЫЙ ПАРИК"
    y = 211 if store else 239 if len(title) == 2 else 271
    lettering(draw, kicker, 58, y, 23, weight=650, color=WINE)
    title_size = 111 if store else 97
    while max(lettering(None, line, 0, 0, title_size, "cormorant") for line in title) > 600:
        title_size -= 1
    for i, line in enumerate(title):
        y += int(title_size * (.93 if i else 1.04))
        face = "cormorant-italic" if store and i == 1 else "cormorant"
        color = (BRAND_INK, BRAND_CLAY)[i] if store else INK
        lettering(draw, line, 56, y, title_size, face, color=color)
    if store:
        desc = ["Готовые модели и парики", "по индивидуальным меркам"]
    else:
        length = LENGTHS[product["length"]]
        # The catalogue has two mid-length versions of «Естественность».
        shade = {"348": "блонд", "352": "тёмно-русый"}.get(str(product["productId"]))
        desc = [f"{length} · {shade}" if shade else length]
    for i, line in enumerate(desc):
        y += 54 if i == 0 else 39
        lettering(draw, line, 58, y, 32)
    draw.line((58, 552, 650, 552), fill="#c8c0b7")
    lettering(draw, "shop.velikan.info", 58, 593, 22, color=INK)
    return cover


def main():
    products = json.loads((ROOT / "catalog-data.json").read_text(encoding="utf-8-sig"))
    output = ASSETS / "og"
    output.mkdir(exist_ok=True)
    with Image.open(ASSETS / "brand" / "mark-512.png") as source:
        mark = source.convert("RGBA")
    with Image.open(ASSETS / "brand" / "logo.png") as source:
        logo = source.convert("RGBA")
    for product in [None, *products]:
        name = str(product["productId"]) if product else "store"
        render_cover(product, mark, logo).save(output / f"{name}.png", optimize=True)
    icon = Image.new("RGB", (128, 128), PAPER)
    paste_mark(icon, mark, (5, 5, 118, 118))
    icon.save(ASSETS / "img" / "favicon.png", optimize=True)


if __name__ == "__main__":
    main()
