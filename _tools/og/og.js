// Link preview images (Open Graph, 1200x630) in the site's own look.
// Build the site, serve it (e.g. `python3 -m http.server 4000` in _site), then run:
//   node _tools/og/og.js http://localhost:4000 assets/og [case-]   (the last part draws only names that start with it)
// Each card borrows a poster or a photo from a built page. A poster from a land page (Building, About, Personal) keeps that page's land behind it, so the art always matches the live site.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const CARDS = [
  { out: 'home', from: '/', portrait: true, eyebrow: 'Strategy, operations and planning · Consumer tech · Melbourne, Australia', title: 'Hi, I’m Prakhar. I turn ambiguous problems into clear strategy, backed by quantitative and qualitative data.', line: '' },
  { out: 'about', from: '/about/', poster: 'railway', hue: 'about', eyebrow: 'About', title: 'The path so far', line: 'A railway childhood in India, IIT Bombay, a detour for impact, then consulting and Melbourne.' },
  { out: 'work', from: '/work/', poster: 'briefcase', hue: 'work', eyebrow: 'Work', title: 'Selected work', line: 'Ambiguous problems turned into decisions, then run across teams.' },
  { out: 'cv', from: '/work/', poster: 'cv', hue: 'about', eyebrow: 'Work', title: 'CV', line: 'Strategy and operations at Uber and NRI Consulting. IIT Bombay.' },
  { out: 'building', from: '/ai/', poster: 'house-pins', hue: 'ai', eyebrow: 'Building', title: 'Things I’m building', line: 'Problems I found myself and keep returning to, with AI doing the building.' },
  { out: 'personal', from: '/personal/', poster: 'hike', hue: 'personal', eyebrow: 'Personal', title: 'Personal pursuits', line: 'Travel, hikes, fitness and reading.' },
  { out: 'travel', from: '/personal/travel-photography/', photo: 'img[src*="/travel/"]', eyebrow: 'Personal', title: 'Travel and photography', line: 'Every place I’ve been, on one map, with photos.' },
  { out: 'hikes', from: '/personal/', poster: 'hike', hue: 'personal', eyebrow: 'Personal', title: 'Hikes', line: 'Every trail I’ve walked, from Melbourne river loops to New Zealand.' },
  { out: 'fitness', from: '/personal/', poster: 'run', fit: 'xMidYMid slice', hue: 'personal', eyebrow: 'Personal', title: 'Fitness', line: 'Functional fitness for a long healthspan, not for looks.' },
  { out: 'reading', from: '/personal/', poster: 'read', hue: 'personal', eyebrow: 'Personal', title: 'Reading and listening', line: 'Books, podcasts and columns, mostly as audio and always long-form.' },
  { out: 'always-on-the-next-thing', from: '/personal/', poster: 'write', hue: 'personal', eyebrow: 'Writing', title: 'Always on the next thing', line: '2026 was a weird year for me.' },
  { out: 'ai-did-not-make-my-job-faster', from: '/personal/', poster: 'write', hue: 'personal', eyebrow: 'Writing', title: 'AI did not make my job faster', line: 'It changed what the job is.' },
  { out: 'i-keep-changing-my-mind-about-ai', from: '/personal/', poster: 'write', hue: 'personal', eyebrow: 'Writing', title: 'I keep changing my mind about AI', line: 'I use it more than ever, and worry more about where it leads.' },
  { out: 'how-i-travel', from: '/personal/', poster: 'write', hue: 'personal', eyebrow: 'Writing', title: 'How I travel', line: 'For me, travel is an exercise in exploration.' },
  { out: 'the-speed-of-a-place', from: '/personal/', poster: 'write', hue: 'personal', eyebrow: 'Writing', title: 'The speed of a place', line: 'Every place has a speed at which it wants to be seen.' },
  { out: 'nope-none-of-them', from: '/about/', poster: 'railway', hue: 'about', eyebrow: 'Writing', title: 'Nope, none of them', line: 'What 88 choices about my website say about my taste.' },
  { out: 'sukoon', from: '/ai/', poster: 'house-pins', hue: 'ai', eyebrow: 'Building', title: 'Sukoon: a memory for every home', line: 'Every home inspection report, turned into a plan for the house.' },
  { out: 'how-i-ai', from: '/ai/', poster: 'steps', hue: 'ai', eyebrow: 'Building', title: 'How I AI: a self-audit', line: 'Eight leadership jobs, redesigned around AI. Re-issued monthly.' },
  { out: 'after-ai', from: '/ai/', poster: 'telescope', hue: 'ai', eyebrow: 'Building', title: 'After AI: reasoning from history', line: 'What comes after AI, reasoned from past revolutions.' },
  { out: 'wheel-or-wire', from: '/ai/', poster: 'car', hue: 'ai', eyebrow: 'Building', title: 'Wheel or Wire', line: 'The true cost of a car, new or used, petrol or EV.' },
  { out: 'waurnvale', from: '/ai/', poster: 'room', hue: 'ai', eyebrow: 'Building', title: 'Waurnvale interiors', line: 'Testing whole rooms before buying a thing.' },
  { out: 'home-buying', from: '/ai/', poster: 'houses', hue: 'ai', eyebrow: 'Building', title: 'Home buying command center', line: 'One system for buying a home.' },
  { out: 'sublease', from: '/ai/', poster: 'apartment', hue: 'ai', eyebrow: 'Building', title: 'Abbotsford sublease landing page', line: 'A rental listing built with AI in an evening.' },
  { out: 'site-build', from: '/ai/', poster: 'browser', hue: 'ai', eyebrow: 'Building', title: 'How this site was built', line: 'I run this site like a product. AI agents do the production.' },
  { out: 'digital-self', from: '/ai/', poster: 'self', hue: 'ai', eyebrow: 'Building', title: 'The Digital Self', line: 'An AI autobiography written from 5,384 tweets.' },
  { out: 'mercor', from: '/ai/', poster: 'rubric', hue: 'ai', eyebrow: 'Building', title: 'Mercor rubrics bootcamp', line: 'Notes on how AI gets graded.' },
];

// One card per Work story, with its picture (work/cases/*.md front matter). Forwarding pages have no result.
const CASES_DIR = path.join(__dirname, '..', '..', 'work', 'cases');
if (fs.existsSync(CASES_DIR)) {
  for (const f of fs.readdirSync(CASES_DIR).filter(f => f.endsWith('.md')).sort()) {
    const fm = fs.readFileSync(path.join(CASES_DIR, f), 'utf8').split('---')[1];
    const get = k => { const m = fm.match(new RegExp('^' + k + ': (.*)$', 'm')); return m ? m[1].replace(/^"|"$/g, '') : ''; };
    if (!get('stat')) continue;
    // A story opens with its picture, so its card is the top of its page.
    CARDS.push({ out: 'case-' + f.replace('.md', ''), from: get('permalink'), story: true, eyebrow: get('eyebrow').replace(/^Work · /, 'Work · '), title: get('title'), line: get('lede') });
  }
}

const CSS = `
  body > *:not(.og):not(svg[aria-hidden]) { display: none !important; }
  body { margin: 0; background: var(--sky); }
  body.gold-page { --lay: var(--gold); } body.life-page { --lay: var(--land-6); }   /* one colour per section, though the pages deepen */
  .og { position: fixed; inset: 0; width: 1200px; height: 630px; display: grid; grid-template-columns: 1fr 540px;
        gap: 56px; align-items: center; padding: 0 72px; box-sizing: border-box; font-family: var(--sans); color: var(--text); }
  .og-who { display: flex; align-items: center; gap: 14px; font-family: var(--serif); font-size: 30px; font-weight: 600; }
  .og-who img { width: 52px; height: 52px; border-radius: 50%; }
  .og-eyebrow { display: block; margin-top: 64px; font-size: 18px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); }
  .og h1 { font-family: var(--serif); font-weight: 600; font-size: 62px; line-height: 1.05; letter-spacing: -0.02em; margin: 14px 0 22px; }
  .og p { font-size: 27px; line-height: 1.4; color: var(--muted); margin: 0; max-width: 30ch; }
  .og-art { width: 540px; height: 260px; border-radius: 22px; overflow: hidden; border: 1px solid var(--line); background: var(--art-paper); position: relative; }
  .og-art .card-art { position: absolute; inset: 0; height: 100% !important; margin: 0; border: 0; }
  .og-art .card-art svg { width: 100%; height: 100%; }
  .og-art > img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .og.is-home { grid-template-columns: 1fr 400px; gap: 40px; align-items: start; padding-top: 64px; overflow: hidden; }
  .og.is-home .og-eyebrow { margin: 0; text-transform: none; letter-spacing: 0; font-weight: 400; font-size: 23px; text-wrap: balance; }
  .og.is-home h1 { font-size: 59px; line-height: 1.09; margin: 18px 0 0; }
  .og.is-home .og-art { width: 400px; height: 400px; margin-top: 70px; box-sizing: border-box; padding: 15px; border: 0; border-radius: 50%; background: var(--sun); }
  .og.is-home .og-art img { border-radius: 50%; }
  .og.is-land .og-art { height: 300px; padding: 0; border: 0; background: var(--lay); }
  .og.is-land .og-art .card-art { inset: auto 0 34px; height: auto !important; }
  .og.is-story { display: block; padding: 40px 48px; overflow: hidden; }
  .og.is-story .og-who { font-size: 26px; }
  .og.is-story .og-who img { width: 44px; height: 44px; }
  .og.is-story .og-eyebrow { margin-top: 28px; }
  .og.is-story h1 { width: 780px; font-size: 50px; line-height: 1.1; margin: 12px 0 14px; text-wrap: balance; }
  .og.is-story .og-say p { max-width: 700px; font-family: var(--serif); color: var(--accent); text-wrap: balance; }
  .og.is-story .story-scene { left: 48px; bottom: 44px; width: 1104px; }
  .og.is-story .story-sun { max-width: none; font-size: 20px; line-height: 1.35; color: var(--on-sun); }
  .og.is-story .story-sun strong { font-size: 54px; }
  .og-ground { position: absolute; left: 0; right: 0; bottom: 0; height: 60px; background: var(--land-6); }
  .og-land { position: absolute; inset: 0; --lay: var(--land-1); --thing: var(--thing-1); }
  .og-land .ridge { top: auto; bottom: 0; height: 190px; }
`;

(async () => {
  const [base, outDir, only = ''] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1, colorScheme: 'light', reducedMotion: 'reduce' });
  for (const c of CARDS.filter(c => c.out.startsWith(only))) {
    await page.goto(base + c.from, { waitUntil: 'load' });
    if (c.poster && !await page.$(`svg[data-motion="${c.poster}"]`)) { console.log('kept', c.out + ':', c.poster, 'is not drawn on', c.from, 'any more'); continue; }
    await page.evaluate(async ({ c, css }) => {
      const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s);
      document.documentElement.setAttribute('data-theme', 'light');
      let art = '';
      if (c.portrait) art = `<img src="/assets/portrait.jpg" alt="">`;
      else if (c.story) art = '';
      else if (c.photo) { const im = document.querySelector(c.photo); art = `<img src="${im.currentSrc || im.src}" alt="">`; }
      else {
        const svg = document.querySelector(`svg[data-motion="${c.poster}"]`);
        const clone = svg.closest('.card-art').cloneNode(true);
        clone.className = 'card-art tile-' + c.hue;
        clone.querySelector('svg').setAttribute('preserveAspectRatio', c.fit || 'xMidYMax meet');
        art = clone.outerHTML;
      }
      const el = document.createElement('div');
      const story = c.story && document.querySelector('.story-head');
      el.className = 'og' + (c.portrait ? ' is-home' : c.poster && document.body.classList.contains('land-page') ? ' is-land' : '');
      el.innerHTML = `<div><div class="og-who"><img src="/assets/portrait.jpg" alt="">Prakhar Singh</div>
        <span class="og-eyebrow"></span><h1></h1><p></p></div><div class="og-art field">${art}</div>`;
      el.querySelector('.og-eyebrow').textContent = c.eyebrow;
      el.querySelector('h1').textContent = c.title;
      el.querySelector('p').textContent = c.line;
      if (c.portrait) { // the home card is the top of the landscape: the portrait as the sun behind the first hill
        el.querySelector('.og-who').remove();
        const land = document.createElement('div'); land.className = 'og-land';
        land.innerHTML = document.querySelector('.lay-1 .ridge').outerHTML; el.appendChild(land);
      }
      if (story) {
        el.classList.add('is-story');
        el.querySelector('.og-art').remove();
        el.firstElementChild.classList.add('og-say');
        el.querySelector('h1').textContent = story.querySelector('h1').textContent;
        el.querySelector('p').textContent = story.querySelector('.story-ask').textContent;
        const ground = document.createElement('div'); ground.className = 'og-ground';
        el.prepend(ground, story.querySelector('.story-scene').cloneNode(true));
        el.lastElementChild.style.position = 'relative';
      }
      document.body.appendChild(el);
      await document.fonts.ready;
      await Promise.all([...el.querySelectorAll('img')].map(i => i.decode().catch(() => {})));
    }, { c, css: CSS });
    await page.waitForTimeout(300);
    await page.screenshot({ path: path.join(outDir, c.out + '.jpg'), type: 'jpeg', quality: 88 });
    console.log('wrote', c.out);
  }
  await browser.close();
})();
