# Living room rug, drawn from scratch.  python decor.py <export dir>
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
rng=np.random.default_rng(21);out=sys.argv[1]
def n(W,H,sy,sx=None):f=nd.gaussian_filter(rng.normal(0,1,(H//4+1,W//4+1)),(sy/4,(sx or sy)/4));f=(f/f.std()).astype('f4');return np.asarray(Image.fromarray(f).resize((W,H),3))
C=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],'f4')
# --- rug: ivory wool and silk, worn-in abrash across the weft, broken low-pile areas, one hairline border
W,H=1740,2040;abr=n(W,H,26,900)*.55+n(W,H,120,700)*.6;wear=n(W,H,8,150)+.6*n(W,H,3,40);w=np.clip((wear-.2)*.45,0,1)[...,None]
im=C('#cbbfae')*(1+.022*abr[...,None])*(1-w*.55)+C('#ab9d8b')*w*.55
rib=np.sin(np.arange(H)*2*np.pi/7.5)[:,None]*.5;pile=nd.gaussian_filter(rng.normal(0,1,(H,W)),(.8,2.2));pile/=pile.std();im*=(1+.016*rib+.04*pile)[...,None]
d=np.minimum(np.minimum(*np.mgrid[0:H,0:W]),np.minimum(H-1-np.mgrid[0:H,0:W][0],W-1-np.mgrid[0:H,0:W][1]));l=(np.exp(-((d-95)/4.5)**2)*np.clip(.75+.25*n(W,H,20),.3,1))[...,None];im=im*(1-l*.55)+C('#75634f')*l*.55
Image.fromarray(im.clip(0,255).astype('u1')).save(out+'/rug.png')
