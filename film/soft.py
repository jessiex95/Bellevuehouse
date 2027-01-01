# Soft goods of the sofa, by cloth simulation: covers are blown up and the loose cushions fall back against the sofa and settle.  python soft.py <export dir>
# Writes <export dir>/soft.npz: V_i, F_i (feet, x from the front edge, y to the north, z from the floor), name list. Sizes from the maker's sheet, 297 x 102 cm.
import bpy,sys,math,time,numpy as np
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=bpy.context;OUT=sys.argv[1];t0=time.time();rng=np.random.default_rng(4)
L,D,T,ZB,ZA,ZS=2.97,1.02,.239,.225,.68,.385
def link(n,V,F,smooth=True):
    m=bpy.data.meshes.new(n);m.from_pydata([tuple(v) for v in V],[],F);m.update();o=bpy.data.objects.new(n,m);S.collection.objects.link(o);return o
def solid(n,x0,x1,y0,y1,z0,z1,h,r=.0,dome=(0,0,0)):
    """closed box shell on an even grid of about h, edges eased by r, faces swelling by dome (x, y, z)"""
    H=((x1-x0)/2,(y1-y0)/2,(z1-z0)/2);c=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);V=[];I={};F=[]
    N=[max(2,round(2*a/h)) for a in H]
    def P(q):
        k=tuple(round(a,5) for a in q)
        if k not in I:
            I[k]=len(V);e=[max(-(a-r),min(a-r,b)) for a,b in zip(H,q)];d=Vector([b-a for a,b in zip(e,q)])
            if d.length>1e-6:d=d.normalized()*r
            p=[a+b+f for a,b,f in zip(c,e,d)];t_=[b/a for a,b in zip(H,q)];g=lambda k:(1-abs(t_[k])**2.6)
            for k_ in range(3):
                if abs(t_[k_])>.999 and not(k_==2 and t_[2]<0):p[k_]+=math.copysign(dome[k_],t_[k_])*g((k_+1)%3)**.8*g((k_+2)%3)**.8
            V.append(p)
        return I[k]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for s in(-1,1):
            for i in range(N[u]):
                for j in range(N[v]):
                    f=[]
                    for di,dj in((0,0),(1,0),(1,1),(0,1)):q=[0,0,0];q[a]=s*H[a];q[u]=-H[u]+2*H[u]*(i+di)/N[u];q[v]=-H[v]+2*H[v]*(j+dj)/N[v];f.append(P(q))
                    F.append(f if s>0 else f[::-1])
    return V,F
def cloth(o,press,pin=None,shrink=0.,tens=15,bend=.5,mass=.3,g=1.,coll=False,hold=0.,low=None):
    if pin is not None:
        vg=o.vertex_groups.new(name='pin');vg.add(list(range(len(o.data.vertices))),hold,'REPLACE');vg.add(pin,1. if low is None else low,'REPLACE')          # hold: how strongly the filling keeps the cover in shape
    md=o.modifiers.new('c','CLOTH');s=md.settings;s.quality=7;s.mass=mass;s.tension_stiffness=s.compression_stiffness=tens;s.shear_stiffness=tens*.5;s.bending_stiffness=bend;s.air_damping=2.;s.tension_damping=s.compression_damping=12
    s.pin_stiffness=6.;s.use_pressure=press>0;s.uniform_pressure_force=press;s.shrink_min=shrink;s.effector_weights.gravity=g
    if pin is not None:s.vertex_group_mass='pin'
    md.collision_settings.use_collision=coll;md.collision_settings.distance_min=.004;md.collision_settings.collision_quality=3;md.point_cache.frame_end=70;return o
def fixed(n,*b):
    V,F=solid(n,*b,.2);o=link(n,V,F);o.modifiers.new('k','COLLISION');o.collision.thickness_outer=.006;o.collision.cloth_friction=25;return o
obs=[]
# seats: three covers of 83 cm, a little full, held along the underside
W=(L-2*T)/3
for k in range(3):
    V,F=solid('s',.004,D-T-.002,-L/2+T+k*W-(.014 if k else -.003),-L/2+T+(k+1)*W+(.014 if k<2 else -.003),ZB-.004,ZS,.022,.030,(.012,.0,.034))
    o=link(f'seat{k}',V,F);obs.append(cloth(o,1.2,[i for i,v in enumerate(V) if v[2]<ZB+.012],-.03,tens=18,bend=1.2,g=.3,hold=.22))
# back and arms: three covers meeting on the mitres
def band(n,a):
    """a=0 back, 1 north arm, -1 south arm; the ends at the corner are cut at 45 degrees"""
    x0,x1=.03,D;LL=L if a==0 else D-.03;V,F=solid(n,0,T,0,LL,ZB-.004,ZA,.022,.042,(.016,.012,.012));Q=[]
    for w,l,z in V:                # w from the outer face, l along the run
        if a==0:y=-L/2+w+(L-2*w)*(l/LL);Q.append((D-w,y,z))
        else:Q.append((x0+(D-w-x0)*(l/LL),a*(L/2-w),z))
    if sum((Vector(Q[f[1]])-Vector(Q[f[0]])).cross(Vector(Q[f[2]])-Vector(Q[f[0]])).dot(Vector(Q[f[0]])-sum((Vector(q) for q in Q),Vector())/len(Q)) for f in F)<0:F=[f[::-1] for f in F]
    o=link(n,Q,F);pin=[i for i,(w,l,z) in enumerate(V) if z<ZB+.012 or (l<.001 and a==0) or l>LL-.001];return cloth(o,.8,pin,-.02,tens=20,bend=1.5,g=.2,hold=.3)
for n,a in(('back',0),('armN',1),('armS',-1)):obs.append(band(n,a))
# loose cushions: two flat squares sewn round the edge and blown up, then set down leaning on the back, the top rolling over it a little
def bag(n,w,h,press,sh):
    N=44;V=[];F=[];I={}
    for s in(-1,1):
        for i in range(N+1):
            for j in range(N+1):
                e=i in(0,N) or j in(0,N)
                if e and s>0:I[s,i,j]=I[-1,i,j];continue
                u,v=i/N*2-1,j/N*2-1;b=.006+.03*(1-u**4)*(1-v**4);I[s,i,j]=len(V);c=1-.055*(u*v)**6;V.append((0 if e else s*b+rng.normal(0,.0012),u*w/2*c,v*h/2*c))
        for i in range(N):
            for j in range(N):f=[I[s,i,j],I[s,i+1,j],I[s,i+1,j+1],I[s,i,j+1]];F.append(f if s>0 else f[::-1])
    o=link(n,V,F);o['flat']=[c for v in V for c in(v[1],v[2])];o['edge']=[I[-1,i,0] for i in range(N)]+[I[-1,N,j] for j in range(N)]+[I[-1,i,N] for i in range(N,0,-1)]+[I[-1,0,j] for j in range(N,0,-1)];return cloth(o,press,None,sh,tens=12,bend=.25,mass=.2,g=0.)
A=[('p0',.70,.62,4.,-.012),('p1',.70,.62,3.4,-.02),('p2',.70,.62,4.4,-.008),('p3',.66,.50,4.6,-.004)]
for a in A:obs.append(bag(*a))
S.frame_start=1;S.frame_end=70
for f in range(1,46):S.frame_set(f)
save={};POSE=dict(p0=(1.485-.56,.215,.20,.36,.03),p1=(1.485-1.48,.15,-.05,.33,-.025),p2=(1.485-2.28,.155,-.12,.35,.02),p3=(1.485-1.90,.40,-.05,.36,-.03))          # y, bottom edge from the back cushion face, turn, lean, roll
for o in obs:
    e=o.evaluated_get(C.evaluated_depsgraph_get());m=e.to_mesh();V=[v.co.copy() for v in m.vertices]
    if o.name in POSE:
        y,d,rot,lean,roll=POSE[o.name];zb=min(v.z for v in V);M=Matrix.Rotation(rot,3,'Z');hh=max(v.z for v in V)-zb;W2=[]
        for v in V:
            v=Matrix.Rotation(roll,3,'X')@v;k=(v.z-zb)/hh;q=lean-.10+.28*k*k;r=(v.z-zb);p=M@Vector((v.x*(1+.10*(1-k)),v.y*(1+.02*(1-k)),0))          # fuller and wider at the foot where it carries the weight
            W2.append(Vector((D-T-.21-d+.10+p.x*math.cos(q)+r*math.sin(q),y+p.y,ZS+.008+r*math.cos(q)-p.x*math.sin(q))))
        V=W2
    save['V_'+o.name]=np.array([v[:] for v in V],'f4')/.3048;save['F_'+o.name]=np.array([list(p.vertices) for p in m.polygons],'i4')
    if 'edge' in o:save['E_'+o.name]=np.array(list(o['edge']),'i4');save['T_'+o.name]=np.array(list(o['flat']),'f4').reshape(-1,2)/.3048
    A_=save['V_'+o.name];print(o.name,len(V),A_.min(0).round(2),A_.max(0).round(2),round(time.time()-t0,1));e.to_mesh_clear()
np.savez_compressed(OUT+'/soft.npz',**save)
