---
layout: default
title: Home buying command center
permalink: /ai/home-buying-command-center/
image: /assets/og/home-buying.jpg
description: "One system for buying a home in Melbourne: property comparison, inspection checklist, suburb research, money and documents in one place."
---

<header class="page-head project-head">
  <span class="eyebrow">Building · May 2026</span>
  <h1>Home buying command center</h1>
  {% include project-hill.html %}
</header>

<div class="experiment-artifact">
  <span class="experiment-artifact-label">VISUAL WALKTHROUGH · 5 PAGES · PDF (1.6 MB)</span>
  <a href="{{ '/assets/ai/walkthroughs/home-buying-command-center.pdf' | relative_url }}" target="_blank" rel="noopener">Open the working interface (PDF, 1.6 MB) →</a>
  <p>A curated view of the comparison workspace, inspection checklist and suburb research.</p>
</div>

Buying a home looked like one decision. It was actually a collection of decisions that refused to stay in their own lanes.

I started with very little understanding of the trade-offs. House, apartment or townhouse? Inner suburb or outer suburb? What does one suburb's density, economic profile or future supply mean compared with another? How does a place actually feel once I visit it? What can be inferred from the contract of sale? What is a reasonable valuation when previous sales and the current market are both moving targets?

Some of these were data questions. Some were financial questions. Quite a few were really questions of taste and personal judgment. A spreadsheet could hold the numbers, but it could not hold the whole decision.

<div class="experiment-snapshot buying-snapshot" role="img" aria-label="Summary of the Home Buying Command Center, connecting property research, inspections, money, criteria and documents">
  <p class="snapshot-kicker">MELBOURNE HOME PURCHASE</p>
  <h2>One search. Five connected workspaces.</h2>
  <div class="snapshot-grid snapshot-grid-five">
    <div><span>01</span><strong>Run today</strong></div>
    <div><span>02</span><strong>Compare properties</strong></div>
    <div><span>03</span><strong>Check money</strong></div>
    <div><span>04</span><strong>Inspect well</strong></div>
    <div><span>05</span><strong>Read documents</strong></div>
  </div>
  <p class="snapshot-summary"><strong>Research</strong><span>→</span><strong>Inspection</strong><span>→</span><strong>Decision</strong></p>
</div>

## What I built

I used AI to build a home-buying command center: one place where the research could accumulate without becoming another pile of tabs.

It brought together:

- a comparison matrix for shortlisted properties
- suburb, market and property research
- inspection schedules and on-site checklists
- floorplans, photos, contracts and supporting documents
- valuation anchors and repayment scenarios
- hard filters alongside softer judgments about light, space, layout and feel
- a running record of what to do next after each inspection

The system became useful before, during and after inspections. I could arrive with specific questions, record what the house felt like in person, and then compare that impression with the documents and the numbers rather than relying on whatever was most recent in memory.

## Where AI helped

The useful part was not asking AI to pick a house for me. It was using AI to keep different kinds of evidence in conversation with each other.

It helped structure research, extract things worth checking from documents, turn preferences into repeatable criteria, and update the comparison as new information arrived. It could surface a contradiction: great layout but weak light, attractive price but concerning contract, more space but worse daily location. It did this without pretending that there was one mathematically correct answer.

## What changed for me

I went from having many individual facts to having a way of making the decision. The command center did not remove judgment. It gave judgment a better operating system.

The live version contains addresses, negotiations and financial information, so I am documenting the experiment here rather than linking to the underlying tool.

[← Back to Things I'm building]({{ '/ai/' | relative_url }})
