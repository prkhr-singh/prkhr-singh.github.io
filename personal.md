---
layout: default
title: Personal pursuits
permalink: /personal/
width: home
image: /assets/og/personal.jpg
description: "Travel, hikes, fitness and reading: what Prakhar Singh does outside work."
---
{%- assign hike_count = 0 -%}{%- for trip in site.data.hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- endfor -%}

<header class="page-head">
  <span class="eyebrow">Personal</span>
  <h1>Personal <span class="soft">pursuits</span></h1>
  {% include horizon.html sec="personal" %}
</header>

{%- assign mosaic = "mountains/fuji-through-a-torii-mount-fuji,activities/balloons-lighting-up-cappadocia,architecture/golden-temple-at-night-amritsar" | split: "," %}
<div class="grid pursuits vf-tiles stagger">
  <article class="card has-art vf-feature reveal">
    <div class="vf-mosaic" aria-hidden="true">
      {%- for m in mosaic %}
      <img src="{{ '/assets/img/travel/' | append: m | append: '-600.webp' | relative_url }}" alt="" loading="lazy" decoding="async">
      {%- endfor %}
    </div>
    <span class="eyebrow">{{ site.data.travel_places | size }} places · {{ site.data.travel_photos.photos | size }} photos</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/personal/travel-photography/' | relative_url }}">Travel &amp; photography</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="poster-hike" hue="personal" %}
    <span class="eyebrow">{{ hike_count }} trails · {{ site.data.hikes | size }} trips</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/personal/hikes/' | relative_url }}">Hikes</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="poster-run" hue="personal" %}
    <span class="eyebrow">Routines</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/personal/fitness/' | relative_url }}">Fitness</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="poster-read" hue="personal" %}
    <span class="eyebrow">Books · podcasts · columns</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">Reading and listening</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  {%- comment -%} Writing returns here once there are at least two posts (STYLE_GUIDE.md: cut by default). {%- endcomment -%}
  {%- if site.posts.size >= 2 %}
  <article class="card has-art reveal">
    {% include card-art.html name="poster-write" hue="personal" %}
    <span class="eyebrow">Essays &amp; notes</span>
    <h2 class="card-title"><a class="card-link" href="{{ '/writing/' | relative_url }}">Writing</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  {%- endif %}
</div>
