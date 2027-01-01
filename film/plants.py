"""Planting: the L-shaped bed by the front steps, the north side yard, the strip by the drive and the hedge seen from the dining room. Each plant is modelled once or twice and repeated."""
import math,random,numpy as np
from lib import *
LOTN=lambda x:6.5-(x+28)*.3487            # north lot line, s for a given x
LOTW=lambda s:-28+(s-6.5)*.3728           # west lot line, x for a given s
def materials(M):
    for n,c,r in(('box','#5b7f3c',.6),('box2','#4a6d33',.6),('fern','#659543',.6),('hakone','#7f9645',.55),('hakone2','#64803a',.55),('reed','#8a9c58',.7),('plume','#d8c195',.9),('heuch','#743043',.45),('heuch2','#8f4550',.45),('mondo','#25271f',.4),
                 ('hyd','#55803f',.55),('petal','#f4f1e6',.7),('petal2','#eadfd6',.7),('lavl','#8b9b84',.8),('lavf','#8373b8',.8),('pineg','#44693d',.65),('pineg2','#567c48',.65),('bark2','#5a4334',.95),('barkl','#a58a72',.8),('hedge','#47693a',.65),('hedge2','#3a5a31',.65),('hosta','#7ea767',.45),
                 ('spruce','#7f9fa0',.7),('blush','#e58fb0',.7),('blush2','#d46c98',.7),('crape','#6c8f4c',.6),('moss','#78893d',1),('mulch','#3d2c21',1)):M.add('g_'+n,c,r)
    M.add('g_rock','#55575a',.8,grain=5,bump=7,bs=.5)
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
def heuchera(b,R,m='g_heuch'):
    n=95;a=R.uniform(0,6.28,n);r=.75*np.sqrt(R.uniform(.02,1,n));P=np.stack([np.cos(a)*r,np.sin(a)*r,.42*(1-(r/.9)**2)+R.uniform(.05,.18,n)],1);d=np.stack([np.cos(a),np.sin(a),R.uniform(-.35,.1,n)],1);leaves(b,P,d,R.uniform(.24,.36,n),.32,m,R,up=np.tile([0,0,1.],(n,1))+.3*U(R,n),fold=.12)
def hosta(b,R):
    n=46;a=np.arange(n)*2.4;q=np.sqrt(np.arange(n)/n);P=np.stack([np.cos(a)*.35*q,np.sin(a)*.35*q,.75-.55*q],1);leaves(b,P,np.stack([np.cos(a),np.sin(a),.35-.8*q],1),R.uniform(.6,.95,n),.46,'g_hosta',R,up=np.tile([0,0,1.],(n,1)),fold=.12)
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
def rock(b,R,w=1.5,d=1.1,h=.9):
    n,k=22,13;V=[];ph=R.uniform(0,6.28,8)
    for j in range(k):
        f=-math.pi/2+math.pi*j/(k-1)
        for i in range(n):a=2*math.pi*i/n;q=1+.13*math.sin(2*a+ph[0]+f)+.09*math.sin(3*a+ph[1]-2*f)+.06*math.sin(5*a+4*f+ph[2]);c=abs(math.cos(f))**.7;V.append((w/2*q*c*math.copysign(abs(math.cos(a))**.8,math.cos(a)),d/2*q*c*math.copysign(abs(math.sin(a))**.8,math.sin(a)),h*.38+h/2*q*math.copysign(abs(math.sin(f))**.75,math.sin(f))))
    b.mesh(V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)],'g_rock',True)
KIND=dict(box=box,fern=fern,hakone=hakone,reed=reed,hyd=hydrangea,heuch=heuchera,hosta=hosta,mondo=mondo,lav=lavender,cloudpine=cloudpine,maple=maple_low,column=column,spruce=conifer,crape=tree,rock=rock)
HARD={'rock'}
# the L-shaped bed: x, s, kind, size. Tall at the wall, low and trailing at the edge; nothing above 3 ft in the north leg, where the camera passes
BED=[(45.6,2.7,'cloudpine',1.0),
 (43.5,5.4,'hyd',1.0),(48.6,1.5,'hyd',.95),(51.0,1.3,'hyd',.85),(43.4,1.3,'fern',1.15),(47.3,4.2,'fern',.95),(49.9,3.0,'fern',.9),
 (48.1,6.0,'rock',1.5),(46.7,6.6,'rock',.85),(52.6,-1.2,'rock',1.1),
 (50.2,5.2,'box',1.12),(51.9,4.0,'box',.78),(45.0,6.3,'box',.8),(52.2,1.7,'box',.62),(52.0,-3.3,'box',.85),(53.4,-2.9,'box',.55),
 (51.5,6.6,'heuch',.95),(49.2,7.0,'heuch',.8),(53.3,2.9,'heuch',.95),(51.2,-.2,'heuch',.8),(46.0,7.2,'mondo',1.1),(47.6,7.3,'mondo',1.2),(52.9,5.2,'mondo',1.2),(53.9,.9,'mondo',1.1),(51.1,-1.9,'mondo',1.1),
 *[(x,7.35,'hakone',.72+.1*(i%3)) for i,x in enumerate((43.6,44.7,45.7,48.7,49.8,50.9,52.0,53.1))],*[(54.15,s,'hakone',.72+.1*(i%3)) for i,s in enumerate((6.9,5.8,4.7,3.6,-.2,-1.3,-2.4,-3.5,-4.2))],(52.3,.4,'heuch',.8),(50.4,6.2,'heuch',.8),(47.0,2.4,'mondo',1.2),(49.4,4.1,'mondo',1.2),(44.4,3.6,'mondo',1.2),(45.2,4.9,'mondo',1.3),(51.6,5.4,'fern',.6),(52.6,3.9,'heuch',.8)]
def place(R,green):
    """everything outside the L bed: [(x,s,kind,size)]"""
    L=[]
    for i in range(25):x=48.2-2.75*i;L.append((x,LOTN(x)+1.5,'column',R.uniform(.92,1.06)))      # screen along the north fence
    for i in range(24):s=10+2.75*i;L.append((LOTW(s)+1.7,s,'column',R.uniform(.9,1.05)))          # and the west one, behind the dining room windows
    L+=[(32.5,-10.6,'crape',1.0),(44.6,-15.0,'cloudpine',1.05),(58.7,67.0,'spruce',.95)]          # nos. 14, 15 and 2 of the architect's tree list
    near=lambda x,s,d:all(math.hypot(x-a,s-c)>d*(.6+.4*k) if kd!='column' else math.hypot(x-a,s-c)>1.7 for a,c,kd,k in L)
    back=('hyd','reed','hyd','fern','reed');mid=('hyd','fern','box','lav','hosta','fern');low=('hakone','heuch','hakone','mondo','lav','hosta')
    for d0,d1,ks,gap,n in((3.0,4.6,back,2.0,420),(4.6,7.5,mid,1.55,700),(5.5,13.5,low,1.25,1500)):
        for _ in range(n):
            x=R.uniform(-16,49);s=LOTN(x)+R.uniform(d0,d1)
            if s>-3.2 and x>18 or not green(x,s,.55) or not near(x,s,gap):continue
            # drifts: the same plant in groups, and the low layer only near the path
            if ks is low and green(x,s,2.0) and R.random()<.55:continue
            L.append((x,s,ks[int((x*.23+s*.11+40)*1.0+R.uniform(0,.5))%len(ks)],R.uniform(.82,1.1)))
    for x,s,k in((40.5,-11.4,1.5),(28.6,-8.2,1.1),(16,-4.2,1.3)):L.append((x,s,'rock',k))
    for x,s,k,z in(*[(51.9+2.02*i,30.95,'hyd',.93+.05*(i%3)) for i in range(13)],
                   (52.5,66.4,'fern',1),(54.8,67.6,'hyd',.9),(62.4,66.2,'hakone',1),(55.8,65.9,'hakone',.9),(64.6,66.6,'box',.8)):L.append((x,s,k,z))
    return L
def build(M,parent,z0,hg,green,opt='A'):
    """returns [(object, x)]; z0 is the soil of the L bed, hg(x,s) the ground elsewhere"""
    materials(M)
    if opt=='B':M.add('g_mapr','#a5301f',.5);M.add('g_mapr2','#7e2320',.5)
    R=np.random.RandomState(5);bed=[(x,s,('maple' if k=='cloudpine' else k),z) for x,s,k,z in BED] if opt=='B' else BED;todo=[(*q,z0) for q in bed]+[(*q,None) for q in place(R,green)];me={};out=[]
    for x,s,k,z,zz in todo:
        v=(k,int(R.randint(2)) if k in('fern','hyd','box','rock','column') else 0)
        if v not in me:
            b=B(M,1 if k in HARD else 2);KIND[k](b,np.random.RandomState(hash_(v)));o=b.obj('gdn_'+k,(0,0,0));me[v]=o.data;bpy.data.objects.remove(o)
        o=bpy.data.objects.new('gdn_'+k,me[v]);bpy.context.collection.objects.link(o);o.parent=parent;o.location=(x,-s,(hg(x,s) if zz is None else zz)-.03);o.rotation_euler=(0,0,0 if k in('cloudpine','maple') and zz else R.uniform(0,6.28));out.append((o,x,z))
    return out
hash_=lambda v:sum(ord(c)*(i+3) for i,c in enumerate(v[0]))+v[1]*101
