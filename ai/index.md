---
layout: default
title: Things I’m building
permalink: /ai/
width: home
image: /assets/og/building.jpg
description: "Side projects built with AI, from idea to working version: Sukoon, After AI, How I AI and more experiments."
---
{%- comment -%}
  Built from _data/ai_experiments.yml (newest first), shown in the sections listed in
  _data/ai_groups.yml. Each experiment names its section with `group`. Entries with
  `feature: true` get the wide card at the top of their section, the rest sit below as
  small cards. Add a new experiment to ai_experiments.yml and give it a group.
{%- endcomment %}

<header class="page-head">
  <span class="eyebrow">Building · {{ site.data.ai_experiments | size }} experiments</span>
  <h1>Things I’m <span class="soft">building</span></h1>
  <p class="lede">Real problems I gave AI, and what came of it.</p>
  {% include horizon.html sec="ai" %}
</header>

{%- for g in site.data.ai_groups %}
{%- assign items = site.data.ai_experiments | where: "group", g.key %}
{%- if items.size > 0 %}
<section class="ch ai-group" id="{{ g.key }}" aria-labelledby="g-{{ g.key }}">
  <header class="ch-head reveal">
    <span class="tile tile-sm tile-ai">{% include icon.html name=g.icon %}</span>
    <div><h2 id="g-{{ g.key }}">{{ g.title }}</h2><p>{{ g.intro }}</p></div>
  </header>
  {%- assign sorted = items | where: "feature", true | concat: items | uniq %}
  <div class="grid vf-tiles ai-grid ai-set stagger">
  {%- for x in sorted %}
  {%- assign fmt = site.data.ai_formats | where: "key", x.format | first %}
  {%- if x.feature %}
    <article class="card has-art ai-feature reveal">
      {% include card-art.html name=x.poster hue="ai" %}
      <span class="eyebrow">{{ fmt.label }} · {{ x.date }}{% if x.detail %} · {{ x.detail }}{% endif %}</span>
      <h3 class="card-title"><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
      <p>{{ x.tagline }}</p>
    </article>
  {%- else %}
    <article class="card has-art reveal">
      {% include card-art.html name=x.poster hue="ai" %}
      <span class="eyebrow">{{ fmt.label }} · {{ x.date | split: " " | last }}</span>
      <h3 class="card-title"><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
      <p>{{ x.tagline }}</p>
    </article>
  {%- endif %}
  {%- endfor %}
  </div>
</section>
{%- endif %}
{%- endfor %}
