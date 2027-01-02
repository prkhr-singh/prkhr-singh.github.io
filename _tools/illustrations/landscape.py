#!/usr/bin/env python3
"""The landscape: hill ridges with contour lines and small silhouettes (STYLE_GUIDE.md, "Landscape").

Run from anywhere:  python3 _tools/illustrations/landscape.py
Writes four includes. Edit this file and rerun, don't edit them:
  _includes/ridge.html    the top edge of one land layer on the home page, by name
  _includes/horizon.html  the hills under a page head, by section (work, ai, about, personal, plain),
                          and field, path and hills for the land pages
  _includes/foothills.html  the hills above the ground at the foot of every page but home
  _includes/gold-scene.html  the four projects on home's gold field, standing on one hill. Each is taken from its
                          poster in card-art.html, so rerun this after a change there

A ridge is a smooth line through a few points (x as a share of the width, y in units). Silhouettes
are placed by x, and stand on the line. Colours are tokens from site.css, never values.
"""
import bisect
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 1440


class Ridge:
    def __init__(self, points, width=W):
        self.w = width
        self.p = [(x * width, y) for x, y in points]
        p = self.p
        self.m = []                                    # slope at each point
        for i in range(len(p)):
            a, b = p[max(i - 1, 0)], p[min(i + 1, len(p) - 1)]
            self.m.append((b[1] - a[1]) / (b[0] - a[0]))

    def y(self, share):
        """Height of the line at a share of the width."""
        x = share * self.w
        i = min(max(bisect.bisect_right([a for a, _ in self.p], x) - 1, 0), len(self.p) - 2)
        (x0, y0), (x1, y1) = self.p[i], self.p[i + 1]
        h = x1 - x0
        t = (x - x0) / h
        return ((2 * t**3 - 3 * t * t + 1) * y0 + (t**3 - 2 * t * t + t) * h * self.m[i]
                + (-2 * t**3 + 3 * t * t) * y1 + (t**3 - t * t) * h * self.m[i + 1])

    def path(self, dy=0, flat=1.0):
        """The line as a path, moved down by dy and flattened towards its average height."""
        mean = sum(y for _, y in self.p) / len(self.p)

        def at(y):
            return round(mean + (y - mean) * flat + dy, 1)
        out = f"M{self.p[0][0]:.0f} {at(self.p[0][1])}"
        for i in range(len(self.p) - 1):
            (x0, y0), (x1, y1) = self.p[i], self.p[i + 1]
            h = (x1 - x0) / 3
            out += (f"C{x0 + h:.0f} {at(y0 + self.m[i] * h)} {x1 - h:.0f} {at(y1 - self.m[i + 1] * h)} "
                    f"{x1:.0f} {at(y1)}")
        return out


# ---- Silhouettes. The ground is y = 0 and up is negative ---------------------------------
TREE = '<path d="M-2 0V-22H2V0Z"/><circle cx="0" cy="-34" r="14"/><circle cx="-10" cy="-26" r="10"/><circle cx="10" cy="-26" r="10"/>'
HOUSE = '<path d="M-30-26 0-50 30-26V0H-30Z"/>'
WINDPUMP = ('<path d="M-14 0-3-84H3L14 0H10L6-30H-6L-10 0Z"/><path d="M4-90 34-96V-80Z"/><g class="land-turn">'
            + "".join(f'<path d="M0-88-5-118H5Z" transform="rotate({a} 0 -88)"/>' for a in range(0, 360, 45)) + "</g>")
SIGN = '<path d="M-3 0V-82H3V0Z"/><path d="M-6-78H34L44-69 34-60H-6Z"/><path d="M6-54H-34L-44-45-34-36H6Z"/>'
DOME = '<path d="M-34 0V-30A34 34 0 0 1 34-30V0Z"/><path d="M4-58 40-96 48-88 14-50Z"/>'
RICKSHAW = ('<path fill-rule="evenodd" d="M-46-10V-52Q-46-64-34-64H14Q24-64 30-50L40-30Q48-28 48-18V-10ZM-36-54V-32H-10V-54Z'
            'M-2-54V-22H12L22-34 12-54Z"/><circle cx="-26" cy="-7" r="9"/><circle cx="32" cy="-7" r="9"/>')
SWAP = ('<path fill-rule="evenodd" d="M-24 0V-76H24V0ZM-16-68V-52H-3V-68ZM3-68V-52H16V-68ZM-16-46V-30H-3V-46ZM3-46V-30H16V-46Z"/>')
TENT = '<path fill-rule="evenodd" d="M-40 0-3-54-8-61-3-64 0-59 3-64 8-61 3-54 40 0ZM-9 0H9L0-26Z"/>'

# A goose facing right, with its egg behind it (.egg takes its own colour where a drawing wants one)
GOOSE = ('<path d="M-66-52C-50-50-36-56-18-56C0-56 12-50 20-46C26-56 20-70 22-84C24-98 42-102 50-90L66-84 49-80C40-80 36-76 38-66'
         'C42-48 46-28 28-16C12-6-20-6-38-18C-52-28-60-40-66-52Z"/><path d="M-6-14H-2V-2H6V1H-6ZM10-14H14V-2H22V1H10Z"/>'
         '<ellipse class="egg" cx="-66" cy="-13" rx="11" ry="14.5"/>')

# An umbrella over a few homes: the customers worth protecting
UMBRELLA = ('<path d="M-54-58A54 48 0 0 1 54-58Q45-68 36-58Q27-68 18-58Q9-68 0-58Q-9-68-18-58Q-27-68-36-58Q-45-68-54-58Z"/>'
            '<path d="M-1.8-60V-2H1.8V-60ZM-1.5-114H1.5V-104H-1.5Z"/>')
# A crane building one view. The load hangs on its own, so a scene can colour it
CRANE = ('<path d="M-5 0V-120H5V0ZM-34-122H96V-114H-34ZM0-138 5-122H-5ZM-36-122H-18V-104H-36Z"/>'
         '<path d="M0-137-32-121V-119L0-135 90-119V-121ZM73-115H75V-84H73Z"/>')
LOAD = '<path d="M60-84H88V-66H60Z"/>'
FRAME = ('<path fill-rule="evenodd" d="M-34 0V-52H34V0ZM-28-46V-30H-12V-46ZM-7-46V-30H8V-46ZM13-46V-30H28V-46ZM-28-24V-8H-12V-24Z'
         'M-7-24V-8H8V-24ZM13-24V-8H28V-24Z"/>')


def stand(ridge, share, scale, shape, sink=3, dy=0):
    return f'<g transform="translate({share * ridge.w:.0f} {ridge.y(share) + sink + dy:.1f}) scale({scale})">{shape}</g>'


# ---- Home: one ridge per layer. A story's hill carries the landmark its card and page show (MARK in story_scenes.py) --------------------------------------------------------------
HOME = {
    "land-1": Ridge([(0, 120), (.14, 70), (.3, 112), (.5, 62), (.68, 104), (.84, 38), (1, 84)]),
    "land-2": Ridge([(0, 60), (.16, 104), (.34, 48), (.52, 96), (.7, 56), (.86, 110), (1, 72)]),
    "land-3": Ridge([(0, 110), (.2, 46), (.4, 98), (.6, 70), (.78, 30), (.92, 82), (1, 66)]),
    "land-4": Ridge([(0, 50), (.18, 92), (.36, 60), (.55, 108), (.74, 64), (.9, 40), (1, 70)]),
    "land-5": Ridge([(0, 104), (.15, 66), (.33, 96), (.5, 44), (.66, 84), (.82, 60), (1, 108)]),
    "gold": Ridge([(0, 84), (.25, 40), (.5, 74), (.75, 46), (1, 88)]),
    "land-6": Ridge([(0, 60), (.2, 92), (.45, 52), (.7, 96), (.88, 58), (1, 74)]),
    "land-7": Ridge([(0, 96), (.18, 58), (.4, 100), (.62, 50), (.8, 88), (1, 60)]),
}
r = HOME
ON_HOME = {
    # The windpump stands beside the portrait, so on narrow screens (where the portrait covers it) it is hidden.
    "land-1": (stand(r["land-1"], .12, .8, TREE) + stand(r["land-1"], .15, .6, TREE) + stand(r["land-1"], .39, .7, TREE)
               + '<g class="land-town">' + stand(r["land-1"], .53, 1, WINDPUMP) + stand(r["land-1"], .497, .72, HOUSE)
               + stand(r["land-1"], .446, .6, HOUSE) + stand(r["land-1"], .472, .8, TREE) + "</g>"),
    # Cover for the customers worth protecting
    "land-2": (stand(r["land-2"], .54, 1, UMBRELLA) + stand(r["land-2"], .519, .5, HOUSE) + stand(r["land-2"], .561, .5, HOUSE)
               + stand(r["land-2"], .595, .8, TREE)),
    # Building one view of five markets
    "land-3": stand(r["land-3"], .61, .95, CRANE + LOAD) + stand(r["land-3"], .68, .85, FRAME) + stand(r["land-3"], .57, .8, TREE),
    # The goose that lays golden eggs: a success nobody wanted to break
    "land-4": stand(r["land-4"], .65, .9, GOOSE),
    # Battery swapping: the three-wheeler and its station
    "land-5": stand(r["land-5"], .5, 1, RICKSHAW) + stand(r["land-5"], .555, .9, SWAP),
    # Nothing on "gold": its four projects stand in the field itself (gold_scene)
}


def ridge_svg(name, lines=7, height=520):
    line = HOME[name]
    contours = "".join(f'<path d="{line.path(26 + k * k * 3.2 + k * 22, max(.15, 1 - k * .12))}"/>' for k in range(1, lines))
    # bare=true leaves the landmarks out: on the other land pages each hill holds a picture of its own
    things = f'{{%- unless include.bare -%}}<g class="land-things">{ON_HOME[name]}</g>{{%- endunless -%}}' if name in ON_HOME else ""
    return (f'<svg class="ridge" viewBox="0 0 {W} {height}" preserveAspectRatio="xMidYMin slice" aria-hidden="true">{things}'
            f'<path class="ridge-fill" d="{line.path()}V{height}H0Z"/><g class="ridge-lines">{contours}</g></svg>')


# ---- Page heads: a far hill with something of the section on it, then the page itself as the near hill ----
FAR = Ridge([(0, 92), (.2, 66), (.42, 104), (.62, 82), (.82, 58), (1, 92)])
NEAR = Ridge([(0, 128), (.24, 112), (.5, 146), (.76, 118), (1, 140)])
SECTIONS = {
    "work": [(.80, .95, SIGN), (.755, .8, TREE), (.735, .6, TREE)],
    "hills": [(.80, .95, SIGN), (.755, .8, TREE), (.735, .6, TREE)],       # Work itself: the near hill is its first story's
    "ai": [],       # A project page: its own illustration stands here (_includes/project-hill.html)
    "path": [(.80, .8, WINDPUMP), (.765, .62, HOUSE), (.745, .7, TREE)],     # About: the near hill is the path's dark land
    "field": [(.80, .95, DOME), (.755, .8, TREE)],      # Things I'm building: the near hill is the gold field
    "about": [(.80, .8, WINDPUMP), (.765, .62, HOUSE), (.745, .7, TREE)],
    "personal": [(.80, .9, TENT), (.757, .8, TREE), (.738, .6, TREE)],
    "plain": [(.80, .8, TREE), (.825, .6, TREE)],
}


def horizon_svg(things, height=160, field=False, keep="xMid"):
    """keep="xMax" crops narrow screens from the left, so the high point stays in view under a project's illustration."""
    far = "".join(f'<path d="{FAR.path(20 + k * 17, 1 - k * .14)}"/>' for k in range(3))
    # On a land page the contour lines run on down the first layer, as on home
    near = ""
    if field:
        near = '<g class="ridge-lines">' + "".join(
            f'<path d="{NEAR.path(26 + k * k * 3.2 + k * 22, max(.15, 1 - k * .12))}"/>' for k in range(1, 7)) + "</g>"
    return (f'<svg class="horizon" viewBox="0 0 {W} {height}" preserveAspectRatio="{keep}YMax slice" aria-hidden="true">'
            f'<g class="land-things">{"".join(stand(FAR, x, s, shape) for x, s, shape in things)}</g>'
            f'<path class="horizon-far" d="{FAR.path()}V{height}H0Z"/><g class="ridge-lines">{far}</g>'
            f'<path class="horizon-near" d="{NEAR.path()}V{height + 6}H0Z"/>{near}</svg>')   # 6 more: no hairline under the head


# ---- Foot of every other page: three hills down to the ground ----
FOOT = [("foot-far", Ridge([(0, 70), (.2, 34), (.45, 74), (.7, 26), (1, 62)])),
        ("foot-mid", Ridge([(0, 86), (.25, 100), (.5, 66), (.78, 98), (1, 74)])),
        ("foot-near", Ridge([(0, 132), (.22, 112), (.48, 138), (.74, 110), (1, 134)]))]


def foothills_svg(height=170):
    hills = "".join(f'<path class="{c}" d="{line.path()}V{height + 6}H0Z"/>' for c, line in FOOT)   # 6 more: no hairline above the ground
    return (f'<svg class="foothills" viewBox="0 0 {W} {height}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'
            f'<g class="land-things">{stand(FOOT[0][1], .22, .8, TREE)}{stand(FOOT[0][1], .245, .6, TREE)}</g>{hills}</svg>')


# ---- Home's gold field: the four projects, each above its own words, on one hill across the page ----
# Poster, the share of the scene its column starts at, where the drawing starts in the poster, and its size.
# In the order of `building` in _data/home.yml (the style check compares).
SCENE_W, SCENE_H, FLOOR = 1216, 176, 100      # a poster's own ground is at y = 100
GOLD = [("poster-house-pins", 0, 38, 1.25), ("poster-door", .2566, 112, 1.2), ("poster-steps", .5132, 36, 1.08),
        ("poster-telescope", .7697, 24, 1.2)]
BACK = Ridge([(-.09, 126), (.06, 128), (.22, 110), (.46, 133), (.7, 130), (.94, 104), (1.09, 116)], SCENE_W)
FRONT = Ridge([(-.09, 160), (.1, 164), (.34, 154), (.62, 156), (.84, 163), (1.09, 156)], SCENE_W)


def subject(name):
    """A poster without its sky and land: only what stands on it."""
    art = open(os.path.join(ROOT, "_includes/card-art.html")).read()
    art = art[art.index(f'when "{name}"'):]
    art = art[art.index(">", art.index("<svg")) + 1:art.index("</svg>")]
    for land in (r"<defs>.*?</defs>", r'<circle class="m-sun"[^>]*/>', r'<path class="m-(?:far|near)"[^>]*/>',
                 r'<rect x="0" y="100" width="300"[^>]*/>', r'<path d="M150 100 Q200[^>]*/>'):
        art = re.sub(land, "", art, flags=re.S)
    return art.strip()


def gold_scene():
    lines = "".join(f'<path d="{BACK.path(d, 1 - d * .004)}"/>' for d in (12, 24, 36))
    things = "".join(
        f'<g transform="translate({start * SCENE_W - left * size:.1f} {FRONT.y(start + .09) + 3 - FLOOR * size:.1f}) scale({size})">{subject(name)}</g>'
        for name, start, left, size in GOLD)
    return (f'<svg class="gold-scene poster-motion" viewBox="0 0 {SCENE_W} {SCENE_H}" aria-hidden="true">'
            f'<circle class="scene-sun m-sun" cx="880" cy="72" r="46"/><g mask="url(#scene-fade)">'
            f'<path class="hill-far" d="{BACK.path()}V230H{BACK.p[0][0]:.0f}Z"/><g class="ridge-lines">{lines}</g>'
            f'<path class="hill-near" d="{FRONT.path()}V230H{FRONT.p[0][0]:.0f}Z"/></g>{things}</svg>')


NOTE = "{%- comment -%} Drawn by _tools/illustrations/landscape.py. Edit that and rerun it, not this file. {%- endcomment -%}\n"


def drawings():
    """Each include and its text. The style check compares these with what is in the repo."""
    ridges = "\n".join(f'{{%- when "{n}" -%}}\n{ridge_svg(n)}' for n in HOME)
    heads = "\n".join(("{%- else -%}" if n == "plain" else f'{{%- when "{n}" -%}}') + "\n" + horizon_svg(t, field=n in ("field", "path", "hills"), keep="xMax" if n == "ai" else "xMid")
                      for n, t in SECTIONS.items())
    return {name: NOTE + text + "\n" for name, text in {
        "ridge.html": "{%- case include.name -%}\n" + ridges + "\n{%- endcase -%}",
        "horizon.html": "{%- case include.sec -%}\n" + heads + "\n{%- endcase -%}",
        "foothills.html": foothills_svg(),
        "gold-scene.html": gold_scene(),
    }.items()}


if __name__ == "__main__":
    for name, text in drawings().items():
        with open(os.path.join(ROOT, "_includes", name), "w") as f:
            f.write(text)
        print(f"wrote _includes/{name} ({len(text) // 1024 + 1} KB)")
