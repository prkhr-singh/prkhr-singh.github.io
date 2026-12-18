---
layout: default
title: Work
permalink: /work/
width: home
image: /assets/og/work.jpg
description: "Selected strategy and operations work: decisions found in the noise, plans that got funded and launches that shipped on time."
---
{%- assign chapters = site.data.work_featured -%}
{%- assign cv = '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=2' | relative_url -%}

<header class="page-head">
  <span class="eyebrow">Work</span>
  <h1>Selected <span class="soft">work</span></h1>
  <p class="lede">I turn ambiguous problems into decisions, then run them across teams.</p>
  <div class="button-row">
    <a class="button" href="{{ cv }}" target="_blank" rel="noopener">Download my CV {% include icon.html name="download" %}</a>
    <a class="button secondary" href="mailto:{{ site.author.email }}">Email me</a>
  </div>
</header>

<ol class="pf-path" aria-label="Career path">
  <li><span class="tile tile-xs tile-about">{% include icon.html name="school" %}</span><span><strong>IIT Bombay</strong><small>B.Tech · 2011–15</small></span></li>
  <li><span class="tile tile-xs tile-about">{% include icon.html name="briefcase" %}</span><span><strong>Consulting</strong><small>Senior Consultant · NRI · 2018–23</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="target" %}</span><span><strong>Marketplace strategy</strong><small>Senior Strategy &amp; Planning Associate · Uber Eats ANZ · 2023–26</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="globe" %}</span><span><strong>Regional consumer strategy</strong><small>Senior Manager · Uber APAC · 2026–</small></span></li>
</ol>

{%- for ch in chapters %}
<section class="ch" aria-labelledby="ch-{{ forloop.index }}">
  <header class="ch-head reveal">
    <span class="tile tile-sm tile-work">{% include icon.html name=ch.icon %}</span>
    <div><h2 id="ch-{{ forloop.index }}">{{ ch.title }}</h2><p>{{ ch.sub }}</p></div>
  </header>
  <div class="pf-grid ch-grid stagger">
  {%- for p in ch.projects %}
    <article class="card has-stat pf-card reveal">
      {% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to count=p.chart_opts.count on=p.chart_opts.on %}
      <span class="eyebrow">{{ p.meta }}</span>
      <h3><a class="card-link" href="{{ '/work/cases/' | append: p.id | downcase | append: '/' | relative_url }}">{{ p.title }}</a></h3>
      <p>{{ p.outcome }}</p>
      <span class="card-arrow">Read the case {% include icon.html name="arrow" %}</span>
    </article>
  {%- endfor %}
  </div>
</section>
{%- endfor %}

<div class="pf-before pf-ai reveal">
  <span class="tile tile-sm tile-ai">{% include icon.html name="stars" %}</span>
  <p><strong>Outside work, I build with AI too.</strong> <a href="{{ '/ai/how-this-site-was-built/' | relative_url }}">This site</a>, a <a href="{{ '/ai/how-i-ai/' | relative_url }}">monthly self-audit of how I use AI</a> and <a href="{{ '/ai/sukoon/' | relative_url }}">an app for home inspection reports</a>. <a href="{{ '/ai/' | relative_url }}">See everything I’m building</a>.</p>
</div>

<div class="pf-before reveal">
  <span class="tile tile-sm tile-about">{% include icon.html name="briefcase" %}</span>
  <p><strong>Before Uber: five years of consulting at NRI.</strong> Market entry and growth for Japanese companies in India and Asia. <a href="{{ '/work/portfolio/' | relative_url }}#company=NRI">See all 30 NRI projects</a>.</p>
</div>

<section class="grid grid-fit pf-more" aria-label="All projects and CV">
  <article class="card has-art reveal">
    {% include card-art.html name="poster-briefcase" hue="work" %}
    <span class="eyebrow">Every case</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}">All projects</a></h2>
    <p>Filter by company, market and theme.</p>
    <span class="card-arrow">Open the explorer {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card has-art reveal" id="cv">
    {% include card-art.html name="poster-cv" hue="about" %}
    <span class="eyebrow">Redacted · Nov 2026</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/cv/' | relative_url }}">CV</a></h2>
    <p>My roles and results, with exact figures left out.</p>
    <span class="card-arrow">Read it here {% include icon.html name="arrow" %}</span>
  </article>
</section>

<section class="pf-contact" aria-label="Contact">
  {% include contact.html %}
</section>

<p class="note pf-note">For AI agents: <a href="{{ '/llms.txt' | relative_url }}">llms.txt</a> · <a href="{{ '/work/cards.json' | relative_url }}">cards.json</a></p>
