---
layout: default
title: About
permalink: /about/
width: home
body_class: land-page path-page
image: /assets/og/about.jpg
description: "A railway childhood in India, IIT Bombay, a detour for impact, then consulting and Melbourne. Prakhar Singh's path in four chapters."
---
{%- comment -%}
  Four chapters, the same as the home page's About row (titles, years and posters live in
  _data/home.yml about_chapters). Each milestone opens to the full story below.
{%- endcomment -%}
{%- assign chapters = site.data.home.about_chapters %}

<header class="page-head">
  <span class="eyebrow">About</span>
  <h1>The path <span class="soft">so far</span></h1>
  <p class="lede">A railway childhood in India, IIT Bombay, a detour for impact, then consulting and Melbourne.</p>
  {% include horizon.html sec="path" %}
</header>

<div class="field">
{%- assign c = chapters[0] %}
<section class="plot" aria-labelledby="chapter-1">
  <svg class="plot-trail" viewBox="0 0 40 100" preserveAspectRatio="none" aria-hidden="true"><path d="M20 0C32 22 32 34 20 50S8 78 20 100"/></svg>
  <div class="plot-art">{% include card-art.html name=c.art hue="about" %}</div>
  <div class="plot-lead">
    <span class="plot-years">{{ c.years }}</span>
    <h2 id="chapter-1">{{ c.title }}</h2>
    <p>{{ c.line | replace: "–", "&#8288;–&#8288;" }}</p>
  </div>
  <ol class="path">
  <li><details>
    <summary><span class="path-year">1990s</span><span class="path-title">Born in Madhya Pradesh</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Born and brought up in Madhya Pradesh, India, in a family of four: Dad, Mom, me and a younger brother. 

Dad worked in Indian Railways. He started as a humble technician and had an unassuming integrity (hard for someone in a government job) and an unassuming dedication to the job. He went over and above (without doing calculations on how that would benefit him materially, etc.). It worked out well for him. He retired as a fairly senior officer (possibly a p99 outcome among his batchmates). It worked out well for the family. His integrity and hard work rubbed off on us, and fairly significant career progression came with right and measured capital infusion for the education of the kids.

Mom had the typical sacrificing attitude, coupled with intellectual depth (she had a PhD, back in the 90s, in India), upon which my (and my brother's) academic successes were built. Parents cared about us doing well, but they were so non-prescriptive about anything in our lives, which was liberating.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2000s</span><span class="path-title">A railway childhood</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Looking back on my school days, the main thing going for me was the discipline of caring about homework and results. Thankfully, I didn't have to go the extra mile to get top rank, and looking back, I love that I had an easy childhood: play, study, have fun, excel.

Given that my dad was in Indian Railways, it meant two things: 
1. We got a few passes every year for free travel on Railways, and I guess that got me into travelling? We went to a lot of far-off places in India: north, east, west and south. This wouldn't have been possible in those days without that privilege of free passes.
2. We had to move between cities fairly frequently, every 3-4 years. And that made me comfortable with being mobile. And I have called quite a few cities home, thanks to that comfortability: Katni, Jabalpur, Bhopal, Kota, Mumbai, Bangalore, Gurgaon, Melbourne.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2009</span><span class="path-title">Kota, for IIT-JEE</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
One of the pivotal decisions for me was to enrol myself in IIT-JEE coaching in Kota. It is a matter of luck that it turned out well for me. Staying away from parents at the age of 15 could mean getting into bad habits and derailing life, or having all the time in the world to focus on just one thing, IIT-JEE, and cracking it to secure a relatively easy future.

</div>
  </details></li>
  </ol>
</section>
{%- assign c = chapters[1] %}
<section class="plot" aria-labelledby="chapter-2">
  <svg class="plot-trail" viewBox="0 0 40 100" preserveAspectRatio="none" aria-hidden="true"><path d="M20 0C32 22 32 34 20 50S8 78 20 100"/></svg>
  <div class="plot-art">{% include card-art.html name=c.art hue="about" %}</div>
  <div class="plot-lead">
    <span class="plot-years">{{ c.years }}</span>
    <h2 id="chapter-2">{{ c.title }}</h2>
    <p>{{ c.line | replace: "–", "&#8288;–&#8288;" }}</p>
  </div>
  <ol class="path">
  <li><details>
    <summary><span class="path-year">2011</span><span class="path-title">IIT Bombay</span>{% include org-logo.html name="iitb" %}<span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
I joined IIT Bombay for B.Tech. in Chemical Engineering. It was the time of my life there. I loved the institute and the peers. I had ample time to explore a ton of things, notably leadership roles and writing activities.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2014</span><span class="path-title">Internship at Goldman&nbsp;Sachs</span>{% include org-logo.html name="goldman" %}<span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Start of my professional career, of sorts, with an internship at Goldman Sachs. I had to code things in Java for the internship project. I felt the project was too far removed from the business impact (or I was too naïve to understand the connection) to make me excited about something that I don't have a natural knack for: coding.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2015</span><span class="path-title">Data analyst at Indus Insights</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Started as a Data Analyst at Indus Insights. This one was not too bad. Loved the problem-solving aspect of individual projects. It was fun to code your way out of millions of cells of data to discover some business insights. Still felt I was too far away from making a direct impact.

</div>
  </details></li>
  </ol>
</section>
{%- assign c = chapters[2] %}
<section class="plot" aria-labelledby="chapter-3">
  <svg class="plot-trail" viewBox="0 0 40 100" preserveAspectRatio="none" aria-hidden="true"><path d="M20 0C32 22 32 34 20 50S8 78 20 100"/></svg>
  <div class="plot-art">{% include card-art.html name=c.art hue="about" %}</div>
  <div class="plot-lead">
    <span class="plot-years">{{ c.years }}</span>
    <h2 id="chapter-3">{{ c.title }}</h2>
    <p>{{ c.line | replace: "–", "&#8288;–&#8288;" }}</p>
  </div>
  <ol class="path">
  <li><details>
    <summary><span class="path-year">2016</span><span class="path-title">Building a startup with friends</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Joined friends to pursue entrepreneurship. We were building something at the intersection of personal concierge and hyperlocal delivery. Loved that, but alas, that love doesn't always flow to the bottom line.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2017</span><span class="path-title">A shot at the civil services</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
I became fixated on impact. I appeared for the UPSC Civil Services Examination with the intention of getting into the Indian Administrative Services. I felt that this is the most impactful job of all. I loved the process of reading up on a lot of history, economy, polity, etc. But the disillusionment was brought on by the 'luck factor' in the exam, and at one point superseded my motivation. It was a good run, and it ended at the right time.

</div>
  </details></li>
  </ol>
</section>
{%- assign c = chapters[3] %}
<section class="plot" aria-labelledby="chapter-4">
  <svg class="plot-trail" viewBox="0 0 40 100" preserveAspectRatio="none" aria-hidden="true"><path d="M20 0C32 22 32 34 20 50S8 78 20 100"/></svg>
  <div class="plot-art">{% include card-art.html name=c.art hue="about" %}</div>
  <div class="plot-lead">
    <span class="plot-years">{{ c.years }}</span>
    <h2 id="chapter-4">{{ c.title }}</h2>
    <p>{{ c.line | replace: "–", "&#8288;–&#8288;" }}</p>
  </div>
  <ol class="path">
  <li><details>
    <summary><span class="path-year">2018</span><span class="path-title">Management consulting</span>{% include org-logo.html name="nri" label="Nomura Research Institute" %}<span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Returned to corporate life and lucked into a management consulting role. The learning curve in structured thinking was steep, but a supportive peer group and great managers kept me going. Over time, I grew to love consulting: exposure to different industries, structured problem-solving, the importance of documentation, the thrill of presenting to senior management, the joy of project travel and air miles, and, most of all, leading energetic, smart juniors.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2019</span><span class="path-title">Met Cearet</span><span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Started dating Cearet, my first girlfriend and my eventual wife. Clearly, she was the one. The best part of it was how naturally the relationship progressed: mutual love and respect, a high degree of overlap of values and interests, with zero debates on what the next step is and when we should take it, and (very important in the Indian context) with immediate acceptance from the families (despite our religions being different). This companionship is a source of joy, love and warmth, and has enriched my life in all aspects.

</div>
  </details></li>
  <li><details>
    <summary><span class="path-year">2023</span><span class="path-title">Moved to Melbourne</span>{% include org-logo.html name="uber" label="Uber" %}<span class="path-toggle" aria-hidden="true"></span></summary>
<div class="path-body" markdown="1">
Moved to Melbourne when my wife began her master’s. The shift in geography also presented opportunities to explore new things professionally. Joined a strategy and planning role at a tech company. Loving the city: great quality of life (infrastructure, pace, culture, things to do) and warm, welcoming people. Loving the work: aligned to my interests and past experience, surrounded by very smart colleagues, in a high-growth environment.

</div>
  </details></li>
  </ol>
</section>
<a class="go" href="{{ '/work/' | relative_url }}">See selected work {% include icon.html name="arrow" %}</a>
</div>
