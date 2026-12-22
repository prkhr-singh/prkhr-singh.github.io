---
layout: default
title: Reading and listening
permalink: /personal/consumption/
width: home
body_class: consumption
description: "What I read, listen to and watch: books, podcasts, columnists, newsletters and a few shows, with short notes."
image: /assets/og/reading.jpg
---

<header class="page-head">
  <span class="eyebrow">Personal</span>
  <h1>Reading and listening</h1>
  <p class="lede">What I read, listen to and watch, mostly as audio and always long-form.</p>
  {% include horizon.html sec="personal" %}
</header>

<div class="travel-stats" aria-label="What's on the list">
  <div><strong>{{ site.data.consumption.books.size }}</strong><span>books I recommend</span></div>
  <div><strong>12</strong><span>podcasts</span></div>
  <div><strong>6</strong><span>columnists</span></div>
  <div><strong>5</strong><span>newsletters</span></div>
</div>


<section class="section reveal" aria-labelledby="books-heading">
  <div class="section-head">
    <h2 id="books-heading"><span class="tile tile-sm tile-personal">{% include icon.html name="book" %}</span>Books</h2>
  </div>
  <p class="note">Mostly audiobooks, on loan from the local library through Libby.</p>
  <div class="grid shelf stagger">
    {%- for b in site.data.consumption.books %}
    <article class="card reveal">
      <span class="eyebrow">{{ b.format }} · {{ b.when }}</span>
      <h3>{{ b.title }}</h3>
      <p class="by">{{ b.author }}</p>
      <p>{{ b.note }}</p>
    </article>
    {%- endfor %}
  </div>
</section>

<div class="folds">
<details class="fold">
<summary><span class="fold-title">Podcasts</span><span class="fold-toggle" aria-hidden="true"></span></summary>
<div class="fold-body" markdown="1">

#### In rotation

- **Dwarkesh Patel** <em>Deep, well-researched conversations on AI and history</em>
- **Lenny’s Podcast** <em>Product and building with AI</em>
- **The Knowledge Project** and **Invest Like the Best** <em>Long conversations with operators and investors</em>
- **All-In** <em>Weekly tech, markets and politics</em>
- **Joseph Noel Walker** <em>Economics, including Australia’s productivity puzzle</em>
- **The Builders with Walter Isaacson**, **Cheeky Pint** and **David Senra** <em>Founders and how they think</em>

#### From India

- **The Lallantop** <em>Netanagri, for politics</em>
- **Saurabh Dwivedi’s interviews** <em>On Indian Express Hindi</em>
- **Diss-Course with Anurag Minus Verma** <em>Culture and politics</em>
- **The Seen and the Unseen** <em>Amit Varma’s long-form conversations on India</em>

#### Long-time favourites

- **Acquired**, **Lex Fridman**, **Cold Call**
- **Huberman Lab** and **Peter Attia** <em>Health and training, mostly in the gym (see <a href="{{ '/personal/fitness/' | relative_url }}">Fitness</a>)</em>

</div>
</details>

<details class="fold">
<summary><span class="fold-title">Columnists</span><span class="fold-toggle" aria-hidden="true"></span></summary>
<div class="fold-body" markdown="1">

Writers I seek out for clear thinking on Indian politics, society and the economy.

- **Pratap Bhanu Mehta** <em>Not a single extra word. I often re-read a paragraph to keep up</em>
- **Rajeev Bhargava** <em>Political theory, written for everyone</em>
- **Arvind Subramanian** <em>The Indian economy</em>
- **Raghuram Rajan** and **Neelkanth Mishra** <em>Economy and policy</em>
- **Suhas Palshikar**, **Sanjay Kumar** and **Asim Ali** <em>Elections and politics</em>
- **Ajay Shah** <em>Public policy, insightful and easy to understand</em>

</div>
</details>

<details class="fold">
<summary><span class="fold-title">Newsletters</span><span class="fold-toggle" aria-hidden="true"></span></summary>
<div class="fold-body" markdown="1">

My newsletter reading has grown as AI changes so many fields at once. It gets me out of algorithmic feeds.

- **Benedict Evans** <em>Novel insights, served clearly</em>
- **Stratechery** <em>Ben Thompson on tech strategy</em>
- **Anticipating the Unintended** <em>Pranay Kotasthane and RSJ on Indian public policy, a Sunday ritual</em>
- **Tanay Jaipuria** and **Sajith Pai** <em>Tech and the Indian consumer</em>
- **The Information**, **The Captable**, **AFR** and **ET Prime** <em>News, by email</em>

</div>
</details>

<details class="fold">
<summary><span class="fold-title">Watching</span><span class="fold-toggle" aria-hidden="true"></span></summary>
<div class="fold-body" markdown="1">

- **Succession** <em>Started in February 2023 and finished in March 2026, watched only on international flights</em>
- **Anthony Bourdain: Parts Unknown** <em>Fell in love with it on the first episode</em>
- **Kapoor & Sons** <em>Watched many times. Tight writing, every frame matters</em>
- **Richard Linklater’s Before trilogy** <em>It started with Boyhood</em>
- **Formula 1** <em>Drive to Survive got me in, and indie recap videos kept me</em>
- **YouTube** <em>MKBHD, Lallantop, Newslaundry, Unfiltered by Samdish and the Bangalore International Centre talks</em>

</div>
</details>

<details class="fold">
<summary><span class="fold-title">Habits</span><span class="fold-toggle" aria-hidden="true"></span></summary>
<div class="fold-body" markdown="1">

- **Dense documents become podcasts.** For a 30-page report, I generate an audio overview in NotebookLM and listen to it on a walk.
- **Headlines go to AI.** Most news reading now starts with pasting a headline into an AI tool and asking for the context.
- **Travel is an excuse to read.** Before and during a trip, I read and watch the history of the place.
- **Some topics deserve re-reading.** I have read about the 2008 financial crisis many times, and each pass makes more sense because I bring more life experience to it.

</div>
</details>
</div>

<p class="note reveal consumption-source">A continuing list. It started as a <a href="https://x.com/prkhr/status/1707005223175336147">thread on X</a> in 2023.</p>
