"""An orchard of our own: a mango tree in a mustard field, a small station, a train. Painted dab by dab.
The strokes thin out to the left, so the field breaks up into bare paper before it reaches the words."""
import sys, numpy as np, cv2, math
from brush import BANK, light, strokes
W,H=2400,1500; HZ=880
def hx(s): s=s.lstrip('#'); return np.array([int(s[i:i+2],16) for i in (0,2,4)],np.float32)
def ramp(stops,t):
    t=np.clip(np.asarray(t,np.float32),0,1); xs=[a for a,_ in stops]; cs=np.array([hx(c) for _,c in stops])
    return np.stack([np.interp(t,xs,cs[:,k]) for k in range(3)],-1).astype(np.float32)
def noise(sx,sy,seed,w=W,h=H):
    r=np.random.default_rng(seed); n=cv2.resize(r.normal(0,1,(int(h/sy)+4,int(w/sx)+4)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); return n
class Canvas:
    def __init__(s,bg):
        s.o=np.empty((H,W,3),np.float32); s.o[:]=hx(bg); s.h=np.full((H,W),.2,np.float32); s.T=np.ones((H,W),np.float32); s.m=np.full((H,W),255,np.uint8); s.r=np.random.default_rng(3); s.env=None
    def dabs(s,x,y,w,L,a,c,c2=None,rnd=0.,dry=1.1,curv=0.,jit=.06,hue=7,mask=None,sort=None):
        x=np.atleast_1d(np.asarray(x,np.float32)); n=len(x); r=s.r
        S=np.zeros((n,19),np.float32); B=lambda v: np.broadcast_to(np.asarray(v,np.float32),(n,)).copy()
        c=np.broadcast_to(np.asarray(c,np.float32),(n,3)); c=c*(1+r.normal(0,jit,(n,1)))+r.normal(0,hue,(n,3))
        d=c*(1+r.choice([-.16,.18],(n,1)))+r.normal(0,hue*1.4,(n,3)) if c2 is None else np.broadcast_to(np.asarray(c2,np.float32),(n,3))
        S[:,0]=x;S[:,1]=B(y);S[:,2]=B(w)*r.uniform(.8,1.2,n);S[:,3]=B(L)*r.uniform(.7,1.25,n);S[:,4]=B(a)+r.normal(0,.08,n)
        S[:,5]=B(curv)+r.normal(0,.0006,n);S[:,7]=.1;S[:,8:11]=np.clip(c,0,258);S[:,11:14]=np.clip(d,0,258);S[:,17]=r.integers(0,96,n);S[:,18]=dry
        if s.env is not None: S=S[r.random(n)<s.env(S[:,0],S[:,1])]
        strokes(s.o,s.h,s.T,S,BANK,float(rnd))
    def alpha(s):
        a=(s.T<.999).astype(np.float32); return cv2.GaussianBlur(a,(0,0),.8)

N1=noise(260,120,501); N2=noise(70,34,502)
def ENV(x,y):
    """How likely a stroke is to land: all of them on the right, none by the time the words begin."""
    xi,yi=x.astype(int).clip(0,W-1),y.astype(int).clip(0,H-1); n=N1[yi,xi]*70+N2[yi,xi]*34
    u=np.clip((y-HZ-90)/(H-HZ-90),0,1); left=np.where(y<HZ+20,1180,960+520*u**1.25)
    return np.clip((x+n-left)/np.where(y<HZ+20,300,470),0,1)**2.6
def scene(P,seed=3):
    """Three layers with nothing behind them: the land, the train, the tree."""
    C=Canvas(P['bg']); C.env=ENV; r=C.r=np.random.default_rng(seed); night=P['bg']!='#f3f8f8'
    TX,TY=1590,1130   # foot of the tree
    X=np.arange(W)
    def ridge(base,amp,sc,sd): 
        a=noise(sc,3000,sd)[0]*amp+noise(sc/3.2,3000,sd+1)[0]*amp*.28; return base+a
    # ---- hills, each a cooler blue the further it is
    for i,(b,amp,sc,sd) in enumerate(((HZ-150,46,430,41),(HZ-92,36,360,52),(HZ-40,22,300,63))):
        R=ridge(b,amp,sc,sd); a,b2=map(hx,P['hills'][i]); sl=np.gradient(cv2.GaussianBlur(R[None].astype(np.float32),(0,0),12)[0])
        for w,L,st in ((20,62,12),(11,38,9)):
            ys,xs=np.mgrid[HZ-300:HZ+30:st,-10:W+10:st]; x=(xs+r.uniform(-st,st,xs.shape)*.6).ravel();y=(ys+r.uniform(-st,st,ys.shape)*.6).ravel()
            xi=x.astype(int).clip(0,W-1); k=y>R[xi]+w*.5; x,y,xi=x[k],y[k],xi[k]; o=r.permutation(len(x)); x,y,xi=x[o],y[o],xi[o]
            t=np.clip((y-R[xi])/110,0,1)[:,None]; lit=np.clip(-sl[xi]*2.2+.35+r.normal(0,.2,len(x)),0,1)[:,None]
            c=(a*(1-lit)+b2*lit)*(1-.45*t)+(b2*.55+ramp(P['sky'],np.full(1,.95))*.45)*.45*t
            C.dabs(x,y,w,L,np.arctan(sl[xi])*(1-t[:,0])+r.normal(0,.12,len(x))+.25*np.sign(sl[xi]),c,jit=.035,hue=5)
    # ---- woods along the far edge of the field
    wood=[hx(c) for c in P['woods']]
    for cx in np.r_[np.arange(-20,W+40,46)]:
        cx=cx+r.normal(0,14); hgt=r.uniform(16,44)*(1.3 if (cx<420 or cx>2050) else .8); n=int(hgt*1.6)
        q=r.uniform(0,2*np.pi,n); rr=np.sqrt(r.random(n)); x=cx+rr*np.cos(q)*hgt*1.1; y=HZ+6-hgt*.6+rr*np.sin(q)*hgt*.62
        lit=np.clip(.5-(y-(HZ-hgt*.6))/hgt-(x-cx)/hgt*.4,0,1); c=np.array([wood[min(3,int(v*3.6+r.uniform(-.5,.5)) if v*3.6+.0>0 else 0)] if v>0 else wood[2] for v in lit])
        C.dabs(x,y,9,19,r.uniform(-.6,.6,n)+1.2,c)
    if P['mist']:
        n=900; x=r.uniform(-20,W+20,n); y=HZ-26+r.normal(0,30,n); y=np.minimum(y,HZ+20); C.dabs(x,y,12,90,r.normal(0,.05,n),ramp(P['sky'],np.full(1,.93))*.75+hx(P['cloud'])*.25,dry=2.6,jit=.03,hue=4)
    # ---- the field, in three depths: strokes get bigger as they come nearer
    far=np.array([hx(c) for c in P['far']]); fld=np.array([hx(c) for c in P['field']]); grn=np.array([hx(c) for c in P['green']])
    band=noise(900,60,71)+.6*noise(300,34,72)
    y=HZ+2
    while y<H+50:
        t=(y-HZ)/(H-HZ); w=8+30*t**1.1; L=30+70*t; st=max(5,w*.42); n=int((W+80)/(st*1.55))
        x=np.linspace(-40,W+40,n)+r.normal(0,st,n); yy=y+r.normal(0,st*.8,n)
        b=band[yy.astype(int).clip(0,H-1),x.astype(int).clip(0,W-1)]; g=(b+r.normal(0,.55,n))<(-.45 if t<.3 else -.15)
        c=np.where(g[:,None],grn[r.integers(0,4,n)],(far if t<.16 else fld)[r.integers(0,4,n)])
        ang=np.where(r.random(n)<np.clip(t*1.4-.1,0,.75),r.normal(-1.45,.3,n),r.normal(0,.14,n)+.05*np.sin(x/300))
        C.dabs(x,yy,w*.8,L*(.75 if t>.2 else 1),ang,c,jit=.05,hue=6); y+=st*.62
    if P['water']:
        for px,py,a,b in ((300,1090,330,20),(900,1210,300,24),(1310,1330,240,26),(2080,1230,330,24),(560,1400,420,32),(1900,1420,330,30)):
            n=int(a*b/46); q=r.uniform(0,6.3,n); rr=np.sqrt(r.random(n)); C.dabs(px+rr*np.cos(q)*a,py+rr*np.sin(q)*b,11,70,r.normal(0,.04,n),ramp(P['sky'],r.uniform(.45,.95,n)),jit=.05)
    # ---- tree shadow on the field
    n=520; q=r.uniform(0,2*np.pi,n); rr=np.sqrt(r.random(n)); x=TX+90+rr*np.cos(q)*400; y=TY+22+rr*np.sin(q)*48
    C.dabs(x,y,15,56,r.normal(0,.12,n),np.array([hx(P['shade']),hx(P['shade'])*.78,hx(P['green'][0])])[r.integers(0,3,n)])
    # ---- the railway: a low bank, the line, a little train on its way
    by=HZ+112; bx=np.arange(-20,W+20,20); C.dabs(bx,by+9+r.normal(0,2,len(bx)),14,46,0.02,hx(P['bank'])); C.dabs(bx,by+18+r.normal(0,2,len(bx)),9,40,0.02,hx(P['green'][1]))
    C.dabs(bx,np.full(len(bx),by+2.),4,34,0,hx(P['line']),jit=.02,hue=3)
    def rect(x0,y0,x1,y1,c,w=9,vert=False):
        c=hx(c) if isinstance(c,str) else c
        if vert: xs=np.arange(x0+w*.4,x1,w*.62); C.dabs(xs,np.full(len(xs),(y0+y1)/2),w,(y1-y0)*1.05,np.pi/2,c,jit=.03,hue=4,dry=.4)
        else: ys=np.arange(y0+w*.4,y1,w*.62); C.dabs(np.full(len(ys),(x0+x1)/2),ys,w,(x1-x0)*1.02,0,c,jit=.03,hue=4,dry=.4)
    def train(x):
        for i in range(4):
            a=x+i*78; rect(a,by-36,a+70,by-6,P['coach'][i%3]); rect(a-1,by-41,a+71,by-34,P['wall'],6)
            for k in range(4): rect(a+8+k*15,by-29,a+17+k*15,by-19,P['win'] if night else '#f7e6b0',6)
            C.dabs([a+14,a+56],[by-4]*2,11,11,0,hx(P['line']),dry=.1,rnd=1)
        a=x+4*78; rect(a,by-52,a+30,by-6,P['train']); rect(a-3,by-57,a+34,by-50,P['line'],6); rect(a+8,by-44,a+22,by-32,P['win'] if night else '#f7e6b0',7)
        rect(a+28,by-34,a+88,by-8,P['train'],8); rect(a+70,by-54,a+80,by-32,P['line'],8,True); rect(a+48,by-41,a+58,by-33,'#e2b23a',7,True)
        C.dabs([a+12,a+40,a+60,a+80],[by-4]*4,14,14,0,hx(P['line']),dry=.1,rnd=1)
        sx=a+75
        for i in range(26):
            t=i/25; C.dabs(np.full(4,sx-t*330)+r.normal(0,5+15*t,4),np.full(4,by-62-52*t**.6-8*math.sin(t*9))+r.normal(0,4+9*t,4),12+15*t,18+22*t,r.normal(.1,.4,4),hx(P['smoke'])*(1-.16*t),jit=.03,hue=4,dry=.3,rnd=1)
    def cut():
        a=C.alpha(); im=np.dstack([light(C.o,C.h),a*255]).clip(0,255).astype(np.uint8); C.T[:]=1; C.h[:]=.2; return im
    keep=C.o.copy()
    # ---- the station and two houses
    def house(x,y,w,h,s=1.,win=3):
        rect(x,y-h,x+w,y,P['wall'],10*s,True); rect(x+w*.74,y-h,x+w,y,P['wallsh'],9*s,True)
        n=int(h*.62/(5*s)); 
        for i in range(n):
            t=i/max(1,n-1); hw=(w*.30+(w*.60-w*.30)*t); C.dabs([x+w/2],[y-h-h*.55*(1-t)],9*s,hw*2,0,hx(P['roof'] if t<.82 else P['roof2']),jit=.05,dry=.2)
        for k in range(win): rect(x+w*(.12+.2*k),y-h*.68,x+w*(.12+.2*k)+9*s,y-h*.32,P['win'],8*s,True)
    house(1800,HZ+58,128,42,1.); house(1950,HZ+34,64,34,.8,2); house(1730,HZ+30,52,30,.75,2)
    house(2110,HZ+44,84,40,.9,3); house(2220,HZ+30,54,30,.75,2)
    back=cut(); under=C.o.copy(); C.env=None; C.o[:]=keep; train(1128); cars=cut(); C.o[:]=under
    # ---- the mango tree
    tk=[hx(c) for c in P['trunk']]
    def limb(x0,y0,x1,y1,w0,w1,bend=0):
        d=math.hypot(x1-x0,y1-y0); n=max(8,int(d/3)); t=np.linspace(0,1,n); nx,ny=-(y1-y0)/d,(x1-x0)/d; b=np.sin(t*np.pi)*bend
        x=x0+(x1-x0)*t+nx*b; y=y0+(y1-y0)*t+ny*b; a=np.arctan2(np.gradient(y),np.gradient(x)); w=w0+(w1-w0)*t
        side=1 if nx>0 else -1
        C.dabs(x,y,w,np.maximum(30,w),a,tk[0],jit=.03,hue=3,dry=.2)
        k=max(24,int(d*w0/70)); ti=r.integers(0,n,k); off=r.uniform(-.5,.5,k); lit=off*side
        c=np.where(lit[:,None]<-.22,tk[2],np.where(lit[:,None]<.06,tk[1],np.where(lit[:,None]<.3,tk[0],tk[3])))
        C.dabs(x[ti]+nx*w[ti]*off,y[ti]+ny*w[ti]*off,np.maximum(4,w[ti]*.13),np.clip(w[ti]*1.1,26,70),a[ti]+r.normal(0,.06,k),c,jit=.1,hue=6)
    limb(TX,TY+20,TX+6,TY-150,104,66,8); limb(TX-74,TY+30,TX-14,TY-46,40,36,-12); limb(TX+84,TY+30,TX+18,TY-46,42,36,12); limb(TX-20,TY+36,TX-6,TY-30,30,40,0)
    limb(TX-6,TY-120,TX-215,TY-330,50,20,-34); limb(TX+10,TY-126,TX+205,TY-340,48,18,30); limb(TX+2,TY-130,TX-34,TY-430,46,16,14); limb(TX-110,TY-255,TX-360,TY-290,26,10,-18); limb(TX+110,TY-262,TX+360,TY-296,26,10,18); limb(TX+40,TY-190,TX+90,TY-420,26,10,8)
    lobes=[(-20,-590,132,84),(-165,-540,128,80),(135,-556,124,82),(262,-470,116,74),(-300,-462,122,74),(-60,-468,140,84),(108,-446,132,80),(-420,-360,104,62),(404,-372,106,62),(-215,-372,132,74),(236,-356,134,74),(18,-352,120,66),(-352,-268,96,46),(352,-262,98,48),(-96,-292,88,44),(150,-272,92,42),(-486,-296,60,38),(476,-300,62,40)]
    G=[]
    for i,(lx,ly,a,b) in enumerate(lobes):
        n=int(a*b/15); q=r.uniform(0,2*np.pi,n); rr=r.random(n)**.55*1.06; dx,dy=rr*np.cos(q),rr*np.sin(q)
        lit=.43-.46*dy-.27*dx+r.normal(0,.13,n)+(-ly-430)/1000
        G.append(np.stack([TX+lx+dx*a,TY+ly+dy*b,lit,np.full(n,i),dx,dy],1))
    G=np.concatenate(G); 
    # dark underpainting, then the leaves, lobe by lobe from the back
    k=r.random(len(G))<.42; g=G[k]; C.dabs(g[:,0],g[:,1]+8,17,36,r.normal(1.3,.5,len(g)),ramp(P['leaf'],np.clip(g[:,2]*.35,0,1)))
    order=[0,2,1,16,17,3,4,7,8,6,5,12,13,11,9,10,14,15]
    for i in order:
        g=G[G[:,3]==i]; g=g[np.argsort(g[:,2]+r.normal(0,.12,len(g)))]
        a=np.pi/2+g[:,4]*-.75+r.normal(0,.3,len(g)); C.dabs(g[:,0],g[:,1],10,33,a,ramp(P['leaf'],g[:,2]),jit=.07,hue=7)
        g=g[r.random(len(g))<.4]; C.dabs(g[:,0]+r.normal(0,4,len(g)),g[:,1]+r.normal(0,4,len(g)),7,24,np.pi/2-g[:,4]*.8+r.normal(0,.35,len(g)),ramp(P['leaf'],g[:,2]+.13),jit=.06)
        lx,ly,la,lb=lobes[i]
        if P['bloom']:   # sprays of blossom stand up all over the crown
            for _ in range(int(la*lb/560)):
                q=r.uniform(0,2*np.pi); rr=math.sqrt(r.random())*.95; fx,fy=TX+lx+rr*math.cos(q)*la,TY+ly+rr*math.sin(q)*lb; m=9
                C.dabs(fx+r.normal(0,5,m),fy-np.linspace(0,30,m),r.uniform(6,10,m),12,-1.4+r.normal(0,.5,m),np.array([hx(c) for c in P['bloom']])[r.integers(0,4,m)],dry=.2,rnd=1)
        # fruit hangs in twos and threes
        for _ in range(int(la*lb/1150*P['fruitn'])):
            q=r.uniform(0,2*np.pi); rr=math.sqrt(r.random())*.9; fx,fy=TX+lx+rr*math.cos(q)*la,TY+ly+rr*math.sin(q)*lb
            for j in range(r.integers(1,4)):
                x,y=fx+j*17+r.normal(0,4),fy+r.normal(0,8); s=r.uniform(19,25)
                C.dabs([x+2,x+2],[y+4,y+6],s,s*1.25,1.25,ramp(P['fruit'],np.zeros(2)),jit=.03,dry=.1,rnd=1); C.dabs([x-1],[y-1],s*.9,s*1.05,1.25,ramp(P['fruit'],np.full(1,.5)),jit=.04,dry=.1,rnd=1); C.dabs([x-4],[y-5],s*.42,s*.55,1.1,ramp(P['fruit'],np.ones(1)),jit=.02,dry=.1,rnd=1)
    # grass over the foot of the trunk
    n=150; x=TX+r.normal(0,95,n); y=TY+24+r.uniform(-6,22,n); C.dabs(x,y,9,38,-1.5+r.normal(0,.3,n),np.concatenate([grn,fld[:2]])[r.integers(0,6,n)])
    # fallen fruit
    if P['fruitn']:
      x=TX+r.normal(0,190,16); y=TY+36+r.uniform(-4,44,16); C.dabs(x,y,20,23,.2,ramp(P['fruit'],np.full(16,.45)),dry=.1,rnd=1); C.dabs(x-3,y-4,7,9,.2,ramp(P['fruit'],np.ones(16)),dry=.1,rnd=1)
    C.env=ENV
    # ---- flowers: flecks far away, whole heads up close
    fl=np.array([hx(c) for c in P['fleck']]); cl2=noise(420,80,91)
    for lo,hi,m in ((HZ+90,HZ+200,900),(HZ+190,HZ+360,900),(HZ+330,H,620)):
        m=max(1,int(m*P['fleckn']))
        x=r.uniform(0,W,m); y=r.uniform(lo,hi,m); k=cl2[y.astype(int).clip(0,H-1),x.astype(int)]+r.normal(0,.5,m)>.1; k&=~((abs(x-TX)<60)&(y<TY+20)); x,y=x[k],y[k]; t=(y-HZ)/(H-HZ); s=5+17*t**1.15
        pick=(np.floor((x/310+r.normal(0,.45,len(x))))%7).astype(int); c=fl[pick]
        C.dabs(x,y,s,s*1.35,r.uniform(0,3,len(x)),c,jit=.03,hue=5,dry=.3,rnd=1)
        big=t>.45
        for q in (0,2.1,4.2): C.dabs(x[big]+s[big]*.55*np.cos(q),y[big]+s[big]*.5*np.sin(q),s[big]*.85,s[big]*1.25,q,c[big],jit=.05,hue=6,dry=.2,rnd=1)
        C.dabs(x[big],y[big],s[big]*.5,s[big]*.55,0,hx('#c98a12') if not night else hx('#d9a53a'),dry=.1,rnd=1)
    n=420; x=r.uniform(-20,W+20,n); y=r.uniform(H-190,H+30,n); C.dabs(x,y,9,74,-1.5+r.normal(0,.25,n),np.concatenate([grn,fld])[r.integers(0,8,n)],curv=.002)
    x=r.uniform(-20,W+20,300); y=r.uniform(H-240,H+10,300); C.dabs(x,y,17,22,r.uniform(0,3,300),fld[r.integers(0,3,300)],dry=.3,rnd=1)
    front=cut()
    return back,cars,front

def sun(colour,bg):
    """The sun or the moon, in rings of short strokes, on a square of its own."""
    C=Canvas(bg); C.r=np.random.default_rng(5); c=hx(colour)
    for R in np.arange(66,0,-8):
        q=np.linspace(0,2*np.pi,max(6,int(R*.8)),endpoint=False)
        C.dabs(200+R*np.cos(q),200+R*np.sin(q),14,34,q+np.pi/2,c,c2=np.clip(c*1.03+np.array([0,14,34]),0,255),jit=.02,hue=3)
    return np.dstack([light(C.o,C.h,k=.3,spec=16),C.alpha()*255]).clip(0,255).astype(np.uint8)[:400,:400]

def flecks(size,x,y,colours,rain,r):
    """Loose dabs of paint, or slanting rain, on a square of nothing."""
    C=Canvas('#808080'); C.r=r; n=len(x); c=np.array([hx(v) for v in colours])[r.integers(0,len(colours),n)]
    if rain: C.dabs(x,y,4.5,r.uniform(40,84,n),1.76,c,jit=.04,hue=3,dry=.4)
    else: s=r.uniform(8,15,n); C.dabs(x,y,s,s*1.8,r.uniform(0,3,n),c,rnd=1,jit=.05,dry=.2)
    return np.dstack([light(C.o,C.h),C.alpha()*255]).clip(0,255).astype(np.uint8)[:size,:size]
