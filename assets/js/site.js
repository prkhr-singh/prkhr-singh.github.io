/* Site-wide behaviour: theme toggle, header border on scroll, gentle reveals, AI filters. */
(function () {
  var root = document.documentElement;

  /* Theme toggle. The initial theme is set inline in <head> to avoid a flash. */
  var toggle = document.querySelector('.theme-toggle');
  function label() {
    if (!toggle) return;
    var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    toggle.setAttribute('aria-label', 'Switch to ' + next + ' theme');
    toggle.setAttribute('title', 'Switch to ' + next + ' theme');
  }
  if (toggle) {
    label();
    toggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
      label();
    });
  }
  /* Follow system changes unless the visitor picked a theme themselves. */
  if (window.matchMedia) {
    var mq = matchMedia('(prefers-color-scheme: dark)');
    var onChange = function (e) {
      var saved = null;
      try { saved = localStorage.getItem('theme'); } catch (err) {}
      if (!saved) { root.setAttribute('data-theme', e.matches ? 'dark' : 'light'); label(); }
    };
    if (mq.addEventListener) mq.addEventListener('change', onChange);
  }

  /* Hairline under the sticky header once the page scrolls. */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* Reveal on scroll. Elements with .reveal fade up once; siblings stagger slightly. */
  var items = document.querySelectorAll('.reveal');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window) || reduce) {
    items.forEach(function (el) { el.classList.add('is-visible'); });
  } else {
    items.forEach(function (el) {
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      if (el.parentNode.classList.contains('stagger')) el.style.setProperty('--delay', Math.min(i, 6) * 0.07 + 's');
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-visible'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    items.forEach(function (el) { io.observe(el); });
  }

  /* Poster motion (STYLE_GUIDE.md "Motion"). A poster with hooks plays once when it scrolls into
     view and again on hover or focus of its card, then rests. Nothing runs with reduced motion. */
  /* Result bands (stat-band.html) follow the same rules: their figure counts up and the chart builds. */
  var posters = document.querySelectorAll('.poster-motion, .stat-band:not(.h-photo)');
  var countUp = function (band, run) {
    var v = band.querySelector('.stat-value');
    if (!v) return;
    if (!v._pm) {
      var m = v.textContent.trim().match(/^(\D*)(\d+)([\s\S]*)$/);
      if (!m) { v._pm = 'none'; return; }
      v._pm = { pre: m[1], to: +m[2], post: m[3], text: v.textContent };
      var sr = document.createElement('span'); sr.className = 'stat-sr'; sr.textContent = v.textContent; // screen readers get the final figure
      v.setAttribute('aria-hidden', 'true'); v.parentNode.insertBefore(sr, v);
    }
    var c = v._pm;
    if (c === 'none') return;
    if (!run) { v.textContent = c.pre + '0' + c.post; return; }
    v._done = false;
    var t0 = performance.now() + 200, dur = 1600;
    var tick = function (now) {
      if (v._done) return; // printing settled it
      var p = Math.min(1, Math.max(0, (now - t0) / dur));
      var e = 1 - Math.pow(1 - p, 3);
      v.textContent = p >= 1 ? c.text : c.pre + Math.round(c.to * e) + c.post;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if (posters.length && !reduce && 'IntersectionObserver' in window) {
    var playPoster = function (svg) {
      var now = Date.now();
      if (now - (svg._pmAt || 0) < 4200) return; // let a run finish before replaying
      svg._pmAt = now;
      svg.classList.remove('is-playing', 'is-armed');
      void svg.getBoundingClientRect(); // restart the CSS animations
      svg.classList.add('is-armed', 'is-playing');
      svg.querySelectorAll('animateTransform').forEach(function (a) { try { a.beginElement(); } catch (e) {} });
      if (svg.classList.contains('stat-band')) countUp(svg, true);
    };
    var pio = new IntersectionObserver(function (entries) {
      // Posters that come into view together (a row of cards) start one after another, left to right.
      entries.filter(function (entry) { return entry.isIntersecting; })
        .sort(function (a, b) { return a.boundingClientRect.left - b.boundingClientRect.left || a.boundingClientRect.top - b.boundingClientRect.top; })
        .forEach(function (entry, i) {
          pio.unobserve(entry.target);
          setTimeout(function () { playPoster(entry.target); }, Math.min(i, 4) * 400);
        });
    }, { threshold: 0.15 });
    // Hold the opening pose only for posters about to scroll in. Posters that are never seen
    // (hidden panes, the far end of a row) stay as the still poster.
    var aio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          if (!entry.target._pmAt) {
            entry.target.classList.add('is-armed');
            if (entry.target.classList.contains('stat-band')) countUp(entry.target, false);
          }
          aio.unobserve(entry.target);
        }
      });
    }, { rootMargin: '30% 30%' });
    posters.forEach(function (svg) {
      svg.querySelectorAll('.stat-chart > *').forEach(function (c, i) { c.style.setProperty('--i', i); }); // build order
      aio.observe(svg);
      pio.observe(svg);
      var card = svg.closest('.card, .h-card, a') || svg.parentNode;
      card.addEventListener('mouseenter', function () { playPoster(svg); });
      card.addEventListener('focusin', function () { playPoster(svg); });
    });
    // Printing shows every poster and figure at rest, never mid-animation.
    window.addEventListener('beforeprint', function () {
      posters.forEach(function (svg) {
        svg.classList.remove('is-playing', 'is-armed');
        svg._pmAt = Date.now();
        var v = svg.querySelector('.stat-value');
        if (v && v._pm && v._pm !== 'none') { v._done = true; v.textContent = v._pm.text; }
      });
    });
  }

  /* AI experiments: filter chips. State lives in the URL hash (e.g. /ai/#deck). */
  var filters = document.querySelector('[data-filters]');
  if (filters) {
    var chips = filters.querySelectorAll('.chip');
    var cards = document.querySelectorAll('[data-format]');
    var empty = document.querySelector('.experiments-empty');
    var apply = function (key) {
      var valid = false;
      chips.forEach(function (c) { if (c.dataset.filter === key) valid = true; });
      if (!valid) key = 'all';
      var shown = 0;
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.filter === key ? 'true' : 'false'); });
      cards.forEach(function (card) {
        var on = key === 'all' || card.dataset.format === key;
        card.hidden = !on;
        if (on) { shown++; card.classList.add('is-visible'); }
      });
      if (empty) empty.hidden = shown > 0;
    };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var key = chip.dataset.filter;
        history.replaceState(null, '', key === 'all' ? location.pathname : '#' + key);
        apply(key);
      });
    });
    apply(location.hash.slice(1) || 'all');
  }
})();
