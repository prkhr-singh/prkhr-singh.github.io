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
      {%- capture steps_label -%}{{ c.milestones.size }} steps{%- endcapture %}
      <article class="card has-stat h-card">
        {% include home-band.html value=c.years label=steps_label icon=c.icon hue="about" %}
        <span class="eyebrow">Chapter {{ forloop.index }}</span>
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
      <article class="card has-art h-card">
        {% include card-art.html name=p.art hue="work" %}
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
      <article class="card has-stat h-card">
        {%- if c.img %}
        <div class="stat-band h-photo h-screen tile-ai"><img src="{{ c.img | relative_url }}" alt="{{ c.alt }}" loading="lazy" decoding="async"></div>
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
      <article class="card has-stat h-card">
        {% include home-band.html value=x.date label=fmt.label icon=fmt.icon hue="ai" %}
        <span class="eyebrow">{{ fmt.label }}</span>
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
{%- assign hike_count = 0 -%}{%- for trip in hikes -%}{%- assign hike_count = hike_count | plus: trip.trails.size -%}{%- endfor %}
<section class="h-pane" id="personal-hikes" data-sec="personal" data-label="Personal · Hikes" aria-labelledby="personal-hikes-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Personal</span>
    <h2 id="personal-hikes-heading" class="h-title"><span class="tile tile-sm tile-personal">{% include icon.html name="hiking" %}</span>Hikes</h2>
    <dl class="h-meta">
      <div><dt>Trails</dt><dd>{{ hike_count }}</dd></div>
      <div><dt>Trips</dt><dd>{{ hikes.size }}</dd></div>
      <div><dt>Latest</dt><dd>{{ hikes.last.title }}</dd></div>
    </dl>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Hiking trips, newest first">
      {%- assign trips = hikes | reverse -%}
      {%- for t in trips %}
      {%- capture kms -%}{%- for tr in t.trails -%}{{ tr.km }}{%- unless forloop.last -%},{%- endunless -%}{%- endfor -%}{%- endcapture -%}
      {%- if t.trails.size == 1 -%}{%- assign trail_word = "trail" -%}{%- else -%}{%- assign trail_word = "trails" -%}{%- endif %}
      <article class="card has-stat h-card">
        {% include stat-band.html value=t.trails.size label=trail_word chart="bars" values=kms hue="personal" %}
        <span class="eyebrow">{{ t.region }} · {{ t.when }}</span>
        <h3><a class="card-link" href="{{ '/personal/hikes/' | relative_url }}">{{ t.title }}</a></h3>
        <p>{{ t.blurb }}</p>
        <span class="card-arrow">See the trails {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="trail" hue="personal" %}
        <span class="eyebrow">{{ hike_count }} trails · {{ hikes.size }} trips</span>
        <h3><a class="card-link" href="{{ '/personal/hikes/' | relative_url }}">Hikes</a></h3>
        <p>Every trail on one map.</p>
        <span class="card-arrow">Open the map {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

<section class="h-pane" id="personal-fitness" data-sec="personal" data-label="Personal · Fitness" aria-labelledby="personal-fitness-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Personal</span>
    <h2 id="personal-fitness-heading" class="h-title"><span class="tile tile-sm tile-personal">{% include icon.html name="heart" %}</span>Fitness</h2>
    <p class="lede">Functional fitness: gradual improvement, consistency, and the ability to enjoy life.</p>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Fitness routine">
      {%- for f in home.fitness %}
      <article class="card has-stat h-card">
        {% include home-band.html value=f.value label=f.label icon=f.icon hue="personal" %}
        <span class="eyebrow">{{ f.eyebrow }}</span>
        <h3><a class="card-link" href="{{ '/personal/fitness/' | relative_url }}">{{ f.title }}</a></h3>
        <p>{{ f.text }}</p>
        <span class="card-arrow">Read more {{ arrow }}</span>
      </article>
      {%- endfor %}
      <article class="card has-art h-card h-last">
        {% include card-art.html name="pulse" hue="personal" %}
        <span class="eyebrow">Routines</span>
        <h3><a class="card-link" href="{{ '/personal/fitness/' | relative_url }}">Fitness</a></h3>
        <p>Philosophy, routine, tools and the teachers I learn from.</p>
        <span class="card-arrow">Read the page {{ arrow }}</span>
      </article>
    </div>
    {{ rail_ctl }}
  </div>
</section>

<section class="h-pane" id="personal-reading" data-sec="personal" data-label="Personal · Reading and writing" aria-labelledby="personal-reading-heading">
  <header class="h-head reveal">
    <span class="eyebrow">Personal</span>
    <h2 id="personal-reading-heading" class="h-title"><span class="tile tile-sm tile-personal">{% include icon.html name="book" %}</span>Reading and writing</h2>
    <p class="lede">What I read, listen to and watch: long-form, plainly written work that teaches me something new.</p>
  </header>
  <div class="h-rail-wrap">
    <div class="h-rail" aria-label="Books and writing">
      {%- for bk in site.data.consumption.books %}
      {%- if bk.format == "Audiobook" -%}{%- assign bicon = "headphones" -%}{%- else -%}{%- assign bicon = "book" -%}{%- endif %}
      <article class="card has-stat h-card">
        {% include home-band.html value=bk.when label=bk.format icon=bicon hue="personal" %}
        <span class="eyebrow">{{ bk.author }}</span>
        <h3><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">{{ bk.title }}</a></h3>
        <p class="h-clamp">{{ bk.note }}</p>
      </article>
      {%- endfor %}
      {%- for post in site.posts limit: 3 %}
      {%- assign pdate = post.date | date: "%b %Y" %}
      <article class="card has-stat h-card">
        {% include home-band.html value=pdate label="Post" icon="pen" hue="personal" %}
        <span class="eyebrow">Writing</span>
        <h3><a class="card-link" href="{{ post.url | relative_url }}">{{ post.title }}</a></h3>
        <p class="h-clamp">{{ post.excerpt | strip_html | truncatewords: 24 }}</p>
      </article>
      {%- endfor %}
      <article class="card has-art h-card">
        {% include card-art.html name="books" hue="personal" %}
        <span class="eyebrow">Books · podcasts · columns</span>
        <h3><a class="card-link" href="{{ '/personal/consumption/' | relative_url }}">Consumption</a></h3>
        <p>Podcasts, columnists, newsletters and a few shows, with short notes.</p>
        <span class="card-arrow">See it all {{ arrow }}</span>
      </article>
      <article class="card has-art h-card h-last">
        {% include card-art.html name="pen" hue="personal" %}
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
