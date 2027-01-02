#!/usr/bin/env python3
"""Validate work/cards.json, check it for confidential content, and regenerate llms.txt.

Usage:
  python3 bin/build-portfolio.py            # validate + lint + write llms.txt and the story pages
  python3 bin/build-portfolio.py --check    # validate + lint only (non-zero exit on errors)
  python3 bin/build-portfolio.py --figures  # also print every number found, for human review

Confidentiality lint has two layers:
  1. Generic patterns in this file (currency amounts, $/M/K/B magnitudes, "million", etc.).
  2. A private blocklist (names, vendors, internal codenames) kept OUTSIDE this public repo at
     ~/.config/prakhar-portfolio/blocklist.txt, because listing those terms here would leak them.
Figures that are deliberately withheld are written as "<redacted>".
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "work", "cards.json")
LLMS = os.path.join(ROOT, "llms.txt")
BLOCKLIST = os.path.expanduser("~/.config/prakhar-portfolio/blocklist.txt")

ROLES = {
    "Uber · Strategy and Planning",
    "Uber · Consumer Strategy and Operations",
    "NRI India · Consulting",
    "NRI India · Automotive Industry Consulting",
}
STATUSES = {"adopted", "launched", "delivered", "in progress", "not launched"}
ROLE_FIT = {"Strategy & Ops", "BizOps", "Product Ops", "Consulting", "Growth & Monetization", "Chief of Staff"}
THEMES = {"Strategy", "Research", "Analysis", "Measurement", "Project management", "Execution"}
REQUIRED = ["id", "title", "period", "role", "company", "markets", "geos", "industries", "themes", "skills",
            "tools", "role_fit", "headline", "trigger", "problem", "what_i_did", "artifacts", "outcome",
            "outcome_status", "learning", "related", "merged_from", "rank"]
RETIRED = ["reach_out_when", "domains", "method_and_execution", "impact_or_learning", "ownership"]
TEXT_FIELDS = ["title", "headline", "trigger", "problem", "artifacts", "outcome", "learning"]

GENERIC = [
    # Public consumer prices "$0" and "$0.99" (delivery-fee promotions) are allowed.
    (r"[$€£¥]\s?(?!0(\.99)?(?![\d.]))\d", "currency amount"),
    (r"\b(USD|AUD|NZD|JPY|TWD|INR|SGD)\s?\d", "currency amount"),
    (r"\b\d+(\.\d+)?\s?(k|K|m|M|bn|B)\b", "magnitude suffix (k/M/B)"),
    (r"\b(million|billion|thousand)s?\b", "magnitude word"),
    (r"\b\d+(\.\d+)?\s?%\s+(market\s+)?(share|category position)\b", "share level"),
    (r"\b(over|above|below|under|ahead of|vs\.?|versus)\s+plan\b", "plan comparison"),
]
# Phrases the patterns above would stop, each with the reason it is fine. Keep them exact.
APPROVED = [
    "50 million members",                    # Uber's own figure, reported May 2026
    "55 million members",                    # Uber's own figure, Q3 2026 prepared remarks
    "$18M",                                  # Battery client's published capital for its India company (135 crore rupees, Nov 2021)
    "millions of dollars",                   # Prakhar, Dec 23 2026: "millions is a safe number to say". Never a number
]


def card_text(c):
    parts = [str(c.get(k, "")) for k in TEXT_FIELDS]
    parts += [b.get("summary", "") + " " + b.get("detail", "") for b in c.get("what_i_did", [])]
    parts += c.get("skills", []) + c.get("tools", [])
    return "\n".join(parts)


def magnitudes(text):
    """What the generic patterns find in a text, once the approved phrases are taken out."""
    text = text.replace("\u00a0", " ")
    for phrase in APPROVED:
        text = text.replace(phrase, "")
    return [(why, m.group(0)) for pat, why in GENERIC for m in re.finditer(pat, text)]


def load_blocklist():
    if not os.path.exists(BLOCKLIST):
        return None
    terms = []
    for line in open(BLOCKLIST, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            terms.append(line)
    return terms


def validate(data):
    errs, warns = [], []
    ids = set()
    for c in data["cards"]:
        cid = c.get("id", "?")
        if cid in ids:
            errs.append(f"{cid}: duplicate id")
        ids.add(cid)
        for k in REQUIRED:
            if k not in c:
                errs.append(f"{cid}: missing field '{k}'")
        for k in RETIRED:
            if k in c:
                errs.append(f"{cid}: retired field '{k}' present")
        if c.get("role") not in ROLES:
            errs.append(f"{cid}: unknown role label {c.get('role')!r}")
        if c.get("outcome_status") not in STATUSES:
            errs.append(f"{cid}: bad outcome_status {c.get('outcome_status')!r}")
        bad_fit = set(c.get("role_fit", [])) - ROLE_FIT
        if bad_fit:
            errs.append(f"{cid}: unknown role_fit {sorted(bad_fit)}")
        bad_theme = set(c.get("themes", [])) - THEMES
        if bad_theme:
            errs.append(f"{cid}: unknown themes {sorted(bad_theme)}")
        did = c.get("what_i_did", [])
        if not (3 <= len(did) <= 4) or not all(isinstance(b, dict) and b.get("summary") and b.get("detail") for b in did):
            errs.append(f"{cid}: what_i_did must be 3-4 {{summary, detail}} items")
        if len(c.get("headline", "").split()) > 45:
            warns.append(f"{cid}: headline over 45 words")
    for c in data["cards"]:
        for r in c.get("related", []):
            if r not in ids:
                warns.append(f"{c['id']}: related id {r} not found")
    return errs, warns


def lint(data):
    errs = []
    terms = load_blocklist()
    if terms is None:
        print(f"WARNING: private blocklist not found at {BLOCKLIST}; only generic checks ran.", file=sys.stderr)
        terms = []
    blobs = [(c["id"], card_text(c)) for c in data["cards"]]
    blobs.append(("profile", json.dumps(data.get("profile", {}), ensure_ascii=False)))
    for cid, text in blobs:
        errs += [f"{cid}: {why}: '{hit}'" for why, hit in magnitudes(text)]
        for t in terms:
            if re.search(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", text, re.IGNORECASE):
                errs.append(f"{cid}: private term: '{t}'")
    return errs


def figures(data):
    for c in data["cards"]:
        text = card_text(c)
        hits = sorted(set(m.group(0) for m in re.finditer(r"[^.;\n]{0,40}\b\d[\d.,]*\s?(%|x|pp|points?)?[^.;\n]{0,30}", text)))
        red = text.count("<redacted>")
        if hits or red:
            print(f"\n{c['id']} — {c['title']}  (<redacted> x{red})")
            for h in hits:
                print("   ·", h.strip())


def render_side_projects():
    """Side projects built with AI, from _data/ai_experiments.yml (the /ai/ page's source)."""
    path = os.path.join(ROOT, "_data", "ai_experiments.yml")
    try:
        import yaml
    except ImportError:
        return []
    if not os.path.exists(path):
        return []
    items = yaml.safe_load(open(path, encoding="utf-8")) or []
    out = ["## Side projects built with AI",
           "> Built outside work, with AI coding and writing tools, from idea to working version. Full list: https://prakharsingh.com/ai/"]
    gpath = os.path.join(ROOT, "_data", "ai_groups.yml")
    groups = yaml.safe_load(open(gpath, encoding="utf-8")) if os.path.exists(gpath) else []
    sections = [(g["title"], [e for e in items if e.get("group") == g["key"]]) for g in groups]
    rest = [e for e in items if e.get("group") not in {g["key"] for g in groups}]
    if rest:
        sections.append(("Other", rest))
    for title, entries in sections:
        if not entries:
            continue
        out.append(f"### {title}")
        for e in sorted(entries, key=lambda e: not e.get("line")):
            url = e["url"] if e["url"].startswith("http") else "https://prakharsingh.com" + e["url"]
            detail = f" ({e['detail']})" if e.get("detail") else ""
            out.append(f"- {e['title']}, {e.get('date', '')}{detail}: {e['summary']} {url}")
    out.append("")
    return out


def render_stories():
    """The Work page's stories: the short version of the work, in order of what it moved."""
    out = ["## Selected work, in order of impact",
           "> Each story leads to one result. The cards behind it are in full below."]
    for s in stories():
        out += [f"### {s['title']}",
                f"- {s['meta']} · Skills: {', '.join(story_skills(s))} · Cards: {', '.join(s['cases'])}"]
        out += [f"- The problem: {plain(s['hook'])} {s['catch']}",
                f"- What I did: {' '.join(plain(b['text']) for b in s['steps'])}",
                f"- On the record: {plain(s['record'])}",
                f"- My part: {s['part']}",
                f"- Results: {' '.join(s['results'])}",
                f"- Page: https://prakharsingh.com{story_url(s)}"]
    out.append("")
    return out


def render_questions():
    """The Work page's other questions, with the projects behind each."""
    out = ["## Other questions I've worked on",
           "> The rest of the work, grouped by the question it answers. The cards behind each are in full below."]
    for x in questions():
        out += [f"### {x['question']}",
                f"- {x['meta']} · Skill: {x['strength']} · Cards: {', '.join(x['projects'])}",
                f"- In short: {x['answer']}",
                f"- Result: {x['stat']} {x['stat_label']}"]
        out += [f"- {w['label']}: {w['text']}" for w in x["work"]]
        out.append(f"- Page: https://prakharsingh.com/work/#{x['key']}")
    out.append("")
    return out


def render_llms(data):
    p = data.get("profile", {})
    out = [f"# {data['title']}", ""]
    for line in [data.get("note"), data.get("usage_policy"), data.get("ordering"),
                 "Structured version: https://prakharsingh.com/work/cards.json",
                 "The short version, for people: https://prakharsingh.com/work/"]:
        if line:
            out.append(f"> {line}")
    out.append("")
    if p.get("at_a_glance"):
        out.append("## At a glance")
        out += [f"- {g}" for g in p["at_a_glance"]]
        out.append("")
    if p:
        out += ["## Profile", f"- Headline: {p.get('headline', '')}"]
        if p.get("thread"):
            out.append(f"- Career thread: {p['thread']}")
        for s in p.get("strengths", []):
            out.append(f"- Strength: {s['strength']} (cards: {', '.join(s.get('cards', []))})")
        if p.get("ai_use"):
            out.append(f"- How I work with AI: {p['ai_use']}")
        if p.get("tools"):
            out.append(f"- Tools: {', '.join(p['tools'])}")
        out.append("")
        if p.get("timeline"):
            out.append("## Career timeline")
            for t in p["timeline"]:
                out.append(f"- {t}")
            out.append("")
        if p.get("education"):
            out.append("## Education")
            for e in p["education"]:
                out.append(f"- {e}")
            out.append("")
    out += render_side_projects()
    out += render_stories()
    out += render_questions()
    story_of = {cid: s for s in stories() for cid in s["cases"]}
    question_of = {cid: x for x in questions() for cid in x["projects"]}
    for c in sorted(data["cards"], key=lambda c: c["rank"]):
        out += [f"## {c['id']} — {c['title']}",
                f"- Rank: {c['rank']}"]
        if c["id"] in story_of:
            s = story_of[c["id"]]
            out.append(f"- Part of the story: {s['title']} (https://prakharsingh.com{story_url(s)}#{c['id'].lower()})")
        if c["id"] in question_of:
            x = question_of[c["id"]]
            out.append(f"- Part of the question: {x['question']} (https://prakharsingh.com/work/#{x['key']})")
        out += [
                f"- Period: {c['period']}",
                f"- Role: {c['role']}",
                f"- Markets: {', '.join(c['markets'])}",
                f"- Tags: {' · '.join([c['company']] + c['geos'] + c['industries'] + c['themes'])}",
                f"- Relevant to: {', '.join(c['role_fit'])}",
                f"- Skills: {', '.join(c['skills'])}"]
        if c["tools"]:
            out.append(f"- Tools: {', '.join(c['tools'])}")
        out += [f"- Headline: {c['headline']}",
                f"- Context: {c['trigger']}",
                f"- Problem: {c['problem']}",
                "- What I did:"]
        out += [f"  - {b['summary']}: {b['detail']}" for b in c["what_i_did"]]
        out += [f"- Artifacts: {c['artifacts']}",
                f"- Outcome ({c['outcome_status']}): {c['outcome']}",
                f"- What I learned: {c['learning']}"]
        if c["related"]:
            out.append(f"- Related: {', '.join(c['related'])}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


CASES_DIR = os.path.join(ROOT, "work", "cases")

# Until Dec 2026 each of these cards had its own page, /work/cases/<id>/. Those addresses now forward to
# the story or the question that holds the card. Keep the list: the old links are out in the world.
OLD_CASE_PAGES = ["C02", "C20", "C23", "C28", "C33", "C45", "C80", "C83"]


def stories():
    """The Work page's stories (_data/work_featured.yml), in rank order."""
    import yaml
    return yaml.safe_load(open(os.path.join(ROOT, "_data", "work_featured.yml"), encoding="utf-8"))


def questions():
    """What the stories don't cover, as a few questions (_data/work_more.yml), in page order."""
    import yaml
    return yaml.safe_load(open(os.path.join(ROOT, "_data", "work_more.yml"), encoding="utf-8"))


def story_skills(s):
    """The strength each step shows."""
    return [b["strength"] for b in s["steps"]]


def plain(html):
    """Story text without its links, for llms.txt and descriptions."""
    return re.sub(r"<[^>]+>", "", html).replace("\u00a0", " ")


def story_url(s):
    return f"/work/cases/{s['slug']}/"


def check_stories(data):
    """Each story and question points at real cards, no card sits in two of them, and old pages have somewhere to go."""
    ids = {c["id"] for c in data["cards"]}
    errs, seen = [], {}
    for s in stories():
        for cid in s["cases"]:
            if cid not in ids:
                errs.append(f"story {s['slug']}: no card {cid} in cards.json")
            if cid in seen:
                errs.append(f"story {s['slug']}: {cid} is already in {seen[cid]}")
            seen[cid] = s["slug"]
        text = json.dumps(s, ensure_ascii=False)
        errs += [f"story {s['slug']}: {why}: '{hit}'" for why, hit in magnitudes(text)]
        for t in load_blocklist() or []:
            if re.search(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", text, re.IGNORECASE):
                errs.append(f"story {s['slug']}: private term: '{t}'")
    for x in questions():
        for cid in x["projects"]:
            if cid not in ids:
                errs.append(f"question {x['key']}: no card {cid} in cards.json")
            if cid in seen:
                errs.append(f"question {x['key']}: {cid} is already in {seen[cid]}")
            seen[cid] = x["key"]
        text = json.dumps(x, ensure_ascii=False)
        errs += [f"question {x['key']}: {why}: '{hit}'" for why, hit in magnitudes(text)]
        for t in load_blocklist() or []:
            if re.search(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", text, re.IGNORECASE):
                errs.append(f"question {x['key']}: private term: '{t}'")
    errs += [f"{cid}: is in neither a story nor a question, so it has nowhere to forward to" for cid in OLD_CASE_PAGES if cid not in seen]
    errs += [f"{cid}: had its own page, so it must stay in cards.json" for cid in OLD_CASE_PAGES if cid not in ids]
    return errs


def q(v):
    return json.dumps(str(v), ensure_ascii=False)


def nice_period(p):
    """'2024-03 to 2026-05' -> 'Mar 2024 to May 2026'."""
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    def one(x):
        x = x.strip()
        if x == "present":
            return "now"
        y, _, m = x.partition("-")
        return (months[int(m) - 1] + " " + y) if m else y
    return " to ".join(one(x) for x in p.split(" to "))


def withheld(text):
    return text.replace("(<redacted>)", "(figure withheld)").replace("<redacted>", "a withheld figure")


def case_fold(c):
    """One card in full, as a row that opens on the story page."""
    out = [f'<details class="fold" id="{c["id"].lower()}">',
           f'<summary><span class="fold-title">{c["title"].replace("'", "’")}</span><span class="fold-toggle" aria-hidden="true"></span></summary>',
           '<div class="fold-body" markdown="1">', "",
           f"*{nice_period(c['period'])}*", "",
           c["trigger"], "", "**The job:** " + c["problem"], ""]
    out += [f"- **{b['summary']}.** {b['detail']}" for b in c["what_i_did"]]
    out += ["", "**The result:** " + c["outcome"], "", "**What I learned:** " + c["learning"], ""]
    if c["tools"]:
        out += ["**Tools:** " + ", ".join(c["tools"]), ""]
    out += ["</div>", "</details>"]
    return out


def write_cases(data):
    """One static page per story (work/cases/<slug>.md), readable by people and crawlers, plus a
    forwarding page for each address in OLD_CASE_PAGES. The story comes from work_featured.yml and
    the full cases under it from cards.json."""
    cards = {c["id"]: c for c in data["cards"]}
    items = stories()
    note = "<!-- Generated by bin/build-portfolio.py from _data/work_featured.yml and work/cards.json. Edit those, then rerun. -->"
    os.makedirs(CASES_DIR, exist_ok=True)
    pages = {}
    for i, s in enumerate(items):
        own = [cards[cid] for cid in s["cases"]]
        nxt = items[(i + 1) % len(items)]
        og = "case-" + s["slug"]
        if not os.path.exists(os.path.join(ROOT, "assets", "og", og + ".jpg")):
            og = "work"
        fm = ["---", "layout: case", "width: home", f"title: {q(s['title'])}", f"permalink: {story_url(s)}",
              f"description: {q(plain(s['hook']) + ' ' + s['line'])}", f"image: /assets/og/{og}.jpg",
              f"eyebrow: {q('Work · ' + s['meta'])}", f"lede: {q(s['line'])}",
              f"stat: {q(s['stat'])}", f"stat_label: {q(s['stat_label'])}",
              f"next_story: {nxt['slug']}", f"skills: {q(', '.join(story_skills(s)))}", f"learned: {q(own[0]['learning'])}"]
        # everything above the full projects comes from work_featured.yml (_layouts/case.html)
        fm += [f"story: {s['slug']}", "---", "", note, "", '<div class="folds case-folds">']
        for c in own:
            fm += case_fold(c)
        fm += ["</div>", ""]
        pages[s["slug"] + ".md"] = "\n".join(withheld(l) for l in fm)
    for cid in OLD_CASE_PAGES:
        s = next((s for s in items if cid in s["cases"]), None)
        x = next((x for x in questions() if cid in x["projects"]), None)
        pages[cid.lower() + ".md"] = "\n".join([
            "---", "layout: forward", f"title: {q(s['title'] if s else x['question'])}", f"permalink: /work/cases/{cid.lower()}/",
            f"to: {story_url(s) if s else '/work/'}", f"anchor: {cid.lower() if s else x['key']}", "sitemap: false", "---", "", note, ""])
    for name, text in pages.items():
        open(os.path.join(CASES_DIR, name), "w", encoding="utf-8").write(text)
    for fn in os.listdir(CASES_DIR):
        if fn.endswith(".md") and fn not in pages:
            os.remove(os.path.join(CASES_DIR, fn))
    print(f"wrote {len(items)} story pages and {len(pages) - len(items)} forwarding pages in work/cases/")


def main():
    data = json.load(open(CARDS, encoding="utf-8"))
    errs, warns = validate(data)
    errs += lint(data)
    errs += check_stories(data)
    for w in warns:
        print("warn:", w)
    for e in errs:
        print("ERROR:", e)
    if "--figures" in sys.argv:
        figures(data)
    n_red = sum(card_text(c).count("<redacted>") for c in data["cards"])
    print(f"{len(data['cards'])} cards · {len(errs)} errors · {len(warns)} warnings · {n_red} <redacted> markers")
    if errs:
        sys.exit(1)
    if "--check" not in sys.argv:
        open(LLMS, "w", encoding="utf-8").write(render_llms(data))
        print(f"wrote {os.path.relpath(LLMS, ROOT)}")
        write_cases(data)


if __name__ == "__main__":
    main()
