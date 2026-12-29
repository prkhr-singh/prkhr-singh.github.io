"""Paints the wallpaper of /short/ into assets/short/.

    pip install numpy opencv-python-headless numba skia-python pillow      skia also needs apt's libegl1 and libgl1
    python3 _tools/illustrations/short_views/make.py                       all 36 pictures, under a minute
    python3 _tools/illustrations/short_views/make.py ink-summer-day ...    only these

Each picture is one sheet of cut-out layers, so the page can move them apart and still load one file:
the land, the tree or windpump in front of it, then a row with the sun, the train and the windpump's wheel.
_includes/short.css knows where each one is on the sheet (LAND, FRONT, SUN, TRAIN and WHEEL below).
Beside it, -small is the same sheet at half size for phones, and -drift is what floats over the whole page.
The seasons and the light are in seasons.py. Which picture a visitor gets is decided in _includes/short-view.js.
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
import seasons
from ink import Mask, Sheet

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../assets/short")
ALL = [f"{scene}-{season}-{hour}" for scene, year in seasons.YEARS.items() for season in year for hour in ("day", "dusk", "night")]
# Where each layer goes on the sheet: x, y, width, height. The picture itself is 1280 by 1140.
SHEET = (1280, 2624)
LAND, FRONT, SUN, TRAIN, WHEEL = (0, 0, 1280, 1140), (0, 1152, 1280, 1140), (0, 2304, 220, 220), (232, 2304, 440, 170), (684, 2304, 320, 320)
TILE = 1400
# The middle of the sun and the train where they are painted. The sun hangs lower at dusk.
SUN_AT = dict(painting=(195, 195), ink=(448, 344), print=(448, 344))
LOW_SUN_AT = dict(painting=(195, 195), ink=(448, 666), print=(448, 560))
TRAIN_AT = dict(painting=(919, 577), ink=(377, 804), print=(282, 739))
BOX = dict(W=1600, H=1425)
INK = dict(BOX, box=(180, 60, 1590, 1120), blob=(1040, 700, 455, 455), tree=(1010, 1130, 830), sun=(560, 430, 92), tr=(700, 2.7, 330, 330), ground=(1075, .4),
           wattle=[(1450, 1390, 430, .10), (1520, 1400, 520, -.16), (1330, 1410, 330, -.25)])
PRINT = dict(BOX, hz=850, pump=(1130, 900), via=(150, 1190, 1000, 2.5, 560), tree=(1440, 300), sun=(560, 430, 92))


def shrink(a, k):
    im = Image.fromarray(a)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def layers(scene, season, hour):
    """The painted layers at the sheet's size: land, front, sun, train, wheel."""
    if scene == "painting":
        import orchard
        look = seasons.orchard(season, hour)
        x, y, w, h = 880, 325, 1320, 1175
        land, cars, front = orchard.scene(look)
        train = shrink(cars[y:y + h, x - 500:x + w], 1280 / w)
        sun = shrink(orchard.sun(look["sun"], look["bg"]), 1280 / w) if look["sun"] else None
        return shrink(land[y:y + h, x:x + w], 1280 / w), shrink(front[y:y + h, x:x + w], 1280 / w), sun, train, None
    if scene == "ink":
        import wash
        blue, sun, line, cars, front = (shrink(a, .8) for a in wash.wash(seasons.wash(season, hour), **INK))
        blue.alpha_composite(line)
        return blue, front, sun, cars, None
    import blockprint
    out, (x, y, r) = blockprint.prt(seasons.print_(season, hour), **PRINT)
    sun, land, cars, front, wheel = (shrink(a, .8) for a in out)
    r = 160
    return land, front, sun, cars, wheel.crop((round(x * .8) - r, round(y * .8) - r, round(x * .8) + r, round(y * .8) + r))


def drift(scene, season, hour):
    """A square of petals, leaves, snow, rain or stars on nothing. It repeats across the page, so nothing crosses its edge."""
    kind, colours = seasons.drift(scene, season, hour)
    r = np.random.default_rng(77)
    n = dict(stars=48, snow=54, rain=46).get(kind, 22)
    # one in each cell of a loose grid, so they never clump or leave a hole
    side = int(np.ceil(n ** .5))
    cells = r.permutation(side * side)[:n]
    x = 40 + (cells % side + r.uniform(.1, .9, n)) * (TILE - 80) / side
    y = 60 + (cells // side + r.uniform(.1, .9, n)) * (TILE - 120) / side
    if kind in ("petals", "rain") and scene == "painting":
        import orchard
        return orchard.flecks(TILE, x, y, colours, kind == "rain", r)
    sheet = Sheet(TILE, TILE)
    for i, colour in enumerate(colours):
        m = Mask(TILE, TILE)
        for j in range(i, n, len(colours)):
            if kind == "stars":
                m.dot(x[j], y[j], 1.6 + abs(r.normal(0, 1.7)))
            elif kind == "snow":
                m.dot(x[j], y[j], r.uniform(3, 9))
            else:
                s = r.uniform(5.5, 10)
                m.oval(x[j], y[j], s * 1.8, s * .8, r.uniform(-80, 80))
        sheet.ink(m.np(), colour)
    return sheet.rgba()


def one(name):
    scene, season, hour = name.split("-")
    land, front, sun, train, wheel = layers(scene, season, hour)
    sheet = Image.new("RGBA", SHEET)
    middle = (WHEEL[2] // 2, WHEEL[3] // 2)
    for im, (cx, cy), (x, y, w, h) in ((land, (640, 570), LAND), (front, (640, 570), FRONT), (sun, (LOW_SUN_AT if hour == "dusk" else SUN_AT)[scene], SUN),
                                       (train, TRAIN_AT[scene], TRAIN), (wheel, middle, WHEEL)):
        if im:
            sheet.paste(im.crop((cx - w // 2, cy - h // 2, cx - w // 2 + w, cy - h // 2 + h)), (x, y))
    sheet.save(f"{OUT}/{name}.webp", quality=58, alpha_quality=70, method=6)
    sheet.resize((SHEET[0] // 2, SHEET[1] // 2), Image.LANCZOS).save(f"{OUT}/{name}-small.webp", quality=62, alpha_quality=70, method=6)
    Image.fromarray(drift(scene, season, hour)).save(f"{OUT}/{name}-drift.webp", quality=70, alpha_quality=70, method=6)
    return name


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        for name in pool.map(one, sys.argv[1:] or ALL):
            print(name)
