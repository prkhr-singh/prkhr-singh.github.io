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
  - `default.html`: Base layout: the header (`_includes/site-header.html`), `<main>`, then the ground (`_includes/ground.html`).
  - `post.html`: Post layout (eyebrow with the year, title, content, then `_includes/writing-note.html`, which says how AI helps with the essays; the same note closes `writing.md`).
  - `short.html`: The short version only: no header or ground, its styles inline (`_includes/short.css`), the wallpaper behind the words (`_includes/short-view.js`), and the script that takes “Full version” back to where the visitor came from.
  - `home.html`: Home page only: the header, then the landscape built in `index.html` (see Home below).
- `_includes/`
  - `site-scripts.html`: The scripts at the end of `<body>`, shared by both layouts.
  - `site-head.html`: Everything inside `<head>`, shared by `default.html` and `home.html`.
  - `site-header.html`: The site's one menu, on every page: name, four sections (from `_data/nav.yml`), the short version, theme toggle. The sections are page links everywhere, home included, and the current one is marked. It slides away on scroll down and returns on scroll up (`site.js` sets `.top-away` and `.top-over` on `<html>`). Phones show the sections on a second line, so there is no menu button.
  - `section-way.html`: A home section's heading: the menu name with an arrow (from `_data/nav.yml`) and an optional title, all one link to the section's page.
  - `ground.html`: The foot of every page: contact line, Email me, social links, small print. `talk:` in a page's or layout's front matter changes the line. Home passes its About section in as `path`.
  - `ridge.html`, `horizon.html`, `foothills.html`, `gold-scene.html`: The land, drawn by `_tools/illustrations/landscape.py` (run it after an edit, the style check compares). `ridge.html name="land-1"` is the top edge of a home layer with its silhouettes (`bare=true` leaves them out, for the other land pages), `horizon.html sec="work"` ends every page head (on a project page `project-hill.html` does, which adds the project's own illustration), `foothills.html` sits above the ground, and `gold-scene.html` is home's four projects on one hill (`GOLD` in the tool, with the subjects taken from `card-art.html`, so run it after changing one of those posters too).
  - `story-head.html` and `story-scene.html`: The top of a Work story told through its tension: headline, catch, result in the sun (`story-sun.html`), four steps. The words come from `_data/work_featured.yml`, the picture from `_tools/illustrations/story_scenes.py` (run it after an edit, the style check compares). `story-scene.html` with `part="card"` is the end of the scene, for Work, and `part="1"` to `"4"` are the steps on phones.
  - `story-film.html`: A Work story's painted film, under the four steps on its page. It shows once the story's `film` in `_data/work_featured.yml` has a YouTube id (`youtube`, with `line` and `alt`). The still is `assets/film/<slug>.webp`. Rules in STYLE_GUIDE.md, "Story films".
  - `proof.html`: a story's three results, on its hill on home and under What changed on its page.
  - `card-art.html`: The layered poster illustrations (`poster-*` only). `art-defs.html`: the contour patterns the posters use, and the fades that blend pictures into the land (included once by both layouts).
  - `person-ld.html`: schema.org ProfilePage/Person JSON-LD (home, About, Work). Keep its facts in step with `work/cards.json` `profile.at_a_glance`.
  - `head-custom.html`: llms.txt links, favicon tags, verification + analytics snippets.
  - `icon.html`: Inline SVG icons (Bootstrap Icons, MIT). Names are listed in the file's `when` clauses (social, arrows, section and format icons). Usage `{% include icon.html name="arrow" %}`.
  - `org-logo.html`: IIT Bombay, Goldman Sachs, NRI and Uber logos in one ink colour, for the career line on Work and the matching milestones on About. IIT Bombay and Goldman Sachs are mask images in `assets/img/logos/`. Rules in STYLE_GUIDE.md, Components.
  - `digital_self_bio.md`: Long include used by `ai/the-digital-self.md`.
- `assets/`
  - `css/site.css`: Design tokens (light + dark colours, fonts), base typography, layout, header/footer, shared components (`.card`, `.button`, `.eyebrow`, `.grid`, `.entry-list`, `.chip`, `.folds`/`.fold` expandable rows, `.story-art` poster band, the layers of land `.lay`/`.ridge` for home and Work, the land pages `.land-page`/`.field`/`.plot`/`.plot-hill`, About's milestones `.path`). The type scale (`--fs-*`) and radii live in `:root`.
  - `css/overrides.css`: Page-specific components (AI experiment pages, Work, travel atlas, hikes). Uses the tokens from site.css; don't hard-code colours, or dark mode breaks.
  - `js/site.js`: Theme toggle, the header that hides and returns, `.reveal` fade-ins, home's hills opening and closing.
  - `js/move.js`: The movement between pages (a story on Work opening into its page, Back closing it, and the land staying between the four sections). It names what carries across, and the browser's view transitions draw it, styled in the "Moving between pages" part of `site.css`. It loads in `<head>` without `defer` on purpose. Rules in STYLE_GUIDE.md, Moving between pages.
  - `og/*.jpg`: Link preview images (1200×630), one per section and story page, set with `image:` in each page's front matter (default `og/home.jpg` in `_config.yml`). Drawn from the live posters by `_tools/og/og.js` (build, serve `_site`, then `node _tools/og/og.js http://localhost:4000 assets/og`); add a `CARDS` entry for a new page (Work stories are picked up from `work/cases/` automatically; rerun `bin/build-portfolio.py` after so the pages point at them). `og.png` is a copy of `og/home.jpg` for old links.
  - `cv/Prakhar Singh - Redacted CV for Website - Nov 2026.pdf`: CV file linked from Work page.
- Pages
  - `index.html`: Home, `layout: home` (one landscape, see Home below). It is HTML, not Markdown, so indented markup is safe.
  - `about.md`: About page, home's path in full: four rows on dark green land with a gold trail (poster, years, first-person title and line from `_data/home.yml` `about_chapters`), each with one-line milestones that open (`<details>`) to the full story.
  - `work.md`: Work page: career line (`.pf-path`, drawn to scale), home's five hills with one story on each, in rank order (from `_data/work_featured.yml`), then a deeper hill with six other questions (from `_data/work_more.yml`) as rows that open.
  - `personal.md`: Personal pursuits hub, home's photo and the hill under it in full: Milford Sound, then a hill each, deeper every time, for Hikes, Travel, Reading, Fitness and Writing, with figures and latest entries from the data files:
    - Writing → `/writing/`
    - Travel and photography → `/personal/travel-photography/` (dotted world map in `_includes/travel-dotmap.html`: land dots from `_includes/travel-dotmap-land.svg`, generated once by `_tools/travel_dotmap.py`; visited countries and place dots come from the data files in Liquid, so nothing to regenerate. The place list sits behind "View all destinations". Map + list built from `_data/travel_places.json`, one place per line; countries in `_data/travel_countries.yml`. To refresh, run `_tools/places-diff.js` on photos.google.com/places: it returns only labels added or removed since the live list. Add each as one JSON line; counts, filter, lists and the text download update automatically)
      - Photo gallery (`_includes/travel-gallery.html`, `assets/js/travel-gallery.js`): data in `_data/travel_photos.yml` (category, file, title, place, date, `highlight`, w/h). Images in `assets/img/travel/<category>/<file>-{600,1000,1600}.webp`, longest side in px, EXIF/GPS stripped. To add one: save the three WebP sizes (e.g. Pillow `thumbnail((n, n))`, quality ~75), add a YAML entry with the 1600 version's w/h. Captions name the city/region only. Default view shows `highlight: true` photos; chips switch theme.
    - Fitness → `/personal/fitness/`
    - Hikes → `/personal/hikes/` (Leaflet map; data in `_data/hikes.json`, script `assets/js/hikes-map.js`; shows season + year only, never exact dates)
    - Reading and listening → `/personal/consumption/` (Books grid, then Podcasts, Columnists, Newsletters, Watching and Habits as expandable rows)
  - `writing.md`: All posts list (not in top nav, still useful as an archive).
  - `ai/index.md`: Things I'm building landing (menu label `Building`, URL stays `/ai/`). The gold field from home in full: one hill per kind of work (`_data/ai_groups.yml`, five at most), a deeper gold each time, led by the project home shows, with the smaller ones beside it. Words and pictures come from `_data/ai_experiments.yml`, for home too. Rules in STYLE_GUIDE.md, "The land pages".
  - `ai/how-this-site-was-built.md`: Details on the site build workflow.
  - `ai/the-digital-self.md`: The AI autobiography project.
  - `short.html`: The short version (`/short/`), the whole site as one page of text on a quiet wallpaper, opened from the menu. The wallpaper fits the visitor's place, season and time of day, worked out from their clock and time zone, and moves a little as the page scrolls. Each one is three files in `assets/short/`: a sheet of cut-out layers, the same at half size for phones, and what floats over the whole page. `_tools/illustrations/short_views/make.py` paints them all, and `_includes/short.css` places the layers. It reads the same data files as home and Work. Kept out of search and the sitemap. Rules in STYLE_GUIDE.md, "The short version".
  - `404.md`: Friendly not‑found page.
- Posts: `_posts/YYYY-MM-DD-title.md`, shown at `/writing/<title>/`
- Root extras: `robots.txt`, `sitemap.xml` (see note below), `google82a9247e862f3f74.html` (verification).

## Layout & Presentation
- Every page opens in the sky and ends in the ground (STYLE_GUIDE.md, "Landscape"). Page width comes from front matter `width:`: `text` (default, 44rem prose), or `home` / `wide` (both `--page-width`, 77.5rem; wide is set automatically for travel, hikes and portfolio pages).
- Colour theme: follows the visitor's system setting; the header toggle saves a choice in localStorage. The initial theme is set by an inline script in `<head>` to avoid a flash.
- Palette (Dec 22 2026, Landscape): pale sky (`--sky`), seven land colours from light to deep (`--land-1` to `--land-7`), one gold field (`--gold`, and `--gold-1` to `--gold-5` for the hills of Things I'm building), misty page background (`--bg #f3f8f8`), white cards, deep teal accent (`#1d5552`), section hues, and illustration pigments (`--art-*`, `--pig-*`) in the same family. Tokens at the top of site.css. The CV PDF keeps its own navy.
- Section icons: `<span class="tile tile-ai">{% include icon.html name="stars" %}</span>` renders a plain muted line icon (no tinted box). The `tile-<section>` class also sets `--ink`/`--tint` and picks the poster pigment set: `tile-about`, `tile-work`, `tile-personal` (olive), `tile-ai`; add `tile-sm` for the small size.
- Side projects: to add one, put it in `_data/ai_experiments.yml` with its `group`, `name`, `does` (plain title, or `context` and `ask` for a lead) and `poster`, and draw the poster (see Illustrations below). The project that leads its kind also has a `line`, and `_data/home.yml` `building` lists four of those leads (`GOLD` in `landscape.py` draws them in the same order, and the style check compares). Then run `python3 bin/build-portfolio.py` for llms.txt. Project pages start with `<header class="page-head project-head">`, whose eyebrow is `Building · <date>`, and end it with `{% include project-hill.html %}`, which finds the project's illustration by the page's address.
- Visual-first rule (Dec 2026): landing pages (home, About, Personal, Building) lead with visuals and keep copy minimal: a picture, a title and one line, no paragraphs. About's milestones are one line each and open (`<details>`) to the full story.
- Typography: serif (Source Serif 4) for headings, Inter for text. Use `<span class="eyebrow">` for small uppercase labels and `<p class="lede">` for intro paragraphs.
- Motion: add `class="reveal"` to fade an element in on scroll; a parent with `stagger` staggers its children. Everything respects `prefers-reduced-motion`. Poster motion (Dec 2026): every poster carries class hooks and its own far-hill contour pattern from `_tools/illustrations/poster.py` (`motion()`, per-poster moves in `MOVES`, list a poster's parts with `python3 -I poster.py --list <name>`); site.css plays them once on scroll-in and again on hover, site.js starts them and staggers a row. Rules in STYLE_GUIDE.md, Motion.
- Menu (`_includes/site-header.html` + `_data/nav.yml`): Work, Building, Personal, About, the short version (icon), theme toggle (home via the name). My CV is on Work and in the ground. The current section is marked with `aria-current`. There is no left pane.
  - If you change permalinks, update the nav links accordingly.
- Home (`index.html`, Dec 22 2026): one landscape, styles in `assets/css/home.css`. Top to bottom: the sky (role line, headline, portrait as the sun), five hills (`#work`, one per story in `_data/work_featured.yml`, each a `<details class="hill">`: the problem, then the figure that answers it. It opens in place with the catch, the steps, the story's `proof` and My part), the gold field (`#build`, `home.yml` `building`, under one scene of all four, or on phones each under its own illustration), a full-width photo with the Personal links under it (`#personal`), and the ground (the path, `#about`, `home.yml` `about_chapters`, then contact, `#contact`). Each section starts with a linked heading (`section-way.html`) that opens its full page. The hero's “See how” scrolls to `#work`, and `/#work`, `/#build`, `/#about` and `/#personal` work as addresses. A layer is a `.lay` whose ridge rises over the layer above by `--ridge-up`, and that layer leaves `--ridge-room` for it. A small inline script opens the first hill on wide screens before paint. `/#rivals` opens and scrolls to that story. Home-only copy lives in `_data/home.yml`. The hero omits the current employer on purpose.
- Illustrations (Dec 2026, Prakhar's pick): one style across the site, "layered poster". Where a card has no photo, screenshot or figure, draw a `poster-*` entry in `_includes/card-art.html` (generator: `_tools/illustrations/poster.py`). Rules: 300×118 viewBox with `preserveAspectRatio="xMidYMid slice"`; only `currentColor` (the section hue) at set opacities: sun or moon disc .14, far hills .12, near hills .22, ground .3, the one subject as a solid silhouette at 1; windows, doors and other cut-outs in `var(--tint)` so they read as holes; small extras (birds, smoke, dotted paths) at .12–.6 with 1.4px strokes; people are pictograms of thick round strokes. One clear subject per card, no outlines, no text, no gradients. Draw in `currentColor` only; site.css recolours the layers by opacity into pigments with contour lines (contour relief, patterns in `_includes/art-defs.html`, included once by both layouts), so the art reads the same in light and dark themes. On the land pages the same posters lose their paper and take the land's colours (`.land-page` in site.css). There, anything drawn across the full 300 width fades at the sides, so start land layers at `M0` or `x="0"`. Scaled groups must not get `transform-box: fill-box`, it moves them off the ground.
- Work stories (Dec 2026, on the hills since Jan 2027): `.story` in a `.lay` in `work.md`, with the story's scene and result on the left (`.story-pic`), drawn in the hill's own colours and fading into it (`#story-fade` in `art-defs.html`). Data in `_data/work_featured.yml` (five stories, fields listed at the top of the file, only figures and claims cards.json already publishes; styles `.stories`, `.story*` in overrides.css). Each story keeps one landmark on home, on Work and on its page (`MARK` in `story_scenes.py`). How stories are ranked, written and kept the same in all three places: STYLE_GUIDE.md, "Work stories".
- Card illustrations: `{% include card-art.html name="..." hue="work" %}` as the first child of a `.card.has-art` gives a tinted poster band. Every name is a `poster-*` (listed in the file's `when` clauses); the style check fails on anything else. Don't put a section tile inside a card that already has a band.
- Two-tone headings: wrap the second half of an `h1` in `<span class="soft">`; it takes the muted ink, never a gradient. SEO description remains in `site.description`.

## Content Model
- Homepage (`index.html`) links to sections; copy may change freely.
- Personal hub (`personal.md`) shows one illustrated row per pursuit, linking to detail pages; details live on their own URLs.
- Writing archive (`writing.md`) lists all posts and uses `layout: default` (not in top nav).
- Work (`work.md`) contains a CV subsection that links directly to the PDF.

## SEO & Analytics
- Enabled: `jekyll-seo-tag`, `jekyll-feed`. The sitemap is our own `sitemap.xml`, linked from `robots.txt`.
- Page dates: `sitemap.xml` and the structured data say when each page last changed, from `_data/page_dates.yml`. After changing a page or its data, run `python3 _tools/page_dates.py` (last, after `bin/build-portfolio.py`). The style check fails if you forget. A page that shows a new data file needs it listed under `USES` in the script. `sitemap: false` in front matter keeps a page out.
- Titles: a page's `title` is what a search result shows, so say what the page holds (“Strategy and operations work at Uber and NRI”), not only its menu name.
- Google Search Console covers the whole domain (`sc-domain:prakharsingh.com`), in Prakhar's Google account.
- Visitor counts (Dec 2026): `assets/js/visits.js` sends what people do (views, opened stories, film plays, CV downloads, contact clicks) to a Cloudflare Worker on `/e`, which stores it in a D1 database in Prakhar's Cloudflare account. No cookies. Worker, table, events and queries: `_tools/analytics/README.md`. Cloudflare's own Web Analytics also runs (Cloudflare adds its script) and covers speed. To count something new, add it in `visits.js`, the Worker's list and the README together.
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
- It opens at `/writing/<title part of the file name>/`. Readers see the year only, so link to an essay by that address, never a dated one (the style check looks). The date sets the order, so give posts of the same day a time too (`2027-01-02 21:00:00 +1100`, and not in the future, or Jekyll leaves the post out).
- Add a `CARDS` entry in `_tools/og/og.js` for its link preview image, and set `image:` to it.
- The three essays from before 2 Jan 2027 had dated addresses, which forward from `writing/old-addresses/`.

2) Add a new page
- Create `page-name.md` with:
  ---
  layout: default
  title: Page title
  permalink: /page-name/
  ---
  Then the standard page head (see STYLE_GUIDE.md, "Page templates") and content.
- Add it to `_data/nav.yml` if it should be top‑level.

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
- Source of truth: `work/cards.json` (top-level `profile` plus `cards`). It is the full record for AI agents, and `llms.txt` is generated from it. People see five stories (`_data/work_featured.yml`) and six questions (`_data/work_more.yml`) on `/work/`. `work/portfolio.md`, which listed all 67 until Dec 2026, now forwards there.
- After any card edit, run `python3 bin/build-portfolio.py`. It validates the schema, runs the confidentiality checks and regenerates `llms.txt`; fix every error before committing. `--figures` lists every number for review.
- The same script writes one page per story (`work/cases/<slug>.md`, layout `_layouts/case.html`, URL `/work/cases/<slug>/`): the story from `_data/work_featured.yml`, then each of its cards in full from cards.json as rows that open (`#c20` opens one). "Read the story" on Work and home opens these. The eight cards that had their own page until Dec 2026 (`OLD_CASE_PAGES` in the script) keep a small forwarding page (`_layouts/forward.html`). Don't edit the generated files; edit the data and rerun.
- Confidentiality: the site is public. No absolute financials, Uber counts, share levels, plan targets, experiment or membership metrics, names, vendor or partner names, internal codenames, or unlaunched plans. Write a withheld figure as `<redacted>`. The private term blocklist lives outside this repo at `~/.config/prakhar-portfolio/blocklist.txt` and must never be committed here.
- Card fields: `headline` (one resume-ready sentence), `what_i_did` (3–4 `{summary, detail}` bullets), `outcome` + `outcome_status`, `learning`, `role_fit`, `tools`, `related`, `merged_from`. Uber roles use exactly two labels: "Uber · Strategy and Planning" and "Uber · Consumer Strategy and Operations". ANZ and APAC stay in `geos` and in the text of cards people don't see on a page (STYLE_GUIDE.md, "Names").

## Gotchas & Conventions
- Front matter must be wrapped with `---` at both start and end; missing the opening `---` will render YAML as page text.
- The menu lives in `_data/nav.yml`. Ensure links reflect actual permalinks.
- `page.url == '/'` logic controls homepage‑only elements; keep this in mind when changing permalinks of `index.html`.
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
