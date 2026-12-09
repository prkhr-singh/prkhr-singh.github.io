---
layout: default
title: Work portfolio explorer
permalink: /work/portfolio/
work_explorer_page: true
description: "Filter Prakhar Singh's project cards by company, geography, industry, theme, and role type."
---

<div class="nri-page px">
<p class="nri-eyebrow">Work portfolio</p>
<h1>Explore my projects</h1>
<p class="nri-intro">Every project from my time at Nomura Research Institute and Uber in one place. Pick filters to narrow the list. Filters in the same group show any match; filters in different groups must all match. Open a card for what I did and what came of it; <span class="px-redacted">&lt;redacted&gt;</span> marks a figure I have but can't share publicly.</p>
<p><a href="{{ '/work/' | relative_url }}">← Back to Work</a></p>

<div class="px-controls">
  <input id="px-q" type="search" placeholder="Search projects, skills, methods…" aria-label="Search projects">
  <div id="px-facets"></div>
  <div class="px-bar"><span id="px-count" aria-live="polite"></span><label class="px-sort">Sort <select id="px-sort"><option value="rank">Most significant</option><option value="date">Newest</option></select></label><button type="button" id="px-clear">Clear all</button></div>
</div>
<div id="px-list" class="nri-cards"></div>
<noscript><p>This page needs JavaScript. The full list is also available as <a href="{{ '/llms.txt' | relative_url }}">plain text</a>.</p></noscript>
</div>

<script>
(function () {
  var AXES = [
    { key: 'company', label: 'Company' },
    { key: 'geos', label: 'Geography' },
    { key: 'industries', label: 'Industry' },
    { key: 'themes', label: 'Theme' },
    { key: 'role_fit', label: 'Role type' }
  ];
  var ORDER = { company: ['NRI', 'Uber'] };
  var sel = {}, cards = [], q = '';
  AXES.forEach(function (a) { sel[a.key] = new Set(); });
  var $ = function (id) { return document.getElementById(id); };
  var vals = function (c, k) { return [].concat(c[k] || []); };
  var esc = function (s) { var d = document.createElement('div'); d.textContent = s == null ? '' : String(s); return d.innerHTML; };

  function matches(c, skip) {
    if (q && c._t.indexOf(q) < 0) return false;
    return AXES.every(function (a) {
      if (a.key === skip || !sel[a.key].size) return true;
      return vals(c, a.key).some(function (v) { return sel[a.key].has(v); });
    });
  }

  function renderFacets() {
    $('px-facets').innerHTML = AXES.map(function (a) {
      var all = {}, live = {};
      cards.forEach(function (c) { vals(c, a.key).forEach(function (v) { all[v] = 1; if (matches(c, a.key)) live[v] = (live[v] || 0) + 1; }); });
      var keys = (ORDER[a.key] || Object.keys(all).sort(function (x, y) { return (live[y] || 0) - (live[x] || 0) || x.localeCompare(y); }));
      return '<fieldset class="px-axis"><legend>' + a.label + '</legend>' + keys.map(function (v) {
        var on = sel[a.key].has(v), n = live[v] || 0;
        return '<button type="button" class="px-chip' + (on ? ' on' : '') + '" aria-pressed="' + on + '" data-k="' + a.key + '" data-v="' + esc(v) + '"' + (!n && !on ? ' disabled' : '') + '>' + esc(v) + ' <span>' + n + '</span></button>';
      }).join('') + '</fieldset>';
    }).join('');
  }

  var STATUS = { 'adopted': 'Adopted', 'launched': 'Launched', 'delivered': 'Delivered', 'in progress': 'In progress', 'not launched': 'Not launched' };
  // Figures removed for confidentiality are written as <redacted>; keep the literal text but style it.
  var tx = function (s) { return esc(s).replace(/&lt;redacted&gt;/g, '<span class="px-redacted" title="Figure available on request; removed for confidentiality">&lt;redacted&gt;</span>'); };

  function renderCards() {
    var shown = cards.filter(function (c) { return matches(c); });
    $('px-count').textContent = shown.length + ' of ' + cards.length + ' projects';
    $('px-list').innerHTML = shown.map(function (c) {
      var tags = [c.company].concat(c.geos, c.industries, c.themes).map(function (t) { return '<span>' + esc(t) + '</span>'; }).join('');
      var did = '<ul class="px-did">' + (c.what_i_did || []).map(function (b) { return '<li><strong>' + tx(b.summary) + '</strong> — ' + tx(b.detail) + '</li>'; }).join('') + '</ul>';
      var status = c.outcome_status ? ' <span class="px-status">' + esc(STATUS[c.outcome_status] || c.outcome_status) + '</span>' : '';
      var f = [
        ['Context', '<p>' + tx(c.trigger) + '</p>', ''],
        ['Problem', '<p>' + tx(c.problem) + '</p>', ''],
        ['What I did', did, ' px-full'],
        ['Outcome' + status, '<p>' + tx(c.outcome) + '</p>', ' px-full'],
        ['What I learned', '<p>' + tx(c.learning) + '</p>', ''],
        ['Artifacts', '<p>' + tx(c.artifacts) + '</p>', '']
      ];
      var meta = '<p class="px-skills"><strong>Skills:</strong> ' + esc((c.skills || []).join(', ')) + '</p>' +
        ((c.tools || []).length ? '<p class="px-skills"><strong>Tools:</strong> ' + esc(c.tools.join(', ')) + '</p>' : '') +
        ((c.role_fit || []).length ? '<p class="px-skills"><strong>Relevant to:</strong> ' + esc(c.role_fit.join(', ')) + '</p>' : '');
      return '<details class="nri-card px-card" id="' + c.id.toLowerCase() + '"><summary><p class="nri-id">' + esc(c.role) + ' · ' + esc(c.period) + '</p><h2>' + esc(c.title) + '</h2>' +
        (c.headline ? '<p class="px-headline">' + tx(c.headline) + '</p>' : '') + '<div class="nri-tags">' + tags + '</div></summary>' +
        '<div class="nri-fields">' + f.map(function (x) { return '<div class="px-f' + x[2] + '"><h3>' + x[0] + '</h3>' + x[1] + '</div>'; }).join('') + '</div>' +
        meta + '</details>';
    }).join('') || '<p>No projects match these filters. Try removing one.</p>';
  }

  function sync() {
    var h = AXES.filter(function (a) { return sel[a.key].size; }).map(function (a) { return a.key + '=' + Array.from(sel[a.key]).map(encodeURIComponent).join(','); });
    if (q) h.push('q=' + encodeURIComponent(q));
    history.replaceState(null, '', h.length ? '#' + h.join('&') : location.pathname);
    renderFacets(); renderCards();
  }

  function readHash() {
    location.hash.slice(1).split('&').forEach(function (p) {
      var kv = p.split('='); if (!kv[1]) return;
      if (kv[0] === 'q') { q = decodeURIComponent(kv[1]).toLowerCase(); $('px-q').value = q; }
      else if (sel[kv[0]]) kv[1].split(',').forEach(function (v) { sel[kv[0]].add(decodeURIComponent(v)); });
    });
  }

  $('px-facets').addEventListener('click', function (e) {
    var b = e.target.closest('.px-chip'); if (!b) return;
    var s = sel[b.dataset.k], v = b.dataset.v; s.has(v) ? s.delete(v) : s.add(v); sync();
  });
  function sortCards() {
    var byDate = $('px-sort').value === 'date';
    cards.sort(function (a, b) { return byDate ? b.period.localeCompare(a.period) || a.rank - b.rank : a.rank - b.rank; });
  }
  $('px-sort').addEventListener('change', function () { sortCards(); renderCards(); });
  $('px-q').addEventListener('input', function (e) { q = e.target.value.trim().toLowerCase(); sync(); });
  $('px-clear').addEventListener('click', function () { AXES.forEach(function (a) { sel[a.key].clear(); }); q = ''; $('px-q').value = ''; sync(); });

  fetch('{{ "/work/cards.json" | relative_url }}').then(function (r) { return r.json(); }).then(function (d) {
    cards = d.cards.map(function (c) { c._t = JSON.stringify(c).toLowerCase(); return c; });
    sortCards();
    var open = /^#c\d+$/i.test(location.hash) ? location.hash.slice(1).toLowerCase() : null;
    if (!open) readHash();
    sync();
    // Deep link from the Work page (e.g. #c20): open that card and bring it into view.
    var el = open && document.getElementById(open);
    if (el) { el.open = true; history.replaceState(null, '', '#' + open); el.scrollIntoView({ block: 'start' }); }
  }).catch(function () { $('px-list').innerHTML = '<p>Could not load projects. The full list is available as <a href="{{ "/llms.txt" | relative_url }}">plain text</a>.</p>'; });
})();
</script>
