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

<section class="section explore vf-tiles" aria-label="Explore">
  <div class="grid stagger">
    <article class="card has-art reveal">
      {% include card-art.html name="about" hue="about" %}
      <h3 class="card-title"><span class="tile tile-xs tile-about">{% include icon.html name="person" %}</span><a class="card-link" href="{{ '/about/' | relative_url }}">About</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
    </article>
    <article class="card has-art reveal">
      {% include card-art.html name="work" hue="work" %}
      <h3 class="card-title"><span class="tile tile-xs tile-work">{% include icon.html name="briefcase" %}</span><a class="card-link" href="{{ '/work/' | relative_url }}">Work</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
    </article>
    <article class="card has-art reveal">
      {% include card-art.html name="map" hue="personal" %}
      <h3 class="card-title"><span class="tile tile-xs tile-personal">{% include icon.html name="compass" %}</span><a class="card-link" href="{{ '/personal/' | relative_url }}">Personal</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
    </article>
    <article class="card has-art reveal">
      {% include card-art.html name="deck" hue="ai" %}
      <h3 class="card-title"><span class="tile tile-xs tile-ai">{% include icon.html name="stars" %}</span><a class="card-link" href="{{ '/ai/' | relative_url }}">AI experiments</a><span class="card-arrow" aria-hidden="true">{% include icon.html name="arrow" %}</span></h3>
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
