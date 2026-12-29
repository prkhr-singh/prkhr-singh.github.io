"""Paints the pictures beside the words on /short/ into assets/short/.

    pip install numpy opencv-python-headless numba skia-python pillow
    python3 _tools/illustrations/short_views/make.py                       all 36, about two minutes
    python3 _tools/illustrations/short_views/make.py ink-summer-day ...    only these

Each picture is painted twice: tall, for beside the words, and wide, for above them on a phone.
The seasons and the light are in seasons.py. Which picture a visitor gets is decided in _includes/short-view.js.
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import seasons

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../assets/short")
TALL, WIDE = (1020, 1500), (1200, 744)
ALL = [f"{scene}-{season}-{hour}" for scene, year in seasons.YEARS.items() for season in year for hour in ("day", "dusk", "night")]
WL=dict(tall=dict(W=1200,H=1765,box=(70,60,1130,1260),tree=(760,1310,690),wattle=[(150,1715,660,.12),(210,1725,480,.4),(110,1715,440,-.05),(1070,1715,340,-.3)],sun=(330,430,88),tr=(585,2.5,60,300),ground=(1242,.5)),
        wide=dict(W=1600,H=992,box=(50,46,1550,700),tree=(1090,752,545),wattle=[(120,950,430,.16),(170,960,330,.42),(80,950,330,-.12),(1490,955,280,-.3)],sun=(520,240,64),tr=(610,2.5,60,290),ground=(688,.5)))
PL=dict(tall=dict(W=1200,H=1765,hz=1030,top=-260,clouds=[(230,990,760,300),(1060,990,560,190),(400,330,440,64)],pump=(800,790),via=(130,760,1040,2.4,690),tree=(200,270),sun=(330,590,74)),
        wide=dict(W=1600,H=992,hz=500,top=-260,clouds=[(290,480,700,240),(860,490,420,120),(1500,480,520,200),(560,130,320,48)],pump=(1120,470),via=(240,800,512,2.4,730),tree=(110,200),sun=(700,300,54)))


def one(name):
    scene, season, hour = name.split("-")
    for shape, size in (("tall", TALL), ("wide", WIDE)):
        if scene == "painting":
            import orchard
            art, _ = orchard.scene(seasons.orchard(season, hour), fade=False, tall=shape == "tall")
            art = art[24:, 1080:2084] if shape == "tall" else art[262:1500, 400:2397]
        elif scene == "ink":
            import wash
            art = wash.wash(seasons.wash(season, hour), **WL[shape]).over("#f3f8f8")
        else:
            import blockprint
            look = seasons.print_(season, hour)
            art = blockprint.prt(look, **PL[shape]).over(look["bg"])
        Image.fromarray(art).resize(size, Image.LANCZOS).save(f"{OUT}/{name}-{shape}.webp", quality=62, method=5)
    return name


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        for name in pool.map(one, sys.argv[1:] or ALL):
            print(name)
