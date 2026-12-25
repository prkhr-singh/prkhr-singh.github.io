/* Counts what visitors do, so the next change to the site is based on use, not guesses.
   No cookies, no names, nothing that follows anyone to another day. Runs on the live site only.
   The other half, and what each event means: _tools/analytics/README.md. */
(function () {
  if (location.hostname !== 'prakharsingh.com') return;

  /* prakharsingh.com/?count=off stops counting this browser, and ?count=on starts it again. */
  var params = new URLSearchParams(location.search);
  var off = false;
  try {
    if (params.get('count') === 'off') localStorage.setItem('count', 'off');
    if (params.get('count') === 'on') localStorage.removeItem('count');
    off = localStorage.getItem('count') === 'off';
  } catch (e) {}
  if (off || navigator.webdriver || navigator.globalPrivacyControl || navigator.doNotTrack === '1' || !navigator.sendBeacon) return;

  var page, shownAt, seconds, lowest, reached, active, filmed, lastLeave;

  function send(type, more) {
    navigator.sendBeacon('/e', JSON.stringify(Object.assign({ type: type, page: page, path: location.pathname }, more)));
  }
  /* 'My part, in short' becomes 'my-part-in-short'. */
  function slug(text) {
    return (text || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);
  }

  /* A page view starts when the page is first on screen, and again when Back restores it. */
  function start() {
    page = Math.random().toString(36).slice(2, 12);
    seconds = 0; lowest = 0; reached = -1; active = 0; filmed = false; lastLeave = '';
    shownAt = Date.now();
    var from = '';
    try { from = new URL(document.referrer).hostname; } catch (e) {}
    send('view', {
      ref: from === location.hostname ? '' : from,
      source: slug(params.get('from') || params.get('utm_source')),
      width: window.innerWidth
    });
    look();
  }

  /* How far down, and the last part of the page with an address (#work, #rivals, #film, #contact) that was on screen. */
  var parts = Array.prototype.slice.call(document.querySelectorAll('main section[id], main details[id], main nav[id], footer[id]'));
  function look() { lowest = Math.max(lowest, window.scrollY + window.innerHeight); }
  window.addEventListener('scroll', look, { passive: true });
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) reached = Math.max(reached, parts.indexOf(entry.target));
      });
    }, { rootMargin: '0px 0px -40% 0px' });
    parts.forEach(function (el) { seen.observe(el); });
  }

  /* Leaving, or switching away. It can happen more than once in a page view: the last one counts. */
  function leave() {
    if (!page) return;
    if (shownAt) { seconds += (Date.now() - shownAt) / 1000; shownAt = 0; }
    var now = {
      secs: Math.round(seconds),
      depth: Math.min(100, Math.round(100 * lowest / document.documentElement.scrollHeight)),
      reached: reached < 0 ? '' : parts[reached].id,
      active: active
    };
    if (JSON.stringify(now) === lastLeave) return;
    lastLeave = JSON.stringify(now);
    send('leave', now);
  }
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') leave();
    else if (!page) start();
    else shownAt = Date.now();
  });
  window.addEventListener('pagehide', leave);
  window.addEventListener('pageshow', function (e) { if (e.persisted) start(); });

  /* Crawlers load pages but rarely touch them, so a touch, key or wheel marks a person. */
  ['pointerdown', 'pointermove', 'keydown', 'wheel', 'touchstart'].forEach(function (name) {
    window.addEventListener(name, function (e) { if (e.isTrusted) active = 1; }, { passive: true, capture: true });
  });

  /* The clicks worth knowing about. Capture, because the film's button leaves the page when pressed. */
  function click(e) {
    var el = e.target.closest && e.target.closest('a, summary');
    if (!el || !page || e.button > 1) return;
    if (el.matches('summary')) {
      var row = el.parentNode;
      if (!row.open) send('open', { target: row.id || slug((el.querySelector('h2, h3, .fold-title') || el).textContent) });
      return;
    }
    if (el.matches('.film-play, .story-watch')) {
      if (!filmed) send('film');
      filmed = true;
      return;
    }
    if (el.protocol === 'mailto:' || el.pathname.indexOf('/cdn-cgi/l/email-protection') === 0) return send('contact', { target: 'email' });
    if (/(^|\.)linkedin\.com$/.test(el.hostname)) return send('contact', { target: 'linkedin' });
    if (el.hostname === location.hostname) {
      if (/\.pdf$/.test(el.pathname)) send('cv');
      return;
    }
    if (/^https?:$/.test(el.protocol)) send('out', { target: el.hostname + el.pathname });
  }
  document.addEventListener('click', click, true);
  document.addEventListener('auxclick', click, true);

  if (document.visibilityState === 'visible') start();
})();
