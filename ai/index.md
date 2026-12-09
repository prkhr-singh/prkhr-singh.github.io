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
  <p class="lede">I tend to understand a new technology by giving it a real problem. These are a few cases where I used AI to make sense of decisions I was actually facing—not demos built in search of a use.</p>
</header>

<p class="note reveal" style="max-width: 44rem">The original tools contain personal information and keep changing as the decisions change. So this is a portfolio of what became possible, how I approached it, and what I learnt along the way. The dates are also a useful record of how my use of AI is changing.</p>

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
  {%- assign summary = x.summary | markdownify | remove: '<p>' | remove: '</p>' | strip -%}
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
  <ol class="rows stagger" reversed>
  {%- else %}
    <li class="row reveal" data-format="{{ x.format }}">
      <div class="row-meta">
        <span class="fmt">{% include icon.html name=fmt.icon %}{{ fmt.label }}</span>
        <time>{{ x.date }}</time>
      </div>
      <div class="row-body">
        <h2><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a></h2>
        <p>{{ summary }}</p>
      </div>
      {% include icon.html name="arrow" %}
    </li>
  {%- endif -%}
{%- endfor %}
  </ol>
</div>
<p class="experiments-empty" hidden>Nothing here yet.</p>
