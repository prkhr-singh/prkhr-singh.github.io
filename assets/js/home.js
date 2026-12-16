/* Home page (Dec 2026): marks the tab and sub-tab in view, runs the
   previous/next buttons on each row of cards, and opens the phone menu.
   The page works without it: tabs are plain links to sections. */
(function () {
  var body = document.body;
  if (!body.classList.contains('home-tabs')) return;

  var panes = [].slice.call(document.querySelectorAll('.h-pane'));
  var tabs = [].slice.call(document.querySelectorAll('.h-tab'));
  var subs = [].slice.call(document.querySelectorAll('.h-sub'));
  var label = document.querySelector('[data-h-label]');

  /* The section in view sets the colour wash, the open tab and the phone label. */
  function show(pane) {
    var sec = pane.getAttribute('data-sec');
    var id = '#' + pane.id;
    body.setAttribute('data-sec', sec);
    tabs.forEach(function (t) {
      var isContactTab = t.getAttribute('href') === '#contact';
      var on = pane.id === 'contact' ? isContactTab : (!isContactTab && t.getAttribute('data-sec') === sec);
      t.classList.toggle('on', on);
      if (on) t.setAttribute('aria-current', 'true'); else t.removeAttribute('aria-current');
    });
    subs.forEach(function (s) {
      var on = s.getAttribute('href') === id;
      s.classList.toggle('on', on);
      if (on) s.setAttribute('aria-current', 'true'); else s.removeAttribute('aria-current');
    });
    if (label) label.textContent = pane.getAttribute('data-label') || '';
  }
  if (panes.length) {
    show(panes[0]);
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) show(e.target); });
      }, { rootMargin: '-45% 0px -50% 0px' });
      panes.forEach(function (p) { io.observe(p); });
    }
  }

  /* Previous/next buttons: shown only when a row has more cards than fit. */
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  [].slice.call(document.querySelectorAll('.h-rail-wrap')).forEach(function (wrap) {
    var rail = wrap.querySelector('.h-rail');
    var ctl = wrap.querySelector('.h-rail-ctl');
    if (!rail || !ctl) return;
    var prev = ctl.querySelector('[data-dir="-1"]');
    var next = ctl.querySelector('[data-dir="1"]');
    function update() {
      var max = rail.scrollWidth - rail.clientWidth;
      ctl.hidden = max < 4;
      prev.disabled = rail.scrollLeft < 4;
      next.disabled = rail.scrollLeft > max - 4;
    }
    [prev, next].forEach(function (b) {
      b.addEventListener('click', function () {
        var dir = Number(b.getAttribute('data-dir'));
        rail.scrollBy({ left: dir * rail.clientWidth * 0.8, behavior: reduce ? 'auto' : 'smooth' });
      });
    });
    rail.addEventListener('scroll', update, { passive: true });
    if ('ResizeObserver' in window) new ResizeObserver(update).observe(rail);
    else window.addEventListener('resize', update);
    update();
  });

  /* Phone menu. */
  var btn = document.querySelector('.h-menu-btn');
  var side = document.getElementById('h-side');
  var close = document.querySelector('.h-close');
  function setMenu(open) {
    body.classList.toggle('menu-open', open);
    if (btn) btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open && close) close.focus();
    else if (!open && btn && side && side.contains(document.activeElement)) btn.focus();
  }
  if (btn) btn.addEventListener('click', function () { setMenu(!body.classList.contains('menu-open')); });
  if (close) close.addEventListener('click', function () { setMenu(false); });
  if (side) side.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.h-tab, .h-sub, .h-name')) body.classList.remove('menu-open'), btn && btn.setAttribute('aria-expanded', 'false');
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && body.classList.contains('menu-open')) setMenu(false);
  });
})();
