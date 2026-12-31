# Refined furniture (same places, sizes and colours as the web model) and the Christmas dressing. Warm white + copper.
import math,random
from lib import *
F=164.73
def materials(M):
    a=M.add
    a('boucle','#dcd6ca',.95,bump=60,bs=.5,sheen=1);a('boucle_c','#e4ded2',.95,bump=60,bs=.5,sheen=1);a('wool','#b9b6ae',1,bump=45,bs=.6,sheen=1);a('throw','#a88d6d',1,bump=40,bs=.7,sheen=1)
    a('caramel','#9a6238',.55,bump=25,bs=.15);a('walnut','#4c3528',.45,t='veneer',tw=3,th=8);a('oakleg','#c9ab7c',.5,t='veneer',tw=3,th=8)
    a('brass','#c08a4f',.25,1);a('copper_m','#c9794c',.3,1);a('champ','#d8bd92',.28,1);a('ivory','#efe6d6',.35);a('ivory_g','#efe6d6',.12)
    a('needle','#3c5a33',.7);a('needle2','#50713f',.7);a('euca','#7d9080',.8);a('trunk','#4a3626',.9);a('basket','#b08d5f',.9,bump=30,bs=.9)
    a('wax','#f0e6d0',.5,e='#ffb060',en=.35,ed=0,nosamp=1);a('flame','#ffcf80',.5,e='#ffa040',en=38,ed=0,nosamp=1);a('fairy','#ffd9a0',.4,e='#ffb055',en=24,ed=0,nosamp=1);a('star','#e9c48c',.3,1,e='#ffbe6a',en=5,ed=0)
    a('kraft','#b4936a',.8);a('wrap_ivory','#e6dccb',.6);a('wrap_green','#2c3b2c',.55);a('wrap_copper','#a7603b',.35,.6);a('ribbon','#c08a5a',.3,.5);a('ribbon_i','#eadfcd',.4)
    a('stone','#cfc7b8',.55,grain=9);a('stone_d','#6d675e',.6,grain=9);a('linenR','#e3d9c6',.95,bump=70,bs=.4);a('orange','#c8661d',.5,bump=40,bs=.2);a('pome','#7c2b22',.4);a('book1','#d9cfbd',.8);a('book2','#5b4a3b',.8);a('book3','#8a9a8a',.8)
    a('glassware','#dfe6e6',.03);a('tray','#3a2b20',.45);a('bulb','#ffd9a0',.4,e='#ffc37a',en=16,ed=.3,nosamp=1);a('spot','#fff0d8',.4,e='#ffcf96',en=14,ed=.2,nosamp=1);a('pine_l','#3f5a37',.8)
def spray(b,p,d,L,rnd,m='needle',n=60,w=.5):
    """fir twig: thin needles around a spine from p (x,s,z) in direction d"""
    d=Vector(d).normalized();u=d.orthogonal().normalized();v=d.cross(u);p=Vector((p[0],-p[1],p[2]));V=[];Fc=[]
    for i in range(n):
        t=i/n;a=rnd.random()*6.283;o=(u*math.cos(a)+v*math.sin(a));q=p+d*L*t;l=w*(1-.55*t)*rnd.uniform(.7,1.1);e=q+(o*.8+d*.75)*l;c=o.cross(d)*.017;k=len(V);V+=[q-c,q+c,e];Fc.append((k,k+1,k+2))
    b.mesh(V,Fc,m,False)
def garland(b,pts,rnd,r=.38,lights=10,balls=3,step=.17):
    """pts polyline x,s,z"""
    P=[Vector(q) for q in pts];acc=0
    for a,c in zip(P,P[1:]):
        L=(c-a).length;n=max(1,int(L/step))
        for i in range(n):
            q=a.lerp(c,i/n);dr=(c-a).normalized();dd=Vector((dr.x+rnd.uniform(-.9,.9),-dr.y+rnd.uniform(-.9,.9),dr.z+rnd.uniform(-.25,.8)));spray(b,q,dd,r*1.7,rnd,rnd.choice(('needle','needle2','needle2')),16,r*.55)
            if rnd.random()<.33:
                for k in range(4):s=.14;b.sup(q.x+rnd.uniform(-r,r),q.y+rnd.uniform(-r,r)*.8,q.z+rnd.uniform(0,r*.7),s*1.5,s*1.1,.025,'euca',1,1,rnd.random()*6,(rnd.uniform(-.8,.8),rnd.uniform(-.8,.8)),8,4)
            if rnd.random()<lights/40:b.ball(q.x+rnd.uniform(-r,r)*.8,q.y+rnd.uniform(-r,r)*.8,q.z+rnd.uniform(.05,r*.8),.028,'fairy',1,6)
            if rnd.random()<balls/40:b.ball(q.x+rnd.uniform(-r,r)*.7,q.y+rnd.uniform(-r,r)*.7,q.z+r*.35,rnd.uniform(.09,.15),rnd.choice(('copper_m','champ','ivory_g')),1,14)
def candle(b,x,s,z,h,r=.04,hold='brass',hh=.35):
    b.lathe(x,s,z,[(.0001,0),(.16,0),(.165,.02),(.03,.05),(.022,hh*.5),(.03,hh-.05),(.065,hh-.02),(.065,hh+.03),(.0001,hh+.03)],hold,20);b.lathe(x,s,z+hh,[(r,0),(r*.96,h),(.0001,h+.01)],'wax',12);flame(b,x,s,z+hh+h)
def flame(b,x,s,z):b.lathe(x,s,z+.02,[(.0001,0),(.02,.03),(.024,.06),(.012,.12),(.0001,.18)],'flame',8)
def pillar(b,x,s,z,r,h):b.lathe(x,s,z,[(.0001,0),(r,0),(r,h-.02),(r*.93,h),(r*.5,h-.03),(.0001,h-.04)],'wax',20);flame(b,x,s,z+h-.03)
def chair(b,x,s,face):
    """face=+1 looks south, -1 north; footprint matches the 1.5 ft model chair"""
    z=F;b.sup(x,s,z+1.49,1.56,1.5,.3,'boucle_c',.45,.5)
    V=[];n=26;m=9          # wrapped back shell
    for j in range(m):
        q=j/(m-1);zz=z+1.62+q*1.22
        for i in range(n):
            a=math.pi*(-.12+1.24*i/(n-1));edge=min(1,min(i,n-1-i)/4);top=1.62+1.22*(.45+.55*math.sin(max(0,min(math.pi,a)))**.7);hh=z+1.62+(top-1.62)*q
            rr=.76+.07*q;V.append((x+rr*math.cos(a),-(s-face*rr*.97*math.sin(a)*1.0),hh))
    out=[Vector(v) for v in V];inn=[]
    for v in out:
        c=Vector((x,-s,v.z));d=(v-c).normalized();inn.append(v-d*.13)
    k=len(out);Fc=[]
    for j in range(m-1):
        for i in range(n-1):a=j*n+i;Fc+=[(a,a+1,a+n+1,a+n),(k+a,k+a+n,k+a+n+1,k+a+1)]
    for i in range(n-1):a=(m-1)*n+i;Fc+=[(a,a+1,k+a+1,k+a),(i,k+i,k+i+1,i+1)]
    for j in range(m-1):a=j*n;Fc+=[(a,a+n,k+a+n,k+a),(a+n-1,k+a+n-1,k+a+2*n-1,a+2*n-1)]
    b.mesh([*out,*inn],Fc,'boucle_c')
    b.tube([V2 for V2 in [(v.x,-v.y,v.z) for v in [(out[(m-1)*n+i]+inn[(m-1)*n+i])/2 for i in range(n)]]],.066,'boucle_c',8)
    for a in(-1,1):
        for c in(-1,1):b.tube([(x+a*.5,s+c*.48,z+1.4),(x+a*.63,s+c*.61,z)],[.055,.035],'walnut',10)
def sofa(b):
    z=F;xc=32.3
    for x in(30.6,34.0):
        for s in(48.75,58.85):b.tube([(x,s,z+.45),(x,s,z)],[.07,.05],'oakleg',10)
    b.sup(xc,53.8,z+.72,4.0,10.8,.72,'boucle',.12,.35,nu=60);
    b.sup(33.95,53.8,z+1.5,.75,10.75,2.3,'boucle',.14,.3,nu=60)
    for s in(48.72,58.88):b.sup(32.2,s,z+1.22,3.85,.72,1.75,'boucle',.2,.35)
    for s in(50.62,53.8,56.98):b.sup(31.85,s,z+1.25,3.35,3.14,.72,'boucle',.2,.45);b.sup(33.35,s,z+2.05,.85,3.05,1.55,'boucle',.35,.45,tilt=(0,.16))
    for s,m,r,w in((49.75,'wool',.35,1.55),(50.75,'caramel',.15,1.35),(57.75,'wool',-.3,1.55),(56.9,'boucle_c',-.1,1.25)):b.sup(32.65,s,z+2.15,.55,w,w,m,.6,.6,r,(0,.32))
    for i in range(3):b.sup(30.75+i*.02,54.95,z+1.62,1.8,1.5,.07,'throw',.2,.4)      # throw folded over the seat edge
    b.sup(30.12,54.95,z+1.05,.08,1.5,1.15,'throw',.3,.3)
    for i in range(24):b.tube([(30.12,54.25+i*.061,z+.5),(30.1,54.25+i*.061,z+.32)],.012,'throw',4)
def vase(b,x,s,z,m='stone',k=1):b.lathe(x,s,z,[(.0001,0),(.26*k,0),(.42*k,.25*k),(.44*k,.5*k),(.3*k,.85*k),(.13*k,1.05*k),(.15*k,1.2*k),(.12*k,1.2*k),(.1*k,1.0*k)],m,32)
def branches(b,x,s,z,rnd,n=7,L=2.2,m='euca'):
    for i in range(n):
        a=rnd.random()*6.28;sp=rnd.uniform(.15,.55);P=[(x+sp*L*t**1.4*math.cos(a),s+sp*L*t**1.4*math.sin(a),z+L*t*rnd.uniform(.95,1)) for t in [j/6 for j in range(7)]];b.tube(P,.014,'trunk',5)
        for q in P[1:]:
            for k in range(5):b.sup(q[0]+rnd.uniform(-.16,.16),q[1]+rnd.uniform(-.16,.16),q[2]+rnd.uniform(-.1,.1),.2,.15,.02,m,1,1,rnd.random()*6,(rnd.uniform(-1,1),rnd.uniform(-1,1)),8,4)
def living(b,rnd):
    z=F+1.25        # round oak table top
    for i,(w,d,m) in enumerate(((1.15,.85,'book2'),(1.05,.8,'book1'),(.9,.7,'book3'))):b.box(26.7,52.4,z+i*.11,w,d,.1,m,.2+i*.12)
    vase(b,27.75,53.5,z,'stone',.62);branches(b,27.75,53.5,z+.7,rnd,6,1.4)
    b.lathe(26.6,53.75,z,[(.0001,0),(.42,0),(.42,.04),(.0001,.05)],'tray',28);pillar(b,26.5,53.65,z+.05,.13,.45);pillar(b,26.78,53.9,z+.05,.11,.3)
    pillar(b,25.4,55.2,F+1.0,.14,.4)
    garland(b,[(22.1,47.4,F+1.05),(22.0,49,F+1.05),(22.1,50.4,F+1.05)],rnd,.34,14,4);garland(b,[(22.1,57,F+1.05),(22,58.5,F+1.05),(22.1,60,F+1.05)],rnd,.34,14,4)
    for s,h,r in((48.1,.75,.15),(48.6,.5,.13),(49.4,.95,.15),(58.0,.9,.15),(58.6,.55,.13),(59.3,.75,.15)):pillar(b,22.35,s,F+1.0,r,h)
def table(b,rnd):
    z=F+2.48;b.box(25.1,35.1,z,9.3,1.35,.012,'linenR')
    for sg in(-1,1):b.box(25.1+sg*4.6,35.1,z-.75,.03,1.35,.76,'linenR')
    garland(b,[(21.7,35.1,z+.12),(23.4,35.02,z+.14),(25.1,35.16,z+.15),(26.8,35.04,z+.14),(28.5,35.1,z+.12)],rnd,.3,12,4,.13)
    for x,h in((22.4,.8),(23.55,1.05),(24.7,.85),(25.75,1.1),(26.9,.8),(27.9,1.0)):candle(b,x,35.1+rnd.uniform(-.08,.08),z,h)
    for x in(22.1,25.1,28.1):
        for sg in(-1,1):
            s=35.1+sg*1.28;b.lathe(x,s,z,[(.0001,.015),(.36,.015),(.5,.055),(.5,.07),(.36,.035),(.0001,.035)],'stone',36);b.lathe(x,s,z+.04,[(.0001,.015),(.25,.015),(.37,.05),(.37,.062),(.25,.03),(.0001,.03)],'ivory',36)
            b.sup(x,s,z+.105,.24,.55,.05,'linenR',.5,.5,.25);b.tube([(x+.13*math.cos(a*.3),s,z+.12+.08*math.sin(a*.3)) for a in range(21)],.02,'brass',6);spray(b,(x-.02,s+.1,z+.14),(.3,1,.12),.34,rnd,'needle2',26,.12)
            for dx in(-.62,.62,.7):b.box(x+dx,s,z+.008,.035,.62,.012,'brass')
            g=(x+.55,s-sg*.62);b.lathe(*g,z,[(.0001,.0),(.12,.0),(.12,.012),(.012,.03),(.012,.3),(.1,.38),(.135,.5),(.115,.68),(.108,.68),(.128,.5),(.09,.39),(.0001,.33)],'glassware',22)
def kitchen(b,rnd):
    z=F+3.04;x=40.6;b.lathe(x,51.2,z,[(.0001,0),(.4,0),(.72,.22),(.85,.42),(.82,.42),(.68,.22),(.36,.05),(.0001,.05)],'tray',36)
    for i in range(9):
        a=i*2.4;r=.42 if i<6 else .15;b.ball(x+r*math.cos(a),51.2+r*math.sin(a),z+.3+(.0 if i<6 else .22),.19,'orange' if i%3 else 'pome',.95,16)
    vase(b,40.7,57.7,z,'stone',.95);branches(b,40.7,57.7,z+1.0,rnd,11,2.1);garland(b,[(40.6,53.0,z+.08),(40.7,54.2,z+.1),(40.6,55.4,z+.08)],rnd,.3,14,5,.12)
    for s,h,r in((53.3,.6,.13),(54.1,.85,.14),(54.9,.5,.13)):pillar(b,40.62,s,z,r,h)
    b.box(39.7,49.4,z,.9,1.5,.08,'walnut',.12);b.sup(39.7,49.4,z+.18,.45,.95,.22,'throw',.8,.8,.12)
    z=F+3.0             # window counters: lit garland, copper pots, boards, flowers
    garland(b,[(48.42,47.2,z+.12),(48.42,50.2,z+.12)],rnd,.24,18,5);garland(b,[(48.42,60.2,z+.12),(48.42,65.9,z+.12),(43.9,66.1,z+.12)],rnd,.26,18,5)
    for x,s,r,h in((47.55,56.6,.42,.5),(47.7,58.6,.34,.38)):b.lathe(x,s,z+.09,[(.0001,0),(r,0),(r*1.03,.04),(r*1.03,h),(r*.95,h),(r*.95,.05),(.0001,.05)],'copper_m',36);b.box(x-r-.45,s,z+h,.95,.09,.05,'brass')
    for i,(s,w,h) in enumerate(((54.9,.95,1.35),(54.45,.8,1.0))):b.box(48.35-i*.12,s,z,.08,w,h,('walnut','oakleg')[i])
    vase(b,47.7,61.6,z,'copper_m',.7);branches(b,47.7,61.6,z+.8,rnd,8,1.5)
    for s,h in((62.6,.75),(63.05,.5),(63.4,.95)):pillar(b,47.9,s,z,.13,h)
    for i,(dx,h) in enumerate(((0,.9),(.35,.7),(.62,1.05))):b.lathe(48.1,53.6+dx,F+3.0,[(.0001,0),(.13,0),(.13,h*.6),(.04,h*.78),(.04,h),(.0001,h)],('wrap_green','brass','ivory')[i],18)
def gifts(b,rnd):
    for x,s,w,d,h,m,r,rb in((19.35,35.9,1.5,1.2,.95,'kraft',.2,'ribbon_i'),(18.7,34.6,1.2,1.2,1.1,'wrap_ivory',-.25,'ribbon'),(19.5,35.95,.9,.8,.5,'wrap_copper',.5,'ribbon_i'),(17.3,34.15,1.4,1.0,.7,'wrap_green',.1,'ribbon'),(19.3,37.6,1.1,1.5,.75,'wrap_ivory',.1,'ribbon'),(17.4,34.2,.8,.7,.45,'kraft',.35,'ribbon'),(15.6,34.8,1.1,1.1,1.2,'wrap_copper',.3,'ribbon_i'),(19.2,39.3,1.3,1.1,1.0,'kraft',-.3,'ribbon')):
        z=F+(.95 if (x,s)==(19.5,35.95) else .7 if (x,s)==(17.4,34.2) else 0);b.box(x,s,z,w,d,h,m,r);b.box(x,s,z-.002,.12,d+.02,h+.012,rb,r);b.box(x,s,z-.002,w+.02,.12,h+.012,rb,r)
        for k in range(4):a=r+.4+k*math.pi/2;b.sup(x+.15*math.cos(a),s+.15*math.sin(a),z+h+.09,.32,.12,.14,rb,.8,.8,-a,(0,.4),12,6)
def tree(mats,parent,x,s,z,H,R,rnd,seedm=('needle','needle2')):
    """fir: linked branch meshes on a spiral, warm lights, copper / champagne / ivory ornaments"""
    kinds=[]
    for q in range(5):
        b=B(mats);L=1.0;spine=[(L*t,0,-.10*t*t+.12*t) for t in [i/6 for i in range(7)]];b.tube(spine,[.016*(1-.8*i/6) for i in range(7)],'trunk',5)
        for i in range(17):
            t=.12+.88*i/16
            for sg in(-1,1):
                if i<16:spray(b,(L*t,0,-.10*t*t+.12*t),(1,-sg*1.05*-1,rnd.uniform(-.1,.25)),.40*(1-.72*t)+.06,rnd,seedm[(i+q)%2],24,.085)
        spray(b,(L*.2,0,.02),(1,0,-.03),L*.86,rnd,seedm[0],60,.09);kinds.append(b.obj('br',(0,0,0)))
    for k in kinds:k.hide_render=True;k.hide_viewport=True
    root=bpy.data.objects.new('TREE',None);bpy.context.collection.objects.link(root);root.location=(x,-s,z);root.parent=parent
    n=int(330*H/14);tips=[]
    for i in range(n):
        u=(i+.5)/n;u=1-(1-u)**.62;h=.95*H*u+.055*H;r=R*(1-u)**.86+.16;a=i*2.39996+rnd.uniform(-.2,.2);o=bpy.data.objects.new('b',kinds[i%5].data);bpy.context.collection.objects.link(o);o.parent=root;o.location=(0,0,h)
        pt=-.16+.75*u**2+rnd.uniform(-.09,.09);k=r*rnd.uniform(.9,1.08);o.rotation_euler=(rnd.uniform(-.3,.3),-pt,a);o.scale=(k,k*.95,max(k,.6));tips.append((k,a,h,pt))
    b=B(mats);b.lathe(0,0,0,[(.0001,0),(.85,0),(1.0,.55),(1.05,.95),(.97,.95),(.0001,.8)],'basket',36);b.tube([(0,0,0),(0,0,H*.98)],[.17,.02],'trunk',10)
    for i in range(int(46*H)):
        k,a,h,pt=rnd.choice(tips);t=rnd.uniform(.5,1.0);a+=rnd.uniform(-.25,.25);b.ball(k*t*math.cos(a)*math.cos(pt),-k*t*math.sin(a)*math.cos(pt),h+k*t*math.sin(pt)+rnd.uniform(.0,.09),.032,'fairy',1,6)
    for i in range(int(9*H)):
        k,a,h,pt=tips[int(i*len(tips)/(9*H))];t=rnd.uniform(.82,.98);q=rnd.uniform(.1,.19)*(1.0 if h<H*.7 else .7);X,Y,Z=k*t*math.cos(a)*math.cos(pt),-k*t*math.sin(a)*math.cos(pt),h+k*t*math.sin(pt)-q-.05
        b.ball(X,Y,Z,q,rnd.choice(('copper_m','champ','ivory_g','copper_m','caramel','champ')),1,18);b.lathe(X,Y,Z+q*.95,[(.03,0),(.03,.05),(.0001,.05)],'brass',8)
    V=[];Fc=[];z0=H+.28
    for i in range(16):V.append(((.42 if i%2==0 else .16)*math.sin(i*math.pi/8),0,z0+(.42 if i%2==0 else .16)*math.cos(i*math.pi/8)))
    V+=[(0,.1,z0),(0,-.1,z0)]
    for i in range(16):Fc+=[(i,(i+1)%16,16),((i+1)%16,i,17)]
    b.mesh(V,Fc,'star',False);b.obj('treeparts',(0,0,0),root);return root
def wreath(b,x,s,z,r,rnd):
    for i in range(70):
        a=i/70*6.283;p=(x+r*math.cos(a),s,z+r*math.sin(a))
        for k in range(3):spray(b,p,(-math.sin(a)+rnd.uniform(-.6,.6),rnd.uniform(-.2,.9),math.cos(a)+rnd.uniform(-.6,.6)),.42,rnd,rnd.choice(('needle','needle2')),16,.17)
        if i%4==0:b.ball(x+r*math.cos(a+.1),s-.2,z+r*math.sin(a+.1),.026,'fairy',1,6)
        if i%9==3:b.ball(p[0],s-.18,p[2],rnd.uniform(.07,.11),rnd.choice(('copper_m','champ')),1,12)
    for sg in(-1,1):b.sup(x+sg*.24,s-.2,z-r-.02,.46,.1,.26,'ribbon',.8,.8,0,(0,sg*.35),14,8);b.sup(x+sg*.15,s-.2,z-r-.45,.17,.04,.8,'ribbon',.3,.3,0,(0,sg*-.2),10,6)
def planter(mats,par,x,s,z,rnd):
    b=B(mats);b.box(x,s,z,1.3,1.3,1.5,'stone_d');return b.obj('pl',(x,-s,z),par),tree(mats,par,x,s,z+1.0,4.6,1.15,rnd)
def lantern(b,x,s,z,h=1.3):
    w=.55
    for a in(-1,1):
        for c in(-1,1):b.box(x+a*w/2,s+c*w/2,z,.05,.05,h,'steel')
    b.box(x,s,z,w+.06,w+.06,.06,'steel');b.box(x,s,z+h,w+.12,w+.12,.07,'steel');b.lathe(x,s,z+h+.07,[(.3,0),(.12,.18),(.0001,.2)],'steel',4);pillar(b,x,s,z+.06,.14,.6)
