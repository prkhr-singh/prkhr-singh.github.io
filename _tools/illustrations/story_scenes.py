#!/usr/bin/env python3
"""The picture at the top of a Work story page: a walk through the land, one landmark for each step.

Run from anywhere:  python3 _tools/illustrations/story_scenes.py
Writes _includes/story-scene.html. Edit this file and rerun, don't edit that one.

  {% include story-scene.html name="rivals" %}           the whole scene, behind the story's opening line
  {% include story-scene.html name="rivals" part="2" %}  one step's landmark on its own, for phones
  {% include story-scene.html name="rivals" part="card" %}  the end of the scene, with the story's own landmark, for the Work card

The scene is drawn 1104 units wide, the same as the page's content, so each landmark stands above its
step's column. The hills carry on past both edges to fill a wide screen. The sun holds the story's
result (its words are HTML, see _includes/story-head.html), and the gold path climbs to it.
Each story has one landmark of its own (MARK). It stands on the story's hill on home, on its card and on its page.
Colours are tokens from site.css, never values.
"""
import os

from landscape import CRANE, FRAME, GOOSE, LOAD, NOTE, RICKSHAW, ROOT, SWAP, TREE, UMBRELLA, WINDPUMP, Ridge

W = 1200                     # shares and x positions are out of 1200, and the content runs from 48 to 1152
LEFT, WIDTH, HEIGHT = 48, 1104, 462
STEPS = [56, 344, 632, 920]  # where each step's column starts, and the path has a stop
SUN = (1006, 178, 142)
CARD = (596, 24, 580, 432)   # the window a Work card shows (.story-pic in overrides.css places the sun's words by it)
INK, CUT, GOLD = "var(--land-6)", "var(--on-deep)", "var(--sun)"


def hill(points, before, after):
    """A ridge that carries on past the picture at gentle heights, for screens wider than the content."""
    return Ridge([(-1.6, before[0]), (-.75, before[1]), (-.3, before[2])] + points + [(1.3, after[0]), (1.75, after[1]), (2.6, after[2])], W)


# ---- Landmarks. The ground is y = 0 and up is negative. They fill with INK unless a part says otherwise ----
def ink(d, width=3, dash=""):
    extra = f' stroke-dasharray="{dash}" stroke-linecap="round"' if dash else ""
    return f'<path fill="none" stroke="{INK}" stroke-width="{width}"{extra} d="{d}"/>'


def gold(d):
    return f'<path fill="{GOLD}" d="{d}"/>'


HOUSE = '<path d="M-30-26 0-50 30-26V0H-30Z"/>' + gold("M-9-24H9V0H-9Z")
SMALL_HOUSE = '<path d="M-15 0V-17L0-31 15-17V0Z"/>' + gold("M-5-14H5V0H-5Z")
SHOP = ('<path fill-rule="evenodd" d="M-40 0V-46H40V0ZM-30-34V-12H-6V-34ZM8-34V0H28V-34Z"/><path d="M-46-46-38-66H38L46-46Z"/>'
        + gold("M-46-46H-27.6V-42A9.2 9.2 0 0 1-46-42ZM-9.2-46H9.2V-42A9.2 9.2 0 0 1-9.2-42ZM27.6-46H46V-42A9.2 9.2 0 0 1 27.6-42Z")
        + '<path d="M-27.6-46H-9.2V-42A9.2 9.2 0 0 1-27.6-42ZM9.2-46H27.6V-42A9.2 9.2 0 0 1 9.2-42Z"/>')
GATE = ('<path d="M-7 0V-60H7V0Z"/>' + gold("M-26-50H122V-38H-26Z")
        + '<path d="M14-50 24-50 14-38 4-38ZM44-50 54-50 44-38 34-38ZM74-50 84-50 74-38 64-38ZM104-50 114-50 104-38 94-38Z"/>'
        '<path d="M-38-54H-22V-34H-38ZM112 0V-36H118V0Z"/>' + f'<circle cx="0" cy="-44" r="5" fill="{GOLD}"/>')
SCOOTER = ('<g fill="none" stroke="' + INK + '" stroke-width="5"><circle cx="-34" cy="-11" r="9"/><circle cx="36" cy="-11" r="9"/></g>'
           '<path d="M-48-22C-46-34-34-38-20-36L-14-20H10L22-58H16V-64H30L29-58 40-24 33-22 25-44 17-12H-22C-24-22-38-26-48-22Z"/>'
           '<path d="M-34-42H0V-37H-34Z"/>' + gold("M-52-76H-20V-46H-52Z") + '<path d="M-52-63H-20V-59H-52Z"/>')
SCALES = ('<path d="M-3-4V-112H3V-4ZM-28 0-20-8H20L28 0Z"/><circle cx="0" cy="-114" r="6"/><path d="M-66-98 66-106 66-101-66-93Z"/>'
          + ink("M-64-96-86-52M-64-96-42-52M64-104 42-60M64-104 86-60", 2)
          + '<path d="M-90-52H-38A26 18 0 0 1-90-52ZM38-60H90A26 18 0 0 1 38-60Z"/>' + gold("M-76-54V-70H-52V-54ZM52-62V-84H76V-62Z"))
TOWER_101 = ('<path d="M-20 0V-28H20V0ZM-1.5-150V-128H1.5V-150ZM-5-128H5V-118H-5Z"/>'
             + "".join(f'<path d="M-11 {-28 - k * 12}H11L15 {-39 - k * 12}H-15Z"/>' for k in range(7)) + '<path d="M-9-112H9V-118H-9Z"/>')
BRIDGE = ('<path fill-rule="evenodd" d="M-124 0C-90-6-60-52 0-52S90-6 124 0V8H70C58-14 34-30 0-30S-58-14-70 8H-124Z"/>'
          '<path d="M-100-8V-34H-95V-10ZM-62-32V-58H-57V-34ZM-22-48V-74H-17V-49ZM17-49V-74H22V-48ZM57-34V-58H62V-32ZM95-10V-34H100V-8Z"/>'
          + ink("M-98-32C-70-44-40-72 0-72S70-44 98-32", 4))
TORII = ('<path d="M-40-84C-20-78 20-78 40-84V-75C20-70-20-70-40-75ZM-32-58H32V-51H-32ZM-24-74H-17L-19 0H-27ZM24-74H17L19 0H27Z'
         'M-3-72H3V-56H-3Z"/>')
SIGNPOST = '<path d="M-3.5 0V-124H3.5V0Z"/>' + "".join(
    f'<path{f" fill={chr(34)}{GOLD}{chr(34)}" if k == 0 else ""} transform="translate(0 {y})" d="{"M-6-9H42L52 0 42 9H-6Z" if k % 2 == 0 else "M6-9H-42L-52 0-42 9H6Z"}"/>'
    for k, y in enumerate([-108, -88, -68, -48, -28]))
FUJI = ('<path fill="var(--thing-1)" d="M560 420C650 372 690 288 714 270Q730 277 746 270C770 288 810 372 900 420Z"/>'
        f'<path fill="{CUT}" d="M714 270Q730 277 746 270C754 276 764 288 774 303L760 298 748 312 734 298 718 312 704 297 686 302C696 288 705 276 714 270Z"/>')

SILO = ('<path d="M-13 0V-58A13 13 0 0 1 13-58V0Z"/><path d="M17 0V-44A10 10 0 0 1 37-44V0Z"/>')
LIGHTHOUSE = ('<path fill-rule="evenodd" d="M-15 0-9-72H9L15 0ZM-11.5-42-10.5-54H10.5L11.5-42ZM-13.5-18-12.5-30H12.5L13.5-18Z"/>'
              '<path d="M-13-76H13V-71H-13ZM-9-92 0-102 9-92Z"/>' + gold("M-7-91H7V-77H-7Z"))
SEESAW = ('<path d="M-17 0 0-27 17 0Z"/><path d="M-104-31H104V-25H-104Z"/><circle cx="0" cy="-28" r="6"/>')
BELL = ('<path d="M-34 0V-104H-29V0ZM29 0V-104H34V0ZM-42-104H42V-98H-42ZM-2.5-98H2.5V-86H-2.5Z"/>'
        + gold("M-22-40C-16-46-16-54-16-66A16 18 0 0 1 16-66C16-54 16-46 22-40Z") + '<circle cx="0" cy="-36" r="5"/>')
ENGINE = ('<path fill-rule="evenodd" d="M-22-7V-46H-2V-28H10V-40H17V-28H21Q26-28 26-20V-7ZM-17-40V-29H-7V-40Z"/><path d="M-25-50H1V-45H-25ZM7-44H20V-39H7Z"/>'
          '<circle cx="-13" cy="-6" r="6"/><circle cx="3" cy="-6" r="6"/><circle cx="18" cy="-6" r="6"/>')
WAGON = '<path d="M-13-8V-28H13V-8Z"/><path d="M-18-12H18V-9H-18Z"/><circle cx="-7" cy="-5" r="5"/><circle cx="7" cy="-5" r="5"/>'

PYLON = ink("M-18 0-5-112H5L18 0M-14-34 10-60M14-34-10-60M-9-74 6-96M9-74-6-96M-30-84H30M-24-66H24")
BATTERY = '<path d="M-14 0V-58H14V0ZM-6-58V-65H6V-58Z"/>' + gold("M2-46-7-26H-1L-3-12 7-32H1Z")
METRO = ('<path d="M-112-74H112V-64H-112ZM-86-66H-74V0H-86ZM74-66H86V0H74Z"/>'
         '<path fill-rule="evenodd" d="M-92-78V-102Q-92-110-84-110H60Q78-110 86-90L90-78ZM52-104V-92H76Q70-104 60-104Z"/>'
         + gold("M-84-104H-66V-92H-84ZM-58-104H-40V-92H-58ZM-32-104H-14V-92H-32ZM-6-104H12V-92H-6ZM20-104H38V-92H20Z"))


def phone(screen):
    """A phone with a shopping bag on it."""
    return (f'<rect x="-15" y="-58" width="30" height="56" rx="5"/><rect x="-11" y="-52" width="22" height="42" rx="1.5" fill="{screen}"/>'
            f'<circle cx="0" cy="-6" r="1.8" fill="{CUT}"/><path d="M-6-37H6L4.5-24H-4.5ZM-3-37V-40A3 3 0 0 1 3-40V-37H1.4V-40A1.4 1.4 0 0 0-1.4-40V-37Z"/>')


def office(height, half):
    rows, cols = int((height - 14) // 18), int((2 * half - 8) // 14)
    windows = "".join(f"M{-half + 8 + k * 14} {-height + 10 + n * 18}h7v9h-7Z" for n in range(rows) for k in range(cols))
    return f'<path fill-rule="evenodd" d="M-{half} 0V-{height}H{half}V0Z{windows}"/>'


def gold_flag(height):
    return f'<path d="M-1.5 0V-{height}H1.5V0Z"/>' + gold(f"M1-{height} 30-{height - 10} 1-{height - 20}Z")


# ---- Scenes ------------------------------------------------------------------------------------
class Scene:
    def __init__(self, far, mid, near, back=""):
        self.far, self.mid, self.near, self.back = far, mid, near, back
        self.steps = [""] * 4

    def y(self, x):
        return self.near.y(x / W)

    def put(self, step, x, scale, shape, sink=4, mark=False):
        """`mark` tags the story's one landmark (MARK), which move.js carries from the Work card to the page."""
        tag = '<g class="mark"' if mark else "<g"
        self.steps[step - 1] += f'{tag} transform="translate({x} {self.y(x) + sink:.1f}) scale({scale})">{shape}</g>'

    def add(self, step, drawing):
        self.steps[step - 1] += drawing

    def path(self, start=STEPS[0], stops=STEPS):
        """The gold path along the ground, a stop at each step, then up over the hill to the sun."""
        points = [(x, self.y(x)) for x in range(start, 1149, 12)]
        x1, y1 = points[-1]
        top = self.mid.y(1040 / W)
        up = (f"M{x1} {y1 + 1:.1f}C1176 {y1 - 1:.0f} 1192 {y1 - 54:.0f} 1120 {y1 - 68:.0f}"
              f"C1060 {y1 - 81:.0f} 1040 {top + 34:.0f} 1040 {top + 2:.0f}")
        line = "M" + " ".join(f"{x} {y + 1:.1f}" for x, y in points)
        stops = "".join(f'<circle cx="{x}" cy="{self.y(x) + 1:.1f}" r="8"/>' for x in stops)
        return f'<path class="scene-path" d="{up}"/>', f'<g class="scene-path"><path d="{line}"/>{stops}</g>'

    def hills(self, between="", depth=HEIGHT + 8, lines=(4, 5)):
        def contours(ridge, n):
            return '<g class="ridge-lines">' + "".join(f'<path d="{ridge.path(26 * k, max(.2, 1 - k * .14))}"/>' for k in range(1, n + 1)) + "</g>"
        return (f'<path class="hill-far" d="{self.far.path()}V{depth}H-1920Z"/>{contours(self.far, lines[0])}{self.back}{between}'
                f'<path class="hill-mid" d="{self.mid.path()}V{depth}H-1920Z"/>{contours(self.mid, lines[1])}')

    def whole(self):
        x, y, r = SUN
        up, along = self.path()
        return (f'<svg class="scene" viewBox="{LEFT} 0 {WIDTH} {HEIGHT}" aria-hidden="true">'
                f'{self.hills(f"<circle class={chr(34)}scene-sun{chr(34)} cx={chr(34)}{x}{chr(34)} cy={chr(34)}{y}{chr(34)} r={chr(34)}{r}{chr(34)}/>")}'
                f'<g class="scene-way">{up}</g><g class="scene-things">{"".join(self.steps)}</g>'
                f'<path class="hill-near" d="{self.near.path()}V{HEIGHT + 8}H-1920Z"/><g class="scene-way">{along}</g></svg>')

    def card(self, k):
        """The last stretch of the scene, from the third stop to the sun, with landmark k moved into it."""
        x, y, r = SUN
        dx, dy = STEPS[2] - STEPS[k], self.y(STEPS[2] + 110) - self.y(STEPS[k] + 110)
        up, along = self.path(560, [STEPS[2]])
        left, top, width, height = CARD
        sun = f'<circle class="scene-sun" cx="{x}" cy="{y}" r="{r}"/>'
        return (f'<svg class="scene" viewBox="{left} {top} {width} {height}" aria-hidden="true">{self.hills(sun, lines=(2, 3))}'
                f'<g class="scene-way">{up}</g><g class="scene-things"><g transform="translate({dx} {dy:.1f})">{self.steps[k]}</g></g>'
                f'<path class="hill-near" d="{self.near.path()}V{HEIGHT + 8}H-1920Z"/><g class="scene-way">{along}</g></svg>')

    def part(self, k):
        """One landmark with its bit of hillside, for the phone layout."""
        x, ground = STEPS[k], self.y(STEPS[k] + 110)
        return (f'<svg class="scene-part" viewBox="{x - 20} {ground - 170:.0f} 264 186" preserveAspectRatio="xMidYMax meet" aria-hidden="true">'
                f'{self.hills(lines=(1, 2))}<g class="scene-things">{self.steps[k]}</g><path class="hill-near" d="{self.near.path()}V{HEIGHT + 60}H-1920Z"/></svg>')


def rivals():
    """A chain that sells in two apps, cover for a few homes, a gate held shut, and a rider for both apps."""
    s = Scene(hill([(0, 330), (.2, 352), (.42, 318), (.62, 338), (.84, 276), (1, 300)], (330, 356, 318), (330, 300, 340)),
              hill([(0, 378), (.2, 356), (.42, 376), (.64, 356), (.84, 296), (1, 318)], (372, 352, 384), (356, 330, 366)),
              hill([(0, 444), (.24, 450), (.5, 438), (.76, 446), (1, 434)], (440, 448, 438), (442, 436, 446)))
    s.put(1, 176, 1.05, SHOP)
    s.put(1, 86, 1, phone(CUT))
    s.put(1, 266, 1, phone(GOLD))
    s.add(1, ink(f"M104 {s.y(104) - 34:.0f}H126M226 {s.y(226) - 34:.0f}H248", 3, "2 7"))
    s.put(2, 448, 1.12, UMBRELLA, mark=True)
    s.put(2, 416, 1.05, SMALL_HOUSE)
    s.put(2, 482, 1.05, SMALL_HOUSE)
    s.put(3, 690, 1.12, GATE)
    s.put(4, 956, .92, phone(CUT))
    s.put(4, 994, .92, phone(GOLD))
    s.add(4, ink(f"M1016 {s.y(1016) - 30:.0f}H1036", 3, "2 7"))
    s.put(4, 1092, 1.02, SCOOTER, sink=1)
    return s


def membership():
    """The goose with the golden egg, a price on the scales, members' homes, then Taiwan and Japan joined by a bridge."""
    s = Scene(hill([(0, 346), (.22, 322), (.45, 340), (.68, 326), (.86, 292), (1, 316)], (340, 318, 352), (346, 322, 348)),
              hill([(0, 386), (.2, 366), (.42, 388), (.62, 370), (.84, 298), (1, 316)], (380, 356, 392), (354, 334, 368)),
              hill([(0, 444), (.24, 440), (.42, 444), (.58, 452), (.74, 442), (1, 434)], (438, 446, 442), (440, 446, 438)), FUJI)
    s.put(1, 168, 1.02, GOOSE + f'<circle cx="40" cy="-89" r="2.4" fill="{CUT}"/>'
          f'<path fill="none" stroke="{CUT}" stroke-width="3" stroke-linecap="round" d="M-34-42C-22-28-2-26 14-36"/>', mark=True)
    s.put(2, 450, .98, SCALES)
    s.put(3, 672, 1, HOUSE)
    s.put(3, 740, 1.14, HOUSE)
    s.put(3, 806, 1, HOUSE)
    s.put(4, 964, .62, TOWER_101)
    s.put(4, 1034, .5, BRIDGE, sink=3)
    s.put(4, 1108, .62, TORII)
    return s


def analytics():
    """A flag in the gap between two offices, bars cut to one line, a crane at work, and a choice of ways."""
    s = Scene(hill([(0, 340), (.2, 318), (.42, 330), (.62, 312), (.84, 280), (1, 300)], (336, 312, 344), (334, 308, 340)),
              hill([(0, 392), (.18, 374), (.4, 366), (.6, 366), (.84, 296), (1, 316)], (384, 360, 396), (352, 332, 366)),
              hill([(0, 442), (.2, 446), (.4, 440), (.6, 446), (.84, 430), (1, 436)], (438, 446, 440), (442, 436, 444)))
    s.put(1, 92, 1, office(104, 24))
    s.put(1, 252, 1, office(82, 30))
    s.put(1, 166, 1.05, gold_flag(66))
    level = 58
    for k, height in enumerate([34, 72, 50, 92, 60]):
        low, high = sorted((height, level))
        s.put(2, 372 + k * 34, 1, f'<path d="M-11 0V-{low}H11V0Z"/>' + ink(f"M-10-{low}V-{high}H10V-{low}", 2, "3 5"))
    top = s.y(440) + 4 - level
    s.add(2, gold(f"M352 {top - 3:.1f}H528V{top + 3:.1f}H352Z"))
    s.put(3, 684, 1.08, CRANE + LOAD.replace("<path", f'<path fill="{GOLD}"'), mark=True)
    s.put(3, 776, .95, FRAME)
    s.put(4, 980, .76, SIGNPOST)
    s.put(4, 1056, .9, TREE)
    return s


def regional():
    """Three kinds of town, a city and a farm in balance, seven carriages on one track, and a bell with six flags up."""
    s = Scene(hill([(0, 348), (.22, 324), (.45, 342), (.66, 316), (.86, 286), (1, 306)], (342, 320, 354), (338, 312, 344)),
              hill([(0, 390), (.2, 368), (.42, 384), (.62, 364), (.84, 298), (1, 318)], (382, 358, 394), (356, 334, 368)),
              hill([(0, 446), (.24, 440), (.46, 446), (.64, 442), (.82, 436), (1, 434)], (440, 448, 442), (440, 446, 438)))
    s.put(1, 92, 1, LIGHTHOUSE)
    s.put(1, 152, .82, WINDPUMP, mark=True)
    s.put(1, 184, .95, SILO)
    for x, scale in ((246, .95), (280, 1.1), (314, .95)):
        s.put(1, x, scale, SMALL_HOUSE)
    s.put(2, 460, 1, SEESAW + f'<g transform="translate(0 -31)"><g transform="translate(-86 0) scale(.66)">{office(104, 20)}</g>'
          f'<g transform="translate(-58 0) scale(.66)">{office(76, 20)}</g><g transform="translate(58 0) scale(.62)">{HOUSE}</g>'
          f'<g transform="translate(88 0) scale(.72)">{TREE}</g></g>')
    s.put(3, 826, 1, ENGINE, sink=1)
    for k in range(6):
        s.put(3, 784 - 33 * k, 1, WAGON + (gold("M-9-25H9V-12H-9Z") if k % 2 == 0 else ""), sink=1)
    s.put(4, 976, .92, BELL)
    for k in range(6):
        s.put(4, 1022 + 19 * k, .62, gold_flag([92, 104, 88, 100, 94, 106][k]))
    return s


def battery():
    """A battery that could serve a home or the grid, a rickshaw under the metro, a web of partners, and a swap station on the road."""
    s = Scene(hill([(0, 350), (.2, 326), (.42, 346), (.62, 318), (.84, 284), (1, 304)], (344, 322, 356), (336, 310, 344)),
              hill([(0, 388), (.2, 366), (.42, 380), (.62, 366), (.84, 298), (1, 318)], (380, 358, 392), (354, 332, 368)),
              hill([(0, 448), (.24, 440), (.5, 446), (.76, 436), (1, 430)], (442, 450, 444), (438, 444, 434)))
    s.put(1, 92, 1, HOUSE)
    s.put(1, 170, 1.3, BATTERY)
    s.put(1, 254, .95, PYLON)
    s.put(2, 458, 1, METRO)
    s.put(2, 458, .86, RICKSHAW, sink=0)
    nodes = [(0, 40), (34, 10), (72, 34), (66, -22), (112, -4), (150, 28), (152, -26), (192, 4)]
    links = [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (4, 6), (5, 7), (6, 7), (3, 6)]
    s.add(3, ink("".join(f"M{652 + nodes[a][0]} {378 + nodes[a][1]}L{652 + nodes[b][0]} {378 + nodes[b][1]}" for a, b in links)))
    s.add(3, "".join(f'<circle cx="{652 + x}" cy="{378 + y}" r="11" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>' for x, y in nodes))
    s.put(4, 964, 1.2, SWAP + gold("M3-68H16V-52H3ZM-16-46H-3V-30H-16Z"), sink=0)
    s.put(4, 1066, 1.18, RICKSHAW, sink=0, mark=True)
    return s


# By story slug (_data/work_featured.yml)
SCENES = {"regional-australia": regional, "rivals": rivals, "apac-membership": membership,
          "analytics-with-ai": analytics,
          "battery-swapping": battery}

# The step whose landmark stands for the whole story. landscape.py puts the same one on the story's hill on home.
MARK = {"regional-australia": 1, "rivals": 2, "analytics-with-ai": 3, "apac-membership": 1, "battery-swapping": 4}


def drawings():
    """The include and its text. The style check compares this with what is in the repo."""
    out = "{%- case include.name -%}\n"
    for slug, draw in SCENES.items():
        s = draw()
        out += f'{{%- when "{slug}" -%}}\n{{%- case include.part -%}}\n'
        out += "\n".join(f'{{%- when "{k + 1}" -%}}\n{s.part(k)}' for k in range(4))
        out += f'\n{{%- when "card" -%}}\n{s.card(MARK[slug] - 1)}'
        out += f"\n{{%- else -%}}\n{s.whole()}\n{{%- endcase -%}}\n"
    return {"story-scene.html": NOTE.replace("landscape.py", "story_scenes.py") + out + "{%- endcase -%}\n"}


if __name__ == "__main__":
    for name, text in drawings().items():
        with open(os.path.join(ROOT, "_includes", name), "w") as f:
            f.write(text)
        print(f"wrote _includes/{name} ({len(text) // 1024 + 1} KB)")
