---
layout: home
title: Prakhar Singh
image: /assets/og/home.jpg
description: "Prakhar Singh turns ambiguous problems into clear strategy, backed by data and real conversations. Work, side projects built with AI, and travel."
---
{%- comment -%}
  Home page (Dec 2026): tabs on the left (_includes/home-nav.html), and one story told
  in six rows of cards that scroll sideways: Work (two rows), Building, About, Personal,
  then contact. The hero sits on top of the first Work row, so the claim is followed by proof
  (recruiter-first order, Dec 2026). Each row proves part of the hero line. Every card starts with a band of the
  same height in its section's hue (figure, icon, illustration or photo).
  Content comes from _data/ (home.yml, work_featured.yml, ai_experiments.yml,
  ai_formats.yml, hikes.json, travel_*.yml, consumption.yml) and links to the pages
  that hold the full detail. Layout: _layouts/home.html; styles: assets/css/home.css.
{%- endcomment -%}
{%- assign home = site.data.home -%}
{%- capture arrow -%}{% include icon.html name="arrow" %}{%- endcapture -%}
{%- capture rail_ctl -%}
  <div class="h-rail-ctl" hidden>
    <button type="button" data-dir="-1" aria-label="Previous cards">{{ arrow }}</button>
    <button type="button" data-dir="1" aria-label="Next cards">{{ arrow }}</button>
  </div>
{%- endcapture -%}

{%- comment -%} ===== Work: two rows, two chapters of work_featured.yml each ===== {%- endcomment %}
{%- assign chapters = site.data.work_featured -%}
{%- for row in home.work_rows %}
<section class="h-pane" id="work-{{ row.key }}" data-sec="work" data-label="Work · {{ row.short }}" aria-labelledby="work-{{ row.key }}-heading">
  {%- if forloop.first %}
  <header class="h-head h-intro">
    <div class="h-hello">
      <img src="{{ '/assets/portrait-240.webp' | relative_url }}" alt="Portrait of Prakhar Singh" width="400" height="400" fetchpriority="high">
      <div>
        <span class="eyebrow h-role">{{ home.hero_role }}</span>
        <h1 id="hero-heading">Hi, I’m Prakhar. <span class="soft">I turn ambiguous problems into clear strategy, backed by data and real conversations.</span></h1>
      </div>
    </div>
  </header>
  {%- endif %}
  <header class="h-head reveal">
    <span class="eyebrow">Work · {{ row.eyebrow }}</span>
    <h2 id="work-{{ row.key }}-heading" class="h-title"><span class="tile tile-sm tile-work">{% include icon.html name="briefcase" %}</span>{{ row.title }}</h2>
    <p class="lede">{{ row.lead }}</p>
    {%- if forloop.first %}
    <dl class="h-meta">
      <div><dt>NRI · 2018–23</dt><dd>Consulting</dd></div>
      <div><dt>Uber Eats ANZ · 2023–26</dt><dd>Marketplace strategy</dd></div>
      <div><dt>Uber APAC · 2026–</dt><dd>Regional consumer strategy</dd></div>
      <div><dt>Nov 2026</dt><dd><a href="{{ '/cv/' | relative_url }}">My CV {{ arrow }}</a></dd></div>
    </dl>
    {%- endif %}
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="{{ row.short }}: cases">
      {%- for n in row.chapters %}
      {%- assign ch = chapters[n] -%}
      {%- assign label = row.labels[forloop.index0] %}
      {%- for p in ch.projects %}
      <article class="card has-stat h-card">
        {% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to count=p.chart_opts.count on=p.chart_opts.on %}
        <span class="eyebrow">{{ label }} · {{ p.meta | remove: "Featured · " | split: " · " | first }}</span>
        <h3><a class="card-link" href="{{ '/work/cases/' | append: p.id | downcase | append: '/' | relative_url }}">{{ p.title }}</a></h3>
        <p>{{ p.outcome }}</p>
        <span class="card-arrow">Read the case {{ arrow }}</span>
      </article>
      {%- endfor %}
      {%- endfor %}
      {%- if forloop.last %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="poster-briefcase" hue="work" %}
        <span class="eyebrow">67 cases</span>
        <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}">All projects</a></h3>
        <p>Filter by company, market and theme.</p>
        <span class="card-arrow">See them all {{ arrow }}</span>
      </article>
      {%- endif %}
    </div>
    {{ rail_ctl }}
  </div>
</section>
{%- endfor %}

{%- comment -%} ===== Things I'm building: one row from home.yml `building` ===== {%- endcomment %}
{%- assign experiments = site.data.ai_experiments %}
<section class="h-pane" id="build" data-sec="ai" data-label="Things I’m building" aria-labelledby="build-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Things I’m building</span>
    <h2 id="build-heading" class="h-title"><span class="tile tile-sm tile-ai">{% include icon.html name="stars" %}</span>{{ home.building_title }}</h2>
    <p class="lede">{{ home.building_lead }}</p>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Things I’m building">
      {%- for c in home.building %}
      <article class="card has-art h-card">
        {% include card-art.html name=c.art hue="ai" %}
        <span class="eyebrow">{{ c.eyebrow }}</span>
        <h3><a class="card-link" href="{{ c.url | relative_url }}">{{ c.title }}</a></h3>
        <p>{{ c.text }}</p>
        <span class="card-arrow">See the project {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="poster-flask" hue="ai" %}
        <span class="eyebrow">{{ experiments.size }} experiments</span>
        <h3><a class="card-link" href="{{ '/ai/' | relative_url }}">All experiments</a></h3>
        <p>Filter by format: tools, decks and essays.</p>
        <span class="card-arrow">See them all {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

{%- comment -%} ===== About me: one row, about.md in four chapters ===== {%- endcomment %}
<section class="h-pane" id="about" data-sec="about" data-label="About me" aria-labelledby="about-heading">
  <header class="h-head reveal">
    <span class="eyebrow">About me</span>
    <h2 id="about-heading" class="h-title"><span class="tile tile-sm tile-about">{% include icon.html name="person" %}</span>{{ home.about_title }}</h2>
    <p class="lede">{{ home.about_lead }}</p>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="My path, in four chapters">
      {%- for c in home.about_chapters %}
      <article class="card has-art h-card">
        {% include card-art.html name=c.art hue="about" %}
        <span class="eyebrow">Chapter {{ forloop.index }} · {{ c.years }}</span>
        <h3><a class="card-link" href="{{ '/about/' | relative_url }}">{{ c.title }}</a></h3>
        <ol class="h-steps">
          {%- for m in c.milestones %}
          <li><span>{{ m.year }}</span>{{ m.title }}</li>
          {%- endfor %}
        </ol>
        <span class="card-arrow">Read the chapter {{ arrow }}</span>
      </article>
      {%- endfor %}
    </div>
    {{ rail_ctl }}
  </div>
</section>

{%- comment -%} ===== Personal: one row for travel, hikes, fitness, reading and writing ===== {%- endcomment %}
{%- assign places = site.data.travel_places -%}
{%- assign countries = site.data.travel_countries -%}
{%- assign cover = site.data.travel_photos.photos | where: "highlight", true | first -%}
{%- assign hikes = site.data.hikes -%}
{%- assign hike_count = 0 -%}{%- for trip in hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- endfor -%}
{%- assign latest_book = site.data.consumption.books | first %}
<section class="h-pane" id="personal" data-sec="personal" data-label="Personal" aria-labelledby="personal-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Personal</span>
    <h2 id="personal-heading" class="h-title"><span class="tile tile-sm tile-personal">{% include icon.html name="compass" %}</span>{{ home.personal_title }}</h2>
    <p class="lede">{{ home.personal_lead }}</p>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Travel, hikes, fitness and reading">
      <article class="card has-stat h-card">
        <div class="stat-band h-photo tile-personal"><img src="{{ '/assets/img/travel/' | append: cover.category | append: '/' | append: cover.file | append: '-600.webp' | relative_url }}" alt="{{ cover.title }}, {{ cover.place }}" loading="lazy" decoding="async"></div>
        <span class="eyebrow">{{ countries.size }} countries · {{ places.size }} places</span>
        <h3><a class="card-link" href="{{ '/personal/travel-photography/' | relative_url }}">Travel &amp; photography</a></h3>
        <p>Every place I’ve been, on one map.</p>
        <span class="card-arrow">Open the map {{ arrow }}</span>
      </article>
      <article class="card has-art h-card">
        {% include card-art.html name="poster-hike" hue="personal" %}
        <span class="eyebrow">{{ hike_count }} trails · {{ hikes.size }} trips</span>
        <h3><a class="card-link" href="{{ '/personal/hikes/' | relative_url }}">Hikes</a></h3>
        <p>Latest: {{ hikes.last.title }}.</p>
        <span class="card-arrow">Open the map {{ arrow }}</span>
      </article>
      <article class="card has-art h-card">
        {% include card-art.html name="poster-run" hue="personal" %}
        <span class="eyebrow">Routines</span>
        <h3><a class="card-link" href="{{ '/personal/fitness/' | relative_url }}">Fitness</a></h3>
        <p>Zone-2 cardio, strength and yoga each week.</p>
        <span class="card-arrow">See the routine {{ arrow }}</span>
      </article>
      <article class="card has-art h-card">
        {% include card-art.html name="poster-read" hue="personal" %}
        <span class="eyebrow">Books · podcasts · columns</span>
        <h3><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">Reading and listening</a></h3>
        <p>Latest: {{ latest_book.title }}.</p>
        <span class="card-arrow">See the list {{ arrow }}</span>
      </article>
      {%- if site.posts.size >= 2 %}
      <article class="card has-art h-card">
        {% include card-art.html name="poster-write" hue="personal" %}
        <span class="eyebrow">Essays &amp; notes</span>
        <h3><a class="card-link" href="{{ '/writing/' | relative_url }}">Writing</a></h3>
        <p>Every post, newest first.</p>
        <span class="card-arrow">Read the posts {{ arrow }}</span>
      </article>
      {%- endif %}
    </div>
    {{ rail_ctl }}
  </div>
</section>

<section class="h-pane h-contact" id="contact" data-sec="about" data-label="Get in touch" aria-labelledby="contact-heading">
  {% include contact.html id="contact-heading" cv=true %}
</section>
