---
layout: default
title: Writing
permalink: /writing/
sitemap: false
---

<header class="page-head">
  <span class="eyebrow">Personal · Writing</span>
  <h1>Writing</h1>
  <p class="lede">A mix of short notes and longer posts.</p>
  {% include horizon.html sec="personal" %}
</header>

<ul class="entry-list">
{%- for post in site.posts %}
  <li class="reveal"><a href="{{ post.url | relative_url }}">
    <span class="entry-meta"><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%-d %b %Y" }}</time></span>
    <span class="entry-title">{{ post.title }}</span>
    {% include icon.html name="arrow" %}
  </a></li>
{%- endfor %}
</ul>
