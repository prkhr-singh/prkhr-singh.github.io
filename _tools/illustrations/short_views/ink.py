"""Shared: shapes from skia as numpy masks, paper noise, and one small train used by every scene."""
import numpy as np, cv2, math, skia
def hx(s): s=s.lstrip('#'); return np.array([int(s[i:i+2],16) for i in (0,2,4)],np.float32)
def noise(W,H,sx,sy,seed):
    r=np.random.default_rng(seed); n=cv2.resize(r.normal(0,1,(int(H/sy)+4,int(W/sx)+4)).astype(np.float32),(int(W+3*sx),int(H+3*sy)),interpolation=cv2.INTER_CUBIC)
    return n[int(sy):int(sy)+H,int(sx):int(sx)+W]
def fbm(W,H,s,seed,o=5,asp=1.):
    return sum(noise(W,H,max(1.2,s*asp/2**i),max(1.2,s/2**i),seed+i)*.55**i for i in range(o))
class Mask:
    """Draw white shapes on black, get a 0..1 mask."""
    def __init__(s,W,H): s.W,s.H=W,H; s.s=skia.Surface(W,H); s.c=s.s.getCanvas(); s.c.clear(skia.ColorBLACK)
    def p(s,w=None,v=1.): 
        p=skia.Paint(AntiAlias=True,Color=skia.Color(int(255*v),int(255*v),int(255*v)))
        if w is not None: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        return p
    def poly(s,pts,v=1.):
        a=skia.Path(); a.moveTo(*map(float,pts[0])); [a.lineTo(float(x),float(y)) for x,y in pts[1:]]; a.close(); s.c.drawPath(a,s.p(v=v))
    def line(s,pts,w=2.,v=1.):
        a=skia.Path(); a.moveTo(*map(float,pts[0])); [a.lineTo(float(x),float(y)) for x,y in pts[1:]]; s.c.drawPath(a,s.p(w,v))
    def taper(s,pts,w0,w1,v=1.):
        P=np.asarray(pts,float); d=np.gradient(P,axis=0); n=np.stack([-d[:,1],d[:,0]],1); n/=np.maximum(1e-6,np.hypot(n[:,0],n[:,1]))[:,None]
        w=(np.asarray(w0)+(np.asarray(w1)-np.asarray(w0))*np.linspace(0,1,len(P)))[:,None]/2 if np.ndim(w0)==0 else np.asarray(w0)[:,None]/2
        s.poly(np.concatenate([P+n*w,(P-n*w)[::-1]]),v)
    def dot(s,x,y,r,v=1.): s.c.drawCircle(float(x),float(y),float(r),s.p(v=v))
    def oval(s,x,y,a,b,rot=0,v=1.):
        s.c.save(); s.c.translate(float(x),float(y)); s.c.rotate(float(rot)); s.c.drawOval(skia.Rect.MakeLTRB(-a,-b,a,b),s.p(v=v)); s.c.restore()
    def rect(s,x0,y0,x1,y1,v=1.,r=0): s.c.drawRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),r,r,s.p(v=v))
    def np(s): return s.s.makeImageSnapshot().toarray()[...,1].astype(np.float32)/255
def rough(m,amp,scale,seed,soft=1.):
    """Wobble a mask's edge the way a hand does."""
    H,W=m.shape; y,x=np.mgrid[0:H,0:W].astype(np.float32)
    dx=(noise(W,H,scale,scale,seed)+.5*noise(W,H,scale/3,scale/3,seed+1)); dy=(noise(W,H,scale,scale,seed+2)+.5*noise(W,H,scale/3,scale/3,seed+3))
    return cv2.remap(m,x+dx*amp,y+dy*amp,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
class Sheet:
    """Premultiplied colour on nothing: the page shows wherever no ink landed."""
    def __init__(s,W,H): s.W,s.H=W,H; s.c=np.zeros((H,W,3),np.float32); s.a=np.zeros((H,W),np.float32)
    def ink(s,m,col):
        col=hx(col) if isinstance(col,str) else col; m=np.clip(m,0,1)[...,None]; s.c=s.c*(1-m)+col*m; s.a=s.a*(1-m[...,0])+m[...,0]
    def cut(s,m): m=np.clip(m,0,1); s.c*=(1-m)[...,None]; s.a*=1-m
    def rgba(s):
        a=np.maximum(s.a,1e-4)[...,None]; return np.dstack([np.clip(s.c/a,0,255),np.clip(s.a,0,1)*255]).astype(np.uint8)
    def over(s,bg): return np.clip(s.c+hx(bg)*(1-s.a)[...,None],0,255).astype(np.uint8)
def train(M,x,y,k,cars=4,windows=None):
    """Engine's nose at x, wheels on y, k = pixels per unit (engine about 30 units long)."""
    R=lambda a,b,c,d,r=0: M.rect(x-c*k,y-d*k,x-a*k,y-b*k,1.,r*k)
    R(0.5,3,19,11,1.5); R(18,3,30,17); R(17,16.4,31.5,18.6,.8); R(3.5,10,7,18); R(2.6,17,7.9,19); R(10,10,13.4,13.6,1.2); M.poly([(x+2.5*k,y-.6*k),(x-2*k,y-5*k),(x-2*k,y-.6*k)])
    for a,r in ((4,2.6),(10,2.6),(16.4,2.6),(25,3)): M.dot(x-a*k,y-r*k,r*k)
    for i in range(cars):
        o=33+i*31; R(o,3,o+28,15.5,.6); R(o-.8,14.8,o+28.8,17,1); R(o-3.4,4.4,o+1,5.6)
        for a in (4.5,9.5,18.5,23.5): M.dot(x-(o+a)*k,y-2.1*k,2.1*k)
    if windows is not None:
        windows.rect(x-28*k,y-14.6*k,x-21*k,y-9.4*k,1.)
        for i in range(cars):
            for j in range(5): a=33+i*31+2.4+j*4.9; windows.rect(x-(a+3.4)*k,y-13*k,x-a*k,y-8.6*k,1.)
