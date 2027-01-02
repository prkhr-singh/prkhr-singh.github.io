# Style guide

The rules every page on prakharsingh.com follows. Approved by Prakhar on 15 Dec 2026. On 22 Dec 2026 he picked the Landscape direction, which replaced the warm paper look: one landscape from sky to ground, on every page.
Check this before any design or copy change. `python3 _tools/style_lint.py` enforces most of it, locally and on every pull request.

## Five rules everything else follows

1. **One point per screen.** Each section has one thing to say. If a block doesn't serve it, it goes.
2. **Picture first, words second.** A visual (photo, poster, figure) leads every card. Copy is a title and at most one short line.
3. **Pick from the list.** Sizes, colours, spacing, radii and card types come from the tables below. A new value needs a reason that applies to more than one page.
4. **Space instead of decoration.** Whitespace separates things before borders, boxes, pills, shadows or gradients do.
5. **Cut by default.** When unsure whether something stays, remove it.

Identity guard: a pale sky, teal hills with contour lines, one gold field, and contour-relief posters as the signature. Colour lives in the land and the illustrations, not in the UI. No layouts or exact colours lifted from any brand's site.

## Landscape

Added 22 Dec 2026. **Every page opens in the sky and ends in the ground.** The land is drawn in code by `_tools/illustrations/landscape.py`, which writes `_includes/ridge.html`, `horizon.html`, `foothills.html` and `gold-scene.html`. The picture on a Work story page comes from `_tools/illustrations/story_scenes.py`. Edit the tool and rerun it, never the includes (the style check compares them).

- **Home is the whole landscape**, read from the top down: sky (who I am, the portrait as the sun), five hills (the Work stories, one problem and one figure on each, in rank order), the gold field (four side projects), one full-width photo with the Personal links under it, and the ground (the path, About in short, then contact). About comes last, in the menu too, so the page ends on who I am and how to reach me (Prakhar, 2 Jan 2027). Lighter is higher, darker is deeper. There are five hills, so there are at most five stories.
- **A hill reads from the problem to the result to how.** Where and when, the headline (the problem, as the question I solved), the figure that answers it with one line, then “How we got there”. The figure is the largest thing on the hill, so it is what a skimmer sees, and it comes after the headline, so a reader knows what it answers. On wide screens the problem is on the left and the figure on the right. The rest opens in place: the catch, the four steps, three results, my part, and a link to the story. The first hill is open on wide screens. On phones all are closed.
- **Home previews, pages tell the whole.** Scrolling home shows a taste of each section. The menu and each section's heading open the full page, and a longer section ends with a link to it too. The hero has one quiet text cue, “See how”, that moves down to the work. It is never a button.
- **One mark, one meaning:** → opens a page, ↓ moves down this page, + opens in place. A link that stands on its own line always carries its arrow, and isn't underlined until hover.
- **Other pages** use the same land in small: the page head sits in the sky and ends in hills, and the ground carries the contact line and links. The page itself stays plain between them. Work, Things I'm building, Personal and About are the exceptions: each is its part of home, told in full (see The land pages). The short version has no land, only one picture beside its words (see The short version).
- **Silhouettes** stand on the ridge and say something about the layer. A story's hill carries that story's own landmark (see Work stories): a windpump for regional Australia, an umbrella over a few homes for the customers worth protecting, a crane for building one view, a goose and its egg for a success nobody wants to break, a three-wheeler for battery swapping. The gold field has one scene instead, its four projects standing together above their own words (see Side projects). Page heads have a signpost (Work), dish (Building), windpump (About) or tent (Personal). A project page has its own illustration there instead (see Page templates). One idea per ridge, no people, in `--thing-N`. They are the only pictures in a layer: no icons among its words (Prakhar, 2 Jan 2027: the five large icons on the gold field looked out of place).
- **Contour lines** follow the ridge and stay faint. They live only in hills and posters, never behind body text on other pages.
- **Gold is for one thing per screen**: the gold field, the portrait's ring, the sun and path of one story, or the email button on the ground.

### The land pages

Added 25 Dec 2026. Prakhar asked whether the other pages matched home, chose the illustrations over flat icons, and wanted them “effortlessly blended” into the background. Each of the four sections takes its part of home and tells it in full, so a visitor who clicks through is still in the same place. Work joined them on 2 Jan 2027, when Prakhar saw that Work (white cards on a blank page) and Building "feel like they are part of different themes", and picked its pictures drawn into the hills.

| Page | Part of home | Body class | What only this page has |
| --- | --- | --- | --- |
| Work | The five hills (`--land-1` to `--land-5`), then one more (`--land-6`) for the other questions | `land-page hills-page` | The career line on the first hill, and a gold sun holding each result |
| Things I'm building | The gold field, in five golds (`--gold-1` to `--gold-5`, the second is home's `--gold`) | `land-page gold-page` | One hill for each kind of work |
| Personal | The photo and the hill under it, in five greens (from between `--land-4` and `--land-5` to between `--land-6` and `--land-7`) | `land-page life-page` | Home's Milford Sound photo, between the page head and the hills |
| About | The ground (`--land-7`) | `land-page path-page` | The gold dotted trail, running down past four chapters |

- **The land runs from the page head to the ground.** The near hill of the page head is the first hill itself. No cards and no icons beside headings (the style check looks for cards).
- **One hill for each thing, a step deeper each time** (Prakhar, 2 Jan 2027, after seeing Work deepen as it scrolls). A new colour means the next story, kind of work or pursuit, so there are no lines between them. About is the exception: one colour all the way down, because its gold trail is one unbroken path.
- **Deeper, but always readable.** Text keeps 4.5 to 1 on every hill in both themes. That sets the last gold and the first green, so check it before changing either.
- **One row on each hill** (`.plot`, or `.story` on Work), five at most: its illustration, then what it is, then the smaller things beside it (projects, milestones, latest trips, books). On phones they stack in that order.
- **Illustrations have no frame here.** The scene is drawn in the layer's own colours: hills a little lighter or darker than the land and fading into it at the sides, the subject solid in the layer's text colour, light on dark land. Only the sun keeps its own colour: pale (`--sun-on-gold`) on the gold field, gold on Work and About, apricot on Personal. On Work the sun holds the result and the path is gold too. Never put a poster in a box on coloured land.
- **Home's words come along.** Figures and titles are the same on home and on the page, from the same data.

**Side projects** are met twice, on home and on Things I'm building, and have to be recognisable.

- **One row for each kind of work** (`_data/ai_groups.yml`). The project that leads it is large, the smaller ones of that kind stand beside it. The kind is a small label in Inter 600, like a section's name on home.
- **Home shows four of the leads**, in the same order (Everyday analysis stays on the page), in words: the kind, the context, the question, then the project's name as the link. **One scene stands above them**: the four projects' own illustrations on one hill, each over its own words, with one sun between them (`gold-scene.html`, which takes the subjects from `card-art.html`). On phones each illustration stands above its question instead, the same as on the page. Prakhar picked it on 2 Jan 2027: in words only the field "looks odd", and five large icons had looked out of place. One line under the heading says why I build them.
- **One set of words.** Name and title come from `_data/ai_experiments.yml` on both. A lead is told like a Work story (Prakhar, 2 Jan 2027: "context sentence followed by problem statement question works best"): one sentence of context (12 words), then the question it answers (10 words). Every other project has a title that says plainly what it does and starts with an -ing verb ("Testing whole rooms before buying a thing", 8 words). The name is the small label above it. Only a lead adds a line, 15 words.
- **One illustration, one project.**

## Type

Two families, nine sizes, two weights. Source Serif 4 is for headings, big figures and my name in the header. Inter does everything else. No monospace.

| Token | Size | Use | Font |
| --- | --- | --- | --- |
| `--fs-figure` | 3.75 to 8.4rem, fluid | The one figure on each hill of the home page | Serif 600 |
| `--fs-display` | 2.2 to 4.2rem, fluid | Home headline, and the contact line on the ground | Serif 600 |
| `--fs-h1` | 2.1 to 3rem, fluid | Page title (one per page), a story's result and figures, layer titles on home | Serif 600 |
| `--fs-h2` | 1.5 to 1.95rem, fluid | Section, chapter and story titles | Serif 600 |
| `--fs-h3` | 1.25 to 1.5rem, fluid | Titles that stand in the landscape without a card (side projects, path) | Serif 600 |
| `--fs-lead` | 1.2rem | Card titles, ledes, my name in the header | Serif 600 (titles, name), Inter 400 (ledes) |
| `--fs-body` | 1.0625rem (17px) | Paragraphs and lists | Inter 400 |
| `--fs-small` | .875rem | Card lines, captions, meta, buttons | Inter 400 or 600 |
| `--fs-label` | .75rem, uppercase | Eyebrows, chips, stat labels | Inter 600, tracking .1em |

- Weights: 400 and 600. Nothing else.
- Letter-spacing: -0.04em (hill figures only), -0.02em (h1, display), -0.01em (h2), 0, or .1em (labels).
- No font size outside the table. Use `font-size: var(--fs-…)`, never a px or rem value. SVG text inside a drawn chart is the one exception.
- The two-tone `<span class="soft">` (second half in `--muted` ink, never a gradient) is for page titles only, never card or section titles.
- Italics only for book and publication names.

## Colour

Mostly neutrals, one accent, the land, muted section hues and an illustration pigment set. Every colour is a token from the top of `assets/css/site.css`. No hex or rgba values anywhere else.

| Role | Token | Where it may appear |
| --- | --- | --- |
| Background | `--bg` (morning mist #f3f8f8) | Page only |
| Sky and land | `--sky`, `--land-1` to `--land-7`, `--gold`, `--gold-1` to `--gold-5` (Things I'm building only), `--thing-1` to `--thing-5` | Home layers, the land pages, page heads, the ground |
| Text on land | `--text` down to `--land-3`, `--on-deep` and `--on-deep-muted` below it, `--on-gold` | Same |
| Sun | `--sun`, `--on-sun`, `--sun-on-gold` (only in illustrations on the gold field) | Portrait ring, a story's result and path, years and trail on the path, email button on the ground |
| Surface | `--surface`, `--surface-2` | Cards, inputs |
| Text | `--text`, `--muted`, `--faint` | Headings and body, then meta and captions |
| Lines | `--line`, `--line-strong` | Hairlines and card borders |
| Accent | `--accent` (deep teal #1d5552) | Links, buttons, focus |
| About | `--hue-about`, `--hue-about-bg` (river blue) | Data and highlights in About |
| Work | `--hue-work`, `--hue-work-bg` (hill teal) | Work highlights and data |
| Personal | `--hue-personal`, `--hue-personal-bg` (moss) | Map dots, travel and hikes stats |
| AI | `--hue-ai`, `--hue-ai-bg` (gold) | Data and highlights in Things I'm building |
| Illustration | `--art-paper`, `--art-ink`, `--pig-*` (ochre, rose, mist, lilac, sage, slate, plum, moss) | Card illustrations only |
| Fixed | `--on-photo`, `--on-photo-muted`, `--scrim` | Text over photos, lightbox |

- On pages other than home and Things I'm building, a screen is about 85% neutrals. The land takes the top and the foot.
- UI chrome stays neutral: eyebrows, tabs, icons, headings and labels use `--text`, `--muted` or `--faint`. Section colour appears in art and data.
- One hue per section. A card takes its section's hue and never mixes two.
- No gradients: no gradient text, fills or washes. Layers of land are flat colours. Link underlines use a flat `currentColor` gradient. A `mask` may fade the short version's wallpaper into the page.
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
| 6 | 96 | Between groups in the landscape |

- Two widths only. `text` (44rem) for reading pages, and `--page-width` (77.5rem) for everything else: landing pages (front matter `width: home`), maps, galleries, the header, the landscape and the ground. Left edges line up from the header to the ground.
- Ridges use `--ridge-h`, `--ridge-up` and `--ridge-room`, which grow together on wide screens so the hills keep their shape.
- Space between groups is at least twice the space inside a group.
- Corners: `var(--radius-sm)` (8px) for small things, `var(--radius)` (14px) for cards, `99px` for chips and buttons, `50%` for circles.
- Borders are solid hairlines (`1px solid var(--line)`) or nothing. No dashed or dotted lines.
- Phone: one column for reading, card padding 1rem, and no page longer than about eight screens. Work is the longest at 7.9 on a 390 px phone, then home at 7.0, Things I'm building at 4.9 and Personal at 4.4. The hills and pictures Prakhar picked on 2 Jan 2027 added about half a screen to each, so nothing else gets added to Work or home without taking something out.

## Page templates

Every page is one of five templates.

| Template | Pages | Width | Shape |
| --- | --- | --- | --- |
| Home | `/` | home | One landscape: sky, five hills, gold field, photo and Personal, path on the ground (see Landscape). Five stories, four side projects, four chapters. A new one replaces one, it does not add a layer |
| Hub | Work, Things I'm building, Personal, About | home | Page head, then one list. All four are land pages: one hill for each thing (About has one for all), no cards. Work also has its career line and, last, the other questions |
| Story | Each experiment page, each Work story, Fitness, posts | text, Work stories `home` | Page head, one hero visual, then three short sections. A Work story has its own set of rows, the same on all five (see Work stories) |
| Atlas | Travel, Hikes, Reading and listening | wide or text | Page head, one stat row, one map or list, filters above it |
| Short version | `/short/` | text | My name, a way back, then the whole site as text, on a quiet wallpaper. No menu or land (see The short version) |

**Page head**, the same on every page:

```html
<header class="page-head">
  <span class="eyebrow">Personal</span>
  <h1>Fitness</h1>
  <p class="lede">Functional fitness for a long healthspan, not for looks.</p>
  {% include horizon.html sec="personal" %}
</header>
```

The eyebrow is the section name (`Work`, `Building`, `Personal`, `About`). Story pages may add a date or count after a middle dot (`Building · May 2026`). No breadcrumbs. The lede is optional, one line, 15 words or fewer. On the page of a project that leads its kind it is the context and question from `_data/ai_experiments.yml` (`_includes/project-ask.html`), so a click from home lands on the same question. The hills come last: `sec` is `work`, `ai`, `about` or `personal`, `field` on Things I'm building and `path` on About.

**On a project page the project's own illustration stands on the far hill** (25 Dec 2026, when Prakhar asked for each project page to have its own). It is the one from Things I'm building, so a visitor who clicks a project sees the same picture grow. The header takes the class `project-head` and ends with `{% include project-hill.html %}` instead of the horizon. As on the land pages there is no frame: the scene is drawn in the colours of the sky and the hill, the subject in the text colour, and only the sun is gold. Below 1400 px it stands under the title, so it never touches the words. No second copy of the illustration further down the page.

## Components

| Component | Markup | Rules |
| --- | --- | --- |
| Picture card | `.card.has-art` with a photo or `card-art.html` band first | The default card. Eyebrow, title, at most one line, link |
| Story on its hill | `.lay` with `.story`: `.story-pic` first (`story-scene.html` with `part="card"`, and `story-sun.html`), then `.story-body` | Work only. The end of the story page's scene, with the story's own landmark, drawn in the hill's own colours and fading into it, and the result in the sun. The whole story is one link and ends with "Read the story →". See Work stories |
| Stat row | `.travel-stats`, `.hikes-stats` | Once per page, under the page head. No boxes around each figure |
| Chips | `.chip` | Filters only. Never on top of a photo |
| Buttons | `.button` (deep teal), `.button.secondary` (outline) | At most one primary per screen |
| Expandable rows | `.folds` > `details.fold` with `.fold-title` and `.fold-body` | Long text lives here, not on the page |
| Question row | `details.fold.ask-row` in `.asks` | Work only, under the stories. Question and answer on the left, one result on the right, three or four examples inside. See The other questions |
| Project hill | `_includes/project-hill.html`, last in a `.page-head.project-head` | Project pages only. The hills, with the project's own illustration on the far one. It finds the illustration from the page's address in `_data/ai_experiments.yml` |
| Story band | `<div class="story-art">` around a `card-art.html` poster | The one hero visual on a story page with no screenshot and no illustration in its head |
| Story scene | `_includes/story-head.html` with a picture from `story_scenes.py` | Work stories only. Headline and catch in the sky, the result in the sun, four steps in the ground. It replaces the page head |
| Story film | `_includes/story-film.html` | Work stories only, one per page, under the four steps. A still with one play button. See Story films |
| Story rows | `.case-row` in `_layouts/case.html` | Work stories only. Heading in the first of the four columns, content in the other three. On phones the heading sits on top |
| Three results | `_includes/proof.html` | A story's `proof`. The same on its hill on home and under What changed on its page |
| Header | `_includes/site-header.html`, sections in `_data/nav.yml` | The site's only menu, the same on every page: name, Work, Building, Personal, About, then the short version and the theme toggle. A section always opens its page, from home too, so a word in the menu means one thing. It slides away on the way down and returns on the way up. Phones show the four sections on a second line, with no menu button. Two text styles only: my name (serif 600, `--fs-lead`, so its small letters match the links in height) and everything else (Inter 400, `--fs-body`). The current section is marked by its underline, never by weight. No My CV here: Work opens with it and every page's ground links to it, and the two buttons no longer sit between content links (Prakhar, 2 Jan 2027). The short version and the theme toggle are two round icon buttons with a hairline, side by side and last in the row, because both change how the site is shown. No third one |
| Photo note | `.photo-note` inside a full-width photo | Where and when, from `_data/travel_photos.yml`, bottom right in `--on-photo`. Plain words on the photo's dark part, with no box or shade behind them, so place it with `--note-up` and check it reads. Home and Personal only (Prakhar, 2 Jan 2027). Phones show the place and date without the region |
| Row on the land | `.plot`: `.plot-art` with a `card-art.html` poster, `.plot-lead`, then `.plot-more`, `.path` or `.life-list`. With `.plot-hill` and `.at-1` to `.at-5`, and `ridge.html` with `bare=true` from the second on, it is a hill of its own | Things I'm building, Personal and About (see The land pages) |
| Section heading | `{% include section-way.html key="work" id="…" %}` | Home only, at the start of each of the four sections. The section's menu name and an arrow, then the heading if there is one, all one link to its page |
| Hill | `details.hill` in `index.html` | Home only, one per Work story (see Landscape) |
| Ground | `_includes/ground.html` | The foot of every page: the contact line, Email me, my links, the small print. A page can set its own line with `talk:`. No other contact band |
| Section icon | `.tile.tile-<section>` | A plain line icon in muted ink next to section headings. No tinted box. Never inside a card that already has a band |
| Career line | `.pf-path` in `work.md` | Work only, under the page head. One unbroken line from 2011 to now, drawn to scale (columns are years), a deeper teal for each stop. Each stop is its logo and one label of three words or fewer, all below the line. An internship is a darker strip inside the degree. Labels describe, they don't list roles: the CV and About have the detail. Early start-up work has a plain icon. Tablets loosen the scale so the labels fit. Below 820 px the line stands up and the years sit beside each stop |
| Logo | `{% include org-logo.html name="uber" %}` | Only places I have studied or worked: IIT Bombay, Goldman Sachs, NRI, Uber. On the career line on Work and on the matching milestones on About, never on home. One ink colour (`--text`), beside words that say what I did there, so it never reads as an endorsement. Where the words don't name the company, pass `label` |

Card body is always: eyebrow (`--fs-label`, muted), title (`--fs-lead`), one line (`--fs-small`, muted, 15 words or fewer), link text.

## The short version

Added 25 Dec 2026, when Prakhar asked for a “very basic and simple and plain stripped down version” of the site, and chose the menu as the way in. It is for someone with one minute: the whole site as one page of text at `/short/`.

- **The words are text only.** One column, one text size (`--fs-body`), Inter 400 and 600, black and grey text on the page background. No menu, land, cards, or pictures among the words.
- **One quiet wallpaper behind them**, added 29 Dec 2026. Prakhar asked for artsy views of this page, for one that fits where and when the visitor is, and then for “a wallpaper but with mostly nothingness”, with the picture at the bottom right, light movement on scrolling, and the snow, leaves or stars across the whole page.
  - **Bare paper first.** The scene stands in the bottom right corner with no frame and no sky, on the page's own background. Its left edge breaks up in its own way (loose dabs, a thin line, a dry roller) before it reaches the words.
  - **Three scenes, one per place:** a mango tree in thick paint for India and its neighbours, a gum tree in ink and wash for Australia, a windpump as a block print for everywhere else. The same small train runs through all three, for the railway childhood.
  - **The season and the light are the visitor's.** Each scene has four seasons and three hours (day, dusk, night). The mango tree keeps north India's year, the gum tree south-east Australia's. The print follows the visitor's hemisphere, stays in summer in the tropics, and never shows snow where it doesn't snow.
  - **Their clock and time zone decide it, in their browser.** Never ask for a location, look one up, or send one.
  - **What the season sheds floats over the whole page:** petals and leaves, snow in a cold winter, rain in the monsoon, stars at night. Full strength beside the words, and faint behind them (`--behind`), so that text still reads at 4.5:1 on top of a fleck.
  - **The words never touch the scene.** They keep to the left from 900 px. Below that there's no empty side, so the scene stands in a strip at the bottom right and the words fade out above it. A phone on its side gets the plain page.
  - **Only scrolling moves it.** As you read, the sun or moon goes down, the train crosses once, the windpump turns, and the flecks drift a little slower than the words. It stops when you stop, and stands still with reduced motion.
  - **The page and the picture share one sky.** After dark the page goes dark with the picture. A theme the visitor picked wins: on a light page the picture stops at dusk, and a dark page has the night picture.
  - **Four round buttons** in the header: Plain, then the scenes. A pick is remembered. Picking the usual scene goes back to following the visitor. Plain is always one tap away, and is what a visitor gets without JavaScript or with data saving on.
  - The art is our own, painted by `_tools/illustrations/short_views/`. Its colours are its own, not tokens. A visitor loads one scene (320 KB at most, 130 KB on a phone) and one set of flecks (20 KB).
- **It opens at once.** Its few styles are in the page, and it loads one font, the wallpaper after the words, and none of the site's stylesheets. The tokens it repeats have to match `site.css`, which the style check compares.
- **About 250 words**, or three screens on a phone. To add a line, take one out.
- **The same facts as the full site**, from the same data files: the five stories with their result, under the employer and my roles, then the five side projects home shows, one line on Personal, and contact. Every item links to its full page.
- **Called “Short version”**, never “light”, which people read as the day theme. The way back is “Full version”, and it returns to the page the visitor came from.
- It follows the theme picked on the full site. Search engines are asked to skip it, so a search for my name still finds the full site.

## Work stories

Added 22 Dec 2026. Work is told as a few stories in `_data/work_featured.yml`, ordered by what they moved. On Work every story stands on its own hill, in the same colour as on home: its scene with the result on the left, then the headline, the catch, one line on what happened, my part and the strengths on the right (the strengths drop out on phones and tablets). Order alone shows rank.

- **Rank by the impact ladder**, highest rung first: 5 moved the market (share, growth, customers), 4 moved money (funding won, spend avoided or cut), 3 changed how others work (adopted beyond my team), 2 shipped (launched, used), 1 made (a document, model or tool with no result yet). Ties go to how much I owned, then how solid the proof is.
- **One result, one story.** Projects that share a result sit in the same story, so no number is told twice. A project belongs to one story only.
- **One story, one thread.** A card belongs in a story only if its result needed it. Test it by taking the card away: if the ending would still have happened, the card belongs to one of the other questions.
- **Every result is a figure** (since 26 Dec 2026, when Prakhar asked for clear numbers on all five, in place of words such as Common ground and World first). It takes the highest-rung public figure, and the line under it finishes the sentence. Figures about process (on time, sources traced, return visits) go under What changed. Money from inside a company is never an exact sum. It is Millions, with what happened to it in the small words beside it (Millions freed, Millions a year), so two stories never show the same result. When money is the biggest thing a story moved, it leads, as "Millions", a rounded floor Prakhar has cleared, or a sum the company has published itself ($18M for the battery client's India company), because it shows the size of the result (Prakhar, 2 Jan 2027). The headline then asks the question the money answers. Never make up or estimate a figure to fill the space. A public source or Prakhar has to give it.
- **The result has to stand alone.** It says what happened, never what didn't ("Never needed", "No incidents"). A zero is fine when holding steady was the goal (0 pts of market share lost). It makes sense to someone who hasn't read the story, and it answers the headline beside it. Use the word people outside the company use: market share, not category position.
- **Say what I owned.** Every story has a "My part", shown on Work and on its page, because most results are shared. When someone else made the final call, it says so.

### Telling a story through its tension

Added 23 Dec 2026. Every Work story is told this way since 25 Dec 2026, when regional Australia and battery swapping were rewritten. The older form, with skill labels and a result band as the hero, is gone.

- **Open with the question I solved.** The headline (`hook`, 20 words) is a problem people already know, and ends on the question I had to answer, so the figure beside it reads as the answer. The line under it (`catch`, 15 words, starting “The catch:”) is what made it hard, never a second question. The same headline is used on home, on Work and on the story page. Since 2 Jan 2027, when Prakhar asked for the headlines to read as questions he solved. Before that the headline was the tension and the question sat under it.
- **Four steps, each one a decision.** A small label asks the question of that moment ("Who could we lose?"), then a short verb-led title, two or three short sentences, and the strength it shows (`strength`, 3 words). Strengths are shown where they were used.
- **The scene.** The page opens in the sky with the headline. The sun holds the result. A gold path runs along the ground past one landmark per step and climbs to the sun, and the steps are written in the ground under their landmarks. On phones each step carries its own landmark. One idea per landmark, no people, no logos, colours from the land tokens.
- **Back it with public links.** On the record (`record`) links to what companies have said publicly. How the work was used goes under What changed.
- **Never name a partner or a client.** Describe them by size ("a global fast-food giant", "a Japan-based Fortune Global 100 company"). A public link may name them. Growth that came after the work is told as what happened since, never as its result.
- The catch is set in the serif at 400: `--fs-h3` on the story page and at the top of an open hill on home, `--fs-lead` on Work.

### The same story in three places

Added 25 Dec 2026, when Prakhar asked for home, Work and the stories to be consistent in design and content. A story is met three times, and each time it has to be recognisable: home gives the problem and the figure that answers it, Work adds my part, and the page tells it all.

- **One picture.** Each story has one landmark (`MARK` in `story_scenes.py`). It stands on the story's hill on home, on its hill on Work and in its scene. No other drawing or chart stands for a story.
- **One set of words.** Result, headline, catch, where and when, My part and the three results come from the same fields everywhere. What shows on home is always on the page too. The next-story card uses the headline, so the click lands on the words it promised. The short `title` is only for browser tabs, search and link previews.
- **One order.** The question and its result, the catch, how it went (four steps), what changed (three results), my part. The page then adds On the record, What I learned, The projects behind it and Next story, in the same rows on every story.
- **One format for where and when** (`meta`): company · years. "Uber · 2024–26". See Names, under Voice and copy.
- **One name for each thing.** The five are **stories**, the six under them are **questions**, the 67 are **projects**. "Case" is only in web addresses. The Work page is "Selected work".

### The other questions

Added 25 Dec 2026, when Prakhar said 67 projects are too many for a person to read. The page that listed them all is gone. What the stories don't cover is told as a few questions in `_data/work_more.yml`, under the stories on Work.

- **Six at most.** To add one, join two or drop one. Three are from Uber and three from NRI.
- **A question a reader would ask**, in ten words, then the problem and what I did about it in 32. It passes the same test as a story: every example has to answer the question above it.
- **One result each**, the best one cards.json already makes public, in the same form as a story's (`stat`, `stat_label`). Words are fine.
- **On phones a closed row is only the question and its result.** The answer shows when it opens.
- **Three or four examples inside**, 25 words each. Say "I helped" where the card says I contributed.
- **A project sits in one place only**: a story, a question, or neither. One in neither is too small for a reader. Every project stays in full in `work/cards.json` and `llms.txt`, for AI agents.

## Illustrations: layered poster

One style, everywhere a card has no photo, screenshot or figure. Every entry in `_includes/card-art.html` is a `poster-*`. The drawing spec is in AGENTS.md under "Illustrations" and the generator is `_tools/illustrations/poster.py`.

**Contour relief** (16 Dec 2026). The posters are still drawn in one colour at set opacities. `site.css` turns each layer into a muted pigment: the sun takes gold or apricot, far hills mist or lilac, near hills sage, the ground slate, ochre or moss, by section. Since 22 Dec 2026 the pigments are the landscape's own colours. The hills carry faint contour lines (patterns in `_includes/art-defs.html`) like the ridges in the landscape. The subject is solid `--art-ink`, and cut-outs show `--art-paper`. On cards the art stays a light print in dark mode. On the land pages it has no paper and takes the land's colours instead (see The land pages). Keep the layer opacities from the drawing spec, or a layer won't pick up its pigment.

Picking the band for a card, in this order:

1. A real photo, if the card is about a place or a moment (travel, hikes).
2. A real screenshot, if the card is about something built and it reads at card size.
3. The story's own scene, if the card is a Work story.
4. Otherwise a poster.

A poster's subject is one literal object a stranger would name in two seconds (a train, a telescope, a house with map pins). Never a chart or a fake app screen. One subject, one meaning: a subject used for one thing isn't reused for another.

## Motion

Added 16 Dec 2026. The site is calm, so motion is rare and slow.

- On a page, only posters and the windpump on home move, and the wallpaper of the short version as you scroll (see The short version). Story scenes stay still while you read. The windpump slows to a stop once, when the page opens. Cards still just fade in with `.reveal`. What moves between pages, and when a hill opens, is in Moving between pages. Every poster gets its hooks from `motion()` in `_tools/illustrations/poster.py`: the shared moves are found automatically, and each poster's own move is listed in `MOVES`. A new poster needs a `MOVES` entry too.
- A poster plays once, in about 3.5 seconds with a slow ease-out, when it scrolls into view, and again when its card is hovered or focused. Then it rests on the still poster. Nothing loops.
- Every poster shares the backdrop: the sun rises, the hills settle, the contour lines slide a little like a tide, and small extras drift (birds, steam, bubbles, waves, dotted paths).
- Then the subject does one small thing that tells the card's story: a train or car rolls in, a boat rocks to rest, a hiker climbs, map pins drop, chart bars grow, windows light up, tools rise from the box. One move per poster, from the list of moves in site.css.
- Posters that come into view together start one after another, left to right.
- Things travel at most about a third of the poster's width. No bouncing, spinning (but the windpump), zooming the whole poster, or colour changes.
- With reduced motion, or without JavaScript, the poster is simply the still image.
- A story film moves only after someone presses play (see Story films).
- CSS: keyframes are named `pm-*` and live in the Motion part of `site.css`. Script: `site.js`.

### Moving between pages

Added 25 Dec 2026, when Prakhar asked whether any transitions would be meaningful and picked three. Each one shows a visitor where they went. If a movement doesn't do that, leave it out.

- **A story opens out of its hill on Work, and Back closes it onto the same hill.** Work shows the end of the story's scene, so the picture widens to the whole scene, its sky fades in, and the landmark goes to its own step. The headline and the result fade, because words that travel cross the sun.
- **Between Work, Building, Personal and About the land stays.** The old landmark sinks behind the hill and the next one rises. On phones the landmark is off the side of the screen, so only the words and the land change.
- **A hill on home opens smoothly** and pushes the ones below it down. A second tap turns it around from where it is.
- **Every other link is instant.** That includes home to a story, one story to the next, and Back from further down a story, where the picture is already off the screen.
- One speed: `--move` (0.7 seconds) and `--move-ease`. The hill takes a little less. Nothing bounces, and nothing waits for the movement to finish.
- With reduced motion, or in an older browser, pages change and hills open at once.
- CSS: keyframes are named `vt-*` and live in the Moving between pages part of `site.css`. The switch, `@view-transition`, is written in `_includes/site-head.html` inside `prefers-reduced-motion: no-preference`, because Chrome can miss it in a stylesheet that arrives late. Script: `move.js` names the parts that carry across, and `site.js` opens the hills. A story's landmark is the shape drawn with `mark=True` in `_tools/illustrations/story_scenes.py`.
- Check a change here in Chrome, Safari and Firefox. They draw it differently.

### Story films

Added 25 Dec 2026, when Prakhar asked for a short painted film for each Work story.

- **One film per Work story, on its story page only.** It sits under the four steps, in the same ground, at the full width of the page. "Watch the film ↓" under the catch leads to it. Home and Work stay still.
- **It rests on a still** with one round play button in the sun's gold, and one line under it that gives the length. No words over the picture. Pick a moment where the button covers no face or painted word, on a phone too.
- **Nothing plays or loads by itself.** No autoplay, no loop, no muted preview. The film is on YouTube (Prakhar's choice, 25 Dec 2026), and YouTube's player loads only after someone presses play, from its privacy-enhanced address (`youtube-nocookie.com`). Then YouTube's own controls take over.
- **The film tells the whole arc**, from the client's or company's problem to the result, in 60 to 90 seconds. It opens and closes on the site's own page, and the closing line is the story's result.
- **Its captions follow the same rules as the page**: only what the story says, no client or partner named. The film may show people, as simple painted figures and never a likeness. The rest of the landscape still has none.
- **The page has to work without it.** Everything the film says is also in the four steps and the rows.
- **What goes where.** The film file is never in this repo. The story's `film` in `_data/work_featured.yml` has its YouTube id (`youtube`), the line under it (`line`) and what the still shows (`alt`). The still is `assets/film/<slug>.webp`, 1280 wide and under 200 KB. While `youtube` is empty, the page shows no film.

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
- Numbers: big figures and anything with a unit use digits (6 months, 48 hours, 70%, $0). In a sentence, one to nine are words and 10 up are digits.
- No em dashes, semicolons, exclamation marks or emoji in site copy.
- Avoid "not X but Y" framing, and words he doesn't use: leverage (the verb), delve, passionate, journey, game-changer, stakeholders (say "cross-functional teams").
- Link text says where it goes. No "click here" or "learn more".
- Same thing, same word, on every page:
  - The AI section is **Things I'm building**. Page title `Things I’m building`, menu label and eyebrow `Building`, URL `/ai/`.
  - The reading page is **Reading and listening** (`/personal/consumption/`).
  - Links: "Read the story" (Work), "See the gallery" (travel).
- Writing shows as a row on the Personal hub and a link in the small print of every page's ground. One essay is enough (31 Dec 2026).
- Essays (`_posts/`) are Prakhar's own ideas and outlines, often drafted with AI in his voice, and published word for word as he signed them off. They have no hero visual, and the limits above don't apply to them (31 Dec 2026).
- **Essays carry a year, never an exact date** (2 Jan 2027, his ask), because he may publish several at once. The year is in the eyebrow (`Writing · 2027`). The lists on Writing and Personal show titles only, newest first, and the address is `/writing/<name>/`. The date in the file's name and front matter only sets the order. It stays in the feed and the sitemap, which need it, and is taken out of what search results and link previews read (`_includes/site-head.html`).
- **How I write** (2 Jan 2027, his ask) says so to readers: one small muted note under the list on Writing and at the end of every essay, because most people open an essay from a link. Its words live in `_includes/writing-note.html` only. It is never a badge, a pop-up or a line above the essay.
- Editing pass for any page: read it aloud, cut every sentence that would not be missed, then cut the adjectives.

### Names

Added 25 Dec 2026, when Prakhar asked for the names of employers, products and regions to be simplified. A reader wants to know where he worked, when, and what happened. They don't need to know how Uber is organised.

- **Two employers in labels:** "Uber" and "NRI Consulting". A label is company · years, with no product and no place. The story's own words say where.
- **Uber Eats and Uber One** are for sentences where the product is the point: food delivery, or the membership and its price. Never in a label or a job title.
- **No short forms for regions.** Write "Australia and New Zealand" and "Asia Pacific", never ANZ or APAC, on any page. In Australia, ANZ is a bank first. Both names belong in the two Uber roles, where they show the move to a wider region. In a story, say "Australia" or "five markets".
- **"Regional"** means regional Australia. For work across countries say "five markets", or leave it out.
- **Uber roles have no level** (26 Dec 2026). Name the job family and the region: "Consumer Strategy and Operations, Asia Pacific" (since Jun 2026) and "Strategy and Planning, Australia and New Zealand" (Aug 2023 to May 2026). Prakhar found that "associate" reads as junior and "senior manager" as inaccurate, so neither is anywhere on the site, including the CV PDF, the structured data and the files for AI tools.
- **Nomura Research Institute** is spelled out once on the CV and on the About logo. Never "Nomura" alone, which reads as the bank.
- **Files for AI tools** (`work/cards.json`, `llms.txt`) keep ANZ and APAC as tags, and in projects that no page shows, so a search for either still finds him.

## The style check

`python3 _tools/style_lint.py` (needs PyYAML for the card-length checks) runs on every pull request and push to main through `.github/workflows/style-check.yml`. It fails on:

- CSS: a font size that isn't a `--fs-*` token, a weight, letter-spacing, radius, shadow or rem spacing value off the lists above, a shadow on a card, a dashed or dotted border, a hover that lifts, tilts or zooms, a raw colour outside the token blocks, or any gradient besides link underlines.
- Illustrations: any `card-art.html` entry that isn't a `poster-*`, or a reference to a drawing that doesn't exist.
- Landscape: a page head without its hills, a project page without its own illustration, a home section without its linked heading, more than five stories, a card on a land page, more than five hills on Things I'm building, or a drawn include that no longer matches `landscape.py` or `story_scenes.py`.
- The gold field: a project with no name, title or illustration of its own, a kind without exactly one lead, a lead without its context and question, home showing anything but four of the leads, or a scene on home that shows other projects, or another order, than the words under it.
- Work stories: a missing field, no picture, fewer than four full steps, a step whose `ask` isn't a question, a result that isn't a figure, or a `meta` that isn't "Uber · years" or "NRI Consulting · years".
- Names: an Uber job level anywhere, or ANZ or APAC on a page people read.
- Motion: keyframes that aren't poster motion (`pm-*`) or a move between pages (`vt-*`), an animation that loops, a missing reduced-motion block, or page changes that don't switch off with reduced motion.
- Short version: a token that differs from `site.css`, a picture among the words, a season or hour with no wallpaper, a wallpaper that is too heavy, or no way to it from the menu.
- Copy: em dashes, semicolons, avoided words, titles and headings not in sentence case, ledes over 15 words, and card titles and lines over their limits in `_data/home.yml`, `_data/work_featured.yml` and `_data/ai_experiments.yml`.

For a deliberate one-off in CSS, end the line with `/* style-ok: <reason> */`. If the same exception is needed twice, change this guide instead.

What the check can't see, check by eye: one point per screen, picture first, one primary button, and both themes on desktop and phone.
