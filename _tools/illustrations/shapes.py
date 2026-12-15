# Shapes shared by the illustration generators (subjects drawn once, rendered in several styles).
# The 2026-12-15 style trial (flat, line, poster, offset) also lives here; the site uses poster.py.
import json, math
S='var(--surface)'; T='var(--tint)'
MODE='flat'
def a(**kw): return ' '.join(f'{k.replace("_","-")}="{v}"' for k,v in kw.items())
def el(tag, kind, tone=1.0, **g):
    m=MODE
    if kind=='solid':
        st={'flat':a(fill='currentColor',fill_opacity=tone),'line':a(fill=S,stroke='currentColor',stroke_width=1.7,stroke_linejoin='round'),'sil':a(fill='currentColor'),'outline':a(fill='none',stroke='currentColor',stroke_width=1.6,stroke_linejoin='round')}[m]
    elif kind=='key':
        st={'flat':a(fill='currentColor',fill_opacity=tone),'line':f'style="fill:color-mix(in srgb,currentColor 22%,var(--surface))" '+a(stroke='currentColor',stroke_width=1.7,stroke_linejoin='round'),'sil':a(fill='currentColor'),'outline':a(fill='none',stroke='currentColor',stroke_width=1.6,stroke_linejoin='round')}[m]
    elif kind=='hole':
        st={'flat':a(fill=S),'line':a(fill='none',stroke='currentColor',stroke_width=1.1),'sil':a(fill=T),'outline':a(fill='none',stroke='currentColor',stroke_width=1.1)}[m]
    elif kind=='dot':
        st={'flat':a(fill='currentColor',fill_opacity=tone),'line':a(fill='currentColor'),'sil':a(fill='currentColor'),'outline':a(fill='currentColor')}[m]
    elif kind=='wash':
        if m=='sil': return ''
        st={'flat':a(fill='currentColor',fill_opacity=tone),'line':a(fill='none',stroke='currentColor',stroke_opacity=.4,stroke_width=1.4),'outline':a(fill='none',stroke='currentColor',stroke_opacity=.4,stroke_width=1.4)}[m]
    elif kind=='stroke':
        w=g.pop('w',1.5); dash=g.pop('dash',None)
        op={'flat':tone,'line':min(1,tone+.35),'sil':tone,'outline':min(1,tone+.35)}[m]
        st=a(fill='none',stroke='currentColor',stroke_opacity=op,stroke_width=w,stroke_linecap='round')+(f' stroke-dasharray="{dash}"' if dash else '')
    return f'<{tag} {a(**g)} {st}/>'
def R(x,y,w,h,kind,tone=1,rx=0): return el('rect',kind,tone,x=x,y=y,width=w,height=h,rx=rx)
def C(cx,cy,r,kind,tone=1): return el('circle',kind,tone,cx=cx,cy=cy,r=r)
def P(d,kind,tone=1,**g): return el('path',kind,tone,d=d,**g)
def L(x1,y1,x2,y2,tone=1,**g): return el('line','stroke',tone,x1=x1,y1=y1,x2=x2,y2=y2,**g)
def svg(body,par='xMidYMid meet'): return f'<svg viewBox="0 0 300 118" preserveAspectRatio="{par}">{body}</svg>'

# ---------- subjects (shared by flat / line / silhouette) ----------
def train(dx=0,dy=0):
    o=[]
    o.append(R(40+dx,62+dy,60,31,'solid',.5,4)); o.append(R(104+dx,62+dy,60,31,'solid',.7,4))
    o.append(P(f'M{168+dx} {58+dy} H{226+dx} Q{240+dx} {58+dy} {242+dx} {72+dy} L{244+dx} {93+dy} H{168+dx}Z','key',.95))
    o.append(R(204+dx,50+dy,8,9,'dot',.95,1.5))
    for x0,x1 in [(46,98),(110,162)]:
        x=x0
        while x+8<=x1: o.append(R(x+dx,68+dy,8,8,'hole',rx=1.5)); x+=13
    o.append(R(222+dx,64+dy,14,11,'hole',rx=2)); o.append(R(176+dx,66+dy,10,9,'hole',rx=1.5))
    for x in [52,88,116,152,180,196,216,232]: o.append(C(x+dx,95+dy,4.5,'dot'))
    return ''.join(o)
def campus(dx=0,dy=0):
    o=[R(70+dx,58+dy,160,42,'solid',.45,2),R(62+dx,54+dy,176,6,'solid',.7,2),R(132+dx,28+dy,36,72,'key',.85,2),P(f'M{128+dx} {30+dy} L{150+dx} {10+dy} L{172+dx} {30+dy}Z','key',.95)]
    o.append(C(150+dx,42+dy,7,'hole'))
    for x in [80,96,112,180,196,212]: o+= [R(x+dx,66+dy,8,12,'hole',rx=4),R(x+dx,84+dy,8,10,'hole',rx=1.5)]
    o.append(R(143+dx,76+dy,14,24,'hole',rx=7))
    return ''.join(o)
def cap(x,y):
    return f'<g transform="translate({x} {y}) rotate(-10)">'+P('M-22 0 L0 -10 L22 0 L0 10Z','key',1)+P('M-12 5 V13 Q0 19 12 13 V5 L0 10Z','solid',.75)+L(18,2,18,16,1)+C(18,17,2.2,'dot')+'</g>'
def signpost():
    return R(147,22,6,84,'solid',.8,2)+P('M156 26 H204 L214 34 L204 42 H156Z','key',1)+P('M144 48 H96 L86 56 L96 64 H144Z','solid',.7)+R(164,32,30,4,'hole',rx=2)+R(106,54,30,4,'hole',rx=2)
def rocket(x,y,rot=35,s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'+P('M0 -20 Q8 -10 7 8 H-7 Q-8 -10 0 -20Z','key',1)+P('M-7 2 L-13 12 L-7 9Z M7 2 L13 12 L7 9Z','solid',.7)+C(0,-5,3,'hole')+'</g>'
def temple(x=28,y=32,s=1):
    o=P(f'M{x} {y+12} L{x+24} {y} L{x+48} {y+12}Z','solid',.6)+R(x+2,y+14,44,4,'solid',.6,1)
    for i in range(4): o+=R(x+6+i*10,y+20,5,20,'solid',.6,1)
    return o+R(x,y+40,48,5,'solid',.6,1)
def skyline(base=100):
    return ''.join([R(200,base-26,14,26,'solid',.45),R(216,base-38,12,38,'solid',.6),R(230,base-70,10,70,'key',.9),R(233,base-78,4,9,'dot',.9),R(242,base-46,16,46,'solid',.55),R(260,base-32,12,32,'solid',.4),P(f'M274 {base} V{base-26} L282 {base-34} L290 {base-26} V{base}Z','solid',.3)])
def plane(x,y,rot):
    return f'<g transform="translate({x} {y}) rotate({rot})">'+P('M-12 -1.5 H6 L12 0 L6 1.5 H-12Z M-2 0 L-8 -9 H-4 L4 0 L-4 9 H-8Z M-11 0 L-14 -5 H-12 L-8 0 L-12 5 H-14Z','dot',1)+'</g>'
HEART='M110 30 c-3 -5 -11 -3 -9 3 c1 4 9 9 9 9 s8 -5 9 -9 c2 -6 -6 -8 -9 -3z'

def scenes_flat_or_line():
    hills='M0 90 Q35 70 75 82 T150 76 T225 72 T300 80'
    out={}
    sleep=''.join(R(x,103,7,3.5,'dot',.3,1) for x in range(2,300,13))
    out['railway']=svg(C(62,34,13,'wash',.16)+(P(hills+' V100 H0Z','wash',.09) if MODE=='flat' else P(hills,'wash'))
        +L(22,44,22,100,.35)+L(15,50,29,50,.35)+L(282,44,282,100,.35)+L(275,50,289,50,.35)+P('M22 50 Q152 66 282 50','stroke',.25)
        +L(0,100.5,300,100.5,1,w=2)+sleep+train()+C(208,48,5,'wash',.2)+C(198,37,7,'wash',.15)+C(184,27,9,'wash',.1))
    waves=''.join(P(f'M{x} {y} q8 -4 16 0 t16 0','stroke',.3) for x,y in [(30,108),(200,110),(110,112)])
    out['campus']=svg((R(0,100,300,18,'wash',.1) if MODE=='flat' else L(0,100.5,300,100.5,.5))+waves+campus()+cap(250,30))
    road='M150 118 C150 98 120 88 60 80 M150 118 C150 98 180 88 240 80'
    roads=(P(road,'stroke',.3,w=10)+P(road,'stroke',1,w=1.5,dash='4 6').replace('stroke="currentColor"',f'stroke="{S}"')) if MODE=='flat' else (P('M140 118 C140 100 112 90 60 84 M160 118 C160 100 188 90 240 84','stroke',.5)+P('M150 118 C150 98 120 88 60 80 M150 118 C150 98 180 88 240 80','stroke',.3,dash='3 5'))
    out['crossroads']=svg(roads+signpost()+rocket(248,52)+temple())
    out['melbourne']=svg(P('M36 70 Q120 -6 214 58','stroke',.45,w=2,dash='4 5')+C(36,70,6,'hole')+P(HEART,'solid',.55)+plane(206,50,32)+skyline()+L(20,100.5,296,100.5,.45,w=2))
    return out

def scenes_sil():
    # layered poster scenes: sky disc, far hills, near hills, subject silhouette, tint cut-outs
    def layers(sun=(70,40,22), far='M0 80 Q50 50 100 70 T200 62 T300 72 V118 H0Z', near='M0 96 Q60 80 120 92 T240 88 T300 94 V118 H0Z'):
        return f'<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="currentColor" fill-opacity=".14"/><path d="{far}" fill="currentColor" fill-opacity=".12"/><path d="{near}" fill="currentColor" fill-opacity=".22"/>'
    out={}
    bridge='<path d="M0 86 H300 V118 H0Z" fill="currentColor" fill-opacity=".3"/>'+''.join(f'<path d="M{x} 118 V100 a14 14 0 0 1 28 0 V118Z" fill="{T}"/>' for x in range(14,300,44))+'<rect x="0" y="84" width="300" height="5" fill="currentColor"/>'
    out['railway']=svg(layers(sun=(240,34,20))+bridge+train(dy=-9)+'<g fill="currentColor"><circle cx="208" cy="36" r="5" fill-opacity=".25"/><circle cx="196" cy="26" r="7" fill-opacity=".18"/><circle cx="180" cy="18" r="9" fill-opacity=".12"/></g>')
    lake='<rect x="0" y="100" width="300" height="18" fill="currentColor" fill-opacity=".1"/>'
    refl='<g transform="translate(0 200) scale(1 -1)" opacity=".16">'+campus()+'</g>'
    birds=''.join(f'<path d="M{x} {y} q4 -4 8 0 q4 -4 8 0" fill="none" stroke="currentColor" stroke-width="1.4" stroke-opacity=".6"/>' for x,y in [(220,24),(238,34),(206,36)])
    out['campus']=svg(layers(sun=(70,36,20),far='M0 74 Q60 40 120 64 T240 50 T300 66 V100 H0Z',near='M0 92 Q80 82 160 90 T300 88 V100 H0Z')+lake+'<svg x="0" y="0" width="300" height="118" viewBox="0 0 300 118"><clipPath id="lk"><rect x="0" y="100" width="300" height="18"/></clipPath><g clip-path="url(#lk)">'+refl+'</g></svg>'+campus()+birds)
    persp='<path d="M0 70 H300 V118 H0Z" fill="currentColor" fill-opacity=".14"/><path d="M128 118 L150 70 L172 118Z" fill="currentColor" fill-opacity=".0"/><path d="M118 118 C130 92 90 78 40 72 L60 70 C110 76 146 88 140 118Z" fill="currentColor" fill-opacity=".3"/><path d="M182 118 C170 92 210 78 260 72 L240 70 C190 76 154 88 160 118Z" fill="currentColor" fill-opacity=".3"/>'
    trail='<path d="M262 60 Q270 80 286 96" fill="none" stroke="currentColor" stroke-opacity=".3" stroke-width="5" stroke-linecap="round"/>'
    out['crossroads']=svg(layers(sun=(150,30,16),far='M0 70 Q60 52 120 64 T240 58 T300 66 V118 H0Z',near='M0 118 H300Z')+persp+trail+signpost()+rocket(256,48,30,.9)+temple(22,22,1))
    out['melbourne']=svg(layers(sun=(236,52,26),far='M0 100 H300 V118 H0Z',near='M0 118 H300Z')+'<path d="M20 86 Q110 0 200 40" fill="none" stroke="currentColor" stroke-opacity=".35" stroke-width="2" stroke-dasharray="1 5" stroke-linecap="round"/>'+plane(200,40,20)+P(HEART,'solid')+skyline()+'<path d="M0 100 H300 V118 H0Z" fill="currentColor" fill-opacity=".35"/>')
    return out

# ---------- isometric ----------
c30=math.cos(math.radians(30)); s30=0.5
class Iso:
    def __init__(s,ox,oy,k,region=(14,8,286,112)): s.ox,s.oy,s.k=ox,oy,k; s.items=[]; s.pts=[]; s.region=region
    def p(s,x,y,z):
        q=(s.ox+(x-y)*c30*s.k, s.oy+(x+y)*s30*s.k-z*s.k); s.pts.append(q); return q
    def poly(s,pts,fill,op): return '<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+f'Z" fill="{fill}" fill-opacity="{op}"/>'
    def box(s,x,y,z,w,d,h,tones=(.35,.62,.9),order=None,extra=''):
        p=s.p
        top=[p(x,y,z+h),p(x+w,y,z+h),p(x+w,y+d,z+h),p(x,y+d,z+h)]
        left=[p(x,y+d,z),p(x+w,y+d,z),p(x+w,y+d,z+h),p(x,y+d,z+h)]
        right=[p(x+w,y,z),p(x+w,y+d,z),p(x+w,y+d,z+h),p(x+w,y,z+h)]
        sv=s.poly(left,'currentColor',tones[1])+s.poly(right,'currentColor',tones[2])+s.poly(top,'currentColor',tones[0])+extra
        s.items.append(((order if order is not None else x+y+z*0.01), sv))
    def flat(s,pts,op,order=-99,fill='currentColor'):
        s.items.append((order, s.poly([s.p(*q) for q in pts],fill,op)))
    def win(s,x,y,z,w,h,face='left'):
        # window on the y+d face (face='left' given y is that plane) or x face
        p=s.p
        if face=='left': pts=[p(x,y,z),p(x+w,y,z),p(x+w,y,z+h),p(x,y,z+h)]
        else: pts=[p(x,y,z),p(x,y+w,z),p(x,y+w,z+h),p(x,y,z+h)]
        return s.poly(pts,S,.9)
    def inner(s):
        xs=[a for a,b in s.pts]; ys=[b for a,b in s.pts]
        x0,y0,x1,y1=s.region
        k=min((x1-x0)/(max(xs)-min(xs)),(y1-y0)/(max(ys)-min(ys)))
        tx=x0+((x1-x0)-(max(xs)-min(xs))*k)/2-min(xs)*k; ty=y0+((y1-y0)-(max(ys)-min(ys))*k)/2-min(ys)*k
        return f'<g transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})">'+''.join(v for _,v in sorted(s.items,key=lambda t:t[0]))+'</g>'
    def svg(s): return svg(s.inner())
def iso_scenes():
    out={}
    I=Iso(118,30,11)
    I.flat([(-1,-1,0),(14,-1,0),(14,3,0),(-1,3,0)],.1)
    for i in range(0,14): I.box(i,0.2,0,0.35,2.6,0.12,(.5,.5,.5),order=-50)
    for yy in (0.6,2.1): I.flat([(-1,yy,0.13),(14,yy,0.13),(14,yy+.12,0.13),(-1,yy+.12,0.13)],1,order=-40)
    xs=[(0.2,3.2),(3.5,3.2)]
    for k,(x0,w) in enumerate(xs):
        ex=''.join(I.win(x0+0.35+j*0.72,2.85,0.95,0.45,0.42) for j in range(4))
        I.box(x0,0.35,0.35,w,2.5,1.5,extra=ex,order=x0)
    ex=I.win(7.4,2.85,1.1,0.5,0.45)+I.win(9.3,2.85,1.1,0.55,0.45)
    I.box(7.0,0.35,0.35,3.4,2.5,1.65,tones=(.5,.78,1),extra=ex,order=7)
    I.box(9.1,1.1,2.0,0.45,0.45,0.6,tones=(.5,.78,1),order=9.5)
    out['railway']=I.svg()
    I=Iso(150,8,9)
    I.flat([(-3,-1,0),(9,-1,0),(9,9,0),(-3,9,0)],.1)
    I.flat([(-3,6.5,0.01),(9,6.5,0.01),(9,9,0.01),(-3,9,0.01)],.18,order=-98)
    ex=''.join(I.win(-1.6+j*1.0,5,0.6,0.5,1.0) for j in range(9))
    I.box(-2,1,0,9.5,4,2.2,extra=ex,order=0)
    ex=I.win(2.2,5.6,2.6,0.8,1.2)
    I.box(1.8,1.6,0,2.6,4,5.2,tones=(.45,.75,.95),extra=ex,order=5)
    tip=I.p(3.1,3.6,7.4); b=[I.p(1.8,5.6,5.2),I.p(4.4,5.6,5.2),I.p(4.4,1.6,5.2)]
    I.items.append((6,f'<path d="M{b[0][0]:.1f} {b[0][1]:.1f} L{b[1][0]:.1f} {b[1][1]:.1f} L{tip[0]:.1f} {tip[1]:.1f}Z" fill="currentColor" fill-opacity=".8"/><path d="M{b[1][0]:.1f} {b[1][1]:.1f} L{b[2][0]:.1f} {b[2][1]:.1f} L{tip[0]:.1f} {tip[1]:.1f}Z" fill="currentColor" fill-opacity="1"/>'))
    out['campus']=I.svg()
    I=Iso(150,14,10)
    I.flat([(-4,-4,0),(6,-4,0),(6,6,0),(-4,6,0)],.1)
    I.flat([(0.2,-4,0.01),(1.8,-4,0.01),(1.8,1.8,0.01),(0.2,1.8,0.01)],.3,order=-90)
    I.flat([(-4,0.2,0.01),(1.8,0.2,0.01),(1.8,1.8,0.01),(-4,1.8,0.01)],.3,order=-90)
    I.box(0.85,0.85,0,0.3,0.3,4.6,tones=(.6,.8,.95),order=2)
    I.flat([(1.15,1.0,3.6),(3.2,1.0,3.6),(3.7,1.0,4.0),(3.2,1.0,4.4),(1.15,1.0,4.4)],1,order=3)
    I.flat([(0.85,-0.2,2.6),(0.85,-2.3,2.6),(0.85,-2.8,3.0),(0.85,-2.3,3.4),(0.85,-0.2,3.4)],.7,order=1)
    for j in range(4): I.box(-3.4+j*0.8,-3.3,0,0.3,0.3,1.8,tones=(.4,.55,.7),order=-5)
    I.box(-3.6,-3.6,1.8,3.2,1.0,0.3,tones=(.45,.6,.75),order=-4)
    I.box(3.4,-3.4,0,0.9,0.9,0.25,tones=(.3,.45,.6),order=-6)
    I.box(3.65,-3.15,0.25,0.4,0.4,2.6,tones=(.7,.85,1),order=-5.5)
    out['crossroads']=I.svg()
    I=Iso(170,4,9,region=(150,6,292,112))
    I.flat([(-2,-2,0),(9,-2,0),(9,7,0),(-2,7,0)],.1)
    for (x,y,w,d,h,o) in [(0,0,1.6,1.6,3,0),(2,0,1.4,1.4,5,1),(0,2.2,1.6,1.4,2,2),(4,0.2,1.2,1.2,8.5,3),(2.2,2,1.6,1.6,4,3.5),(5.6,0.4,1.4,1.6,3.2,4),(4.2,2.4,1.8,1.4,2.4,5),(6.6,2.6,1.4,1.4,1.5,6)]:
        ex=''.join(I.win(x+0.2+j*0.45,y+d,0.4+k*0.7,0.25,0.35) for j in range(int(w/0.45)) for k in range(int(h/0.7)-1))
        I.box(x,y,0,w,d,h,extra=ex,order=o)
    body='<svg viewBox="0 0 300 118" preserveAspectRatio="xMidYMid meet">'+I.inner()
    body+='<path d="M20 96 Q70 14 150 26" fill="none" stroke="currentColor" stroke-opacity=".4" stroke-width="2" stroke-dasharray="4 5"/><circle cx="20" cy="96" r="5" fill="var(--surface)" stroke="currentColor" stroke-width="2"/>'
    body+=f'<g transform="translate(152 26) rotate(10)"><path d="M-12 -1.5 H6 L12 0 L6 1.5 H-12Z M-2 0 L-8 -9 H-4 L4 0 L-4 9 H-8Z M-11 0 L-14 -5 H-12 L-8 0 L-12 5 H-14Z" fill="currentColor"/></g>'
    body+='<path d="M66 40 c-3 -5 -11 -3 -9 3 c1 4 9 9 9 9 s8 -5 9 -9 c2 -6 -6 -8 -9 -3z" fill="currentColor" fill-opacity=".55"/></svg>'
    out['melbourne']=body
    return out

styles={}
for m,name in [('flat','flat'),('line','line')]:
    MODE=m; styles[name]=scenes_flat_or_line()
MODE='sil'; styles['poster']=scenes_sil()
MODE='flat'; fl=scenes_flat_or_line()
MODE='outline'; ol=scenes_flat_or_line()
MODE='flat'
def inner(x): return x.split('>',1)[1].rsplit('</svg>',1)[0]
styles['offset']={k: svg(f'<g transform="translate(4 3)" opacity=".38">{inner(fl[k])}</g>'+inner(ol[k])) for k in fl}
pass  # mock-up styles not written from here
print({k:list(v) for k,v in styles.items()})
