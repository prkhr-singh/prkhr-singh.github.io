---
layout: default
title: Things I’m building
permalink: /ai/
width: home
body_class: land-page gold-page
image: /assets/og/building.jpg
description: "Side projects built with AI, from idea to working version: Sukoon, After AI, How I AI and more experiments."
---
{%- comment -%}
  The gold field from home, told in full (STYLE_GUIDE.md, "The land pages"). One hill for each kind of
  work in _data/ai_groups.yml, a deeper gold each time. Its lead is the project with a `line`, with the same words as on home.
  The smaller projects of that kind stand beside it. Words and pictures: _data/ai_experiments.yml.
{%- endcomment %}

<header class="page-head">
  <span class="eyebrow">Building · {{ site.data.ai_experiments | size }} experiments</span>
  <h1>Things I’m <span class="soft">building</span></h1>
  <p class="lede">Problems I found myself and keep returning to, with AI doing the building.</p>
  {% include horizon.html sec="field" %}
</header>

<div class="field">
{%- for g in site.data.ai_groups %}
{%- assign items = site.data.ai_experiments | where: "group", g.key %}
{%- assign lead = items | where_exp: "x", "x.line" | first %}
{%- capture layer %}land-{{ forloop.index }}{% endcapture %}
<section class="plot plot-hill at-{{ forloop.index }}" id="{{ g.key }}" aria-labelledby="g-{{ g.key }}">
  {%- unless forloop.first %}{% include ridge.html name=layer bare=true %}{% endunless %}
  <h2 class="plot-kind" id="g-{{ g.key }}">{{ g.title }}</h2>
  <a class="plot-art" href="{{ lead.url | relative_url }}" tabindex="-1" aria-hidden="true">{% include card-art.html name=lead.poster hue="ai" %}</a>
  <div class="plot-lead">
    <span class="object-name">{{ lead.name }}</span>
    <p class="plot-context">{{ lead.context }}</p>
    <h3><a href="{{ lead.url | relative_url }}">{{ lead.ask }}</a></h3>
    <p>{{ lead.line }}</p>
  </div>
  <ul class="plot-more">
    {%- for p in lead.parts %}
    <li><a href="{{ p.url | relative_url }}">{% include card-art.html name=p.poster hue="ai" %}<span class="object-name">{{ p.name }}</span><h3>{{ p.does }}</h3></a></li>
    {%- endfor %}
    {%- for x in items %}{% if x.url != lead.url %}
    <li><a href="{{ x.url | relative_url }}">{% include card-art.html name=x.poster hue="ai" %}<span class="object-name">{{ x.name }}</span><h3>{{ x.does }}</h3></a></li>
    {%- endif %}{% endfor %}
  </ul>
</section>
{%- endfor %}
</div>
