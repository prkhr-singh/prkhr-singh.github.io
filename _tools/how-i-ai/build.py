#!/usr/bin/env python3
"""Build the public "How I AI" deck: ai/how-i-ai/index.html.

Structure follows my executive-ready deck playbook (black cover / dividers /
decisions, chart + stat rail + next-step strip, hairline tables, left TOC,
slide/scroll views, depth filter), in the site's own type scale, fonts and palette
(STYLE_GUIDE.md; tokens at the top of theme.css).

Public-safety rules: no colleague names, no internal tool or project names,
no business figures. The only numbers are counts of my own work.

Editions: the deck is re-issued monthly. Each edition is frozen at
ai/how-i-ai/<id>/index.html and the latest lives at ai/how-i-ai/index.html.
A shared switcher (versions.js + editions.json) lets readers open any edition.
To start a new edition: append it to EDITIONS, mark changed slides with
chg="new" or chg="upd", update the "changes" slide, then build. The build
freezes the previous latest automatically before overwriting it.

Usage: python3 _tools/how-i-ai/build.py [--check]
"""
import json
import shutil
import html
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DECK_DIR = os.path.join(ROOT, "ai", "how-i-ai")
OUT = os.path.join(DECK_DIR, "index.html")
BASE_URL = "/ai/how-i-ai/"
TITLE = "How I AI"
AUTHOR = "Prakhar Singh"
DATE = "January 2027"

# Oldest first. The last entry is the latest edition.
EDITIONS = [
    dict(id="2026-12-02", n=1, label="2 Dec 2026", note="First edition."),
    dict(id="2026-12-09", n=2, label="9 Dec 2026",
         note="Radar acts on a reply, deck scoring, planning analysis, commentary live."),
    dict(id="2027-01-01", n=3, label="1 Jan 2027",
         note="A research lab that ran while I was on leave, a full recheck of the numbers."),
]
EDITION = EDITIONS[-1]
for _e in EDITIONS:
    _e["url"] = BASE_URL if _e is EDITION else f"{BASE_URL}{_e['id']}/"
SWITCHER = f"<script src='{BASE_URL}versions.js' data-edition='{{id}}'></script>"

GOVERNING = ("AI now carries the production in strategy work, so I redesigned my role around judgement: "
             "sensing, deciding, aligning and setting standards, and I rebuild the system whenever better tools arrive.")

SECTIONS = [
    ("01", "The thesis"),
    ("02", "The role, redesigned"),
    ("03", "Then vs now"),
    ("04", "Pushing the boundary"),
    ("05", "Self-audit"),
    ("06", "What's next"),
    ("A", "Appendix"),
]


# ---------- small builders ----------
def stat(num, label, detail="", tone="ink"):
    d = f"<div class='d'>{detail}</div>" if detail else ""
    return f"<div class='stat {tone}'><div class='n'>{num}</div><div class='l'>{label}</div>{d}</div>"


def action(text, label="Next step"):
    return f"<div class='action-strip'><div class='al'>{label}</div><p>{text}</p></div>"


def rail(stats, nxt):
    return f"<div class='stat-rail'>{''.join(stats)}{action(nxt)}</div>"


def tag(tone, text):
    return f"<span class='tag {tone}'>{text}</span>"


def table(headers, rows, dense=False, foot=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = []
    for r in rows:
        tds = "".join(f"<td{' class=k' if j == 0 else ''}>{c}</td>" for j, c in enumerate(r))
        trs.append(f"<tr>{tds}</tr>")
    ft = f"<div class='tfoot'>{foot}</div>" if foot else ""
    return (f"<div class='twrap'><table class='t{' dense' if dense else ''}'><thead><tr>{th}</tr></thead>"
            f"<tbody>{''.join(trs)}</tbody></table></div>{ft}")


def matrix(title, sub, y, x, quads, dots, note=""):
    """quads: [(title, desc, hi)] in order TL, TR, BL, BR. dots: (label, x%, y%, cls)."""
    pos = ["", "r", "b", "r b"]
    q = "".join(
        f"<div class='q {pos[i]}{' hi' if hi else ''}'><div class='qt'>{t}</div><div class='qd'>{d}</div></div>"
        for i, (t, d, hi) in enumerate(quads))
    ds = "".join(f"<div class='dot {c}' style='left:{px}%;bottom:{py}%'>{lab}</div>" for lab, px, py, c in dots)
    n = f"<div class='cnote'>{note}</div>" if note else ""
    return (f"<div class='cbox'><div class='ctitle'>{title}</div><div class='csub'>{sub}</div>"
            f"<div class='mxw'><div class='mx-y'><span>{y[0]}</span><b>{y[1]} →</b><span>{y[2]}</span></div>"
            f"<div class='mx'>{q}{ds}</div>"
            f"<div class='mx-x'><span>{x[0]}</span><b>{x[1]} →</b><span>{x[2]}</span></div></div>{n}</div>")


# ---------- slides ----------
S = []  # dicts: key, sec, toc, depth, kind, body, eyebrow, head, sub


def slide(key, sec, toc, depth, body, kind="", eyebrow="", head="", sub="", chg=""):
    """chg: "new" or "upd" marks the slide as changed in this edition (shown in the contents)."""
    S.append(dict(key=key, sec=sec, toc=toc, depth=depth, body=body, kind=kind,
                  eyebrow=eyebrow, head=head, sub=sub, chg=chg))


def divider(sec, head, sub, items):
    S.append(dict(key="sec" + sec, sec=sec, toc="Section overview", depth="detail", kind="brk", divider=True,
                  head=head, sub=sub, items=items))


def stage(n, name, ai, me):
    return (f"<div class='stg'><div class='sh'><span class='sn'>{n}</span>{name}</div>"
            f"<div class='c'>{ai}</div><div class='c me'>{me}</div></div>")


COVER_KPIS = [
    ("8", "responsibilities redesigned", "around what AI can now carry"),
    ("5", "markets on one evidence system", "one set of definitions, refreshed four times a day"),
    ("Same day", "from leadership question to evidence", "where it once took an analyst queue"),
    ("341", "studies AI ran while I was on leave", "four in five rejected, 35 worth testing"),
]

# Cover
slide("cover", "00", "Cover", "summary", "", kind="brk cover", eyebrow=f"How I AI · a self-audit · Edition {EDITION['n']} · {EDITION['label']}",
      head="AI hasn't made my job faster. It has changed what the job is.", sub=GOVERNING)

# Executive summary
slide("exec", "00", "Executive summary", "summary", """
<div class='grid2'>
  <div class='card line'><div class='clbl blue'>What I found</div><div class='hl'>
    <div><span class='num'>01</span><span class='v'><b>The strategy cycle has a new division of labour.</b> AI carries the production at every stage; I own the signal, the call, the alignment and the standard.</span></div>
    <div><span class='num'>02</span><span class='v'><b>Eight leadership responsibilities were redesigned,</b> not just sped up, from setting direction to building team capability.</span></div>
    <div><span class='num'>03</span><span class='v'><b>AI can now run a research programme without me.</b> I set the question, the bar and the budget. It ran 341 studies in eleven days and rejected most of them.</span></div>
    <div><span class='num'>04</span><span class='v'><b>The constraint is now finishing, not capacity.</b> I can start far more than I hand over, and no system has a team owner yet.</span></div>
  </div></div>
  <div class='card line'><div class='clbl blue'>What I'm doing next</div><div class='hl'>
    <div><span class='num'>01</span><span class='v'><b>Re-wire the regional business review</b> around one evidence system, owned by a team rather than by me.</span></div>
    <div><span class='num'>02</span><span class='v'><b>Propose an AI-native operating model</b> for strategy work: roles, rhythms and standards.</span></div>
    <div><span class='num'>03</span><span class='v'><b>Turn my leadership-material standard and strategy radar into team tools.</b></span></div>
    <div><span class='num'>04</span><span class='v'><b>Take the best research leads to a real test,</b> and close the rest.</span></div>
  </div></div>
</div>
<div class='jump'><a href='#@changes'>What changed in this edition</a><a href='#@sec01'>01 The thesis</a><a href='#@sec02'>02 The role, redesigned</a><a href='#@sec03'>03 Then vs now</a><a href='#@sec04'>04 Pushing the boundary</a><a href='#@sec05'>05 Self-audit</a><a href='#@next'>06 What's next</a></div>
""", eyebrow="Executive summary",
      head="AI has changed what a strategy lead spends time on; my next step is changing how the whole function works.")

# Since the last edition
slide("changes", "00", "Since the last edition", "summary", """
<div class='grid3'>
  <div class='card line'><div class='clbl blue'>New</div><h3>A research lab that ran without me</h3>
    <p>While I was on leave, AI ran 341 studies on one strategy question. A rival model attacked every finding before it counted.</p>
    <a class='go' href='#@lab'>The research lab →</a></div>
  <div class='card line'><div class='clbl blue'>New</div><h3>A full recheck of the numbers</h3>
    <p>I had AI compare 74 metrics with their sources again. Some had drifted while my own checks still said pass.</p>
    <a class='go' href='#@recheck'>The recheck →</a></div>
  <div class='card line'><div class='clbl blue'>New</div><h3>Personal projects, run as products</h3>
    <p>This site took about 90 reviewed changes in three weeks, mostly produced by agents. I also built a home-upkeep app and a graphic novel.</p>
    <a class='go' href='#@inventory'>Project inventory →</a></div>
  <div class='card line'><div class='clbl pos'>Improved</div><h3>More people use the evidence system</h3>
    <p>Its audience kept growing through December. The share who come back has held above the point where I said I would stop.</p>
    <a class='go' href='#@mx2'>Ambition vs adoption →</a></div>
  <div class='card line'><div class='clbl neg'>Stalled</div><h3>Two of last month's builds</h3>
    <p>I have not used the deck scoring tool since its first week. Replying to the radar has started one piece of work so far.</p>
    <a class='go' href='#@score'>Scorecard →</a></div>
  <div class='card line'><div class='clbl neg'>Not yet</div><h3>Still tied to me</h3>
    <p>No system has a team owner. The weekly evidence check missed its last run of the year because my sign-in had expired.</p>
    <a class='go' href='#@agents'>Agents →</a></div>
</div>""", eyebrow="What changed · Edition 3",
      head="Three weeks on: AI ran a research programme while I was away, but I still start more than I finish.",
      sub="Compared with edition 2 of 9 December 2026. Use the edition menu in the contents to open earlier editions.", chg="new")

# ---- 01 The thesis
divider("01", "The thesis",
        "When AI carries the production, a strategy lead's value moves to judgement, influence and the standards others work to.",
        [("cycle", "The strategy cycle: who now does what"), ("ladder", "Productivity → capability → operating model"),
         ("loop", "How I adopt: try, redesign, discard, institutionalise")])

slide("cycle", "01", "The strategy cycle", "summary", f"""
<div class='cyc-leg'><span><i></i>AI now carries</span><span><i class='me'></i>I now own</span></div>
<div class='cycle'>
  {stage("01", "Sense", "Scans leadership discussion, team channels and data movements every week", "Choose which signals deserve a bet")}
  {stage("02", "Diagnose", "Pulls, reconciles and cuts evidence across five markets, same day", "Decide what the numbers mean")}
  {stage("03", "Decide", "Simulates options and trade-offs live, in the room", "Make the recommendation and own it")}
  {stage("04", "Align", "Prepares every meeting and tracks every action", "Negotiate, persuade and build trust")}
  {stage("05", "Communicate", "Drafts decision papers and commentary to one standard", "Shape the argument and the ask")}
  {stage("06", "Learn", "Checks the numbers weekly and logs every correction as a rule", "Set the standards and coach others")}
</div>
<div class='action-strip'><div class='al'>The shift</div><p>Before AI, most of my week went to the grey row, much of it through an analyst queue. Now the grey row largely runs as a system, and my week goes to the blue row.</p></div>
""", eyebrow="01 · The thesis",
      head="AI now carries the production in every stage of the strategy cycle, so my time goes to the calls only a lead can make.")

slide("ladder", "01", "Productivity → operating model", "detail", """
<div class='ladder'>
  <div class='rung r1'><div class='when'>2024 – 2025</div><h3>Productivity</h3>
    <dl><dt>Changes</dt><dd>Existing tasks get faster: research, summaries, first drafts.</dd>
        <dt>My role</dt><dd>Still producing the work, with evidence coming through an analyst.</dd></dl>
    <div class='eg'>Chat assistants and notebook tools for market reporting.</div></div>
  <div class='rung r2'><div class='when'>2025 – mid 2026</div><h3>Capability</h3>
    <dl><dt>Changes</dt><dd>New things become possible without new headcount or an engineering queue.</dd>
        <dt>My role</dt><dd>Specify what is needed, verify it, and put it in front of decision makers.</dd></dl>
    <div class='eg'>Pricing simulators used in weekly cross-functional reviews; a five-market evidence system.</div></div>
  <div class='rung r3'><div class='when'>Late 2026 →</div><h3>Operating model</h3>
    <dl><dt>Changes</dt><dd>How the function senses, decides and communicates.</dd>
        <dt>My role</dt><dd>Design the system, set the standards, own the calls, and bring others along.</dd></dl>
    <div class='eg'>Agents shape my weekly agenda; leadership material meets one written standard; reviews run from one source.</div></div>
</div>
""", eyebrow="01 · The thesis",
      head="My use of AI moved from personal productivity to new capability to a new operating model, and each step raised what one lead can cover.",
      sub="The first step saves time. The second adds capability. Only the third changes how decisions get made.")

slide("loop", "01", "How I adopt new capability", "detail", """
<div class='flow'>
  <div class='step'><div class='sn'>01</div><h3>Try</h3><p>Use each new model or tool on live work within weeks of release. I form a view from practice, not from demos.</p>
    <div class='ex'><b>Example:</b> moved from chat assistants to coding agents the month they could handle real strategy work.</div></div>
  <div class='arr'>→</div>
  <div class='step'><div class='sn'>02</div><h3>Redesign</h3><p>Rebuild the workflow around what is now possible, rather than speeding up the old one.</p>
    <div class='ex'><b>Example:</b> a request for a better tracker became one evidence system for five markets.</div></div>
  <div class='arr'>→</div>
  <div class='step'><div class='sn'>03</div><h3>Discard</h3><p>Retire last month's approach the moment a better one exists, however much effort it took.</p>
    <div class='ex'><b>Example:</b> one investment audit went through fourteen versions in three weeks, each scored against my standard.</div></div>
  <div class='arr'>→</div>
  <div class='step blue'><div class='sn'>04</div><h3>Institutionalise</h3><p>Write it down as a standard, skill or playbook, so it works without me and others can build on it.</p>
    <div class='ex'><b>Example:</b> the standard runs as a reusable skill with a scoring tool, and about 30 written rules steer every AI tool I use.</div></div>
</div>
<div class='loopback'><span>↺ back to Try when a better model or tool lands</span></div>
<div class='action-strip'><div class='al'>How I get better</div><p>More reps. Keep trying new things. Audit my own use. Link each use to business impact. Iterate. There is no other way to get better.</p></div>
""", eyebrow="01 · The thesis",
      head="Every new capability goes through the same loop: try it on live work, redesign around it, discard the old way, make it the standard.",
      sub="The loop is deliberately short. Models improve faster than annual plans, so most cycles take weeks.")

# ---- 02 The role, redesigned
divider("02", "The role, redesigned",
        "I broke a senior strategy role into eight responsibilities and redesigned each one around what AI can now carry.",
        [("rolemap", "Eight responsibilities: before AI, now, and what stays mine"),
         ("mx1", "2x2: where AI sits in each responsibility")])

slide("rolemap", "02", "Eight responsibilities", "detail", table(
    ["Responsibility", "Before AI", "AI-native now", "What stays mine"],
    [
        ["Set direction and priorities", "<span class='then'>Plans built on static models</span>",
         "Simulators test scenarios live in the review", "The trade-offs and the recommendation"],
        ["Sense the market and the organisation", "<span class='then'>Reading channels when time allowed</span>",
         "Weekly radar proposes three bets; a research lab tests ideas in bulk", "Which bets to back"],
        ["Diagnose performance", "<span class='then'>Analyst queue; answers in days</span>",
         "One evidence system across five markets; answers the same day", "What the numbers mean"],
        ["Steward investment in pricing and promos", "<span class='then'>Reviewed at market totals</span>",
         "Cohort-level audit of spend against strategy intent", "Where money should move"],
        ["Run the operating rhythm", "<span class='then'>Weekly commentary written by hand</span>",
         "AI drafts for five markets weekly; every figure checked automatically", "Which issues reach leadership"],
        ["Make the case to leadership", "<span class='then'>Decks built slide by slide</span>",
         "One written standard, run as a skill; every figure traced", "The argument and the ask"],
        ["Align cross-functional partners", "<span class='then'>Manual preparation and follow-up</span>",
         "Daily agent prepares meetings and tracks actions", "Relationships and negotiation"],
        ["Build team capability", "<span class='then'>One-to-one advice, repeated</span>",
         "Playbooks, walk-throughs and access guides others use without me", "Coaching and judgement"],
    ], dense=True, foot="1 January 2027. The right-hand column is the point: each redesign frees time for it."),
      eyebrow="02 · The role, redesigned", chg="upd",
      head="I redesigned each of eight leadership responsibilities so AI carries the production and I keep the judgement.",
      sub="The test for every redesign: does it give me more time for the right-hand column?")

slide("mx1", "02", "2x2: where AI sits", "summary", f"""
<div class='split'>
  <div class='min0'>{matrix(
      "Eight responsibilities, placed by judgement needed and by how far AI runs them", "Position reflects 1 January 2027. No moves since edition 2.",
      ("AI prepares", "How far AI runs it", "AI runs it"), ("Low", "Judgement needed", "High"),
      [("Delegated", "AI runs it end to end; I audit.", True),
       ("Co-pilot", "AI drafts and simulates; I decide.", False),
       ("Next to automate", "Kept close to empty: anything that lands here is redesigned next.", False),
       ("Human-led", "AI prepares the ground; I lead.", False)],
      [("Diagnose performance", 10, 76, "blue"), ("Operating rhythm", 16, 68, "blue"),
       ("Sense the market", 92, 84, "l"), ("Make the case", 58, 72, ""), ("Steward investment", 92, 60, "l"),
       ("Set direction", 58, 40, ""), ("Align partners", 92, 34, "l"), ("Build capability", 92, 22, "l")])}</div>
  {rail([stat("2 of 8", "delegated to AI", "Evidence and the weekly rhythm. I audit; I don't produce.", "blue"),
         stat("3 of 8", "co-piloted", "Sensing, investment and the case to leadership. AI drafts; the call is mine."),
         stat("3 of 8", "human-led", "Direction, alignment and coaching. AI prepares; trust is built in person.")],
        "Move the case to leadership toward delegated once drafts hold up without my rewrites.")}
</div>""", eyebrow="02 · The role, redesigned",
      head="AI now runs the evidence and drafts the case; direction, alignment and coaching stay human-led, with AI preparing the ground.")

# ---- 03 Then vs now
divider("03", "Then vs now",
        "The same responsibilities, before AI and now. Build details sit in the appendix.",
        [("rhythm", "Operating rhythm: analyst queue → same-day evidence"),
         ("invest", "Investment: market totals → spend against strategy intent"),
         ("comms", "Leadership material: craft → standard")])

slide("rhythm", "03", "Operating rhythm", "summary", f"""
<div class='split top'>
  <div class='min0'>{table(["", "Then: analyst and spreadsheet", "Now: one evidence system"], [
      ["Question to evidence", "<span class='then'>Request to an offshore analyst; days</span>", "Asked and answered the same day"],
      ["Coverage", "<span class='then'>One market, one spreadsheet tracker</span>", "Five markets, one set of definitions"],
      ["Trust", "<span class='then'>Gaps found when someone spotted them</span>", "Matched to official figures before launch; fully rechecked in December"],
      ["Narrative", "<span class='then'>Weekly commentary written by hand</span>", "Live AI drafts for five markets; every figure checked before sign-off"],
      ["Changes", "<span class='then'>Raised in a twice-weekly sync</span>", "Shipped the same day"],
      ["Who built it", "<span class='then'>Analyst queries plus my spreadsheet</span>", "Me, on my own time, alongside the day job"],
  ], dense=True)}</div>
  {rail([stat("Same day", "from leadership question to evidence", "No analysis queue between the question and the answer", "blue"),
         stat("5", "markets on one standard", "So markets are compared like for like"),
         stat("Live", "weekly commentary in five markets", "Anything that fails the figure check falls back to plain data")],
        "Re-wire the regional business review to run from this system, with a team as owner.")}
</div>
<div class='sfoot-link'><a href='#@proof'>How it was built: see appendix A1 →</a></div>""", eyebrow="03 · Then vs now", chg="upd",
      head="Leadership questions that once waited on an analyst queue now get answered the same day, across five markets.")

slide("invest", "03", "Investment stewardship", "detail", f"""
<div class='split top'>
  <div class='min0'>{table(["", "Then: routine reporting", "Now: AI-assisted audit"], [
      ["Question asked", "<span class='then'>How are we doing?</span>", "Is spend going where the strategy says it should?"],
      ["Unit of analysis", "<span class='then'>Market totals</span>", "Customer cohorts, month by month"],
      ["Scope", "<span class='then'>One market at a time</span>", "Five markets and 24 months, side by side"],
      ["Method", "<span class='then'>Trend reading</span>", "Same-customer panels, cohort mix and lever simulators"],
      ["Output", "<span class='then'>Monthly report</span>", "Decision-ready audit with proof appendix and explorers"],
      ["Turnaround", "<span class='then'>Weeks</span>", "Days, with every figure traced to source"],
  ], dense=True, foot="Findings stay private; this slide describes the approach only.")}</div>
  {rail([stat("5", "markets in one audit", "Same method and definitions, side by side", "blue"),
         stat("24", "months of history", "Long enough to see cohorts mature"),
         stat("10", "customer cohorts", "Each with its own levers and simulator")],
        "Make this a standard half-yearly review that any market team can run.")}
</div>""", eyebrow="03 · Then vs now",
      head="Pricing and promo spend is now reviewed against strategy intent, cohort by cohort, at a depth routine reporting never reached.")

slide("comms", "03", "Leadership material", "detail", f"""
<div class='split top'>
  <div class='min0'>{table(["", "Then", "Now"], [
      ["Decision papers", "<span class='then'>Quality varied with the week</span>", "One standard of eight principles, run as a reusable skill"],
      ["Getting better", "<span class='then'>The same flaws fixed by hand each week</span>", "A scoring tool proposes rule changes from my review comments; not yet a habit"],
      ["Numbers", "<span class='then'>Proofread by eye</span>", "Every figure traced to source before it reaches leadership"],
      ["Explaining a new system", "<span class='then'>Repeated live demos</span>", "Narrated 3-minute video, generated in 2 days"],
      ["Review", "<span class='then'>Comments by email on static slides</span>", "Leaders comment on the page, line by line"],
      ["Staying ahead of the agenda", "<span class='then'>Reading channels when there was time</span>", "Weekly radar brief with three bets and first moves"],
  ], dense=True)}</div>
  {rail([stat("7", "versions of the standard in 8 weeks", "Each round of leadership feedback became a written rule", "blue"),
         stat("178 / 178", "figures traced in one audit", "Nothing reaches leadership without a source"),
         stat("+27 pts", "deck quality across iterations", "Out of 100, in the one project I have scored so far")],
        "Score every leadership deck before it goes out, or retire the scoring tool.")}
</div>""", eyebrow="03 · Then vs now", chg="upd",
      head="Leadership material now meets one written standard, so my time goes into the argument rather than the slides.")

# ---- 04 Pushing the boundary
divider("04", "Pushing the boundary",
        "The most ambitious work is not faster output. It is research that runs without me, and agents inside my operating rhythm.",
        [("lab", "The research lab that ran while I was on leave"), ("agents", "Agents in my operating rhythm")])

slide("lab", "04", "The research lab", "summary", f"""
<div class='flow'>
  <div class='step'><div class='sn'>01</div><h3>Direct</h3><p>One model writes the brief: the question, the method and what would prove it wrong.</p></div>
  <div class='arr'>→</div>
  <div class='step'><div class='sn'>02</div><h3>Investigate</h3><p>A second agent pulls the data, runs the statistics and saves its evidence.</p></div>
  <div class='arr'>→</div>
  <div class='step'><div class='sn'>03</div><h3>Attack</h3><p>A model from a rival family tries to break the finding. All 341 studies went through this.</p></div>
  <div class='arr'>→</div>
  <div class='step blue'><div class='sn'>04</div><h3>Judge</h3><p>A final model rules on it, then decides which question is worth asking next.</p></div>
</div>
<div class='outc'>
  <div class='ctitle'>What happened to 341 studies</div>
  <div class='obar' role='img' aria-label='271 rejected, 35 worth testing, 35 mapping, checks and write-up'><span class='o1' style='flex:271'>271</span><span class='o2' style='flex:35'>35</span><span class='o3' style='flex:35'>35</span></div>
  <div class='oleg'><span><i class='o1'></i>Rejected: wrong, or too small to matter</span><span><i class='o2'></i>Worth testing with customers</span><span><i class='o3'></i>Mapping, checks and write-up</span></div>
</div>
<div class='grid2'>
  <div class='action-strip'><div class='al'>What stayed mine</div><p>The question, a high bar for what counts, a fixed budget and an end date. I steered it three times from leave, once to stop it lowering the bar.</p></div>
  <div class='action-strip'><div class='al'>What it did not do</div><p>It proved no new idea outright. The 35 are leads, and none has been tested with customers yet.</p></div>
</div>""", eyebrow="04 · Pushing the boundary", chg="new",
      head="While I was on leave, AI ran 341 studies on one strategy question and rejected four in five of them.")

slide("agents", "04", "Agents in my operating rhythm", "detail", """
<div class='grid3'>
  <div class='card line'><div class='clbl blue'>Weekly · sets the agenda</div><h3>Strategy radar</h3>
    <ul><li><b>Reads</b> leadership discussion, team channels and data movements.</li>
        <li><b>Proposes</b> three bets, each with a first move of two to four hours.</li>
        <li><b>Acts on a reply:</b> bet numbers start one agent per bet, with answers in the thread.</li></ul></div>
  <div class='card line'><div class='clbl blue'>Daily · runs the stakeholder rhythm</div><h3>Chief of staff</h3>
    <ul><li><b>Builds</b> my agenda from calendar, messages and documents.</li>
        <li><b>Prepares</b> context for each meeting and tracks the actions that come out.</li>
        <li><b>Hands off</b> context between AI tools through one shared log.</li></ul></div>
  <div class='card line'><div class='clbl blue'>Weekly · protects trust</div><h3>Evidence self-check</h3>
    <ul><li><b>Compares</b> what leaders see against the source data.</li>
        <li><b>Alerts</b> me only when something is off, with the likely cause.</li>
        <li><b>Drafts</b> the release notes I missed, for me to approve.</li></ul></div>
</div>
<div class='grid2'>
  <div class='action-strip'><div class='al'>What makes it compound</div><p>All three share one memory: a role brief, a handoff log and about 30 rules from past corrections. A correction made once applies everywhere.</p></div>
  <div class='action-strip'><div class='al'>Fixing friction at source</div><p>When leaders' review comments got lost in email, I wrote the fix in the company's main codebase myself. It is proposed and awaiting review.</p></div>
</div>
""", eyebrow="04 · Pushing the boundary",
      head="Three agents run parts of my operating rhythm, but they still run on my sign-in, and stop when it expires.",
      sub="The radar arrived every week I was on leave. The evidence check missed its last run of the year. Agents still send nothing to other people, by written rule rather than technical lock.", chg="upd")

# ---- 05 Self-audit
divider("05", "Self-audit",
        "Where this is working, where it is not, and the principles I now lead by.",
        [("recheck", "The recheck: 74 metrics against source"), ("mx2", "2x2: ambition vs adoption"), ("score", "Scorecard: working, not yet, changing"),
         ("rules", "Five principles")])

slide("recheck", "05", "The recheck", "detail", f"""
<div class='split top'>
  <div class='min0'>{table(["What I found", "What it taught me", "What I changed"], [
      ["Some numbers had drifted since launch", "Matching once is not the same as staying matched", "Fixed at source within two days; restated months are now read again every week"],
      ["My own checks still said pass", "A check goes stale like anything else", "The health page now flags every gap that is not exact or explained"],
      ["A third of the big gaps were the checker's own errors", "The checker needs checking too", "Looked for the cause of each big gap before touching the numbers"],
      ["AI explained one gap from an unpublished draft", "A confident cause is still a guess until it is tested", "Withdrew it the same day and checked the published version"],
  ], foot="Findings are described by type only. Metrics and sources stay private.")}</div>
  {rail([stat("74", "metrics compared with source", "Six months of history, across five markets", "blue"),
         stat("2 days", "from finding to fix", "For the errors on my side"),
         stat("1 rule", "for closing a gap", "It is zero, or its cause has been named and tested")],
        "Run the full recheck every quarter, not only when something looks wrong.")}
</div>""", eyebrow="05 · Self-audit", chg="new",
      head="Trust in the numbers has to be re-earned: a full recheck found drift that my own automated checks had passed.")

slide("mx2", "05", "2x2: ambition vs adoption", "summary", f"""
<div class='split'>
  <div class='min0'>{matrix(
      "My AI work, placed by ambition and by who relies on it", "Position reflects 1 January 2027. Hollow dots are retired or not yet live.",
      ("Just me", "Who relies on it", "Teams and leaders"), ("Speeds up old work", "Ambition", "Changes how we work"),
      [("Efficiency at scale", "Old work done faster, used widely.", False),
       ("Changed operating model", "New ways of working others rely on. The goal.", True),
       ("Personal productivity", "Saves me time; nobody else sees it.", False),
       ("Ambitious but mine", "New capability that mostly I use.", False)],
      [("AI-drafted reporting, 2024–25", 8, 62, "lt"), ("Pricing simulators", 52, 70, ""),
       ("Evidence system", 92, 76, "blue l"), ("AI commentary", 92, 62, "l"), ("Leadership standard", 20, 34, ""),
       ("Chief-of-staff agent", 54, 40, ""), ("Strategy radar", 92, 32, "l"), ("Codebase fix (not yet live)", 92, 22, "lt l"),
       ("Deck scoring", 54, 13, ""), ("Research lab", 54, 27, ""), ("Planning analysis", 76, 54, "l")])}</div>
  {rail([stat("1", "in the goal quadrant", "The evidence system. More people use it, and returning use has held above my stop threshold", "blue"),
         stat("6", "still rely mainly on me", "Agents, the research lab, the leadership standard and its scoring tool, and the codebase fix"),
         stat("0", "with a team owner yet", "Every system still depends on me", "neg")],
        "Name an owner for the evidence system before I start another work build.")}
</div>""", eyebrow="05 · Self-audit",
      head="Last month I said adoption before new builds. Reach grew, but the biggest new thing was still another build of mine.", chg="upd")

slide("score", "05", "Scorecard", "detail", """
<div class='grid3'>
  <div class='card line'><div class='clbl pos'>Working</div><h3>Keep doing</h3>
    <ul><li><b>Time for judgement.</b> Production no longer crowds out sensing, deciding and aligning.</li>
        <li><b>Research at scale.</b> AI can test hundreds of ideas and throw most away, with a rival model checking each one.</li>
        <li><b>Reach.</b> More people use the evidence system, and enough of them come back.</li></ul></div>
  <div class='card line'><div class='clbl neg'>Not yet</div><h3>Falling short</h3>
    <ul><li><b>Institutionalised.</b> The systems still depend on me, not on a team.</li>
        <li><b>Forums re-wired.</b> Leadership reviews have not yet been redesigned around the new evidence.</li>
        <li><b>Finishing.</b> Deck scoring and radar replies are built, and barely used since.</li>
        <li><b>Running without me.</b> Agents depend on my sign-in, and their limits are written rules, not locks.</li></ul></div>
  <div class='card line'><div class='clbl blue'>Changing</div><h3>Doing differently</h3>
    <ul><li><b>Owner first.</b> Agree who will own and use a system before I build it.</li>
        <li><b>Measure decisions, not output.</b> Track adoption and the calls it informs.</li>
        <li><b>Set the end before the start.</b> The lab had a budget, a bar and an end date, and it finished. My other builds have no end date.</li></ul></div>
</div>""", eyebrow="05 · Self-audit",
      head="AI has made starting almost free, so finishing and handing over is now where I fall short.", chg="upd")

slide("rules", "05", "Five principles", "detail", """
<div class='hl'>
  <div><span class='num'>01</span><span class='k'>Lead from the front</span><span class='v'><b>Use each new capability on real work before forming a view on it.</b> Policy written from demos ages badly.</span></div>
  <div><span class='num'>02</span><span class='k'>Redesign</span><span class='v'><b>Rebuild the workflow around what is now possible.</b> Speeding up the old workflow leaves most of the value on the table.</span></div>
  <div><span class='num'>03</span><span class='k'>Discard freely</span><span class='v'><b>Retire an approach the moment a better one exists.</b> Its age and the effort it took are not reasons to keep it.</span></div>
  <div><span class='num'>04</span><span class='k'>Own the number</span><span class='v'><b>Speed only counts if leaders can trust it.</b> Every figure traces to source, and every system matches official figures.</span></div>
  <div><span class='num'>05</span><span class='k'>Institutionalise</span><span class='v'><b>A tool that depends on me is not yet a capability.</b> Write it down, hand it over and make it the standard.</span></div>
</div>""", eyebrow="05 · Self-audit",
      head="Five principles sit behind all of this; the last two matter more as the tools get stronger.",
      sub="Stronger models make output cheap. Trust, judgement and adoption stay scarce.")

# ---- 06 Decisions
slide("next", "06", "What I'm doing next", "summary", """
<div class='hl'>
  <div><span class='num'>01</span><div><div class='dec-t'>Re-wire the regional business review around one evidence system</div>
    <div class='dec-d'>Hand it to a team owner with a named owner per market. Stop if returning use falls below half for a month. <b>Progress:</b> more users, and returning use is holding; no owner yet.</div></div></div>
  <div><span class='num'>02</span><div><div class='dec-t'>Propose an AI-native operating model for strategy work</div>
    <div class='dec-d'>Roles, rhythms and standards for a team where AI carries the production. Pilot it in one forum before scaling.</div></div></div>
  <div><span class='num'>03</span><div><div class='dec-t'>Turn the leadership standard and strategy radar into team tools</div>
    <div class='dec-d'>Package both so peers run them without me. Target three regular users next quarter. <b>Progress:</b> none since edition 2.</div></div></div>
  <div><span class='num'>04</span><div><div class='dec-t'>Bring AI preparation to the human-led work</div>
    <div class='dec-d'>Partner negotiations, leadership one-to-ones and coaching. Stop if the preparation is worse than what I would write myself.</div></div></div>
  <div><span class='num'>05</span><div><div class='dec-t'>Take the best research leads to a real test</div>
    <div class='dec-d'>Pick two or three of the 35 with the teams who would own them, and close the rest. <b>New in this edition.</b></div></div></div>
</div>""", kind="dark", eyebrow="06 · What's next", chg="upd",
      head="Next I finish: hand over what works, test the best leads and close the rest.")

# ---- Appendix
slide("proof", "A", "A1 · How the evidence system was built", "appendix", f"""
<div class='split top'>
  <div class='min0'>{table(["Aspect", "Detail"], [
      ["Build", "About 420 commits over ten weeks, on my own time alongside the day job"],
      ["Time to live", "Two weeks from first commit, including data pipeline and deploys"],
      ["Quality", "About 515 tests, a rehearsal deploy before every release, and a weekly automated check against the official reports"],
      ["Refresh", "Automatic, four times a day, across five markets"],
      ["Commentary", "One model with another as automatic backup; reviewers steer the drafts in plain English"],
      ["Feedback loop", "A change to the company's main codebase so review comments reach the fix automatically; proposed, not yet merged"],
      ["Onboarding", "Written guide, contribution notes and a generated 3-minute video"],
  ], dense=True)}</div>
  {rail([stat("~420", "commits in ten weeks", "Built solo with coding agents", "blue"),
         stat("~515", "automated tests", "The discipline of a production tool"),
         stat("4×", "refreshes a day", "No one runs it by hand")],
        "Move the code to a team-owned repository with contribution notes.")}
</div>""", eyebrow="Appendix A1",
      head="Built on my own time in ten weeks, the evidence system has the engineering discipline of a production tool.")

slide("inventory", "A", "A2 · Project inventory", "appendix", table(
    ["Project", "When", "Responsibility it changes", "Status"],
    [
        ["AI-assisted market reporting", "2024 – 2025", "Operating rhythm", tag("", "Replaced")],
        ["This website, now run as a product by AI agents", "Sep 2025 →", "Personal", tag("pos", "Live")],
        ["Personal decision tools: home, interiors, car", "May – Aug 2026", "Personal", tag("pos", "Public")],
        ["Chief-of-staff agent system", "Jun 2026 →", "Align partners", tag("pos", "Live, private")],
        ["Pricing-tier budget simulators, two markets", "Jul – Sep 2026", "Set direction", tag("pos", "Used in reviews")],
        ["Five-market evidence system", "Sep 2026 →", "Diagnose performance", tag("pos", "Live")],
        ["Narrated explainer video", "Oct 2026", "Build capability", tag("pos", "Delivered")],
        ["Review-comment fix in the main codebase", "Oct 2026", "Make the case", tag("warn", "Proposed")],
        ["Leadership-material standard, seven versions, and skill", "Oct – Nov 2026", "Make the case", tag("pos", "Live")],
        ["AI-drafted weekly commentary", "Oct 2026 →", "Operating rhythm", tag("pos", "Live")],
        ["Five-market pricing and promo audit", "Nov 2026", "Steward investment", tag("pos", "Delivered")],
        ["Weekly evidence self-check", "Nov 2026 →", "Diagnose performance", tag("pos", "Live")],
        ["Weekly strategy radar, now acting on a reply", "Late 2026 →", "Sense the market", tag("pos", "Live, private")],
        ["Company planning requests matched to hackathon ideas", "Dec 2026", "Sense the market", tag("pos", "Delivered")],
        ["Deck scoring and skill-improvement tool", "Dec 2026", "Make the case", tag("warn", "Barely used")],
        ["Walk-throughs and an access guide for the evidence system", "Dec 2026", "Build capability", tag("pos", "Delivered")],
        ["Home-upkeep app from an inspection report, with pitch deck", "Dec 2026", "Personal", tag("pos", "Public")],
        ["Graphic novel drawn from 15 years of my tweets", "Dec 2026", "Personal", tag("pos", "Public")],
        ["Full recheck of 74 metrics against source", "Dec 2026", "Diagnose performance", tag("pos", "Delivered")],
        ["Research lab that ran while I was on leave", "Dec 2026", "Sense the market", tag("pos", "Delivered")],
    ], dense=True, foot="Work projects are described by approach only. Personal projects are linked from the AI page of this site."),
      eyebrow="Appendix A2", head="Twenty projects in two years, four of them since the last edition.", chg="upd")

slide("stack", "A", "A3 · Tool stack", "appendix", table(
    ["Layer", "What I use", "What it does for me"],
    [
        ["Models", "Claude, Gemini and GPT models, plus embedding models", "Reasoning, writing and code; in research, one family does the work and a rival attacks it"],
        ["Coding agents", "Claude Code, Codex and Cursor", "Build and maintain systems and decks from plain-English specs"],
        ["Connectors", "MCP servers for documents, chat, calendar and data", "Let agents read the sources I would otherwise copy and paste"],
        ["Quality", "Test suites, screenshot checks, a figure-tracing script, a vision-model deck judge", "Catch errors before a leader does"],
        ["Media", "Text-to-speech and automated screen capture", "Explainer videos without a recording session"],
        ["Memory", "Shared role brief, handoff log, about 30 written rules", "Every tool starts from the same context and past corrections"],
        ["Scheduling", "Timed jobs on a cloud workspace", "Agents run weekly or daily without me starting them, while my sign-in lasts"],
    ], foot="Named tools are public products. Internal platforms are described generically."),
      eyebrow="Appendix A3", head="The stack is layered so that I can swap any one tool without rebuilding the rest.", chg="upd")


# ---------- render ----------
CHG = {"new": "<span class='chg new'>New</span>", "upd": "<span class='chg'>Updated</span>"}


def render():
    n = len(S)
    sec_name = dict(SECTIONS)
    for i, s in enumerate(S):
        s["id"] = f"s{i + 1:02d}"
    kid = {s["key"]: s["id"] for s in S}
    toc = []
    groups = {}
    for s in S:
        groups.setdefault(s["sec"], []).append(s)
    order = ["00"] + [k for k, _ in SECTIONS]
    for k in order:
        if k not in groups:
            continue
        items = "".join(
            f"<li data-depth='{s['depth']}'><a href='#{s['id']}'><span class='pn'>{int(s['id'][1:]):02d}</span>{html.escape(s['toc'])}{CHG.get(s.get('chg', ''), '')}</a></li>"
            for s in groups[k])
        head = "Overview" if k == "00" else sec_name[k]
        num = "" if k == "00" else f"<span class='sn'>{k}</span>"
        toc.append(f"<div class='toc-sec' data-sec='{'10' if k == 'A' else k}'><a class='toc-sec-t' href='#{groups[k][0]['id']}'>{num}{head}</a><ul class='toc-items'>{items}</ul></div>")

    out = []
    for i, s in enumerate(S):
        pg = f"<span class='pg'>{i + 1:02d} / {n:02d}</span>"
        foot = f"<div class='sfoot'><span>{TITLE} · {AUTHOR}</span>{pg}</div>"
        if s.get("divider"):
            ag = "".join(f"<a href='#{kid[k]}'><span class='an'>{int(kid[k][1:]):02d}</span>{t}</a>" for k, t in s["items"])
            out.append(f"<section class='slide dark brk' id='{s['id']}' data-depth='{s['depth']}'>"
                       f"<div class='ghost-num'>{s['sec']}</div><div class='eyebrow'>Section {s['sec']}</div>"
                       f"<h1>{s['head']}</h1><p class='sub'>{s['sub']}</p><div class='agenda onecol'>{ag}</div>{foot}</section>")
            continue
        kind = s["kind"]
        dark = "dark " if ("brk" in kind or kind == "dark") else ""
        if "cover" in kind:
            kp = "<div class='cover-kpis'>" + "".join(
                f"<div><div class='ck-n'>{a}</div><div class='ck-l'>{b}</div><div class='ck-d'>{c}</div></div>" for a, b, c in COVER_KPIS) + "</div>"
            out.append(f"<section class='slide {dark}{kind}' id='{s['id']}' data-depth='{s['depth']}'>"
                       f"<div class='ghost-num'>AI</div><div class='eyebrow'>{s['eyebrow']}</div><h1>{s['head']}</h1>"
                       f"<p class='sub'>{s['sub']}</p>{kp}{foot}</section>")
            continue
        sub = f"<p class='sub'>{s['sub']}</p>" if s["sub"] else ""
        h = "h1" if s["depth"] == "summary" else "h2"
        out.append(f"<section class='slide {dark}{kind}' id='{s['id']}' data-depth='{s['depth']}'>"
                   f"<div class='eyebrow'>{s['eyebrow']}</div><{h}>{s['head']}</{h}>{sub}"
                   f"<div class='sbody'>{s['body']}</div>{foot}</section>")

    out = [re.sub(r"#@(\w+)", lambda m: "#" + kid[m.group(1)], o) for o in out]
    css = open(os.path.join(HERE, "theme.css")).read() + "\n" + open(os.path.join(HERE, "extra.css")).read()
    js = open(os.path.join(HERE, "shell.js")).read()
    fav = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231f3a5f'/%3E"
           "%3Ctext x='16' y='21.5' font-family='Helvetica,Arial' font-weight='600' font-size='14' text-anchor='middle' fill='white'%3EAI%3C/text%3E%3C/svg%3E")
    desc = "A self-audit, as a slide deck, of how Prakhar Singh uses AI to rebuild a strategy and operations role."
    theme_init = "<script>(function(){try{var t=localStorage.getItem('theme');}catch(e){}if(t!=='light'&&t!=='dark'){t=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}document.documentElement.setAttribute('data-theme',t);})();</script>"
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{theme_init}
<title>{TITLE} · {AUTHOR}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{TITLE} · {AUTHOR}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://prakharsingh.com/assets/og/how-i-ai.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://prakharsingh.com/ai/how-i-ai/">
<link rel="icon" href="{fav}">
<style>
{css}
</style></head>
<body class="depth-all present-mode">
<!-- Generated by _tools/how-i-ai/build.py. Edit the source, not this file. -->
<div class="app">
<nav class="toc" aria-label="Slides">
  <div class="toc-hd"><div class="toc-top"><div><div class="toc-brand">{TITLE}</div><div class="toc-meta">{AUTHOR} · Edition {EDITION['n']}</div></div><button type="button" class="toc-theme" id="toc-theme">Dark</button></div><a class="toc-back" href="/ai/">← Back to Things I’m building</a></div>
  <div class="toc-controls">
    <div class="seg-ctrl two" id="view" role="group" aria-label="View"><button data-view="slide" class="on">Slide view</button><button data-view="scroll">Scroll view</button></div>
    <div class="seg-ctrl" id="depth" role="group" aria-label="Depth"><button data-d="summary">Summary</button><button data-d="core">Core</button><button data-d="all" class="on">All + Apx</button></div>
  </div>
  <div class="toc-list">{''.join(toc)}</div>
  <div class="toc-ft"><span id="pg">1 / {n}</span><span class="nav-btns"><button id="prev" aria-label="Previous slide">←</button><button id="next" aria-label="Next slide">→</button></span></div>
</nav>
<button class="toc-toggle" id="toc-toggle" aria-label="Toggle contents">☰ Contents <span class="toc-key" aria-hidden="true">[</span></button>
<nav class="mnav" id="mnav" aria-label="Slide navigation"><button class="mprev" aria-label="Previous slide">←</button><span class="mpg">1 / {n}</span><button class="mnext" aria-label="Next slide">→</button></nav>
<main class="deck">
{chr(10).join(out)}
</main></div>
<script>
{js}
</script>
<script>window.HOWIAI_EDITIONS = {json.dumps([{k: e[k] for k in ("id", "n", "label", "note", "url")} for e in EDITIONS])};</script>
{SWITCHER.format(id=EDITION['id'])}
<script src="/assets/js/visits.js" defer></script>
</body></html>
"""


# ---------- checks ----------
class Balance(HTMLParser):
    VOID = {"meta", "link", "br", "img", "input", "hr"}

    def __init__(self):
        super().__init__()
        self.stack, self.errors, self.ids, self.hrefs = [], [], set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.hrefs.add(a["href"][1:])
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unbalanced </{tag}> (open: {self.stack[-3:]})")
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
        else:
            self.stack.pop()


def visible_text(doc):
    body = doc.split("<main", 1)[1].split("</main>", 1)[0]
    t = re.sub(r"<[^>]+>", " ", body)
    return html.unescape(re.sub(r"\s+", " ", t))


def check(doc):
    errs, warns = [], []
    p = Balance()
    p.feed(doc)
    errs += p.errors
    if p.stack:
        errs.append(f"unclosed tags: {p.stack}")
    missing = p.hrefs - p.ids
    if missing:
        errs.append(f"broken anchors: {sorted(missing)}")
    # Tokens: no raw hex outside :root blocks
    style = doc.split("<style>", 1)[1].split("</style>", 1)[0]
    no_root = re.sub(r":root(?:\[data-theme=\"dark\"\]|:not\(\[data-theme\]\))?\s*\{[^}]*\}", "", style)
    rest = no_root + doc.split("</style>", 1)[1]
    hexes = re.findall(r"#[0-9a-fA-F]{3,8}\b", rest)
    if hexes:
        errs.append(f"raw hex outside :root: {sorted(set(hexes))}")
    small = [m for m in re.findall(r"(\d+(?:\.\d+)?)px/", style) if float(m) < 12]
    small += [m for m in re.findall(r"font-size:\s*(\d+(?:\.\d+)?)px", style) if float(m) < 12]
    if small:
        errs.append(f"font sizes below 12px: {small}")
    text = visible_text(doc)
    # Confidentiality: no personal names, internal names or business figures
    bl = os.path.expanduser("~/.config/prakhar-portfolio/blocklist.txt")
    terms = [l.strip() for l in open(bl) if l.strip() and not l.startswith("#")] if os.path.exists(bl) else []
    terms += ["Sudhanshu", "uComment", "go-code", "DSW", "Glean", "Uber One", "Gemini 4", "Neon"]
    for t in terms:
        if re.search(r"(?<![A-Za-z])" + re.escape(t) + r"(?![A-Za-z])", text, re.I):
            errs.append(f"blocked term: {t}")
    if re.search(r"[$€£¥]\s?\d|\b\d+(\.\d+)?\s?(k|m|bn|million|billion)\b|\bpp\b", text, re.I):
        errs.append("possible business figure: " + re.search(r".{30}([$€£¥]\s?\d|\b\d+(\.\d+)?\s?(k|m|bn|million|billion)\b|\bpp\b).{20}", text, re.I).group(0))
    # Readability: sentence length
    prose = " ".join(re.findall(r"<(?:p|li|dd)\b[^>]*>(.*?)</(?:p|li|dd)>", doc.split("<main", 1)[1], re.S))
    prose = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", prose)))
    for sent in re.split(r"(?<=[.!?])\s+", prose):
        w = len(sent.split())
        if w > 34:
            warns.append(f"{w}w: {sent[:90]}…")
    # Governing thought length
    gw = len(GOVERNING.split())
    if not 22 <= gw <= 30:
        errs.append(f"governing thought is {gw} words")
    return errs, warns


def main():
    doc = render()
    errs, warns = check(doc)
    print(f"Governing thought ({len(GOVERNING.split())}w): {GOVERNING}\n")
    for s in S:
        h = re.sub(r"<[^>]+>", "", s["head"])
        print(f"  {s['id']} [{s['depth'][:3]}] {s['sec']:>2}  {h}")
    for w in warns:
        print("WARN", w)
    for e in errs:
        print("ERROR", e)
    if errs:
        sys.exit(1)
    if "--check" not in sys.argv:
        freeze_previous()
        os.makedirs(DECK_DIR, exist_ok=True)
        with open(OUT, "w") as f:
            f.write(doc)
        shutil.copyfile(os.path.join(HERE, "versions.js"), os.path.join(DECK_DIR, "versions.js"))
        manifest = {"editions": [{k: e[k] for k in ("id", "n", "label", "note", "url")} for e in EDITIONS]}
        with open(os.path.join(DECK_DIR, "editions.json"), "w") as f:
            json.dump(manifest, f, indent=1)
            f.write("\n")
        print(f"\nwrote {os.path.relpath(OUT, ROOT)} ({len(doc) // 1024} KB, {len(S)} slides), "
              f"edition {EDITION['n']} · {EDITION['label']}; {len(EDITIONS)} editions in editions.json")


def freeze_previous():
    """Before overwriting the latest page, copy it to its own dated folder if that edition isn't frozen yet."""
    if not os.path.exists(OUT):
        return
    doc = open(OUT).read()
    m = re.search(r"data-edition='([\w-]+)'", doc)
    # The first edition was published before the switcher existed.
    old_id = m.group(1) if m else EDITIONS[0]["id"]
    if old_id == EDITION["id"]:
        return
    dest = os.path.join(DECK_DIR, old_id, "index.html")
    if os.path.exists(dest):
        return
    if old_id not in {e["id"] for e in EDITIONS}:
        sys.exit(f"ERROR: the current page is edition {old_id}, which isn't in EDITIONS")
    if not m:
        doc = doc.replace("</body>", SWITCHER.format(id=old_id) + "\n</body>", 1)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w") as f:
        f.write(doc)
    print(f"froze edition {old_id} at {os.path.relpath(dest, ROOT)}")


if __name__ == "__main__":
    main()
