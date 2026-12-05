---
layout: default
title: Personal Pursuits
permalink: /personal/
width: home
---
{%- assign hike_count = 0 -%}{%- for trip in site.data.hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- endfor -%}

<header class="page-head reveal">
  <span class="eyebrow">Personal</span>
  <h1>Personal pursuits</h1>
  <p class="lede">A hub for things outside work: brief intros here, with details on their own pages.</p>
</header>

<div class="grid pursuits stagger">
  <article class="card reveal">
    <span class="tile tile-personal">{% include icon.html name="globe" %}</span>
    <span class="eyebrow">An evolving atlas · {{ site.data.travel_places | size }} places</span>
    <h2><a class="card-link" href="{{ '/personal/travel-photography/' | relative_url }}">Travel &amp; Photography</a></h2>
    <p>Quick trip logs and selected photo sets; a lightweight place to remember routes and moments.</p>
    <span class="card-arrow">Open the map {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card reveal">
    <span class="tile tile-personal">{% include icon.html name="hiking" %}</span>
    <span class="eyebrow">{{ hike_count }} trails · {{ site.data.hikes | size }} trips</span>
    <h2><a class="card-link" href="{{ '/personal/hikes/' | relative_url }}">Hikes</a></h2>
    <p>Every trail I have completed, on one map and grouped into trips, from Melbourne river loops to the Hooker Valley.</p>
    <span class="card-arrow">See the trails {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card reveal">
    <span class="tile tile-personal">{% include icon.html name="heart" %}</span>
    <span class="eyebrow">Routines</span>
    <h2><a class="card-link" href="{{ '/personal/fitness/' | relative_url }}">Fitness</a></h2>
    <p>Cycling and fitness logs focused on simple routines and consistency.</p>
    <span class="card-arrow">Read {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card reveal">
    <span class="tile tile-personal">{% include icon.html name="pen" %}</span>
    <span class="eyebrow">Archive</span>
    <h2><a class="card-link" href="{{ '/writing/' | relative_url }}">Writing</a></h2>
    <p>Short essays and notes on work, tools, and ideas. Collected in an archive.</p>
    <span class="card-arrow">Read {% include icon.html name="arrow" %}</span>
  </article>
  <article class="card reveal">
    <span class="tile tile-personal">{% include icon.html name="book" %}</span>
    <span class="eyebrow">Books · podcasts · columns</span>
    <h2><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">Consumption</a></h2>
    <p>What I read, listen to and watch, mostly by ear: audiobooks, long-form podcasts, columnists and newsletters.</p>
    <span class="card-arrow">Browse {% include icon.html name="arrow" %}</span>
  </article>
</div>

<p class="note reveal" style="margin-top: 2.5rem">If you’re after work highlights, see the <a href="{{ '/work/' | relative_url }}">Work</a> page.</p>
