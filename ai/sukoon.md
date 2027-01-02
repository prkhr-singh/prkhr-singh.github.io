---
layout: default
title: "Sukoon: a memory for every home"
permalink: /ai/sukoon/
# Set to the app's public Vercel address to show the "Open the app" button.
app_url: "https://sukoon-app-rho.vercel.app/model.html"
image: /assets/og/sukoon.jpg
description: "Sukoon turns a home inspection report into a plan for the house: every fix priced, grouped by tradie and spread over a year."
---

<header class="page-head project-head">
  <span class="eyebrow">Building · December 2026</span>
  <h1>Sukoon: a memory for every home</h1>
  {% include project-ask.html %}
  {% include project-hill.html %}
</header>

<div class="experiment-artifact">
  <span class="experiment-artifact-label">PHONE APP · PITCH DECK</span>
  <div class="experiment-artifact-links">
    {%- if page.app_url != "" %}
    <a href="{{ page.app_url }}" target="_blank" rel="noopener">Open the app →</a>
    <a class="secondary" href="https://claude.ai/artifact/LQcLFMdJNoau3GVgxKiYaX" target="_blank" rel="noopener">See the pitch deck →</a>
    {%- else %}
    <a href="https://claude.ai/artifact/LQcLFMdJNoau3GVgxKiYaX" target="_blank" rel="noopener">See the pitch deck →</a>
    {%- endif %}
  </div>
  {%- if page.app_url != "" %}
  <p>Best on a phone. The sample is a real inspection with the address removed.</p>
  {%- endif %}
</div>

Every Australian home comes with a long inspection report and no plan. Sukoon turns that report into one.

<div class="phone-shots">
  <figure>
    <img src="{{ '/assets/ai/sukoon/sukoon-jobs.jpg' | relative_url }}" alt="Sukoon Jobs screen: 37 jobs from the inspection, grouped by tradie with a price for each" width="585" height="1058" loading="lazy">
    <figcaption>Every finding, grouped by who fixes it</figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/ai/sukoon/sukoon-plan.jpg' | relative_url }}" alt="Sukoon Plan screen: upkeep as a monthly price, a bar per month and the visits for each season" width="585" height="1058" loading="lazy">
    <figcaption>A year of upkeep as one monthly price</figcaption>
  </figure>
</div>

<div class="experiment-snapshot" role="img" aria-label="How Sukoon works: inspection report in, home record, priced jobs and a yearly plan out">
  <p class="snapshot-kicker">REPORT IN, PLAN OUT</p>
  <h2>Give every home a memory.</h2>
  <div class="snapshot-grid snapshot-grid-three">
    <div><span>RECORD</span><strong>Each finding pinned on a 3D house</strong></div>
    <div><span>JOBS</span><strong>Grouped by tradie and priced</strong></div>
    <div><span>PLAN</span><strong>Seasonal visits, one monthly price</strong></div>
  </div>
  <p class="snapshot-summary"><strong>Inspection report</strong><span>→</span><strong>A home that's looked after</strong></p>
</div>

## What I made

- **An app** that reads a building-and-pest report and an address, then shows the home's condition, its jobs by tradie and a yearly care plan.
- **A pitch deck** for Sukoon as a business: a yearly plan for the house, delivered by vetted local tradies.

## Where AI helped

- **Reading the report.** Claude reads every finding, its urgency and page, and places each one on the house from the inspector's photos.
- **Building the house.** Map outlines and an aerial photo become a 3D model on its block.
- **Testing the idea.** The deck started as a hunch and was pressure-tested on market size, unit economics and risks.

## What changed for me

I stopped seeing the report as a list of problems and started seeing it as the first page of the home's record. AI made that record nearly free to start, which is the whole idea.

[← Back to Things I'm building]({{ '/ai/' | relative_url }})
