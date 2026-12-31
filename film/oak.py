# Floor texture: pale European oak, 9.5 in x 87 in boards, drawn from scratch to the colour of the chosen floor.  python oak.py <export dir>
import sys,numpy as np
from PIL import Image,ImageFilter
rng=np.random.default_rng(5);PX=22;BW,BL,NB,NL=int(9.5*PX),int(87*PX),8,2;W,H=BW*NB,BL*NL
def noise(w,h,sx,sy):       # smooth noise with features sx by sy pixels
    a=rng.random((max(2,h//sy+3),max(2,w//sx+3))).astype('f4');return np.asarray(Image.fromarray(a).resize((int(a.shape[1]*sx),int(a.shape[0]*sy)),3))[:h,:w]-.5
out=np.zeros((H,W,3),'f4');base=np.array([209,179,146],'f4')
for c in range(NB):
    off=[0,.42,.71,.2,.55,.88,.33,.64][c]
    for r in range(NL):
        x=np.linspace(-1,1,BW)[None,:];y=np.linspace(0,1,BL)[:,None];cx=rng.uniform(-.5,.5);k=rng.uniform(.5,1.6);wob=noise(BW,BL,90,420)*.5+noise(BW,BL,30,160)*.12
        if rng.random()<.55:q=np.abs(x-cx+wob*.5)**1.6*5+(y*k+wob)*3.2          # cathedral arches
        else:q=(x+wob*.35)*rng.uniform(5,8)                                      # straight grain
        ring=(q*rng.uniform(2.2,3.2))%1;ring=np.where(ring<.75,ring/.75,(1-ring)/.25)
        t=ring*.045*(1+noise(BW,BL,60,300))+noise(BW,BL,2,130)*.075+noise(BW,BL,5,380)*.05+noise(BW,BL,110,700)*.07
        pore=np.clip(noise(BW,BL,2,46)-.33,0,1)*.45
        col=base*(1+rng.uniform(-.045,.045))+np.array([1,.1,-1.2])*rng.uniform(-1.6,1.6)
        b=col*(1.022-t[...,None]*np.array([.9,1,1.1])-pore[...,None])
        b[:, :1]*=.62;b[:,-1:]*=.72;b[:1]*=.66;b[-1:]*=.72                      # micro bevel
        yy=(np.arange(BL)+r*BL+int(off*BL))%H;out[yy,c*BW:(c+1)*BW]=b
out*=base/out.mean((0,1));print(W,H,out.mean((0,1)));Image.fromarray(np.clip(out,0,255).astype('u1')).save(sys.argv[1]+'/oak.png')
