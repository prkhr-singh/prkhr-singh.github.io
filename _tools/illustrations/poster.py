# Layered poster illustrations: the site's illustration style (chosen Dec 2026).
# Run `python3 -I poster.py` to write poster.json ({name: svg}), then paste each svg into
# _includes/card-art.html as a `when "poster-<name>"` entry. Rules are in AGENTS.md, "Illustrations".
import json, importlib.util
import os
spec=importlib.util.spec_from_file_location('gen',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shapes.py')); g=importlib.util.module_from_spec(spec)
import sys, io; _o=sys.stdout; sys.stdout=io.StringIO(); spec.loader.exec_module(g); sys.stdout=_o
g.MODE='sil'
T='var(--tint)'
def svg(b): return f'<svg viewBox="0 0 300 118" preserveAspectRatio="xMidYMid slice">{b}</svg>'
def sky(sun=(70,40,22), far='M0 80 Q50 50 100 70 T200 62 T300 72 V118 H0Z', near='M0 96 Q60 80 120 92 T240 88 T300 94 V118 H0Z'):
    o=''
    if sun: o+=f'<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="currentColor" fill-opacity=".14"/>'
    if far: o+=f'<path d="{far}" fill="currentColor" fill-opacity=".12"/>'
    if near: o+=f'<path d="{near}" fill="currentColor" fill-opacity=".22"/>'
    return o
def ground(y=100, op=.32): return f'<rect x="0" y="{y}" width="300" height="{118-y}" fill="currentColor" fill-opacity="{op}"/>'
def ink(d): return f'<path d="{d}" fill="currentColor"/>'
def cut(d): return f'<path d="{d}" fill="{T}"/>'
def rect(x,y,w,h,rx=0,op=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="currentColor" fill-opacity="{op}"/>'
def crect(x,y,w,h,rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{T}"/>'
def circ(x,y,r,op=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" fill-opacity="{op}"/>'
def ccirc(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{T}"/>'
def line(d,w=6,op=1,dash=None): return f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def birds(pts): return ''.join(line(f'M{x} {y} q4 -4 8 0 q4 -4 8 0',1.4,.6) for x,y in pts)
def tree(x,base,s=1,op=1):
    return f'<g transform="translate({x} {base}) scale({s})">'+rect(-3,-26,6,26,1,op)+circ(0,-36,16,op)+circ(-11,-28,11,op)+circ(11,-28,11,op)+'</g>'
def pine(x,base,s=1,op=1): return f'<g transform="translate({x} {base}) scale({s})"><path d="M0 -40 L12 -14 H6 L16 0 H-16 L-6 -14 H-12Z" fill="currentColor" fill-opacity="{op}"/></g>'
def person(x,base,s=1,pose='stand'):
    # pictogram figure from thick round strokes; base = feet y
    o=f'<g transform="translate({x} {base}) scale({s})">'
    if pose=='stand': o+=circ(0,-40,5)+line('M0 -33 V-14',6)+line('M0 -14 L-4 0 M0 -14 L4 0',5)+line('M0 -29 L-7 -18 M0 -29 L7 -18',4)
    if pose=='hike': o+=circ(2,-40,5)+line('M1 -33 L-1 -14',6)+line('M-1 -14 L-7 0 M-1 -14 L6 -2',5)+line('M1 -29 L9 -20 L12 -24',4)+line('M12 -24 L16 2',2)+rect(-9,-33,7,12,3)
    if pose=='run': o+=circ(6,-42,5)+line('M4 -35 L-2 -18',6)+line('M-2 -18 L8 -8 L4 2 M-2 -18 L-10 -6 L-18 -8',5)+line('M3 -31 L12 -24 L18 -30 M3 -31 L-6 -26 L-10 -18',4)
    if pose=='sit': o+=circ(0,-34,5)+line('M0 -27 L-2 -12 L10 -12 L10 0',6)+line('M0 -24 L10 -20',4)+rect(8,-24,10,7,1)
    return o+'</g>'
P={}
# ---------- About (reuse the mocked compositions) ----------
P.update({f'poster-{k}':v for k,v in g.scenes_sil().items()})
# ---------- Sukoon ----------
pin=lambda x,y,s=1: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-6 -8 -10 -12 -10 -18 A10 10 0 0 1 10 -18 C10 -12 6 -8 0 0Z" fill="currentColor"/>{ccirc(0,-18,4)}</g>'
house=lambda x,b,s=1: f'<g transform="translate({x} {b}) scale({s})">'+ink('M-34 -30 L0 -60 L34 -30 V0 H-34Z')+rect(16,-58,8,18)+crect(-8,-22,16,22,2)+crect(-26,-24,12,10,1)+crect(14,-24,12,10,1)+crect(-6,-44,12,10,6)+'</g>'
P['poster-house-pins']=svg(sky((250,34,20))+ground()+tree(70,100,.8,.6)+house(150,100)+pin(110,44,.75)+pin(190,38,.75)+pin(150,29,.75)+line('M110 44 Q150 14 190 38',1.4,.4,'2 4'))
P['poster-deck']=svg(sky((80,36,20))+ground()+line('M128 100 L150 30 L172 100 M150 30 V100',4,.8)+rect(104,24,92,58,3)+crect(112,32,40,5,2)+''.join(crect(118+i*16,74-h,10,h,1) for i,h in enumerate([14,22,18,32,40]))+birds([(228,30),(244,40)]))
# ---------- After AI ----------
col=lambda x,h: rect(x,100-h,7,h,1)+rect(x-2,100-h-4,11,4,1)
P['poster-telescope']=svg(sky((236,30,18),far='M0 84 Q60 66 120 78 T300 70 V118 H0Z',near=None)+'<path d="M150 100 Q200 60 300 64 V118 H150Z" fill="currentColor" fill-opacity=".32"/>'+ground(100,.3)+col(34,44)+col(52,30)+col(70,40)+rect(26,96,60,4,1,.8)+line('M222 66 L212 100 M222 66 L232 100 M222 66 L222 100',3)+f'<g transform="translate(222 64) rotate(-24)">{rect(-24,-6,44,12,3)}{rect(18,-8,8,16,2)}</g>'+line('M250 52 Q262 40 276 36',1.4,.45,'2 4'))
P['poster-next-jobs']=svg(sky((150,32,16))+ground()+ink('M20 100 V60 L40 72 V60 L60 72 V60 L80 72 V100Z')+rect(30,36,8,26)+rect(50,44,7,18)+circ(34,28,6,.25)+circ(40,18,8,.18)+circ(48,8,9,.12)+line('M92 84 H200',1.6,.45,'2 5')+''.join(rect(x,100-h,20,h,2) for x,h in [(206,48),(230,64),(254,40)])+''.join(crect(x+5,100-h+8+k*10,10,3,1) for x,h in [(206,48),(230,64),(254,40)] for k in range(int((h-14)/10))))
dome=lambda x,b: f'<g transform="translate({x} {b})">'+rect(-60,-30,120,30)+''.join(crect(-52+i*14,-26,6,22,1) for i in range(8))+rect(-66,-34,132,5,1)+rect(-24,-48,48,14)+ink('M-26 -48 A26 26 0 0 1 26 -48Z')+rect(-2,-82,4,10)+'</g>'
P['poster-republic']=svg(sky((240,30,18))+ground()+dome(150,100)+''.join(person(x,112,.42) for x in [70,84,98,202,216,230])+ground(108,.4))
# ---------- How I AI ----------
P['poster-steps']=svg(sky((240,30,16),far=None)+rect(40,84,80,16,0,.45)+rect(110,64,80,36,0,.7)+rect(180,42,90,58,0,1)+ground()+person(206,42,.8,'stand')+line('M240 42 V16',2.5)+ink('M240 16 L256 21 L240 26Z')+line('M80 84 Q120 50 150 64 T226 40',1.4,.4,'2 4'))
P['poster-sail']=svg(sky((90,40,26),far=None,near=None)+'<path d="M0 92 Q75 86 150 92 T300 92 V118 H0Z" fill="currentColor" fill-opacity=".22"/>'+ink('M150 20 L150 80 L196 80Z')+ink('M146 30 L146 80 L112 80Z')+ink('M100 84 H206 L194 98 H112Z')+''.join(line(f'M{x} {y} q8 -4 16 0 t16 0',1.6,.35) for x,y in [(30,104),(220,102),(120,110)])+birds([(230,30),(246,40)]))
hub=lambda x,b,h,s=1: rect(x-2,b-h,4,h)+ink(f'M{x-8} {b} L{x} {b-h+6} L{x+8} {b}Z')+circ(x,b-h,3.5)
P['poster-network']=svg(sky(None,far='M0 88 Q30 70 60 84 Q90 64 120 80 Q150 56 180 80 Q210 64 240 82 Q270 70 300 86 V118 H0Z',near=None)+ground(96,.3)+''.join(hub(x,b,h) for x,b,h in [(30,86,20),(90,84,22),(210,84,22),(270,88,20)])+hub(150,80,46)+''.join(line(f'M{x} {y} Q{(x+150)/2} {min(y,34)-14} 150 34',1.4,.45,'2 4') for x,y in [(30,66),(90,62),(210,62),(270,68)]))
P['poster-bridge']=svg(sky((60,36,18))+'<rect x="0" y="92" width="300" height="26" fill="currentColor" fill-opacity=".18"/>'+rect(0,70,118,6)+rect(182,70,118,6)+''.join(rect(x,76,8,30) for x in [30,90,210,270])+ink('M0 76 Q30 96 60 76 Q90 96 118 76 V82 H0Z')+ink('M182 76 Q210 96 240 76 Q270 96 300 76 V82 H182Z')+rect(214,18,5,52)+rect(150,16,100,5)+rect(246,21,8,10)+line('M162 21 V44',1.6)+rect(152,44,20,8,1)+''.join(line(f'M{x} 108 q8 -4 16 0 t16 0',1.6,.35) for x in [40,140,230]))
# ---------- More experiments ----------
car=lambda x,b: f'<g transform="translate({x} {b})">'+ink('M-40 -8 V-18 Q-38 -22 -30 -24 L-18 -36 H14 L28 -24 Q40 -22 42 -16 V-8Z')+cut('M-14 -32 H-2 V-24 H-24Z')+cut('M2 -32 H12 L22 -24 H2Z')+circ(-24,-6,7)+circ(26,-6,7)+ccirc(-24,-6,3)+ccirc(26,-6,3)+'</g>'
pylon=lambda x,b,s=1,op=1: f'<g transform="translate({x} {b}) scale({s})" fill="none" stroke="currentColor" stroke-opacity="{op}" stroke-width="2.4" stroke-linejoin="round"><path d="M-14 0 L-4 -70 H4 L14 0 M-9 -36 H9 M-6 -54 H6 M-22 -60 H22 M-18 -46 H18 M-12 -20 L10 -36 M12 -20 L-10 -36"/></g>'
P['poster-car']=svg(sky((240,30,16))+pylon(60,100,1,.5)+line('M82 40 Q150 52 230 44',1.2,.35)+ground()+car(170,100)+rect(232,66,14,34,2)+crect(235,70,8,8,1)+line('M239 82 Q232 92 214 92',2.5))
P['poster-room']=svg('<rect x="0" y="0" width="300" height="118" fill="currentColor" fill-opacity=".1"/>'+rect(40,18,92,64,2,.35)+f'<g><clipPath id="wv"><rect x="46" y="24" width="80" height="52"/></clipPath><g clip-path="url(#wv)">{crect(46,24,80,52)}{circ(104,40,10,.18)}<path d="M46 62 Q70 46 94 58 T126 54 V76 H46Z" fill="currentColor" fill-opacity=".25"/></g></g>'+rect(85,18,3,64,0,.35)+ground(100,.35)+ink('M150 100 V70 Q150 62 158 62 H236 Q244 62 244 70 V100 H236 V90 H158 V100Z')+rect(142,76,16,20,4)+rect(236,76,16,20,4)+line('M270 100 V40 L256 30',2.5)+ink('M246 24 H270 L262 36 H254Z')+f'<g transform="translate(36 100)">{rect(-8,-14,16,14,2)}{circ(0,-24,8)}{circ(-7,-30,6)}{circ(7,-30,6)}</g>')
mag=lambda x,y: f'<g transform="translate({x} {y})">'+f'<circle cx="0" cy="0" r="18" fill="{T}" stroke="currentColor" stroke-width="6"/>'+line('M13 13 L28 28',8)+'</g>'
P['poster-houses']=svg(sky((60,34,18))+ground()+house(80,100,.55)+house(150,100,.75)+house(220,100,.55)+mag(196,40))
P['poster-apartment']=svg(sky((230,30,18))+ground()+tree(60,100,1,.55)+rect(110,26,80,74,2)+''.join(crect(118+c*22,34+r*16,14,9,1) for r in range(4) for c in range(3))+''.join(rect(114+c*22,44+r*16,22,3,1) for r in range(3) for c in range(3))+crect(142,86,16,14,1)+tree(230,100,.9,.8)+birds([(84,26),(100,34)]))
P['poster-browser']=svg(sky((250,30,16))+ground()+rect(70,22,150,78,5)+crect(76,34,138,60,2)+circ(80,28,2.4,.5)+circ(88,28,2.4,.5)+circ(96,28,2.4,.5)+rect(84,42,60,8,2)+rect(84,56,120,3,1,.5)+rect(84,63,110,3,1,.5)+rect(84,74,36,14,2,.7)+rect(126,74,36,14,2,.7)+rect(168,74,36,14,2,.7)+rect(236,26,4,74)+rect(196,24,80,4)+line('M206 28 V48',1.6)+rect(198,48,16,6,1))
bubble=lambda x,y,w,op=1: f'<g transform="translate({x} {y})">'+rect(0,0,w,18,6,op)+ink('M8 18 L6 26 L16 18Z')+crect(6,6,w-16,2.4,1)+crect(6,11,w-26,2.4,1)+'</g>'
P['poster-self']=svg(sky((70,40,18),far=None)+ground()+ink('M110 100 V82 Q100 80 100 70 Q96 64 102 62 L100 54 Q98 26 128 24 Q156 24 156 52 Q156 70 144 78 V100Z')+bubble(168,22,70)+bubble(190,52,56,.7)+bubble(170,78,44,.45))
P['poster-rubric']=svg(sky((240,30,16))+ground()+rect(110,20,80,82,4)+rect(134,14,32,12,3)+''.join(crect(124,36+i*15,10,10,2)+crect(140,39+i*15,38,4,2) for i in range(4))+''.join(line(f'M126 {41+i*15} l3 3 l6 -7',2.4) for i in range(3))+tree(60,100,.8,.5))
# ---------- Personal ----------
P['poster-hike']=svg(sky((250,28,16),far='M0 90 L40 56 L70 76 L110 34 L150 70 L190 44 L230 74 L300 50 V118 H0Z',near=None)+'<path d="M0 100 L60 72 L100 88 L170 30 L230 84 L300 64 V118 H0Z" fill="currentColor" fill-opacity=".42"/>'+ink('M170 30 L160 46 L170 41 L180 47Z')+line('M170 30 V14',2)+ink('M170 14 L184 18 L170 22Z')+ground(104,.4)+line('M40 104 Q90 96 120 80 T160 50',1.6,.6,'2 4')+person(128,74,.6,'hike'))
P['poster-run']=svg(sky((210,70,30),far=None,near=None)+'<path d="M0 84 H300 V118 H0Z" fill="currentColor" fill-opacity=".18"/>'+'<path d="M50 118 L144 84 H156 L250 118Z" fill="currentColor" fill-opacity=".3"/>'+'<path d="M149 88 h2 v5 h-2Z M148 97 h4 v7 h-4Z M147 109 h6 v9 h-6Z" fill="currentColor" fill-opacity=".5"/>'+pine(40,84,.9,.45)+pine(62,84,.7,.35)+pine(252,84,.9,.45)+person(166,108,.85,'run'))
P['poster-read']=svg(sky((240,32,16))+ground()+tree(100,100,1.9,1)+rect(130,82,70,5,1)+rect(136,87,5,13)+rect(190,87,5,13)+person(150,82,.8,'sit')+rect(172,72,20,4,1,.7)+rect(174,68,16,4,1,.5)+f'<g transform="translate(240 92)">{line("M-8 0 a8 8 0 0 1 16 0",3)}{rect(-10,-2,5,8,2)}{rect(5,-2,5,8,2)}</g>')
P['poster-write']=svg('<rect x="0" y="0" width="300" height="118" fill="currentColor" fill-opacity=".08"/>'+rect(150,12,80,58,3,.35)+f'<g><clipPath id="ww"><rect x="156" y="18" width="68" height="46"/></clipPath><g clip-path="url(#ww)">{crect(156,18,68,46)}{circ(206,32,7,.3)}<path d="M156 56 Q180 44 200 52 T224 48 V64 H156Z" fill="currentColor" fill-opacity=".25"/></g></g>'+rect(40,82,220,6,1)+rect(52,88,6,30)+rect(242,88,6,30)+ink('M92 82 L100 62 H160 L168 82Z')+crect(108,48,44,22,1)+rect(104,62,52,4,1)+''.join(ccirc(106+i*8,74,2.2) for i in range(7))+line('M66 82 V52 L82 40',2.5)+ink('M74 34 H94 L88 44 H80Z')+rect(196,74,30,8,1,.6))
# ---------- Section "see all" cards (Dec 2026) ----------
# The whole story: a winding road with mile markers, ending at a house.
P['poster-road']=svg(sky((60,32,18))+ground()+line('M10 118 Q40 98 110 102 Q180 106 160 94 Q148 86 230 90',16,.4)+line('M10 118 Q40 98 110 102 Q180 106 160 94 Q148 86 230 90',1.6,.7,'4 6')+''.join(rect(x,y-12,3,12,1)+rect(x-4,y-16,11,5,1) for x,y in [(76,96),(176,90)])+house(252,100,.55)+tree(214,100,.6,.55)+birds([(120,30),(136,38)]))
# All projects: a briefcase.
P['poster-briefcase']=svg(sky((70,34,18))+ground()+rect(126,34,48,16,6)+crect(134,40,32,10,3)+rect(96,46,108,56,6)+crect(96,66,108,4,0)+rect(142,60,16,16,3)+crect(146,64,8,8,1)+tree(240,100,.8,.5)+birds([(212,28),(228,36)]))
# All experiments: a lab flask with bubbles.
P['poster-flask']=svg(sky((240,32,18))+ground()+ink('M136 20 H164 V26 H160 V52 L192 96 Q196 102 188 102 H112 Q104 102 108 96 L140 52 V26 H136Z')+cut('M124 82 H176 L186 96 H114Z')+ccirc(150,70,4)+ccirc(160,60,3)+circ(156,12,4,.4)+circ(146,4,3,.3)+circ(166,0,5,.25)+birds([(60,30),(76,38)]))
# Travel map: a globe on a stand.
P['poster-globe']=svg(sky((60,36,18))+ground()+f'<circle cx="150" cy="50" r="36" fill="currentColor"/>'+cut('M128 28 Q138 22 146 30 Q140 40 130 38 Q124 34 128 28Z')+cut('M156 44 Q170 38 178 48 Q176 62 164 66 Q154 60 156 44Z')+cut('M132 56 Q140 54 142 62 Q138 72 130 68Z')+line('M106 50 A44 44 0 0 0 194 50',4)+rect(147,94,6,8)+rect(128,100,44,6,2)+line('M150 86 V94',4)+birds([(224,28),(240,36)])+line('M196 22 Q220 10 246 18',1.4,.45,'2 4'))
# CV: a page with a portrait and lines of text, on a clipboard.
P['poster-cv']=svg(sky((240,30,16))+ground()+rect(118,12,64,90,4)+rect(136,8,28,10,3)+ccirc(136,34,9)+crect(150,28,22,4,2)+crect(150,37,16,4,2)+''.join(crect(128,54+i*9,44 if i%3 else 36,3.5,1.5) for i in range(5))+tree(66,100,.8,.5)+birds([(220,30),(236,38)]))
# Sukoon Jobs: a toolbox with a wrench and a hammer, every finding grouped by who fixes it.
P['poster-toolbox']=svg(sky((240,30,18))+ground()+tree(56,100,.8,.5)+line('M128 58 L118 26',6)+'<circle cx="117" cy="22" r="8" fill="currentColor"/>'+cut('M113 14 L121 14 L119 23 L115 23Z')+line('M170 58 L178 30',5)+rect(166,20,26,10,2)+rect(104,58,92,8,3)+rect(110,66,80,36,4)+crect(110,72,80,3,0)+rect(142,44,16,6,3)+line('M138 58 V48 Q138 44 142 44 M162 58 V48 Q162 44 158 44',4)+crect(144,78,12,10,2)+birds([(212,26),(228,34)]))
# Sukoon Plan: a wall calendar, a year of upkeep with the visit days marked.
P['poster-calendar']=svg(sky((70,32,18))+ground()+line('M150 6 L128 22 M150 6 L172 22',1.6,.6)+circ(150,6,2.4)+rect(106,20,88,80,4)+crect(112,36,76,58,2)+''.join(ccirc(122+i*14,20,3) for i in range(5))+''.join(rect(116+c*18,40+r*13,14,9,1,.4) for r in range(4) for c in range(4))+''.join(rect(116+c*18,40+r*13,14,9,1) for c,r in [(1,0),(3,1),(0,2),(2,3)])+tree(244,100,.85,.55)+birds([(220,26),(236,34)]))

# The Feed: a door standing open in a field, with a sign above it.
P['poster-door']=svg(sky((240,30,16))+ground()+line('M30 112 Q80 104 118 102',1.6,.6,'2 4')+rect(124,24,52,78,2)+cut('M130 30 H170 V102 H130Z')+ink('M130 30 L154 38 V98 L130 102Z')+ccirc(148,70,2.4)+rect(118,10,64,10,2)+tree(232,100,.85,.55)+birds([(60,26),(76,34)]))

# ---------- Motion (Dec 2026, STYLE_GUIDE.md "Motion") ----------
# Every poster carries class hooks so site.css can play it once when it scrolls into view (and again
# on hover), then rest on the still poster. The drawing is unchanged: motion only adds classes, wraps
# a few parts in <g> and gives the far hill its own copy of the contour pattern, whose lines drift
# (SMIL, started by site.js). Shared moves are found automatically: sun, hills, birds, smoke and
# bubbles, dotted paths, waves. Each poster's own move is listed in MOVES by element index
# (print them with: python3 -I poster.py --list <name>).
import re, sys
def _els(s):
    """Top-level elements of a poster svg (nested groups and clip paths stay whole)."""
    body = s[s.find('>')+1:-6]; out = []; depth = 0; start = 0
    for m in re.finditer(r'<(/?)(\w+)[^>]*?(/?)>', body):
        if m.group(1): depth -= 1
        elif not m.group(3): depth += 1
        if depth == 0: out.append(body[start:m.end()]); start = m.end()
    assert ''.join(out) == body
    return out
_lines=''.join(f'M-30 {y*6+4} Q10 {y*6-1} 50 {y*6+4} T130 {y*6+4} T210 {y*6+4} T290 {y*6+4} T370 {y*6+4} ' for y in range(21))
def _topo(pid, drift=24):
    # Same lines as _includes/art-defs.html; the pigment comes from --pig-far, set per section in site.css.
    return (f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="300" height="126">'
            f'<rect width="300" height="126" style="fill: var(--pig-far)"/>'
            f'<path d="{_lines}" transform="translate({-drift} 0)" fill="none" stroke-width=".9" style="stroke: var(--topo-line)">'
            f'<animateTransform attributeName="transform" type="translate" from="{-drift} 0" to="0 0" dur="3.6s" begin="indefinite" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></path></pattern>')
def _g(cls, inner, d=None): return f'<g class="{cls}"' + (f' style="--pm-d: {d:g}s"' if d is not None else '') + f'>{inner}</g>'
def _tag(e, cls, d=None):
    if ' transform=' in e.split('>')[0] or e.startswith('<g'): return _g(cls, e, d)
    return re.sub(r'^<(\w+)', lambda m: f'<{m.group(1)} class="{cls}"' + (f' style="--pm-d: {d:g}s"' if d is not None else ''), e)
def _op(e):
    m = re.match(r'<\w+[^>]*?fill-opacity="([\d.]+)"', e); return float(m.group(1)) if m else None
def stag(idx, cls, base=.7, step=.15): return [(i, i, cls, round(base + k*step, 2)) for k, i in enumerate(idx)]
def one(a, b, cls, d=None): return [(a, b, cls, d)]
# Per poster: (first, last, class, delay). Ranges are contiguous, so layer order never changes.
# Classes: m-pop (fades up into place), m-grow (rises from its base), m-drop (settles from above),
# m-lift (rises out from behind), m-drive (rolls in from the left), m-tilt / m-sway (rocks to rest),
# m-flag (flutters), m-climb (walks a few steps up), m-lower (a crane load lowers), m-drift (slides in).
MOVES = {
  'railway': one(12, 33, 'm-train'),
  'hike': one(5, 5, 'm-flag') + one(8, 8, 'm-climb'),
  'sail': one(2, 4, 'm-boat'),
  'campus': stag([10, 12, 14, 16, 18, 20], 'm-pop', .8, .12) + stag([11, 13, 15, 17, 19, 21], 'm-pop', 1.0, .12) + one(9, 9, 'm-pop', 1.8),
  'crossroads': one(9, 12, 'm-sway'),
  'melbourne': one(4, 4, 'm-fly') + stag([5], 'm-pop', 2.2) + stag(range(6, 13), 'm-grow', .5, .12),
  'house-pins': stag([6, 7, 8], 'm-drop', .8, .25),
  'deck': stag(range(7, 12), 'm-grow', .8, .15),
  'telescope': one(12, 12, 'm-tilt'),
  'next-jobs': stag(range(14, 24), 'm-pop', .9, .1),
  'republic': stag([5, 6, 7, 10, 9, 8], 'm-pop', .6, .15),
  'steps': one(6, 6, 'm-climb') + one(8, 8, 'm-flag'),
  'network': stag([4, 7, 16, 10, 13], 'm-pop', .8, .2),
  'bridge': one(15, 16, 'm-lower'),
  'car': one(6, 6, 'm-drive'),
  'room': one(8, 9, 'm-tilt'),
  'houses': stag([4, 5, 6], 'm-pop', .5, .2) + one(7, 7, 'm-drift'),
  'apartment': stag(range(6, 18), 'm-pop', .7, .08),
  'browser': stag([6, 7, 8], 'm-pop', .5, .1) + stag(range(9, 15), 'm-pop', 1.0, .15) + one(17, 18, 'm-lower'),
  'self': stag([4, 5, 6], 'm-pop', .7, .3),
  'rubric': stag([14, 15, 16], 'm-pop', 1.0, .35),
  'run': one(7, 7, 'm-climb'),
  'read': stag([9, 10], 'm-pop', 1.0, .3) + one(11, 11, 'm-pop', 1.6),
  'write': one(7, 7, 'm-pop', .5) + stag(range(9, 16), 'm-pop', 1.0, .14),
  'road': stag([6, 8], 'm-grow', .8, .3) + stag([7, 9], 'm-pop', 1.1, .3),
  'briefcase': one(4, 9, 'm-drop'),
  'flask': stag([6, 7], 'm-bubble', .6, .4),
  'globe': stag([5, 6, 7], 'm-drift', .4, .2),
  'cv': one(6, 6, 'm-pop', .6) + stag(range(7, 14), 'm-pop', .9, .14),
  'toolbox': one(5, 7, 'm-lift', .3) + one(8, 9, 'm-lift', .6),
  'calendar': stag([29, 30, 31, 32], 'm-pop', .9, .3),
  'door': one(7, 8, 'm-sway'),
}
def motion(name, s):
    e = _els(s); spans = {a: (b, c, d) for a, b, c, d in MOVES.get(name, [])}
    defs = ''; out = []; i = 0; far = False; waves = 0; puffs = 0
    while i < len(e):
        if i in spans:
            b, c, d = spans[i]; out.append(_g(c, ''.join(e[i:b+1]), d)); i = b + 1; continue
        x = e[i]; op = _op(x); i += 1
        if x.startswith('<circle') and op == .14: out.append(_tag(x, 'm-sun'))
        elif x.startswith('<path') and op in (.12, .1, .18) and not far and 'H0Z' in x:
            far = True; pid = f'pm-{name}-far'; defs += _topo(pid)
            out.append(re.sub(r'^<path', f'<path class="m-far" style="fill: url(#{pid})"', x))
        elif x.startswith('<path') and op == .22: out.append(_tag(x, 'm-near'))
        elif 'q4 -4 8 0 q4 -4 8 0' in x: out.append(_tag(x, 'm-bird'))
        elif 'q8 -4 16 0 t16 0' in x: out.append(_tag(x, 'm-wave', round(waves * .25, 2))); waves += 1
        elif 'stroke-dasharray' in x and 'stroke-width="1' in x: out.append(_tag(x, 'm-trail'))
        elif x.startswith('<circle') and op in (.4, .3, .25, .18, .12): out.append(_tag(x, 'm-puff', round(1.2 + puffs * .35, 2))); puffs += 1
        elif x.startswith('<g fill="currentColor"><circle'): out.append(_g('m-smoke', x))
        else: out.append(x)
    head = s[:s.find('>')] + f' class="poster-motion" data-motion="{name}">'
    return head + (f'<defs>{defs}</defs>' if defs else '') + ''.join(out) + '</svg>'
if '--list' in sys.argv:
    n = sys.argv[sys.argv.index('--list') + 1]
    for k, x in enumerate(_els(P[f'poster-{n}'])): print(k, x[:140])
    sys.exit()
P = {k: motion(k[len('poster-'):], v) for k, v in P.items()}
json.dump(P,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'poster.json'),'w'))
print(len(P), list(P))
