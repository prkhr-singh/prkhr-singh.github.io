(function () {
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
    if (a && a.scrollIntoView && B.classList.contains('present-mode')) a.scrollIntoView({ block: 'nearest' });
  }
  function counter() {
    var v = visible(), i = v.indexOf(slides[cur]);
    document.getElementById('pg').textContent = (i < 0 ? 1 : i + 1) + ' / ' + v.length;
  }
  function show(i) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach(function (s, j) { s.classList.toggle('cur', j === cur); });
    mark(slides[cur].id);
    counter();
    if (history.replaceState) history.replaceState(null, '', '#' + slides[cur].id);
    if (B.classList.contains('present-mode')) window.scrollTo(0, 0);
    else slides[cur].scrollIntoView({ block: 'start' });
  }
  function step(dir) {
    var v = visible(), i = v.indexOf(slides[cur]);
    if (i < 0) { show(slides.indexOf(v[0])); return; }
    var n = v[Math.max(0, Math.min(v.length - 1, i + dir))];
    show(slides.indexOf(n));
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
})();
