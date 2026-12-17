(() => {
  'use strict';
  const root = document.querySelector('.lavka');
  if (!root) return;

  const menu = root.querySelector('.lv-mobile');
  if (menu) {
    root.addEventListener('click', event => {
      if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false;
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menu.open) {
        menu.open = false;
        menu.querySelector('summary').focus();
      }
    });
  }

  const catalogue = root.querySelector('.lv-collection');
  if (!catalogue) return;
  const normalize = s => s.toLocaleLowerCase('ru').replace(/ё/g, 'е').trim();
  const models = [...catalogue.querySelectorAll('.lv-model')].map(card => ({
    card,
    text: normalize(card.querySelector('.lv-card-link').getAttribute('aria-label') + ' ' +
      card.querySelector('.lv-card-name').textContent)
  }));
  const controls = catalogue.querySelector('.lv-controls');
  const buttons = [...controls.querySelectorAll('[data-filter]')];
  const search = controls.querySelector('input');
  const more = catalogue.querySelector('.lv-more');
  const empty = catalogue.querySelector('.lv-empty');
  const message = catalogue.querySelector('[data-results]');
  const step = Number(catalogue.dataset.pageSize);
  let length = 'all';
  let limit = step;

  function refresh() {
    const words = normalize(search.value).split(/\s+/).filter(Boolean);
    let matched = 0;
    for (const {card, text} of models) {
      const matches = (length === 'all' || card.dataset.length === length) && words.every(word => text.includes(word));
      card.hidden = !matches || matched >= limit;
      if (matches) matched++;
    }
    empty.hidden = matched > 0;
    more.hidden = matched <= limit;
    message.textContent = 'Найдено моделей: ' + matched + '. Показано: ' + Math.min(matched, limit) + '.';
  }

  buttons.forEach(button => button.addEventListener('click', () => {
    length = button.dataset.filter;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    limit = step;
    refresh();
  }));
  search.addEventListener('input', () => { limit = step; refresh(); });
  more.addEventListener('click', () => {
    const previouslyHidden = models.filter(({card}) => card.hidden);
    limit += step;
    refresh();
    const firstNewCard = previouslyHidden.find(({card}) => !card.hidden);
    firstNewCard?.card.querySelector('.lv-card-link').focus({preventScroll: true});
  });
  controls.hidden = false;
  refresh();
  window.LavkaGallery?.init(root);
})();
