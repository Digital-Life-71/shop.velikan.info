"""Render catalogue item pages from the public shop snapshot."""

from collections import Counter
from html import escape


def build_detail(write_page, products):
    titles = Counter(item["title"] for item in products)
    for product in products:
        name = escape(product["name"])
        title = escape(product["title"])
        photos = [escape(photo) for photo in product["images"]]
        total = len(photos)
        price = f'{product["price"]:,}'.replace(",", "\N{NO-BREAK SPACE}")
        long_title = product["title"]
        shade = product["specs"].get("Цвета в наличии", "") if titles[long_title] > 1 else ""
        if shade:
            long_title += f", {shade}"
        size = product["specs"].get("Длина волос", "").replace("-", "–")
        lengths = {"Длинная": "Длинные волосы", "Средняя": "Средняя длина", "Короткая": "Короткая стрижка"}
        length_label = lengths[product["length"]]
        kind = "Основа для парика" if product["productId"] == "372" else "Медицинский парик"
        descriptions = []
        for key, value in product["specs"].items():
            label = {"Медицинский парик": "Модель", "Размеры в наличии": "Размер", "Цвета в наличии": "Оттенки в каталоге"}.get(key, key)
            if key == "Длина волос":
                value = f"{size} см"
            if key == "Медицинский парик":
                value = value.replace("длинна волос", "длина волос")
            descriptions.append(f"<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>")
        thumbs = []
        for number, photo in enumerate(photos, 1):
            current = ' aria-current="true"' if number == 1 else ""
            thumbs.append(f'''<a class="lv-detail-thumb" href="{photo}" data-thumb{current} aria-label="Фото {number} из {total}">
              <img src="{photo}" alt="" width="80" height="94" loading="lazy" decoding="async">
            </a>''')
        body = f'''<article class="lv-detail">
          <nav class="lv-detail-crumbs" aria-label="Хлебные крошки">
            <a href="../../../#lv-catalog">Каталог</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span>
          </nav>
          <div class="lv-detail-grid">
            <section class="lv-detail-gallery" aria-label="Фотографии модели">
              <div class="lv-detail-frame">
                <a class="lv-detail-open" href="{photos[0]}" aria-label="Открыть фото модели в полном размере">
                  <img class="lv-detail-image" src="{photos[0]}" alt="{title}, фото 1" width="720" height="840" fetchpriority="high">
                </a>
                <span class="lv-detail-index" aria-live="polite" aria-atomic="true">1 / {total}</span>
                <div class="lv-detail-paging" hidden>
                  <button type="button" data-step="-1" aria-label="Предыдущее фото"><span aria-hidden="true">←</span></button>
                  <button type="button" data-step="1" aria-label="Следующее фото"><span aria-hidden="true">→</span></button>
                </div>
              </div>
              <div class="lv-detail-thumbs" aria-label="Выбор фотографии">{"".join(thumbs)}</div>
            </section>
            <section class="lv-detail-info" aria-labelledby="lv-detail-heading">
              <p class="lv-detail-type">{kind}</p>
              <h1 id="lv-detail-heading">{name}</h1>
              <p class="lv-detail-length">{length_label} <span aria-hidden="true">·</span> {size} см{f" · {escape(shade)}" if shade else ""}</p>
              <p class="lv-detail-price"><data value="{product["price"]}">{price} ₽</data></p>
              <div class="lv-detail-cart-actions">
                <button class="lv-detail-buy" type="button" data-add-to-cart="{int(product['productId'])}">В корзину</button>
                <a class="lv-detail-cart-link" href="../../../personalnyyrazdel/korzina/index.html">Перейти в корзину</a>
              </div>
              <a class="lv-detail-store" href="{escape(product["url"])}">Карточка в действующем магазине <span aria-hidden="true">↗</span></a>
              <h2 class="lv-detail-subtitle">Характеристики</h2>
              <dl class="lv-detail-specs">{"".join(descriptions)}</dl>
            </section>
          </div>
        </article>'''
        description = f'{long_title} в «Лавке Великана». Длина волос {size} см, цена {price} ₽. Фотографии, характеристики и оформление заказа.'
        write_page(f'catalog/item/{product["id"]}', f"{long_title} — Лавка Великана", description, body)
