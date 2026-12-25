# Visitor counts

What people do on prakharsingh.com, so the next change is based on use. Two halves:

- `assets/js/visits.js` runs on every page and sends small events to `/e`.
- `worker.js` is a Cloudflare Worker on `prakharsingh.com/e`. It checks each event and adds a row to a D1 database, `site-visits` (`schema.sql`).

Both live in Prakhar's Cloudflare account, on the free plan. Cloudflare's own Web Analytics still runs beside it. It covers speed, but it samples about one page view in ten and can't record clicks.

## Events

| Event | When | Extra |
| --- | --- | --- |
| `view` | A page comes on screen | where from, `?from=` tag, device |
| `leave` | They leave or switch tabs. The last one per page view counts | seconds on screen, depth in percent, last part reached |
| `open` | They open a hill, a project, a milestone or any other row | its id, or its heading |
| `film` | They press play or "Watch the film" | |
| `cv` | They click the CV PDF | |
| `contact` | They click Email me or LinkedIn | `email` or `linkedin` |
| `out` | They click any other outside link | its address |

## Privacy

- No cookies. Visits are grouped by a hash of address, browser and a random salt that is deleted the next day, so nobody can be named or followed from one day to the next. The address itself is never stored.
- Browsers that send Global Privacy Control or Do Not Track aren't counted.
- Prakhar's own browsers: open `prakharsingh.com/?count=off` once in each. `?count=on` undoes it.

## Tagging a link

Add `?from=` to a link you share, such as `prakharsingh.com/?from=resume`, and its visits carry that name.

## Reading it

Query the `people` view, which leaves out crawlers. Counts are small, so read single visits as well as totals, and don't call a difference real under about 30 visits a side.

```sql
-- Where visits come from
SELECT COALESCE(source, ref, 'direct') AS came_from, COUNT(DISTINCT visit) AS visits FROM people GROUP BY 1 ORDER BY 2 DESC;

-- Pages: visits, typical time and depth
SELECT path, COUNT(DISTINCT visit) AS visits, ROUND(AVG(secs)) AS secs, ROUND(AVG(depth)) AS depth FROM people GROUP BY 1 ORDER BY 2 DESC;

-- How far down the home page people get
SELECT reached, COUNT(*) AS views FROM people WHERE path = '/' GROUP BY 1 ORDER BY 2 DESC;

-- What they do
SELECT type, path, target, COUNT(DISTINCT visit) AS visits FROM events
WHERE type NOT IN ('view', 'leave') AND page IN (SELECT page FROM people) GROUP BY 1, 2, 3 ORDER BY 4 DESC;

-- One visit, step by step
SELECT at, type, path, target, secs, depth, reached FROM events WHERE visit = ? ORDER BY id;
```

## Changing it

Edit `worker.js`, then upload it with the settings in `wrangler.toml` (`npx wrangler deploy` in this folder, or the Cloudflare API). The site itself needs no change unless `visits.js` changes too.
