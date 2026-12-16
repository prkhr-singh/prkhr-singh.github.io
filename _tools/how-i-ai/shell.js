(function () {
  var root = document.documentElement;
  var themeBtn = document.getElementById('toc-theme');
  function syncThemeBtn() {
    if (!themeBtn) return;
    var dark = root.getAttribute('data-theme') === 'dark';
    themeBtn.textContent = dark ? 'Light' : 'Dark';
    themeBtn.setAttribute('aria-label', 'Switch to ' + (dark ? 'light' : 'dark') + ' theme');
  }
  if (themeBtn) {
    syncThemeBtn();
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
      syncThemeBtn();
    });
  }

  var B = document.body;
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var links = {};
  Array.prototype.forEach.call(document.querySelectorAll('.toc-items a'), function (a) { links[a.getAttribute('href').slice(1)] = a; });
  var depth = 'all', cur = 0;

  function allowed(s) {
    var d = s.getAttribute('data-depth');
    if (depth === 'all') return true;
    if (depth === 'core') return d !== 'appendix';
    return d === 'summary';
  }
  function visible() { return slides.filter(allowed); }
  function mark(id) {
    Object.keys(links).forEach(function (k) { links[k].classList.toggle('active', k === id); });
    var a = links[id];
    // Scroll only the contents list: scrollIntoView would also scroll the page (the list is off-screen on phones).
    var list = a && a.closest('.toc-list');
    if (list && B.classList.contains('present-mode')) {
      var top = a.offsetTop - list.offsetTop, bot = top + a.offsetHeight;
      if (top < list.scrollTop) list.scrollTop = top;
      else if (bot > list.scrollTop + list.clientHeight) list.scrollTop = bot - list.clientHeight;
    }
  }
  var mpg = document.querySelector('.mnav .mpg');
  function counter() {
    var v = visible(), i = v.indexOf(slides[cur]);
    var t = (i < 0 ? 1 : i + 1) + ' / ' + v.length;
    document.getElementById('pg').textContent = t;
    if (mpg) mpg.textContent = t;
    var mn = document.getElementById('mnav');
    if (mn) {
      mn.querySelector('.mprev').disabled = i <= 0;
      mn.querySelector('.mnext').disabled = i >= v.length - 1;
    }
  }
  function show(i) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach(function (s, j) { s.classList.toggle('cur', j === cur); });
    mark(slides[cur].id);
    counter();
    if (history.replaceState) history.replaceState(null, '', '#' + slides[cur].id);
    if (B.classList.contains('present-mode')) toTop();
    else slides[cur].scrollIntoView({ block: 'start' });
  }
  function neighbour(dir) {
    var v = visible(), i = v.indexOf(slides[cur]);
    return i < 0 ? null : v[i + dir] || null;
  }
  // Jump, don't glide: the page sets smooth scrolling, which would scroll the new slide up after it lands.
  function toTop() {
    var h = document.documentElement, was = h.style.scrollBehavior;
    h.style.scrollBehavior = 'auto';
    try { window.scrollTo({ top: 0, left: 0, behavior: 'instant' }); } catch (e) { window.scrollTo(0, 0); }
    h.style.scrollBehavior = was;
  }
  function step(dir) {
    var v = visible(), i = v.indexOf(slides[cur]);
    if (i < 0) { show(slides.indexOf(v[0])); return; }
    var n = neighbour(dir);
    if (!n) return;
    if (swipeable()) { slideTo(n, dir, 0, 0); return; }
    show(slides.indexOf(n));
  }

  /* ---- Phone page turns: the slide follows the finger and the next one slides in beside it ---- */
  var deck = document.querySelector('.deck');
  var phone = window.matchMedia('(max-width: 860px)');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');
  var GAP = 16, busy = false;
  function swipeable() { return phone.matches && B.classList.contains('present-mode'); }
  function place(n, dir) {
    // Put the incoming slide beside the current one, its top where it will sit once it is current.
    // show() scrolls to the top, so that spot is the deck's top padding, measured from the top of the screen now.
    var c = slides[cur];
    n.classList.add('peek');
    n.style.top = (window.scrollY + (parseFloat(getComputedStyle(deck).paddingTop) || 0)) + 'px';
    n.style.left = c.offsetLeft + 'px';
    n.style.width = c.offsetWidth + 'px';
  }
  function move(c, n, dx, dir, ms) {
    var w = c.offsetWidth + GAP;
    var t = ms ? 'transform ' + ms + 'ms cubic-bezier(.22,.8,.24,1)' : 'none';
    c.style.transition = t; c.style.transform = 'translate3d(' + dx + 'px,0,0)';
    if (n) { n.style.transition = t; n.style.transform = 'translate3d(' + (dx + dir * w) + 'px,0,0)'; }
  }
  function clean(el) {
    if (!el) return;
    el.classList.remove('peek');
    el.style.transition = el.style.transform = el.style.top = el.style.left = el.style.width = '';
  }
  function after(el, ms, fn) {
    var done = false;
    function go() { if (done) return; done = true; el.removeEventListener('transitionend', go); fn(); }
    el.addEventListener('transitionend', go);
    setTimeout(go, ms + 80);
  }
  // Animate from the current drag offset dx to the neighbour n (dir 1 = next, -1 = previous).
  function slideTo(n, dir, dx, speed) {
    var c = slides[cur];
    if (busy || still.matches) { show(slides.indexOf(n)); return; }
    busy = true;
    if (!n.classList.contains('peek')) { place(n, dir); move(c, n, dx, dir, 0); n.offsetWidth; }
    var w = c.offsetWidth + GAP, left = w - Math.abs(dx);
    var ms = Math.round(Math.max(180, Math.min(380, speed > 0.3 ? left / speed : 300 * left / w + 80)));
    move(c, n, -dir * w, dir, ms);
    after(n, ms, function () {
      clean(c); clean(n);
      busy = false;
      show(slides.indexOf(n));
    });
  }
  function snapBack(n, dir, dx) {
    var c = slides[cur], ms = 240;
    busy = true;
    move(c, n, 0, dir, ms);
    after(c, ms, function () { clean(c); clean(n); busy = false; });
  }

  if (deck && ('ontouchstart' in window || navigator.maxTouchPoints > 0)) {
    var g = null;
    function scrollsSideways(el) {
      for (; el && el !== deck; el = el.parentElement) {
        if (el.scrollWidth > el.clientWidth + 1) {
          var ox = getComputedStyle(el).overflowX;
          if (ox === 'auto' || ox === 'scroll') return true;
        }
      }
      return false;
    }
    deck.addEventListener('touchstart', function (e) {
      if (!swipeable() || busy || e.touches.length !== 1 || scrollsSideways(e.target)) { g = null; return; }
      var t = e.touches[0];
      g = { x: t.clientX, y: t.clientY, dx: 0, axis: null, n: null, dir: 0, pts: [[t.clientX, Date.now()]] };
    }, { passive: true });
    deck.addEventListener('touchmove', function (e) {
      if (!g) return;
      if (e.touches.length !== 1) { cancel(); return; }
      var t = e.touches[0], dx = t.clientX - g.x, dy = t.clientY - g.y;
      if (!g.axis) {
        if (Math.abs(dx) < 8 && Math.abs(dy) < 8) return;
        g.axis = Math.abs(dx) > Math.abs(dy) * 1.2 ? 'x' : 'y';
        if (g.axis === 'y') { g = null; return; }
        g.x = t.clientX; dx = 0;   // start from here so the slide doesn't jump by the lock distance
      }
      e.preventDefault();
      var dir = dx < 0 ? 1 : -1;
      if (dir !== g.dir) {
        if (g.n) clean(g.n);
        g.dir = dir; g.n = neighbour(dir);
        if (g.n) place(g.n, dir);
      }
      // Rubber-band at the first and last slide.
      g.dx = g.n ? dx : dx / 3;
      move(slides[cur], g.n, g.dx, dir, 0);
      g.pts.push([t.clientX, Date.now()]);
      if (g.pts.length > 5) g.pts.shift();
    }, { passive: false });
    function cancel() {
      if (g && g.axis === 'x') snapBack(g.n, g.dir, g.dx);
      g = null;
    }
    function end() {
      if (!g) return;
      if (g.axis !== 'x') { g = null; return; }
      var p = g.pts, a = p[0], b = p[p.length - 1], dt = Math.max(1, b[1] - a[1]);
      var v = (b[0] - a[0]) / dt;                         // px per ms, + = rightwards
      var w = slides[cur].offsetWidth;
      var fast = Math.abs(v) > 0.35, towards = (v < 0 ? 1 : -1) === g.dir;
      var far = Math.abs(g.dx) > w * 0.28;
      // A quick flick turns the page; a slow drag turns it past ~a quarter; flicking back cancels.
      if (g.n && (fast ? towards : far)) slideTo(g.n, g.dir, g.dx, Math.abs(v));
      else snapBack(g.n, g.dir, g.dx);
      g = null;
    }
    deck.addEventListener('touchend', end);
    deck.addEventListener('touchcancel', cancel);
  }
  function seg(groupId, attr, fn) {
    var g = document.getElementById(groupId);
    g.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      Array.prototype.forEach.call(g.querySelectorAll('button'), function (x) { x.classList.toggle('on', x === b); });
      fn(b.getAttribute(attr));
    });
  }
  seg('view', 'data-view', function (v) {
    B.classList.toggle('present-mode', v === 'slide');
    show(cur);
  });
  seg('depth', 'data-d', function (d) {
    depth = d;
    B.classList.remove('depth-all', 'depth-core', 'depth-summary');
    B.classList.add('depth-' + d);
    if (!allowed(slides[cur])) show(slides.indexOf(visible()[0])); else counter();
  });
  document.getElementById('prev').addEventListener('click', function () { step(-1); });
  document.getElementById('next').addEventListener('click', function () { step(1); });
  var mn = document.getElementById('mnav');
  if (mn) {
    mn.querySelector('.mprev').addEventListener('click', function () { step(-1); });
    mn.querySelector('.mnext').addEventListener('click', function () { step(1); });
  }
  function toggleToc() {
    if (window.matchMedia('(max-width: 860px)').matches) B.classList.toggle('toc-open-mob');
    else B.classList.toggle('toc-closed');
  }
  document.getElementById('toc-toggle').addEventListener('click', toggleToc);

  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (!a) return;
    var i = slides.indexOf(document.getElementById(a.getAttribute('href').slice(1)));
    if (i < 0) return;
    e.preventDefault();
    if (!allowed(slides[i])) { document.querySelector('#depth button[data-d="all"]').click(); }
    B.classList.remove('toc-open-mob');
    show(i);
  });
  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === '[') { toggleToc(); return; }
    if (!B.classList.contains('present-mode')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); step(1); }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); step(-1); }
    if (e.key === 'Home') show(slides.indexOf(visible()[0]));
    if (e.key === 'End') { var v = visible(); show(slides.indexOf(v[v.length - 1])); }
  });

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      if (B.classList.contains('present-mode')) return;
      es.forEach(function (en) {
        if (en.isIntersecting) { cur = slides.indexOf(en.target); mark(en.target.id); counter(); }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    slides.forEach(function (s) { io.observe(s); });
  }

  var start = slides.indexOf(document.getElementById(location.hash.slice(1)));
  show(start < 0 ? 0 : start);
  // The browser scrolls to the #slide anchor once the page loads; in slide view that just hides its top.
  window.addEventListener('load', function () {
    setTimeout(function () { if (B.classList.contains('present-mode')) toTop(); }, 0);
  });
})();
