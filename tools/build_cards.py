"""Render the shop catalogue from its verified Bitrix snapshot."""

import json
from html import escape
from pathlib import Path


SHOP = Path(__file__).resolve().parents[1]
ORDER = ["344", "364", "348", "368", "356", "376", "352", "360", "372"]
LENGTHS = {
    "Короткая": ("short", "Короткая стрижка"),
    "Средняя": ("medium", "Средняя длина"),
    "Длинная": ("long", "Длинные волосы"),
}


def _card(product):
    title = escape(product["name"])
    length, label = LENGTHS[product["length"]]
    image = escape(product["image"])
    source_url = escape(product["url"])
    link = f'catalog/item/{escape(product["id"])}/index.html'
    price = f'{product["price"]:,}'.replace(",", "\u00a0") + "\u00a0₽"
    specs = product["specs"]
    hair_length = escape(specs["Длина волос"].replace("-", "–")) + " см"
    description = f"{label} · {hair_length}"
    # One source lists two different colours and another lists none.
    colour = specs.get("Цвета в наличии") or specs.get("Цвет", "").split("(")[0].strip()
    if product["productId"] == "356":
        colour = ""
    characteristics = [
        ("Длина волос", hair_length),
        ("Оттенок", colour),
        ("Размер", specs.get("Размеры в наличии", "").split("(")[0].strip()),
        ("Имитация кожи головы", specs.get("Имитация кожи головы", "")),
    ]
    rows = "".join(
        f"<div><dt>{key}</dt><dd>{escape(value)}</dd></div>"
        for key, value in characteristics if value
    )
    photos = "".join(
        f'<a href="{escape(photo)}">Фото {n}</a>'
        for n, photo in enumerate(product["images"], 1)
    )
    full_name = escape(product["title"])
    return f'''<article class="lv-model" data-length="{length}" data-product-url="{source_url}">
      <div class="lv-card-portrait">
        <a class="lv-card-image-link" href="{link}" tabindex="-1" aria-hidden="true">
          <img src="{image}" alt="{full_name}" loading="lazy" decoding="async" width="640" height="800">
        </a>
        <button type="button" class="lv-card-view" aria-haspopup="dialog"
            aria-label="Быстрый просмотр — {full_name}" hidden>
          <svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M2 12s3.4-7 10-7 10 7 10 7-3.4 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="2.8"/>
          </svg>
        </button>
      </div>
      <p class="lv-card-meta">{description}</p>
      <h3 class="lv-card-name"><a class="lv-card-link" href="{link}" aria-label="{full_name}">{title}</a></h3>
      <div class="lv-card-purchase">
        <span class="lv-card-price model-price">{price}</span>
        <button type="button" class="lv-card-add" data-add-to-cart="{int(product['productId'])}"
            aria-label="В корзину — {full_name}">В корзину</button>
      </div>
      <div hidden class="lv-card-source">
        <div class="lv-card-photos">{photos}</div>
        <dl class="lv-card-specs">{rows}</dl>
      </div>
    </article>'''


def gen_cards():
    items = json.loads((SHOP / "catalog-data.json").read_text("utf-8"))
    priority = {pid: rank for rank, pid in enumerate(ORDER)}
    items.sort(key=lambda p: priority.get(p["productId"], len(priority)))
    return "\n".join(_card(p) for p in items)


def gen_dialog():
    return '''<dialog class="lv-card-dialog" aria-labelledby="lv-gallery-name">
      <div class="lv-card-panel">
        <button type="button" class="lv-card-close" aria-label="Закрыть быстрый просмотр" autofocus>×</button>
        <div class="lv-card-visual">
          <img class="lv-card-large" alt="" width="640" height="800">
          <div class="lv-card-pager" aria-label="Фотографии модели">
            <button type="button" data-gallery-prev aria-label="Предыдущее фото">←</button>
            <span class="lv-card-count" role="status" aria-live="polite" aria-atomic="true"></span>
            <button type="button" data-gallery-next aria-label="Следующее фото">→</button>
          </div>
        </div>
        <div class="lv-card-info">
          <p class="lv-card-length"></p>
          <h2 id="lv-gallery-name" class="lv-card-heading"></h2>
          <p class="lv-card-dialog-price"></p>
          <dl class="lv-card-characteristics"></dl>
          <div class="lv-card-actions">
            <button type="button" class="lv-card-add" data-add-to-cart="">В корзину</button>
            <a class="lv-card-basket-link" data-cart-dialog-link hidden>Перейти в корзину</a>
            <a class="lv-card-shop">Открыть карточку товара <span aria-hidden="true">↗</span></a>
          </div>
          <span data-cart-dialog-status role="status" class="lv-sr"></span>
        </div>
      </div>
    </dialog>'''
