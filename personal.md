---
layout: default
title: Personal pursuits
permalink: /personal/
width: home
body_class: land-page life-page
image: /assets/og/personal.jpg
description: "Travel, hikes, fitness and reading: what Prakhar Singh does outside work."
---
{%- assign hike_count = 0 -%}{%- assign hike_km = 0 -%}
{%- for trip in site.data.hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- for t in trip.trails -%}{%- assign hike_km = hike_km | plus: t.km -%}{%- endfor -%}{%- endfor -%}
{%- assign trips = site.data.hikes | reverse -%}
{%- assign photos = "mountains/fuji-through-a-torii-mount-fuji,activities/balloons-lighting-up-cappadocia,architecture/golden-temple-at-night-amritsar" | split: "," -%}

<header class="page-head">
  <span class="eyebrow">Personal</span>
  <h1>Personal <span class="soft">pursuits</span></h1>
  <p class="lede">What I do outside work: travel, trails, books and training.</p>
  {% include horizon.html sec="personal" %}
</header>

<div class="vista-in">
  <img src="{{ '/assets/img/travel/water/milford-sound-fiordland-1600.webp' | relative_url }}" srcset="{{ '/assets/img/travel/water/milford-sound-fiordland-1000.webp' | relative_url }} 1000w, {{ '/assets/img/travel/water/milford-sound-fiordland-1600.webp' | relative_url }} 1600w" sizes="100vw" alt="Milford Sound in Fiordland, New Zealand, from the water">
  {%- assign shot = site.data.travel_photos.photos | where: "file", "milford-sound-fiordland" | first %}
  <p class="photo-note">{{ shot.title }}<span>, {{ shot.place }}</span> · {{ shot.date }}</p>
  <svg class="vista-top" viewBox="0 0 1440 60" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><path d="M0 24.0C115 18.7 230 5.1 346 8.0C470 11.1 595 41.0 720 42.0C845 43.0 970 15.0 1094 14.0C1210 13.0 1325 28.7 1440 36.0V0H0Z"/></svg>
  <svg class="vista-foot" viewBox="0 0 1440 120" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 56.0C86 43.3 173 17.4 259 18.0C365 18.7 470 61.3 576 60.0C682 58.7 787 12.2 893 10.0C979 8.2 1066 46.4 1152 48.0C1248 49.8 1344 29.3 1440 20.0V120H0Z"/></svg>
</div>

<div class="field">
<section class="plot plot-hill at-1">
  <a class="plot-art" href="{{ '/personal/travel-photography/' | relative_url }}" tabindex="-1" aria-hidden="true">{% include card-art.html name="poster-globe" hue="personal" %}</a>
  <div class="plot-lead">
    <span class="object-name">Travel and photography</span>
    <h2><a href="{{ '/personal/travel-photography/' | relative_url }}">{{ site.data.travel_countries.size }} countries</a></h2>
    <p>{{ site.data.travel_places.size }} places on one map, and {{ site.data.travel_photos.photos.size }} favourite photos.</p>
  </div>
  <div class="life-photos" aria-hidden="true">
    {%- for m in photos %}
    <img src="{{ '/assets/img/travel/' | append: m | append: '-600.webp' | relative_url }}" alt="" loading="lazy" decoding="async">
    {%- endfor %}
  </div>
</section>
<section class="plot plot-hill at-2">
  {% include ridge.html name="land-2" bare=true %}
  <a class="plot-art" href="{{ '/personal/hikes/' | relative_url }}" tabindex="-1" aria-hidden="true">{% include card-art.html name="poster-hike" hue="personal" %}</a>
  <div class="plot-lead">
    <span class="object-name">Hikes</span>
    <h2><a href="{{ '/personal/hikes/' | relative_url }}">{{ hike_count }} trails</a></h2>
    <p>{{ hike_km | round }} km on foot, from Melbourne river loops to New Zealand.</p>
  </div>
  <ul class="life-list">
    {%- for t in trips limit: 3 %}
    <li><b>{{ t.title }}</b><span>{{ t.when }}</span></li>
    {%- endfor %}
  </ul>
</section>
<section class="plot plot-hill at-3">
  {% include ridge.html name="land-3" bare=true %}
  <a class="plot-art" href="{{ '/personal/consumption/' | relative_url }}" tabindex="-1" aria-hidden="true">{% include card-art.html name="poster-read" hue="personal" %}</a>
  <div class="plot-lead">
    <span class="object-name">Reading and listening</span>
    <h2><a href="{{ '/personal/consumption/' | relative_url }}">{{ site.data.consumption.books.size }} books I recommend</a></h2>
    <p>Mostly as audio and always long-form, with the podcasts and columns I follow.</p>
  </div>
  <ul class="life-list">
    {%- for b in site.data.consumption.books limit: 3 %}
    <li><b>{{ b.title }}</b><span>{{ b.author }}</span></li>
    {%- endfor %}
  </ul>
</section>
<section class="plot plot-hill at-4">
  {% include ridge.html name="land-4" bare=true %}
  <a class="plot-art" href="{{ '/personal/fitness/' | relative_url }}" tabindex="-1" aria-hidden="true">{% include card-art.html name="poster-run" hue="personal" %}</a>
  <div class="plot-lead">
    <span class="object-name">Fitness</span>
    <h2><a href="{{ '/personal/fitness/' | relative_url }}">Training for a long healthspan</a></h2>
    <p>Zone-2 cardio, strength and yoga each week.</p>
  </div>
  <ul class="life-list">
    <li><b>Zone-2 cardio</b><span>120 min a week</span></li>
    <li><b>Strength</b><span>2 sessions</span></li>
    <li><b>Yoga</b><span>2 sessions</span></li>
  </ul>
</section>
{%- if site.posts.size > 0 %}
<section class="plot plot-hill at-5">
  {% include ridge.html name="land-5" bare=true %}
  <a class="plot-art" href="{{ '/writing/' | relative_url }}" tabindex="-1" aria-hidden="true">{% include card-art.html name="poster-write" hue="personal" %}</a>
  <div class="plot-lead">
    <span class="object-name">Writing</span>
    <h2><a href="{{ '/writing/' | relative_url }}">Essays and notes</a></h2>
  </div>
  <ul class="life-list">
    {%- for p in site.posts limit: 3 %}
    <li><b>{{ p.title }}</b><span>{{ p.date | date: "%B %Y" }}</span></li>
    {%- endfor %}
  </ul>
</section>
{%- endif %}
</div>
