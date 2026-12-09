---
layout: default
title: Personal Pursuits
permalink: /personal/
width: home
---
{%- assign hike_count = 0 -%}{%- for trip in site.data.hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- endfor -%}

<header class="page-head reveal">
  <span class="eyebrow">Personal</span>
  <h1>Personal <span class="soft">pursuits</span></h1>
</header>

{%- assign mosaic = "mountains/fuji-through-a-torii-mount-fuji,activities/balloons-lighting-up-cappadocia,architecture/golden-temple-at-night-amritsar,water/that-wanaka-tree" | split: "," %}
<div class="grid pursuits vf-tiles stagger">
  <article class="card has-art vf-feature reveal">
    <div class="vf-mosaic" aria-hidden="true">
      {%- for m in mosaic %}
      <img src="{{ '/assets/img/travel/' | append: m | append: '-600.webp' | relative_url }}" alt="" loading="lazy" decoding="async">
      {%- endfor %}
    </div>
    <span class="eyebrow">{{ site.data.travel_places | size }} places · {{ site.data.travel_photos.photos | size }} photos</span>
    <h2 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="globe" %}</span><a class="card-link" href="{{ '/personal/travel-photography/' | relative_url }}">Travel &amp; Photography</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="trail" hue="personal" %}
    <span class="eyebrow">{{ hike_count }} trails · {{ site.data.hikes | size }} trips</span>
    <h2 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="hiking" %}</span><a class="card-link" href="{{ '/personal/hikes/' | relative_url }}">Hikes</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="pulse" hue="personal" %}
    <span class="eyebrow">Routines</span>
    <h2 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="heart" %}</span><a class="card-link" href="{{ '/personal/fitness/' | relative_url }}">Fitness</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="pen" hue="personal" %}
    <span class="eyebrow">Essays &amp; notes</span>
    <h2 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="pen" %}</span><a class="card-link" href="{{ '/writing/' | relative_url }}">Writing</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
  <article class="card has-art reveal">
    {% include card-art.html name="books" hue="personal" %}
    <span class="eyebrow">Books · podcasts · columns</span>
    <h2 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="book" %}</span><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">Consumption</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h2>
  </article>
</div>
