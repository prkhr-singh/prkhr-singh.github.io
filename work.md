---
layout: default
title: Strategy and operations work at Uber and NRI
permalink: /work/
width: home
image: /assets/og/work.jpg
description: "Strategy and operations work at Uber and NRI: regional growth, answering a rival, AI-built analytics, a first price rise and a launch."
---
{%- assign stories = site.data.work_featured -%}
{%- assign cv = '/assets/cv/Prakhar%20Singh%20-%20Redacted%20CV%20for%20Website%20-%20Nov%202026.pdf?v=4' | relative_url -%}

<header class="page-head">
  <span class="eyebrow">Work</span>
  <h1>Selected <span class="soft">work</span></h1>
  <p class="lede">I turn ambiguous problems into decisions, then run them across teams.</p>
  <div class="button-row">
    <a class="button" href="{{ cv }}" target="_blank" rel="noopener">Download my CV {% include icon.html name="download" %}</a>
    <a class="button secondary" href="mailto:{{ site.author.email }}">Email me</a>
  </div>
  {% include horizon.html sec="work" %}
</header>

<ol class="pf-path" aria-label="Where I have studied and worked">
  <li><span class="pf-tick" aria-hidden="true">2011</span><span class="pf-bar"></span>{% include org-logo.html name="iitb" %}<span class="pf-text"><strong>IIT Bombay</strong><small>2011–15</small></span></li>
  <li><span class="pf-tick" aria-hidden="true">2014</span><span class="pf-bar pf-during"></span>{% include org-logo.html name="goldman" label="Goldman Sachs" %}<span class="pf-text"><strong>Internship</strong><small>2014</small></span></li>
  <li><span class="pf-tick" aria-hidden="true">2015</span><span class="pf-bar"></span><span class="org-logo pf-icon" aria-hidden="true">{% include icon.html name="rocket" %}</span><span class="pf-text"><strong>Startup experiments</strong><small>2015–18</small></span></li>
  <li><span class="pf-tick" aria-hidden="true">2018</span><span class="pf-bar"></span>{% include org-logo.html name="nri" label="NRI" %}<span class="pf-text"><strong>Management consulting</strong><small>2018–23</small></span></li>
  <li><span class="pf-tick" aria-hidden="true">2023</span><span class="pf-tick pf-now" aria-hidden="true">Now</span><span class="pf-bar"></span>{% include org-logo.html name="uber" label="Uber" %}<span class="pf-text"><strong>Strategy and operations</strong><small>2023–</small></span></li>
</ol>

<section class="stories stagger" aria-label="Selected work">
{%- for s in stories %}
  <article class="card story reveal">
    <div class="story-pic"><div class="story-land">{% include story-scene.html name=s.slug part="card" %}{% include story-sun.html story=s %}</div></div>
    <div class="story-body">
      <span class="eyebrow">{{ s.meta }}</span>
      <h2><a class="card-link" href="{{ '/work/cases/' | append: s.slug | append: '/' | relative_url }}">{{ s.hook }}</a></h2>
      <p class="story-ask">{{ s.question }}</p>
      <p>{{ s.line }}</p>
      <p class="story-part"><strong>My part</strong> {{ s.part }}</p>
      {%- assign skills = s.steps | map: "strength" %}
      <p class="story-skills">{% for k in skills %}<span>{{ k }}{% unless forloop.last %} ·{% endunless %}</span> {% endfor %}</p>
      <span class="card-arrow">Read the story {% include icon.html name="arrow" %}</span>
    </div>
  </article>
{%- endfor %}
</section>

<section class="asks" id="more" aria-labelledby="more-heading">
  <h2 id="more-heading">Other questions I’ve worked on</h2>
  <div class="folds">
{%- for q in site.data.work_more %}
    <details class="fold ask-row" id="{{ q.key }}">
      <summary>
        <span class="ask-q"><span class="eyebrow">{{ q.meta }}</span><span class="fold-title">{{ q.question }}</span><span class="ask-a">{{ q.answer }}</span></span>
        <span class="ask-r"><strong>{{ q.stat }}</strong> <small>{{ q.stat_label }}</small></span>
        <span class="fold-toggle" aria-hidden="true"></span>
      </summary>
      <div class="fold-body">
        <dl>{% for w in q.work %}<div><dt>{{ w.label }}</dt><dd>{{ w.text }}</dd></div>{% endfor %}</dl>
        <p class="ask-k">{{ q.strength }}</p>
      </div>
    </details>
{%- endfor %}
  </div>
</section>

<div class="pf-before pf-ai reveal">
  <span class="tile tile-sm tile-ai">{% include icon.html name="stars" %}</span>
  <p><strong>Outside work, I build with AI too.</strong> <a href="{{ '/ai/how-this-site-was-built/' | relative_url }}">This site</a>, a <a href="{{ '/ai/how-i-ai/' | relative_url }}">monthly self-audit of how I use AI</a> and <a href="{{ '/ai/sukoon/' | relative_url }}">an app for home inspection reports</a>. <a href="{{ '/ai/' | relative_url }}">See everything I’m building</a>.</p>
</div>

<p class="note pf-note">For AI agents: <a href="{{ '/llms.txt' | relative_url }}">llms.txt</a> · <a href="{{ '/work/cards.json' | relative_url }}">cards.json</a></p>
