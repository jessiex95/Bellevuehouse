# Bloom, gentle contrast, vignette and grain, then encode. usage: python post.py <framesdir> <out.mp4> <last> [step] [width]
import sys,os,subprocess,timing,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
from concurrent.futures import ProcessPoolExecutor
d,out,last=sys.argv[1],sys.argv[2],int(sys.argv[3]);step=int(sys.argv[4]) if len(sys.argv)>4 else 1;W=int(sys.argv[5]) if len(sys.argv)>5 else 1920;H=W*9//16
yy,xx=np.mgrid[0:H,0:W];R=((xx/W-.5)**2+((yy/H-.5)*.7)**2);VIG=(1-.55*R)[...,None].astype(np.float32)
# closing: the lamp over the plan goes down and the rooms on the sheet light up one after another, then black. Boxes in the 900 x 506 closing still: start mark, warmth, x0,y0,x1,y1...
ROOMS=[(0,1.,(489,182,565,250)),(7,.9,(346,224,482,298)),(13,1.,(374,296,484,415)),(13,1.,(391,408,484,446)),(18,1.,(478,296,566,458)),(22,.85,(487,252,566,297)),(25,.6,(373,198,481,222)),(28,.8,(403,140,442,196)),(28,.7,(373,153,402,196)),(36,.7,(307,154,346,180)),(31,.8,(443,140,488,196)),(34,.8,(347,153,370,222)),(37,.9,(306,81,371,152)),(41,1.,(373,43,468,138)),(45,.85,(470,43,518,138))]
MASK=[]
def lights_out(a,k0):
    s3=lambda v:(lambda u:u*u*(3-2*u))(min(1,max(0,v)))
    if not MASK:
        X,Y=xx*900/W,yy*506/H
        for t0,w,(x0,y0,x1,y1) in ROOMS:
            e=np.clip(np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))/2.2+.5,0,1);cx,cy=(x0+x1)/2,(y0+y1)/2;r=np.hypot((X-cx)/(x1-x0),(Y-cy)/(y1-y0));MASK.append((t0,w,(e*(1.08-.42*np.clip(r,0,1))).astype(np.float32)))
    dim=s3((k0-1172)/40);glow=np.zeros((H,W),np.float32)
    for t0,w,m in MASK:glow=np.maximum(glow,m*w*s3((k0-1190-t0*.85)/9))          # touching rooms join without a seam
    spill=G(glow,W*.010)*.12+G(glow,W*.05)*.16;ink=np.clip(a.mean(2,keepdims=True),0,1)**2.2
    night=a*np.array([.13,.135,.165],np.float32);lit=ink*((glow*.80+spill)[...,None]*np.array([.98,.66,.34],np.float32))
    return np.clip((a*(1-dim)+night*dim+lit*(.35+.65*dim)),0,1)*(1-s3((k0-1268)/32))**1.4
def one(f):
    k0=24*timing.T(f/24)                            # marks below are in choreography frames (timing.py)
    g=max(f,24//step*step) if f<24 else min(f,timing.END_MOVE//step*step)          # opening and closing holds are stills
    im=Image.open(f'{d}/{g:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS);a=np.asarray(im,np.float32)/255
    lum=a.max(2,keepdims=True);hot=a*np.clip((lum-.80)/.2,0,1)**1.5;s=W/1920;n=min(1,max(0,(k0-468)/48))              # bloom comes up with the night
    glow=sum(k*np.stack([G(hot[...,c],r*s) for c in range(3)],-1) for r,k in((5,.35),(22,.45),(80,.55)))*np.array([1,.82,.6],np.float32)*(.12+.68*n)
    a=1-(1-a)*(1-np.clip(glow,0,1));u=a-G(a,(1.2*s,1.2*s,0));a=a+.35*u
    k=max(1-min(1,max(0,(k0-60)/50)),.8*min(1,max(0,(k0-1085)/55)));L=a@np.array([.3,.59,.11],np.float32);L=np.maximum(L,1e-3)[...,None];c=np.clip((a*.55+L*.45)/L*np.interp(L,(0,.10,.20,.34,.60,.86),(0,.10,.225,.36,.64,.985)),0,1).astype(np.float32);a=a*(1-k)+c*k           # white sheet and crisp ink, while the black stone keeps its veins
    a=np.clip(a*VIG,0,1);a=a+.10*(a*a*(3-2*a)-a);a=a+np.random.default_rng(f).normal(0,.0065,(H,W,1)).astype(np.float32)
    if k0>1160:a=lights_out(a,k0)
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(24/step),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with ProcessPoolExecutor(2) as ex:
        for b in ex.map(one,range(0,last+1,step)):p.stdin.write(b)
    p.stdin.close();sys.exit(p.wait())
