"""Informational pages composed from the public Lavka store."""

from html import escape


def section(title, intro, content):
    heading = escape(title)
    return f"""<section class="lv-info">
      <nav class="lvi-crumbs" aria-label="Хлебные крошки">
        <a href="../">Главная</a><span aria-hidden="true">/</span><span aria-current="page">{heading}</span>
      </nav>
      <header class="lvi-heading">
        <h1>{heading}</h1><p>{escape(intro)}</p>
      </header>
      {content}
    </section>"""


DELIVERY = """
    <div class="lvi-layout">
      <div class="lvi-entries">
        <section class="lvi-entry"><h2>Получение в СДЭК</h2>
          <p>Заказ отправляют в пункт выдачи СДЭК. Стоимость доставки рассчитывается при оформлении покупки.</p>
          <dl class="lvi-list">
            <div><dt>Москва и Санкт-Петербург</dt><dd>1–2 дня</dd></div>
            <div><dt>Другие регионы России</dt><dd>3–7 дней</dd></div>
          </dl>
          <p class="lvi-note">Сроки ориентировочные. Уточнить дату получения конкретного заказа можно у магазина.</p>
        </section>
        <section class="lvi-entry"><h2>Оплата картой</h2>
          <p>Магазин принимает банковские карты через ЮMoney. В этой витрине можно собрать заказ и отправить его магазину письмом, чтобы согласовать наличие, доставку и оплату.</p>
          <a class="lvi-link" href="../personalnyyrazdel/korzina/index.html">Перейти в корзину <span aria-hidden="true">→</span></a>
        </section>
      </div>
      <aside class="lvi-panel">
        <h2>Вопрос о заказе?</h2>
        <p>По вопросам доставки, оплаты и получения можно связаться с магазином напрямую.</p>
        <a class="lvi-phone" href="tel:+79260517861">+7 (926) 051-78-61</a>
        <a class="lvi-link" href="mailto:shop@velikan.info">shop@velikan.info <span aria-hidden="true">↗</span></a>
      </aside>
    </div>"""


CONTACTS = """
    <div class="lvi-layout lvi-contact">
      <section class="lvi-panel">
        <h2>Позвонить в лавку</h2>
        <p>Ежедневно с 10:00 до 19:00</p>
        <a class="lvi-phone" href="tel:+79219472363">+7 (921) 947-23-63</a>
      </section>
      <div class="lvi-entries">
        <section class="lvi-entry"><h2>Адрес магазина</h2>
          <address>Санкт-Петербург, Богатырский проспект,<br>дом 18, корпус 3, офис 327</address>
        </section>
        <section class="lvi-entry"><h2>По вопросам заказа</h2>
          <p>Напишите на почту магазина или позвоните по номеру, указанному для обращений о покупке.</p>
          <div class="lvi-actions">
            <a class="lvi-link" href="mailto:shop@velikan.info">shop@velikan.info <span aria-hidden="true">↗</span></a>
            <a class="lvi-link" href="tel:+79260517861">+7 (926) 051-78-61</a>
          </div>
          <a class="lvi-link lvi-secondary" href="https://shop.velikan.info/kontakty/">Написать через форму магазина <span aria-hidden="true">↗</span></a>
          <a class="lvi-link lvi-secondary" href="../dostavka/index.html">Условия доставки и оплаты <span aria-hidden="true">→</span></a>
        </section>
      </div>
    </div>"""


ABOUT = """
    <div class="lvi-layout lvi-about">
      <div class="lvi-entries">
        <section class="lvi-entry"><h2>Готовые модели и парики по меркам</h2>
          <p>Вместе с проектом «Добрый парик» лавка помогает подобрать парик людям, которые проходят химиотерапию. Можно выбрать готовую стрижку или оставить заявку на изготовление по своим меркам с подбором оттенка.</p>
          <div class="lvi-actions">
            <a class="lvi-link" href="../catalog/">Посмотреть модели <span aria-hidden="true">→</span></a>
            <a class="lvi-link" href="https://shop.velikan.info/personalnyyrazdel/zayavka_na_parik/">Заявка на парик <span aria-hidden="true">↗</span></a>
          </div>
        </section>
        <section class="lvi-entry"><h2>Как покупка помогает детям</h2>
          <p>Часть средств от каждой покупки лавка направляет проекту «Добрый парик». Проект бесплатно предоставляет парики детям и молодым людям, потерявшим волосы во время лечения.</p>
          <a class="lvi-link" href="https://velikan.info/">Об организации «Великан» <span aria-hidden="true">↗</span></a>
        </section>
      </div>
      <figure class="lvi-photo"><img src="assets/products/368-1.webp" alt="Парик с короткой стрижкой боб" width="600" height="750">
        <figcaption>Короткая стрижка «Боб» из каталога лавки</figcaption>
      </figure>
    </div>"""


def build_info(write_page):
    pages = [
        ("dostavka", "Доставка и оплата",
         "Доставка париков СДЭК, ориентировочные сроки, оплата картой и контакты для вопросов о покупке в «Лавке Великана».",
         "Магазин отправляет заказы в пункты выдачи по России.", DELIVERY),
        ("kontakty", "Контакты",
         "Адрес «Лавки Великана» в Санкт-Петербурге, телефон, часы работы и почта для вопросов о заказах.",
         "Свяжитесь с магазином, если нужна помощь с выбором модели или уже оформленным заказом.", CONTACTS),
        ("onas", "О магазине",
         "«Лавка Великана» и благотворительный проект «Добрый парик». Как выбрать парик и как покупка поддерживает детей, которые проходят лечение.",
         "«Лавка Великана» — магазин благотворительной организации «Великан». Здесь предлагают медицинские парики по льготным ценам.", ABOUT),
    ]
    for slug, title, description, intro, content in pages:
        write_page(slug, title, description, section(title, intro, content))
