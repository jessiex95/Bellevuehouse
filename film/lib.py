# Mesh and material helpers. Model space: x east, s south, z up (feet); Blender y = -s.
import bpy,math,random,numpy as np
from mathutils import Vector,Matrix
def lin(h):
    h=h.lstrip('#');h=''.join(c*2 for c in h) if len(h)==3 else h
    f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
class NT:
    def __init__(s,t):s.t=t;s.n=t.nodes;s.l=t.links
    def __call__(s,k,inp={},**p):
        n=s.n.new(k)
        for a,v in p.items():setattr(n,a,v)
        for a,v in inp.items():
            i=n.inputs[a]
            if isinstance(v,bpy.types.NodeSocket):s.l.new(v,i)
            else:i.default_value=v
        return n
    def math(s,op,a,b=0,c=0,clamp=False):return s('ShaderNodeMath',{0:a,1:b,2:c},operation=op,use_clamp=clamp).outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s('ShaderNodeMix',data_type='RGBA',blend_type=mode);v=[(n.inputs[0],f),(n.inputs[6],a),(n.inputs[7],b)]
        for i,x in v:
            if isinstance(x,bpy.types.NodeSocket):s.l.new(x,i)
            else:i.default_value=x
        return n.outputs[2]
CLAY=(.74,.725,.70,1)
def time_group():
    g=bpy.data.node_groups.new('TIME','ShaderNodeTree');o=NT(g)
    for k in('front','snow','night','ign','edge'):g.interface.new_socket(k,in_out='OUTPUT',socket_type='NodeSocketFloat')
    out=o('NodeGroupOutput');vals={}
    for k in('front','snow','night','ign','edge'):v=o('ShaderNodeValue');v.name=k;v.outputs[0].default_value=1e6 if k=='ign' else 0;o.l.new(v.outputs[0],out.inputs[k]);vals[k]=v.outputs[0]
    return g,vals
class Mats:
    def __init__(s,MD,tex):
        s.MD=MD;s.tex=tex;s.c={};s.grp,s.val=time_group();s.grpE,s.valE=time_group();s.rev={};s.img={}   # grpE: the full-size room around the model
    def image(s,n,ext='png'):
        if n not in s.img:s.img[n]=bpy.data.images.load(f'{s.tex}/{n}.{ext}')
        return s.img[n]
    def add(s,name,c,r=.6,m=0,**k):s.MD[name]=dict(c=c,r=r,m=m,**k);return name
    def get(s,name,snow=0,env=False,clip=0):
        """snow: 0 none, 1 settles on up-facing faces, 2 dusted all over (foliage)"""
        key=(name,snow,env,clip)       # clip 1: shown only where the colour has reached, 2: only where it has not
        if key in s.c:return s.c[key]
        d=s.MD.get(name) or dict(c='#cccccc',r=.8);M=bpy.data.materials.new(name+str(snow));M.use_nodes=True;t=NT(M.node_tree);t.n.clear()
        out=t('ShaderNodeOutputMaterial');T=t('ShaderNodeGroup');T.node_tree=s.grpE if env else s.grp
        geo=t('ShaderNodeNewGeometry');sp=t('ShaderNodeSeparateXYZ',{0:geo.outputs['Position']}).outputs
        R=t.math('MULTIPLY_ADD',t.math('SUBTRACT',sp[0],T.outputs['front']),1/7,0,True)
        if d.get('own'):R=1.0           # keeps its own colour from the start
        col=lin(d['c'])
        if d.get('t'):
            im=t('ShaderNodeTexImage');im.image=s.image(d['t']);col=t.mix(1,im.outputs[0],col,'MULTIPLY')
        if name=='terrain':im=t('ShaderNodeTexImage');im.image=s.image('terrain','jpg');col=t('ShaderNodeHueSaturation',{'Saturation':.62,'Value':.72,'Color':im.outputs[0]}).outputs[0]
        if name.startswith('leaf') or name=='green':
            if snow>=2:
                a=t('ShaderNodeVertexColor');a.layer_name='col';col=a.outputs[0]
        if d.get('grain'):       # subtle variation so plain colours do not read as plastic
            nz=t('ShaderNodeTexNoise',{'Scale':d['grain']});col=t.mix(t.math('MULTIPLY',nz.outputs[0],.35),col,(0,0,0,1))
        base=t.mix(R,lin(d['clay']) if d.get('clay') else CLAY,col);rough=t('ShaderNodeMix',{0:R,2:.9,3:d.get('r',.6)}).outputs[0];sm=0
        if snow in(1,2):
            nz=t('ShaderNodeTexNoise',{'Scale':.55 if snow==1 else 1.3,'Detail':4.});nn=t('ShaderNodeSeparateXYZ',{0:geo.outputs['True Normal']}).outputs[2]
            cov=t.math('MULTIPLY_ADD',t.math('SUBTRACT',nz.outputs[0],t.math('SUBTRACT',.78,t.math('MULTIPLY',T.outputs['snow'],.62))),6,0,True)
            sm=t.math('MULTIPLY',cov,t.math('GREATER_THAN',nn,.72)) if snow==1 else t.math('MULTIPLY',cov,t.math('MULTIPLY_ADD',nn,.55,.15,True))
            base=t.mix(sm,base,(.82,.85,.9,1))
        b=t('ShaderNodeBsdfPrincipled',{'Base Color':base,'Roughness':rough,'Metallic':t.math('MULTIPLY',R,d.get('m',0)*(.95 if d.get('m',0)>=.9 else .5))})
        if d.get('sheen'):b.inputs['Sheen Weight'].default_value=.35
        if d.get('bump'):
            nz=t('ShaderNodeTexNoise',{'Scale':d['bump'],'Detail':3.});bp=t('ShaderNodeBump',{'Strength':d.get('bs',.25),'Distance':.02,'Height':nz.outputs[0]});t.l.new(bp.outputs[0],b.inputs['Normal'])
        if d.get('ht'):          # relief drawn with the texture
            im=t('ShaderNodeTexImage');im.image=s.image(d['ht']);im.image.colorspace_settings.name='Non-Color';t.l.new(t('ShaderNodeBump',{'Strength':1.,'Distance':d['hd'],'Height':im.outputs[0]}).outputs[0],b.inputs['Normal'])
        if d.get('brush'):       # brushed steel: fine horizontal grain
            mp=t('ShaderNodeMapping',{0:t('ShaderNodeTexCoord').outputs['Object']});mp.inputs['Scale'].default_value=(3,3,420);nz=t('ShaderNodeTexNoise',{0:mp.outputs[0],'Scale':1.,'Detail':2.})
            t.l.new(t.math('MULTIPLY_ADD',nz.outputs[0],.22,d['r']-.11),b.inputs['Roughness'] if False else rough.node.inputs[3]);t.l.new(t('ShaderNodeBump',{'Strength':.05,'Distance':.004,'Height':nz.outputs[0]}).outputs[0],b.inputs['Normal'])
        sh=b.outputs[0]
        if d.get('e'):
            b.inputs['Emission Color'].default_value=lin(d['e']);lit=t.math('MULTIPLY',R,t.math('MULTIPLY',t.math('SUBTRACT',T.outputs['ign'],sp[2]),1.6,0,True)) if d.get('ign') else R          # ign: lights up from the bottom as the level rises
            t.l.new(t.math('MULTIPLY',lit,t.math('MULTIPLY_ADD',T.outputs['night'],d.get('en',d.get('ei',1)*3),d.get('ed',.15))),b.inputs['Emission Strength'])
        if name.startswith('glass') or name in('water',):
            fr=t('ShaderNodeFresnel',{'IOR':1.45});tr=t('ShaderNodeBsdfTransparent',{0:(*d['tint'],1) if d.get('tint') else (.86,.9,.9,1) if name=='glass' else (.985,.99,.985,1) if name=='glass_clear' else (.68,.67,.66,1) if name=='glass_smk' else (.6,.64,.66,1)});gl=t('ShaderNodeBsdfGlossy',{'Roughness':.03 if name!='glass_priv' else .4})
            rf=t.math('MULTIPLY',fr.outputs[0],.3 if name=='glass_clear' else 1.1 if name=='glass_rail' else .75)
            if name in('glass_sky','glass_rail','glass_clear'):rf=t.math('MULTIPLY',rf,t.math('SUBTRACT',1.,t('ShaderNodeNewGeometry').outputs['Backfacing']))          # the underside would mirror the room at a low angle
            sh=t('ShaderNodeMixShader',{0:rf});t.l.new(tr.outputs[0],sh.inputs[1]);t.l.new(gl.outputs[0],sh.inputs[2]);sh=sh.outputs[0]
            if name=='glass_priv':
                x=t('ShaderNodeMixShader',{0:.45});t.l.new(sh,x.inputs[1]);t.l.new(b.outputs[0],x.inputs[2]);sh=x.outputs[0]
        if d.get('glow'):        # blown globe with a thin metal film: a mirror you can see into once it is lit
            c=lin(d['c']);tr=t('ShaderNodeBsdfTransparent',{0:tuple(v**.8 for v in c[:3])+(1,)});gl=t('ShaderNodeBsdfGlossy',{0:c,'Roughness':.035});lw=t('ShaderNodeLayerWeight',{'Blend':.42})
            x=t('ShaderNodeMixShader',{0:t.math('MULTIPLY_ADD',lw.outputs[1],.36,.6,True)});t.l.new(tr.outputs[0],x.inputs[1]);t.l.new(gl.outputs[0],x.inputs[2])
            oc=t('ShaderNodeTexCoord').outputs['Object'];nz=t('ShaderNodeTexNoise',{0:oc,'Scale':.95,'Detail':1.6,'Distortion':2.6});rp=t('ShaderNodeValToRGB',{0:nz.outputs[0]});q=rp.color_ramp;q.elements[0].position=.46;q.elements[0].color=(0,0,0,1);q.elements[1].position=.5;q.elements[1].color=(1,1,1,1);k=q.elements.new(.545);k.color=(.03,.03,.03,1);k=q.elements.new(.62);k.color=(.35,.35,.35,1);k=q.elements.new(.68);k.color=(0,0,0,1)
            em=t('ShaderNodeEmission',{0:lin(d['glow']),1:t.math('MULTIPLY',t.math('MULTIPLY',rp.outputs[0],T.outputs['night']),t.math('MULTIPLY',t.math('SUBTRACT',1,lw.outputs[1]),d['en']))})
            ad=t('ShaderNodeAddShader');t.l.new(x.outputs[0],ad.inputs[0]);t.l.new(em.outputs[0],ad.inputs[1]);x=t('ShaderNodeMixShader',{0:R});t.l.new(b.outputs[0],x.inputs[1]);t.l.new(ad.outputs[0],x.inputs[2]);sh=x.outputs[0]
        if snow>=2 and (name.startswith('leaf') or name=='green'):
            im=t('ShaderNodeTexImage');im.image=s.image('leaf');tr=t('ShaderNodeBsdfTransparent');x=t('ShaderNodeMixShader',{0:t.math('GREATER_THAN',im.outputs[1],.4)});t.l.new(tr.outputs[0],x.inputs[1]);t.l.new(sh,x.inputs[2]);sh=x.outputs[0]
        xf=sp[0]
        if clip:nz=t('ShaderNodeTexNoise',{0:geo.outputs['Position'],'Scale':.9,'Detail':3.});xf=t.math('MULTIPLY_ADD',t.math('SUBTRACT',nz.outputs[0],.5),2.6,sp[0])
        if not env and not name.startswith('glass'):       # seam of warm light where the finished house replaces the frame
            k=t.math('SUBTRACT',1,t.math('MULTIPLY',t.math('ABSOLUTE',t.math('SUBTRACT',xf,T.outputs['front'])),1.0),0,True);em=t('ShaderNodeEmission',{0:(1,.52,.18,1),1:t.math('MULTIPLY',t.math('MULTIPLY',k,k),T.outputs['edge'])});ad=t('ShaderNodeAddShader');t.l.new(sh,ad.inputs[0]);t.l.new(em.outputs[0],ad.inputs[1]);sh=ad.outputs[0]
        if clip:
            v=t.math('GREATER_THAN',xf,T.outputs['front'])
            if clip==2:v=t.math('SUBTRACT',1,v)
            tr=t('ShaderNodeBsdfTransparent');x=t('ShaderNodeMixShader',{0:v});t.l.new(tr.outputs[0],x.inputs[1]);t.l.new(sh,x.inputs[2]);sh=x.outputs[0]
        t.l.new(sh,out.inputs[0]);M.cycles.emission_sampling='AUTO' if (d.get('e') or d.get('glow')) and not d.get('nosamp') else 'NONE';s.c[key]=M;s.rev[M.name]=(name,snow);return M
class B:
    """polygon soup builder"""
    def __init__(s,mats,snow=0):s.v=[];s.f=[];s.uv=[];s.mi=[];s.ms=[];s.M=mats;s.snow=snow;s.smooth=[]
    def slot(s,m):
        k=(m,s.snow)
        if k not in s.ms:s.ms.append(k)
        return s.ms.index(k)
    def poly(s,pts,uv,m,smooth=False):
        n=len(s.v);s.v+=pts;s.f.append(tuple(range(n,n+len(pts))));s.uv+=uv;s.mi.append(s.slot(m));s.smooth.append(smooth)
    def mesh(s,V,F,m,smooth=True):
        n=len(s.v);s.v+=[tuple(v) for v in V];k=s.slot(m)
        for f in F:
            s.f.append(tuple(i+n for i in f));s.uv+=[(V[i][0]+V[i][1],V[i][2]) for i in f];s.mi.append(k);s.smooth.append(smooth)
    def prism(s,p,z,m,zt=None,zb=None):
        d=s.M.MD.get(m,{});tw,th=d.get('tw',4),d.get('th',4);n=len(p);zt=zt or [z[1]]*n;zb=zb or [z[0]]*n
        ox,oy,oz=d.get('org',(0,0,0));fl=(lambda x,y:((x-ox)/tw,(oy-y)/th)) if not d.get('rot') else (lambda x,y:(y/tw,x/th))
        s.poly([(x,-y,a) for (x,y),a in zip(p,zt)],[fl(*q) for q in p],m);s.poly([(x,-y,a) for (x,y),a in zip(p[::-1],zb[::-1])],[fl(*q) for q in p[::-1]],m)
        for i in range(n):
            j=(i+1)%n;(a,b),(c,e)=p[i],p[j];h=abs(c-a)>abs(e-b);u0,u1=(a-ox,c-ox) if h else (b-oy,e-oy)
            s.poly([(a,-b,zb[i]),(c,-e,zb[j]),(c,-e,zt[j]),(a,-b,zt[i])],[(u0/tw,(zb[i]-oz)/th),(u1/tw,(zb[j]-oz)/th),(u1/tw,(zt[j]-oz)/th),(u0/tw,(zt[i]-oz)/th)],m)
    def box(s,x,y,z,w,d,h,m,rot=0):
        c,q=math.cos(rot),math.sin(rot);s.prism([(x+a*w/2*c-b*d/2*q,y+a*w/2*q+b*d/2*c) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[z,z+h],m)
    def sup(s,x,y,z,w,d,h,m,e=.28,e2=None,rot=0,tilt=(0,0),nu=36,nv=18):
        """superellipsoid cushion centred at x,s,z"""
        e2=e2 or e;P=lambda c,p:math.copysign(abs(c)**p,c);V=[];R=Matrix.Rotation(rot,3,'Z')@Matrix.Rotation(tilt[0],3,'X')@Matrix.Rotation(tilt[1],3,'Y')
        for j in range(nv+1):
            f=-math.pi/2+math.pi*j/nv
            for i in range(nu):
                a=2*math.pi*i/nu;v=R@Vector((P(math.cos(f),e2)*P(math.cos(a),e)*w/2,P(math.cos(f),e2)*P(math.sin(a),e)*d/2,P(math.sin(f),e2)*h/2));V.append((x+v.x,-y+v.y,z+v.z))
        s.mesh(V,[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)],m)
    def lathe(s,x,y,z,pr,m,n=28):
        V=[(x+r*math.cos(2*math.pi*i/n),-y+r*math.sin(2*math.pi*i/n),z+h) for r,h in pr for i in range(n)]
        s.mesh(V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)],m)
    def ball(s,x,y,z,r,m,sy=1,n=16):s.lathe(x,y,z,[(max(1e-4,r*math.cos(a)),r*sy*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,n//2+1)],m,n)
    def tube(s,pts,r,m,n=8):
        """pts in x,s,z; r scalar or list"""
        P=[Vector((x,-y,z)) for x,y,z in pts];V=[];rr=r if hasattr(r,'__len__') else [r]*len(P);u=None
        for i,p in enumerate(P):
            t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=(u-t*u.dot(t)).normalized() if u else t.orthogonal().normalized();w=t.cross(u)
            V+=[p+(u*math.cos(2*math.pi*k/n)+w*math.sin(2*math.pi*k/n))*rr[i] for k in range(n)]
        F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n*(len(P)-1),n*len(P)))]
        s.mesh(V,F,m)
    def text(s,body,o,right,size,m,up=(0,0,1)):
        """flat lettering centred at o (x,s,z), reading along right (x,s,z)"""
        c=bpy.data.curves.new('t','FONT');c.body=body;c.size=size;c.align_x='CENTER';c.space_character=1.12;q=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(q);bpy.context.view_layer.update()
        me=q.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();R=Vector((right[0],-right[1],right[2]));U=Vector((up[0],-up[1],up[2]));O=Vector((o[0],-o[1],o[2]))
        s.mesh([O+R*v.co.x+U*v.co.y for v in me.vertices],[tuple(p.vertices) for p in me.polygons],m,False);bpy.data.objects.remove(q)
    def obj(s,name,origin=(0,0,0),parent=None):
        me=bpy.data.meshes.new(name);o=Vector(origin);me.from_pydata([(a-o.x,b-o.y,c-o.z) for a,b,c in s.v],[],s.f)
        u=me.uv_layers.new();u.data.foreach_set('uv',[c for t in s.uv for c in t]);me.polygons.foreach_set('material_index',s.mi);me.polygons.foreach_set('use_smooth',s.smooth)
        for k in s.ms:me.materials.append(s.M.get(*k))
        ob=bpy.data.objects.new(name,me);ob.location=o;ob.parent=parent;bpy.context.collection.objects.link(ob);return ob
