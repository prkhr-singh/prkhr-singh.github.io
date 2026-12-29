"""Ink and wash: one round brush of blue, a sun, a gum tree, wattle, and a train on the line."""
import sys, numpy as np, cv2, math
from ink import *
def wash(P,W,H,box,blob,tree,wattle,sun,tr,ground,seed=5):
    """Five layers with nothing behind them: the wash, the sun, the line, the train, the tree."""
    S=Sheet(W,H); out=[]
    x0,y0,x1,y1=box
    if P.get('low'): sun=(sun[0],int(y1-(y1-y0)*.27),int(sun[2]*1.12))
    r=np.random.default_rng(seed); x0,y0,x1,y1=box; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    # ---- the wash: pigment pools at the edge, blooms in the middle, paper shows through
    cx,cy,rx,ry=blob; th=np.arctan2((Y-cy)/ry,(X-cx)/rx); d=(np.hypot((X-cx)/rx,(Y-cy)/ry)-1)*min(rx,ry)
    d=d+fbm(W,H,420,301,3)*15
    d=d+fbm(W,H,260,1,3)*11+fbm(W,H,38,7,4)*5+np.abs(noise(W,H,5,5,14))*3.4*np.clip(1-np.abs(d)/40,0,1)
    edge=np.clip(.5-d/2.2,0,1); f1=fbm(W,H,420,21,5); f2=fbm(W,H,150,33,5,1.8); st=noise(W,H,300,11,41)+.6*noise(W,H,120,5,42); g=noise(W,H,2.3,2.3,51)*.6+noise(W,H,4.6,4.6,52)*.5
    t=np.clip(.45+.27*f1+.13*f2-.18*(Y-y0)/(y1-y0),0,1)[...,None]; col=hx(P['b'])*(1-t)+hx(P['a'])*t; k=np.clip(f1*.5+f2*.25-.42,0,1)[...,None]; col=col*(1-k)+hx(P['c'])*k
    low=np.clip((Y-(y1-(y1-y0)*.42))/((y1-y0)*.42),0,1)**1.6; glow=(low*(.42 if not P.get('low') else .86))[...,None]; col=col*(1-glow)+hx(P['far'])*glow*(1 if not P['star'] else .6)+col*glow*(0 if not P['star'] else .4)
    v=1+.045*g+.012*st+.05*f2; pool=np.exp(np.minimum(d,0)/7)*.2; col=col*(v-pool)[...,None]
    den=np.clip(.985-.022*np.clip(st-.9,0,2)-.09*np.clip(g-1.0,0,2)-.10*np.clip(-f2-1.1,0,2),0,1)
    fade=np.clip(1.06-.34*np.clip((cy-Y)/ry+.25,0,1.3)+.10*f2-.10*np.clip(st-.2,0,2),0,1); fade=fade*np.clip((X-(cx-rx)+f1*60)/260,.0,1)**.6
    edge=edge*fade; S.ink(edge*den*(.72 if P['star'] else .86),np.clip(col,0,255))
    if P['mist']:
        mm=np.clip((Y-(y1-(y1-y0)*.42))/((y1-y0)*.4),0,1)*np.clip(.55+.4*fbm(W,H,240,17,3,3.),0,1); S.ink(cv2.GaussianBlur(mm.astype(np.float32),(0,0),9)*edge*.55,P['far'] if P['star'] else '#f1f4f2')
    # ---- stars, or a few flecks of clean paper
    M=Mask(W,H); n=int((x1-x0)*(y1-y0)/(9500 if P['star'] else 60000))
    for _ in range(n): M.dot(r.uniform(x0+20,x1-20),r.uniform(y0+16,y0+(y1-y0)*.74),abs(r.normal(0,1.5))+(.9 if P['star'] else 1.2))
    S.ink(M.np()*edge*.9,'#fbf8ec')
    def cut():
        nonlocal S
        out.append(S.rgba()); S=Sheet(W,H)
    # ---- sun
    sx,sy,sr=sun; ds=np.hypot(X-sx,Y-sy)-sr+fbm(W,H,60,61,3)*1.6; m=np.clip(.5-ds/2,0,1); tt=np.clip((Y-sy)/sr*.5+.5+.2*fbm(W,H,70,66,4),0,1)[...,None]
    cut()
    S.ink(m*.985,(hx(P['sun2'])*(1-tt)+hx(P['sun'])*tt)*(1+.035*g+.03*f2-np.exp(np.minimum(ds,0)/5)*.10)[...,None])
    cut()
    # ---- the line, telegraph poles, the train
    gy,slope=ground; L=lambda x: gy+slope*np.sin((np.asarray(x,float)/W)*np.pi*1.3+.4)*22
    ink=Mask(W,H); outk=Mask(W,H); win=Mask(W,H)
    for j in range(5):
        a,b=sorted(r.uniform(-.05*W,1.05*W,2)); a,b=(0,W) if j<2 else (a,b); xs=np.arange(a,b+8,8.); ys=L(xs)+j*3.2*(1 if j<2 else 2)+np.cumsum(r.normal(0,.22,len(xs)))
        outk.line(list(zip(xs,ys)),1.9 if j<2 else 1.1)
    px=np.arange(tr[2],W+200,tr[3]); 
    pole=[]
    for p in px:
        h=tr[1]*46; y=float(L(p)); ink.line([(p,y),(p+r.normal(0,2),y-h)],2.8); ink.line([(p-13,y-h+9),(p+13,y-h+7)],2.); ink.line([(p-10,y-h+19),(p+10,y-h+18)],1.8); pole.append((p,y-h+8))
    for (a,b),(c,e) in zip(pole,pole[1:]):
        for o in (-11,11):
            q=np.linspace(0,1,24); ink.line([(a+o+(c-a)*u,b+(e-b)*u+22*math.sin(math.pi*u)) for u in q],1.)
    I=ink.np(); LM=np.clip((X-W*.13+fbm(W,H,90,611,3)*30)/(W*.22),0,1)**1.3; I=I*LM; S.ink(I*np.where(edge>.5,1,0)*.97,P['ink']); S.ink(I*np.where(edge>.5,0,1),P['twig']);
    S.ink(outk.np()*.9*LM,P['twig']); cut()
    ink=Mask(W,H); train(ink,tr[0],float(L(tr[0]-200)),tr[1],4,win); S.ink(ink.np(),P['ink'] if not P['star'] else '#2c4a57'); S.ink(win.np(),P['win'])
    M=Mask(W,H); fx,fy=tr[0]-5.2*tr[1],float(L(tr[0]-200))-21*tr[1]
    for i in range(60):
        u=i/59; M.dot(fx-u*tr[1]*165+r.normal(0,3+10*u),fy-u**.55*tr[1]*30-9*math.sin(u*11)+r.normal(0,2+8*u),(3.2+u*8.5)*tr[1]/2.6*r.uniform(.6,1.1),.35+.4*(1-u))
    S.ink(cv2.GaussianBlur(M.np(),(0,0),1.2)*.55,'#a9bcc0' if not P['star'] else '#6f8c98'); cut()
    # ---- the ground is dots, larger as they come closer
    M=[Mask(W,H) for _ in P['dot']]; base=float(np.max(L(np.arange(0,W,20))))+10; n=int(W*(H-base)/170); fl=fbm(W,H,170,81,3,2.4)
    for _ in range(n):
        u=r.random()**.8; y=base+u*(H-base-6); x=r.uniform(0,W); q=fl[int(min(H-1,y)),int(x)%W]
        if q+r.normal(0,.3)<.15-.55*u or r.random()>np.clip((x-W*(.20+.30*u))/(W*.34),0,1)**1.6: continue
        k=r.choice(len(M),p=[.36,.27,.23,.07,.07]); M[k].oval(x,y,(1.1+4.6*u**1.4)*r.uniform(.5,1.15),(.9+3.5*u**1.4)*r.uniform(.5,1.15),r.uniform(-20,20))
    for m,c in zip(M,P['dot']): S.ink(m.np()*.95,c)
    # ---- gum tree
    tx,ty,ts=tree; B=Mask(W,H); lite=Mask(W,H); tips=[]
    def grow_all(sd):
        nonlocal r
        r=np.random.default_rng(sd); grow(tx,ty,-math.pi/2+.10,ts*.30,ts*.052,0)
    def grow(x,y,a,l,w,dep):
        n=8; pts=[(x,y)]; aa=a
        for i in range(n): aa+=r.normal(0,.075)+(.012 if dep<3 else 0); x+=math.cos(aa)*l/n; y+=math.sin(aa)*l/n; pts.append((x,y))
        w1=w*.66; B.taper(pts,w,w1); 
        if w>5: lite.taper([(p[0]-w*.2,p[1]) for p in pts],w*.42,w1*.4)
        if dep>=7 or w<1.: tips.append((x,y,aa)); return
        if dep>=4: tips.append((x,y,aa))
        for s in ((-1,1) if r.random()<.86 else (-1,0,1)):
            grow(x,y,aa+s*r.uniform(.24,.62)-.0*dep+(-math.pi/2-aa)*.05,l*r.uniform(.66,.86),w1*(r.uniform(.62,.86)),dep+1)
    best=None
    for sd in range(60):
        tips.clear(); grow_all(sd); q=np.array(tips); lo,hi=q[:,0].min(),q[:,0].max()
        if lo<x0 or hi>x1 or q[:,1].min()<y0: continue
        sc=len(q)/90-abs((lo+hi)/2-tx-ts*.03)/ts*3-abs(hi-lo-ts*1.05)/ts*1.5-max(0,q[:,1].max()-(ty-ts*.34))/ts*4
        if best is None or sc>best[0]: best=(sc,sd)
    B=Mask(W,H); lite=Mask(W,H); tips.clear(); grow_all(best[1])
    def tw(M,c1,c2,k=1.): m=M.np()*k; S.ink(m*np.where(edge>.5,1,0),c1); S.ink(m*np.where(edge>.5,0,1),c2)
    # leaves in clumps at the ends of the branches: shade first, then light
    lv=[Mask(W,H) for _ in range(6)]
    for x,y,a in tips:
        for _ in range(int(r.integers(9,17))):
            q=r.uniform(0,2*math.pi); rr=abs(r.normal(0,ts*.034)); lx,ly=x+rr*math.cos(q),y+rr*math.sin(q)*.72; k=1 if ly>y+ts*.004 else 0
            z=(4 if r.random()<.55 else 5) if (k and r.random()<.62) else int(r.integers(0,4)); s=ts*r.uniform(.0042,.0082); lv[z].oval(lx,ly,s*1.9,s*.8,r.normal(70,28))
    tw(B,P['ink'],P['twig'],.98); S.ink(rough(lite.np(),1.2,14,91)*.95,'#f6fbfb')
    S.ink(lv[4].np()*.9,P['shade']); S.ink(lv[5].np()*.92,P['ink'] if not P['star'] else P['c'])
    for i in range(4): S.ink(lv[i].np()*.96,P['blossom'][i])
    M=Mask(W,H)
    for _ in range(26): a=tx+r.normal(ts*.10,ts*.16); y=ty+r.uniform(-4,ts*.03); M.line([(a,y),(a+r.uniform(30,90),y+r.normal(0,3))],r.uniform(.8,1.8))
    S.ink(M.np()*.8,P['twig'])
    # ---- wattle: arching stems, gold in sprays
    if P['fg']=='grass':   # dry grass, seed heads nodding
        St=Mask(W,H); G=[Mask(W,H) for _ in range(3)]
        for (wx,wy,ln,lean) in wattle:
            for _ in range(9):
                a=-math.pi/2+lean*.7+r.normal(0,.10); x,y=wx+r.normal(0,34),wy+r.uniform(0,30); l=ln*r.uniform(.45,1.0); N=26; q=[(x,y)]; bend=r.normal(.018,.014)*(1 if lean>=0 else -1)
                for i in range(N): a+=bend*(i/N)*2.2; x+=math.cos(a)*l/N; y+=math.sin(a)*l/N; q.append((x,y))
                St.taper(q,3.4,1.); z=int(r.integers(0,3))
                for i in range(15,N+1):
                    for s in (-1,1): aa=math.atan2(q[i][1]-q[i-1][1],q[i][0]-q[i-1][0])+s*.5; G[z].oval(q[i][0]+math.cos(aa)*6,q[i][1]+math.sin(aa)*6,ln*.0155,ln*.0052,math.degrees(aa))
        tw(St,P['ink'],P['twig'],.85); [S.ink(G[z].np()*.97,P['stem'][z]) for z in range(3)]; cut(); return out
    St=Mask(W,H); G=[Mask(W,H) for _ in range(3)]; Lf=Mask(W,H)
    for (wx,wy,ln,lean) in wattle:
        a=-math.pi/2+lean; x,y=wx,wy; pts=[(x,y)]; N=34
        for i in range(N): a+=lean*.040+r.normal(0,.016); x+=math.cos(a)*ln/N; y+=math.sin(a)*ln/N; pts.append((x,y))
        St.taper(pts,4.6,1.4)
        for i in range(9,N+1,2):
            for s in (-1,1):
                if r.random()<1-.82*P['fgn']: continue
                bx,by=pts[i]; aa=math.atan2(pts[i][1]-pts[i-1][1],pts[i][0]-pts[i-1][0])+s*r.uniform(.5,1.); l=ln*.17*(1-.5*i/N)*r.uniform(.6,1.2); q=[(bx+math.cos(aa+.35*s*u*0-.25*u*s)*l*u,by+math.sin(aa-.25*u*s)*l*u) for u in np.linspace(0,1,8)]; St.taper(q,1.9,.8)
                if i<15 and r.random()<.8:
                    for u in (3,5,7): Lf.oval(*q[u],l*.17,l*.034,math.degrees(aa)+s*24)
                    continue
                for u in range(2,8):
                    for _ in range(2): z=int(r.choice(3,p=[.5,.3,.2])); G[z].dot(q[u][0]+r.normal(0,l*.07),q[u][1]+r.normal(0,l*.07),ln*r.uniform(.0085,.0165))
    tw(St,P['ink'],P['twig'],.95); S.ink(Lf.np()*.92,P['gr'][0]); [S.ink(G[z].np()*.97,P['wattle'][z]) for z in (2,0,1)]
    cut(); return out
