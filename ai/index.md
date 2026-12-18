---
layout: default
title: Things I’m building
permalink: /ai/
width: home
image: /assets/og/building.jpg
description: "Side projects built with AI, from idea to working version: Sukoon, After AI, How I AI and more experiments."
---
{%- comment -%}
  The list is built from _data/ai_experiments.yml (newest first). Add a new experiment there;
  the filter chips come from _data/ai_formats.yml and count themselves.
{%- endcomment -%}

<header class="page-head reveal">
  <span class="eyebrow">Building · {{ site.data.ai_experiments | size }} experiments</span>
  <h1>Things I’m <span class="soft">building</span></h1>
  <p class="lede">Real problems I gave AI, and what came of it.</p>
</header>

<div class="filters" data-filters role="group" aria-label="Filter experiments by format">
  <button class="chip" type="button" data-filter="all" aria-pressed="true">{% include icon.html name="list" %}All<span class="count">{{ site.data.ai_experiments | size }}</span></button>
  {%- for f in site.data.ai_formats -%}
  {%- assign n = site.data.ai_experiments | where: "format", f.key | size -%}
  {%- if n > 0 %}
  <button class="chip" type="button" data-filter="{{ f.key }}" aria-pressed="false">{% include icon.html name=f.icon %}{{ f.plural }}<span class="count">{{ n }}</span></button>
  {%- endif -%}
  {%- endfor %}
</div>

<div class="experiments">
{%- for x in site.data.ai_experiments -%}
  {%- assign fmt = site.data.ai_formats | where: "key", x.format | first -%}
  {%- assign summary = x.tagline -%}
  {%- if forloop.first %}
  <article class="featured reveal" data-format="{{ x.format }}">
    <div class="featured-art">{% include card-art.html name=x.poster hue="ai" %}</div>
    <div class="featured-body">
      <span class="eyebrow">{{ fmt.label }} · {{ x.date }}{% if x.detail %} · {{ x.detail }}{% endif %}</span>
      <h2><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a></h2>
      <p>{{ summary }}</p>
      <span class="card-arrow">Open {% include icon.html name="arrow" %}</span>
    </div>
  </article>
  <div class="grid vf-tiles ai-grid stagger">
  {%- else %}
    <article class="card has-art reveal" data-format="{{ x.format }}">
      {% include card-art.html name=x.poster hue="ai" %}
      <span class="eyebrow">{{ fmt.label }} · {{ x.date | split: " " | last }}</span>
      <h2 class="card-title"><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
      <p>{{ summary }}</p>
    </article>
  {%- endif -%}
{%- endfor %}
  </div>
</div>
<p class="experiments-empty" hidden>Nothing here yet.</p>
