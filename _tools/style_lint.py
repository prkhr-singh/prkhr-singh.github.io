#!/usr/bin/env python3
"""Style check for prakharsingh.com. Enforces STYLE_GUIDE.md.

Run from the repo root:  python3 _tools/style_lint.py
Exit code 1 (with a list of problems) if anything breaks the guide.
Runs on every pull request and push to main (.github/workflows/style-check.yml).

To allow a single deliberate exception, end the CSS line with  /* style-ok: <reason> */
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_FILES = ["assets/css/site.css", "assets/css/overrides.css", "assets/css/home.css", "_includes/short.css"]

# ---- The guide, as data ---------------------------------------------------------------
FONT_SIZES = {"inherit", "1em", "100%"}                       # plus var(--fs-*)
FONT_WEIGHTS = {"400", "600", "inherit", "normal"}
LETTER_SPACING = {"-0.04em", "-0.02em", "-0.01em", "0", ".1em", "normal", "inherit"}
RADII = {"var(--radius)", "var(--radius-sm)", "99px", "50%", "0", "inherit"}
SPACING_REM = {0, .25, .5, .75, 1, 1.5, 2, 3, 4, 6}         # the spacing scale, in rem
TOKEN_BLOCKS = {":root", ':root[data-theme="dark"]', ":root:not([data-theme])"}
# Gradients are allowed only for link underlines.
GRADIENT_OK = re.compile(r"h[1-4] a\b")
# Cards are flat (Dec 2026, editorial): no shadow on a card, nothing lifts, tilts or zooms on hover.
CARD_SEL = re.compile(r"\.(card|featured|pf-path|nri-card)\b")

COPY_GLOBS = ["index.html", "*.md", "ai/*.md", "personal/*.md", "work/*.md", "_posts/*.md",
              "_data/*.yml", "_includes/*.html", "_layouts/*.html"]
COPY_SKIP = {"README.md", "AGENTS.md", "STYLE_GUIDE.md", "CLAUDE.md"}

# Words that keep their capitals in a sentence-case title.
PROPER = r"""AI|I|I'm|I’m|Sukoon|Uber|Uber One|Uber Eats|ANZ|APAC|NRI|IIT|IIT Bombay|IIT-JEE|Bombay|Melbourne|India|Indian|
Australia|Australian|Japan|Japan's|Japan’s|Taiwan|Sri Lanka|Madhya Pradesh|Kota|Goldman Sachs|Indus Insights|Cearet|Menulog|
Claude|Wheel or Wire|The Next Jobs|The Next Republic|Next Jobs|Next Republic|How I AI|After AI|The Digital Self|Digital Self|
Mercor|Waurnvale|Abbotsford|Jekyll|GitHub|Google|X|CV|EV|SQL|GM|PMO"""
PROPER_RE = re.compile(r"\b(" + "|".join(p.strip() for p in PROPER.split("|") if p.strip()) + r")\b")
# Words the guide rules out of site copy (see "Voice and copy"). "Leverage" the noun is fine, the verb is not.
BANNED = re.compile(r"\b(leverag(?:ing|ed|es)|delv(?:e|es|ing)|passionate|journey|game[- ]changer\w*|stakeholders?)\b", re.I)
SMALL = {"a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with", "at", "by", "from", "as", "vs"}

# Card copy limits (words). Field paths are checked in these data files.
LIMITS = {
    "title": 8,      # card titles
    "line": 15,      # card lines, taglines, outcomes, ledes
    "figure": 3,     # the three results under an open hill on the home page
    "hook": 20,      # a Work story's opening line
    "catch": 15,     # the line under it: what made it hard
    "strength": 3,   # the strength a story step shows
    "context": 12,   # a side project's sentence of context, before its question
    "ask": 10,       # one of the other questions on Work, or a side project's
    "answer": 32,    # the answer under it
    "label": 5,      # the label of an example in it
    "example": 25,   # the example
}

# A Work label: company and years. The names are in STYLE_GUIDE.md, "Names".
META = r"(Uber|NRI Consulting) · \d{4}(–\d{2})?"
# Uber roles name the job family and the region, never a level.
LEVELS = re.compile(r"\b(?:Senior Manager|(?:Senior )?(?:Strategy and Planning|Consumer Strategy and Operations) (?:Associate|Manager))\b", re.I)
NAME_GLOBS = COPY_GLOBS + ["short.html", "work/cases/*.md"]

problems = []


def report(path, line, msg):
    problems.append(f"{path}:{line}: {msg}")


# ---- CSS ---------------------------------------------------------------------------------
def css_rules(text):
    """Yield (selector, body, line_of_body_start, in_print) for innermost rules."""
    depth_stack = []
    for m in re.finditer(r"([^{}]*)\{([^{}]*)\}", text):
        sel = " ".join(re.sub(r"/\*.*?\*/", "", m.group(1), flags=re.S).split())
        start = text.count("\n", 0, m.start(2)) + 1
        before = text[:m.start()]
        in_print = before.rfind("@media print") > before.rfind("}\n}") and "@media print" in before[-400:]
        yield sel, m.group(2), start, in_print


def check_css(path):
    text = open(os.path.join(ROOT, path)).read()
    for sel, body, start, in_print in css_rules(text):
        if sel.startswith("@font-face"):
            continue
        is_tokens = sel in TOKEN_BLOCKS
        for dm in re.finditer(r"([a-z-]+)\s*:\s*([^;]+)", body):
            prop, val = dm.group(1), dm.group(2).strip()
            line = start + body.count("\n", 0, dm.start())
            src_line = text.splitlines()[line - 1] if line - 1 < len(text.splitlines()) else ""
            if "style-ok:" in src_line:
                continue
            val_nc = re.sub(r"/\*.*?\*/", "", val).strip()
            if is_tokens:
                continue
            svg_text = sel.endswith(" text")
            if prop == "font-size":
                if not (val_nc.startswith("var(--fs-") or val_nc in FONT_SIZES):
                    report(path, line, f"font-size {val_nc} in '{sel}': use a --fs-* token")
            elif prop == "font" and val_nc != "inherit" and not svg_text:
                if not re.search(r"var\(--fs-[a-z0-9]+\)", val_nc):
                    report(path, line, f"font shorthand {val_nc} in '{sel}': size must be a --fs-* token")
                w = re.match(r"(\d{3})\b", val_nc)
                if w and w.group(1) not in FONT_WEIGHTS:
                    report(path, line, f"font weight {w.group(1)} in '{sel}': use 400 or 600")
            elif prop == "font-weight" and val_nc not in FONT_WEIGHTS:
                report(path, line, f"font-weight {val_nc} in '{sel}': use 400 or 600")
            elif prop == "letter-spacing" and val_nc not in LETTER_SPACING:
                report(path, line, f"letter-spacing {val_nc} in '{sel}': use -0.04em (hill figures only), -0.02em, -0.01em, 0 or .1em")
            elif prop == "border-radius":
                parts = val_nc.split()
                if not all(p in RADII for p in parts):
                    report(path, line, f"border-radius {val_nc} in '{sel}': use var(--radius-sm), var(--radius), 99px or 50%")
            elif prop == "box-shadow":
                ring = all(re.match(r"\s*(inset\s+)?0 0 0 [\d.]+px\s+var\(--[a-z0-9-]+\)\s*$", p) for p in val_nc.split(","))
                ok = val_nc == "none" or ring or val_nc == "var(--shadow)"
                if not ok:
                    report(path, line, f"box-shadow in '{sel}': use var(--shadow) or a 0 0 0 ring")
                elif val_nc == "var(--shadow)" and CARD_SEL.search(sel):
                    report(path, line, f"box-shadow on '{sel}': cards are flat, use a hairline")
            elif re.match(r"(padding|margin|gap|row-gap|column-gap)(-|$)", prop):
                for n in re.findall(r"(?<![\w.])-?(\d*\.?\d+)rem", val_nc):
                    if float(n) not in SPACING_REM:
                        report(path, line, f"{prop} {n}rem in '{sel}': off the spacing scale (0 .25 .5 .75 1 1.5 2 3 4 6)")
            if prop.startswith("border") and re.search(r"\b(dashed|dotted)\b", val_nc):
                report(path, line, f"{prop} {val_nc} in '{sel}': borders are solid hairlines or nothing")
            if prop == "transform" and ":hover" in sel and val_nc != "none" and not re.fullmatch(r"translateX\([^)]*\)", val_nc) and ".icon" not in sel:
                report(path, line, f"hover transform {val_nc} in '{sel}': nothing lifts, tilts or zooms on hover (an arrow may nudge sideways)")
            if not in_print and not prop.endswith("mask") and re.search(r"#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(", val_nc):
                report(path, line, f"raw colour in '{sel}' ({prop}): use a colour token from :root")
            if "gradient(" in val_nc and not prop.endswith("mask") and not GRADIENT_OK.search(sel) \
                    and "currentColor, currentColor" not in val_nc:
                report(path, line, f"gradient in '{sel}': no gradients (only link underlines)")


# ---- Illustrations -------------------------------------------------------------------------
def check_art():
    path = "_includes/card-art.html"
    text = open(os.path.join(ROOT, path)).read()
    for m in re.finditer(r'when "([^"]+)"', text):
        if not m.group(1).startswith("poster-"):
            report(path, text.count("\n", 0, m.start()) + 1, f"card-art '{m.group(1)}' is not a layered poster")
    names = set(re.findall(r'when "([^"]+)"', text))
    for f in glob.glob(os.path.join(ROOT, "**/*.md"), recursive=True) + glob.glob(os.path.join(ROOT, "_data/*.yml")) + \
            glob.glob(os.path.join(ROOT, "_includes/*.html")) + glob.glob(os.path.join(ROOT, "_layouts/*.html")):
        rel = os.path.relpath(f, ROOT)
        if rel.startswith(("archive/", "_site/", "node_modules/")) or rel in COPY_SKIP:
            continue
        t = open(f).read()
        for m in re.finditer(r'card-art\.html name="([^"]+)"|\b(?:art|poster): (poster-[\w-]+|[a-z]+)\s*$', t, re.M):
            n = m.group(1) or m.group(2)
            if n and "{" not in n and n not in names:
                report(rel, t.count("\n", 0, m.start()) + 1, f"unknown illustration '{n}' (draw a poster-* in card-art.html)")


# ---- Copy ------------------------------------------------------------------------------------
def visible_text_lines(path, text):
    """Lines of copy, skipping front-matter keys that are not shown, code fences, comments and CSS/JS."""
    in_code = False
    in_comment = False
    in_block = False
    fm = 0
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if path.endswith(".md") and s == "---" and fm < 2:
            fm += 1
            continue
        if path.endswith(".md") and fm == 1 and s.startswith("#"):
            continue
        if s.startswith("```"):
            in_code = not in_code
            continue
        if "{%- comment" in s or "{% comment" in s:
            in_comment = True
        if in_comment:
            if "endcomment" in s:
                in_comment = False
            continue
        if re.match(r"<(script|style)\b", s) and not re.search(r"</(script|style)>", s):
            in_block = True
        if in_block:
            if re.search(r"</(script|style)>", s):
                in_block = False
            continue
        if in_code or s.startswith("#") and path.endswith(".yml"):
            continue
        yield i, line


def prose(line):
    """The words a reader sees on a line, without markup, Liquid, entities, inline code or inline CSS/JS."""
    if re.search(r"<(script|style)\b|style=|^\s*[.#@:][\w-]*[^:]*\{|=>|\bfunction\b|\bconst\b|\blet\b", line):
        return ""
    line = re.sub(r"`[^`]*`|\{\{.*?\}\}|\{%.*?%\}|<[^>]+>|&#?\w+;|https?://\S+", " ", line)
    return line


def words(s):
    s = re.sub(r"\{\{.*?\}\}|\{%.*?%\}|<[^>]+>|\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return [w for w in re.split(r"\s+", s.strip()) if re.search(r"[A-Za-z0-9]", w)]


def title_case(title):
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    parts = [p for p in re.split(r"(?<=[.?!])\s+", title) if p.strip()]
    if len(parts) > 1:
        return any(title_case(p) for p in parts)
    t = PROPER_RE.sub("", title)
    t = re.sub(r"^\W*\w+", "", t)                      # first word may be capitalised
    t = re.sub(r":\s*", ": ", t)
    caps = [w for w in re.findall(r"\b[A-Za-z][\w’'-]*", t) if w[0].isupper() and w.lower() not in SMALL]
    return len(caps) >= 2


def check_copy():
    files = set()
    for g in COPY_GLOBS:
        files.update(os.path.relpath(f, ROOT) for f in glob.glob(os.path.join(ROOT, g)))
    for rel in sorted(files - COPY_SKIP):
        text = open(os.path.join(ROOT, rel)).read()
        for i, line in visible_text_lines(rel, text):
            if "—" in line or "&mdash;" in line:
                report(rel, i, "em dash in copy: use a full stop, comma or colon")
            if re.search(r"\]\((?:https://prakharsingh\.com)?/20\d\d/\d\d/", line):
                report(rel, i, "dated link to an essay: use /writing/<name>/")
            if rel in ("writing.md", "personal.md", "_layouts/post.html") and re.search(r"\b(?:p|post|page)\.date\b(?!\s*\|\s*date: \"%Y\")", line):
                report(rel, i, "essays show their year and no exact date")
            bm = BANNED.search(prose(line)) if rel.endswith((".md", ".yml")) else None
            if bm:
                report(rel, i, f"word the guide avoids: {bm.group(0)!r}")
            if rel.endswith((".md", ".yml")) and ";" in prose(line):
                report(rel, i, "semicolon in copy: split into two sentences or use a comma")
            # Titles: front matter and data `title:` fields, and markdown/HTML headings.
            m = re.match(r'\s*(?:-\s*)?title:\s*"?(.*?)"?\s*$', line) if rel.endswith((".md", ".yml")) else None
            if m and rel not in ("_data/consumption.yml", "_data/travel_photos.yml") and m.group(1):
                if title_case(m.group(1)):
                    report(rel, i, f"title not in sentence case: {m.group(1)!r}")
            h = re.match(r"\s*#{1,4}\s+(.*)", line) if rel.endswith(".md") else None
            if h and title_case(h.group(1)):
                report(rel, i, f"heading not in sentence case: {h.group(1)!r}")
            for hm in re.finditer(r"<h[1-3][^>]*>(.*?)</h[1-3]>", line):
                inner = re.sub(r"<[^>]+>|\{\{.*?\}\}|\{%.*?%\}", "", hm.group(1))
                if inner.strip() and title_case(inner):
                    report(rel, i, f"heading not in sentence case: {inner.strip()!r}")
            for lm in re.finditer(r'<p class="lede[^"]*">(.*?)</p>', line):
                if len(words(lm.group(1))) > LIMITS["line"]:
                    report(rel, i, f"lede over {LIMITS['line']} words")


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for n, v in enumerate(obj):
            yield from walk(v, f"{path}[{n}]")
    else:
        yield path, obj


def check_names():
    """Regions are written out on every page, and Uber roles have no level."""
    for path in sorted({p for g in NAME_GLOBS for p in glob.glob(os.path.join(ROOT, g))}):
        rel = os.path.relpath(path, ROOT)
        if rel in COPY_SKIP:
            continue
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            for m in re.finditer(r"\b(ANZ|APAC)\b", line):
                say = "“Australia”, or “Australia and New Zealand”" if m.group(1) == "ANZ" else "“Asia Pacific”, or “five markets”"
                where = " (edit work/cards.json, then rerun bin/build-portfolio.py)" if rel.startswith("work/cases/") else ""
                report(rel, n, f"{m.group(1)} on a page: say {say}{where}")
    for rel in sorted({os.path.relpath(p, ROOT) for g in NAME_GLOBS + ["work/cards.json", "llms.txt"] for p in glob.glob(os.path.join(ROOT, g))} - COPY_SKIP):
        for n, line in enumerate(open(os.path.join(ROOT, rel), encoding="utf-8"), 1):
            for m in LEVELS.finditer(line):
                report(rel, n, f"“{m.group(0)}”: Uber roles have no level, name the job family and region")


def check_card_lengths():
    try:
        import yaml  # PyYAML ships with most Pythons on CI; skip quietly if missing
    except ImportError:
        print("note: PyYAML not installed, card length checks skipped")
        return
    rules = {
        "_data/home.yml": [(r"\.hero_role$", "title"), (r"\.(building|about)_title$", "title"), (r"\.building_line$", "line"),
                           (r"\.about_chapters\[\d+\]\.(title|line)$", "line")],
        "_data/work_more.yml": [(r"\.question$", "ask"), (r"\.answer$", "answer"), (r"\.stat$", "figure"), (r"\.stat_label$", "ask"),
                                (r"\.strength$", "strength"), (r"\.label$", "label"), (r"\.work\[\d+\]\.text$", "example")],
        "_data/work_featured.yml": [(r"^\[\d+\]\.title$", "title"), (r"^\[\d+\]\.(line|also)$", "line"), (r"^\[\d+\]\.proof\[\d+\]\.text$", "line"), (r"^\[\d+\]\.proof\[\d+\]\.figure$", "figure"),
                                     (r"^\[\d+\]\.hook$", "hook"), (r"^\[\d+\]\.catch$", "catch"), (r"\.strength$", "strength")],
        "_data/ai_experiments.yml": [(r"\.does$", "title"), (r"\.context$", "context"), (r"\.ask$", "ask"), (r"\.line$", "line")],
    }
    for rel, checks in rules.items():
        data = yaml.safe_load(open(os.path.join(ROOT, rel)))
        for p, v in walk(data):
            if not isinstance(v, str):
                continue
            for pat, kind in checks:
                if re.search(pat, p) and len(words(v)) > LIMITS[kind]:
                    report(rel, 0, f"{p} is {len(words(v))} words, limit {LIMITS[kind]}: {v[:60]!r}")
    # Work stories: each says what I owned and what changed, so a shared result stays fair. It is told through
    # its tension: a headline, the catch, four steps with a strength each, public links and a picture.
    scenes = open(os.path.join(ROOT, "_includes/story-scene.html")).read()
    for s in yaml.safe_load(open(os.path.join(ROOT, "_data/work_featured.yml"))):
        steps = s.get("steps") or []
        for k in ("slug", "cases", "title", "meta", "line", "stat", "stat_label", "part", "steps", "results", "proof",
                  "hook", "catch", "record"):
            if not s.get(k):
                report("_data/work_featured.yml", 0, f"{s.get('title')!r}: story has no `{k}`")
        if not str(s.get("hook", "")).endswith("?"):
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: `hook` ends on the question I solved, so it ends with '?'")
        if not str(s.get("catch", "")).startswith("The catch: "):
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: `catch` starts with 'The catch: '")
        if len(steps) != 4 or not all(st.get(k) for st in steps for k in ("ask", "label", "text", "strength")):
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: a story has 4 steps, each with ask, label, text and strength")
        for st in steps:
            if not str(st.get("ask", "")).endswith("?"):
                report("_data/work_featured.yml", 0, f"{s.get('title')!r}: `ask` is a question, so it ends with '?': {st.get('ask')!r}")
        if not re.match(r"[+-]?\$?\d|Millions( |$)", str(s.get("stat", ""))):
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: a story's result is a figure or Millions, so `stat` starts with one: {s.get('stat')!r}")
        if not re.fullmatch(META, str(s.get("meta", ""))):
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: `meta` is \"Uber · years\" or \"NRI Consulting · years\", not {s.get('meta')!r}")
        if f'when "{s.get("slug")}"' not in scenes:
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: no picture (draw it in _tools/illustrations/story_scenes.py)")
        if len(s.get("proof") or []) != 3:
            report("_data/work_featured.yml", 0, f"{s.get('title')!r}: a story has 3 `proof` results")
        if s.get("film"):
            film, still = s["film"], os.path.join(ROOT, "assets/film", f"{s['slug']}.webp")
            if not film.get("line") or not film.get("alt"):
                report("_data/work_featured.yml", 0, f"{s.get('title')!r}: a `film` needs a `line` and an `alt`")
            if film.get("youtube") and not re.fullmatch(r"[\w-]{11}", str(film["youtube"])):
                report("_data/work_featured.yml", 0, f"{s.get('title')!r}: `youtube` is the 11-character video id, not {film['youtube']!r}")
            if not os.path.exists(still) or os.path.getsize(still) > 200e3:
                report(f"assets/film/{s['slug']}.webp", 0, "the film's still is missing, or over 200 KB")
    for path in glob.glob(os.path.join(ROOT, "assets/**/*.mp4"), recursive=True):
        report(os.path.relpath(path, ROOT), 0, "films live on YouTube, not in this repo")
    if len(yaml.safe_load(open(os.path.join(ROOT, "_data/work_featured.yml")))) > 5:
        report("_data/work_featured.yml", 0, "more than five stories: the home page has five hills")
    # The other questions on Work: a few, each with one result and three or four examples.
    more = yaml.safe_load(open(os.path.join(ROOT, "_data/work_more.yml")))
    if len(more) > 6:
        report("_data/work_more.yml", 0, "more than six questions: join two, or leave a project to llms.txt")
    for x in more:
        for k in ("key", "meta", "question", "answer", "stat", "stat_label", "strength", "work", "projects"):
            if not x.get(k):
                report("_data/work_more.yml", 0, f"{x.get('question')!r}: question has no `{k}`")
        if not str(x.get("question", "")).endswith("?"):
            report("_data/work_more.yml", 0, f"{x.get('question')!r}: a question ends with '?'")
        if not re.fullmatch(META, str(x.get("meta", ""))):
            report("_data/work_more.yml", 0, f"{x.get('question')!r}: `meta` is \"Uber · years\" or \"NRI Consulting · years\", not {x.get('meta')!r}")
        if len(x.get("work") or []) not in (3, 4):
            report("_data/work_more.yml", 0, f"{x.get('question')!r}: a question has three or four examples")
    # The gold field: every project says plainly what it does and has its own illustration. Each kind has one
    # lead (the project with a `line`). Home shows those leads in the same order.
    rel = "_data/ai_experiments.yml"
    groups = [g["key"] for g in yaml.safe_load(open(os.path.join(ROOT, "_data/ai_groups.yml")))]
    posters = re.findall(r'when "(poster-[^"]+)"', open(os.path.join(ROOT, "_includes/card-art.html")).read())
    leads, seen = {}, set()
    projects = yaml.safe_load(open(os.path.join(ROOT, rel)))
    for x in projects:
        if x.get("group") not in groups:
            report(rel, 0, f"{x.get('title')!r}: group {x.get('group')!r} is not a key in _data/ai_groups.yml")
        if x.get("line"):
            leads.setdefault(x.get("group"), []).append(x["url"])
        if x.get("ask") and not x["ask"].endswith("?"):
            report(rel, 0, f"{x.get('name')!r}: `ask` ends with '?'")
        for y in [x] + (x.get("parts") or []):
            # A lead is told as context, then question. The others say what they do.
            for k in ("name", "url", "poster") + (("context", "ask") if y.get("line") else ("does",)):
                if not y.get(k):
                    report(rel, 0, f"{y.get('name') or x.get('title')!r}: project has no `{k}`")
            if y.get("poster") not in posters:
                report(rel, 0, f"{y.get('name')!r}: unknown illustration {y.get('poster')!r} (draw it in _includes/card-art.html)")
            elif y["poster"] in seen:
                report(rel, 0, f"{y.get('name')!r}: the illustration {y['poster']!r} already stands for another project")
            seen.add(y.get("poster"))
    for g in groups:
        if len(leads.get(g, [])) != 1:
            report(rel, 0, f"group {g!r} has {len(leads.get(g, []))} leads: give one project a `line`")
    home = yaml.safe_load(open(os.path.join(ROOT, "_data/home.yml")))["building"]
    if len(home) != 4 or home != [u for g in groups for u in leads.get(g, []) if u in home]:
        report("_data/home.yml", 0, "`building` is four of the leads, in the order of their kinds in _data/ai_groups.yml")


# ---- Landscape -------------------------------------------------------------------------------
def check_landscape():
    """Every page opens in the sky: a page head ends in hills, and on a project page
    the project's own illustration stands on them. Each menu section on home starts with
    a link to its page, land pages have no cards, home's scene matches the words under it,
    and the drawn includes match the tool that draws them."""
    pages = [f for g in ("*.md", "ai/*.md", "personal/*.md", "work/*.md", "_layouts/*.html") for f in glob.glob(os.path.join(ROOT, g))]
    projects = set(re.findall(r"\burl: (/ai/[\w-]+/)", open(os.path.join(ROOT, "_data/ai_experiments.yml")).read()))
    for f in pages:
        rel = os.path.relpath(f, ROOT)
        if rel in COPY_SKIP:
            continue
        text = open(f).read()
        project = f"/{rel[:-3]}/" in projects
        if re.search(r"^body_class:.*\bland-page\b", text, re.M):      # the land is the page, so nothing sits in a box on it
            for m in re.finditer(r'class="(?:[^"]* )?card[ "]', text):
                report(rel, text.count("\n", 0, m.start()) + 1, "a card on a land page: put it on the hill itself (.story or .plot)")
        for m in re.finditer(r'<header class="(?:page|post)-head[^"]*">.*?</header>', text, re.S):
            if project and ("project-head" not in m.group(0) or "include project-hill.html" not in m.group(0)):
                report(rel, text.count("\n", 0, m.start()) + 1, "project page without its illustration: use class \"page-head project-head\" and end it with {% include project-hill.html %}")
            elif not project and "include project-hill.html" in m.group(0):
                report(rel, text.count("\n", 0, m.start()) + 1, f"/{rel[:-3]}/ is not a project in _data/ai_experiments.yml, so it has no illustration to show")
            elif not project and "include horizon.html" not in m.group(0):
                report(rel, text.count("\n", 0, m.start()) + 1, "page head without hills: end it with {% include horizon.html sec=\"...\" %}")
    home = open(os.path.join(ROOT, "index.html")).read()
    for key in re.findall(r"key: (\w+)", open(os.path.join(ROOT, "_data/nav.yml")).read()):
        if f'section-way.html key="{key}"' not in home:
            report("index.html", 0, f"no linked heading for '{key}': start its section with {{% include section-way.html key=\"{key}\" %}}")
    sys.path.insert(0, os.path.join(ROOT, "_tools/illustrations"))
    import landscape
    import story_scenes
    # Home's scene stands above the words, so it shows the same projects in the same order
    posters = {}
    for entry in open(os.path.join(ROOT, "_data/ai_experiments.yml")).read().split("\n- ")[1:]:
        url, poster = re.search(r"\burl: (\S+)", entry), re.search(r"\bposter: (\S+)", entry)
        if url and poster:
            posters[url.group(1)] = poster.group(1)
    block = re.search(r"^building:\n((?:  - .*\n)+)", open(os.path.join(ROOT, "_data/home.yml")).read(), re.M)
    words = [posters.get(u) for u in re.findall(r"- (\S+)", block.group(1))] if block else []
    if words != [g[0] for g in landscape.GOLD]:
        report("_tools/illustrations/landscape.py", 0, f"GOLD shows {[g[0] for g in landscape.GOLD]}, but `building` in _data/home.yml is {words}: same projects, same order, then rerun it")
    groups = len(re.findall(r"^- ", open(os.path.join(ROOT, "_data/ai_groups.yml")).read(), re.M))
    if groups > 5:
        report("_data/ai_groups.yml", 0, f"{groups} kinds of work, but there are five golds (.at-1 to .at-5 in site.css): merge two")
    for tool in (landscape, story_scenes):
        for name, text in tool.drawings().items():
            if open(os.path.join(ROOT, "_includes", name)).read() != text:
                report("_includes/" + name, 0, f"differs from its drawing: edit _tools/illustrations/{tool.__name__}.py and rerun it")


# ---- Motion ----------------------------------------------------------------------------------
def check_motion():
    """Motion is posters (pm-*) and moves between pages (vt-*) only (STYLE_GUIDE.md, Motion), played
    once, and site.css keeps the reduced-motion switch for both."""
    for path in CSS_FILES:
        text = open(os.path.join(ROOT, path)).read()
        for m in re.finditer(r"@keyframes\s+([\w-]+)", text):
            if not m.group(1).startswith(("pm-", "vt-")):
                report(path, text.count("\n", 0, m.start()) + 1, f"@keyframes {m.group(1)}: the only animations are poster motion (pm-*) and moves between pages (vt-*)")
        for m in re.finditer(r"animation[\w-]*\s*:[^;]*\binfinite\b", text):
            report(path, text.count("\n", 0, m.start()) + 1, "animation set to loop: motion plays once, then rests")
    site = open(os.path.join(ROOT, "assets/css/site.css")).read()
    if "prefers-reduced-motion: reduce" not in site:
        report("assets/css/site.css", 0, "the prefers-reduced-motion block is missing")
    if "@view-transition" in site:
        report("assets/css/site.css", 0, "@view-transition belongs in _includes/site-head.html: Chrome can miss it here")
    head = open(os.path.join(ROOT, "_includes/site-head.html")).read()
    if not re.search(r"<style>@media \(prefers-reduced-motion: no-preference\) \{ @view-transition \{[^}]*\} \}</style>", head):
        report("_includes/site-head.html", 0, "@view-transition is missing, or isn't inside prefers-reduced-motion: no-preference")


# ---- Short version ---------------------------------------------------------------------------
# A scene, the same at half size for phones, and what floats over the page: the most each may weigh.
SHORT_PARTS = {"": 320e3, "-small": 130e3, "-drift": 20e3}


def check_short():
    """The short version loads none of the site's stylesheets, so it repeats a few tokens. They have to match
    site.css. Its words have no pictures among them, the scene behind them exists for every season and hour,
    and the menu on every page leads to it."""
    def tokens(path):
        out = {}
        for sel, body, _, _ in css_rules(open(os.path.join(ROOT, path)).read()):
            for block in TOKEN_BLOCKS:
                if sel.endswith(block):
                    out.setdefault(block, {}).update(re.findall(r"(--[\w-]+):\s*([^;]+?)\s*;", body))
        return out
    site = tokens("assets/css/site.css")
    for block, pairs in tokens("_includes/short.css").items():
        for name, value in pairs.items():
            if site.get(block, {}).get(name) != value:
                report("_includes/short.css", 0, f"{name} in {block} is {value}, but {site.get(block, {}).get(name)} in site.css")
    page = open(os.path.join(ROOT, "short.html")).read()
    if re.search(r"<(img|svg|video|picture)\b|card-art|story-scene", page):
        report("short.html", 0, "no pictures among the words: the one scene stands behind them (_includes/short-view.js)")
    script = open(os.path.join(ROOT, "_includes/short-view.js")).read()
    limits = {f"button-{scene}.webp": 10e3 for scene in ("painting", "ink", "print")}
    for scene, year in re.findall(r"^    (\w+): '([a-z ]+)'\.split", script, re.M):
        for season in year.split():
            for hour in ("day", "dusk", "night"):
                limits.update({f"{scene}-{season}-{hour}{part}.webp": most for part, most in SHORT_PARTS.items()})
    want = set(limits)
    have = set(os.listdir(os.path.join(ROOT, "assets/short")))
    for name in sorted(want - have):
        report("assets/short", 0, f"{name} is missing: run _tools/illustrations/short_views/make.py")
    for name in sorted(have - want):
        report("assets/short", 0, f"{name} is never shown")
    for name in sorted(want & have):
        if os.path.getsize(os.path.join(ROOT, "assets/short", name)) > limits[name]:
            report("assets/short", 0, f"{name} is over {limits[name] / 1e3:.0f} KB")
    if "'/short/'" not in open(os.path.join(ROOT, "_includes/site-header.html")).read():
        report("_includes/site-header.html", 0, "the menu has no way to the short version")


# ---- Page dates ------------------------------------------------------------------------------
def check_dates():
    """The sitemap's dates (_data/page_dates.yml) move when a page's words do."""
    sys.path.insert(0, os.path.join(ROOT, "_tools"))
    import page_dates
    for url in page_dates.stale():
        report(page_dates.OUT, 0, f"{url} changed, or is new or gone: run python3 _tools/page_dates.py")


def main():
    for f in CSS_FILES:
        check_css(f)
    check_art()
    check_motion()
    check_landscape()
    check_copy()
    check_names()
    check_card_lengths()
    check_short()
    check_dates()
    if problems:
        print(f"Style check: {len(problems)} problem(s). See STYLE_GUIDE.md.\n")
        print("\n".join(problems))
        sys.exit(1)
    print("Style check passed.")


if __name__ == "__main__":
    main()
