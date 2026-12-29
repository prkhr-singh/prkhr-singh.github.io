"""A block print: carved hills, a cloud bank, a windpump, and the train going over the viaduct."""
import sys, numpy as np, cv2, math
from ink import *
def prt(P,W,H,hz,top,clouds,pump,via,tree,sun,seed=9):
    S=Sheet(W,H); r=np.random.default_rng(seed); Y,X=np.mgrid[0:H,0:W].astype(np.float32); xs=np.arange(-20,W+21,10.)
    g=noise(W,H,2.2,2.2,1)*.6+noise(W,H,5,4,2)*.55+noise(W,H,90,60,3)*.25; g2=noise(W,H,2.6,2.6,4)*.6+noise(W,H,7,5,5)*.5; roll=noise(W,H,400,3,6)*.35
    def ink(m,c,th=1.62,wob=2.2,sd=0,lay=g):
        """Ink that misses a few specks of paper, like a hand-rolled block."""
        m=rough(m,wob,26,100+sd) if wob else m
        miss=np.clip((lay+roll*.6-th)*2.2,0,1)*.75; S.ink(m*(1-miss),c)
    def wav(b,a,sc,sd): 
        q=np.random.default_rng(sd); f=q.uniform(.7,1.3,3); p=q.uniform(0,6.3,3); return b+a*(np.sin(xs/sc*f[0]+p[0])+.45*np.sin(xs/sc*2.1*f[1]+p[1])+.2*np.sin(xs/sc*4.3*f[2]+p[2]))
    def land(ys): M=Mask(W,H); M.poly([(-30,H+20),*zip(xs,ys),(W+30,H+20)]); return M.np()
    # ---- sky: a rolled band of blue with a ragged top, streaked where the roller ran dry
    e=top+noise(W,8,W/5,8,20)[0]*26+noise(W,8,60,8,21)[0]*7+noise(W,8,9,8,22)[0]*3.4
    dr=noise(W,H,360,4.2,23)+.6*noise(W,H,150,2.6,24); d=(Y-e)/150; m=np.clip((d*2.6-.25+dr*.55*np.clip(1.25-d,0,1))*3,0,1)*(Y<hz+80)
    ink(m,P['sky'],wob=0,th=1.75)
    lo=np.clip((Y-(hz-190))/190,0,1)+dr*.18; ink(np.clip((lo-.42)*2.6,0,1)*(Y<hz+80)*(Y>top+170),P['sky2'],wob=0,th=1.4,lay=g2)
    if P['star']:
        M=Mask(W,H)
        for _ in range(int(W/14)): M.dot(r.uniform(0,W),r.uniform(top*.3,hz-230),abs(r.normal(0,1.4))+1.1)
        S.ink(M.np(),'#f6efdc')
    if P.get('low'): sun=(655,hz-190,sun[2]*1.2) if H>W else (sun[0],hz-150,sun[2]*1.25)
    M=Mask(W,H); M.dot(*sun); ink(M.np(),P['sun'],th=1.9,sd=3)
    # ---- clouds: flat below, heaped above, the shaded side carved out
    for ci,(cx,cy,cw,ch) in enumerate(clouds):
        M=Mask(W,H); D=Mask(W,H); q=np.random.default_rng(300+ci); n=int(7+cw/90)
        for i in range(n):
            u=(i+.5)/n; env=math.sin(math.pi*u)**.62; x=cx-cw/2+cw*u; R=ch*(.24+.30*env)*q.uniform(.78,1.22)
            for lv in range(1+int(env*2.4)): yy=cy-R*.55-lv*ch*.24; M.dot(x+q.normal(0,cw*.012),yy,R*(1-.16*lv)); D.dot(x+ch*.10,yy+ch*.15,R*(1-.16*lv)*.86)
        M.rect(cx-cw*.5,cy-ch*.16,cx+cw*.5,cy,1,ch*.08); M.rect(cx-cw*.66,cy-ch*.05,cx+cw*.42,cy+ch*.02,1,6); M.rect(cx-cw*.2,cy+ch*.05,cx+cw*.62,cy+ch*.10,1,6)
        a=M.np()*(Y<cy+ch*.12); ink(a,P['cl'],th=1.95,sd=10+ci)
        b=rough(D.np(),2.2,26,140+ci)*rough(a,2.2,26,100+10+ci); hatch=(np.sin((Y+noise(W,H,120,60,7)*5)*2*np.pi/13)>-.15).astype(np.float32); sh=np.clip((Y-(cy-ch*.62))/(ch*.5),0,1)
        ink(cv2.GaussianBlur(b*hatch*(sh>.25),(0,0),.7)+b*(sh>.86),P['cl2'],th=1.5,wob=0,lay=g2)
    # ---- far hills
    ink(land(wav(hz-105,34,250,31)),P['m1'],sd=31); ink(land(wav(hz-58,24,190,32)),P['m2'],sd=32,lay=g2)
    a1=wav(hz-14,10,330,33); ink(land(a1),P['h1'],sd=33)
    def furrows(ys,vx,vy,n,w0,w1,cl,clip,sd,span=2.2):
        M=Mask(W,H); q=np.random.default_rng(sd)
        for i in range(n):
            x1=vx+(i-n/2)*span*W/n; p=np.linspace(0,1,14); L=[(vx+(x1-vx)*(u**1.25)+q.normal(0,1.4),vy+(H-vy)*u**1.25) for u in p]
            a=q.uniform(0,.16); b=q.uniform(.55,1); k=[L[int(a*13)+j] for j in range(int((b-a)*13)) if int(a*13)+j<14]
            if len(k)>3: M.taper(k,w0,w1*q.uniform(.6,1.2))
        ink(M.np()*clip,cl,th=1.2,wob=1.4,sd=sd,lay=g2)
    # ---- hedges: a coral line of trees
    def hedge(ys,x0,x1,h,c,sd):
        if P['bare']:   # winter: trunks and twigs
            M=Mask(W,H); q=np.random.default_rng(sd); x=x0
            while x<x1:
                y=float(np.interp(x,xs,ys))+4; R=h*q.uniform(.7,1.25)
                for _ in range(7): a=-1.57+q.normal(0,.42); M.taper([(x,y),(x+math.cos(a)*R*.5+q.normal(0,2),y+math.sin(a)*R*.55),(x+math.cos(a*1.0)*R*q.uniform(.8,1.1),y+math.sin(a)*R)],3.4,1.2)
                x+=R*q.uniform(.35,.7)
            ink(M.np(),c,sd=sd,th=2.0,wob=1.2); return
        M=Mask(W,H); q=np.random.default_rng(sd); x=x0
        while x<x1:
            y=float(np.interp(x,xs,ys)); R=h*q.uniform(.5,1.)*(.6+.4*math.sin((x-x0)/(x1-x0)*math.pi))
            for _ in range(9): M.oval(x+q.normal(0,R*.5),y-R*.5+q.normal(0,R*.34),R*q.uniform(.2,.42),R*q.uniform(.18,.34),q.uniform(-40,40))
            M.rect(x-R*.7,y-R*.34,x+R*.7,y+5); x+=R*q.uniform(.75,1.15)
        ink(M.np(),c,sd=sd,th=1.5,wob=3)
    hedge(a1,-20,W*.36,34,P['hedge'],41); hedge(a1,W*.60,W+20,44,P['hedge'],42)
    # ---- viaduct and the train
    vx0,vx1,vy,k,tx=via; f=land(wav(vy+118,12,280,35))
    V=Mask(W,H); V.rect(vx0,vy,vx1,vy+15); V.rect(vx0-6,vy-4,vx1+6,vy+2); st=k*26; n=int((vx1-vx0)/st)
    V.rect(vx0,vy+10,vx1,H); 
    A=Mask(W,H)
    for i in range(n): x=vx0+(i+.5)*(vx1-vx0)/n; A.rect(x-st*.36,vy+22+st*.34,x+st*.36,H); A.oval(x,vy+22+st*.36,st*.36,st*.34)
    v=V.np()*(1-A.np()); ink(v,P['stone'],th=1.75,sd=51,wob=1.2)
    Bk=Mask(W,H)
    for i in range(n+1): x=vx0+i*(vx1-vx0)/n; Bk.rect(x+st*.05,vy+16,x+st*.13,H)
    Bk.rect(vx0,vy+13,vx1,vy+17); ink(Bk.np()*V.np(),P['ink'],th=1.0,sd=52,wob=1.4,lay=g2)
    T=Mask(W,H); Wn=Mask(W,H); train(T,tx,vy-5,k,4,Wn); t=T.np(); ink(t,P['ink'],th=2.,wob=.7,sd=53); C=Mask(W,H)
    for i in range(4): C.rect(tx-(33+i*31+28)*k,vy-5-7.4*k,tx-(33+i*31)*k,vy-5-3.4*k)
    ink(C.np()*t,P['coach'],th=1.9,wob=.5,sd=54); ink(Wn.np(),P['win'],th=2.4,wob=.5,sd=55)
    M=Mask(W,H); q=np.random.default_rng(56)
    for i in range(22): u=i/21; M.oval(tx-5.2*k-u*k*150,vy-27*k-u**.6*k*22+math.sin(u*10)*k*2.2,(3.4+u*10)*k*q.uniform(.8,1.15),(2.8+u*6)*k*q.uniform(.8,1.1))
    ink(M.np(),P['cl'],th=1.7,wob=3,sd=57)
    # ---- nearer land, each block with its own furrows
    y2=wav(vy+112,16,330,36); y2=y2-92*np.exp(-((xs-vx0+30)/210)**2)-100*np.exp(-((xs-vx1-60)/280)**2); m2=land(y2); ink(m2,P['h2'],sd=61,lay=g2); furrows(y2,W*.44,hz-60,46,.6,9,P['cut'],rough(m2,2.2,26,161),62)
    hedge(y2,W*.02,W*.17,40,P['hedge2'],63)
    y3=wav(vy+176,22,420,38); m3=land(y3); ink(m3,P['h4'],sd=64); furrows(y3,W*.7,vy+20,60,.8,11,P['row'],rough(m3,2.2,26,164),65,2.8)
    y4=wav(vy+262,24,380,39)-46*np.exp(-((xs-pump[0])/(W*.22))**2); m4=land(y4); ink(m4,P['h3'],sd=66,lay=g2); furrows(y4,W*.25,vy+90,40,.8,12,P['h1'] if not P['snow'] else P['h4'],rough(m4,2.2,26,166),67,3.)
    y5=wav(H-96,20,300,40); m5=land(y5); ink(m5,P['h5'],sd=68)
    # ---- a round tree in the sky's own blue
    qx,qs=tree; qy=float(np.interp(qx,xs,y4))+16; M=Mask(W,H); q=np.random.default_rng(71)
    for a,l in ((-1.57,.62),(-1.95,.66),(-1.2,.66),(-2.3,.5),(-.9,.5)): M.taper([(qx+math.cos(a)*qs*l*u*(u>.32)*1.,qy-qs*l*u*(1 if u<.32 else abs(math.sin(a)))) for u in np.linspace(0,1,9)],qs*.075,qs*.02)
    if P['bare']:
        for _ in range(46): a=-1.57+q.normal(0,.62); R=qs*q.uniform(.6,1.05); M.taper([(qx,qy-qs*.3),(qx+math.cos(a)*R*.4,qy-qs*.3+math.sin(a)*R*.42),(qx+math.cos(a)*R*.66,qy-qs*.3+math.sin(a)*R*.74)],qs*.022,qs*.006)
    for _ in range(360 if not P['bare'] else 0):
        a=q.uniform(0,6.28); R=math.sqrt(q.random()); M.oval(qx+R*math.cos(a)*qs*.44,qy-qs*.68+R*math.sin(a)*qs*.36,qs*q.uniform(.022,.05),qs*q.uniform(.016,.03),q.uniform(-70,70))
    ink(M.np(),P['tree'],sd=72,th=1.7,wob=2)
    # ---- the windpump
    px,ph=pump; py=float(np.interp(px,xs,y4))+18; hy=py-ph; M=Mask(W,H); bw=ph*.13; tw=ph*.028
    for s in (-1,1): M.taper([(px+s*bw,py),(px+s*tw,hy+ph*.03)],ph*.017,ph*.012)
    M.line([(px,py),(px,hy)],ph*.007)
    for i in range(5):
        u,v=i/5,(i+1)/5; w=lambda z: bw+(tw-bw)*z
        M.line([(px-w(u),py-ph*.97*u),(px+w(v),py-ph*.97*v)],ph*.007); M.line([(px+w(u),py-ph*.97*u),(px-w(v),py-ph*.97*v)],ph*.007); M.line([(px-w(v),py-ph*.97*v),(px+w(v),py-ph*.97*v)],ph*.009)
    M.line([(px,hy),(px+ph*.30,hy-ph*.012)],ph*.012); ink(M.np(),P['pump'],sd=73,th=2.1,wob=.8)
    M=Mask(W,H); M.poly([(px+ph*.24,hy-ph*.022),(px+ph*.42,hy-ph*.085),(px+ph*.40,hy+ph*.055),(px+ph*.24,hy+ph*.012)]); ink(M.np(),P['vane'],sd=74,th=1.9,wob=1.2)
    M=Mask(W,H); K=Mask(W,H); R=ph*.205
    for i in range(16):
        a=i*2*math.pi/16+.08; p=[(px+math.cos(a+o)*R*l,hy+math.sin(a+o)*R*l) for o,l in ((-.05,.30),(-.145,1),(.115,1),(.05,.30))]; M.poly(p)
    ink(M.np(),P['cl'],sd=75,th=2.0,wob=.9)
    q=np.linspace(0,2*math.pi,80)
    for l in (.62,): K.line([(px+math.cos(t)*R*l,hy+math.sin(t)*R*l) for t in q],ph*.007)
    K.dot(px,hy,R*.13); 
    for i in range(16): a=i*2*math.pi/16+.08; K.line([(px+math.cos(a)*R*.1,hy+math.sin(a)*R*.1),(px+math.cos(a)*R*.99,hy+math.sin(a)*R*.99)],ph*.0045)
    ink(K.np(),P['pump'],sd=76,th=2.2,wob=.8)
    if P['snow']:
        M=Mask(W,H); q=np.random.default_rng(88)
        for _ in range(int(W*H/5200)): M.oval(q.uniform(0,W),q.uniform(0,H),*(q.uniform(1.4,4.6,2)),0)
        S.ink(M.np()*.95,'#ffffff')
    return S
