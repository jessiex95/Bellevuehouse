# Structural frame, after the 2nd floor / 3rd floor / roof deck framing plans: studs per wall, engineered joists, steel where the plans call for it.
import math
from lib import *
GX=lambda px:(px-131)/18.9-.25
GS=lambda py:(py-301)/18.9-.32
# (name, x0,s0, x1,s1, depth, flange) in plan pixels; steel in the floor over the main level
STEEL3=[('W12x65',478,367,1069,367,1.01,1.0),('W12x35',478,310,478,430,1.04,.55),('C12x30',388,850,388,1192,1.0,.27),('C12x30',386,1194,480,1194,1.0,.27),('W12x53',390,1076,855,1076,1.0,.83),('W12x35',855,1076,1060,1076,1.04,.55),
        ('W10x68',896,1080,896,1527,.87,.84),('W12x65',1069,1076,1069,1564,1.01,1.0),('W10x45',540,1432,893,1432,.84,.67),('W10x26',809,1436,809,1565,.86,.48),('W10x26',809,1527,1069,1527,.86,.48),('W10x26',815,1564,1069,1564,.86,.48)]
HSS1=[(913,367),(391,846),(479,1076),(854,1076),(1059,1076),(809,1527),(1060,1562)]
WOOD1=[(1050,724),(391,1076),(538,1432),(538,1527),(274,568),(274,740),(819,771),(819,940)]
STEELR=[('W12x65',391,846,1069,846,1.01,1.0)]
HSS2=[(391,846),(903,846)];WOOD2=[(1069,370),(391,1076),(1069,846),(1069,1432),(159,516)]
def bar(b,x0,s0,x1,s1,z,w,h,m):L=math.hypot(x1-x0,s1-s0);b.box((x0+x1)/2,(s0+s1)/2,z,L,w,h,m,math.atan2(s1-s0,x1-x0))
def wall(b,p,z0,z1,rnd):
    P=p['p'];e=[(math.dist(P[i],P[(i+1)%4]),i) for i in range(4)];L,i=max(e);a,c=P[i],P[(i+1)%4];d=P[(i+2)%4];T=math.dist(c,d);ux,us=(c[0]-a[0])/L,(c[1]-a[1])/L;vx,vs=(d[0]-c[0])/T,(d[1]-c[1])/T
    H=z1-z0;w=min(T*.96,.46);X=lambda u:(a[0]+ux*u+vx*T/2,a[1]+us*u+vs*T/2);rot=math.atan2(us,ux);m=lambda:rnd.choice(('fir1','fir2','fir3'));t=.125
    def run(z,h):q0,q1=X(0),X(L);bar(b,*q0,*q1,z,w,h,m())
    if H<.5:run(z0,H);return
    if L<.55:
        for k in range(max(1,int(L/t))):q=X(min(L-t/2,t/2+k*t));b.box(*q,z0,t*.94,w,H,m(),rot)
        return
    run(z0,t);run(z1-t,t);top=z1-t
    if H>3:run(z1-2*t-.01,t);top-=t+.01
    elif z0>168+0 and H<2.4:h=min(.62,H-.3);run(z0+t,h);b_=z0+t+h
    lo=z0+t+(min(.62,H-.3) if (z0>168 and H<2.4) else 0)
    if top-lo<.15:return
    us_=[t/2,L-t/2];k=1.333
    while k<L-.4:us_.append(k);k+=1.333
    if H>5 and L>2:us_+=[t*1.55,L-t*1.55]
    for u in us_:q=X(u);b.box(*q,lo,t*.94,w,top-lo,m(),rot)
    if H>7 and L>2.5:       # blocking at mid height
        for i_,u in enumerate(sorted(us_)[:-1]):
            v=sorted(us_)[i_+1]
            if v-u>.5:q0,q1=X(u+.07),X(v-.07);bar(b,*q0,*q1,z0+H*.5+(.08 if i_%2 else -.08),w*.96,t,m())
def ibeam(b,x0,s0,x1,s1,top,d,f,m='redox'):
    tf=.07;bar(b,x0,s0,x1,s1,top-tf,f,tf,m);bar(b,x0,s0,x1,s1,top-d,f,tf,m);bar(b,x0,s0,x1,s1,top-d+tf,.05,d-2*tf,m)
def column(b,x,s,z0,z1,w,m):
    b.box(x,s,z0,w,w,z1-z0,m)
    if m=='redox':b.box(x,s,z0,w*2.4,w*2.4,.06,m);b.box(x,s,z1-.06,w*2.2,w*2.2,.06,m)
def tji(b,x0,s0,x1,s1,top,m):bar(b,x0,s0,x1,s1,top-.125,.19,.125,m);bar(b,x0,s0,x1,s1,top-1.02,.19,.125,m);bar(b,x0,s0,x1,s1,top-.9,.035,.78,'osb')
def scan(P,c,ax):       # spans of polygon P along the line {axis ax}=c
    r=[]
    for (a,b_) in zip(P,P[1:]+P[:1]):
        if (a[ax]>c)!=(b_[ax]>c):r.append(a[1-ax]+(b_[1-ax]-a[1-ax])*(c-a[ax])/(b_[ax]-a[ax]))
    r.sort();return list(zip(r[::2],r[1::2]))
def joists(polys,top,rnd,ew):
    """yields (x, s, builder-callback) for joists at 16 in. centres; ew(x,s) says where they run east-west"""
    out=[]
    for P in polys:
        x0,x1,s0,s1=min(q[0] for q in P),max(q[0] for q in P),min(q[1] for q in P),max(q[1] for q in P);e=ew((x0+x1)/2,(s0+s1)/2)
        lo,hi,ax=(s0,s1,1) if e else (x0,x1,0);k=math.ceil(lo/1.333)*1.333
        while k<hi-.1:
            for a,c in scan(P,k,ax):
                if c-a>.8:out.append((a+.08,k,c-.08,k) if e else (k,a+.08,k,c-.08))
            k+=1.333
        for (a,c) in zip(P,P[1:]+P[:1]):
            if math.dist(a,c)>.6:out.append((*a,*c,'rim'))
    return out
def build(M,parts,E,L1P,L2P,RFP,slabs,roofs,rnd,wave,decks=()):
    """returns [(object, kind, start, duration)] in film time; kinds: z grows upward, d is lowered in"""
    A=[];C=lambda p:(sum(q[0] for q in p['p'])/4,sum(q[1] for q in p['p'])/4)
    for i in range(3):M.add('fir%d'%(i+1),('#dcb786','#d3ab78','#e4c497')[i],.72,own=1)
    M.add('osb','#c59d62',.85,own=1,grain=60);M.add('redox','#96301f',.5,own=1)
    def one(par,fn,o,kind,t0,d):b=B(M);fn(b);A.append((b.obj('fr',(o[0],-o[1],E(o[2])),par),kind,t0,d))
    root,l2,rf=parts
    for p in L1P:x,s=C(p);one(root,lambda b:wall(b,dict(p),E(max(p['z'][0],164.2) if p['g']=='CORE' else p['z'][0]),E(min(p['z'][1],174.8)),rnd),(x,s,164.73),'z',wave(s,.95,1.45),.6)
    for q in HSS1:x,s=GX(q[0]),GS(q[1]);one(root,lambda b:column(b,x,s,E(164.0),E(174.8),.27,'redox'),(x,s,164.73),'z',wave(s,.95,1.45),.6)
    for q in WOOD1:x,s=GX(q[0]),GS(q[1]);one(root,lambda b:column(b,x,s,E(164.0),E(174.8),.46,'fir2'),(x,s,164.73),'z',wave(s,.95,1.45),.6)
    for i,(n,a,c,e,f,d,fl) in enumerate(STEEL3):one(root,lambda b:ibeam(b,GX(a),GS(c),GX(e),GS(f),E(175.86),d,fl),(GX((a+e)/2),GS((c+f)/2),175),'d',8.7+.075*i,.7)
    def lay(js,top,t0,L):
        for q in js:x,s=(q[0]+q[2])/2,(q[1]+q[3])/2;rim=len(q)>4;one(root,lambda b:(bar(b,*q[:4],E(top)-1.02,.11,1.02,'fir2') if rim else tji(b,*q[:4],E(top),rnd.choice(('fir1','fir2','fir3')))),(x,s,top),'d',t0+L*clamp_((x+0)/50)+.08*rnd.random(),.6)
    clamp_=lambda v:max(0.,min(1.,v))
    lay(joists(slabs,0,rnd,lambda x,s:x>36 and 24.9<s<41),175.84,9.35,.75)
    for i,P in enumerate(slabs):x,s=sum(q[0] for q in P)/len(P),sum(q[1] for q in P)/len(P);one(root,lambda b:b.prism(P,[E(175.865),E(175.94)],'osb'),(x,s,175.9),'d',10.05+.05*i,.55)
    for p in L2P:x,s=C(p);z0=max(p['z'][0],175.94);one(root,lambda b:wall(b,dict(p),E(z0),E(min(p['z'][1],185.0)),rnd) if p['z'][1]-z0>.2 else None,(x,s,175.94),'z',wave(s,10.6,1.15),.6)
    for q,m,w in[(q,'redox',.27) for q in HSS2]+[(q,'fir2',.46) for q in WOOD2]:x,s=GX(q[0]),GS(q[1]);one(root,lambda b:column(b,x,s,E(175.94),E(185.05),w,m),(x,s,175.94),'z',wave(s,10.6,1.15),.6)
    for (n,a,c,e,f,d,fl) in STEELR:one(root,lambda b:ibeam(b,GX(a),GS(c),GX(e),GS(f),E(186.12),d,fl),(GX((a+e)/2),GS(c),186),'d',12.85,.6)
    lay(joists(roofs,0,rnd,lambda x,s:False),186.1,12.95,.7)
    for p in RFP:x,s=C(p);one(root,lambda b:wall(b,dict(p),E(186.12),E(189.6),rnd),(x,s,186.1),'z',13.75,.5)
    for P in decks:          # roof deck: sleepers on the joists with a rim, then a few boards' worth of bearers
        for a,c in zip(P,P[1:]+P[:1]):
            if math.dist(a,c)>.6:one(rf,lambda b:bar(b,*a,*c,E(186.34),.13,.86,'fir3'),((a[0]+c[0])/2,(a[1]+c[1])/2,186.3),'d',14.05+.25*rnd.random(),.45)
        s0=min(q[1] for q in P);s1=max(q[1] for q in P);k=s0+1.33
        while k<s1-.3:
            for a,c in scan(P,k,1):one(rf,lambda b:bar(b,a+.1,k,c-.1,k,E(186.34),.13,.84,rnd.choice(('fir1','fir2','fir3'))),((a+c)/2,k,186.3),'d',14.1+.4*(k-s0)/(s1-s0+1),.45)
            k+=1.333
    return A
