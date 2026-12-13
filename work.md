---
layout: default
title: Work
permalink: /work/
width: home
---
{%- assign projects = site.data.work_featured -%}
{%- assign lead = projects | first -%}
{%- assign cv = '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=2' | relative_url -%}

<header class="page-head reveal">
  <span class="eyebrow">Work</span>
  <h1>Selected <span class="soft">work</span></h1>
  <p class="lede">Strategy and operations in consumer tech, working AI-first.</p>
</header>

<ol class="pf-path reveal" aria-label="Career path">
  <li><span class="tile tile-xs tile-about">{% include icon.html name="briefcase" %}</span><span><strong>Consulting</strong><small>NRI · 2018–23</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="target" %}</span><span><strong>Marketplace strategy</strong><small>Uber Eats ANZ · 2023–26</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="globe" %}</span><span><strong>Regional consumer strategy</strong><small>Uber APAC · 2026–</small></span></li>
</ol>

<article class="pf-feature has-stat reveal">
  <div class="pf-feature-art">{% include stat-band.html value=lead.stat label=lead.stat_label chart=lead.chart from=lead.chart_opts.from to=lead.chart_opts.to count=lead.chart_opts.count on=lead.chart_opts.on %}</div>
  <div class="pf-feature-body">
    <span class="eyebrow">Featured · {{ lead.meta }}</span>
    <h2><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}#{{ lead.id | downcase }}">{{ lead.title }}</a></h2>
    <p>{{ lead.summary }}</p>
    <p class="pf-outcome">{% include icon.html name="check" %}<span>{{ lead.outcome }}</span></p>
    <span class="card-arrow">Read the case {% include icon.html name="arrow" %}</span>
  </div>
</article>

<div class="pf-grid stagger">
{%- for p in projects offset:1 %}
  <article class="card has-stat pf-card reveal">
    {% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to count=p.chart_opts.count on=p.chart_opts.on %}
    <span class="eyebrow">{{ p.meta }}</span>
    <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}#{{ p.id | downcase }}">{{ p.title }}</a></h3>
    <p>{{ p.outcome }}</p>
    <span class="card-arrow">Read the case {% include icon.html name="arrow" %}</span>
  </article>
{%- endfor %}
</div>

<ul class="pf-strengths reveal" aria-label="Strengths">
  <li><span class="tile tile-xs tile-work">{% include icon.html name="globe" %}</span>Marketplace growth</li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="shield" %}</span>Competitive response</li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="activity" %}</span>Pricing &amp; membership</li>
  <li><span class="tile tile-xs tile-ai">{% include icon.html name="stars" %}</span>AI-first analytics</li>
  <li><span class="tile tile-xs tile-about">{% include icon.html name="search" %}</span>Market entry</li>
</ul>

<section class="grid grid-fit pf-more" aria-label="All projects and CV">
  <article class="card reveal">
    <span class="tile tile-work">{% include icon.html name="kanban" %}</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}">All projects</a></h2>
    <p>Filter by company, market and theme.</p>
    <span class="card-arrow">Open the explorer {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card reveal" id="cv">
    <span class="tile tile-about">{% include icon.html name="file" %}</span>
    <h2 class="card-title"><a class="card-link" href="{{ cv }}">CV</a></h2>
    <p>Redacted PDF, Nov 2026.</p>
    <span class="card-arrow">Download {% include icon.html name="download" %}</span>
  </article>
</section>

<p class="note pf-note">For AI agents: <a href="{{ '/llms.txt' | relative_url }}">llms.txt</a> · <a href="{{ '/work/cards.json' | relative_url }}">cards.json</a></p>
