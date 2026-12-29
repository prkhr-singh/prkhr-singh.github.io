"""The brush: bristles, strokes with rounded ends, and light across the ridges of paint."""
import numpy as np, cv2, math
from numba import njit

_rng = np.random.default_rng(7)
def _bank(n=96, m=48):
    b = _rng.random((n, m)).astype(np.float32)
    k = np.array([.25, .5, .25], np.float32)
    b = np.apply_along_axis(lambda r: np.convolve(np.r_[r[-1], r, r[0]], k, 'valid'), 1, b)
    b = (b - b.min(1, keepdims=True)) / (b.max(1, keepdims=True) - b.min(1, keepdims=True))
    return b.astype(np.float32)
BANK = _bank()

@njit(cache=True, fastmath=True)
def strokes(out,hgt,T,S,bank,rnd):
    """Bristle strokes with rounded, tapering ends. rnd 1 = an oval dab, 0 = a long stroke with a soft tip."""
    H,W=T.shape; nb,m=bank.shape
    for i in range(S.shape[0]):
        px,py,w,L,a,curv=S[i,0],S[i,1],S[i,2],S[i,3],S[i,4],S[i,5]
        k=int(S[i,17])%nb; k2=(k*7+13)%nb; dry=S[i,18]; ca,sa=math.cos(a),math.sin(a); R=L*.5+w
        x0=max(0,int(px-R)); x1=min(W,int(px+R)+1); y0=max(0,int(py-R)); y1=min(H,int(py+R)+1)
        for y in range(y0,y1):
            for x in range(x0,x1):
                dx=x-px; dy=y-py; u=dx*ca+dy*sa
                if u<-L*.5 or u>L*.5: continue
                v=-dx*sa+dy*ca-curv*u*u; un=u/L+.5
                e=abs(2*un-1.)
                if rnd>.5: half=w*.5*math.sqrt(max(0.,1-e*e))
                else:
                    z=min(1.,(1-e)*L/(w*.9)); half=w*.5*(1-(1-z)*(1-z))**.5
                if v<-half or v>half: continue
                vn=v/w+.5; jf=vn*min(m-2.,w*.42); j=int(jf); jr=jf-j
                b=bank[k,j]*(1-jr)+bank[k,j+1]*jr; b2=bank[k2,j]*(1-jr)+bank[k2,j+1]*jr
                if rnd<.5 and (un>1-.22*b2 or un<.05*b): continue
                if un>.5 and b<(un-.5)*dry: continue
                edge=half-abs(v); al=1. if edge>1.4 else .35+.46*edge
                s=.82+.32*b; q=(b2-.4)*1.25 if b2>.4 else 0.
                for c in range(3): out[y,x,c]+=al*((S[i,8+c]*(1-q)+S[i,11+c]*q)*s-out[y,x,c])
                r=1-abs(v)/(half+.01); hgt[y,x]=.3*hgt[y,x]+.7*(.35+.7*b+(.55 if r<.2 else 0.))
                T[y,x]=0.

def light(col, h, k=.62, spec=46):
    h = cv2.GaussianBlur(h, (0, 0), .8)
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0) / 4; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1) / 4
    d = (gx * .6 + gy * .8)
    return np.clip(col * (1 + k * np.clip(d, -1, 1))[..., None] + (np.clip(d - .1, 0, 1) * spec)[..., None], 0, 255)
