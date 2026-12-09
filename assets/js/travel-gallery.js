/* Travel photo gallery: theme chips and a lightbox. Markup in _includes/travel-gallery.html. */
(function () {
  var gallery = document.querySelector('[data-gallery]');
  if (!gallery) return;
  var items = Array.prototype.slice.call(gallery.querySelectorAll('.gallery-item'));
  var chips = document.querySelectorAll('[data-gallery-filters] .chip');
  var count = document.getElementById('gallery-count');

  function visible() { return items.filter(function (li) { return !li.hidden; }); }

  function apply(key) {
    var shown = 0;
    items.forEach(function (li) {
      var on = key === 'all' || (key === 'highlights' ? li.hasAttribute('data-highlight') : li.dataset.cat === key);
      li.hidden = !on;
      if (on) shown++;
    });
    chips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.filter === key ? 'true' : 'false'); });
    if (count) count.textContent = shown + (shown === 1 ? ' photo' : ' photos');
  }
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () { apply(chip.dataset.filter); });
  });
  apply('highlights');

  /* Lightbox: opens the 1600px version; arrows and swipes move through the photos currently shown. */
  var box = document.getElementById('lightbox');
  if (!box || typeof box.showModal !== 'function') return;
  var img = box.querySelector('img');
  var title = box.querySelector('figcaption strong');
  var meta = box.querySelector('.lightbox-meta');
  var pos = box.querySelector('.lightbox-pos');
  var list = [], index = 0;

  function show(i) {
    index = (i + list.length) % list.length;
    var a = list[index].querySelector('.gallery-link');
    img.src = a.getAttribute('href');
    img.alt = list[index].querySelector('img').alt;
    title.textContent = a.dataset.title;
    meta.textContent = a.dataset.meta;
    pos.textContent = (index + 1) + ' / ' + list.length;
    var next = list[(index + 1) % list.length].querySelector('.gallery-link');
    new Image().src = next.getAttribute('href');
  }
  gallery.addEventListener('click', function (e) {
    var a = e.target.closest('.gallery-link');
    if (!a) return;
    e.preventDefault();
    list = visible();
    show(list.indexOf(a.closest('.gallery-item')));
    box.showModal();
  });
  box.querySelector('.lightbox-prev').addEventListener('click', function () { show(index - 1); });
  box.querySelector('.lightbox-next').addEventListener('click', function () { show(index + 1); });
  box.querySelector('.lightbox-close').addEventListener('click', function () { box.close(); });
  box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
  box.addEventListener('close', function () { img.removeAttribute('src'); });
  box.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') show(index + 1);
    if (e.key === 'ArrowLeft') show(index - 1);
  });
  var startX = null;
  box.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    if (startX === null) return;
    var dx = e.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 45) show(index + (dx < 0 ? 1 : -1));
    startX = null;
  });
})();
