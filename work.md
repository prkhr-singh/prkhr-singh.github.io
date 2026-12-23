---
layout: default
title: Work
permalink: /work/
width: home
image: /assets/og/work.jpg
description: "Strategy and operations work at Uber and NRI: regional growth, answering a rival, AI-built analytics, a first price rise and a launch."
---
{%- assign stories = site.data.work_featured -%}
{%- assign cv = '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=2' | relative_url -%}

<header class="page-head">
  <span class="eyebrow">Work</span>
  <h1>Selected <span class="soft">work</span></h1>
  <p class="lede">I turn ambiguous problems into decisions, then run them across teams.</p>
  <div class="button-row">
    <a class="button" href="{{ cv }}" target="_blank" rel="noopener">Download my CV {% include icon.html name="download" %}</a>
    <a class="button secondary" href="mailto:{{ site.author.email }}">Email me</a>
  </div>
  {% include horizon.html sec="work" %}
</header>

<ol class="pf-path" aria-label="Career path">
  <li><span class="tile tile-xs tile-about">{% include icon.html name="school" %}</span><span><strong>IIT Bombay</strong><small>B.Tech · 2011–15</small></span></li>
  <li><span class="tile tile-xs tile-about">{% include icon.html name="briefcase" %}</span><span><strong>Management consulting</strong><small>Senior Consultant · NRI · 2018–23</small></span></li>
  <li><span class="tile tile-xs tile-work">{% include icon.html name="globe" %}</span><span><strong>Strategy, Planning and Operations</strong><small>Uber · 2023–</small></span></li>
</ol>

<section class="stories stagger" aria-label="Selected work">
{%- for s in stories %}
  <article class="card has-stat story reveal">
    {% include stat-band.html value=s.stat label=s.stat_label chart=s.chart from=s.chart_opts.from to=s.chart_opts.to count=s.chart_opts.count on=s.chart_opts.on %}
    <div class="story-body">
      <span class="eyebrow">{{ s.meta }}</span>
      <h2><a class="card-link" href="{{ '/work/cases/' | append: s.slug | append: '/' | relative_url }}">{{ s.hook | default: s.title }}</a></h2>
      {%- if s.question %}
      <p class="story-ask">{{ s.question }}</p>
      {%- endif %}
      <p>{{ s.line }}</p>
      {%- if s.also %}
      <p>{{ s.also }}</p>
      {%- endif %}
      <p class="story-part"><strong>My part</strong> {{ s.part }}</p>
      {%- assign strengths = s.steps | map: "strength" %}
      {%- assign skills = s.skills | default: strengths %}
      <p class="story-skills">{% for k in skills %}<span>{{ k }}{% unless forloop.last %} ·{% endunless %}</span> {% endfor %}</p>
      <span class="card-arrow">Read the story {% include icon.html name="arrow" %}</span>
    </div>
  </article>
{%- endfor %}
</section>

<div class="pf-before pf-ai reveal">
  <span class="tile tile-sm tile-ai">{% include icon.html name="stars" %}</span>
  <p><strong>Outside work, I build with AI too.</strong> <a href="{{ '/ai/how-this-site-was-built/' | relative_url }}">This site</a>, a <a href="{{ '/ai/how-i-ai/' | relative_url }}">monthly self-audit of how I use AI</a> and <a href="{{ '/ai/sukoon/' | relative_url }}">an app for home inspection reports</a>. <a href="{{ '/ai/' | relative_url }}">See everything I’m building</a>.</p>
</div>

<section class="grid grid-fit pf-more" aria-label="All projects and CV">
  <article class="card has-art reveal">
    {% include card-art.html name="poster-briefcase" hue="work" %}
    <span class="eyebrow">Every case</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}">All projects</a></h2>
    <p>All 67 cases, 30 of them from NRI. Filter by company, market and theme.</p>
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

<p class="note pf-note">For AI agents: <a href="{{ '/llms.txt' | relative_url }}">llms.txt</a> · <a href="{{ '/work/cards.json' | relative_url }}">cards.json</a></p>
