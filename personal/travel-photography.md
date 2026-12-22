---
layout: default
title: Travel & photography
permalink: /personal/travel-photography/
travel_map_page: true
image: /assets/og/travel.jpg
description: "Every place Prakhar Singh has been, on one dotted world map, with a gallery of travel photos."
---
{% comment %}
To add places: append entries to _data/travel_places.json (name, country code, lat, lon, approximate).
For a new country, also add it to _data/travel_countries.yml. Counts, filters and lists update automatically.
{% endcomment %}
{% assign travel_places = site.data.travel_places %}
{% assign travel_countries = site.data.travel_countries %}
{% assign travel_approx = travel_places | where: "approximate", true %}

<div class="travel-page">
  <header class="page-head">
    <span class="eyebrow">Personal</span>
    <h1>Travel &amp; photography</h1>
    <p class="lede">Every place in my photo library on one map, and a hundred favourite photos.</p>
    {% include horizon.html sec="personal" %}
  </header>

  <div class="travel-stats" aria-label="Map summary">
    <div><strong>{{ travel_places.size }}</strong><span>place labels</span></div>
    <div><strong>{{ travel_countries.size }}</strong><span>countries &amp; territories</span></div>
    <a href="#photos"><strong>{{ site.data.travel_photos.photos.size }}</strong><span>selected photos</span></a>
  </div>

  <figure class="travel-dotmap">
    {% include travel-dotmap.html %}
    <figcaption><span><i class="dotmap-key dotmap-key-country"></i>Countries I've photographed</span><span><i class="dotmap-key"></i>Places in my photo library</span></figcaption>
  </figure>

  <details class="travel-destinations" id="destinations">
    <summary class="button secondary"><span class="when-closed">View all destinations</span><span class="when-open">Hide destinations</span>{% include icon.html name="arrow" %}</summary>
    <div class="travel-destinations-body">
      <div class="travel-list-heading">
        <h2>Places in my photo library</h2>
        <p id="travel-visible-count">{{ travel_places.size }} labels</p>
      </div>
      <p class="travel-list-intro">This mirrors the Places view, last refreshed on 13 November 2026. Google Photos can include overlapping labels for the same area. For {{ travel_approx.size }} smaller or ambiguous labels, the map uses an approximate nearby location, marked ≈ in the list.</p>
      <label class="travel-search-label" for="travel-place-search">Find a place</label>
      <input id="travel-place-search" type="search" placeholder="Search all {{ travel_places.size }} places" autocomplete="off">

      <div class="travel-regions" id="travel-regions">
        {% for country in travel_countries %}
          {% assign region_places = travel_places | where: "country", country.code %}
          <details class="travel-region" data-country="{{ country.code }}">
            <summary><span>{{ country.name }}</span><span>{{ region_places.size }} {% if region_places.size == 1 %}place{% else %}places{% endif %}</span></summary>
            <ul>
              {% for place in region_places %}
                <li data-place-name="{{ place.name | downcase | escape }}">{{ place.name | escape }}{% if place.approximate %}<span class="travel-approx" title="Approximate map position" aria-label="Approximate map position">≈</span>{% endif %}</li>
              {% endfor %}
            </ul>
          </details>
        {% endfor %}
      </div>
    </div>
  </details>

  {% include travel-gallery.html %}

  <p class="travel-sources">Place names: my Google Photos Places view. Map positions: <a href="https://www.geonames.org/">GeoNames</a>, approximate where a label was ambiguous. Land and borders: <a href="https://www.naturalearthdata.com/">Natural Earth</a>. <a href="{{ '/assets/data/travel-places.txt' | relative_url }}">Download the complete list as text</a>.</p>
</div>
<script defer src="{{ '/assets/js/travel-map.js' | relative_url }}"></script>
<script defer src="{{ '/assets/js/travel-gallery.js' | relative_url }}"></script>
