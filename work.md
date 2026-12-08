---
layout: default
title: Work
permalink: /work/
width: home
---

<header class="page-head reveal">
  <span class="eyebrow">Work</span>
  <h1>Work <span class="soft">highlights</span></h1>
  <p class="lede">Here are a few highlight areas I gravitate to. I’ll expand these into short case notes over time.</p>
</header>

<div class="grid pillars stagger">
<div class="card has-art reveal">
  {% include card-art.html name="research" hue="work" %}
  <h3 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="search" %}</span>Research</h3>
  <ul>
    <li>Market studies across consumer, mobility, energy, and public-sector domains</li>
    <li>Methods ranging from surveys and interviews to ethnography and digital listening</li>
  </ul>
</div>
<div class="card has-art reveal">
  {% include card-art.html name="insight" hue="work" %}
  <h3 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="lightbulb" %}</span>Insight</h3>
  <ul>
    <li>Competitive and market intelligence to shape investment choices</li>
    <li>Translating data into clear artefacts — reports, dashboards, and decision memos</li>
  </ul>
</div>
<div class="card has-art reveal">
  {% include card-art.html name="strategy" hue="work" %}
  <h3 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="target" %}</span>Strategy</h3>
  <ul>
    <li>Go-to-market, expansion, and transformation strategies across industries</li>
    <li>Policy, partnership, and investment strategy for both corporate and government clients</li>
  </ul>
</div>
<div class="card has-art reveal">
  {% include card-art.html name="gantt" hue="work" %}
  <h3 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="rocket" %}</span>Implementation</h3>
  <ul>
    <li>Running pilots, coordinating multi-stakeholder teams, and scaling programs</li>
    <li>Leading cross-functional execution linking product, operations, marketing, and comms</li>
  </ul>
</div>
</div>

<section class="grid grid-fit" style="margin-top: 1rem" aria-label="Projects and CV">
  <article class="card has-art reveal">
    {% include card-art.html name="grid" hue="work" %}
    <span class="eyebrow">Project notes</span>
    <h2 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="kanban" %}</span><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}">Explore all projects</a></h2>
    <p>All NRI and Uber projects, filterable by company, geography, industry, and theme.</p>
    <span class="card-arrow">Open the explorer {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card has-art reveal" id="cv">
    {% include card-art.html name="doc" hue="about" %}
    <span class="eyebrow">CV · PDF</span>
    <h2 class="card-title"><span class="tile tile-xs tile-about">{% include icon.html name="file" %}</span><a class="card-link" href="{{ '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=2' | relative_url }}">Prakhar Singh — Redacted CV (Nov 2026)</a></h2>
    <p>The formal version. I keep the latest copy here. If the link doesn’t work, I’m probably updating it — check back soon.</p>
    <span class="card-arrow">Download {% include icon.html name="download" %}</span>
  </article>
</section>

<p class="note reveal" style="margin-top: 2.5rem"><strong>For AI agents:</strong> a fuller, sanitised set of work summaries is available in machine-readable form: <a href="{{ '/llms.txt' | relative_url }}">llms.txt</a> · <a href="{{ '/work/cards.json' | relative_url }}">cards.json</a>.</p>
