# TV wall finishes, drawn from scratch, 13 ft square, colour + relief.  python walls.py <export dir> [lime|trowel]
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
out=sys.argv[1];which=sys.argv[2:] or ['lime','trowel'];N=1560;P=N/13
up=lambda a:np.asarray(Image.fromarray(a.astype('f4')).resize((2*N,2*N),3))
def noise(rng,a,b=None):
    f=nd.gaussian_filter(rng.normal(0,1,(N,N)),(a,b or a),mode='wrap');return (f/f.std()).astype('f4')
def strokes(rng,count,L,W,ang,bend,soft,lip,hair):
    """overlapping passes of a tool with ragged, fading ends; later ones cover earlier ones. returns tone and relief"""
    tone=np.zeros((N,N),'f4');rel=np.zeros((N,N),'f4');rag=noise(rng,P*.05)*.5+noise(rng,P*.16)*.5
    for _ in range(count):
        l,w=rng.uniform(*L)*P/2,rng.uniform(*W)*P/2;a=ang(rng);R=int(l*1.1)+3;cy,cx=rng.integers(0,N,2)
        y,x=np.mgrid[-R:R+1,-R:R+1].astype('f4');u=(x*np.cos(a)+y*np.sin(a))/l;v=(-x*np.sin(a)+y*np.cos(a))/w+rng.uniform(-bend,bend)*u*u*l/w
        iy,ix=np.ix_((np.arange(-R,R+1)+cy)%N,(np.arange(-R,R+1)+cx)%N);q=rag[iy,ix]
        m=np.clip((1-np.abs(v)+.10*q)/soft,0,1)*np.clip((1-np.abs(u)+.30*q)/.55,0,1);m=m*m*(3-2*m)*rng.uniform(.35,.9)
        k=int(w*2.4)+8;br=nd.gaussian_filter1d(rng.normal(0,1,k),1.1);br/=br.std();b=np.interp(v,np.linspace(-1.2,1.2,k),br)*np.clip(.5+.5*q,0,1.3)        # bristle or blade drag lines run with the stroke
        tone[iy,ix]=tone[iy,ix]*(1-m)+(rng.normal()+hair*b)*m
        rel[iy,ix]=rel[iy,ix]*(1-m)+(rng.normal()*.35+.45*v+.35*hair*b+lip*np.exp(-((v-.86)/.07)**2)*np.clip(.4+q,0,1.2))*m
    dx,dy=noise(rng,P*.22),noise(rng,P*.22);yy,xx=np.mgrid[0:N,0:N];c=(yy+dy*P*.05,xx+dx*P*.05)          # a hand is never straight
    tone,rel=(nd.map_coordinates(f,c,order=1,mode='wrap') for f in(tone,rel));return tone/tone.std(),rel/rel.std()
def save(name,base,v,warm,h):
    im=np.array(base,'f4')*v[...,None]*(1+.010*warm[...,None]*np.array([1,0,-1.4]));Image.fromarray(im.clip(0,255).astype('u1')).save(f'{out}/{name}.png')
    h=(h-h.mean())/h.std();Image.fromarray((128+h*32).clip(0,255).astype('u1')).save(f'{out}/{name}_h.png')
if 'lime' in which:          # thin brushed coats, cross-hatched and cloudy, almost no relief
    g=np.random.default_rng(11);t,r=strokes(g,7000,(.8,1.9),(.25,.5),lambda g:g.choice([.8,-.8])+g.normal(0,.45),.10,.75,0,.45)
    cl,cs=noise(g,P*.8),noise(g,P*.25)
    save('lime',(214,203,188),up(1+.030*cl+.018*cs+.020*np.clip(t,-2.4,2.4))+.006*g.normal(0,1,(2*N,2*N)),up(cl),up(t+.3*noise(g,1.5)))
if 'trowel' in which:        # hand trowelled mineral plaster: long overlapping sweeps, soft lips, open and closed patches
    g=np.random.default_rng(23);t,r=strokes(g,2200,(1.6,3.6),(.5,1.1),lambda g:g.choice([.15,-.5,.6,2.6],p=[.35,.25,.25,.15])+g.normal(0,.3),.16,.55,.55,.22)
    cl=noise(g,P*.8);pit=np.clip(noise(g,1.5)-1.9,0,2)*np.clip(.2+noise(g,P*.35),0,1);mot=noise(g,P*.045)
    save('trowel',(205,195,181),up(1+.026*cl+.030*np.clip(t,-2.2,2.2)+.010*np.clip(r,-2,3)+.012*mot-.05*pit)+.006*g.normal(0,1,(2*N,2*N)),up(cl*.6+t*.4),up(r+.16*mot-1.0*pit))
