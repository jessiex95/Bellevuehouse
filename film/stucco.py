# Stair wall: coarse trowelled mineral plaster, warm grey, hand sized clouds, rubbed grain and a few white flecks; drawn from scratch, 18.5 ft square.  python stucco.py <export dir>
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
rng=np.random.default_rng(5);N=3072;P=N/18.5
def n(a,b=None):
    b=b or a;k=max(1,int(min(a,b)/5));f=nd.gaussian_filter(rng.normal(0,1,(N//k,N//k)),(a/k,b/k),mode='wrap');return np.asarray(Image.fromarray((f/f.std()).astype('f4')).resize((N,N),3))
big=n(P*1.5);hand=n(P*.16);small=n(P*.06)
ridge=n(P*.012,P*.035);ridge=ridge-np.roll(ridge,2,0);ridge/=ridge.std();rough=np.clip(.55+.5*n(P*.3),0,1.4)            # trowel ridges lit from above, in patches
v=1+.022*big+.034*np.clip(hand,-2,2)+.018*small+.030*ridge*rough+.012*rng.normal(0,1,(N,N))
im=np.array([232,230,226],'f4')*v[...,None]*(1+.010*n(P*.9)[...,None]*np.array([1,0,-1.2]))
fl=np.zeros((N,N),'f4')
for _ in range(420):y,x=rng.integers(0,N,2);r=rng.integers(1,3);fl[y:y+r,x:x+r+rng.integers(0,2)]=rng.uniform(.3,1)
im+=(nd.gaussian_filter(fl,.6)*70)[...,None]
Image.fromarray(im.clip(0,255).astype('u1')).save(sys.argv[1]+'/stucco.png')
