"""Render the GitHub Pages cart, including its empty state and item template."""


def cart_body():
    return """
    <section class="lv-cart lv-wrap" aria-labelledby="lv-cart-title">
      <a class="lv-cart-back" href="../../catalog/index.html"><span aria-hidden="true">←</span> В каталог</a>
      <h1 id="lv-cart-title">Корзина</h1>

      <div class="lv-cart-empty" data-cart-empty>
        <svg class="lv-cart-empty-icon" viewBox="0 0 48 48" fill="none" stroke="currentColor"
             stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M11 16h26l2 25H9z"/><path d="M18 20V13a6 6 0 0 1 12 0v7"/>
        </svg>
        <h2>Пока пусто</h2>
        <p>Добавьте модель из каталога. Здесь можно изменить количество и подготовить письмо с заказом.</p>
        <a class="lv-button" href="../../catalog/index.html">Выбрать модель <span aria-hidden="true">→</span></a>
        <noscript><p>Чтобы добавить товары в корзину, включите JavaScript в браузере.</p></noscript>
      </div>

      <div class="lv-cart-full" data-cart-full hidden>
        <ul class="lv-cart-lines" data-cart-rows aria-label="Товары в корзине"></ul>
        <aside class="lv-cart-summary" aria-labelledby="lv-cart-summary-title">
          <h2 id="lv-cart-summary-title">Ваш заказ</h2>
          <dl>
            <div><dt>Количество товаров</dt><dd data-cart-units>0</dd></div>
            <div class="lv-cart-sum"><dt>Итого за товары</dt><dd data-cart-total>0 ₽</dd></div>
          </dl>
          <p>Стоимость доставки уточнит магазин.</p>
          <a class="lv-button lv-cart-checkout" data-cart-checkout href="mailto:shop@velikan.info">Открыть письмо с заказом</a>
          <p class="lv-cart-help">Откроется готовое письмо на shop@velikan.info. Проверьте его и отправьте из своей почты.</p>
          <button class="lv-cart-copy" type="button" data-cart-copy>Скопировать заказ</button>
          <p class="lv-cart-feedback" data-cart-copy-status role="status" aria-live="polite"></p>
        </aside>
      </div>

      <template id="lv-cart-row">
        <li class="lv-line">
          <a class="lv-line-image" data-row-link href="../../catalog/index.html" tabindex="-1" aria-hidden="true">
            <img data-row-image width="112" height="140" alt="">
          </a>
          <div class="lv-line-info">
            <a class="lv-line-name" data-row-link href="../../catalog/index.html"><span data-row-name></span></a>
            <p class="lv-line-meta" data-row-meta></p>
            <p class="lv-line-price"><span data-row-price></span> за шт.</p>
          </div>
          <div class="lv-line-controls" role="group" aria-label="Количество товара">
            <button type="button" data-row-dec aria-label="Уменьшить количество">−</button>
            <input type="number" min="1" max="99" step="1" inputmode="numeric" value="1" data-row-qty aria-label="Количество штук">
            <button type="button" data-row-inc aria-label="Увеличить количество">+</button>
          </div>
          <div class="lv-line-final">
            <strong class="lv-line-amount" data-row-amount></strong>
            <button class="lv-line-remove" type="button" data-row-remove>Удалить</button>
          </div>
        </li>
      </template>
    </section>"""
