# Style guide

The rules every page on prakharsingh.com follows. Approved by Prakhar on 15 Dec 2026, look updated on 16 Dec 2026 (warm paper, calm editorial, contour-relief posters).
Check this before any design or copy change. `python3 _tools/style_lint.py` enforces most of it, locally and on every pull request.

## Five rules everything else follows

1. **One point per screen.** Each section has one thing to say. If a block doesn't serve it, it goes.
2. **Picture first, words second.** A visual (photo, poster, figure) leads every card. Copy is a title and at most one short line.
3. **Pick from the list.** Sizes, colours, spacing, radii and card types come from the tables below. A new value needs a reason that applies to more than one page.
4. **Space instead of decoration.** Whitespace separates things before borders, boxes, pills, shadows or gradients do.
5. **Cut by default.** When unsure whether something stays, remove it.

Identity guard: warm paper and CV navy, with the contour wallpaper and contour-relief posters as the signature. Colour lives in the illustrations, not in the UI. No layouts or exact colours lifted from any brand's site.

## Type

Two families, seven sizes, three weights. Source Serif 4 is for headings, big figures and the home menu labels. Inter does everything else. No monospace.

| Token | Size | Use | Font |
| --- | --- | --- | --- |
| `--fs-display` | 3 to 4.5rem, fluid | Home hero headline only | Serif 520 |
| `--fs-h1` | 2.1 to 3rem, fluid | Page title (one per page), big figures on result cards | Serif 520 |
| `--fs-h2` | 1.5 to 1.85rem, fluid | Section and chapter titles | Serif 520 |
| `--fs-lead` | 1.2rem | Card titles, home menu labels, ledes | Serif 520 (titles, menu labels), Inter 400 (ledes) |
| `--fs-body` | 1.0625rem (17px) | Paragraphs and lists | Inter 400 |
| `--fs-small` | .875rem | Card lines, captions, meta, buttons | Inter 400 or 600 |
| `--fs-label` | .75rem, uppercase | Eyebrows, chips, stat labels | Inter 600, tracking .1em |

- Weights: 400, 520 (serif headings) and 600 (Inter emphasis, labels, buttons). Nothing else.
- Letter-spacing: -0.02em (h1, display), -0.01em (h2), 0, or .1em (labels).
- No font size outside the table. Use `font-size: var(--fs-…)`, never a px or rem value. SVG text inside a drawn chart is the one exception.
- The two-tone `<span class="soft">` (second half in `--muted` ink, never a gradient) is for page titles only, never card or section titles.
- Italics only for book and publication names.

## Colour

Mostly neutrals, one accent, muted section hues and an illustration pigment set. Every colour is a token from the top of `assets/css/site.css`. No hex or rgba values anywhere else.

| Role | Token | Where it may appear |
| --- | --- | --- |
| Background | `--bg` (warm paper #f6f4ef) | Page only |
| Surface | `--surface`, `--surface-2` | Cards, nav, inputs |
| Text | `--text`, `--muted`, `--faint` | Headings and body, then meta and captions |
| Lines | `--line`, `--line-strong` | Hairlines and card borders |
| Accent | `--accent` (navy #1f3a5f) | Links, buttons, focus |
| About | `--hue-about`, `--hue-about-bg` (navy) | Data and highlights in About |
| Work | `--hue-work`, `--hue-work-bg` (teal) | Work highlights and data |
| Personal | `--hue-personal`, `--hue-personal-bg` (olive) | Map dots, travel and hikes stats |
| AI | `--hue-ai`, `--hue-ai-bg` (violet) | Data and highlights in Things I'm building |
| Illustration | `--art-paper`, `--art-ink`, `--chart-*`, `--pig-*` (ochre, rose, mist, lilac, sage, slate, plum, moss) | Card illustrations and result bands only |
| Fixed | `--navy`, `--on-navy`, `--on-photo`, `--scrim` | Contact band, text over photos, lightbox |

- Rough share on any screen: 85% neutrals, 10% illustration pigments, 5% navy.
- UI chrome stays neutral: eyebrows, tabs, icons, headings and labels use `--text`, `--muted` or `--faint`. Section colour appears in art, result bands and data.
- One hue per section. A card takes its section's hue and never mixes two.
- No gradients: no gradient text, fills or washes. The wallpaper's fade is a mask, and link underlines use a flat `currentColor` gradient.
- Cards are flat: a hairline and no shadow. `var(--shadow)` is only for things that float over content (map pins, menus). Focus and selection rings (`0 0 0 Npx var(--x)`) are fine.
- Hover changes a border or text colour, or nudges an arrow sideways. Nothing lifts, tilts or zooms. Hovering a card may replay its poster's motion (see Motion).
- Check every change in light and dark themes.

## Spacing and layout

Padding, margin and gap in rem come from one scale: **0, .25, .5, .75, 1, 1.5, 2, 3, 4, 6**.

| rem | px | Typical use |
| --- | --- | --- |
| .25 | 4 | Icon to text |
| .5 | 8 | Inside chips, label to title |
| .75 | 12 | Title to card line |
| 1 | 16 | Card padding on phone, gap between cards |
| 1.5 | 24 | Card padding on desktop |
| 2 | 32 | Heading to its content |
| 3 | 48 | Between sections on phone |
| 4 | 64 | Between sections on desktop |
| 6 | 96 | Above the footer, around the home hero |

- Three widths only, set by front matter `width:`. `text` (44rem) for reading pages, `home` (72rem) for landing pages, `wide` (80rem) for maps, galleries and the portfolio.
- Space between groups is at least twice the space inside a group.
- Corners: `var(--radius-sm)` (8px) for small things, `var(--radius)` (14px) for cards, `99px` for chips and buttons, `50%` for circles.
- Borders are solid hairlines (`1px solid var(--line)`) or nothing. No dashed or dotted lines.
- Phone: one column for reading, card padding 1rem, and no page longer than about six screens.

## Page templates

Every page is one of four templates.

| Template | Pages | Width | Shape |
| --- | --- | --- | --- |
| Home | `/` | home | Left tabs, five sideways rows that tell one story: Work (the hero on top), Building, About, Personal, contact. About 20 cards in all. A new card replaces one, it does not add a row |
| Hub | About, Work, Personal, Things I'm building | home | Page head, then a grid of cards. Nothing else above the fold. Work also has its career strip, and its cards are the ranked stories below |
| Story | Each experiment page, each Work story, Fitness, posts | text | Page head, one hero visual, then three short sections. Work stories end with their full cases as rows that open |
| Atlas | Travel, Hikes, Reading and listening, All projects | wide or text | Page head, one stat row, one map or list, filters above it |

**Page head**, the same on every page:

```html
<header class="page-head">
  <span class="eyebrow">Personal</span>
  <h1>Fitness</h1>
  <p class="lede">Functional fitness for a long healthspan, not for looks.</p>
</header>
```

The eyebrow is the section name (`About`, `Work`, `Personal`, `Building`). Story pages may add a date or count after a middle dot (`Building · May 2026`). No breadcrumbs. The lede is optional, one line, 15 words or fewer.

## Components

| Component | Markup | Rules |
| --- | --- | --- |
| Picture card | `.card.has-art` with a photo or `card-art.html` band first | The default card. Eyebrow, title, at most one line, link |
| Result card | `.card.has-stat` with `stat-band.html` first | Work only. One figure already public in `work/cards.json` (or one word, see Work stories), plus a small chart, drawn on the illustration paper with a faint contour hill so it sits with the posters. Charts rotate four pigment pairs (base + warm accent on the key mark) down the page |
| Stat row | `.travel-stats`, `.hikes-stats` | Once per page, under the page head. No boxes around each figure |
| Chips | `.chip` | Filters only. Never on top of a photo |
| Buttons | `.button` (navy), `.button.secondary` (outline) | At most one primary per screen |
| Expandable rows | `.folds` > `details.fold` with `.fold-title` and `.fold-body` | Long text lives here, not on the page |
| Story band | `<div class="story-art">` around a `card-art.html` poster | The one hero visual on a story page with no screenshot |
| Left pane | `_includes/side-pane.html`, tabs in `_data/side_nav.yml` | The site's only navigation, the same on every page: name, section tabs, Reach me, theme toggle. On home a tab scrolls to its row and ↗ opens the full page. No top nav. Phones open it from a Menu button |
| Section icon | `.tile.tile-<section>` | A plain line icon in muted ink next to section headings. No tinted box. Never inside a card that already has a band |

Card body is always: eyebrow (`--fs-label`, muted), title (`--fs-lead`), one line (`--fs-small`, muted, 15 words or fewer), link text.

## Work stories

Added 22 Dec 2026. Work is told as a few stories in `_data/work_featured.yml`, ordered by what they moved. Every story gets the same wide card: the figure and chart on the left, then title, two lines of results, my part and skills on the right. Order alone shows rank.

- **Rank by the impact ladder**, highest rung first: 5 moved the market (share, growth, customers), 4 moved money (funding won, spend avoided or cut), 3 changed how others work (adopted beyond my team), 2 shipped (launched, used), 1 made (a document, model or tool with no result yet). Ties go to how much I owned, then how solid the proof is.
- **One result, one story.** Cases that share a result sit in the same story, so no number is told twice. A case belongs to one story only.
- **The band takes the highest-rung public figure.** Figures about process (on time, sources traced, return visits) go on the story page. When the best result has no public figure, one plain word can take its place: Global, Launched.
- **The title says what I did, the line says the next result.** Skills are labels on the card (Decide, Plan, Deliver, Build with AI), not headings that split a story.
- **Say what I owned.** Every story has a "My part", shown on its card and its page, because most results are shared.

## Illustrations: layered poster

One style, everywhere a card has no photo, screenshot or figure. Every entry in `_includes/card-art.html` is a `poster-*`. The drawing spec is in AGENTS.md under "Illustrations" and the generator is `_tools/illustrations/poster.py`.

**Contour relief** (16 Dec 2026). The posters are still drawn in one colour at set opacities. `site.css` turns each layer into a muted pigment: the sun takes ochre or rose, far hills mist or lilac, near hills sage, the ground slate, plum or moss, by section. The hills carry faint contour lines (patterns in `_includes/art-defs.html`) that echo the wallpaper. The subject is solid `--art-ink`, and cut-outs show `--art-paper`. The art stays a light print in dark mode. Keep the layer opacities from the drawing spec, or a layer won't pick up its pigment.

Picking the band for a card, in this order:

1. A real photo, if the card is about a place or a moment (travel, hikes).
2. A real screenshot, if the card is about something built and it reads at card size.
3. A result band, if the card is a Work case with a public figure.
4. Otherwise a poster.

A poster's subject is one literal object a stranger would name in two seconds (a train, a telescope, a house with map pins). Never a chart or a fake app screen. One subject, one meaning: a subject used for one thing isn't reused for another.

## Motion

Added 16 Dec 2026. The site is calm, so motion is rare and slow.

- Only posters and result bands move. Pages and cards still just fade in with `.reveal`. Every poster gets its hooks from `motion()` in `_tools/illustrations/poster.py`: the shared moves are found automatically, and each poster's own move is listed in `MOVES`. A new poster needs a `MOVES` entry too.
- A poster plays once, in about 3.5 seconds with a slow ease-out, when it scrolls into view, and again when its card is hovered or focused. Then it rests on the still poster. Nothing loops.
- Every poster shares the backdrop: the sun rises, the hills settle, the contour lines slide a little like a tide, and small extras drift (birds, steam, bubbles, waves, dotted paths).
- Then the subject does one small thing that tells the card's story: a train or car rolls in, a boat rocks to rest, a hiker climbs, map pins drop, chart bars grow, windows light up, tools rise from the box. One move per poster, from the list of moves in site.css.
- Posters that come into view together start one after another, left to right.
- Result bands (Work figures) follow the same rules: the figure counts up from 0 to its value (screen readers get only the final figure), the label fades up, the chart builds part by part (bars rise, dots and squares appear in order, lines fade in) and the hills settle. The figure itself never changes, only how it arrives.
- Things travel at most about a third of the poster's width. No bouncing, spinning, zooming the whole poster, or colour changes.
- With reduced motion, or without JavaScript, the poster is simply the still image.
- CSS: keyframes are named `pm-*` and live in the Motion part of `site.css`. Script: `site.js`.

## Voice and copy

Short, plain, first person, specific. It should read like Prakhar explaining his work to a smart friend, with the facts doing the impressing.

| Element | Limit |
| --- | --- |
| Page lede | 1 line, 15 words |
| Card title | 8 words |
| Card line, tagline, outcome | 1 line, 15 words |
| Section intro under a heading | 1 sentence |
| Paragraph on a story page | 3 sentences |
| Whole landing page (home, hubs) | Readable in under a minute |

- Sentence case for every heading and title, including after a colon: "Sukoon: a memory for every home". Proper nouns and published titles keep their capitals.
- Lead with the result or the thing, then how.
- Talk to the reader about the work. Never explain how the page is put together ("five stories, ranked by impact", "grouped by theme").
- Numbers as digits, with units: 48h, 5 markets, 4 of 7.
- No em dashes, semicolons, exclamation marks or emoji in site copy.
- Avoid "not X but Y" framing, and words he doesn't use: leverage (the verb), delve, passionate, journey, game-changer, stakeholders (say "cross-functional teams").
- Link text says where it goes. No "click here" or "learn more".
- Same thing, same word, on every page:
  - The AI section is **Things I'm building**. Nav label `Things I’m building`, eyebrow `Building`, URL `/ai/`.
  - The reading page is **Reading and listening** (`/personal/consumption/`).
  - Links: "Read the story" (Work), "Open" (building), "See the gallery" (travel).
- Writing stays hidden from home and the Personal hub until there are at least two posts (`site.posts.size >= 2`).
- Editing pass for any page: read it aloud, cut every sentence that would not be missed, then cut the adjectives.

## The style check

`python3 _tools/style_lint.py` (needs PyYAML for the card-length checks) runs on every pull request and push to main through `.github/workflows/style-check.yml`. It fails on:

- CSS: a font size that isn't a `--fs-*` token, a weight, letter-spacing, radius, shadow or rem spacing value off the lists above, a shadow on a card, a dashed or dotted border, a hover that lifts, tilts or zooms, a raw colour outside the token blocks, or any gradient besides link underlines.
- Illustrations: any `card-art.html` entry that isn't a `poster-*`, or a reference to a drawing that doesn't exist.
- Motion: keyframes that aren't poster motion (`pm-*`), an animation that loops, or a missing reduced-motion block.
- Copy: em dashes, semicolons, avoided words, titles and headings not in sentence case, ledes over 15 words, and card titles and lines over their limits in `_data/home.yml`, `_data/work_featured.yml` and `_data/ai_experiments.yml`.

For a deliberate one-off in CSS, end the line with `/* style-ok: <reason> */`. If the same exception is needed twice, change this guide instead.

What the check can't see, check by eye: one point per screen, picture first, one primary button, and both themes on desktop and phone.
