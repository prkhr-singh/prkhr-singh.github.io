---
layout: null
sitemap: false
---
{% raw %}
# Repo Guide for Agents

Single‑file context to work effectively on this site.

## Style guide (read first)
- `STYLE_GUIDE.md` is the approved style guide (Dec 2026): type, colour, spacing, templates, components, illustrations, voice and copy limits. Every design or copy change follows it.
- Run `python3 _tools/style_lint.py` before committing. It also runs on every pull request and push to main (`.github/workflows/style-check.yml`). Fix what it reports rather than adding exceptions. A deliberate one-off CSS line can end with `/* style-ok: <reason> */`.
- Check changes by eye in light and dark themes, on desktop and phone.

## Purpose
- Personal website for Prakhar Singh, deployed on GitHub Pages with a minimal, fast stack.
- Content: work highlights, personal pursuits, AI experiments, and occasional posts.

## Tech Stack
- Static site: Jekyll (GitHub Pages build)
- Theme: none (own layouts and CSS since Dec 2026; the old remote Minimal theme was removed)
- Plugins: `jekyll-feed`, `jekyll-seo-tag`, `jekyll-sitemap`
- Fonts: Inter + Source Serif 4, self-hosted in `assets/fonts/` (SIL OFL)
- Domain: `CNAME` → `prakharsingh.com`

Local preview (optional):
- `Gemfile` pins `github-pages` for local parity. Run `bash bin/serve` (requires Ruby + Bundler) to preview at `http://127.0.0.1:4000`.
- If the old Gemfile.lock fails on a newer Ruby, build with a scratch Gemfile (`jekyll ~> 4.3` + feed/seo/sitemap); no theme gem is needed.

## Structure Overview
- `_config.yml`: Site metadata, theme, plugins, SEO/analytics tokens, social links, `logo`, `favicon`.
- `_layouts/`
  - `default.html`: Base layout: the left pane (`_includes/side-pane.html`), then `<main>` and the footer with social links to its right.
  - `post.html`: Post layout (eyebrow, title, date, content).
  - `home.html`: Home page only: left tabs, rows of cards, phone menu (see Home below).
- `_includes/`
  - `site-head.html`: Everything inside `<head>`, shared by `default.html` and `home.html`.
  - `side-pane.html`: The site's one navigation, on every page: name, section tabs (from `_data/side_nav.yml`), Reach me links and the theme toggle. On home the tabs scroll to rows and a ↗ opens each section's full page; elsewhere the tabs are page links and the current section is marked. Phones get a top bar with a Menu button that opens the same pane (script in `site.js`).
  - `card-art.html`: The layered poster illustrations (`poster-*` only). `stat-band.html`: the result band for Work cards (figure + chart on the illustration paper with a faint contour hill). `art-defs.html`: the contour patterns the posters use (included once by both layouts).
  - `person-ld.html`: schema.org ProfilePage/Person JSON-LD (home, About, Work). Keep its facts in step with `work/cards.json` `profile.at_a_glance`.
  - `head-custom.html`: llms.txt links, favicon tags, verification + analytics snippets.
  - `icon.html`: Inline SVG icons (Bootstrap Icons, MIT). Names are listed in the file's `when` clauses (social, arrows, section and format icons). Usage `{% include icon.html name="arrow" %}`.
  - `digital_self_bio.md`: Long include used by `ai/the-digital-self.md`.
- `assets/`
  - `css/site.css`: Design tokens (light + dark colours, fonts), base typography, layout, header/footer, shared components (`.card`, `.button`, `.eyebrow`, `.grid`, `.entry-list`, `.chip`, `.folds`/`.fold` expandable rows, `.story-art` poster band, About `.chapters`/`.path`). The type scale (`--fs-*`) and radii live in `:root`.
  - `css/overrides.css`: Page-specific components (AI experiment pages, portfolio explorer, travel atlas, hikes). Uses the tokens from site.css; don't hard-code colours, or dark mode breaks.
  - `js/site.js`: Theme toggle, header hairline on scroll, `.reveal` fade-ins, AI page filter chips.
  - `og/*.jpg`: Link preview images (1200×630), one per section and story page, set with `image:` in each page's front matter (default `og/home.jpg` in `_config.yml`). Drawn from the live posters by `_tools/og/og.js` (build, serve `_site`, then `node _tools/og/og.js http://localhost:4000 assets/og`); add a `CARDS` entry for a new page (Work stories are picked up from `work/cases/` automatically; rerun `bin/build-portfolio.py` after so the pages point at them). `og.png` is a copy of `og/home.jpg` for old links.
  - `cv/Prakhar Singh - Redacted CV for Website - Nov 2026.pdf`: CV file linked from Work page.
- Pages
  - `index.md`: Home, `layout: home` (tabs on the left, rows of cards on the right; see Home below).
  - `about.md`: About page: four chapters (poster, years and first-person title from `_data/home.yml` `about_chapters`), each a list of one-line milestones that open (`<details>`) to the full story.
  - `work.md`: Work page: career strip, five story cards in rank order (from `_data/work_featured.yml`), All projects + CV cards.
  - `personal.md`: Personal pursuits hub: a photo-led Travel card plus poster cards. Writing is hidden until there are at least two posts:
    - Writing → `/writing/`
    - Travel & photography → `/personal/travel-photography/` (dotted world map in `_includes/travel-dotmap.html`: land dots from `_includes/travel-dotmap-land.svg`, generated once by `_tools/travel_dotmap.py`; visited countries and place dots come from the data files in Liquid, so nothing to regenerate. The place list sits behind "View all destinations". Map + list built from `_data/travel_places.json`, one place per line; countries in `_data/travel_countries.yml`. To refresh, run `_tools/places-diff.js` on photos.google.com/places: it returns only labels added or removed since the live list. Add each as one JSON line; counts, filter, lists and the text download update automatically)
      - Photo gallery (`_includes/travel-gallery.html`, `assets/js/travel-gallery.js`): data in `_data/travel_photos.yml` (category, file, title, place, date, `highlight`, w/h). Images in `assets/img/travel/<category>/<file>-{600,1000,1600}.webp`, longest side in px, EXIF/GPS stripped. To add one: save the three WebP sizes (e.g. Pillow `thumbnail((n, n))`, quality ~75), add a YAML entry with the 1600 version's w/h. Captions name the city/region only. Default view shows `highlight: true` photos; chips switch theme.
    - Fitness → `/personal/fitness/`
    - Hikes → `/personal/hikes/` (Leaflet map; data in `_data/hikes.json`, script `assets/js/hikes-map.js`; shows season + year only, never exact dates)
    - Reading and listening → `/personal/consumption/` (Books grid, then Podcasts, Columnists, Newsletters, Watching and Habits as expandable rows)
  - `writing.md`: All posts list (not in top nav, still useful as an archive).
  - `ai/index.md`: Things I'm building landing (nav label `Building`, URL stays `/ai/`). Cards + filter chips are generated from `_data/ai_experiments.yml` (newest first; `format` must match a key in `_data/ai_formats.yml`). The home page shows the four in `_data/home.yml` `building` as their own rows, and the rest in a More experiments row.
  - `ai/how-this-site-was-built.md`: Details on the site build workflow.
  - `ai/the-digital-self.md`: The AI autobiography project.
  - `404.md`: Friendly not‑found page.
- Posts: `_posts/YYYY-MM-DD-title.md`
- Root extras: `robots.txt`, `sitemap.xml` (see note below), `google82a9247e862f3f74.html` (verification).

## Layout & Presentation
- Content sits to the right of the sticky left pane (on phones, under a top bar with a Menu button). Page width comes from front matter `width:` — `text` (default, ~44rem prose), `home` (~72rem, used by home, work, personal, ai), or `wide` (~80rem; set automatically for travel, hikes, portfolio and sublease pages).
- Colour theme: follows the visitor's system setting; the header toggle saves a choice in localStorage. The initial theme is set by an inline script in `<head>` to avoid a flash.
- Palette (Dec 16 2026, editorial): warm paper background (`--bg #f6f4ef`), near-white cards, CV navy accent (`#1f3a5f`), muted section hues, and illustration pigments (`--art-*`, `--pig-*`). UI chrome stays neutral; colour lives in the art. Tokens at the top of site.css.
- Section icons: `<span class="tile tile-ai">{% include icon.html name="stars" %}</span>` renders a plain muted line icon (no tinted box). The `tile-<section>` class also sets `--ink`/`--tint` for result bands and picks the poster pigment set: `tile-about`, `tile-work`, `tile-personal` (olive), `tile-ai`; add `tile-sm` for the small size.
- AI page: the first entry in `_data/ai_experiments.yml` becomes the featured card; the rest are art-led cards. Each entry needs a `tagline` (one line, 15 words or fewer, shown on /ai/) and a `poster` (a `poster-*` name from card-art.html). Experiment pages start with a page head whose eyebrow is `Building · <date>`.
- Visual-first rule (Dec 2026): landing pages (home, About, Personal, AI) lead with visuals and keep copy minimal: cards are art + title (+ a short eyebrow), no paragraphs. About is four poster chapters of one-line milestones; each opens (`<details>`) to the full story. Each format has an icon in `_data/ai_formats.yml`.
- Typography: serif (Source Serif 4) for headings, Inter for text. Use `<span class="eyebrow">` for small uppercase labels and `<p class="lede">` for intro paragraphs.
- Motion: add `class="reveal"` to fade an element in on scroll; a parent with `stagger` staggers its children. Everything respects `prefers-reduced-motion`. Poster motion (Dec 2026): every poster carries class hooks and its own far-hill contour pattern from `_tools/illustrations/poster.py` (`motion()`, per-poster moves in `MOVES`, list a poster's parts with `python3 -I poster.py --list <name>`); site.css plays them once on scroll-in and again on hover, site.js starts them and staggers a row. Result bands (`stat-band.html`) use the same script: the figure counts up and the chart builds (CSS in the same Motion part of site.css). Rules in STYLE_GUIDE.md, Motion.
- Nav (left pane, `_includes/side-pane.html` + `_data/side_nav.yml`): Work, Things I’m building, About me, Personal, Get in touch (Home via the name). The current section is highlighted via `aria-current`. There is no top nav.
  - If you change permalinks, update the nav links accordingly.
- Home (`index.md`, Dec 2026): its own layout `_layouts/home.html` (the shared left pane from `_includes/side-pane.html`, styles `assets/css/home.css`, script `assets/js/home.js`). The right side tells one story in five sections (`.h-pane`), each proving part of the hero line: About (one row: about.md folded into four chapters, each with a poster illustration and a first-person title), Work (one row: the five stories of `_data/work_featured.yml`, then an All projects tile; every story card leads with a figure and a chart), Things I’m building (one row from `home.yml` `building`: cards say plainly what each project does, its name goes in the eyebrow, then an All experiments tile), Personal (one row: travel, hikes, fitness, reading and writing), and contact. Each row scrolls sideways. Every card starts with one band of the same height in its section's hue: `stat-band.html` (Work), `card-art.html` (a poster) or a photo. Home-only copy lives in `_data/home.yml`; everything else is read from the same data files as the full pages, so they stay in step. The `<head>` is shared with `default.html` through `_includes/site-head.html`. The hero omits the current employer and role on purpose.
- Illustrations (Dec 2026, Prakhar's pick): one style across the site, "layered poster". Where a card has no photo, screenshot or figure, draw a `poster-*` entry in `_includes/card-art.html` (generator: `_tools/illustrations/poster.py`). Rules: 300×118 viewBox with `preserveAspectRatio="xMidYMid slice"`; only `currentColor` (the section hue) at set opacities: sun or moon disc .14, far hills .12, near hills .22, ground .3, the one subject as a solid silhouette at 1; windows, doors and other cut-outs in `var(--tint)` so they read as holes; small extras (birds, smoke, dotted paths) at .12–.6 with 1.4px strokes; people are pictograms of thick round strokes. One clear subject per card, no outlines, no text, no gradients. Draw in `currentColor` only; site.css recolours the layers by opacity into pigments with contour lines (contour relief, patterns in `_includes/art-defs.html`, included once by both layouts), so the art reads the same in light and dark themes.
- Result cards (style A, Dec 2026): `{% include stat-band.html value="…" label="…" chart="…" %}` as the first child of a `.card.has-stat` gives a teal band with one big figure and a small schematic chart (charts and options listed in the include). Used by the home page, the Work page (`_data/work_featured.yml`: five stories, fields listed at the top of the file; only figures and claims cards.json already publishes; styles `.stories`, `.story*` in overrides.css). How stories are ranked and written: STYLE_GUIDE.md, "Work stories".
- Card illustrations: `{% include card-art.html name="..." hue="work" %}` as the first child of a `.card.has-art` gives a tinted poster band. Every name is a `poster-*` (listed in the file's `when` clauses); the style check fails on anything else. Don't put a section tile inside a card that already has a band.
- Two-tone headings: wrap the second half of an `h1` in `<span class="soft">`; the gradient follows the page's section (`sec-*` body class set in the layout). Tagline comes from `site.tagline` (footer); SEO description remains in `site.description`.

## Content Model
- Homepage (`index.md`) links to sections; copy may change freely.
- Personal hub (`personal.md`) shows picture cards (title and eyebrow only) linking to detail pages; details live on their own URLs.
- Writing archive (`writing.md`) lists all posts and uses `layout: default` (not in top nav).
- Work (`work.md`) contains a CV subsection that links directly to the PDF.

## SEO & Analytics
- Enabled: `jekyll-seo-tag`, `jekyll-feed`, `jekyll-sitemap`.
- `robots.txt` references `{{ site.url }}/sitemap.xml`.
- Custom `sitemap.xml` file also exists. Avoid duplication:
  - Prefer the plugin and remove `sitemap.xml`, OR
  - Keep `sitemap.xml` and remove `jekyll-sitemap` in `_config.yml`.
- Verification/analytics:
  - Set in `_config.yml`: `google_site_verification`, `bing_site_verification`, `google_analytics_id` (GA4), or `plausible_domain`.
  - `head-custom.html` injects tags/snippets only when IDs are present.

## Social & Favicon
- Social links are configured in `_config.yml` under `author.links`.
  - `icon` is a name from `_includes/icon.html` (linkedin, x, instagram, substack). Add new SVGs there; there is no icon font.
- Favicon: `_config.yml` `favicon` → defaults to `site.logo` if missing.
  - To use a photo: add `assets/favicon.png` (prefer square 32–64px) and set `favicon: "/assets/favicon.png"`.

## Common Tasks
1) Add a new post
- Create `_posts/YYYY-MM-DD-title.md` with front matter:
  ---
  layout: post
  title: "Title here"
  date: YYYY-MM-DD
  ---
  Content in Markdown.

2) Add a new page
- Create `page-name.md` with:
  ---
  layout: default
  title: Page title
  permalink: /page-name/
  ---
  Then the standard page head (see STYLE_GUIDE.md, "Page templates") and content.
- Add it to `_data/side_nav.yml` if it should be top‑level.

3) Update social links
- Edit `_config.yml` → `author.links` (label, icon, url). `icon` is a name from `_includes/icon.html`.

4) Change favicon / OG image
- Regenerate `assets/og/` with `_tools/og/og.js` (see Structure) and/or add `assets/favicon.png`. Update `_config.yml` `logo` and `favicon`.

5) Move/organize CV
- The canonical link is in `work.md` under the CV subsection and points to `assets/cv/Prakhar Singh - Redacted CV for Website - Nov 2026.pdf`.
- If you rename the file, update that link.

6) Analytics / verification
- Paste tokens into `_config.yml`; the tags will be injected automatically.

7) Before every commit
- `python3 _tools/style_lint.py` (style guide), and `python3 bin/build-portfolio.py` if `work/cards.json` changed.

## Work portfolio cards
- Source of truth: `work/cards.json` (top-level `profile` plus `cards`). The explorer page `work/portfolio.md` renders it client-side; `llms.txt` is generated from it.
- After any card edit, run `python3 bin/build-portfolio.py`. It validates the schema, runs the confidentiality checks and regenerates `llms.txt`; fix every error before committing. `--figures` lists every number for review.
- The same script writes one page per story (`work/cases/<slug>.md`, layout `_layouts/case.html`, URL `/work/cases/<slug>/`): the story from `_data/work_featured.yml`, then each of its cards in full from cards.json as rows that open (`#c20` opens one). "Read the story" on Work and home opens these. The eight cards that had their own page until Dec 2026 (`OLD_CASE_PAGES` in the script) keep a small forwarding page (`_layouts/forward.html`). Don't edit the generated files; edit the data and rerun.
- Confidentiality: the site is public. No absolute financials, Uber counts, share levels, plan targets, experiment or membership metrics, names, vendor or partner names, internal codenames, or unlaunched plans. Write a withheld figure as `<redacted>`. The private term blocklist lives outside this repo at `~/.config/prakhar-portfolio/blocklist.txt` and must never be committed here.
- Card fields: `headline` (one resume-ready sentence), `what_i_did` (3–4 `{summary, detail}` bullets), `outcome` + `outcome_status`, `learning`, `role_fit`, `tools`, `related`, `merged_from`. Uber roles use exactly two labels: "Uber Eats · ANZ Strategy & Planning" and "Uber · APAC Consumer Strategy".

## Gotchas & Conventions
- Front matter must be wrapped with `---` at both start and end; missing the opening `---` will render YAML as page text.
- Nav lives in `_data/side_nav.yml`. Ensure links reflect actual permalinks.
- `page.url == '/'` logic controls homepage‑only elements; keep this in mind when changing permalinks of `index.md`.
- No icon font: use `_includes/icon.html`.
- Use the CSS custom properties (`var(--text)`, `var(--muted)`, `var(--line)`, `var(--surface)`, `var(--accent)`, `var(--hue-personal)`…) for any new colour so dark mode keeps working. `--warm` was retired in Dec 2026: travel and hikes use the Personal hue. Check new pages in both themes.

## Open TODOs / Decisions
- Sitemap duplication: choose either `jekyll-sitemap` plugin or the custom `sitemap.xml` file.
- Optional redirects: If `/writing/` should redirect to `/personal/#writing`, add a redirect solution (`jekyll-redirect-from` or manual meta refresh).

## Quick Commands (local)
- Serve: `bash bin/serve` (after installing Ruby + Bundler)
- Posts list URL: `/writing/`
- Feed: `/feed.xml`

This document should give a future agent everything needed to navigate, modify, and extend the site safely and consistently.
{% endraw %}
