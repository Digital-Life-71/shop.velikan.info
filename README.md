# Лавка Великана

Предпросмотр редизайна благотворительного магазина на [GitHub Pages](https://digital-life-71.github.io/shop.velikan.info/).

В витрине девять моделей и 39 фотографий. На главной можно отфильтровать модели по длине, найти товар по названию и открыть галерею. У каждой модели есть отдельная страница с фотографиями, ценой и характеристиками. Сохранены страницы о магазине, контактах, доставке и оплате.

## Заказы и данные

Статические страницы размещены на GitHub Pages. Кнопка «Оформить в магазине» ведёт в соответствующую товарную карточку действующего магазина. Корзину, личный кабинет, заявки на индивидуальный парик и парик из своих волос обслуживает Битрикс24. Форма обратной связи открывается на странице контактов магазина.

Цены и состав каталога сверены 17 декабря 2026 года. Это снимок каталога на указанную дату. Доступность, итоговую стоимость и доставку покупатель видит при оформлении. [Исходный каталог](https://shop.velikan.info/catalog/meditsinskie_tovary/) · [Условия доставки и оплаты](https://shop.velikan.info/dostavka/) · [Контакты](https://shop.velikan.info/kontakty/)

## Дизайн и изображения

Магазин продолжает серию сайтов «Великана» шрифтами Cormorant и Manrope. Собственное оформление сочетает бумажный фон, бордовые акценты и фотографии париков. Фирменный росчерк взят из [логотипа действующего магазина](https://cdn-ru.bitrix24.ru/b16185742/landing/a78/a78a531d820003dc967c873d28659039/lavka-3_2x.jpg). Лицензии шрифтов лежат в `assets/fonts/`.

Фотографии каждой модели находятся в `assets/products/`. В [catalog-data.json](catalog-data.json) для каждой сохранены адрес исходной карточки и ссылки на фотографии. Иллюстрации для социальных сетей собраны из этих снимков и кадра проекта. Файл `assets/img/project.webp` — кадр из [ролика «Доброго парика»](https://добрыйпарик.рф/wp-content/uploads/2023/12/var-2.mp4).

Иллюстрацию мастерской для первого экрана создал встроенный ImageGen. Файлы [atelier.webp](assets/img/atelier.webp) и [atelier-small.webp](assets/img/atelier-small.webp) используются только для оформления.

<details><summary>Запрос для иллюстрации мастерской</summary>

Use case: photorealistic-natural. Project asset: landscape editorial cover photograph, conceptual still life for a Russian charitable wig atelier storefront. A very beautiful chestnut softly waved chin-length bob wig arranged on a simple cream linen milliner's wig block, featureless, fixed to an elegant dark turned wooden stand. Three-quarter rear view so the graceful S-curves at the nape and silk hair texture catch the light. Wig and block are centered at x=62% and span most of the image; show the whole wig and the table surface. At bottom left, a vintage amber comb and small steel scissors laid diagonally on rumpled muted blush linen. Warm dusty apricot plaster, soft shadow from an off-screen window, a thin shaft of afternoon sunshine, warm amber and nearly-black brown, nuanced natural colors. Premium analog editorial still life photography shot with a 70mm lens, rich darker shadows, subtle film grain, soft highlights, a real quiet workshop moment. Carefully composed as a full-bleed fashion editorial cover with room at top and no text overlay in the image. Landscape 3:2. No lettering, no human faces, no watermarks, no logos, no picture borders, no collage.

</details>

## Локальный просмотр и обновление

Готовый HTML, CSS, JavaScript, изображения и шрифты включены в репозиторий. Для локального просмотра выполните `python -m http.server 8000` из корня и откройте `http://localhost:8000/`.

При изменении данных каталога обновите `catalog-data.json` и фотографии, затем выполните `python -B tools/build.py` с Python 3.12 или новее. Этот шаг обновит главную, каталоги, товарные страницы, информационные страницы и 404. Графические обложки для соцсетей размещаются в `assets/og/`. Хостингу потребуется только содержимое репозитория.

Публикация настроена из корня ветки `main`. Страницы предпросмотра помечены `noindex`, ссылки canonical ведут на соответствующие страницы магазина. Боевой домен к GitHub Pages не привязан.
