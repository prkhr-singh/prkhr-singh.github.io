---
layout: default
title: How this site was built
permalink: /ai/how-this-site-was-built/
image: /assets/og/site-build.jpg
description: "How I run this site like a product: a style guide, a lint on every change, illustrations drawn in code, and AI agents doing the production while I review."
---

<header class="page-head">
  <span class="eyebrow">Building · updated December 2026</span>
  <h1>How this site was built</h1>
  {% include horizon.html sec="ai" %}
</header>

<div class="experiment-artifact">
  <span class="experiment-artifact-label">PUBLIC REPO · STYLE GUIDE</span>
  <div class="experiment-artifact-links">
    <a href="https://github.com/prkhr-singh/prkhr-singh.github.io" target="_blank" rel="noopener">See the code on GitHub →</a>
    <a class="secondary" href="https://github.com/prkhr-singh/prkhr-singh.github.io/blob/main/STYLE_GUIDE.md" target="_blank" rel="noopener">Read the style guide →</a>
  </div>
  <p>Everything here, from the illustrations to the CV, lives in one public repo.</p>
</div>

<div class="story-art">{% include card-art.html name="poster-browser" hue="ai" %}</div>

I run this site like a small product. I set the direction and review every change. AI agents do most of the production.

## What I made

- **A portfolio for people.** A landscape and 31 illustrations drawn in code, real results on every work story, and a CV in web and PDF form.
- **A portfolio for machines.** An [llms.txt]({{ '/llms.txt' | relative_url }}), a structured file of 67 work cases and profile data, so an AI tool reading the site gets the facts right.
- **A design system.** A written [style guide](https://github.com/prkhr-singh/prkhr-singh.github.io/blob/main/STYLE_GUIDE.md) for type, colour, spacing, copy and motion, enforced by a lint that runs on every change.
- **A private visitor count.** It records which pages, stories and films get used, so I know what to fix next. No cookies, and nothing that says who you are.

## Where AI helped

- **Production.** Claude Code makes each change as a small pull request, with screenshots in light and dark, on desktop and phone. I review, then merge. Over 50 changes shipped in December 2026 alone.
- **Consistency.** The style lint fails a change that adds an off-scale size, a stray colour or an em dash, whoever wrote it.
- **Drawing.** Every illustration comes from a short Python script, so a new one matches the rest and animates the same way.
- **Writing.** AI drafts and tightens copy against the style guide. The facts and the voice are mine.

## What changed for me

I stopped treating the site as something to redo every year. It has a design system, a review loop and a backlog, like any product. AI does the production, so my time goes to taste and judgement.

[← Back to Things I’m building]({{ '/ai/' | relative_url }})
