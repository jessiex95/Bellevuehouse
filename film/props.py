# Refined furniture (same places, sizes and colours as the web model) and the Christmas dressing. Warm white + copper.
import math,random,cabinets
import numpy as np
from lib import *
F=164.73;HC,HI=cabinets.CT-F,cabinets.IT-F
def materials(M):
    a=M.add
    a('velvet','#b39468',.5,.12,sheen=.7,bump=80,bs=.12);a('glass_ball','#fff',.02,tint=(.98,.95,.90));a('champ_rib','#dcc39a',.2,1);a('copper_s','#b9673c',.5,.7)
    a('rd_alu','#2b2c2e',.45,.6);a('rd_cush','#e2dccf',.95,bump=60,bs=.4);a('rd_cush2','#8f8a80',.95,bump=60,bs=.4);a('rd_teak','#a9794a',.55,t='veneer',tw=3,th=8);a('rd_stone','#3b3d3f',.55,grain=6);a('rd_rug','#b7afa1',1,bump=40,bs=.5);a('rd_pot','#4a4b4c',.6,grain=7);a('rd_flame','#ffb060',.5,e='#ff8a2a',en=16,ed=5,nosamp=1);a('rd_ter','#a8623c',.95,bump=60,bs=.4)
    a('boucle','#dcd6ca',.95,bump=60,bs=.5,sheen=1);a('boucle_c','#e4ded2',.95,bump=60,bs=.5,sheen=1);a('wool','#b9b6ae',1,bump=45,bs=.6,sheen=1);a('throw','#a88d6d',1,bump=40,bs=.7,sheen=1)
    a('hide','#f1f3f7',.95,t='flaming',bump=75,bs=.3,sheen=.6);a('hide_s','#6d665c',.6);a('hide_b','#f2f5ff',.45,t='safari',bump=45,bs=.05);a('brandy','#4a3a28',.3,.9);a('hide_t','#8a8277',.6,bump=70,bs=.2,sheen=.6)
    a('caramel','#9a6238',.55,bump=25,bs=.15);a('walnut','#4c3528',.45,t='veneer',tw=3,th=8);a('oakleg','#c9ab7c',.5,t='veneer',tw=3,th=8)
    a('brass','#c08a4f',.25,1);a('copper_m','#c9794c',.3,1);a('champ','#d8bd92',.28,1);a('ivory','#efe6d6',.35);a('ivory_g','#efe6d6',.12)
    a('needle','#3c5a33',.7);a('needle2','#50713f',.7);a('euca','#7d9080',.8);a('trunk','#4a3626',.9);a('basket','#b08d5f',.9,bump=30,bs=.9)
    a('champ_m','#c9b48f',.26,1);a('glass_amber','#fff',.03,tint=(.96,.80,.55));a('glass_rose','#fff',.03,tint=(.93,.82,.76));a('glass_smoke2','#fff',.03,tint=(.64,.62,.61));a('glass_clear2','#fff',.03,tint=(.90,.94,.93));a('glass_rim','#fff',.03,tint=(.55,.6,.56))
    a('knob_st','#b3b1ae',.33,.95);a('knob_band','#d6d6d4',.5,.3);a('knob_on','#ff5a10',.4,e='#ff6200',en=1.7,ed=0);a('hob_steel','#b9bbbd',.42,1);a('hob_glass','#070708',.06);a('hob_mark','#8a8c90',.5);a('hob_iron','#17181a',.7,.2)
    a('brass_m','#c8a56a',.24,1);a('porcelain','#ece7dd',.35)
    a('wax','#f0e6d0',.5,e='#ffb060',en=.35,ed=0,nosamp=1);a('flame','#ffcf80',.5,e='#ffa040',en=38,ed=0,nosamp=1);a('fairy_t','#ffd9a0',.4,e='#ffb055',en=30,ed=0,nosamp=1,ign=1);a('star_t','#e9c48c',.3,1,e='#ffbe6a',en=7,ed=0,ign=1);a('fairy','#ffd9a0',.4,e='#ffb055',en=24,ed=0,nosamp=1);a('star','#e9c48c',.3,1,e='#ffbe6a',en=5,ed=0)
    a('kraft','#b4936a',.8);a('wrap_ivory','#e6dccb',.6);a('wrap_green','#2c3b2c',.55);a('wrap_copper','#a7603b',.35,.6);a('ribbon','#c08a5a',.3,.5);a('ribbon_i','#eadfcd',.4)
    a('stone','#cfc7b8',.55,grain=9);a('stone_d','#6d675e',.6,grain=9);a('linenR','#e3d9c6',.95,bump=70,bs=.4);a('orange','#c8661d',.5,bump=40,bs=.2);a('pome','#7c2b22',.4);a('book1','#d9cfbd',.8);a('book2','#5b4a3b',.8);a('book3','#8a9a8a',.8)
    a('hood_st','#b4bac0',.3,1);a('hood_led','#fff3e2',.4,e='#ffdcb4',en=9,ed=0);a('clad','#c6c7c8',.17,1);a('knob_ring','#8d8f92',.35,.3);a('tap','#17181a',.28,.8);a('sink_in','#6d7073',.35,.8,brush=1);a('slx','#4a382a',.32,.9,brush=1,e='#ffb868',en=.35,ed=.1);a('slx_led','#ffdcae',.4,e='#ff7a1e',en=2.3,ed=.8);a('melt_cu','#e2a07a',.05,1,glow='#ff9a58',en=1.5);a('melt_ch','#d3d5d8',.05,1,glow='#ffe0bd',en=1.0);a('melt_led','#fff0d8',.4,e='#ffbd7a',en=14,ed=0)
    a('gg_steel','#a3a6aa',.27,.9,brush=1);a('gg_smoke','#85888d',.3,.7,brush=1);a('gg_black','#08090a',.35);a('gg_glass','#060708',.04);a('gg_cav','#3a4150',.4,.4);a('gg_cup','#efece6',.2);a('gg_coffee','#8a5630',.4);a('gg_led','#fff0d8',.4,e='#ffd9a8',en=16,ed=1);a('gg_ink','#2a2a2a',.5);a('gg_disp','#ffffff',.5,e='#fff1dc',en=2.2,ed=.6);a('gg_screen','#111317',.1,e='#cfd8e6',en=.25,ed=.05);a('gg_dark','#33353a',.35,.7);a('gg_frame','#232529',.34,.8);a('gg_oak','#8d6b4a',.5);a('gg_btl','#16211a',.12);a('gg_btl2','#2c1512',.12);a('gg_foil','#5a1720',.35,.6);a('gg_foil2','#1b1b1f',.35,.5);a('roast','#8a4a1f',.35);a('wn_steel','#8a8076',.34,.72);a('wn_alu','#4b4d50',.38,.75);a('wn_led','#fff0dc',.4,e='#ffcf96',en=30,ed=1);a('wn_oak','#c39a63',.5);a('wn_cream','#ece4d2',.6);a('wn_cream2','#ddd2ba',.6);a('wn_gold','#cdbf9a',.35,.5);a('wn_green','#5f6b25',.14);a('wn_rose','#8c3b3e',.12);a('wn_pink','#d98f86',.35,.4);a('glass_wn','#fff',.02,tint=(.93,.94,.92));a('glass_smk','#888',.1)
    a('mirror_r','#e8e6e2',.02,1);a('halo','#ffd9a0',.4,e='#ffb765',en=9,ed=.3);a('runner','#a9886a',1,bump=50,bs=.6,sheen=1)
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
def rbox(b,x0,x1,s0,s1,z0,z1,m,r=.1,crown=0,seam=0):
    """soft upholstered block: rounded edges, domed top, optional stitched line round the upper edge"""
    H=((x1-x0)/2,(s1-s0)/2,(z1-z0)/2);C=((x0+x1)/2,(s0+s1)/2,(z0+z1)/2);V=[];I={};Fc=[]
    def ax(h):
        e=[r*(1-math.cos(k*math.pi/10)) for k in range(6)];n=max(2,int(2*(h-r)/.18));return [-h+q for q in e]+[-(h-r)+2*(h-r)*k/n for k in range(1,n)]+[h-q for q in e[::-1]]
    def pt(p):
        q=[max(-(h-r),min(h-r,c)) for c,h in zip(p,H)];n=Vector([a-c for a,c in zip(p,q)]);n.normalize();P=Vector(q)+n*r
        if crown and P.z>0:P.z+=crown*(1-(P.x/H[0])**2)*(1-(P.y/H[1])**2)
        k=tuple(round(c,4) for c in P)
        if k not in I:I[k]=len(V);V.append((C[0]+P.x,-(C[1]+P.y),C[2]+P.z))
        return I[k]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3;U,W=ax(H[u]),ax(H[v])
        for sg in(-1,1):
            G=[]
            for p in U:
                row=[]
                for q in W:c=[0,0,0];c[a]=sg*H[a];c[u]=p;c[v]=q;row.append(pt(c))
                G.append(row)
            for i in range(len(U)-1):
                for k in range(len(W)-1):
                    f=(G[i][k],G[i+1][k],G[i+1][k+1],G[i][k+1]);f=f if sg<0 else f[::-1]
                    if len(set(f))>2:Fc.append(tuple(dict.fromkeys(f)))
    b.mesh(V,Fc,m)
    if seam:
        q=r*.30;L=[]
        for cx,cy,a0 in((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)):
            for k in range(7):t=(a0+k/6)*math.pi/2;L.append((C[0]+cx*(H[0]-r)+(r-q+.004)*math.cos(t),C[1]+cy*(H[1]-r)+(r-q+.004)*math.sin(t),z1-q+.002))
        b.tube(L+L[:1],.011,m,6)
def pillow(b,x,s,z,w,h,m,t=.5,rot=0,lean=.45):
    """knife-edge cushion standing on z at x,s, facing west and leaning back to the east"""
    n=18;V=[];Fc=[];R=Matrix.Rotation(rot,3,'Z')@Matrix.Rotation(lean,3,'Y');I={}
    for sd in(-1,1):
        for i in range(n+1):
            for j in range(n+1):
                u,v=2*i/n-1,2*j/n-1;k=1-.045*(1-u*u)*abs(v)**3;g=1-.045*(1-v*v)*abs(u)**3;f=max(0,(1-abs(u)**2.2)*(1-abs(v)**2.2))**.55*(1+.05*math.sin(5*u+rot*40)*math.cos(4*v+s))
                p=R@Vector((sd*(t/2*f*(1-.18*v)+.012),u*w/2*g,(v*k+1)*h/2));V.append((x+p.x,-s+p.y,z+p.z));I[sd,i,j]=len(V)-1
    for sd in(-1,1):
        for i in range(n):
            for j in range(n):f=(I[sd,i,j],I[sd,i+1,j],I[sd,i+1,j+1],I[sd,i,j+1]);Fc.append(f if sd>0 else f[::-1])
    b.mesh(V,Fc,m);E_=[(i,0) for i in range(n)]+[(n,j) for j in range(n)]+[(i,n) for i in range(n,0,-1)]+[(0,j) for j in range(n,0,-1)]
    L=[]
    for i,j in E_:a,c=V[I[-1,i,j]],V[I[1,i,j]];L.append(((a[0]+c[0])/2,-(a[1]+c[1])/2,(a[2]+c[2])/2))
    b.tube(L+L[:1],.02,m,6)
def boxuv(b,n,k):
    """lay a cloth or hide image square on every face added since face n; k: feet per repeat"""
    i=sum(len(f) for f in b.f[:n])
    for f in b.f[n:]:
        P=[Vector(b.v[j]) for j in f];N=(P[1]-P[0]).cross(P[2]-P[0]);N=[abs(c) for c in N];a=N.index(max(N));u,v=((1,2),(0,2),(0,1))[a]
        for p in P:b.uv[i]=(p[u]/k,p[v]/k);i+=1
def sofa(b):
    """Connery three-seater, 297 x 102 cm, traced from the maker's own plan, elevation and view: one upholstered band folding round back and arms with mitred corners,
    three 83 cm seats, hide plinth floating on a set-back blade, three 64 cm cushions and one lower one in front. Cloth and hide images are the maker's: flaming.png, safari.png in the export dir, not in the repo"""
    c=1/30.48;L,D=297*c,102*c;x1=34.30;x0=x1-D;s0=53.8-L/2;s1=53.8+L/2;z=F;T=23.9*c;zb=z+22.5*c;zp=z+10.4*c;za=z+68*c;n=len(b.f)
    b.box((x0+x1)/2,53.8,z,D-44*c,L-44*c,10.5*c,'brandy')
    rbox(b,x0,x1,s0,s1,zp,zb,'hide_b',.03,0,1);boxuv(b,n,.75);n=len(b.f)
    for q in(-1,1):b.box(x0-.001,53.8+q*41.5*c,zp+.01,.004,.012,zb-zp-.02,'hide_s')
    # section of the band, seen along its run: w from the outer face, h up from the plinth
    r=.12;H=za-zb;S=[(0,.0)]+[(r-r*math.cos(k*math.pi/16),H-r+r*math.sin(k*math.pi/16)) for k in range(9)]+[(T-r+r*math.sin(k*math.pi/16),H-r+r*math.cos(k*math.pi/16)) for k in range(9)]+[(T,.0)]
    S=[S[0]]+[(0,H*k/6) for k in range(1,5)]+S[1:-1]+[(T,H*k/6) for k in range(4,0,-1)]+[S[-1]]
    def leg(P):            # P: stations, each a function of the section point -> x,s,z
        V=[(x,-s,zz) for f in P for x,s,zz in(f(w,h) for w,h in S)];m=len(S);Fc=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(len(P)-1) for j in range(m-1)];return V,Fc
    def cap(w,h,d):w2=T/2+(w-T/2)*(1-2*d/T);return w2,h*(1-d/H)
    ro=.07          # front of each arm turns over a small radius
    for sg,o in((1,s0),(-1,s1)):
        P=[(lambda w,h,dx=dx,d=d:(x0+.05+dx,o+sg*cap(w,h,d)[0],zb+cap(w,h,d)[1])) for dx,d in((ro*(1-math.cos(q)),ro*(1-math.sin(q))) for q in[k*math.pi/12 for k in range(7)])]
        P+=[(lambda w,h,k=k:(x0+.05+ro+(x1-w-x0-.05-ro)*k/12,o+sg*w,zb+h)) for k in range(1,13)]
        V,Fc=leg(P);m=len(S);Fc=Fc+[tuple(range(m))[::-1]];b.mesh(V,Fc if sg>0 else [f[::-1] for f in Fc],'hide')
        b.tube([(x0+.05+ro*.25,o+sg*cap(w,h,ro*.3)[0],zb+cap(w,h,ro*.3)[1]) for w,h in S],.009,'hide',6)        # piped edge on the arm front
    V,Fc=leg([(lambda w,h,k=k:(x1-w,s0+w+(s1-s0-2*w)*k/24,zb+h)) for k in range(25)]);b.mesh(V,Fc,'hide')
    for sg,o in((1,s0),(-1,s1)):b.tube([(x1-w+.001,o+sg*w,zb+h+.001) for w,h in S[2:]],.008,'hide',6)        # seam down the mitre
    a=s0+T+.003;W=(s1-s0-2*T-.006)/3
    for k in range(3):rbox(b,x0+.01,x1-T-.003,a+k*W-(.045 if k else 0),a+(k+1)*W+(.045 if k<2 else 0),zb-.01,z+38.6*c,'hide',.12,.095,1)
    zs=z+39.5*c
    for q,ro_ in((55,.22),(149,0.),(227,-.03)):pillow(b,x1-(44 if q==55 else 41)*c,s0+q*c,zs,64*c,55*c,'hide',17*c,ro_,.42)
    boxuv(b,n,1.1);n=len(b.f);pillow(b,x1-59*c,s0+177*c,zs+.02,64*c,44*c,'hide_t',14*c,-.03,.42)
def vase(b,x,s,z,m='stone',k=1):b.lathe(x,s,z,[(.0001,0),(.26*k,0),(.42*k,.25*k),(.44*k,.5*k),(.3*k,.85*k),(.13*k,1.05*k),(.15*k,1.2*k),(.12*k,1.2*k),(.1*k,1.0*k)],m,32)
def branches(b,x,s,z,rnd,n=7,L=2.2,m='euca'):
    for i in range(n):
        a=rnd.random()*6.28;sp=rnd.uniform(.15,.55);P=[(x+sp*L*t**1.4*math.cos(a),s+sp*L*t**1.4*math.sin(a),z+L*t*rnd.uniform(.95,1)) for t in [j/6 for j in range(7)]];b.tube(P,.014,'trunk',5)
        for q in P[1:]:
            for k in range(5):b.sup(q[0]+rnd.uniform(-.16,.16),q[1]+rnd.uniform(-.16,.16),q[2]+rnd.uniform(-.1,.1),.2,.15,.02,m,1,1,rnd.random()*6,(rnd.uniform(-1,1),rnd.uniform(-1,1)),8,4)
def plate(b,c,r,N,m,dish=.12,th=.02,na=30,nr=5,sq=1.):
    """small dished disc centred at c (blender axes), facing N"""
    N=Vector(N).normalized();U=N.cross(Vector((0,0,1))).normalized();W=N.cross(U);C=Vector(c);V=[]
    for sd in(0,1):
        for k in range(nr+1):
            q=max(.001,k/nr)
            for i in range(na):a=2*math.pi*i/na;V.append(C+U*(r*q*math.cos(a)*sq)+W*(r*q*math.sin(a))+N*(r*dish*q*q-th*sd))
    n=(nr+1)*na;I=lambda s_,k,i:s_*n+k*na+i%na
    b.mesh(V,[(I(s_,k,i),I(s_,k,i+1),I(s_,k+1,i+1),I(s_,k+1,i)) for s_ in(0,1) for k in range(nr) for i in range(na)]+[(I(0,nr,i),I(0,nr,i+1),I(1,nr,i+1),I(1,nr,i)) for i in range(na)],m)
def wallart(b):
    """living room south wall: overlapping discs of tinted glass on brass pins, one of brass"""
    X,Z=31.05,F+6.02
    for dx,dz,r,d,m in((-.55,.55,1.75,.16,'glass_smoke2'),(.95,-.55,1.45,.34,'glass_amber'),(-.35,-1.75,1.0,.52,'glass_rose'),(1.15,1.6,.85,.52,'glass_clear2'),(.15,1.05,.55,.7,'brass_m')):
        c=(X+dx,-64.3+d,Z+dz);plate(b,c,r,(0,1,0),m,.0,.05,96,8)
        b.tube([(X+dx+r*math.cos(2*math.pi*t/96),64.3-d+.02,Z+dz+r*math.sin(2*math.pi*t/96)) for t in range(97)],.018,'glass_rim' if m!='brass_m' else m,6)
        plate(b,(c[0],c[1]+.03,c[2]),.06,(0,1,0),'brass_m',0,.03,20,2);b.tube([(c[0],64.3-d,c[2]),(c[0],64.29,c[2])],.02,'brass_m',6)
def living(b,rnd):
    wallart(b);keep=b;b=type(b)(b.M);z=F+1.25        # no coffee table: its old dressing goes to a throwaway builder, so the random draw for the rest of the house stays as reviewed
    for i,(w,d,m) in enumerate(((1.15,.85,'book2'),(1.05,.8,'book1'),(.9,.7,'book3'))):b.box(26.7,52.4,z+i*.11,w,d,.1,m,.2+i*.12)
    vase(b,27.75,53.5,z,'stone',.62);branches(b,27.75,53.5,z+.7,rnd,6,1.4)
    b.lathe(26.6,53.75,z,[(.0001,0),(.42,0),(.42,.04),(.0001,.05)],'tray',28);pillar(b,26.5,53.65,z+.05,.13,.45);pillar(b,26.78,53.9,z+.05,.11,.3)
    pillar(b,25.4,55.2,F+1.0,.14,.4);b=keep
    garland(b,[(22.0,56.9,F+1.05),(21.95,58,F+1.06),(22.05,59.2,F+1.05)],rnd,.36,16,2)
    # hearth: three slim trees of stacked metal discs at one end, a few large baubles in the greenery at the other; no candles
    for s,x,h,r,m in((48.55,22.2,1.95,.30,'brass_m'),(49.3,22.32,1.35,.25,'copper'),(49.95,22.18,.92,.20,'porcelain')):
        z=F+1.0;b.lathe(x,s,z,[(.0001,0),(r*.55,0),(r*.55,.03),(.012,.04),(.012,h),(.0001,h+.02)],'brass_m',24);n=int(h/.085)
        for k in range(n):q=k/(n-1);rr=r*(1-q)**.9+.018;zz=z+.13+(h-.16)*q;b.lathe(x,s,zz,[(.0001,-.006),(rr,-.006),(rr,.006),(.0001,.006)],m,32)
    for s,x,r,m in((57.35,22.2,.19,'copper'),(57.8,22.36,.13,'smoke'),(58.25,22.15,.23,'brass_m'),(58.7,22.34,.12,'porcelain')):b.ball(x,s,F+1.0+r,r,m,1,28)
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
def hobs(b):
    z=(F+HC);x0,x1=46.83,48.54
    s0,s1=58.52,59.75;b.box((x0+x1)/2,(s0+s1)/2,z,x1-x0,s1-s0,.022,'hob_steel');b.box((x0+x1)/2,(s0+s1)/2,z+.022,x1-x0-.05,s1-s0-.05,.004,'hob_glass')
    for k in range(7):b.box(x0+.12,(s0+s1)/2-.27+k*.09,z+.0262,.012,.03,.001,'hob_mark')          # display along the front edge
    K,I='knob_st','hob_iron';zk=F+76/30.48
    def frus(s,xa,ra,xb,rb,m,n=48):
        V=[(x,-s+r*math.cos(2*math.pi*i/n),zk+r*math.sin(2*math.pi*i/n)) for x,r in((xa,ra),(xb,rb)) for i in range(n)]
        b.mesh(V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))],m,False)
    for k in range(7):         # five for gas, two for induction, 15 cm apart on the fixed panel
        s=cabinets.S(272.6+15*k);f=46.65
        frus(s,f,.120,f-.018,.120,'knob_on' if k in(0,4) else 'knob_ring')          # knob body 60 mm; the ring is lit where a pot stands on the flame
        frus(s,f-.018,.114,f-.066,.099,K);frus(s,f-.066,.089,f-.112,.089,K);frus(s,f-.112,.0955,f-.130,.0955,'knob_band');frus(s,f-.130,.0985,f-.152,.0985,K);frus(s,f-.152,.0985,f-.155,.0955,K)
        for q in range(7):     # output levels round the skirt, a dot between two numbers
            a_=math.pi*(1.02-q/6*1.04);w_,u0,u1=(.05,.038,.046) if q%2 else (.034,.031,.054)          # printed flat on the cone
            P=[(f-u,-(s-R_*math.cos(a_+e)),zk+R_*math.sin(a_+e)) for u,e in((u0,-w_),(u1,-w_),(u1,w_),(u0,w_)) for R_ in(.1146-(u-.018)*.3125,)]
            b.mesh(P,[(0,1,2,3)],I,False)
        b.box(f-.1555,s,zk+.03,.002,.0045,.062,I)
    s0,s1=55.48,58.45;cx=(x0+x1)/2;b.box(cx,(s0+s1)/2,z,x1-x0,s1-s0,.022,'hob_steel')
    for x,s,w,d in((x0+.02,(s0+s1)/2,.04,s1-s0),(x1-.02,(s0+s1)/2,.04,s1-s0),(cx,s0+.02,x1-x0-.08,.04),(cx,s1-.02,x1-x0-.08,.04)):b.box(x,s,z+.022,w,d,.02,'hob_steel')
    H=z+.125;BR=((47.3,56.02,.15),(48.04,56.02,.11),(47.67,56.97,.19),(47.3,57.9,.11),(48.04,57.9,.15))
    for x,s,r_ in BR:
        b.lathe(x,s,z+.02,[(.0001,0),(r_*1.2,0),(r_*1.2,.01),(r_*1.05,.014),(r_*1.05,.04),(r_*.78,.052),(r_*.72,.04),(r_*.6,.04),(r_*.56,.06),(r_*.2,.066),(.0001,.066)],'brass_m',36);b.lathe(x,s,z+.086,[(.0001,0),(r_*.2,0),(r_*.16,.008),(.0001,.008)],'hob_iron',16)
    for a_,c_ in((s0+.07,56.49),(56.53,57.41),(57.45,s1-.07)):                    # three cast iron pan supports
        for x in(x0+.09,x1-.09):b.box(x,(a_+c_)/2,H-.045,.045,c_-a_,.045,'hob_iron')
        for s in(a_+.02,c_-.02):b.box(cx,s,H-.045,x1-x0-.18,.045,.045,'hob_iron')
        for x in(x0+.09,x1-.09):
            for s in(a_+.03,c_-.03):b.box(x,s,z+.02,.05,.05,H-z-.06,'hob_iron')
    for x,s,r_ in BR:
        a_,c_=(55.55,56.49) if s<56.48 else (56.53,57.41) if s<57.38 else (57.45,58.38);l,q=(x0+.09,cx) if x<47.55 else (cx,x1-.09) if x>47.75 else (x0+.09,x1-.09)
        for u0,u1,v0,v1 in((l,x-.09,s,s),(x+.09,q,s,s),(x,x,a_,s-.09),(x,x,s+.09,c_)):b.box((u0+u1)/2,(v0+v1)/2,H-.04,max(u1-u0,.035),max(v1-v0,.035),.04,'hob_iron')
    for a_,c_ in((55.55,56.49),(57.45,58.38)):b.box(cx,(a_+c_)/2,H-.04,.035,c_-a_,.04,'hob_iron')
HOOD=(47.7,cabinets.S(317.6),HC+.02+2.5)          # centred on the cooktop cabinet, 30 in above the hobs
def hood(b):
    """Elica Vavano Island 48: 48 x 24 x 5 in canopy with a bevelled lower rim, 13 x 12 in two-part chimney, four LEDs, baffle filters"""
    x,s,z=HOOD;z+=F;L,W,m=4.,2.,'hood_st';top=F+9.995;a,e=.25,.19
    def ring(L0,W0,z0,L1,W1,z1,mt=m):
        q=lambda l,w,h:[(x+i*w/2,-(s+j*l/2),h) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];A,C=q(L0,W0,z0),q(L1,W1,z1)
        for i in range(4):j=(i+1)%4;b.mesh([A[i],A[j],C[j],C[i]],[(0,1,2,3)],mt,False)
    zb=z+.15;zt=z+5/12-.03                                   # bevel, fascia, sloping top edge
    ring(L-2*e,W-2*e,z,L,W,zb);ring(L,W,zb,L,W,zt);ring(L,W,zt,L-.12,W-.12,zt+.03);b.box(x,s,zt+.026,W-.12,L-.12,.005,m)
    ring(L-2*e,W-2*e,z,L-2*e-.03,W-2*e-.03,z+.06);l,w=L-2*e-.03,W-2*e-.03;b.box(x,s,z+.07,w,l,.01,'gg_black')
    for X in(x-w/2+.16,x+w/2-.16):b.box(X,s,z+.05,.32,l,.012,m)                                # plates with lamps along front and back
    n=34
    for i in range(n):b.box(x,s-l/2+(i+.5)*l/n,z+.045,w-.66,l/n*.55,.02,m)                      # baffles
    for X in(x-w/2+.16,x+w/2-.16):
        for c in(-1.25,1.25):b.tube([(X,s+c,z+.05),(X,s+c,z+.04)],.1,m,32);b.tube([(X,s+c,z+.042),(X,s+c,z+.036)],.078,'hood_led',32)
    for c in(-.14,.14):b.tube([(x-w/2+.16,s+c,z+.05),(x-w/2+.16,s+c,z-.01)],.055,m,32)          # two control knobs
    cw,cd=13/12,1.;j=z+5/12+(top-z-5/12)*.55
    b.box(x,s,z+5/12-.004,cd,cw,j-z-5/12,m);b.box(x,s,j+.006,cd-.02,cw-.02,top-j-.006,m);b.box(x,s,j-.002,cd-.05,cw-.05,.012,'gg_black')
    for sg in(-1,1):b.box(x,s+sg*(cw/2-.008),z+5/12,.02,.02,j-z-5/12,'gg_black');b.box(x-.02,s+sg*(cw/2-.016),j+.006,.016,.02,top-j-.006,'gg_black')     # seam down the sides
def clad(b,x,s,z,r,h,ang):
    """bonded stainless steel pan with lid; ang: direction of the long handle, None for a stockpot with two loops"""
    m='clad';b.lathe(x,s,z,[(.0001,0),(r*.9,0),(r*.97,.015),(r,.05),(r,h-.02),(r+.018,h),(r+.006,h+.004),(r-.012,h-.02),(r-.012,.1)],m,64)
    b.lathe(x,s,z+h,[(r+.012,.003),(r+.012,.012),(r-.03,.022),(r*.6,.05),(r*.25,.064),(.0001,.066)],m,64)
    def strap(P,w,th):       # flat bar along points x,s,z
        V=[];n=len(P)
        for i,p in enumerate(P):
            p=Vector(p);d=(Vector(P[min(i+1,n-1)])-Vector(P[max(i-1,0)])).normalized();u=Vector((-d.y,d.x,0)).normalized() if math.hypot(d.x,d.y)>.05 else Vector((0,1,0));v=d.cross(u).normalized()
            V+=[tuple(p+u*a*w/2+v*c*th/2) for a,c in((-1,-1),(1,-1),(1,1),(-1,1))]
        V=[(a,-c,d) for a,c,d in V];b.mesh(V,[(4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k) for i in range(n-1) for k in range(4)]+[(3,2,1,0),(4*n-4,4*n-3,4*n-2,4*n-1)],m,False)
    b.tube([(x+.11*math.cos(a),s,z+h+.06+.085*math.sin(a)) for a in np.linspace(0,math.pi,15)],.016,m,12)          # lid loop
    if ang is None:
        for g in(math.pi/2,-math.pi/2):b.tube([(x+.15*math.cos(a),s+math.copysign(r-.01+.13*math.sin(a),g),z+h-.11+.05*math.sin(a)) for a in np.linspace(0,math.pi,17)],.02,m,12)
    else:
        c,d=math.cos(ang),math.sin(ang);q=lambda u,k:(x+c*u,s+d*u,z+k)
        strap([q(r-.005,h-.10),q(r+.03,h-.085),q(r+.09,h-.03),q(r+.17,h+.01),q(r+.45,h+.06),q(r+.62,h+.085),q(r+.66,h+.08)],.072,.022)
        for o in(-.022,.022):b.ball(x+c*(r+.006)-d*o,s+d*(r+.006)+c*o,z+h-.10,.011,m,1,10)
def kitchen(b,rnd):
    hobs(b);hood(b)
    # undermount sink 90.5 x 45 cm and black metal tap, 26.6 cm high
    x0,x1,s0,s1=46.9,48.36,cabinets.S(64.8),cabinets.S(155.2);b.box((x0+x1)/2,(s0+s1)/2,(F+HC)+.0008,x1-x0,s1-s0,.002,'hob_steel');b.box((x0+x1)/2,(s0+s1)/2,(F+HC)+.0022,x1-x0-.05,s1-s0-.05,.001,'sink_in')
    s=cabinets.S(110);x=48.47;h=.873;b.tube([(x,s,(F+HC)),(x,s,(F+HC)+.17)],.062,'tap',24);b.tube([(x,s,(F+HC)+.17),(x,s,(F+HC)+h-.16)]+[(x-.16+.16*math.cos(a*math.pi/16),s,(F+HC)+h-.16+.16*math.sin(a*math.pi/16)) for a in range(1,9)]+[(x-.72,s,(F+HC)+h)],.046,'tap',24)
    b.tube([(x-.70,s,(F+HC)+h-.005),(x-.70,s,(F+HC)+h-.10)],.036,'tap',20);b.tube([(x,s,(F+HC)+.25),(x,s+.19,(F+HC)+.25)],.05,'tap',20);b.tube([(x,s+.19,(F+HC)+.25),(x,s+.19,(F+HC)+.52)],.016,'tap',12)
    z=(F+HI);x=40.6
    vase(b,40.7,59.0,z,'stone',.95);branches(b,40.7,59.0,z+1.0,rnd,11,2.1);garland(b,[(40.6,55.8,z+.08),(40.7,57.0,z+.1),(40.6,58.1,z+.08)],rnd,.3,14,5,.12)
    for s,h,r in((56.1,.6,.13),(56.9,.85,.14),(57.7,.5,.13)):pillar(b,40.62,s,z,r,h)
    z=(F+HC)             # window counters: lit garland, copper pots, boards, flowers
    garland(b,[(48.42,47.35,z+.12),(48.42,50.2,z+.12)],rnd,.24,18,5);garland(b,[(48.42,60.2,z+.12),(48.42,65.9,z+.12),(43.9,66.1,z+.12)],rnd,.26,18,5)
    clad(b,47.33,56.02,z+.170,.42,.52,None);clad(b,48.0,57.9,z+.170,.33,.36,math.radians(158))
    for i,(s,w,h) in enumerate(((54.75,.85,1.3),(54.4,.7,1.0))):b.box(48.35-i*.12,s,z,.08,w,h,('walnut','oakleg')[i])
    vase(b,47.7,61.6,z,'copper_m',.7);branches(b,47.7,61.6,z+.8,rnd,8,1.5)
    for s,h in((62.6,.75),(63.05,.5),(63.4,.95)):pillar(b,47.9,s,z,.13,h)
    for i,(dx,h) in enumerate(((0,.9),(.35,.7),(.62,1.05))):b.lathe(48.1,53.6+dx,(F+HC),[(.0001,0),(.13,0),(.13,h*.6),(.04,h*.78),(.04,h),(.0001,h)],('wrap_green','brass','ivory')[i],18)
def entry(b,rnd):
    """hall: big round mirror on the charred boards, dressed bench"""
    z=F-.5;cx,cz,R=43.6,z+5.75,2.15
    def ring(r,s,m,w,n=96):b.tube([(cx+r*math.cos(2*math.pi*i/n),s,cz+r*math.sin(2*math.pi*i/n)) for i in range(n+1)],w,m,10)
    n=96;V=[(cx+R*math.cos(2*math.pi*i/n),-33.06,cz+R*math.sin(2*math.pi*i/n)) for i in range(n)];b.mesh(V,[tuple(range(n))],'mirror_r',False)
    ring(R,33.08,'brass',.055);ring(R-.12,33.17,'halo',.035)
    garland(b,[(cx+(R+.02)*math.cos(a),33.0,cz+(R+.02)*math.sin(a)) for a in [math.pi*(.92+.55*i/8) for i in range(9)]],rnd,.24,14,5,.13)
    t=z+1.5             # bench top
    b.sup(41.35,32.75,t+.62,1.45,.42,1.25,'boucle_c',.5,.5,.12,(-.2,0));b.sup(42.2,32.65,t+.5,1.1,.36,.98,'caramel',.5,.5,-.1,(-.25,0))
    b.sup(43.7,32.45,t+.08,1.0,1.4,.14,'throw',.35,.5);b.sup(43.7,31.84,t-.42,1.0,.09,1.0,'throw',.3,.4)
    b.box(45.0,32.6,t,.95,.7,.1,'book1',.1);b.box(45.0,32.6,t+.1,.85,.62,.1,'book2',-.08);pillar(b,44.85,32.6,t+.2,.13,.42);pillar(b,45.2,32.5,t+.2,.11,.65)
    vase(b,45.8,32.65,t,'stone',.62);branches(b,45.8,32.65,t+.7,rnd,6,1.3)
    b.lathe(41.7,32.5,z,[(.0001,0),(.5,0),(.62,.35),(.58,.85),(.52,.85),(.5,.3),(.0001,.2)],'basket',32);b.sup(41.7,32.5,z+.8,.95,.8,.5,'wool',.7,.7)
    for x,s,w,h,m,rb in((43.0,32.5,.95,.75,'wrap_ivory','ribbon'),(44.0,32.45,.75,.95,'kraft','ribbon_i')):b.box(x,s,z,w,w*.85,h,m,.1);b.box(x,s,z-.002,.1,w*.85+.02,h+.012,rb,.1);b.box(x,s,z-.002,w+.02,.1,h+.012,rb,.1)
    lantern(b,39.9,32.5,z,1.7);lantern(b,39.0,32.7,z,1.15)
def melt(b,x,s,z,r,m,rnd):
    """Melt pendant: a globe that sagged while hot. Flattened crown, soft lobes, one or two thumb-like dents, LED module inside"""
    nu,nv=64,40;ph=[rnd.uniform(0,6.28) for _ in range(6)];V=[]
    dn=[(rnd.uniform(0,6.28),rnd.uniform(-.5,.45),rnd.uniform(.2,.3),rnd.uniform(.45,.6)) for _ in range(2)];dn=[(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e),d,w) for a,e,d,w in dn];lean=rnd.uniform(0,6.28)
    for j in range(nv+1):
        f=-math.pi/2+math.pi*j/nv
        for i in range(nu):
            a=2*math.pi*i/nu;d=(math.cos(f)*math.cos(a),math.cos(f)*math.sin(a),math.sin(f));cf=math.cos(f)
            k=1+cf*(.075*math.sin(2*a+ph[0]+1.3*d[2])+.05*math.sin(3*a+ph[1]-2.1*d[2]))+.05*math.sin(3.1*d[2]+ph[2])*cf
            for u in dn:
                g=math.acos(max(-1,min(1,d[0]*u[0]+d[1]*u[1]+d[2]*u[2])));k-=u[3]*math.exp(-(g/u[4])**2)
            q=[d[0]*k,d[1]*k,d[2]*k*.93];q[0]+=.16*(.4-q[2])*math.cos(lean)*.6;q[1]+=.16*(.4-q[2])*math.sin(lean)*.6
            if q[2]>.72:q[2]=.72+(q[2]-.72)*.18
            V.append((x+q[0]*r,-s+q[1]*r,z+q[2]*r))
    b.mesh(V,[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)],m)
    b.lathe(x,s,z+r*.74,[(r*.2,-.03),(r*.2,.02),(.04,.03),(.04,.35),(.0001,.36)],'copper' if m=='melt_cu' else 'steel_lt',20);b.lathe(x,s,z+r*.42,[(.0001,-.02),(r*.13,0),(r*.13,r*.2),(.0001,r*.21)],'melt_led',18)
def island(b):
    """SieMatic SLX: 6 mm top flush with the fronts, sloping grip channel all round with the light hidden in it. East 4 x 90 cm with a second
    channel between the pullouts, west 3 x 120 cm with a plain joint, 5 cm end panels with a small radius, mirror toe kick"""
    cm=cabinets.cm;x0,x1,s0,s1=cabinets.ISLAND;zt=(F+HI);zc=F+88*cm;zf=F+84.5*cm;z0=F+10*cm;za,zb=F+45.5*cm,F+49*cm;m='storm_negro';fr=.062;e5=5*cm;k_=8.5*cm
    def rnd_(k,r=.05,n=6):
        P=[]
        for cx,cy,a0 in((x1-k-r,s0+k+r,-90),(x1-k-r,s1-k-r,0),(x0+k+r,s1-k-r,90),(x0+k+r,s0+k+r,180)):P+=[(cx+r*math.cos(math.radians(a0+90*i/n)),cy+r*math.sin(math.radians(a0+90*i/n))) for i in range(n+1)]
        return P
    b.prism(rnd_(0),[zc,zt],m);b.prism([(x0+.2,s0+.2),(x1-.2,s0+.2),(x1-.2,s1-.2),(x0+.2,s1-.2)],[z0,zf-.02],m)
    b.prism([(x0+k_,s0+k_),(x1-k_,s0+k_),(x1-k_,s1-k_),(x0+k_,s1-k_)],[F,z0],'mirror_m')
    o=lambda k,z:[(x0+k,-(s0+k),z),(x1-k,-(s0+k),z),(x1-k,-(s1-k),z),(x0+k,-(s1-k),z)]
    T,U,L0,L1=o(.012,zc-.001),o(.165,zf-.03),o(.066,zf+.003),o(.094,zf+.003)          # mitred from the very edge of the top; strip on the ledge, clear of the end panels
    for i in range(4):
        j=(i+1)%4;b.mesh([T[i],T[j],U[j],U[i]],[(0,1,2,3)],'slx',False);b.mesh([L0[i],L0[j],L1[j],L1[i]],[(0,1,2,3)],'slx_led',False)
    g=.006
    R=rnd_(0);ymid=(s0+s1)/2          # end panels, rounded at the corners
    for sg in(0,1):
        P=[q for q in R if (q[1]>ymid)==bool(sg)];c=s1-e5+g if sg else s0+e5-g
        b.prism((P+[(x0,c),(x1,c)]) if sg else (P[len(P)//2:]+P[:len(P)//2]+[(x1,c),(x0,c)]),[z0,zf],m)
    for i in range(4):
        s=s0+e5+90*cm*(i+.5)
        for A,C in((z0,za),(zb,zf)):b.box(x1-fr/2,s,A,fr,90*cm-2*g,C-A,m)
    a_,c_=s0+e5,s1-e5;b.box(x1-.13,(a_+c_)/2,za-.02,.06,c_-a_,zb-za+.04,'slx');b.box(x1-.085,(a_+c_)/2,za-.012,.025,c_-a_,.004,'slx_led')
    for i in range(3):
        s=s0+e5+120*cm*(i+.5)
        for A,C in((z0,zb-g/2),(zb+g/2,zf)):b.box(x0+fr/2,s,A,fr,120*cm-2*g,C-A,m)
def wine(b,rnd):
    """Gaggenau RVW 417 770 behind the cabinet maker's panel: dark brushed steel interior, three zones each lit by a hidden 3000 K bar,
    anthracite aluminium trays with oak slats, touch display under the top zone, divider with the name under the middle one"""
    W=cabinets.W;cm=cabinets.cm;Z=lambda a_:F+a_*cm;Y=43.11;a,c=Z(34.3),Z(197.6);x0,x1=W(7),W(42.5);m=(x0+x1)/2;w=x1-x0;H=c-a;h=lambda px:c-(px-125)/1132*H    # px: height in the maker's front view
    D=1.62;yb=Y-.24-D;yf=Y-.24;ym=(yb+yf)/2
    b.box(m,yb-.02,a,w,.04,H,'wn_steel')
    for x in(x0-.012,x1+.012):b.box(x,ym,a,.024,D,H,'wn_steel')
    b.box(m,ym,a-.02,w,D,.024,'wn_steel');b.box(m,ym,c-.004,w,D,.024,'wn_steel')
    # door: seal frame behind the cut-out, clear UV glass
    g0,g1=W(10.1),W(39.4)
    for S0,S1,A,C in((g0,g1,a,a+.03),(g0,g1,c-.03,c),(g0,g0+.03,a+.03,c-.03),(g1-.03,g1,a+.03,c-.03)):b.box((S0+S1)/2,Y+.035,A,S1-S0,.06,C-A,'gg_frame')
    b.box((g0+g1)/2,Y+.045,a+.03,g1-g0-.06,.016,H-.06,'glass_wn')
    for top,vent in((125,162),(482,490),(797,803)):          # light bar behind a lip at the head of every zone, air slot on the back wall
        z=h(top);b.box(m,yb+.46,z-.030,w-.06,.10,.022,'wn_led');b.box(m,yb+.53,z-.055,w-.02,.02,.053,'wn_alu');b.box(m,yf-.12,z-.030,w-.06,.05,.018,'wn_led');b.box(m,yf-.08,z-.06,w-.02,.02,.058,'wn_alu')
        b.box(m,yb+.004,h(vent)-.045,w*.74,.012,.045,'gg_black')
    b.box(m,yf-.3,h(482),w,.6,h(415)-h(482),'gg_glass');b.box(m,ym-.3,h(482),w,D-.6,h(415)-h(482),'wn_steel')
    for k,tx in((-.16,'54\u00b0'),(0,'61\u00b0'),(.16,'54\u00b0')):b.text(tx,(m+k,yf+.006,h(455)),(1,0,0),.042,'gg_disp');b.box(m+k,yf+.004,h(438),.05,.003,.014,'gg_disp')
    b.box(m,ym,h(797),w,D,h(767)-h(797),'wn_alu');b.text('GAGGENAU',(m,yf+.006,h(786)),(1,0,0),.036,'gg_ink')
    L=lambda:rnd.choice(('wn_cream','wn_cream','wn_cream2'))
    def lie(x,z,base,glass,foil,r=.123):          # bottle on its side, neck or foot to the front; label on the upper side
        y=lambda q:yf-.10-q;pr=[(0,.046),(.012,.052),(.30,.049),(.42,.060),(.56,r*.97),(.62,r),(.97,r),(.985,r*.9)]
        if base:pr=[(.985-q,R) for q,R in pr[::-1]]
        b.tube([(x,y(q),z+r) for q,_ in pr],[R for _,R in pr],glass,20)
        if base:b.tube([(x,y(-.002),z+r),(x,y(.02),z+r)],[r*.55,r*.6],'gg_black',20)
        else:b.tube([(x,y(-.004),z+r),(x,y(.30),z+r)],.0545,foil,18)
        q0=.985-.90 if base else .64;b.tube([(x,y(q0),z+r),(x,y(q0+.26),z+r)],r+.0015,L(),24)
    def stand(x,z):b.lathe(x,yf-.55,z,[(.0001,.0),(.14,0),(.147,.02),(.147,.48),(.13,.60),(.07,.74),(.05,.82),(.05,1.0),(.0001,1.0)],'gg_btl',28);b.lathe(x,yf-.55,z,[(.149,.13),(.149,.40)],'wn_cream',28);b.lathe(x,yf-.55,z,[(.073,.74),(.054,.82),(.054,1.015),(.0001,1.02)],'wn_gold',24)
    def tray(px,kind='slat'):        # front bar 20 px high; returns the height the bottles rest at
        z1=h(px);z0=h(px+20);b.box(m,yf-.02,z0,w-.03,.04,z1-z0,'wn_alu')
        for x in(x0+.05,x1-.05):b.box(x,ym,z0+.01,.03,D-.1,.045,'wn_alu')
        zt=z0+.055
        if kind=='oak':b.box(m,ym+.1,zt,w*.76,D-.45,.03,'wn_oak');[b.box(m,ym+.1+q*(D-.45)/2,zt+.03,w*.76,.03,.03,'wn_oak') for q in(-1,1)];return zt+.03
        for k in range(5):b.box(x0+.12+k*(w-.24)/4,ym,zt-.03,.045,D-.2,.045,'wn_oak')
        return zt+.015
    X=lambda u:m+u*w          # u from the same front view
    R1,R2,G='gg_btl','gg_btl2','wn_green'
    z=tray(206);[lie(X(u),z,0,R1,'wn_gold') for u in(-.08,.26)]
    z=tray(296);[lie(X(u),z,f_,R1,'wn_gold') for u,f_ in((-.27,0),(-.09,1),(.09,0),(.27,1))]
    for u,f_ in((-.24,1),(-.07,0),(.23,0)):lie(X(u),h(415)+.005,f_,'wn_rose','wn_pink')
    z=tray(652);[stand(X(u),z) for u in(-.09,.25)]
    z=tray(743);lie(X(-.25),z,0,R1,'wn_gold',.138);lie(X(.09),z,1,R1,'wn_gold',.145)
    tray(870,'oak')
    z=tray(960);[lie(X(u),z,0,R1,'gg_foil') for u in(-.08,.26)]
    z=tray(1050);[lie(X(u),z,f_,R1,'gg_foil') for u,f_ in((-.27,0),(-.09,1),(.09,0),(.27,1))]
    z=tray(1140);[lie(X(u),z,0,G,'wn_green') for u in(-.25,.09)]
    z=h(1250);b.box(m,yf-.02,a,w-.03,.04,.05,'wn_alu')
    for k in range(5):b.box(x0+.12+k*(w-.24)/4,ym,a+.005,.045,D-.2,.045,'wn_oak')
    for u in(-.07,.24):lie(X(u),a+.05,1,R1,'gg_foil',.145)
def appliances(b,rnd):
    """Gaggenau Expressive: combi-microwave, coffee machine, warming drawer | combi-steam, oven; wine cabinet, integrated cooling; induction top"""
    X=46.6;cm=cabinets.cm
    def unit(s0,s1,a,h,kind,clock='18:30'):
        c=a+h;w=s1-s0;m=(s0+s1)/2;f=X-.075;e=.03;g=.10;fs0,fs1,fa,fc=s0+g,s1-g,a+g,c-g
        def bars(x0,x1,p,q,r_,t_,k,mat):       # rectangular ring between x0..x1
            for S0,S1,A,C in((p,q,r_,r_+k),(p,q,t_-k,t_),(p,p+k,r_+k,t_-k),(q-k,q,r_+k,t_-k)):b.box((x0+x1)/2,(S0+S1)/2,A,x1-x0,S1-S0,C-A,mat)
        bars(X-.02,X+.06,s0,s1,a,c,g+.02,'gg_black');bars(f,X,s0+e,s1-e,a+e,c-e,.042,'gg_steel')
        if kind=='drawer':b.box((f+X)/2,m,fa,X-f-.004,fs1-fs0,fc-fa,'gg_smoke');b.text('GAGGENAU',(f-.003,m,a+h*.47),(0,1,0),.036,'gg_ink');return
        ww=(fs1-fs0)*(.74 if h<1.7 else .79);o0,o1=m-ww/2,m+ww/2;p0=fa+(.27 if h<1.7 else .27);p1=fc-.40            # window opening
        for S0,S1,A,C in((fs0,fs1,fa,p0),(fs0,fs1,p1,fc),(fs0,o0,p0,p1),(o1,fs1,p0,p1)):b.box((f+X)/2,(S0+S1)/2,A,X-f,S1-S0,C-A,'gg_smoke')
        dp=1.15;lin_='gg_cav'           # cavity behind the window
        b.box(X+dp,m,p0-.05,.03,ww+.1,p1-p0+.1,lin_);b.box(X+dp/2,m,p0-.05,dp,ww+.1,.04,lin_);b.box(X+dp/2,m,p1+.01,dp,ww+.1,.04,lin_)
        for y in(o0-.03,o1+.03):b.box(X+dp/2,y,p0,dp,.04,p1-p0,lin_)
        if kind=='coffee':
            b.box(X+.45,m,p0,.9,ww,.03,'gg_black');b.box(X+.32,m,p1-.30,.34,.30,.30,'gg_black');b.box(X+.25,m,p1-.36,.12,.16,.07,'gg_steel')
            b.lathe(X+.25,m,p0+.03,[(.0001,0),(.07,0),(.12,.05),(.135,.17),(.125,.17),(.11,.06),(.0001,.04)],'gg_cup',28);b.lathe(X+.25,m,p0+.17,[(.0001,0),(.122,0)],'gg_coffee',28);b.box(X+.55,m,p1-.03,.5,ww*.8,.015,'gg_led')
        else:
            n=2 if h<1.7 else 3
            for i in range(n):
                zz=p0+(p1-p0)*(i+.7)/(n+.6)
                for k in range(9):b.box(X+.12+.11*k,m,zz,.012,ww,.012,'gg_steel')
                for y in(o0+.02,o1-.02):b.box(X+.55,y,zz,1.0,.012,.012,'gg_steel')
            if kind in('steam','oven'):b.box(X+.9,o0+.03,p0+.12,.10,.02,p1-p0-.24,'gg_led');b.box(X+.9,o1-.03,p0+.12,.10,.02,p1-p0-.24,'gg_led')
            if kind=='oven':       # Christmas roast in an enamel pan
                zz=p0+(p1-p0)*.7/3.6+.015;b.box(X+.5,m,zz,.72,1.0,.12,'gg_black');b.sup(X+.5,m,zz+.24,.56,.74,.36,'roast',.9,.8)
                for i in range(12):a_=i*.5236;b.ball(X+.5+.3*math.cos(a_),m+.43*math.sin(a_),zz+.13,.055,('orange','ivory')[i%2],1,10)
            b.box(f+.012,m,p0,.012,ww,p1-p0,'glass_smk')
        dw,dh=.60,.27;dz=fc-.045-dh;b.box(f-.002,m,dz,.010,dw,dh,'gg_glass');cz=dz+.045;x_=f-.075         # display with the floating ring over its lower edge
        ring=lambda r,x,t_,mt:b.tube([(x,m+r*math.cos(2*math.pi*i/48),cz+r*math.sin(2*math.pi*i/48)) for i in range(49)],t_,mt,10)
        ring(.088,x_,.013,'gg_steel');ring(.088,x_+.018,.013,'gg_steel');ring(.088,x_+.036,.013,'gg_steel');b.tube([(f-.004,m,cz),(f-.05,m,cz)],.066,'gg_glass',32)
        b.text(clock,(f-.009,m,dz+dh-.075),(0,1,0),.05,'gg_disp');b.text('GAGGENAU',(f-.003,m,fa+.10),(0,1,0),.036,'gg_ink')
    L0,L1=(cabinets.S(v) for v in cabinets.OVEN60);R0,R1=(cabinets.S(v) for v in cabinets.OVEN76);L0+=.02;L1-=.01;R0+=.01;R1-=.02;Z=lambda a:F+a*cm
    for s0,s1,a,c,kind,clock in((L0,L1,49,71,'drawer',''),(L0,L1,71,116,'coffee','18:30'),(L0,L1,116,161,'mw','18:30'),(R0,R1,49,116,'oven','180\u00b0C'),(R0,R1,116,161,'steam','18:30')):unit(s0,s1,Z(a)+.008,(c-a)*cm-.016,kind,clock)
    wine(b,rnd);W=cabinets.W;TOP=cabinets.TOP;Y=43.11
    # integrated fridge and freezer: handleless fronts with fine shadow gaps
    g=.006;front=lambda u0,u1,A,C:b.box((W(u0)+W(u1))/2,Y+.04,Z(A)+g,W(u1)-W(u0)-2*g,.08,(C-A)*cm-2*g,'graphite')
    front(1.9,47.6,5,34.3);front(1.9,47.6,197.6,222);front(47.6,137.6,5,222);front(137.6,227.6,5,222)          # wine cabinet, freezer, fridge: full height doors
    for u0,u1 in((1.9,10.1),(39.4,47.6)):b.box((W(u0)+W(u1))/2,Y+.04,Z(34.3)-g,(u1-u0)*cm-g,.08,(197.6-34.3)*cm+2*g,'graphite')
    for u0,u1 in((1.9,47.6),(47.6,92.6),(92.6,137.6),(137.6,182.6),(182.6,227.6)):front(u0,u1,222,TOP)
    for u in(.95,228.55):b.box(W(u),Y+.04,F,1.9*cm,.08,TOP*cm,'graphite')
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
    b=B(mats);b.lathe(0,0,0,[(.0001,0),(.85,0),(1.0,.55),(1.05,.95),(.97,.95),(.0001,.8)],'basket',36);b.tube([(0,0,0),(0,0,H*.98)],[.17,.02],'trunk',10);big=H>10
    at=lambda k,a,h,pt,t:(k*t*math.cos(a)*math.cos(pt),-k*t*math.sin(a)*math.cos(pt),h+k*t*math.sin(pt))
    for i in range(int((88 if big else 46)*H)):          # two sizes of warm light, deeper ones glow through the branches
        k,a,h,pt=rnd.choice(tips);t=rnd.uniform(.35,1.0);X,Y,Z=at(k,a+rnd.uniform(-.25,.25),h,pt,t);b.ball(X,Y,Z+rnd.uniform(0,.09),(.05 if i%9==0 else .027) if big else .032,'fairy_t',1,8 if i%9==0 else 6)
    def cap(X,Y,Z,q):b.lathe(X,Y,Z+q*.95,[(.03,0),(.03,.05),(.0001,.05)],'brass',8)
    n=int((13 if big else 9)*H);R0=lambda h:R*(1-max(0,min(1,(h/H-.055)/.95)))**.86+.16
    for i in range(n):
        k,a,h,pt=tips[int(i*len(tips)/n)];t=rnd.uniform(.84,1.0);q=rnd.uniform(.1,.19)*(1.0 if h<H*.7 else .7)
        if big:q=rnd.choice((.12,.15,.19,.24,.28))*(1 if h<H*.55 else .78 if h<H*.8 else .55)
        X,Y,Z=at(k,a,h,pt,t);Z-=q+.05
        if not big:b.ball(X,Y,Z,q,rnd.choice(('copper_m','champ','ivory_g','copper_m','caramel','champ')),1,18);cap(X,Y,Z,q);continue
        w=i%10
        if w in(3,8):          # clear glass with a gilt core
            b.ball(X,Y,Z,q,'glass_ball',1,24);b.ball(X,Y,Z,q*.34,'champ',1,12)
        elif w==5:             # long drop
            b.lathe(X,Y,Z,[(.0001,-q*2.1),(q*.18,-q*1.5),(q*.62,-q*.55),(q*.72,0),(q*.45,q*.6),(.03,q*.95)],'champ_rib',24)
        elif w in(1,6):        # ribbed ball
            b.lathe(X,Y,Z,[(max(1e-4,q*(math.cos(f)*(1+.055*math.cos(f*22)))),q*math.sin(f)) for f in [-math.pi/2+math.pi*e/44 for e in range(45)]],'copper_m' if w==1 else 'ivory_g',24)
        else:b.ball(X,Y,Z,q,('copper_m','champ','ivory','copper_s')[(i//2)%4],1,26)
        cap(X,Y,Z,q)
    if big:                    # velvet ribbon wound round the tree, and a small bow under the star
        V=[];Fr=[];hs=.17*H
        while hs<.88*H:              # ribbon wound round and round the tree, dipping in soft swags between the branch tips
            n_=int(40+R0(hs)*40);ph=rnd.uniform(0,6.28);k0=len(V);sw=max(4,int(R0(hs)*2.2));tilt=rnd.uniform(-.25,.25)
            for e in range(n_+1):
                a=6.283*e/n_+ph;d=abs(math.sin((a-ph)*sw/2));h=hs+tilt*math.sin(a-ph)-.32*d*min(1,R0(hs)/R*1.6);rr=R0(h)*.97+.08-.05*d
                for sg in(-1,1):V.append((rr*math.cos(a),rr*math.sin(a),h+sg*.085))
            Fr+=[(k0+2*e,k0+2*e+1,k0+2*e+3,k0+2*e+2) for e in range(n_)];hs+=1.75-.5*hs/H
        b.mesh(V,Fr,'velvet')
        for a in range(6):       # loops of the bow
            q=a*6.283/6+.3;V=[];n_=22
            for e in range(n_+1):
                f=6.283*e/n_;r_=.06+.34*(1-math.cos(f))/2;z_=H*.955+.10*math.sin(f)+.04*(1-math.cos(f))
                for sg in(-1,1):V.append((math.cos(q)*r_-math.sin(q)*.07*sg,math.sin(q)*r_+math.cos(q)*.07*sg,z_))
            b.mesh(V,[(2*e,2*e+1,2*e+3,2*e+2) for e in range(n_)],'velvet')
    V=[];Fc=[];z0=H+.28
    for i in range(16):V.append(((.42 if i%2==0 else .16)*math.sin(i*math.pi/8),0,z0+(.42 if i%2==0 else .16)*math.cos(i*math.pi/8)))
    V+=[(0,.1,z0),(0,-.1,z0)]
    for i in range(16):Fc+=[(i,(i+1)%16,16),((i+1)%16,i,17)]
    b.mesh(V,Fc,'star_t',False);b.obj('treeparts',(0,0,0),root);return root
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

def roofdeck(M,root,z0):
    """roof deck in low, plain modern pieces: L sofa, two lounge chairs and a linear fire table on a rug, planters along the glass. Returns [(object, x, s)]"""
    import plants
    R=np.random.RandomState(9);out=[]
    def done(b,x,s):out.append((b.obj('roofd',(x,-s,z0),root),x,s))
    new=lambda:B(M,1)
    b=new();b.box(32.6,37.2,z0+.012,13.2,10.2,.035,'rd_rug');done(b,32.6,37.2)
    def seat(x,s,w,d,back):         # one sofa module run: slim dark frame, teak rail, thick cushions; back: list of N S E W
        b=new();b.box(x,s,z0+.28,w,d,.16,'rd_alu')
        for a in(-1,1):
            for c in(-1,1):b.box(x+a*(w/2-.25),s+c*(d/2-.25),z0,.14,.14,.3,'rd_alu')
        alongx=w>d;n=max(1,round((w if alongx else d)/2.9));L=(w if alongx else d)/n
        for i in range(n):
            o=-(w if alongx else d)/2+L*(i+.5);b.sup(x+(o if alongx else 0),s+(0 if alongx else o),z0+.76,(L if alongx else w)-.05,(d if alongx else L)-.05,.62,'rd_cush',.14,.4)
        for e in back:
            if e in'NS':
                q=s+(-1 if e=='N' else 1)*(d/2-.06);b.box(x,q,z0+.44,w,.12,1.35,'rd_teak')
                for i in range(n):b.sup(x-w/2+L*(i+.5),q+(.42 if e=='N' else -.42),z0+1.52,L-.1,.62,1.15,'rd_cush',.25,.45,tilt=((-.14 if e=='N' else .14),0))
            else:
                q=x+(1 if e=='E' else -1)*(w/2-.06);b.box(q,s,z0+.44,.12,d,1.35,'rd_teak');m=max(1,round(d/2.9));l=d/m
                for i in range(m):b.sup(q+(-.42 if e=='E' else .42),s-d/2+l*(i+.5),z0+1.52,.62,l-.1,1.15,'rd_cush',.25,.45,tilt=(0,(-.14 if e=='E' else .14)))
        return b
    b=seat(32.4,42.0,11.0,3.1,'S');[b.sup(x_,42.5,z0+1.5,1.35,.5,1.3,m_,.6,.6,r_,(.25,0)) for x_,m_,r_ in((28.2,'rd_ter',.2),(29.4,'rd_cush2',-.1),(35.6,'rd_cush2',.15))];done(b,32.4,42.0)
    b=seat(38.6,38.4,3.1,7.2,'E');b.sup(39.1,36.0,z0+1.5,.5,1.35,1.3,'rd_ter',.6,.6,.2,(0,-.25));done(b,38.6,38.4)
    for x,r_ in((30.3,.22),(34.4,-.18)):         # lounge chairs, facing the sofa
        b=seat(x,32.9,2.7,2.7,'N')
        for a in(-1,1):b.box(x+a*1.4,32.95,z0+1.25,.16,2.5,.09,'rd_teak');b.box(x+a*1.4,34.0,z0+.3,.1,.12,.97,'rd_alu')
        done(b,x,32.9)
    b=new();x,s=32.4,37.6;b.box(x,s,z0,5.3,1.7,.95,'rd_stone');b.box(x,s,z0+.95,5.7,2.1,.13,'rd_stone');b.box(x,s,z0+1.075,3.9,.55,.02,'rd_alu')      # linear fire table
    for i in range(46):q=x-1.85+3.7*(i+.5)/46;h=.30+.34*abs(math.sin(i*1.7))*R.uniform(.6,1.1);b.lathe(q,s+R.uniform(-.14,.14),z0+1.09,[(.0001,0),(.05,.05),(.055,h*.35),(.025,h*.75),(.0001,h)],'rd_flame',7)
    done(b,x,s)
    b=new();b.lathe(37.0,42.3,z0,[(.0001,0),(.62,0),(.62,.04),(.05,.06),(.05,1.35),(.72,1.37),(.72,1.45),(.0001,1.45)],'rd_alu',32);lantern(b,37.0,42.3,z0+1.45,.9);done(b,37.0,42.3)
    plants.materials(M) if 'g_box' not in M.MD else None
    def trough(x,s,w,d,h,items):
        b=new();b.box(x,s,z0,w,d,h,'rd_pot');b.box(x,s,z0+h-.02,w-.16,d-.16,.03,'g_mulch');g=B(M,2)
        for i,(dx,ds,k,z) in enumerate(items):
            q=B(M,2);plants.KIND[k](q,np.random.RandomState(40+i));plants.stamp(g,q,x+dx,s+ds,z0+h-.05,z,i*1.3)
        o=b.obj('roofd',(x,-s,z0),root);c=g.obj('roofd_pl',(x,-s,z0),None);c.parent=o;c.location=(0,0,0);out.append((o,x,s))
    row=lambda L,ks,a=.55:[(-L/2+.5+i*(L-1)/max(1,len(ks)-1),0,k,z) for i,(k,z) in enumerate(ks)]
    trough(40.9,31.9,1.7,5.2,1.7,[(0,-1.7,'reed',.75),(0,-.6,'box',.62),(0,.6,'reed',.72),(0,1.75,'hakone',.75)])
    trough(25.1,45.7,8.6,1.5,1.6,row(8.6,[('hakone',.7),('reed',.72),('box',.6),('reed',.7),('hyd',.62),('reed',.74),('hakone',.7)]))
    trough(20.0,38.0,2.4,2.4,1.9,[(0,0,'cloudpine',.58),(.75,.7,'hakone',.5),(-.7,.75,'mondo',.8)])
    trough(21.4,31.0,2.0,2.0,1.6,[(0,0,'box',1.0)])
    return out
