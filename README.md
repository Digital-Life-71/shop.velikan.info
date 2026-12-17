# Лавка Великана

Предпросмотр редизайна благотворительного магазина на [GitHub Pages](https://digital-life-71.github.io/shop.velikan.info/).

В витрине девять моделей и 39 фотографий. На главной можно отфильтровать модели по длине, найти товар по названию и открыть галерею. У каждой модели есть отдельная страница с фотографиями, ценой и характеристиками. Сохранены страницы о магазине, контактах, доставке и оплате.

## Заказы и данные

Статическая [корзина](https://digital-life-71.github.io/shop.velikan.info/personalnyyrazdel/korzina/) хранит выбранные модели и количество в браузере. Добавить товар можно из каталога, быстрого просмотра или карточки. Перечень товаров, количество и сумму можно скопировать либо открыть в виде черновика письма на shop@velikan.info. Покупатель сам отправляет письмо из своей почты, магазин подтверждает наличие, доставку и оплату. Для личного кабинета и индивидуальных заявок сохранены ссылки на действующие страницы Битрикс24.

Цены и состав каталога сверены 17 декабря 2026 года. Это снимок каталога на указанную дату. Доступность, итоговую стоимость и доставку покупатель видит при оформлении. [Исходный каталог](https://shop.velikan.info/catalog/meditsinskie_tovary/) · [Условия доставки и оплаты](https://shop.velikan.info/dostavka/) · [Контакты](https://shop.velikan.info/kontakty/)

## Дизайн и изображения

Магазин продолжает серию сайтов «Великана» шрифтами Cormorant и Manrope. Для лавки создан собственный бордовый знак: буква «Л», нижний штрих которой напоминает прядь волос. Знак используется в шапке, подвале, иконке вкладки и обложках для соцсетей. Лицензии шрифтов лежат в `assets/fonts/`.

![Логотип Лавки Великана](assets/brand/logo.svg)

Полный логотип можно скачать в [SVG](assets/brand/logo.svg) и [PNG с прозрачным фоном](assets/brand/logo.png). Отдельный знак доступен в [векторе](assets/brand/mark.svg) и [PNG 512 × 512](assets/brand/mark-512.png). В векторном оригинале надпись переведена в кривые.

<details><summary>Эскиз и подготовка нового знака</summary>

Первоначальный эскиз создан встроенным ImageGen. Для векторного оригинала контур заново построен кубическими кривыми Безье и окрашен в #713c49. Запрос для эскиза приведён ниже.

Logo-brand: create a single bespoke flat logo symbol for a humane, high-quality Russian charitable natural wig atelier named Лавка Великана. Draw a compact, confident calligraphic Cyrillic Л (Lambda silhouette), integrated with a single flowing strand of hair. Two sculpted curved ribbon legs meet at a narrow elegant apex, with a distinctive open wave at the base like a strand of hair, interior white counters. The Cyrillic letter Л must be immediately apparent. Strong 1960s atelier monogram, modern simplification, varied thicks and thins, gracefully asymmetric balance, confident optical weight, visibly fresh and personal. Completely flat solid black silhouette on pure white background so the contours can be traced and recolored to deep wine. Center one large symbol within square canvas, generous margin. Deliver only the symbol, no words, no additional letters or icons, no samples, no decorative frames, no 3D, no drop shadow, no gradients, no mockup, no trademark symbol. Keep it crisp and simple enough to work at 24 pixels.

</details>

Фотографии каждой модели находятся в `assets/products/`. В [catalog-data.json](catalog-data.json) для каждой сохранены адрес исходной карточки и ссылки на фотографии. Иллюстрации для социальных сетей собраны из этих снимков и кадра проекта. Файл `assets/img/project.webp` — кадр из [ролика «Доброго парика»](https://добрыйпарик.рф/wp-content/uploads/2023/12/var-2.mp4).

Иллюстрацию мастерской для первого экрана создал встроенный ImageGen. Файлы [atelier.webp](assets/img/atelier.webp) и [atelier-small.webp](assets/img/atelier-small.webp) используются только для оформления.

<details><summary>Запрос для иллюстрации мастерской</summary>

Use case: photorealistic-natural. Project asset: landscape editorial cover photograph, conceptual still life for a Russian charitable wig atelier storefront. A very beautiful chestnut softly waved chin-length bob wig arranged on a simple cream linen milliner's wig block, featureless, fixed to an elegant dark turned wooden stand. Three-quarter rear view so the graceful S-curves at the nape and silk hair texture catch the light. Wig and block are centered at x=62% and span most of the image; show the whole wig and the table surface. At bottom left, a vintage amber comb and small steel scissors laid diagonally on rumpled muted blush linen. Warm dusty apricot plaster, soft shadow from an off-screen window, a thin shaft of afternoon sunshine, warm amber and nearly-black brown, nuanced natural colors. Premium analog editorial still life photography shot with a 70mm lens, rich darker shadows, subtle film grain, soft highlights, a real quiet workshop moment. Carefully composed as a full-bleed fashion editorial cover with room at top and no text overlay in the image. Landscape 3:2. No lettering, no human faces, no watermarks, no logos, no picture borders, no collage.

</details>

## Локальный просмотр и обновление

Готовый HTML, CSS, JavaScript, изображения и шрифты включены в репозиторий. Для локального просмотра выполните `python -m http.server 8000` из корня и откройте `http://localhost:8000/`.

При изменении данных каталога обновите `catalog-data.json` и фотографии, затем выполните `python -B tools/build.py` с Python 3.12 или новее. Этот шаг обновит главную, каталоги, товарные страницы, информационные страницы и 404. Графические обложки для соцсетей размещаются в `assets/og/`. Хостингу потребуется только содержимое репозитория.

Публикация настроена из корня ветки `main`. Страницы предпросмотра помечены `noindex`, ссылки canonical ведут на соответствующие страницы магазина. Боевой домен к GitHub Pages не привязан.
