/* Site-wide behaviour: theme toggle, header, gentle reveals. */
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

  /* The header slides away while you scroll down and comes back when you scroll up. */
  var lastY = window.scrollY, ticking = false;
  function placeHeader() {
    ticking = false;
    var y = window.scrollY;
    if (Math.abs(y - lastY) < 6 && y > 0) return;
    root.classList.toggle('top-away', y > lastY && y > 160);
    root.classList.toggle('top-over', y > 80);
    lastY = y;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(placeHeader); }
  }, { passive: true });

  /* A story's film: a still and a play button. YouTube's player loads only once someone presses play, or follows
     "Watch the film". Without this script both links still work, and the button opens the film on YouTube. */
  var filmPlay = document.querySelector('.film-play');
  if (filmPlay) {
    var startFilm = function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      if (e.currentTarget === filmPlay) e.preventDefault();
      if (!filmPlay.isConnected) return;
      var player = document.createElement('iframe');
      player.src = 'https://www.youtube-nocookie.com/embed/' + filmPlay.dataset.youtube + '?autoplay=1&rel=0&playsinline=1';
      player.title = filmPlay.dataset.title;
      player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      player.allowFullscreen = true;
      player.referrerPolicy = 'strict-origin-when-cross-origin';   /* YouTube shows error 153 without a referrer */
      filmPlay.parentNode.replaceChildren(player);
      player.focus({ preventScroll: true });
    };
    filmPlay.addEventListener('click', startFilm);
    document.querySelector('.story-watch').addEventListener('click', startFilm);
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
  var posters = document.querySelectorAll('.poster-motion');
  if (posters.length && !reduce && 'IntersectionObserver' in window) {
    var playPoster = function (svg) {
      var now = Date.now();
      if (now - (svg._pmAt || 0) < 4200) return; // let a run finish before replaying
      svg._pmAt = now;
      svg.classList.remove('is-playing', 'is-armed');
      void svg.getBoundingClientRect(); // restart the CSS animations
      svg.classList.add('is-armed', 'is-playing');
      svg.querySelectorAll('animateTransform').forEach(function (a) { try { a.beginElement(); } catch (e) {} });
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
          if (!entry.target._pmAt) entry.target.classList.add('is-armed');
          aio.unobserve(entry.target);
        }
      });
    }, { rootMargin: '30% 30%' });
    posters.forEach(function (svg) {
      aio.observe(svg);
      pio.observe(svg);
      var card = svg.closest('.card, a') || svg.parentNode;
      card.addEventListener('mouseenter', function () { playPoster(svg); });
      card.addEventListener('focusin', function () { playPoster(svg); });
    });
    // Printing shows every poster at rest, never mid-animation.
    window.addEventListener('beforeprint', function () {
      posters.forEach(function (svg) {
        svg.classList.remove('is-playing', 'is-armed');
        svg._pmAt = Date.now();
      });
    });
  }

  /* A hill on home opens at a steady pace, so you can see the hills below move down and not lose your place.
     Without this, or with reduced motion, it opens at once. Links that open a story (/#rivals) do too. */
  if (!reduce && document.body.animate) {
    document.querySelectorAll('.hill').forEach(function (hill) {
      var body = hill.querySelector('.hill-open'), run = null, closing = false;
      hill.querySelector('summary').addEventListener('click', function (e) {
        e.preventDefault();
        if (run) {                               // clicked again on the way: turn around
          closing = !closing;
          hill.classList.toggle('is-closing', closing);
          run.reverse();
          return;
        }
        closing = hill.open;
        hill.open = true;
        hill.classList.toggle('is-closing', closing);
        body.style.overflow = 'clip';
        run = body.animate([
          { height: 0, paddingTop: 0, opacity: 0 },
          { height: body.offsetHeight + 'px', paddingTop: getComputedStyle(body).paddingTop, opacity: 1 }
        ], { duration: 550, easing: 'cubic-bezier(.3, .1, .15, 1)', direction: closing ? 'reverse' : 'normal' });
        run.onfinish = function () {
          run = null;
          body.style.overflow = '';
          if (closing) hill.open = false;
          hill.classList.remove('is-closing');
        };
      });
    });
  }

  /* A link to a row or story that opens (#c20 on a Work story, /#rivals on home) opens it. */
  var openTarget = function () {
    var el = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    if (el && el.matches('details')) { el.open = true; el.scrollIntoView(); }
  };
  openTarget();
  window.addEventListener('hashchange', openTarget);
})();
