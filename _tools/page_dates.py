#!/usr/bin/env python3
"""When each page in the sitemap last changed, for search engines.

  python3 _tools/page_dates.py    # writes _data/page_dates.yml

Google and Bing use the sitemap's dates to choose what to read again, and ignore them if they are
wrong. So a page's date moves only when its own words or data change (its file, plus USES below),
not when a shared layout or style does. sitemap.xml, person-ld.html and case-ld.html read the file.
The style check fails when a page has changed and this hasn't been rerun.
"""
import datetime, glob, hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "_data/page_dates.yml"

# What a page shows from other files.
USES = {
    "/": ["_data/home.yml", "_data/work_featured.yml"],
    "/work/": ["_data/work_featured.yml", "_data/work_more.yml"],
    "/about/": ["_data/home.yml"],
    "/cv/": ["_includes/cv-body.html"],
    "/ai/": ["_data/ai_experiments.yml", "_data/ai_groups.yml"],
    "/ai/the-digital-self/": ["_includes/digital_self_bio.md"],
    "/personal/consumption/": ["_data/consumption.yml"],
    "/personal/hikes/": ["_data/hikes.json"],
    "/personal/travel-photography/": ["_data/travel_places.json", "_data/travel_countries.yml", "_data/travel_photos.yml"],
}
# Files in the sitemap that are not Jekyll pages.
FILES = {"/llms.txt": "llms.txt", "/work/cards.json": "work/cards.json", "/ai/how-i-ai/": "ai/how-i-ai/index.html"}


def pages():
    """Every address in the sitemap and the files it is made from."""
    out = {url: [path] for url, path in FILES.items()}
    for path in sorted(p for g in ("*.md", "*.html", "ai/*.md", "personal/*.md", "work/**/*.md")
                       for p in glob.glob(g, root_dir=ROOT, recursive=True)):
        m = re.match(r"---\n(.*?)\n---\n", open(os.path.join(ROOT, path), encoding="utf-8").read(), re.S)
        if not m or re.search(r"^sitemap:\s*false", m.group(1), re.M):
            continue
        link = re.search(r"^permalink:\s*[\"']?([^\"'\s]+)", m.group(1), re.M)
        stem = re.sub(r"(^|/)index$", r"\1", os.path.splitext(path)[0])
        url = link.group(1) if link else "/" + stem + ("/" if stem and not stem.endswith("/") else "")
        out[url] = [path] + USES.get(url, [])
    for path in glob.glob("assets/cv/*.pdf", root_dir=ROOT):
        out["/" + path] = [path]
    return out


def digest(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(open(os.path.join(ROOT, p), "rb").read())
    return h.hexdigest()[:12]


def stored():
    path = os.path.join(ROOT, OUT)
    text = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    return {url: (date, mark) for url, date, mark in re.findall(r'^"(.+?)": \{ date: ([\d-]+), hash: "(\w+)" \}$', text, re.M)}


def stale():
    """Pages that changed since the file was written, and pages that came or went."""
    old, now = stored(), pages()
    return sorted([u for u in now if old.get(u, ("", ""))[1] != digest(now[u])] + [u for u in old if u not in now])


def first_date(paths):
    """A page new to the file takes its date from git, or today if it isn't committed yet."""
    def git(*args):
        return subprocess.run(["git", "-C", ROOT, *args, "--", *paths], capture_output=True, text=True).stdout.strip()
    return git("log", "-1", "--format=%as") if not git("status", "--porcelain") else ""


def main():
    old, today = stored(), datetime.date.today().isoformat()
    lines = ["# When each page last changed. Written by _tools/page_dates.py, don't edit by hand."]
    for url, paths in sorted(pages().items()):
        date, mark = old.get(url, ("", ""))
        now = digest(paths)
        if mark != now:
            date = today if mark else first_date(paths) or today
        lines.append(f'"{url}": {{ date: {date}, hash: "{now}" }}')
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"wrote {OUT}: {len(lines) - 1} pages")


if __name__ == "__main__":
    main()
