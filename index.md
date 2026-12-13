---
layout: default
title: Home
---

<section class="hero">
  <div class="hero-copy reveal">
    <span class="eyebrow">Consumer strategy &amp; ops · Melbourne</span>
    <h1>Hi, I’m Prakhar. <span class="soft">I turn research and data into strategy.</span></h1>
    <div class="button-row">
      <a class="button" href="{{ '/work/' | relative_url }}">See my work {% include icon.html name="arrow" %}</a>
      <a class="button secondary" href="#contact">Get in touch</a>
    </div>
  </div>
  <figure class="hero-portrait reveal">
    <img src="{{ site.logo | relative_url }}" alt="Portrait of Prakhar Singh" width="400" height="500">
  </figure>
</section>

{%- comment -%} Explore cards lead with a figure (teal band, same style as /work/). Figures come from the site's data. {%- endcomment -%}
{%- assign lead = site.data.work_featured.first.projects.first -%}
{%- assign years = site.time | date: "%Y" | minus: 2015 -%}
{%- assign countries = site.data.travel_countries -%}
{%- assign places = site.data.travel_places -%}
{%- capture per_country -%}{%- for c in countries -%}{%- assign k = places | where: "country", c.code | size -%}{{ k }}{%- unless forloop.last -%},{%- endunless -%}{%- endfor -%}{%- endcapture -%}
{%- assign experiments = site.data.ai_experiments -%}
{%- capture ai_steps -%}{%- for e in experiments -%}{{ forloop.index }}{%- unless forloop.last -%},{%- endunless -%}{%- endfor -%}{%- endcapture -%}
<section class="section explore vf-tiles vf-stats" aria-label="Explore">
  <div class="grid stagger">
    <article class="card has-stat reveal">
      {% include stat-band.html value=years label="years since my first analyst job" chart="milestones" count=11 %}
      <h3 class="card-title"><span class="tile tile-xs tile-about">{% include icon.html name="person" %}</span><a class="card-link" href="{{ '/about/' | relative_url }}">About</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
      <p>A railway childhood to Melbourne.</p>
    </article>
    <article class="card has-stat reveal">
      {% include stat-band.html value=lead.stat label=lead.stat_label chart=lead.chart from=lead.chart_opts.from to=lead.chart_opts.to %}
      <h3 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="briefcase" %}</span><a class="card-link" href="{{ '/work/' | relative_url }}">Work</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
      <p>Consumer strategy, research and data.</p>
    </article>
    <article class="card has-stat reveal">
      {%- capture travel_label -%}countries, {{ places | size }} places{%- endcapture -%}
      {% include stat-band.html value=countries.size label=travel_label chart="bars" values=per_country ascending=false %}
      <h3 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="compass" %}</span><a class="card-link" href="{{ '/personal/' | relative_url }}">Personal</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
      <p>Travel, hikes, fitness and writing.</p>
    </article>
    <article class="card has-stat reveal">
      {% include stat-band.html value=experiments.size label="experiments built with AI" chart="bars" values=ai_steps %}
      <h3 class="card-title"><span class="tile tile-xs tile-ai">{% include icon.html name="stars" %}</span><a class="card-link" href="{{ '/ai/' | relative_url }}">AI experiments</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
      <p>Apps, decks and essays.</p>
    </article>
  </div>
</section>

<section class="section contact vf-contact reveal" id="contact" aria-labelledby="contact-heading">
  <h2 id="contact-heading">Let’s talk.</h2>
  <div class="button-row">
    <a class="button" href="mailto:{{ site.author.email }}">{% include icon.html name="email" %} Email me</a>
    <a class="button secondary" href="https://www.linkedin.com/in/prkhrsingh">{% include icon.html name="linkedin" %} LinkedIn</a>
  </div>
</section>
