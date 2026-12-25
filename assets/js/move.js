/* Page changes that show where you went (Dec 2026, STYLE_GUIDE.md "Moving between pages"). Two trips only:
   a Work card opens into its story and Back closes it ("open", "close"), and between the four sections the
   hills stay while the landmark on them changes ("place"). Every other link is instant.
   The browser draws the change (view transitions). This names what carries across, and the CSS is in the
   "Moving between pages" part of site.css. It loads in <head>, because a page has to be ready to answer
   before it is first drawn. Older browsers, and people who ask for less motion, get an ordinary page load. */
(function () {
  if (!('onpagereveal' in window)) return;
  var html = document.documentElement, here = location.pathname, undo = [];
  var STORY = /^\/work\/cases\/([a-z-]+)\/$/, SECTION = /^\/(work|ai|about|personal)\/$/;
  var phone = matchMedia('(max-width: 820px)');

  function story(p) { return (STORY.exec(p) || [])[1]; }
  function kind(from, to) {
    if (from === '/work/' && story(to)) return 'open';
    if (story(from) && to === '/work/') return 'close';
    return SECTION.test(from) && SECTION.test(to) && from !== to ? 'place' : '';
  }
  function find(sel) { return document.querySelector(sel); }
  function name(el, as) {
    el.style.viewTransitionName = as;
    undo.push(function () { el.style.viewTransitionName = ''; });
  }
  function clear() { undo.splice(0).forEach(function (f) { f(); }); }
  function set(prop, value) {
    html.style.setProperty(prop, value);
    undo.push(function () { html.style.removeProperty(prop); });
  }
  function inView(el) { var r = el.getBoundingClientRect(); return r.bottom > 100 && r.top < innerHeight - 100; }

  /* Part of a drawing can't be named, so a copy stands in for it during the change. One that runs off the side of the
     screen (phones) stays where it is: its copy would make the page wider, and the browser would drop the change. */
  function lift(g, as) {
    var r = g.getBoundingClientRect(), b = g.getBBox(), copy = g.cloneNode(true);
    if (r.left < 0 || r.right > html.clientWidth) return;
    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', [b.x, b.y, b.width, b.height].join(' '));
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('class', 'lifted');
    svg.style.cssText = 'left:' + (r.left + scrollX) + 'px;top:' + (r.top + scrollY) + 'px;width:' + r.width + 'px;height:' + r.height + 'px';
    svg.style.fill = getComputedStyle(g).fill;
    copy.removeAttribute('transform');
    svg.appendChild(copy);
    document.body.appendChild(svg);
    g.style.visibility = 'hidden';
    undo.push(function () { svg.remove(); g.style.visibility = ''; });
    name(svg, as);
  }

  /* The hills run on past the drawing's own box, to the edge of the picture. Safari then draws the moving picture in the
     wrong place, so for the change the drawing gets a box as wide as the picture and shows exactly the same thing. */
  function widen(scene, s, p, unit) {
    var view = scene.viewBox.baseVal, was = scene.getAttribute('viewBox');
    scene.setAttribute('viewBox', [view.x - (s.left - p.left) / unit, view.y, p.width / unit, view.height].join(' '));
    scene.style.cssText = 'overflow:hidden;max-width:none;right:auto;left:' + (p.left - s.left) + 'px;width:' + p.width + 'px';
    undo.push(function () { scene.setAttribute('viewBox', was); scene.style.cssText = ''; });
  }

  /* Names a story's parts, on its page or on its card, and measures the picture: its size, how many pixels one unit
     of the drawing takes, and how far the drawing's end (1176, 456, where the card's window stops) is from its corner. */
  function nameStory(slug) {
    var card = !story(here), box, pic, scene, mark;
    if (card) {
      box = find('.stories a[href$="/cases/' + slug + '/"]');
      box = box && box.closest('.story');
      if (!box) return;
      box.style.transition = 'none';          /* it may still be waiting to fade in */
      box.classList.add('is-visible');
      undo.push(function () { box.style.transition = ''; });
    } else box = find('.story-head');
    pic = card ? box.querySelector('.story-pic') : box;
    scene = box && box.querySelector('.scene');
    if (!scene || !inView(pic)) return;       /* scrolled past: an ordinary page load, nothing flies in from far away */
    name(find('.site-top'), 'top');
    name(pic, 'scene');
    name(box.querySelector('.story-sun'), 'result');
    if (!card) name(box.querySelector('.story-say'), 'words');
    mark = scene.querySelectorAll('.mark');
    if (mark.length && !phone.matches) lift(mark[mark.length - 1], 'landmark');   /* on phones it stands by its step, further down */
    var p = pic.getBoundingClientRect(), s = scene.getBoundingClientRect(), view = scene.viewBox.baseVal, unit = s.width / view.width;
    var size = { w: p.width, h: p.height, unit: unit,
      x: p.right - s.left - (1176 - view.x) * unit, y: p.bottom - s.top - (456 - view.y) * unit };
    widen(scene, s, p, unit);
    return size;
  }
  function namePlace(as) {
    var things = find('.page-head .land-things'), hills = find('.page-head .horizon');
    if (!things || !hills || !inView(hills)) return;
    name(find('.site-top'), 'top');
    lift(things, as);
    name(hills, 'hills');
    return {};
  }

  /* The change that lays one picture's drawing exactly over the other's, when both fill the same frame from its bottom
     right corner: by height, or by width where the page's picture is the narrower shape (phones). */
  function over(a, b, tall, least) {
    var by = tall ? b.w / a.w : b.h / a.h, scale = Math.max(least, b.unit / (a.unit * by));
    return 'translate(' + (a.x * by * scale - b.x) + 'px,' + (a.y * by * scale - b.y) + 'px) scale(' + scale + ')';
  }

  /* Leaving: name this page's parts, and leave a note for the next page. */
  addEventListener('pageswap', function (e) {
    var vt = e.viewTransition, to = e.activation && e.activation.entry && e.activation.entry.url;
    if (!vt) return;
    clear();
    to = to ? new URL(to).pathname : '';
    var trip = kind(here, to), size = trip && (trip === 'place' ? namePlace('place-old') : nameStory(story(here) || story(to)));
    try {
      if (!size) throw 0;
      sessionStorage.setItem('trip', JSON.stringify({ from: here, to: to, at: Date.now(), size: size }));
      vt.finished.then(clear, clear);
    } catch (err) { clear(); vt.skipTransition(); }
  });

  /* Arriving: read the note, name the matching parts, and line the two pictures up. */
  var trip = null;
  function readTrip() {
    try { trip = JSON.parse(sessionStorage.getItem('trip')); sessionStorage.removeItem('trip'); } catch (e) { trip = null; }
    if (trip && (trip.to !== here || Date.now() - trip.at > 10000)) trip = null;
  }
  readTrip();
  if (trip) {
    /* Wait for the whole page, so the parts are there to be named. Chrome only: elsewhere it is ready or it is skipped. */
    var wait = document.createElement('link');
    wait.rel = 'expect'; wait.href = '#main';
    wait.setAttribute('blocking', 'render');
    document.head.appendChild(wait);
    /* The site scrolls smoothly, so Back would glide to its old place underneath the change. */
    html.style.scrollBehavior = 'auto';
    addEventListener('load', function () { setTimeout(function () { html.style.scrollBehavior = ''; }, 800); });
  }
  addEventListener('pagereveal', function (e) {
    var vt = e.viewTransition;
    clear();
    if (!vt) return;
    if (!trip) readTrip();                     /* a page brought back whole runs no script on the way in */
    if (!trip && window.navigation && navigation.activation && navigation.activation.from) {
      trip = { from: new URL(navigation.activation.from.url).pathname };   /* and in Firefox it can't see the note yet */
    }
    var how = trip && kind(trip.from, here);
    var size = how && (how === 'place' ? namePlace('place-new') : nameStory(story(here) || story(trip.from)));
    if (!size || !vt.types) { clear(); trip = null; vt.skipTransition(); return; }
    vt.types.add(how);
    if (how !== 'place') {
      var card = how === 'open' ? trip.size : size, page = how === 'open' ? size : trip.size;
      var tall = card && page ? page.w / page.h < card.w / card.h : phone.matches;
      if (card && page) {
        set('--page-fit', over(page, card, tall, 1));      /* never smaller than the card's frame */
        set('--card-fit', over(card, page, tall, 0));
      }
      if (tall) { set('--pic-w', '100%'); set('--pic-h', 'auto'); }
    }
    trip = null;
    vt.finished.then(clear, clear);
  });
})();
