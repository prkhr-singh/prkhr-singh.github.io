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
  <h1>Experiments with AI</h1>
  <p class="lede">I tend to understand a new technology by giving it a real problem. These are a few cases where I used AI to make sense of decisions I was actually facing—not demos built in search of a use.</p>
</header>

<p class="note reveal" style="max-width: 44rem">The original tools contain personal information and keep changing as the decisions change. So this is a portfolio of what became possible, how I approached it, and what I learnt along the way. The dates are also a useful record of how my use of AI is changing.</p>

<div class="filters" data-filters role="group" aria-label="Filter experiments by format">
  <button class="chip" type="button" data-filter="all" aria-pressed="true">All<span class="count">{{ site.data.ai_experiments | size }}</span></button>
  {%- for f in site.data.ai_formats -%}
  {%- assign n = site.data.ai_experiments | where: "format", f.key | size -%}
  {%- if n > 0 %}
  <button class="chip" type="button" data-filter="{{ f.key }}" aria-pressed="false">{{ f.plural }}<span class="count">{{ n }}</span></button>
  {%- endif -%}
  {%- endfor %}
</div>

<div class="experiments grid-2 grid stagger">
{%- for x in site.data.ai_experiments -%}
  {%- assign fmt = site.data.ai_formats | where: "key", x.format | first %}
  <article class="card experiment-card reveal" data-format="{{ x.format }}">
    <span class="eyebrow">{{ x.date }} · {{ fmt.label }}{% if x.detail %} · {{ x.detail }}{% endif %}</span>
    <h2><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a></h2>
    <p>{{ x.summary | markdownify | remove: '<p>' | remove: '</p>' | strip }}</p>
    <span class="card-arrow">Open {% include icon.html name="arrow" %}</span>
  </article>
{%- endfor %}
</div>
<p class="experiments-empty" hidden>Nothing here yet.</p>
