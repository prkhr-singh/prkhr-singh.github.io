---
layout: default
title: Work
permalink: /work/
width: home
---
{%- assign chapters = site.data.work_featured -%}
{%- assign nri_count = site.data.portfolio_counts.company.NRI -%}
{%- assign cv = '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=2' | relative_url -%}

<header class="page-head reveal">
  <span class="eyebrow">Work</span>
  <h1>Selected <span class="soft">work</span></h1>
  <p class="lede">I turn ambiguous problems into decisions, then run them across teams.</p>
</header>

<ol class="pf-path reveal" aria-label="Career path">
  <li><span class="tile tile-xs tile-about">{% include icon.html name="briefcase" %}</span><span><strong>Consulting</strong><small>NRI · 2018–23</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="target" %}</span><span><strong>Marketplace strategy</strong><small>Uber Eats ANZ · 2023–26</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="globe" %}</span><span><strong>Regional consumer strategy</strong><small>Uber APAC · 2026–</small></span></li>
</ol>

{%- for ch in chapters %}
<section class="pf-chapter">
  <header class="pf-chapter-head reveal">
    <span class="tile tile-sm tile-work">{% include icon.html name=ch.icon %}</span>
    <div><h2>{{ ch.title }}</h2><p>{{ ch.sub }}</p></div>
  </header>
  {%- if ch.projects.size == 1 %}
  {%- assign p = ch.projects | first %}
  <article class="pf-feature has-stat reveal">
    <div class="pf-feature-art">{% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to count=p.chart_opts.count on=p.chart_opts.on %}</div>
    <div class="pf-feature-body">
      <span class="eyebrow">{{ p.meta }}</span>
      <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}#{{ p.id | downcase }}">{{ p.title }}</a></h3>
      <p>{{ p.summary }}</p>
      <p class="pf-outcome">{% include icon.html name="check" %}<span>{{ p.outcome }}</span></p>
      <span class="card-arrow">Read the case {% include icon.html name="arrow" %}</span>
    </div>
  </article>
  {%- else %}
  <div class="pf-grid pf-pair stagger">
  {%- for p in ch.projects %}
    <article class="card has-stat pf-card reveal">
      {% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to count=p.chart_opts.count on=p.chart_opts.on %}
      <span class="eyebrow">{% if forloop.parentloop.first and forloop.first %}Featured · {% endif %}{{ p.meta }}</span>
      <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}#{{ p.id | downcase }}">{{ p.title }}</a></h3>
      <p>{{ p.outcome }}</p>
      <span class="card-arrow">Read the case {% include icon.html name="arrow" %}</span>
    </article>
  {%- endfor %}
  </div>
  {%- endif %}
</section>
{%- endfor %}

<div class="pf-before reveal">
  <span class="tile tile-sm tile-about">{% include icon.html name="briefcase" %}</span>
  <p><strong>Before Uber: five years of consulting at NRI.</strong> Market entry and growth strategy for Japanese companies in India and Asia, including an EV battery-swap pilot where I led a five-person team and eight partners. <a href="{{ '/work/portfolio/' | relative_url }}#company=NRI">See all {{ nri_count }} NRI projects</a>.</p>
</div>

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
