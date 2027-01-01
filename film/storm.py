# Island and hearth stone: matt warm black porcelain, faint clouds, hairline white veins that break and splinter; drawn from scratch, slab 5.25 x 10.5 ft.  python storm.py <export dir>
import sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
rng=np.random.default_rng(21);Q=2;W,H=1600*Q,3200*Q;K=2        # Q=2: 610 px per foot, sharp under the plan at full HD
def n(a):
    a*=Q;k=max(1,int(a/6));f=nd.gaussian_filter(rng.normal(0,1,(H//k,W//k)),a/k,mode='wrap');return np.asarray(Image.fromarray((f/f.std()).astype('f4')).resize((W,H),3))
hair=Image.new('L',(W*K,H*K),0);D=ImageDraw.Draw(hair);soft=Image.new('L',(W,H),0);DS=ImageDraw.Draw(soft)
def vein(x,y,a,L,g,branch=True):
    """a broken hairline: wandering direction, fading at both ends, with splinters running off at a small angle"""
    st=7*Q;L*=Q;N=int(L/st);px,py=x,y;gate=nd.gaussian_filter1d(rng.normal(0,1,N+2),9);gate=gate/gate.std();b=a
    for i in range(N):
        b+=rng.normal(0,.045)+(a-b)*.05;qx,qy=px+st*np.cos(b),py+st*np.sin(b);f=np.sin(np.pi*(i+.5)/N)**.6*np.clip(.62+.5*gate[i],0,1)*g
        if f>.03:
            for ox in(-W,0,W):
                for oy in(-H,0,H):
                    if -40<px+ox<W+40 and -40<py+oy<H+40:D.line([((px+ox)*K,(py+oy)*K),((qx+ox)*K,(qy+oy)*K)],fill=int(255*min(1,f)),width=3 if f<.6 else 5);DS.line([(px+ox,py+oy),(qx+ox,qy+oy)],fill=int(255*min(1,f)),width=5*Q)
        if branch and rng.random()<.018:vein(px,py,b+rng.choice((-1,1))*rng.uniform(.12,.5),L/Q*rng.uniform(.12,.35),g*rng.uniform(.4,.8),False)
        px,py=qx,qy
for _ in range(26):vein(rng.uniform(0,W),rng.uniform(0,H),rng.choice((1.02,2.25,.16,1.25),p=(.4,.25,.2,.15))+rng.normal(0,.14),rng.uniform(450,1700),rng.uniform(.5,1.15))
for _ in range(48):vein(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(0,np.pi),rng.uniform(120,420),rng.uniform(.15,.5),False)
h=np.asarray(hair.resize((W,H),Image.BOX),'f4')/255;s=nd.gaussian_filter(np.asarray(soft,'f4')/255,(26*Q,26*Q),mode='wrap')
cloud=np.clip(.5*n(150)+.35*n(50)+.25*n(16),-2,2.6)
im=np.array([30.5,31.2,32.4],'f4')*(1+.085*cloud+.035*n(3)+.02*n(1.2)+.02*rng.normal(0,1,(H,W)))[...,None]+(h[...,None]*(212+22*n(20)[...,None])+(s*np.clip(1+.5*n(22),0,2))[...,None]*95)*np.array([1,.97,.93])
Image.fromarray(im.clip(0,255).astype('u1')).save(sys.argv[1]+'/storm.png')
