---
layout: home
title: Home
---
{%- comment -%}
  Home page (Dec 2026): tabs on the left (_includes/home-nav.html), and for each tab
  one or more rows of cards that scroll sideways. Every card starts with a band of the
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

{%- comment -%} ===== About me: one row, about.md in four chapters ===== {%- endcomment %}
{%- assign step_count = 0 -%}{%- for c in home.about_chapters -%}{%- assign step_count = step_count | plus: c.milestones.size -%}{%- endfor %}
<section class="h-pane" id="about" data-sec="about" data-label="About me" aria-labelledby="about-heading">
  <header class="h-head reveal">
    <div class="h-hello">
      <img src="{{ site.logo | relative_url }}" alt="Portrait of Prakhar Singh" width="400" height="500">
      <div>
        <span class="eyebrow">About me</span>
        <h1 id="about-heading">Hi, I’m Prakhar. <span class="soft">I turn research and data into strategy.</span></h1>
      </div>
    </div>
    <dl class="h-meta">
      <div><dt>Born and raised</dt><dd>Madhya Pradesh</dd></div>
      <div><dt>B.Tech, Chemical Engineering</dt><dd>IIT Bombay</dd></div>
      <div><dt>Data, consulting, strategy</dt><dd>Analyst to strategist</dd></div>
      <div><dt>Home since 2023</dt><dd>Melbourne</dd></div>
    </dl>
    <div class="button-row">
      <a class="button" href="#work-1">See my work {{ arrow }}</a>
      <a class="button secondary" href="#contact">Get in touch</a>
    </div>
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
        <span class="card-arrow">Read this chapter {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="about" hue="about" %}
        <span class="eyebrow">{{ step_count }} steps</span>
        <h3><a class="card-link" href="{{ '/about/' | relative_url }}">The whole story</a></h3>
        <p>A railway childhood to Melbourne.</p>
        <span class="card-arrow">Read the whole story {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

{%- comment -%} ===== Work: one row per chapter of work_featured.yml ===== {%- endcomment %}
{%- assign chapters = site.data.work_featured -%}
{%- assign cv = '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=2' | relative_url -%}
{%- for ch in chapters %}
{%- assign i = forloop.index -%}
{%- assign more = home.work_more[forloop.index0] %}
<section class="h-pane" id="work-{{ i }}" data-sec="work" data-label="Work · {{ ch.title }}" aria-labelledby="work-{{ i }}-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Work · {{ i | prepend: "0" | slice: -2, 2 }} of {{ chapters.size | prepend: "0" | slice: -2, 2 }}</span>
    <h2 id="work-{{ i }}-heading" class="h-title"><span class="tile tile-sm tile-work">{% include icon.html name=ch.icon %}</span>{{ ch.title }}</h2>
    <p class="lede">{{ ch.sub }}</p>
    {%- if i == 1 %}
    <dl class="h-meta">
      <div><dt>NRI · 2018–23</dt><dd>Consulting</dd></div>
      <div><dt>Uber Eats ANZ · 2023–26</dt><dd>Marketplace strategy</dd></div>
      <div><dt>Uber APAC · 2026–</dt><dd>Regional consumer strategy</dd></div>
    </dl>
    {%- endif %}
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="{{ ch.title }}: cases">
      {%- for p in ch.projects %}
      <article class="card has-stat h-card">
        {% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to count=p.chart_opts.count on=p.chart_opts.on %}
        <span class="eyebrow">{{ p.meta | remove: "Featured · " }}</span>
        <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}#{{ p.id | downcase }}">{{ p.title }}</a></h3>
        <p>{{ p.outcome }}</p>
        <span class="card-arrow">Read the case {{ arrow }}</span>
      </article>
      {%- endfor %}
      {%- for p in more %}
      {%- if p.stat %}
      <article class="card has-stat h-card">
        {% include stat-band.html value=p.stat label=p.stat_label chart=p.chart from=p.chart_opts.from to=p.chart_opts.to from_label=p.chart_opts.from_label to_label=p.chart_opts.to_label count=p.chart_opts.count on=p.chart_opts.on %}
      {%- else %}
      <article class="card has-art h-card">
        {% include card-art.html name=p.art hue="work" %}
      {%- endif %}
        <span class="eyebrow">{{ p.meta }}</span>
        <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}#{{ p.id | downcase }}">{{ p.title }}</a></h3>
        <p>{{ p.outcome }}</p>
        <span class="card-arrow">Read the case {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="grid" hue="work" %}
        <span class="eyebrow">Every case</span>
        <h3><a class="card-link" href="{{ '/work/portfolio/' | relative_url }}">All projects</a></h3>
        <p>Filter by company, market and theme. Or <a href="{{ cv }}">download my CV</a> (redacted PDF, Nov 2026).</p>
        <span class="card-arrow">Open the explorer {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>
{%- endfor %}

{%- comment -%} ===== Things I'm building: a row per experiment in home.yml, then the rest ===== {%- endcomment %}
{%- assign experiments = site.data.ai_experiments -%}
{%- assign shown_urls = "" -%}
{%- for b in home.building %}
{%- assign x = experiments | where: "url", b.url | first -%}
{%- assign shown_urls = shown_urls | append: "|" | append: b.url | append: "|" %}
<section class="h-pane" id="build-{{ b.key }}" data-sec="ai" data-label="Things I’m building · {{ b.short }}" aria-labelledby="build-{{ b.key }}-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Things I’m building · {{ x.date }}</span>
    <h2 id="build-{{ b.key }}-heading" class="h-title"><a href="{{ x.url | relative_url }}">{{ x.title }}</a></h2>
    <p class="lede">{{ b.lead }}</p>
    <dl class="h-meta">
      {%- for m in b.meta %}
      <div><dt>{{ m.k }}</dt><dd>{{ m.v }}</dd></div>
      {%- endfor %}
      <div><dt>The full story</dt><dd><a href="{{ x.url | relative_url }}">Open the page {{ arrow }}</a></dd></div>
    </dl>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="{{ b.short }}">
      {%- for c in b.cards %}
      {%- assign ext = false -%}{%- if c.url contains "://" -%}{%- assign ext = true -%}{%- endif %}
      <article class="card {% if c.art and c.img == nil %}has-art{% else %}has-stat{% endif %} h-card">
        {%- if c.img %}
        <div class="stat-band h-photo h-screen tile-ai"><img src="{{ c.img | relative_url }}" alt="{{ c.alt }}" loading="lazy" decoding="async"></div>
        {%- elsif c.art %}
        {% include card-art.html name=c.art hue="ai" %}
        {%- else %}
        {% include home-band.html value=c.value label=c.label icon=c.icon hue="ai" %}
        {%- endif %}
        <span class="eyebrow">{{ c.eyebrow }}</span>
        <h3><a class="card-link" href="{% if ext %}{{ c.url }}{% else %}{{ c.url | relative_url }}{% endif %}"{% if ext %} target="_blank" rel="noopener"{% endif %}>{{ c.title }}</a></h3>
        <p>{{ c.text }}</p>
        <span class="card-arrow">{{ c.more | default: "Read more" }} {{ arrow }}</span>
      </article>
      {%- endfor %}
    </div>
    {{ rail_ctl }}
  </div>
</section>
{%- endfor %}

<section class="h-pane" id="build-more" data-sec="ai" data-label="Things I’m building · More experiments" aria-labelledby="build-more-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Things I’m building</span>
    <h2 id="build-more-heading" class="h-title">More experiments</h2>
    <p class="lede">Apps, decks and essays.</p>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="More experiments">
      {%- for x in experiments %}
      {%- capture key -%}|{{ x.url }}|{%- endcapture -%}
      {%- if shown_urls contains key -%}{%- continue -%}{%- endif -%}
      {%- assign fmt = site.data.ai_formats | where: "key", x.format | first %}
      {%- if x.poster %}
      <article class="card has-art h-card">
        {% include card-art.html name=x.poster hue="ai" %}
      {%- else %}
      <article class="card has-stat h-card">
        {% include home-band.html value=x.date label=fmt.label icon=fmt.icon hue="ai" %}
      {%- endif %}
        <span class="eyebrow">{{ fmt.label }} · {{ x.date }}</span>
        <h3><a class="card-link" href="{{ x.url | relative_url }}">{{ x.title }}</a></h3>
        <p>{{ x.tagline }}</p>
        <span class="card-arrow">Read more {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="grid" hue="ai" %}
        <span class="eyebrow">{{ experiments.size }} experiments</span>
        <h3><a class="card-link" href="{{ '/ai/' | relative_url }}">All experiments</a></h3>
        <p>Filter by slide deck, tool, web page, writing and notes.</p>
        <span class="card-arrow">See them all {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

{%- comment -%} ===== Personal: travel, hikes, fitness, reading and writing ===== {%- endcomment %}
{%- assign places = site.data.travel_places -%}
{%- assign countries = site.data.travel_countries -%}
{%- assign photos = site.data.travel_photos.photos -%}
{%- assign highlights = photos | where: "highlight", true %}
<section class="h-pane" id="personal-travel" data-sec="personal" data-label="Personal · Travel &amp; photography" aria-labelledby="personal-travel-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Personal</span>
    <h2 id="personal-travel-heading" class="h-title"><span class="tile tile-sm tile-personal">{% include icon.html name="globe" %}</span>Travel &amp; photography</h2>
    <dl class="h-meta">
      <div><dt>Countries</dt><dd>{{ countries.size }}</dd></div>
      <div><dt>Places</dt><dd>{{ places.size }}</dd></div>
      <div><dt>Photos</dt><dd>{{ photos.size }}</dd></div>
    </dl>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Travel photos">
      {%- for ph in highlights %}
      <article class="card has-stat h-card">
        <div class="stat-band h-photo tile-personal"><img src="{{ '/assets/img/travel/' | append: ph.category | append: '/' | append: ph.file | append: '-600.webp' | relative_url }}" alt="{{ ph.title }}, {{ ph.place }}" loading="lazy" decoding="async"></div>
        <span class="eyebrow">{{ ph.place }} · {{ ph.date }}</span>
        <h3><a class="card-link" href="{{ '/personal/travel-photography/' | relative_url }}">{{ ph.title }}</a></h3>
        <span class="card-arrow">See the gallery {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="map" hue="personal" %}
        <span class="eyebrow">{{ places.size }} places · {{ photos.size }} photos</span>
        <h3><a class="card-link" href="{{ '/personal/travel-photography/' | relative_url }}">Travel &amp; Photography</a></h3>
        <p>The map of every place, and the full gallery.</p>
        <span class="card-arrow">Open the map {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

{%- assign hikes = site.data.hikes -%}
{%- assign hike_count = 0 -%}{%- for trip in hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- endfor -%}
{%- assign latest_book = site.data.consumption.books | first %}
<section class="h-pane" id="personal-more" data-sec="personal" data-label="Personal · Hikes, fitness and reading" aria-labelledby="personal-more-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Personal</span>
    <h2 id="personal-more-heading" class="h-title"><span class="tile tile-sm tile-personal">{% include icon.html name="compass" %}</span>Hikes, fitness and reading</h2>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Hikes, fitness, reading and writing">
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
        <p>Zone-2 cardio, strength and yoga, every week.</p>
        <span class="card-arrow">See the routine {{ arrow }}</span>
      </article>
      <article class="card has-art h-card">
        {% include card-art.html name="poster-read" hue="personal" %}
        <span class="eyebrow">Books · podcasts · columns</span>
        <h3><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">Reading and listening</a></h3>
        <p>Latest: {{ latest_book.title }}.</p>
        <span class="card-arrow">See it all {{ arrow }}</span>
      </article>
      <article class="card has-art h-card">
        {% include card-art.html name="poster-write" hue="personal" %}
        <span class="eyebrow">Essays &amp; notes</span>
        <h3><a class="card-link" href="{{ '/writing/' | relative_url }}">Writing</a></h3>
        <p>Every post, newest first.</p>
        <span class="card-arrow">Read it {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

<section class="h-pane h-contact" id="contact" data-sec="about" data-label="Get in touch" aria-labelledby="contact-heading">
  <div class="contact reveal">
    <h2 id="contact-heading">Let’s talk.</h2>
    <div class="button-row">
      <a class="button" href="mailto:{{ site.author.email }}">{% include icon.html name="email" %} Email me</a>
      <a class="button secondary" href="https://www.linkedin.com/in/prkhrsingh">{% include icon.html name="linkedin" %} LinkedIn</a>
    </div>
  </div>
</section>
