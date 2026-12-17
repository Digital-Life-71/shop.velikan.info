(() => {
  'use strict';
  const root = document.querySelector('.lavka');
  const data = document.getElementById('lv-cart-data');
  if (!root || !data) return;

  const products = new Map(JSON.parse(data.textContent).map(item => [item.productId, item]));
  const base = new URL(root.dataset.siteRoot, location.href);
  const key = 'lavka-velikana.github.cart.v1';
  const maxQuantity = 99;
  const formatMoney = new Intl.NumberFormat('ru-RU', {maximumFractionDigits: 0});
  const money = amount => formatMoney.format(amount) + ' ₽';
  const rows = root.querySelector('[data-cart-rows]');
  const empty = root.querySelector('[data-cart-empty]');
  const full = root.querySelector('[data-cart-full]');
  const live = root.querySelector('[data-cart-live]');
  const notice = root.querySelector('[data-cart-notice]');
  const basket = root.querySelector('[data-cart-link]');
  const counter = basket.querySelector('[data-cart-count]');
  const copyStatus = root.querySelector('[data-cart-copy-status]');
  const template = document.getElementById('lv-cart-row');
  let noticeTimer;
  let orderText = '';

  function storageFor(type) {
    try {
      const area = window[type];
      const probe = key + '.probe';
      area.setItem(probe, '1');
      area.removeItem(probe);
      return area;
    } catch {
      return null;
    }
  }

  const preferredStorage = storageFor('localStorage');
  const storage = preferredStorage || storageFor('sessionStorage');
  if (!storage) {
    if (empty) empty.querySelector('p').textContent = 'Для корзины нужно разрешить браузеру сохранять данные этого сайта.';
    return;
  }
  if (empty && !preferredStorage) {
    const hint = document.createElement('p');
    hint.className = 'lv-cart-storage-note';
    hint.textContent = 'Браузер сохраняет эту корзину до закрытия вкладки.';
    empty.before(hint);
  }

  function read() {
    const quantities = Object.create(null);
    try {
      const parsed = JSON.parse(storage.getItem(key) || '{}');
      for (const [id, quantity] of Object.entries(parsed)) {
        if (products.has(id) && Number.isInteger(quantity) && quantity > 0) {
          quantities[id] = Math.min(quantity, maxQuantity);
        }
      }
    } catch { /* Empty or obsolete browser data starts a fresh basket. */ }
    return quantities;
  }

  function announce(text) {
    live.textContent = text;
  }

  function closeNotice() {
    clearTimeout(noticeTimer);
    notice.hidden = true;
  }

  function showNotice(text) {
    clearTimeout(noticeTimer);
    notice.querySelector('[data-cart-feedback]').textContent = text;
    notice.hidden = false;
    noticeTimer = setTimeout(() => {
      if (!notice.contains(document.activeElement)) closeNotice();
    }, 6000);
  }

  function createRow(item) {
    const row = template.content.firstElementChild.cloneNode(true);
    row.dataset.cartId = item.productId;
    const productUrl = new URL('catalog/item/' + item.id + '/index.html', base);
    row.querySelectorAll('[data-row-link]').forEach(link => link.href = productUrl.href);
    const img = row.querySelector('[data-row-image]');
    img.src = new URL(item.image, base).href;
    img.alt = item.title;
    row.querySelector('[data-row-name]').textContent = item.name;
    row.querySelector('[data-row-meta]').textContent = item.length + ' длина · Арт. ' + item.productId;
    row.querySelector('[data-row-price]').textContent = money(item.price);
    const input = row.querySelector('[data-row-qty]');
    input.setAttribute('aria-label', 'Количество: ' + item.title + ', арт. ' + item.productId);
    for (const [action, label] of [['inc','Увеличить количество'],['dec','Уменьшить количество'],['remove','Удалить']]) {
      row.querySelector('[data-row-' + action + ']').setAttribute('aria-label', label + ' — ' + item.title + ', арт. ' + item.productId);
    }
    return row;
  }

  function refresh(quantities = read()) {
    const entries = Object.entries(quantities);
    const units = entries.reduce((sum, [,quantity]) => sum + quantity, 0);
    counter.textContent = units;
    counter.hidden = !units;
    basket.setAttribute('aria-label', units ? 'Корзина, товаров: ' + units : 'Корзина');
    if (!rows) return;

    empty.hidden = Boolean(units);
    full.hidden = !units;
    const current = new Map([...rows.children].map(row => [row.dataset.cartId, row]));
    const textLines = ['Здравствуйте! Хочу заказать в «Лавке Великана»:', ''];
    let total = 0;
    for (const [id, quantity] of entries) {
      const item = products.get(id);
      const row = current.get(id) || createRow(item);
      current.delete(id);
      if (!row.parentNode) rows.append(row);
      const cost = quantity * item.price;
      total += cost;
      const input = row.querySelector('[data-row-qty]');
      if (input.value !== String(quantity)) input.value = quantity;
      row.querySelector('[data-row-amount]').textContent = money(cost);
      row.querySelector('[data-row-dec]').disabled = quantity <= 1;
      row.querySelector('[data-row-inc]').disabled = quantity >= maxQuantity;
      textLines.push(item.title + ' (арт. ' + id + ') — ' + quantity + ' × ' + money(item.price) + ' = ' + money(cost));
    }
    for (const stale of current.values()) stale.remove();
    root.querySelector('[data-cart-units]').textContent = String(units);
    root.querySelector('[data-cart-total]').textContent = money(total);
    textLines.push('', 'Сумма за товары: ' + money(total) + '.', 'Прошу подтвердить наличие и стоимость доставки.');
    orderText = units ? textLines.join('\n') : '';
    const checkout = root.querySelector('[data-cart-checkout]');
    if (units) checkout.href = 'mailto:shop@velikan.info?subject=' + encodeURIComponent('Заказ в «Лавке Великана»') + '&body=' + encodeURIComponent(orderText);
    else checkout.removeAttribute('href');
    copyStatus.textContent = '';
    root.querySelector('.lv-order-manual')?.remove();
  }

  function change(id, action, requested, trigger) {
    if (!products.has(id)) return;
    const apply = () => {
      const quantities = read();
      const previous = quantities[id] || 0;
      let next = requested;
      if (action === 'inc') next = previous + 1;
      if (action === 'dec') next = previous - 1;
      if (action === 'remove') next = 0;
      if (action !== 'remove') next = Math.max(1, Math.min(maxQuantity, next));
      if (!Number.isInteger(next)) return refresh(quantities);
      if (next) quantities[id] = next;
      else delete quantities[id];
      try {
        if (Object.keys(quantities).length) storage.setItem(key, JSON.stringify(quantities));
        else storage.removeItem(key);
      } catch {
        const msg = 'Браузеру не удалось сохранить корзину.';
        showNotice(msg);
        announce(msg);
        return refresh();
      }
      refresh(quantities);
      const item = products.get(id);
      if (trigger?.hasAttribute('data-add-to-cart')) {
        const feedback = previous === maxQuantity ? 'Для модели уже выбрано 99 шт.' : '«' + item.name + '» в корзине · ' + next + ' шт.';
        const dialog = trigger.closest('dialog');
        if (dialog) {
          const link = dialog.querySelector('[data-cart-dialog-link]');
          link.href = basket.href;
          link.hidden = false;
          dialog.querySelector('[data-cart-dialog-status]').textContent = feedback;
        } else {
          announce(feedback);
          showNotice(feedback);
        }
      } else {
        announce(next ? item.name + ', количество: ' + next : item.name + ' — модель удалена.');
        if (!next) (rows?.querySelector('[data-row-qty]') || empty?.querySelector('a'))?.focus({preventScroll:true});
      }
    };
    // Reread under the lock so that two open tabs can both add an item.
    if (navigator.locks?.request) navigator.locks.request(key, apply);
    else apply();
  }

  root.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    if (button.hasAttribute('data-dismiss-notice')) { closeNotice(); return; }
    if (button.hasAttribute('data-add-to-cart')) { change(button.dataset.addToCart,'inc',0,button); return; }
    const row = button.closest('[data-cart-id]');
    if (!row) return;
    for (const action of ['inc','dec','remove']) {
      if (button.hasAttribute('data-row-' + action)) change(row.dataset.cartId,action,0,button);
    }
  });
  rows?.addEventListener('change', event => {
    const input = event.target.closest('[data-row-qty]');
    if (!input) return;
    const value = input.valueAsNumber;
    if (!Number.isInteger(value)) { refresh(); return; }
    change(input.closest('[data-cart-id]').dataset.cartId,'set',value,input);
  });
  root.querySelector('[data-cart-copy]')?.addEventListener('click', async () => {
    if (!orderText) return;
    try {
      await navigator.clipboard.writeText(orderText);
      copyStatus.textContent = 'Заказ скопирован.';
    } catch {
      let field = root.querySelector('.lv-order-manual');
      if (!field) {
        field = document.createElement('textarea');
        field.className = 'lv-order-manual';
        field.readOnly = true;
        field.setAttribute('aria-label','Текст заказа для копирования');
        copyStatus.after(field);
      }
      field.value = orderText;
      field.focus();
      field.select();
      copyStatus.textContent = 'Скопируйте выделенный текст заказа.';
    }
  });
  window.addEventListener('storage', event => {
    if (event.storageArea === storage && (event.key === key || !event.key)) refresh();
  });
  window.addEventListener('pageshow', () => refresh());
  refresh();
  root.classList.add('lv-cart-ready');
})();
