---
layout: default
title: Home
---

<section class="hero">
  <div class="hero-copy reveal">
    <span class="eyebrow">APAC Consumer Strategy &amp; Ops at Uber · Melbourne</span>
    <h1>I turn research and data into strategy, <span class="soft">and work across teams to make it real.</span></h1>
    <p class="lede">Hi, I’m Prakhar. This site is where I document selected work and ongoing explorations, spanning AI, strategy, travel, and fitness.</p>
    <div class="button-row">
      <a class="button" href="{{ '/work/' | relative_url }}">See my work {% include icon.html name="arrow" %}</a>
      <a class="button secondary" href="#contact">Get in touch</a>
    </div>
  </div>
  <figure class="hero-portrait reveal">
    <img src="{{ site.logo | relative_url }}" alt="Portrait of Prakhar Singh" width="400" height="500">
    <figcaption><span class="dot" aria-hidden="true"></span>Based in Melbourne</figcaption>
  </figure>
</section>

<section class="section explore" aria-labelledby="explore-heading">
  <div class="section-head reveal"><h2 id="explore-heading">Explore</h2></div>
  <div class="grid stagger">
    <article class="card reveal">
      <span class="card-num">01</span>
      <h3><a class="card-link" href="{{ '/about/' | relative_url }}">About</a></h3>
      <p>The path so far, from Madhya Pradesh to Melbourne, one year at a time.</p>
      <span class="card-arrow">Read {% include icon.html name="arrow" %}</span>
    </article>
    <article class="card reveal">
      <span class="card-num">02</span>
      <h3><a class="card-link" href="{{ '/work/' | relative_url }}">Work highlights</a></h3>
      <p>Research, insight, strategy and implementation, plus every project in one explorer.</p>
      <span class="card-arrow">Browse {% include icon.html name="arrow" %}</span>
    </article>
    <article class="card reveal">
      <span class="card-num">03</span>
      <h3><a class="card-link" href="{{ '/personal/' | relative_url }}">Personal pursuits</a></h3>
      <p>A travel atlas, every hike on one map, fitness routines and writing.</p>
      <span class="card-arrow">Wander {% include icon.html name="arrow" %}</span>
    </article>
    <article class="card reveal">
      <span class="card-num">04</span>
      <h3><a class="card-link" href="{{ '/ai/' | relative_url }}">Experiments with AI</a></h3>
      <p>Real decisions I worked through with AI, and what changed for me.</p>
      <span class="card-arrow">Explore {% include icon.html name="arrow" %}</span>
    </article>
  </div>
</section>

<section class="section" aria-labelledby="latest-heading">
  <div class="section-head reveal">
    <h2 id="latest-heading">Latest experiments</h2>
    <a href="{{ '/ai/' | relative_url }}">All experiments {% include icon.html name="arrow" %}</a>
  </div>
  <ul class="entry-list stagger">
    {%- for x in site.data.ai_experiments limit: 3 -%}
    {%- assign fmt = site.data.ai_formats | where: "key", x.format | first %}
    <li class="reveal"><a href="{{ x.url | relative_url }}">
      <span class="entry-meta">{{ x.date }} · {{ fmt.label }}</span>
      <span class="entry-title">{{ x.title }}</span>
      {% include icon.html name="arrow" %}
    </a></li>
    {%- endfor %}
  </ul>
</section>

<section class="section split reveal" aria-labelledby="now-heading">
<h2 id="now-heading">Now</h2>
<div class="split-body" markdown="1">

_Updated November 2026_

- Building this site.
- Exploring what AI can do.
- Gardening and fixing up the house.

</div>
</section>

<section class="section contact reveal" id="contact" aria-labelledby="contact-heading">
  <h2 id="contact-heading">Open to conversations on strategy, AI, or collaborations.</h2>
  <p>The quickest way to reach me is email or LinkedIn.</p>
  <div class="button-row">
    <a class="button" href="mailto:{{ site.author.email }}">{% include icon.html name="email" %} Email me</a>
    <a class="button secondary" href="https://www.linkedin.com/in/prkhrsingh">{% include icon.html name="linkedin" %} LinkedIn</a>
  </div>
</section>
