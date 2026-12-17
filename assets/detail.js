(() => {
  const gallery = document.querySelector('.lavka .lv-detail-gallery');
  if (!gallery) return;

  const thumbs = Array.from(gallery.querySelectorAll('[data-thumb]'));
  if (thumbs.length < 2) return;

  const mainImage = gallery.querySelector('.lv-detail-image');
  const fullSizeLink = gallery.querySelector('.lv-detail-open');
  const indicator = gallery.querySelector('.lv-detail-index');
  const paging = gallery.querySelector('.lv-detail-paging');
  const title = mainImage.alt.replace(/, фото 1$/, '');
  let selectedIndex = 0;

  function showPhoto(index) {
    selectedIndex = (index + thumbs.length) % thumbs.length;
    const photo = thumbs[selectedIndex];
    fullSizeLink.href = photo.href;
    mainImage.src = photo.href;
    mainImage.alt = title + ', фото ' + (selectedIndex + 1);
    indicator.textContent = (selectedIndex + 1) + ' / ' + thumbs.length;
    for (const thumb of thumbs) thumb.removeAttribute('aria-current');
    photo.setAttribute('aria-current', 'true');
  }

  thumbs.forEach((thumb, index) => {
    thumb.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      showPhoto(index);
    });
  });
  paging.hidden = false;
  for (const button of paging.querySelectorAll('button')) {
    button.addEventListener('click', () => showPhoto(selectedIndex + Number(button.dataset.step)));
  }
  gallery.addEventListener('keydown', event => {
    if (!['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    showPhoto(selectedIndex + (event.key === 'ArrowLeft' ? -1 : 1));
    if (event.target.closest('[data-thumb]')) thumbs[selectedIndex].focus();
  });
})();
