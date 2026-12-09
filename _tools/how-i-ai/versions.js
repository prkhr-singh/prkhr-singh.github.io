/* Edition switcher for the "How I AI" deck. Shared by every edition, so older editions
   also list the newer ones. Source: _tools/how-i-ai/versions.js (build.py copies it). */
(function () {
  var me = document.currentScript;
  var current = me && me.getAttribute('data-edition');
  var hd = document.querySelector('.toc-hd');
  if (!current || !hd) return;

  var css = [
    '.ed{margin-top:10px;position:relative}',
    '.ed summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:8px;',
    'border:1px solid var(--base-line);border-radius:8px;padding:7px 10px;font:600 12px/1.3 var(--font-t);color:var(--base-ink);background:var(--base-bg)}',
    '.ed summary::-webkit-details-marker{display:none}',
    '.ed summary:after{content:"\\25BE";color:var(--base-ink3)}',
    '.ed[open] summary{border-color:var(--base-ink3)}',
    '.ed-list{position:absolute;left:0;right:0;top:calc(100% + 4px);z-index:60;background:var(--base-bg);',
    'border:1px solid var(--base-line);border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.10);padding:4px;max-height:60vh;overflow:auto}',
    '.ed-list a{display:block;padding:8px 9px;border-radius:6px;text-decoration:none;color:var(--base-ink)}',
    '.ed-list a:hover{background:var(--base-tint)}',
    '.ed-list a.on{background:var(--base-blue-tint)}',
    '.ed-t{display:flex;align-items:center;gap:6px;font:600 12px/1.35 var(--font-t)}',
    '.ed-n{font:400 12px/1.4 var(--font-t);color:var(--base-ink3);margin-top:2px}',
    '.ed-tag{font:600 12px/1 var(--font-t);padding:3px 6px;border-radius:4px;background:var(--base-pos-bg);color:var(--base-pos)}',
    '.ed-tag.old{background:var(--base-warn-bg);color:var(--base-warn)}',
    '.ed-old{margin-top:8px;padding:8px 10px;border-radius:8px;background:var(--base-warn-bg);color:var(--base-warn);font:400 12px/1.4 var(--font-t)}',
    '.ed-old a{color:var(--base-warn);font-weight:600}'
  ].join('');
  var st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function draw(list) {
    if (!list || !list.length) return;
    var latest = list[list.length - 1];
    var cur = list.filter(function (e) { return e.id === current; })[0] || latest;
    var isLatest = cur.id === latest.id;
    var old = hd.querySelector('.ed-wrap');
    if (old) old.remove();
    var wrap = document.createElement('div');
    wrap.className = 'ed-wrap';
    var items = list.slice().reverse().map(function (e) {
      var tag = e.id === latest.id ? "<span class='ed-tag'>Latest</span>" : '';
      return "<a href='" + esc(e.url) + "'" + (e.id === cur.id ? " class='on' aria-current='page'" : '') + '>' +
        "<div class='ed-t'>Edition " + esc(e.n) + ' · ' + esc(e.label) + tag + '</div>' +
        "<div class='ed-n'>" + esc(e.note) + '</div></a>';
    }).join('');
    wrap.innerHTML = "<details class='ed'><summary><span>Edition " + esc(cur.n) + ' · ' + esc(cur.label) + '</span>' +
      (isLatest ? "<span class='ed-tag'>Latest</span>" : "<span class='ed-tag old'>Earlier</span>") + '</summary>' +
      "<div class='ed-list' role='menu'>" + items + '</div></details>' +
      (isLatest ? '' : "<div class='ed-old'>You are viewing an earlier edition. <a href='" + esc(latest.url) + "'>Go to the latest →</a></div>");
    var back = hd.querySelector('.toc-back');
    hd.insertBefore(wrap, back || null);
    var d = wrap.querySelector('details');
    document.addEventListener('click', function (ev) { if (d.open && !d.contains(ev.target)) d.open = false; });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') d.open = false; });
  }

  draw(window.HOWIAI_EDITIONS);
  if (window.fetch) {
    fetch('/ai/how-i-ai/editions.json', { cache: 'no-cache' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.editions) draw(j.editions); })
      .catch(function () {});
  }
})();
