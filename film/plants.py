"""Planting: the L-shaped bed by the front steps, the north side yard, the strip by the drive and the hedge seen from the dining room. Each plant is modelled once or twice and repeated."""
import math,random,numpy as np
from lib import *
LOTN=lambda x:6.5-(x+28)*.3487            # north lot line, s for a given x
LOTW=lambda s:-28+(s-6.5)*.3728           # west lot line, x for a given s
def materials(M):
    if 'g_box' in M.MD:return
    for n,c,r in(('box','#5b7f3c',.6),('box2','#4a6d33',.6),('fern','#659543',.6),('hakone','#7f9645',.55),('hakone2','#64803a',.55),('reed','#8a9c58',.7),('plume','#d8c195',.9),('heuch','#743043',.45),('heuch2','#8f4550',.45),('mondo','#25271f',.4),
                 ('hyd','#55803f',.55),('hyd2','#3f6334',.42),('cane','#7a6a48',.8),('cream','#ebe6d4',.75),('cream2','#f3efe4',.75),('lime','#c9d39c',.75),('petal','#f4f1e6',.7),('petal2','#eadfd6',.7),('lavl','#8b9b84',.8),('lavf','#8373b8',.8),('pineg','#44693d',.65),('pineg2','#567c48',.65),('bark2','#5a4334',.95),('barkl','#a58a72',.8),('hedge','#47693a',.65),('hedge2','#3a5a31',.65),('hosta','#7ea767',.45),
                 ('spruce','#7f9fa0',.7),('blush','#e58fb0',.7),('blush2','#d46c98',.7),('crape','#6c8f4c',.6),('peb','#43464a',.5),('turf','#46632f',.55),('turf2','#35502a',.55),('moss','#56662c',1),('moss2','#3f4c22',1),('mulch','#3d2c21',1)):M.add('g_'+n,c,r)
    M.add('g_rock','#4b4c4c',.82,grain=3,bump=5,bs=1.0)
U=lambda R,n:(lambda v:v/np.linalg.norm(v,axis=1,keepdims=True))(R.normal(size=(n,3)))
nz_=lambda v:v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-6)
def leaves(b,P,D,L,W,m,R,up=None,fold=.0):
    """one kite-shaped leaf at each point of P along D; up = wanted face normal"""
    n=len(P);D=nz_(D);side=np.cross(D,R.normal(size=(n,3)) if up is None else up);side=nz_(side);L=np.broadcast_to(np.asarray(L,float).reshape(-1,1),(n,1));W=np.broadcast_to(np.asarray(W,float).reshape(-1,1),(n,1));N=np.cross(side,D)
    V=np.stack([P,P+D*L*.45+side*W/2+N*fold*W,P+D*L,P+D*L*.45-side*W/2+N*fold*W],1).reshape(-1,3);b.mesh(V.tolist(),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)],m,False)
def blades(b,n,r0,L,spread,droop,w,m,R,seg=5):
    """arching grass blades from a clump"""
    a=R.uniform(0,6.283,n);r=r0*np.sqrt(R.uniform(0,1,n));l=L*R.uniform(.65,1.1,n);sp=spread*R.uniform(.35,1.1,n);V=[];F=[]
    for i in range(n):
        c,s=math.cos(a[i]),math.sin(a[i]);k=len(V)
        for j in range(seg+1):
            t=j/seg;q=r[i]+sp[i]*l[i]*t**1.5;z=l[i]*(t-droop*t**2.4);ww=w*(1-t)**.6/2+.002;V+=[(c*q-s*ww,s*q+c*ww,z),(c*q+s*ww,s*q-c*ww,z)]
        F+=[(k+2*j,k+2*j+1,k+2*j+3,k+2*j+2) for j in range(seg)]
    b.mesh(V,F,m,False)
def box(b,R,r=1.):          # clipped box ball
    n=3000;u=U(R,n);u=u[u[:,2]>-.55];n=len(u);P=u*r*R.uniform(.9,1.0,(n,1))+[0,0,r*.55]
    for k,m in enumerate(('g_box','g_box2')):q=slice(k,None,2);leaves(b,P[q],u[q]+.9*U(R,len(u[q])),.13,.085,m,R)
    b.ball(0,0,r*.55,r*.9,'g_box2',1,20)
def fern(b,R):
    for i in range(20):
        a=i*2.4+R.uniform(-.2,.2);L=R.uniform(1.25,1.9);tl=R.uniform(.5,1.1);t=np.linspace(.08,1,26);q=L*t*math.cos(tl*.6);z=L*(1.15*math.sin(tl)*t-.95*math.sin(tl)*t**2.3)+.05;c,s=math.cos(a),math.sin(a);P=np.stack([c*q,s*q,z],1);T=np.gradient(P,axis=0);sd=np.array([-s,c,0])
        ln=.36*np.sin(np.pi*np.clip(t*.93+.06,0,1))**.8+.03
        for g in(-1,1):leaves(b,P,sd*g+nz_(T)*.35,ln,.075,'g_fern',R,up=np.tile([0,0,1.],(26,1)))
def hakone(b,R):blades(b,260,.22,1.25,.95,.95,.05,'g_hakone',R);blades(b,120,.2,1.1,.8,.9,.045,'g_hakone2',R)
def reed(b,R):
    blades(b,200,.3,2.3,.34,.35,.04,'g_reed',R)
    for i in range(26):
        a=R.uniform(0,6.28);r=R.uniform(.05,.25);h=R.uniform(3.0,3.9);k=R.uniform(.02,.14);top=(math.cos(a)*(r+k*h),math.sin(a)*(r+k*h),h);b.tube([(math.cos(a)*r,-math.sin(a)*r,.1),(top[0],-top[1],h)],.008,'g_plume',4);t=R.uniform(0,1,46);P=np.array(top)+np.stack([R.normal(0,.02,46),R.normal(0,.02,46),-.85*t],1)
        leaves(b,P,np.stack([R.normal(0,.3,46),R.normal(0,.3,46),np.ones(46)],1),.14,.03,'g_plume',R)
def hydrangea(b,R):
    n=520;u=U(R,n);u[:,2]=abs(u[:,2]);P=u*[1.15,1.15,1.15]*R.uniform(.72,1,(n,1))+[0,0,.25];leaves(b,P,u+.5*U(R,n)-[0,0,.25],R.uniform(.3,.44,n),.26,'g_hyd',R,up=u+.3*U(R,n))
    for i in range(17):
        a=i*2.4;e=math.acos(1-(i+.5)/17*.78);d=np.array([math.sin(e)*math.cos(a),math.sin(e)*math.sin(a),math.cos(e)]);c=d*1.33+[0,0,.28];r=R.uniform(.25,.35);v=U(R,230);v=v[v@d>-.35];leaves(b,c+v*r*[1,1,.85],np.cross(v,U(R,len(v))),.10,.10,('g_petal','g_petal','g_petal2')[i%3],R,up=v)
        b.ball(c[0],-c[1],c[2],r*.82,'g_petal',.85,10)
def hydrangea_big(b,R):       # panicle hydrangea, 4 ft: dark leaves, arching canes, tapered cream-to-lime heads made of four-petal florets
    def floret(C,N,sz,m):
        n=len(C);N=nz_(N);u=nz_(np.cross(N,U(R,n)));v=np.cross(N,u)
        for d in(u,v,-u,-v):leaves(b,C,d+.12*N,sz,sz*.95,m,R,up=N)
    n=2300;u=U(R,n);u[:,2]=np.where(u[:,2]<-.5,-u[:,2],u[:,2]);P=u*[1.7,1.7,1.5]*R.uniform(.55,1,(n,1))+[0,0,1.65];P=P[P[:,2]>.2];n=len(P);d=P-[0,0,1.5];leaves(b,P,nz_(d)+.8*U(R,n)-[0,0,.45],R.uniform(.38,.58,n),.27,'g_hyd2',R,up=nz_(d)*.4+[0,0,1]+.4*U(R,n),fold=.14)
    for i in range(23):
        a=i*2.4+R.uniform(-.3,.3);e=math.acos(1-(i+.5)/23*.92);top=np.array([math.sin(e)*math.cos(a)*1.8,math.sin(e)*math.sin(a)*1.8,1.75+math.cos(e)*1.75+R.uniform(-.25,.3)])
        axis=nz_((np.array([math.sin(e)*math.cos(a)*.75,math.sin(e)*math.sin(a)*.75,math.cos(e)*.6+.55]))[None])[0];base=top-axis*.45;mid=base*[.4,.4,.7];b.tube([(q[0],-q[1],q[2]) for q in((0,0,.2),mid,base)],[.03,.018,.012],'g_cane',5)
        L=R.uniform(.72,.98);r0=R.uniform(.30,.40);k=170;s=R.uniform(0,1,k)**1.15;r=r0*(1-s)**.75+.045;ph=R.uniform(0,6.28,k);side=nz_(np.cross(axis,[0,0,1.] if abs(axis[2])<.95 else [1,0,0.])[None])[0];sd2=np.cross(axis,side);out=np.outer(np.cos(ph),side)+np.outer(np.sin(ph),sd2);C=base+np.outer(s*L,axis)+out*(r*R.uniform(.7,1.08,k))[:,None]
        m=np.where(s+R.normal(0,.12,k)>.72,2,np.where(R.uniform(0,1,k)<.25,1,0))
        for q,mm in enumerate(('g_cream','g_cream2','g_lime')):
            w=m==q
            if w.any():floret(C[w],out[w]+.45*axis+.3*U(R,w.sum()),.078,mm)
def heuchera(b,R,m='g_heuch'):
    n=95;a=R.uniform(0,6.28,n);r=.75*np.sqrt(R.uniform(.02,1,n));P=np.stack([np.cos(a)*r,np.sin(a)*r,.42*(1-(r/.9)**2)+R.uniform(.05,.18,n)],1);d=np.stack([np.cos(a),np.sin(a),R.uniform(-.35,.1,n)],1);leaves(b,P,d,R.uniform(.24,.36,n),.32,m,R,up=np.tile([0,0,1.],(n,1))+.3*U(R,n),fold=.12)
def hosta(b,R):
    n=46;a=np.arange(n)*2.4;q=np.sqrt(np.arange(n)/n);P=np.stack([np.cos(a)*.35*q,np.sin(a)*.35*q,.75-.55*q],1);leaves(b,P,np.stack([np.cos(a),np.sin(a),.35-.8*q],1),R.uniform(.6,.95,n),.46,'g_hosta',R,up=np.tile([0,0,1.],(n,1)),fold=.12)
def turf(b,R):blades(b,190,.34,.72,.75,.85,.036,'g_turf',R,4);blades(b,70,.3,.6,.7,.8,.032,'g_turf2',R,4)
def mondo(b,R):blades(b,150,.28,.62,.8,.7,.03,'g_mondo',R,4)
def lavender(b,R):
    blades(b,170,.3,.95,.55,.25,.035,'g_lavl',R,3)
    for i in range(46):
        a=R.uniform(0,6.28);r=R.uniform(.05,.28);h=R.uniform(1.25,1.7);k=R.uniform(.1,.42);e=np.array([math.cos(a)*(r+k*h),math.sin(a)*(r+k*h),h]);b.tube([(math.cos(a)*r,-math.sin(a)*r,.3),(e[0],-e[1],h)],.007,'g_lavl',4);t=R.uniform(0,1,22);leaves(b,e-np.outer(t,[.05,.05,.42]),U(R,22)+[0,0,.5],.075,.05,'g_lavf',R)
def tuft(b,c,rx,rz,n,R,L=.34,ms=('g_pineg','g_pineg2')):      # cloud of needles, flat below
    u=U(R,n);u[:,2]=np.where(u[:,2]<0,u[:,2]*.25,u[:,2]);P=np.array(c)+u*[rx,rx,rz]*R.uniform(.55,1,(n,1))
    for k,m in enumerate(ms):q=slice(k,None,2);leaves(b,P[q],u[q]*[.8,.8,.6]+[0,0,.75]+.55*U(R,len(u[q])),L,.028,m,R)
def cloudpine(b,R,H=6.3):
    """niwaki black pine: a leaning, curving trunk and flat pads of needles"""
    sp=lambda t:np.array([1.15*math.sin(t*3.6)*(1-.35*t)+.25*t,.55*math.sin(t*2.7+1.1)-.49,H*t]);T=[sp(i/22) for i in range(23)];b.tube([(p[0],-p[1],p[2]) for p in T],[.25*(1-.78*i/22)+.03*math.sin(i*2.1) for i in range(23)],'g_bark2',12)
    for t,a,l,r in((.30,2.7,2.0,1.15),(.40,-.35,2.3,1.25),(.53,3.6,1.7,1.0),(.63,1.1,1.5,.95),(.72,-.9,1.6,.95),(.84,2.6,1.05,.8),(1.0,0,0,1.0)):
        p=sp(t);e=p+[l*math.cos(a),l*math.sin(a)*.8,.28 if l else .1]
        if l:
            mid=(p+e)/2+[0,0,-.12];b.tube([(q[0],-q[1],q[2]) for q in(p,mid,e)],[.10,.075,.04],'g_bark2',8)
            for g in(-.6,.6):f=e+[r*.55*math.cos(a+g),r*.55*math.sin(a+g),.08];b.tube([(q[0],-q[1],q[2]) for q in(mid,f)],[.05,.02],'g_bark2',6)
        for dx,dy,dz,k in((0,0,.14,.66),*((.62*math.cos(q+a)*R.uniform(.75,1.15),.55*math.sin(q+a)*R.uniform(.75,1.15),R.uniform(-.1,.08),R.uniform(.36,.5)) for q in(0,1.2,2.5,3.8,5.1))):tuft(b,e+np.array([dx*r,dy*r,dz]),r*k,.62*k+.06,1300 if k>.6 else 800,R,.24)
def maple_low(b,R):         # weeping laceleaf maple, option B
    b.tube([(0,0,0),(.2,.1,.9),(-.1,.25,1.8),(.15,.1,2.7)],[.2,.17,.13,.08],'g_bark2',10)
    for i in range(46):
        a=i*2.4;L=R.uniform(1.3,2.7);h0=R.uniform(2.3,3.5);t=np.linspace(0,1,9);q=L*t;z=h0+.55*t-1.5*(L/2.5)*t**2.4;P=np.stack([np.cos(a)*q,np.sin(a)*q,z],1);b.tube([(p[0],-p[1],p[2]) for p in P],[.04*(1-.9*k) for k in t],'g_bark2',5);n=300;k=R.uniform(.25,1,n);C=np.stack([np.interp(k,t,P[:,j]) for j in range(3)],1)+R.normal(0,.16,(n,3));leaves(b,C,np.stack([np.cos(a)*.5+R.normal(0,.4,n),np.sin(a)*.5+R.normal(0,.4,n),-.5+R.normal(0,.2,n)],1),.27,.05,('g_mapr','g_mapr2')[i%2],R)
def maple_tall(b,R):        # multi-stem upright Japanese maple: slim pale trunks, flat floating layers of crimson palmate leaves
    def palm(C,sz,m):
        n=len(C);u=nz_(R.normal(size=(n,3))*[1,1,.25]);up=nz_(np.array([0,0,1.])+.55*R.normal(size=(n,3)));v=nz_(np.cross(up,u))
        for ang,k in((0,1.),(.95,.86),(-.95,.86),(1.95,.6),(-1.95,.6)):leaves(b,C,u*math.cos(ang)+v*math.sin(ang),sz*k,sz*k*.3,m,R,up=up)
    for dx,dy,H,l in((-.25,0,6.6,(-.9,.2)),(.15,.15,7.4,(.35,-.15)),(.2,-.2,5.4,(1.25,.35))):
        t=np.linspace(0,1,10);P=np.stack([dx+l[0]*t**1.5+.18*np.sin(t*5+dx*9),dy+l[1]*t**1.5,H*t],1);b.tube([(p[0],-p[1],p[2]) for p in P],[.13*(1-.7*k)+.012 for k in t],'g_barkl',9)
        for k,(h,rad) in enumerate(((.55,1.0),(.70,1.15),(.86,1.0),(1.0,.8))):
            p=np.array([np.interp(h,t,P[:,j]) for j in range(3)]);a=k*2.4+dx*7;e=p+[math.cos(a)*rad*.7,math.sin(a)*rad*.7,.25] if h<.99 else p+[0,0,.1]
            b.tube([(q[0],-q[1],q[2]) for q in(p,(p+e)/2+[0,0,.12],e)],[.045,.028,.01],'g_barkl',6)
            for j in range(4):
                c=e+[R.uniform(-.6,.6)*rad,R.uniform(-.6,.6)*rad,R.uniform(-.18,.14)];n=190;u=U(R,n);C=c+u*[rad*.78,rad*.78,.2]*R.uniform(.3,1,(n,1))**.5;C[:,2]-=.18*((C[:,0]-c[0])**2+(C[:,1]-c[1])**2)
                palm(C,.2,('g_mapr','g_mapr2','g_mapr','g_mapr3')[(j+k)%4])
def dogwood(b,R):            # one broad red twig dogwood in winter: crooked stems arching outwards, forking three times
    def limb(p,d,L,r,lv):
        P=[p];d=d/np.linalg.norm(d);n=7
        for i in range(n):
            d=d+R.normal(0,.17,3)+[0,0,.07 if lv else .02];d=d/np.linalg.norm(d);P.append(P[-1]+d*L/n)
        b.tube([(v[0],-v[1],v[2]) for v in P],list(np.linspace(r,r*.5,n+1)),'g_twig' if lv<2 else 'g_twig2',7 if lv==0 else 5)
        if lv<3:
            for k in range((5,4,3)[lv]):
                j=int(R.randint(2,n+1));q=d*.5+R.normal(0,.75,3)+[0,0,.35];out=P[j][:2]/(np.linalg.norm(P[j][:2])+.3);limb(P[j],q+[out[0]*.5,out[1]*.5,0],L*R.uniform(.45,.68),r*.48,lv+1)
    for i in range(11):
        a=i*2.4+R.uniform(-.3,.3);e=R.uniform(.35,1.25);limb(np.array([math.cos(a)*.2,math.sin(a)*.2,0.]),np.array([math.cos(a)*math.sin(e),math.sin(a)*math.sin(e),math.cos(e)]),R.uniform(3.0,4.1),.11,0)
def pebble(b,R):             # water-worn dark grey stone, smooth and rounded
    w=1.7*R.uniform(.9,1.15);d=1.25*R.uniform(.85,1.15);h=.95*R.uniform(.85,1.2)
    b.sup(0,0,h*.36,w,d,h,'g_peb',1,1,0,(R.uniform(-.12,.12),R.uniform(-.12,.12)),32,18)
def column(b,R,H=7.2,r=.95,ms=('g_hedge','g_hedge2')):     # upright evergreen of the screen
    n=5200;z=R.uniform(0,1,n)**.9;a=R.uniform(0,6.283,n);w=r*np.minimum(1,(1-z)*2.6+.05)**.6*(.82+.18*np.minimum(1,z*6));q=w*R.uniform(.82,1.04,n);P=np.stack([np.cos(a)*q,np.sin(a)*q,z*H+.1],1);d=np.stack([np.cos(a)*.6,np.sin(a)*.6,np.ones(n)*.9],1)+.35*U(R,n)
    for k,m in enumerate(ms):s=slice(k,None,2);leaves(b,P[s],d[s],.24,.11,m,R)
    b.lathe(0,0,.1,[(.0001,0),(r*.75,0),(r*.84,H*.5),(r*.55,H*.8),(.0001,H*.96)],ms[1],16)
def conifer(b,R,H=7,r=2.3,ms=('g_spruce','g_spruce')):
    b.tube([(0,0,0),(0,0,H*.97)],[.16,.02],'g_bark2',8)
    for i in range(150):
        u=(i+.5)/150;h=.35+(H-.5)*(1-(1-u)**.6);l=r*(1-h/H)+.12;a=i*2.4;t=R.uniform(.12,1,110);P=np.stack([np.cos(a)*l*t,np.sin(a)*l*t,h+.1*l*t-.16*l*t**2],1)+R.normal(0,.05*l**.5,(110,3))*[1,1,.45];leaves(b,P,np.stack([np.cos(a)+R.normal(0,.8,110),np.sin(a)+R.normal(0,.8,110),R.uniform(-.1,.6,110)],1),.2,.045,ms[i%2],R)
def tree(b,R,H=11,r=3.6,leaf='g_crape',bloom=('g_blush','g_blush2'),nb=70,stems=4,vase=.5):
    """multi-stem small tree, vase shaped, with leaves and blossom at the ends of the branches"""
    tips=[]
    for s in range(stems):
        a=s*6.283/stems+R.uniform(-.3,.3);p0=np.array([.18*math.cos(a),.18*math.sin(a),0]);top=np.array([math.cos(a)*r*.48,math.sin(a)*r*.48,H*.68]);mid=p0*.6+top*[.35,.35,.5];b.tube([(q[0],-q[1],q[2]) for q in(p0,mid,top)],[.13,.10,.045],'g_barkl',8)
        for k in range(9):
            t=R.uniform(.45,1);q=(1-t)**2*p0+2*t*(1-t)*mid+t*t*top;aa=a+R.uniform(-1.5,1.5);e=q+[math.cos(aa)*r*R.uniform(.25,.55),math.sin(aa)*r*R.uniform(.25,.55),H*R.uniform(.08,.3)];b.tube([(v[0],-v[1],v[2]) for v in(q,(q+e)/2+[0,0,.15],e)],[.045,.03,.012],'g_barkl',5);tips.append(e)
    for e in tips:n=150;v=U(R,n);leaves(b,e+v*[1.15,1.15,.85]*R.uniform(.25,1,(n,1))**.5,v+U(R,n)*.7-[0,0,.2],.3,.17,leaf,R)
    for i in range(nb):e=tips[i%len(tips)];v=U(R,1)[0];v[2]=abs(v[2]);c=e+v*[1.1,1.1,.9];n=34;w=U(R,n);leaves(b,c+w*[.17,.17,.28],w,.14,.12,bloom[i%len(bloom)],R)
def standing(b,R):rock(b,R,1.5,1.05,2.4)
def moss(b,R):                # soft cushions: overlapping low domes under a fine pile
    for dx,dy,w,h in((0,0,1.9,.55),(.75,.3,1.2,.38),(-.6,-.45,1.1,.32),(-.45,.55,.8,.26)):
        n=int(1500*w);u=U(R,n);u[:,2]=abs(u[:,2]);P=u*[w/2,w*.42,h]+[dx,dy,0];leaves(b,P,u+.7*U(R,n),.085,.05,'g_moss',R);b.sup(dx,-dy,h*.25,w*.96,w*.8,h*1.4,'g_moss2',.9,.9,0,(0,0),20,10)
def rock(b,R,w=1.5,d=1.1,h=.9,m='g_rock'):
    n,k=22,13;V=[];ph=R.uniform(0,6.28,8);cut=R.normal(size=(9,3));cut=cut/np.linalg.norm(cut,axis=1,keepdims=True);cd=R.uniform(.72,.9,9)
    for j in range(k):
        f=-math.pi/2+math.pi*j/(k-1)
        for i in range(n):
            a=2*math.pi*i/n;q=1+.13*math.sin(2*a+ph[0]+f)+.09*math.sin(3*a+ph[1]-2*f)+.06*math.sin(5*a+4*f+ph[2]);c=abs(math.cos(f))**.7;v=np.array([q*c*math.cos(a),q*c*math.sin(a),q*math.sin(f)])
            for nn,dd in zip(cut,cd):v=v-nn*max(0.,float(v@nn-dd))          # sheared faces
            V.append((w/2*v[0],d/2*v[1],h*.38+h/2*v[2]))
    b.mesh(V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)],m,m!='g_rock')
def stamp(g,q,x,s,z,k,rot=0):
    """copy plant q into builder g at x, s, z"""
    c,d=math.cos(rot),math.sin(rot);n=len(g.v);g.v+=[((v[0]*c-v[1]*d)*k+x,(v[0]*d+v[1]*c)*k-s,v[2]*k+z) for v in q.v];g.f+=[tuple(i+n for i in f) for f in q.f];g.uv+=q.uv;g.smooth+=q.smooth;mp=[g.slot(m[0]) for m in q.ms];g.mi+=[mp[i] for i in q.mi]
KIND=dict(box=box,fern=fern,hakone=hakone,reed=reed,hyd=hydrangea,hydL=hydrangea_big,heuch=heuchera,hosta=hosta,mondo=mondo,lav=lavender,cloudpine=cloudpine,pebble=pebble,maple=maple_low,dogwood=dogwood,mapleT=maple_tall,column=column,spruce=conifer,crape=tree,turf=turf,rock=rock,stand=standing,moss=moss)
HARD={'pebble','rock','stand','moss','dogwood'}
# the L-shaped bed: x, s, kind, size. Tall at the wall, low and trailing at the edge; nothing above 3 ft in the north leg, where the camera passes
# three things only: red twig dogwood, a solid carpet of one dark green grass, dark stones. The carpet fills the L to its edges
ROCKS=[(x,s,'pebble',z) for x,s,z in(
 (49.4,5.6,1.7),(51.0,6.6,1.15),(48.2,6.9,.9),(50.9,5.0,.7),(52.3,6.9,.6),
 (52.6,2.6,1.55),(53.5,4.2,1.0),(51.7,1.3,.75),
 (44.2,6.4,1.35),(45.6,7.1,.85),(43.8,4.9,.65),
 (52.4,-1.9,1.3),(53.5,-.7,.8),(52.0,-3.0,.65))]
def carpet():
    R=np.random.RandomState(3);L=[]
    for x0,x1,s0,s1 in((43.15,54.4,1.05,8.15),(51.25,54.4,-3.45,1.05)):
        for i,x in enumerate(np.arange(x0,x1+.01,.62)):
            for s in np.arange(s0+.31*(i%2),s1+.01,.62):
                if all(math.hypot(x-a,s-c)>.62*z for a,c,_,z in ROCKS):L.append((x+R.uniform(-.1,.1),s+R.uniform(-.1,.1),'turf',R.uniform(.85,1.1)))
    return L
BED=[(46.6,3.4,'cloudpine',1.0),*ROCKS,*carpet()]
def place(R,green):
    """everything outside the L bed: [(x,s,kind,size)]"""
    L=[]
    for i in range(25):x=48.2-2.75*i;L.append((x,LOTN(x)+1.5,'column',R.uniform(.92,1.06)))      # screen along the north fence
    for i in range(24):s=10+2.75*i;L.append((LOTW(s)+1.7,s,'column',R.uniform(.9,1.05)))          # and the west one, behind the dining room windows
    L+=[(32.5,-10.6,'crape',1.0),(44.6,-15.0,'cloudpine',1.05),(58.7,67.0,'spruce',.95)]          # nos. 14, 15 and 2 of the architect's tree list
    near=lambda x,s,d:all(math.hypot(x-a,s-c)>d*(.6+.4*k) if kd!='column' else math.hypot(x-a,s-c)>1.7 for a,c,kd,k in L)
    back=('hyd','reed','hyd','fern','reed');mid=('hyd','fern','box','lav','hosta','fern');low=('hakone','heuch','hakone','mondo','lav','hosta')
    for d0,d1,ks,gap,n in((3.0,4.6,back,2.4,420),(4.6,7.5,mid,1.55,700),(5.5,13.5,low,1.25,1500)):
        for _ in range(n):
            x=R.uniform(-16,49);s=LOTN(x)+R.uniform(d0,d1)
            if s>-3.2 and x>18 or not green(x,s,.55) or not near(x,s,gap):continue
            # drifts: the same plant in groups, and the low layer only near the path
            if ks is low and green(x,s,2.0) and R.random()<.55:continue
            kd=ks[int((x*.23+s*.11+40)*1.0+R.uniform(0,.5))%len(ks)];L.append((x,s,kd,R.uniform(.82,1.1)*(1.5 if kd=='hyd' else 1)))
    for x,s,k in((40.5,-11.4,1.5),(28.6,-8.2,1.1),(16,-4.2,1.3)):L.append((x,s,'rock',k))
    for x,s,k,z in(*[(52.3+3.35*i,31.1,'hydL',(.98,1.05,.94)[i%3]) for i in range(8)],
                   (52.5,66.4,'fern',1),(54.8,67.6,'hyd',.9),(62.4,66.2,'hakone',1),(55.8,65.9,'hakone',.9),(64.6,66.6,'box',.8)):L.append((x,s,k,z))
    return L
def build(M,parent,z0,hg,green,opt='A'):
    """returns [(object, x)]; z0 is the soil of the L bed, hg(x,s) the ground elsewhere"""
    materials(M)
    M.add('g_mapr','#a8241c',.45);M.add('g_mapr2','#77151b',.45);M.add('g_mapr3','#c83c22',.45)
    M.add('g_twig','#6e2b27',.62);M.add('g_twig2','#86382e',.62)
    R=np.random.RandomState(5);bed=[(x,s,('dogwood' if k=='cloudpine' else k),z) for x,s,k,z in BED];todo=[(*q,z0) for q in bed]+[(*q,None) for q in place(R,green)];me={};out=[]
    for x,s,k,z,zz in todo:
        v=(k,int(R.randint(2)) if k in('turf','fern','hyd','hydL','box','rock','column') else 0)
        if v not in me:
            b=B(M,1 if k in HARD else 2);KIND[k](b,np.random.RandomState(hash_(v)));o=b.obj('gdn_'+k,(0,0,0));me[v]=o.data;bpy.data.objects.remove(o)
        o=bpy.data.objects.new('gdn_'+k,me[v]);bpy.context.collection.objects.link(o);o.parent=parent;o.location=(x,-s,(hg(x,s) if zz is None else zz)-.03);o.rotation_euler=(0,0,0 if k in('cloudpine','maple','mapleT','dogwood') and zz else R.uniform(0,6.28));out.append((o,x,z))
    return out
hash_=lambda v:sum(ord(c)*(i+3) for i,c in enumerate(v[0]))+v[1]*101
