/* Cloudflare Worker on prakharsingh.com/e. Checks each event from assets/js/visits.js and stores it in D1.
   Anyone can post here, so every field must match a strict pattern: no free text reaches the table.
   Setup and queries: README.md. */

const ORIGIN = 'https://prakharsingh.com';
const TYPES = ['view', 'leave', 'open', 'film', 'cv', 'contact', 'out'];
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|preview|python|curl|axios|node-fetch|go-http|java\/|scrap/i;
const CLOUD = /amazon|aws|google cloud|alibaba|aliyun|tencent|huawei|digitalocean|ovh|hetzner|linode|akamai|oracle|vultr|choopa|contabo|leaseweb|m247|datacamp|hosting|data ?cent/i;
const APPS = [[/LinkedInApp/, 'linkedin-app'], [/Instagram/, 'instagram-app'], [/Twitter/, 'x-app'], [/FBAN|FBAV/, 'facebook-app']];

const match = (value, pattern) => (typeof value === 'string' && pattern.test(value) ? value : null);
const count = (value, max) => (Number.isFinite(value) && value >= 0 ? Math.min(Math.round(value), max) : null);

let today = { day: '', salt: '' };
async function saltFor(day, db) {
  if (today.day !== day) {
    await db.batch([
      db.prepare('INSERT OR IGNORE INTO salts (day, salt) VALUES (?, ?)').bind(day, crypto.randomUUID()),
      db.prepare('DELETE FROM salts WHERE day < ?').bind(day),
    ]);
    const row = await db.prepare('SELECT salt FROM salts WHERE day = ?').bind(day).first();
    today = { day, salt: row.salt };
  }
  return today.salt;
}

async function visitId(request, agent, db) {
  const salt = await saltFor(new Date().toISOString().slice(0, 10), db);
  const text = [salt, request.headers.get('cf-connecting-ip'), agent].join('|');
  const hash = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));
  return Array.from(hash.slice(0, 8), (b) => b.toString(16).padStart(2, '0')).join('');
}

async function store(request, e, env) {
  const agent = request.headers.get('user-agent') || '';
  const cf = request.cf || {};
  const view = e.type === 'view';
  const leave = e.type === 'leave';
  const app = APPS.find(([pattern]) => pattern.test(agent));
  const width = count(e.width, 10000);
  await env.DB.prepare(
    'INSERT INTO events (visit, page, type, path, target, ref, source, country, device, secs, depth, reached, active, bot) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)'
  ).bind(
    await visitId(request, agent, env.DB),
    e.page,
    e.type,
    e.path,
    match(e.target, /^[\w./~%@-]{1,120}$/),
    view ? match(e.ref, /^[a-z0-9.-]{1,80}$/) || (app ? app[1] : null) : null,
    view ? match(e.source, /^[a-z0-9-]{1,60}$/) : null,
    match(cf.country, /^[A-Z0-9]{2}$/),
    view && width ? (width < 600 ? 'phone' : width <= 1024 ? 'tablet' : 'desktop') : null,
    leave ? count(e.secs, 7200) : null,
    leave ? count(e.depth, 100) : null,
    leave ? match(e.reached, /^[a-z0-9-]{1,60}$/) : null,
    leave ? (e.active ? 1 : 0) : null,
    BOT.test(agent) ? 'bot' : CLOUD.test(cf.asOrganization || '') ? 'cloud' : null
  ).run();
}

export default {
  async fetch(request, env, ctx) {
    if (request.method !== 'POST') return new Response(null, { status: 405 });
    if (request.headers.get('origin') !== ORIGIN) return new Response(null, { status: 403 });
    let e;
    try {
      const body = await request.text();
      e = body.length <= 1000 ? JSON.parse(body) : null;
    } catch {
      e = null;
    }
    if (!e || !TYPES.includes(e.type) || !match(e.page, /^[a-z0-9]{1,12}$/) || !match(e.path, /^\/[\w./%-]{0,150}$/)) {
      return new Response(null, { status: 400 });
    }
    ctx.waitUntil(store(request, e, env));
    return new Response(null, { status: 204 });
  },
};
