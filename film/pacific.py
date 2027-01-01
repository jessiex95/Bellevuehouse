# Counter and backsplash texture: warm bone porcelain with soft diagonal veins, drawn from scratch.  python pacific.py <export dir>
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
rng=np.random.default_rng(8);W,H=2520,1260;yy,xx=np.mgrid[0:H,0:W].astype('f4')
def n(a,b):f=nd.gaussian_filter(rng.normal(0,1,(H//4,W//4)),(a/4,b/4),mode='wrap');f=np.asarray(Image.fromarray((f/f.std()).astype('f4')).resize((W,H),3));return f
u=(xx*.55+yy*.84);v=(-xx*.84+yy*.55)+n(150,190)*42+n(40,60)*9
s=np.zeros((H,W),'f4')
for _ in range(34):
    c=rng.uniform(v.min(),v.max());m=rng.uniform(u.min(),u.max());L=rng.uniform(180,620);w=rng.uniform(1.2,4.5)
    s=np.maximum(s,np.exp(-((v-c)/w)**2)*np.exp(-((u-m)/L)**2)*rng.uniform(.35,1)+.35*np.exp(-((v-c)/(w*9))**2)*np.exp(-((u-m)/L)**2)*rng.uniform(.2,.7))
s*=np.clip(.6+.35*n(10,14),0,1.2);fine=rng.normal(0,1,(H,W))
im=np.array([212,204,192],'f4')*(1+.018*n(170,240)+.01*n(26,60)+.006*fine)[...,None]+s[...,None]*np.array([20,20,20])
Image.fromarray(im.clip(0,255).astype('u1')).save(sys.argv[1]+'/pacific.png')
# the grey version for the entry floor: same drawing, cooler and a little cloudier, veins a shade lighter with a few darker ones
k=np.roll(s[::-1],700,1);im=np.array([139,139,137],'f4')*(1+.035*n(170,240)+.02*n(26,60)+.012*fine)[...,None]+(s*19-k*11)[...,None]
Image.fromarray(im.clip(0,255).astype('u1')).save(sys.argv[1]+'/pacific_gris.png')
