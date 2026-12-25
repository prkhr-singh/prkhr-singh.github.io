-- One row per thing a visitor does. What each event means: README.md.
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY,
  at TEXT NOT NULL DEFAULT (datetime('now')), -- UTC
  visit TEXT NOT NULL,   -- same browser, same day (UTC). Can't be traced back or followed to the next day
  page TEXT NOT NULL,    -- one page view
  type TEXT NOT NULL,    -- view, leave, open, film, cv, contact, out
  path TEXT NOT NULL,
  target TEXT,           -- open, contact, out: what was opened or clicked
  ref TEXT,              -- view: the site or app they came from
  source TEXT,           -- view: ?from= or ?utm_source= on the link
  country TEXT,
  device TEXT,           -- view: phone, tablet or desktop, by window width
  secs INTEGER,          -- leave: seconds on screen
  depth INTEGER,         -- leave: how far down the page, in percent
  reached TEXT,          -- leave: the last part of the page that came on screen
  active INTEGER,        -- leave: 1 if they moved, touched or typed
  bot TEXT               -- 'bot' if the browser says so, 'cloud' if it runs in a data centre
);
CREATE INDEX IF NOT EXISTS events_at ON events (at);
CREATE INDEX IF NOT EXISTS events_page ON events (page, type);

-- What to query: one row per page view by a person, with how long they stayed and how far they got.
-- A person moved, touched or typed. Everything else is a crawler, or left within a moment.
CREATE VIEW IF NOT EXISTS people AS
SELECT v.at, v.visit, v.page, v.path, v.ref, v.source, v.country, v.device, l.secs, l.depth, l.reached
FROM events v
JOIN events l ON l.id = (SELECT MAX(id) FROM events WHERE page = v.page AND type = 'leave')
WHERE v.type = 'view' AND v.bot IS NOT 'bot' AND l.active = 1;

-- Today's random salt for `visit`. Yesterday's is deleted, so old visits can't be worked back to anyone.
CREATE TABLE IF NOT EXISTS salts (day TEXT PRIMARY KEY, salt TEXT NOT NULL);
