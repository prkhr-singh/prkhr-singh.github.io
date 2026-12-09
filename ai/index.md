---
layout: default
title: Experiments with AI
permalink: /ai/
width: home
---
{%- comment -%}
  The list is built from _data/ai_experiments.yml (newest first). Add a new experiment there;
  the filter chips come from _data/ai_formats.yml and count themselves.
{%- endcomment -%}

<header class="page-head reveal">
  <span class="eyebrow">AI · {{ site.data.ai_experiments | size }} experiments</span>
  <h1>Experiments <span class="soft">with AI</span></h1>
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
  {%- assign summary = x.tagline | default: x.summary | markdownify | strip_html | strip -%}
  {%- if forloop.first %}
  <article class="featured reveal" data-format="{{ x.format }}">
    <div class="featured-art" aria-hidden="true">
      <span class="featured-icon">{% include icon.html name=fmt.icon %}</span>
      <span class="featured-badge">Latest</span>
    </div>
    <div class="featured-body">
      <span class="eyebrow"><span class="fmt">{% include icon.html name=fmt.icon %}{{ fmt.label }}</span> · {{ x.date }}{% if x.detail %} · {{ x.detail }}{% endif %}</span>
      <h2><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a></h2>
      <p>{{ summary }}</p>
      <span class="card-arrow">Open {% include icon.html name="arrow" %}</span>
    </div>
  </article>
  <div class="grid vf-tiles ai-grid stagger">
  {%- else %}
    {%- case x.format -%}{%- when "deck" -%}{%- assign art = "deck" -%}{%- when "tool" -%}{%- assign art = "insight" -%}{%- when "web" -%}{%- assign art = "grid" -%}{%- when "writing" -%}{%- assign art = "pen" -%}{%- else -%}{%- assign art = "doc" -%}{%- endcase -%}{%- if x.art -%}{%- assign art = x.art -%}{%- endif %}
    <article class="card has-art reveal" data-format="{{ x.format }}">
      {% include card-art.html name=art hue="ai" %}
      <span class="eyebrow"><span class="fmt">{% include icon.html name=fmt.icon %}{{ fmt.label }}</span> · {{ x.date | split: " " | last }}</span>
      <h2 class="card-title"><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
      <p>{{ summary }}</p>
    </article>
  {%- endif -%}
{%- endfor %}
  </div>
</div>
<p class="experiments-empty" hidden>Nothing here yet.</p>
