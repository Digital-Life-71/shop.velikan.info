(() => {
  'use strict';
  const initialized = new WeakSet();

  function init(root) {
    if (!root || initialized.has(root)) return;
    const dialog = root.querySelector('.lv-card-dialog');
    if (!dialog || typeof dialog.showModal !== 'function') return;
    const image = dialog.querySelector('.lv-card-large');
    const count = dialog.querySelector('.lv-card-count');
    const shopLink = dialog.querySelector('.lv-card-shop');
    const cartButton = dialog.querySelector('.lv-card-add');
    const name = dialog.querySelector('.lv-card-heading');
    let slides = [];
    let current = 0;
    let opener = null;
    let touchStart = null;

    function showSlide(next) {
      current = (next + slides.length) % slides.length;
      image.src = slides[current];
      image.alt = name.textContent + ', фото ' + (current + 1);
      count.textContent = (current + 1) + ' / ' + slides.length;
    }

    function open(card, button) {
      slides = Array.from(card.querySelectorAll('.lv-card-photos a'), a => a.href);
      if (!slides.length) return;
      const link = card.querySelector('.lv-card-link');
      const cardButton = card.querySelector('.lv-card-add');
      dialog.querySelector('[data-cart-dialog-status]').textContent = '';
      dialog.querySelector('[data-cart-dialog-link]').hidden = true;
      cartButton.dataset.addToCart = cardButton.dataset.addToCart;
      cartButton.setAttribute('aria-label', cardButton.getAttribute('aria-label'));
      const price = card.querySelector('.model-price')?.textContent.trim() || '';
      const dialogPrice = dialog.querySelector('.lv-card-dialog-price');
      dialogPrice.textContent = price;
      dialogPrice.hidden = !price;
      name.textContent = link.textContent.trim();
      dialog.querySelector('.lv-card-length').textContent = card.querySelector('.lv-card-meta').textContent;
      const rows = card.querySelector('.lv-card-specs').children;
      dialog.querySelector('.lv-card-characteristics').replaceChildren(...Array.from(rows, r => r.cloneNode(true)));
      dialog.querySelector('.lv-card-pager').hidden = slides.length < 2;
      shopLink.href = link.href;
      showSlide(0);
      opener = button;
      dialog.showModal();
      dialog.scrollTop = 0;
    }

    const cards = root.querySelectorAll('.lv-model');
    for (const card of cards) {
      const button = card.querySelector('.lv-card-view');
      if (!button) continue;
      button.addEventListener('click', () => open(card, button));
      button.hidden = false;
    }
    dialog.querySelector('.lv-card-close').addEventListener('click', () => dialog.close());
    dialog.querySelector('[data-gallery-prev]').addEventListener('click', () => showSlide(current - 1));
    dialog.querySelector('[data-gallery-next]').addEventListener('click', () => showSlide(current + 1));
    dialog.addEventListener('keydown', event => {
      if (!['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
      event.preventDefault();
      showSlide(current + (event.key === 'ArrowRight' ? 1 : -1));
    });
    dialog.addEventListener('click', event => {
      if (event.target === dialog) dialog.close();
    });
    dialog.addEventListener('close', () => {
      touchStart = null;
      opener?.focus({preventScroll: true});
    });
    image.addEventListener('touchstart', event => {
      touchStart = event.touches.length === 1 ? event.touches[0] : null;
    }, {passive: true});
    image.addEventListener('touchend', event => {
      if (!touchStart) return;
      const touch = event.changedTouches[0];
      const dx = touch.clientX - touchStart.clientX;
      const dy = touch.clientY - touchStart.clientY;
      touchStart = null;
      if (Math.abs(dx) > 44 && Math.abs(dx) > Math.abs(dy) * 1.4) {
        showSlide(current + (dx < 0 ? 1 : -1));
      }
    }, {passive: true});
    image.addEventListener('touchcancel', () => { touchStart = null; }, {passive: true});
    initialized.add(root);
  }

  window.LavkaGallery = {init};
})();
