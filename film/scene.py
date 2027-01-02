# Builds and renders the film. usage: python scene.py <exportdir> <outdir> <frames a-b[/step] or a,b,c> [width] [samples]
import sys,json,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import props,frame,copy,cabinets,plants
EXP,OUT,FR=sys.argv[1:4];WD=int(sys.argv[4]) if len(sys.argv)>4 else 1280;SPP=int(sys.argv[5]) if len(sys.argv)>5 else 40
from timing import T as PACE,FPS
WIPE=(15.2,18.4);TABLE=154.6;F=164.73;H0=-(F-TABLE)-.06
r=json.load(open(f'{EXP}/model.json'));D=r['DATA'];rnd=random.Random(24)
# kitchen and pantry windows start 4'-6" above the floor (sections and cabinet elevations agree); the web model has 4'-2"
SILL=169.23;up=lambda z:SILL if abs(z-168.9)<.005 else SILL+.13 if abs(z-169.03)<.005 else z
for p in D['parts']:
    if p['g']=='L1' and p['k'] in('wall','clad','frame','glass','furn') and min(q[0] for q in p['p'])>35 and min(q[1] for q in p['p'])>33.05 and not 1027<=D['parts'].index(p)<=1036:p['z']=[up(z) for z in p['z']]
for l in D['lines']:
    if l[7]=='L1' and l[0]>35 and l[1]>33.05:l[2],l[5]=up(l[2]),up(l[5])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
M=Mats(r['MD'],EXP);props.materials(M)
for k,v in dict(richlite=dict(r=.42),steel=dict(m=.6),xmas=dict(c='#ffd9a0',e='#ffb055',en=22,ed=0,nosamp=1),fire=dict(en=26,ed=0,nosamp=1),ember=dict(en=5,ed=0,nosamp=1),led=dict(en=7,ed=0),shade=dict(en=3,ed=0),copper=dict(r=.16),smoke=dict(r=.12)).items():M.MD[k].update(v)
for k in('shade','led','screen'):M.MD[k].setdefault('e','#ffd9a0')
M.MD['oak_floor'].update(c='#ffffff',t='oak',tw=6.333,th=14.5,r=.48);M.MD['tread'].update(c='#ffffff',t='oak',tw=6.333,th=14.5)      # 9.5 in x 87 in pale oak boards
M.MD['conc']['c']='#9f9e99';[M.MD[k].update(own=1) for k in('conc','concw','concd','conc_bf')]                 # foundation, retaining walls, entry wall and steps are concrete from the start
M.MD['oak_floor']['clay']=M.MD['tile_gris']['clay']='#c9a56f';M.MD['sahara'].update(c='#d9d3ca',r=.5);M.MD['pacific']=dict(c='#ffffff',r=.42,t='pacific',tw=10.5,th=5.25);M.MD['glass_clear']=dict(M.MD['glass']);M.MD['counter_beige'].update(c='#eeebe4');M.add('seam_k','#98938a',.8);M.add('skirt','#8b8378',.95);M.add('terrain','#777',1)
clamp=lambda v:max(0.,min(1.,v));ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(clamp((t-a)/(b-a)))
def back(t,a,d,k=1.1):u=clamp((t-a)/d)-1;return max(0,1+(k+1)*u**3+k*u*u) if t>a else 0
def empty(n,p=None,z=0):o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.parent=p;o.location=(0,0,z);return o
ROOT=empty('ROOT');L2G=empty('L2G',ROOT);RFG=empty('RFG',ROOT);SLG=empty('SLG',ROOT)   # upper walls, roof, slab between floors
E=lambda z:z-TABLE                                   # elevation -> table space
def bb(p):x=[a[0] for a in p['p']];y=[a[1] for a in p['p']];return min(x),min(y),max(x),max(y)
def up(p):q=dict(p);q['z']=[E(v) for v in p['z']];q['zt']=p.get('zt') and [E(v) for v in p['zt']];q['zb']=p.get('zb') and [E(v) for v in p['zb']];return q
jr=random.Random(5)
def put(b,p):          # tiny random swell so touching parts never share a face
    q=up(p);e=jr.uniform(.001,.010);x0,s0,x1,s1=bb(p);cx,cy=(x0+x1)/2,(s0+s1)/2;q['p']=[(x+(e if x>cx else -e),y+(e if y>cy else -e)) for x,y in q['p']];q['z']=[q['z'][0]-e,q['z'][1]+e*.4]
    b.prism(q['p'],q['z'],p['m'],q['zt'],q['zb'])
props.F=F-TABLE
# ---- animated things: (object, kind, t0, dur)
ANI=[];FIN=[]                                         # FIN: finished house, appears with the colour
wave=lambda s,a,L:a+L*clamp((s+3)/72)
inlot=lambda x,s:x<86.6 and (-27.6<s<67.6 if x>69.5 else s>-(x-6.5)*.349+3.9-0.2-.0*x if False else True)
LOT=[(-28,6.5),(69.5,-27.5),(86.5,-27.5),(86.5,67.5),(69.5,67.5),(3.5,91)]
def inside(x,s,g=0):
    c=False
    for (a,b),(d,e) in zip(LOT,LOT[1:]+LOT[:1]):
        if (b>s)!=(e>s) and x<(d-a)*(s-b)/(e-b)+a:c=not c
    return c
def cuttile(i,wins):       # wall tile in the web model runs across these bath windows: open it up
    p=D['parts'][i];x0,s0,x1,s1=bb(p);at=s0;z=p['z'];p['p']=[(x0,s0),(x1,s0),(x1,wins[0][0]),(x0,wins[0][0])];at=wins[0][1]
    for w0,w1 in wins:D['parts']+=[dict(p,p=[(x0,w0),(x1,w0),(x1,w1),(x0,w1)],z=[184.7,z[1]])]
    for c,d in zip([w[1] for w in wins],[w[0] for w in wins[1:]]+[s1]):
        if d-c>.05:D['parts'].append(dict(p,p=[(x0,c),(x1,c),(x1,d),(x0,d)]))
WALLS=[copy.deepcopy(p) for p in D['parts'] if p['k']=='wall' and p['g'] in('L1','L2','ROOF','CORE')]          # as drawn, for the stud frame
BW=3.667/8                 # hall wall: same vertical charred boards as outside, one by one with real gaps
for i_ in range(int(36.27/BW),int(48.69/BW)+1):
    a_,c_=max(36.27,i_*BW+.012),min(48.69,(i_+1)*BW-.012)
    if c_-a_>.03:D['parts'].append(dict(D['parts'][748],p=[(a_,33.2),(c_,33.2),(c_,33.29),(a_,33.29)],z=[164.23,174.74],m='cedar'))
D['parts'].append(dict(D['parts'][748],p=[(36.27,33.27),(48.69,33.27),(48.69,33.31),(36.27,33.31)],z=[164.23,174.74],m='wood_dark'))
D['sph']=[q for q in D['sph'] if not(q['m']=='wool_grey' and abs(q['c'][0]-41.6)<.1) and not(q['g']=='L1' and q['m']=='wood_dark')]   # pebble and bowl out
def niche(i,face,u0,u1,z0,z1,d):    # real opening in a tall cabinet: split it into sides, top, bottom and back
    p=D['parts'][i];x0,s0,x1,s1=bb(p);Z=p['z'];R_=lambda a,b_,c,d_:[(a,c),(b_,c),(b_,d_),(a,d_)];q=[]
    if face=='W':q=[(R_(x0,x1,s0,u0),Z),(R_(x0,x1,u1,s1),Z),(R_(x0,x1,u0,u1),[Z[0],z0]),(R_(x0,x1,u0,u1),[z1,Z[1]]),(R_(x0+d,x1,u0,u1),[z0,z1])]
    else:q=[(R_(x0,u0,s0,s1),Z),(R_(u1,x1,s0,s1),Z),(R_(u0,u1,s0,s1),[Z[0],z0]),(R_(u0,u1,s0,s1),[z1,Z[1]]),(R_(u0,u1,s0,s1-d),[z0,z1])]
    p['p'],p['z']=q[0]
    for a_,b_ in q[1:]:D['parts'].append(dict(p,p=a_,z=list(b_)))
# kitchen glazing by the section and the August plan: slim black frame set to the outside of the wall, 2.8 in between two panes, head flush with the ceiling, stone wrapped into the sill
def glazing():
    P=D['parts'];HD=174.73;fw=.117;R=lambda x0,x1,s0,s1:[(x0,s0),(x1,s0),(x1,s1),(x0,s1)]
    new=lambda m,k,x0,x1,s0,s1,z0,z1:P.append(dict(m=m,g='L1',k=k,r='kitchen',p=R(x0,x1,s0,s1),z=[z0,z1]))
    for i in(*range(169,189),*range(209,224),123,128,133):P[i].update(p=R(49,49.01,60,60.01),z=[168,168.01])          # old frames and the cladding between them
    for i in(149,152,155,202,205,192,195):p=P[i];q=p['z'];P.append(dict(p,z=[HD,q[1]]));p['z']=[q[0],SILL]            # wide posts: only below and above the glass
    for i in(158,199):p=P[i];Z=p['z'];p['z']=[Z[0],SILL];P.extend([dict(p,z=[SILL,HD],m='steel'),dict(p,z=[HD,Z[1]])])     # corner column
    for i in(121,126,131,136,148,151,154,157,191,194,197,201,204,207,124,129,134):P[i]['z'][0]=HD
    a,b=SILL,HD;E_=((46.85,47.067),(48.54,48.775),(55.54,55.775),(59.165,59.40),(66.207,66.42));S_=((35.6,35.72),(40.367,40.607),(43.43,43.662),(48.573,48.72))
    for u,v in E_:new('steel','frame',48.97,49.35,u,v,a,b)
    for u,v in S_:new('steel','frame',u,v,66.60,66.98,a,b)
    for (_,u),(v,_) in zip(E_,E_[1:]):
        new('glass','glass',49.24,49.29,u,v,a+fw,b-fw)
        for c,d in((a,a+fw),(b-fw,b)):new('steel','frame',48.97,49.35,u,v,c,d)
    for (_,u),(v,_) in zip(S_,S_[1:]):
        new('glass','glass',u,v,66.87,66.92,a+fw,b-fw)
        for c,d in((a,a+fw),(b-fw,b)):new('steel','frame',u,v,66.60,66.98,c,d)
    new('pacific','wall',48.62,48.975,46.85,66.42,a-.012,a+.006);new('pacific','wall',35.6,48.72,66.32,66.605,a-.012,a+.006)
    new('white','wall',48.69,49.0,46.85,66.42,HD,HD+.1);new('white','wall',35.6,48.72,66.39,66.62,HD,HD+.1)
glazing()
cabinets.apply(D,niche,M)
cuttile(1227,[(30.6,33.1)]);cuttile(1244,[(46.9,48.5),(55.5,59.4)])
for i in(1012,1013,1025,1026,1048,1050):D['parts'][i]['m']='pacific'
for p in D['parts']:
    if p['g']=='CORE' and p['m']=='glass':p['m']='glass_clear'          # low-iron balustrade
D['parts'][705]['p']=[(18.3,41),(21.4,41),(21.4,47.2),(18.3,47.2)];D['parts'].append(dict(D['parts'][703],p=[(36,41),(36.3,41),(36.3,43.3),(36,43.3)]))          # close gaps in the floor
# downlights as on the revised ceiling plan (living, kitchen) and its alternate (entry, porch); the web model has them 2.1 ft west and .75 ft south
for q in D['lamps']:
    if q[4]==1:q[0]+=(1.65 if 45.8<q[0]<46 and 57<q[1]<60.5 else 2.1);q[1]-=.75
    if q[4]==2:q[0]+=.93;q[1]-=.76            # upper level sheet: 11 in and 9 in the other way
D['lamps']=[q for q in D['lamps'] if q[4]!=1 or not(q[1]>41.5 or q[0]>37 and 25<q[1]<33 or q[0]>42 and 10<q[1]<21) or 47<q[0]<48 and 56<q[1]<60]
near=lambda q,*L:any(abs(q[0]-x)+abs(q[1]-s)<.3 for x,s in L)
D['lamps']=[q for q in D['lamps'] if not(q[4]==1 and near(q,(15.79,30.83),(15.79,38.43),(47.56,57.06),(47.56,59.06)) or q[4]==2 and 19<q[0]<34 and abs(q[1]-22.56)<.1)]      # not on the plan: two hung in mid-air in the dining void, two over the hood, three in the skylight well
for q in D['lamps']:
    if q[4]==1 and q[2]==174.2 and near(q,(15.79,23.21),(15.79,26.69),(20.33,13.77),(38.68,3.89),(9.17,15.93)):q[2]=174.73         # up against the ceiling
    if q[4]==1 and near(q,(26.1,23.03)):q[0]=27.12
A_=lambda z,f,L:D['lamps'].extend([x,s,z,f,1,1] for x,s in L)
A_(174.73,164.73,[(24.06,43.9),(29.05,43.9),(34.04,43.9),(24.06,49.85),(34.04,49.85),(24.06,56.9),(34.04,56.9),(24.06,62.7),(29.05,62.7),(34.04,62.7),     # living
 (37.6,45.4),(41.1,45.4),(44.6,45.4),(44.6,41.75),(41.83,49.9),(41.83,53.9),(41.83,57.95),(47.68,47.8),(47.68,50.65),(47.68,53.45),(47.68,60.7),(37.95,65.2),(42.83,65.2),(47.68,65.2),(20.35,1.79),(9.2,8.05)])
A_(174.73,164.23,[(x,s) for s in(26.97,31.79) for x in(38.34,42.87,47.40)]);A_(174.2,164.2,[(47.42,s) for s in(11.54,15.77,20.00)])          # entry and porch as dimensioned: 54 3/8 in apart; porch 63 1/8 in off the wall, 50 3/4 in apart, the north one on the centre of the steps
AIM={(24.06,49.85):(-.5,0),(24.06,56.9):(-.5,0),(29.05,62.7):(0,-.34),(34.04,62.7):(0,-.34),**{(x,31.79):(0,-.34) for x in(38.34,42.87,47.40)}}        # wall washers: fireplace, south wall, charred entry wall
# over the island: Stickbulb linear pendant, clear white oak bar, matte black stem and canopy, 36 in above the top, 3000 K
z_=cabinets.IT+3
for w_,l_,s_,z0,z1,m_ in((.0625,8.33,53.95,z_+.012,z_+.104,'oak_stick'),(.04,8.27,53.95,z_,z_+.012,'led_k'),(.075,.34,53.95,z_+.03,z_+.125,'black_m'),(.031,.031,53.95,z_+.125,174.61,'black_m'),(.458,.625,53.95,174.6,174.73,'black_m')):
    D['parts'].append(dict(m=m_,g='L1',k='light',r='kitchen',p=[(40.2+a*w_/2,s_+c*l_/2) for a,c in((-1,-1),(1,-1),(1,1),(-1,1))],z=[z0,z1]))
M.add('led_k','#ffe6c8',.5,e='#ffc88f',en=20,ed=2,nosamp=1);M.add('oak_stick','#dcc39c',.5,bump=30,bs=.06);M.add('black_m','#121213',.6,.3)
# 85 inch television; hand-woven rug
D['parts'][818].update(p=[(21.42,53.8-3.09),(21.53,53.8-3.09),(21.53,53.8+3.09),(21.42,53.8+3.09)],z=[168.16,171.64])
M.MD['rug2']=dict(c='#ffffff',r=1,t='rug',tw=11.8,th=13.2,org=(23.4,47.2,0),bump=60,bs=.12);D['parts'][909].update(p=[(23.4,47.2),(35.2,47.2),(35.2,60.4),(23.4,60.4)],m='rug2')
# corner window by the fireplace: wall core and outside cladding stood 1.2 in proud of the plaster; now flush up to the frame. Corner post black
for i in(224,):D['parts'][i]['p']=[(a,max(b_,64.80)) for a,b_ in D['parts'][i]['p']]          # outside cladding showed as a strip in the living room wall: kept behind the plaster
# display alcove in the side of the fireplace block, facing the dining room
p_=D['parts'][761];ax0,ax1,as0,as1,az0,az1=props.ALCOVE
for x0,x1,s0,s1,z0,z1 in((18.35,ax0,as0,as1,az0,az1),(ax1,21.4,as0,as1,az0,az1),(18.35,21.4,as0,as1,az1,p_['z'][1]),(18.35,21.4,as0,as1,p_['z'][0],az0)):D['parts'].append(dict(p_,p=[(x0,s0),(x1,s0),(x1,s1),(x0,s1)],z=[z0,z1]))
p_['p']=[(18.35,as1),(21.4,as1),(21.4,60),(18.35,60)]
def clampx(i,x):D['parts'][i]['p']=[(min(q[0],x),q[1]) for q in D['parts'][i]['p']]
for i in(464,474):                                 # upstairs corner reached down through the living room ceiling: lower end kept outside
    q=D['parts'][i];D['parts'].append(dict(q,p=[(min(a[0],21.3),a[1]) for a in q['p']],z=[q['z'][0],174.82]));q['z']=[174.82,q['z'][1]]
for i in(246,252,253):clampx(i,21.3)
for i in(243,244,245):clampx(i,21.4)
for i in(760,761,763):D['parts'][i]['p']=[(q[0],60.5 if q[1]>59.9 and q[0]>21 else q[1]) for q in D['parts'][i]['p']]
for i in(233,243):D['parts'][i]['m']='steel'
# cooking: 36 in five-burner gas hob and a separate 15 in induction module (built in props.hobs)
for i in range(1017,1023):D['parts'][i].update(p=[(47.5,58),(47.52,58),(47.52,58.02),(47.5,58.02)],z=[167.6,167.7])
# fireplace: light grey plaster wall, Storm Negro hearth, blackened steel panels under a knife-thin steel mantel
M.add('subfloor','#c9a56f',.8,clay='#c9a56f')          # plywood shows in the build phase where cabinets, pantry wall and fireplace will stand
for q_ in((36.3,49.2,33.9,66.95),(17.95,36.3,41.05,60.05),(20.95,36.3,60.05,64.85),(35.35,36.3,64.85,66.95)):D['parts'].append(dict(m='subfloor',g='L1',k='floor',p=[(q_[0],q_[2]),(q_[1],q_[2]),(q_[1],q_[3]),(q_[0],q_[3])],z=[164.6,164.645]))
M.MD['plaster_fp'].update(c='#f1f3f4');
W_=os.environ.get('WALL','trowel');M.MD['plaster_fp'].update(c='#ffffff',t=W_,ht=W_+'_h',hd={'lime':.012,'trowel':.022}[W_],r={'lime':.95,'trowel':.72}[W_]);M.MD['plaster_fp'].pop('bump',0)          # TV wall and its alcove: hand trowelled plaster (walls.py)
M.add('plaster_stair','#c3c8d2',.93,t='stucco',tw=18.5,th=18.5,bump=7,bs=.10);M.add('storm_negro','#ffffff',.52,t='storm',tw=5.25,th=10.5);M.add('patina','#4a4b4d',.36,.75,bump=1.1,bs=.05)
R_=lambda x0,x1,s0,s1:[(x0,s0),(x1,s0),(x1,s1),(x0,s1)]
D['parts'][816].update(p=R_(21.4,22.6,48.0,59.3),z=[165.13,165.73],m='storm_negro');D['parts'][817].update(p=R_(21.4,22.3,48.2,59.1),m='steel')
D['parts'][770].update(p=R_(21.4,21.62,48.2,51),z=[165.73,167.08],m='patina');D['parts'][771].update(p=R_(21.4,21.62,56.6,59.1),z=[165.73,167.08],m='patina')
for q,z_ in((R_(21.4,21.92,48.05,59.25),[167.08,167.115]),(R_(21.4,21.62,51,56.6),[165.73,165.80])):D['parts'].append(dict(D['parts'][770],p=q,z=z_))
# oak caps on the outside of the glass, one per tread, so the balustrade looks clamped in the wood
gs1=max(q[1] for q in D['parts'][1441]['p']);gs0=min(q[1] for q in D['parts'][1441]['p'])
for i in range(1423,1441):
    p=D['parts'][i];x0_,x1_=min(q[0] for q in p['p']),max(q[0] for q in p['p']);p['p']=[(a_,min(c_,gs0-.012)) for a_,c_ in p['p']]
    D['parts'].append(dict(p,p=[(x0_,gs1+.012),(x1_,gs1+.012),(x1_,gs1+.15),(x0_,gs1+.15)]))
# band between the lower and upper dining windows: black like the frames, on all three sides
for i in(273,286,514,525,261,271,274,284):D['parts'][i]['m']='steel'     # and the window corners by the tree
for i in(271,274,284,287):
    p=D['parts'][i];D['parts'].append(dict(p,m='steel',z=[174.3,p['z'][1]]));p['z']=[p['z'][0],174.3]
for q in([(13.44,29.2),(18.42,29.2),(18.42,29.3),(13.44,29.3)],[(18.3,24.96),(18.42,24.96),(18.42,29.3),(18.3,29.3)]):D['parts'].append(dict(p,m='steel',p=q,z=[174.68,175.98]))      # edge of the upstairs landing, round the corner to the stair
D['parts'][1571]['p']=[(48.6,14),(50,14),(50,34.35),(49.37,34.35),(49.37,22.2),(48.6,22.2)]          # stood inside the entry window: plain white wall there
# A5.9/4: one 6 in. riser from the sunken entry up to the dining floor, only as wide as the dining opening; the basement stair beside it starts level with the entry floor
P_=D['parts'];rect=lambda x0,s0,x1,s1:[(x0,s0),(x1,s0),(x1,s1),(x0,s1)];s_=dict(P_[641]);P_[641]['p']=rect(36.3,33.3,42.1,67.0);P_[640]['p']=rect(42.1,33.3,49.3,67.0)
# the mudroom is on the entry level too (A4.2, A5.8)
P_[638]['p']=[(17.9,-.3),(42.1,-.3),(42.1,16.06),(30.1,16.06),(30.1,22.1),(17.9,22.1)];P_[642]['p']=rect(17.9,22.1,30.1,24.9)
for q in(rect(36.3,22.1,49.3,33.3),rect(30.1,16.06,42.1,22.1),rect(30.1,22.1,36.3,24.9)):P_.append(dict(s_,p=q,z=[163.5,164.12]))
P_[744].update(z=[164.12,174.81],p=rect(36.69,21.9,37.11,24.95))
# entry floor: Inalco Pacific grey in large slabs cut as on A5.9/0. Joints line up with the finished corner, the door jamb and the end of the stair wall
M.MD['pacific_gris']=dict(M.MD['tile_gris'],c='#b2b5ba',r=.5,t='pacific_gris',tw=10.5,th=5.25,rot=1,b=.002);M.MD['grout']=dict(c='#5f5f5c',r=.9,clay='#c9a56f');g_=.006
for q in([(36.4,24.95),(41.5,24.95),(41.5,33.3),(36.3,33.3),(36.3,29.0),(36.4,29.0)],rect(41.5,24.95,44.24,33.3),rect(44.24,24.95,48.7,33.3),rect(37.1,22.4,41.5,24.95),rect(41.5,22.4,44.24,24.95),rect(44.24,22.4,48.7,24.95),rect(30.1,16.1,36.69,24.5),rect(36.69,16.1,41.5,22.4)):
    X,Y=[a for a,_ in q],[c for _,c in q];P_.append(dict(P_[700],m='pacific_gris',p=[(a+g_*((a==min(X))-(a==max(X))),c+g_*((c==min(Y))-(c==max(Y)))) for a,c in q]))
P_[700].update(m='grout',p=[(36.4,22.4),(48.7,22.4),(48.7,33.3),(36.3,33.3),(36.3,29.0),(36.4,29.0)],z=[164.13,164.22]);P_[698].update(m='grout',p=[(30.1,16.1),(41.5,16.1),(41.5,22.4),(36.4,22.4),(36.4,24.5),(30.1,24.5)],z=[164.13,164.22])
for i in(1445,1475):P_[i]['p']=[(a,c+3.78) for a,c in P_[i]['p']]          # both handrails are on the glass side, none on the plaster wall
# front door (schedule no. 1, entry pivot): one solid black leaf with full-height bar pulls in a fixed frame, pivot set in from the right jamb; slim sidelight beside it
XM={42.35:42.27,42.48:42.33,43.02:43.61,43.15:43.665,43.6:44.25,43.73:44.26,47.97:48.73,48.1:48.745}          # sidelight 1'-4", door 4'-6", piers between: as drawn on A5.9/0
for i in range(82,106):P_[i]['p']=[(XM.get(round(a,2),a),c) for a,c in P_[i]['p']]
P_[96]['m']='glass';P_[92]['m']='door_black';P_[140]['p']=[(max(a,48.77),c) for a,c in P_[140]['p']];P_[107]['m']='richlite'          # black corner trim beside the big entry window
# three high windows over the porch wall (plan: by the door, one long 11'-11" one, shower): one continuous black band up to the soffit, an even 4 in. of black between panes (the drawing has wider, uneven posts; slimmed on request), siding only below the sill
SM={.3:.58,.43:.71,2.87:3.395,3.0:3.475,3.4:3.645,3.53:3.725,12.07:15.735,12.2:15.815,15.3:15.815,15.8:15.985,15.93:16.065,21.47:21.91,21.6:22.04};P_[729]['p']=[(min(a,41.6),c) for a,c in P_[729]['p']]
for i in range(36,82):P_[i]['p']=[(a,SM.get(round(c,2),c)) for a,c in P_[i]['p']]
P_[61]['p']=[(a,max(c,22.1)) for a,c in P_[61]['p']];P_[747]['p']=rect(41.7,22.1,41.95,22.41)
for i in(36,39,45,48):
    q=P_[i];P_.append(dict(q,z=[174.3,q['z'][1]]));P_.append(dict(q,m='steel',p=[(a if i==36 else min(a,41.99),c) for a,c in q['p']],z=[172.4,174.3]));q['z']=[q['z'][0],172.4]
# north balcony: glass guard along the whole edge and round the east end to the wall (the drawing stops it at the door), on a slim black shoe
P_[1523]['p']=rect(25.8,-.30,42.10,-.25);P_.append(dict(P_[1523],p=rect(42.05,-.25,42.10,2.84)))
for q in(rect(25.8,-.33,42.13,-.22),rect(42.02,-.22,42.13,2.84)):P_.append(dict(P_[1523],m='steel',k='frame',p=q,z=[175.85,176.06]))
# skylight over the stair: six equal units in black frames (five on the roof plan, six on request), darker glass so it does not read as the white shaft below
M.add('glass_sky','#ffffff',.05,tint=(.60,.66,.70))
w_=(37.36-18.44+.22)/6
for i in range(6):
    q=dict(P_[1090],m='glass_sky',p=rect(18.44+i*w_,21.14,18.44+(i+1)*w_-.22,29.06),z=[190.32,190.38])
    if i<5:P_[1090+i]=q
    else:P_.append(q)
for q in[rect(18.0,20.7,37.8,21.14),rect(18.0,29.06,37.8,29.5),rect(18.0,21.14,18.44,29.06),rect(37.36,21.14,37.8,29.06)]+[rect(18.44+i*w_-.22,21.14,18.44+i*w_,29.06) for i in range(1,6)]:P_.append(dict(P_[1095],m='steel',k='frame',p=q,z=[190.26,190.48]))
# roof deck guards: skylight curb and west parapet up to the drawn 36 in; lift shaft reaches as far north as the skylight, which closes the walk to the stair
for i in range(1086,1090):P_[i]['z'][1]=190.2
for i in(*range(1095,1099),1483):P_[i]['z'][1]=190.33
for i in range(1095,1099):P_[i]['m']='cedar'          # skylight curb in the same boards as the house
P_[1491]['p']=rect(7.1,20.2,13.3,29.4);P_[1492]['p']=rect(7.1,20.2,13.3,20.7);P_[1493]['p']=rect(12.8,20.7,13.3,29.4);P_.append(dict(P_[1492],p=rect(7.1,20.7,7.6,23.9)))
P_[1482]['p']=rect(13.3,20.2,18.0,28.7);P_.append(dict(P_[1489],p=[(17.48,20.2),(17.52,20.17),(18.04,20.69),(18.0,20.72)]))
# roof deck: boards on top only, the raised edge under them is plain dark metal
for i in(1480,1481,1482):q=P_[i];P_.append(dict(q,m='richlite',k='clad',z=[186.3,187.21]));q['z']=[187.21,187.33]
# balustrades are low-iron glass: clear, without the milky underside reflection
M.add('glass_rail','#ffffff',.03,tint=(.93,.955,.945))
for i,p in enumerate(P_):
    if p['m']=='glass' and (i in(1149,1150,1545) or p['z'] in([187.33,190.83],[175.85,179.35])):p['m']='glass_rail'
for i in(1495,1497,1499,1500):P_[i]['m']='glass_sky'          # the small skylights too
# dining: upper white wall comes forward to the face of the black corner post, one flat plane as on the upper plan
P_.append(dict(P_[1146],p=rect(18.35,40.40,36.25,40.96),z=[174.72,185.2]))
# a slim black cap on every glass guard, indoors and out; the panes butt together without a visible joint
for i in(1149,1150,1477,1478,1479):P_[i]['m']='glass_rail'
for p in [p for i,p in enumerate(P_) if p['m']=='glass_rail' and len(p['p'])==4 and i!=1545]:
    q=[Vector(c) for c in p['p']];a_,b_=(q[0]+q[3])/2,(q[1]+q[2])/2
    if (q[1]-q[0]).length<(q[2]-q[1]).length:a_,b_=(q[0]+q[1])/2,(q[2]+q[3])/2
    u_=(b_-a_).normalized()*.09;w_=Vector((-u_.y,u_.x));z1=p['z'][1];P_.append(dict(p,m='door_black',k='frame',p=[tuple(c) for c in(a_-u_-w_,b_+u_-w_,b_+u_+w_,a_-u_+w_)],z=[z1-.05,z1+.08]))
M.add('door_black','#121212',.42,bump=60,bs=.05);P_[101].update(m='door_black',k='door',p=rect(44.27,22.36,48.715,22.53),z=[164.28,174.15]);P_[104]['z']=[164.23,164.26]
M.add('riser','#8f6c48',.55,t='planks',tw=8,th=1.2);p=D['parts'][751];D['parts'].append(dict(p,m='riser',p=[(36.2,29.0),(36.34,29.0),(36.34,33.3),(36.2,33.3)],z=[164.23,164.60]));p.update(p=[(36.15,29.0),(36.42,29.0),(36.42,33.3),(36.15,33.3)],z=[164.60,164.735])
# outdoor concrete steps: each tread is a thin slab floating on a recessed base, warm LED strip under the lip. e: edges left open (N S E W)
M.add('strip','#ffe0b4',.4,e='#ffb25c',en=22,ed=1.5,nosamp=1);STRIPS=[]
def floating(i,e,below=True):
    p=D['parts'][i];x0,s0,x1,s1=bb(p);z=p['z'][1];lip,st=.07,.34;R=lambda a,b_,c,d_:[(a,c),(b_,c),(b_,d_),(a,d_)]
    a0,a1,c0,c1=x0-lip*('W' in e),x1+lip*('E' in e),s0-lip*('N' in e),s1+lip*('S' in e);b0,b1,d0,d1=x0+st*('W' in e),x1-st*('E' in e),s0+st*('N' in e),s1-st*('S' in e)
    p.update(p=R(a0,a1,c0,c1),z=[z-.24,z]);D['parts'].append(dict(p,p=R(b0,b1,d0,d1),z=[160,z-.239]))
    k=.13;y=z-.262
    for c,q,to in(('N',R(a0+k,a1-k,c0+k,c0+k+.06),(0,-1)),('S',R(a0+k,a1-k,c1-k-.06,c1-k),(0,1)),('E',R(a1-k-.06,a1-k,c0+k,c1-k),(1,0)),('W',R(a0+k,a0+k+.06,c0+k,c1-k),(-1,0))):
        if c in e:D['parts'].append(dict(p,m='strip',p=q,z=[y,z-.241]));xs=[v[0] for v in q];ss_=[v[1] for v in q];STRIPS.append(((xs[0]+xs[2])/2,(ss_[0]+ss_[2])/2,y-.01,to,max(abs(xs[2]-xs[0]),abs(ss_[2]-ss_[0]))))
for i,e in((1557,'N'),(1558,'E'),(1559,'E'),(1560,'SE'),(1561,'SE'),(1562,'SE'),(1563,'SE'),*((i,'S') for i in range(1574,1579)),*((i,'W') for i in range(1580,1585))):floating(i,e)
for a,b_ in((1557,1558),(1558,1559),(1559,1560),(1560,1561),(1561,1562),(1562,1563),(1574,1575),(1575,1576),(1576,1577),(1577,1578),(1578,1579),(1580,1581),(1581,1582),(1582,1583),(1583,1584)):      # the slab below runs on under the lip above
    lo,up_=D['parts'][b_],D['parts'][a];x0,s0,x1,s1=bb(lo);X0,S0,X1,S1=bb(up_);m=.34
    if abs(S0-s1)<.2:s1+=m
    elif abs(S1-s0)<.2:s0-=m
    elif abs(X1-x0)<.2:x0-=m
    elif abs(X0-x1)<.2:x1+=m
    lo['p']=[(x0,s0),(x1,s0),(x1,s1),(x0,s1)]
for i,p in enumerate(D['parts']):        # the water bowl by the walk reads as a bin: out
    if p['g']=='SITE' and 52.4<bb(p)[0] and bb(p)[2]<54.6 and 27.5<bb(p)[1] and bb(p)[3]<29.7:p.update(z=[150,150.01])
D['parts'][1146]['z']=[174.73,185.2]          # upper wall runs down over the floor edge: one flat face from ceiling to top
DOOR={101};SKIP={42,43,44,55,56,57,*range(72,77),106,*range(910,929),929,930,931,*range(939,993),996,*range(1017,1023),*range(1029,1037),1039,*range(997,1010),829,830,831,832}
stat={};clust=[]
def st(k,par,snow):
    if k not in stat:stat[k]=(B(M,snow),par)
    return stat[k][0]
door=B(M)
for i,p in enumerate(D['parts']):
    g,k=p['g'],p['k'];x0,s0,x1,s1=bb(p);cx,cy=(x0+x1)/2,(s0+s1)/2
    if i in SKIP or k=='xmas' or (k=='tree' and math.hypot(cx-63,cy-30.5)<3):continue          # no. 1 by the drive is a black pine on the tree list, left out with the red maple: the strip by the drive is a single row of white hydrangeas
    if i in DOOR:put(door,p);continue
    if g in('L1','CORE') and k in('wall','clad','frame','glass','door','stair'):
        b=B(M,1 if k=='clad' else 0);put(b,p);o=b.obj(f'{k}{i}',(cx,-cy,E(F)),ROOT)
        if g=='L1' or k in('wall','glass'):FIN.append(o)
        else:ANI.append((o,'z',4.1+1.0*clamp((cx-18)/20) if k!='wall' else wave(cy,.95,1.45),.6))
        continue
    if g=='L1':
        if k in('ceil','roof'):put(st('R1',SLG,1 if k=='roof' else 0),p)
        elif k in('furn','loose','light','tile'):clust.append((i,p,(x0-.06,s0-.06,x1+.06,s1+.06)))
        else:put(st('L1s',ROOT,0),p)
        continue
    if g=='L0':
        if k in('furn','loose','ceil'):continue
        put(st('L0',ROOT,1 if k=='clad' else 0),p);continue
    if g=='L2':
        ex=k in('clad','roof','frame') or 'deck' in p['m']
        if k in('slab','floor','roof') or (k=='soffit' and p['z'][1]<180):put(st('L2se' if ex else 'L2s',SLG,1 if ex else 0),p)
        elif k in('ceil','soffit'):put(st('L2c',RFG,0),p)
        else:
            b=B(M,1 if ex else 0);put(b,p);furn=k in('furn','loose');z0=p['z'][0] if furn else min(p['z'][0],175.9)
            FIN.append(b.obj('u%d'%i,(cx,-cy,E(z0)),L2G)) if not furn else clust.append((i,p,(x0-.06,s0-.06,x1+.06,s1+.06)))
        continue
    if g=='ROOF':put(st('RF',RFG,1),p);continue
    if g=='SITE':
        if not inside(cx,cy):continue
        if k=='site' and p['m'] not in('fence','steel','steel_lt','wicker','fabric_out','conc_bf','conc_lt','water','gen_body','gen_lid','meter_box','glass'):put(st('SITE',ROOT,1),p);continue
        if k=='site' and p['m']=='conc_bf':
            b=B(M,1);put(b,p);ANI.append((b.obj('bf',(cx,-cy,E(p['z'][0])),ROOT),'z',2.9,.8));continue
        if k in('site','tree') or p['z'][1]-p['z'][0]>2:
            b=B(M,1);put(b,p);t0=4.0+1.5*rnd.random() if k!='tree' else 5.3+.02*cy;ANI.append((b.obj('site%d'%i,(cx,-cy,E(p['z'][0])),ROOT),'z',t0,.6));continue
        clust.append((i,p,(x0-.08,s0-.08,x1+.08,s1+.08)))
DRP=[];dr=random.Random(3)
def drop(o,x,s,up=0,late=0):DRP.append((o,o.location.z,late+(12.0+.75*clamp(s/60)+.2*dr.random()) if up else 5.7+2.3*clamp((s+2)/66)+.25*dr.random()))
CL=[]
def pop(o,x,s,inside_=True):          # everything inside the house waits for the finished walls; the frame stands empty. Only the garden pops up in the build phase
    t0=4.3+3.6*clamp((s+2)/68)*.75+.9*rnd.random();CL.append((x,s,t0))
    if inside_:FIN.extend([q for q in(o,*o.children_recursive) if q.type=='MESH'])
    else:ANI.append((o,'u',t0,.55))
for l in D['lines']:                                  # panel joints
    x0,s0,z0,x1,s1,z1,ty,g=l;w=.045 if g=='L2' else .02;b=B(M,1 if g=='L2' else 0)
    if g=='L1' and ty.startswith('seam'):      # cabinet joints: 3-4 mm, tone on tone
        k_='seam_k' if ty=='seam' else 'reveal_lt';n_,d_=.006,.022;hx,hs=(n_,d_) if abs(s0-64.44)<.05 else (d_,n_)
        if abs(z1-z0)>.1:b.box(x0,s0,E(min(z0,z1)),hx*2,hs*2,abs(z1-z0),k_)
        elif abs(x1-x0)>.1:b.box((x0+x1)/2,s0,E(z0)-n_,abs(x1-x0),d_*2,n_*2,k_)
        else:b.box(x0,(s0+s1)/2,E(z0)-n_,d_*2,abs(s1-s0),n_*2,k_)
    elif abs(z1-z0)>.1:b.box(x0,s0,E(min(z0,z1)),w*2,w*2,abs(z1-z0),'steel' if ty=='seam' else 'reveal_lt')
    else:b.prism([(min(x0,x1)-w,min(s0,s1)-w),(max(x0,x1)+w,min(s0,s1)-w),(max(x0,x1)+w,max(s0,s1)+w),(min(x0,x1)-w,max(s0,s1)+w)],[E(z0)-w,E(z0)+w],'steel')
    if g=='L2':FIN.append(b.obj('ln',((x0+x1)/2,-(s0+s1)/2,E(175.9)),L2G))
    else:(FIN.append(b.obj('ln',((x0+x1)/2,-(s0+s1)/2,E(F)),ROOT)) if not ty.startswith('seam') else pop(b.obj('ln',((x0+x1)/2,-(s0+s1)/2,E(F)),ROOT),(x0+x1)/2,(s0+s1)/2))
for k,(b,par) in stat.items():b.obj(k,(0,0,0),par)
# front door leaf, hinged at its east jamb
HINGE=(48.14,-22.44,E(164.23));DO=empty('DOOR',ROOT);DO.location=HINGE
for s_ in(22.36-.15,22.53+.15):
    door.box(44.66,s_,E(165.9),.07,.05,6.4,'steel',.01)
    for z_ in(166.3,171.8):door.box(44.66,(s_+22.445)/2,E(z_),.05,abs(s_-22.445),.05,'steel')
props.wreath(door,46.49,22.27,E(170.4),.82,rnd);dl=door.obj('leafdoor',HINGE,DO);dl.location=(0,0,0);FIN.append(dl)
# furniture clusters pop up as whole pieces
par=list(range(len(clust)))
def find(a):
    while par[a]!=a:a=par[a]
    return a
flat=lambda c:c[1]['z'][1]-c[1]['z'][0]<.07 and c[1]['m'] in('rug','wool_grey','rug2')
for a in range(len(clust)):
    for c in range(a):
        p,q=clust[a],clust[c];A,C=p[2],q[2]
        if not flat(p) and not flat(q) and p[1]['g']==q[1]['g'] and A[0]<C[2] and C[0]<A[2] and A[1]<C[3] and C[1]<A[3]:par[find(a)]=find(c)
gr={}
for a,c in enumerate(clust):gr.setdefault(find(a),[]).append(c)
sph=[q for q in D['sph'] if q['m'] not in('green',) and not q['m'].startswith('leaf')]
# nine Tom Dixon Melt pendants, A to I from the tree end: x, s, medium or mini, finish, top of globe in inches above the floor
MELT=dict(A=(22.08,35.68,1,'cu',102),B=(23.16,35.93,0,'cu',75),C=(23.74,34.18,1,'ch',96),D=(25.25,34.18,0,'ch',91),E=(25.17,35.93,1,'cu',94),F=(26.91,34.77,1,'cu',106),G=(26.91,36.19,0,'ch',114),H=(27.99,35.44,0,'cu',96),I=(28.84,34.01,1,'ch',86))
sph=[q for q in sph if not(q['g']=='L1' and q['m'] in('copper','smoke') and q['c'][2]>172)]
for k_,(x,s,big,fin,top) in MELT.items():MELT[k_]=(x,s,.82 if big else .458,'melt_'+fin,F+top/12)
def hang(k_):
    x,s,r_,m_,zt=MELT[k_];b=B(M);z=E(zt-.76*r_);props.melt(b,x,s,z,r_,m_,random.Random(ord(k_)*7));b.tube([(x,s,E(zt)+.3),(x,s,E(185.1))],.011,'steel_lt',6);pop(b.obj('melt',(x,-s,E(185)),ROOT),x,s)
def split(v):          # the kitchen is one run of touching cabinets: set down as fridge and pantry, tall units, sink wall, south wall
    q=[c for c in v if c[1]['g']=='L1' and (c[2][0]+c[2][2])/2>35.5 and (c[2][1]+c[2][3])/2>33.4]
    if len(q)<20 or v[0][1]['k']=='light':return [v]
    G_={}
    for c in v:x,s=(c[2][0]+c[2][2])/2,(c[2][1]+c[2][3])/2;G_.setdefault('south' if s>64 and x<46.6 else 'pantry' if s<43.4 and x<46.3 else 'tall' if s<47.18 else 'sink',[]).append(c)
    return list(G_.values())
for v in [w for v in gr.values() for w in split(v)]:
    bx=[min(c[2][0] for c in v),min(c[2][1] for c in v),max(c[2][2] for c in v),max(c[2][3] for c in v)];b=B(M,1 if v[0][1]['g']=='SITE' else 0)
    for c in v:put(b,c[1])
    for q in list(sph):
        if q['g']==v[0][1]['g'] and bx[0]<q['c'][0]<bx[2] and bx[1]<q['c'][1]<bx[3] and q.get('r')!='living':b.ball(q['c'][0],q['c'][1],E(q['c'][2]),q['rad'],q['m'],q.get('sy',1),28);sph.remove(q)
    x,s=(bx[0]+bx[2])/2,(bx[1]+bx[3])/2;z=min(E(c[1]['z'][0]) for c in v);pend=v[0][1]['k']=='light'
    o=b.obj('cl',(x,-s,max(c[1]['z'][1] for c in v)-TABLE if pend else z),L2G if v[0][1]['g']=='L2' else ROOT);tall=max(c[1]['z'][1] for c in v)-min(c[1]['z'][0] for c in v)
    kit=v[0][1]['g']=='L1' and x>35.5 and s>33.4 and not pend
    if kit:print('kitchen',[round(q,1) for q in bx],{c[1]['k'] for c in v},round(tall,1),flush=True)
    if kit or v[0][1]['g'] in('L1','L2') and not pend and all(c[1]['k'] in('furn','loose') for c in v) and tall<5.3:drop(o,x,s,v[0][1]['g']=='L2')      # other tall joinery comes with the walls
    elif v[0][1]['g']=='L2':FIN.append(o)
    else:pop(o,x,s,v[0][1]['g']!='SITE')
for q in sph:
    if q['g']=='SITE' and inside(*q['c'][:2]) or (q['g']=='L1' and q.get('r')!='living'):b=B(M,1 if q['g']=='SITE' else 0);b.sup(q['c'][0],q['c'][1],E(q['c'][2]),2*q['rad'],2*q['rad'],2*q['rad']*q.get('sy',1),q['m'],.8 if q['m']=='boulder' else 1,.8 if q['m']=='boulder' else 1,rnd.random()*3);pop(b.obj('sp',(q['c'][0],-q['c'][1],E(q['c'][2]-q['rad']*.8)),ROOT),*q['c'][:2],q['g']!='SITE')
[hang(k_) for k_ in MELT]
def piece(fn,x,s,z,*a):
    b=B(M);fn(b,*a);o=b.obj(fn.__name__,(x,-s,E(z)),ROOT);n_=fn.__name__
    if n_ in('kitchen','appliances'):drop(o,x,s,0,.35)          # once the cabinets stand
    else:(drop if n_ in('chair','sofa','living','table','entry') else pop)(o,x,s)
    return o
for x in(22.1,25.1,28.1):piece(props.chair,x,32.35,F,x,32.35,1);piece(props.chair,x,37.85,F,x,37.85,-1)
piece(props.sofa,32.3,53.8,F);piece(props.living,26.8,53,F,rnd);piece(props.table,25.1,35.1,F+2.4,rnd);piece(props.kitchen,40.6,54,F,rnd);piece(props.gifts,17.4,37.4,F,rnd);piece(props.entry,43.4,32.5,164.23,rnd);b=B(M);props.island(b);drop(b.obj('island',(40.6,-54.1,E(F)),ROOT),40.6,54.1);piece(props.appliances,45,44,F,rnd);piece(props.hood,props.HOOD[0],props.HOOD[1],F+8);piece(props.alcove,19.85,47.9,F+3)
TR=props.tree(M,ROOT,17.15,37.45,E(F),17.0,3.05,rnd);pop(TR,17.15,37.45)
for q in((43.0,15.1),(47.9,15.1)) if 0 else ((43.45,18.4),):[pop(o,*q) for o in props.planter(M,ROOT,q[0],q[1],E(164.23),rnd)]
b=B(M);[props.lantern(b,*q) for q in((48.55,20.6,E(164.23),1.5),)];o=b.obj('lanterns',(50,-18,E(160)),ROOT);FIN.append(o)
b=B(M);props.garland(b,[(49.3,14.4,E(167.38)),(49.3,18,E(167.38)),(49.62,22,E(167.38)),(49.7,26,E(167.38)),(49.7,30,E(167.38)),(49.7,34,E(167.38))],rnd,.42,16,3);FIN.append(b.obj('wallg',(49,-24,E(167.3)),ROOT))
# outdoor string lights: in the garden trees and along the kitchen sill
XL=B(M)
b=B(M);props.garland(b,[(49.55,47,E(SILL+.08)),(49.55,52,E(SILL+.08)),(49.55,57,E(SILL+.08)),(49.55,62,E(SILL+.08)),(49.55,66.8,E(SILL+.08))],rnd,.32,16,2);FIN.append(b.obj('sillg',(49.5,-57,E(168.9)),ROOT))
# roof deck: lounge, fire table and planting, set down in their real colours once the roof is finished
ROOFD=[]
for o,x,s in props.roofdeck(M,ROOT,E(187.33)):ROOFD.append(o);DRP.append((o,o.location.z,17.55+1.25*clamp((42-x)/26)+.15*dr.random()))
# foliage cards, grouped by plant
G=[q for q in D['sph'] if q['m']=='green' or q['m'].startswith('leaf')];Gc=np.array([q['c'] for q in G]);Gr=np.array([q['rad'] for q in G]);cards={}
for lf in r['leaves']:
    if lf['g']=='L0':continue
    Pv=np.array(lf['P']).reshape(-1,6,3);U=np.array(lf['U']).reshape(-1,6,2);C=np.array(lf['C']).reshape(-1,6,3)
    Pv=np.stack([Pv[...,0],-Pv[...,2],Pv[...,1]+r['Z0']-TABLE],-1);ce=Pv.mean(1)
    d=np.linalg.norm(ce[:,None]*[1,-1,1]+[0,0,TABLE]-Gc[None],axis=2)/Gr;n=d.argmin(1)
    for j in np.unique(n):cards.setdefault(int(j),[]).append((lf['g'],Pv[n==j],U[n==j],C[n==j]))
trunks=[(-3.5,8.5),(-3,56.5),(-13,68),(13.5,83.5),(63,30.5),(-21,27)]
for j,L in cards.items():
    c=G[j]['c'];g=L[0][0]
    if g=='SITE' and 42<c[0]<56 and -7<c[1]<9 or (50<c[0]<78 and 27.5<c[1]<34):continue          # the L bed is planted in plants.py
    if (g=='SITE' and not inside(c[0],c[1])) or (g=='L1' and (abs(c[0]-25.1)<.1 or abs(c[0]-27.6)<.1)):continue
    P0=np.concatenate([q[1] for q in L]);U=np.concatenate([q[2] for q in L]);C=np.concatenate([q[3] for q in L])*([.74,.52,.56] if G[j]['m']=='leaf_pink' else 1);n=len(P0);me=bpy.data.meshes.new('lf')
    base=[(a,s) for a,s in trunks if math.hypot(a-c[0],s-c[1])<4.6];ox,os_=base[0] if base else c[:2];oz=E(c[2])-G[j]['rad']*(1.8 if base else .9);o3=np.array([ox,-os_,oz])
    me.from_pydata((P0.reshape(-1,3)-o3).tolist(),[],[(6*i+a,6*i+b_,6*i+c_) for i in range(n) for a,b_,c_ in((0,1,2),(3,4,5))]);me.uv_layers.new().data.foreach_set('uv',U.reshape(-1))
    ca=me.color_attributes.new('col','FLOAT_COLOR','CORNER');ca.data.foreach_set('color',np.concatenate([C.reshape(-1,3)**2.2,np.ones((6*n,1))],1).reshape(-1));me.materials.append(M.get('leaf',2 if g=='SITE' else 3))
    o=bpy.data.objects.new('lf',me);o.location=o3;o.parent=ROOT;bpy.context.collection.objects.link(o);ANI.append((o,'u',(6.0 if base else 4.6)+.02*clamp(c[1]/90)*60+.9*rnd.random(),.7))
    if base and g=='SITE':          # fairy lights in the garden trees
        q=P0.reshape(-1,6,3).mean(1)
        for w_ in q[np.random.RandomState(j).choice(len(q),min(len(q),46),False)]:XL.ball(w_[0],-w_[1],w_[2],.06,'xmas',1,6)
# terrain, clipped to the lot, with a cut edge like an architect's site model
TP=np.array(r['terrain']['P']).reshape(-1,3,3);TU=np.array(r['terrain']['U']).reshape(-1,3,2);tv=np.concatenate([np.stack([TP[...,0],TP[...,2],TP[...,1]+r['Z0']-TABLE],-1),TU],-1)
def clip(poly,a,b):
    out=[];f=lambda q:(b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0])
    for p,q in zip(poly,poly[1:]+poly[:1]):
        u,v=f(p),f(q)
        if u>=0:out.append(p)
        if (u>=0)!=(v>=0):out.append(p+(q-p)*(u/(u-v)))
    return out
b=B(M,1);c0=tv[...,:2].mean(1)
for quad in([LOT[0],LOT[1],LOT[4],LOT[5]],[LOT[1],LOT[2],LOT[3],LOT[4]]):
    for t in tv:
        pl=[q for q in t]
        for a,c in zip(quad,quad[1:]+quad[:1]):
            pl=clip(pl,a,c)
            if len(pl)<3:break
        if len(pl)>2:b.poly([(q[0],-q[1],q[2]) for q in pl],[(q[3],q[4]) for q in pl],'terrain')
V=tv.reshape(-1,5)
def hg(x,s):d=((V[:,:2]-(x,s))**2).sum(1);i=np.argpartition(d,6)[:6];w=1/(d[i]+1e-3);return float((V[i,2]*w).sum()/w.sum())
for (a,c),(d,e) in zip(LOT,LOT[1:]+LOT[:1]):
    n=60;Q=[(a+(d-a)*i/n,c+(e-c)*i/n) for i in range(n+1)];Z=[.35 if q[0]>86.4 and 33.8<q[1]<64.2 else hg(*q)+.02 for q in Q]
    for i in range(n):b.poly([(Q[i][0],-Q[i][1],-1),(Q[i+1][0],-Q[i+1][1],-1),(Q[i+1][0],-Q[i+1][1],Z[i+1]),(Q[i][0],-Q[i][1],Z[i])],[(0,0)]*4,'skirt')
for s_ in(33.8,64.2):
    for i in range(12):x_=69.4+i*17.1/12;xb=x_+17.1/12;b.poly([(x_,-s_,-1),(xb,-s_,-1),(xb,-s_,hg(xb,s_)+.05),(x_,-s_,hg(x_,s_)+.05)],[(0,0)]*4,'conc')
b.obj('terrain',(0,0,0),ROOT)
EAVE=[]
EAVE.append(XL.obj('strings',(0,0,0),ROOT))
# planting; comes up right behind the colour
GQ=np.asarray(M.image('terrain','jpg').pixels[:],np.float32).reshape(M.image('terrain','jpg').size[1],M.image('terrain','jpg').size[0],-1)[...,:3];TC=tv[...,:2]
def ground(x,s):
    a,b_,c=TC[:,0],TC[:,1],TC[:,2];d=(b_[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b_[:,0])*(a[:,1]-c[:,1])+1e-12;u=((b_[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b_[:,0])*(s-c[:,1]))/d;v=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(s-c[:,1]))/d;k=np.where((u>=-1e-4)&(v>=-1e-4)&(u+v<=1.0001))[0]
    if not len(k):return None
    k=k[np.argmax([u[i]*tv[i,0,2]+v[i]*tv[i,1,2]+(1-u[i]-v[i])*tv[i,2,2] for i in k])];return u[k]*tv[k,0]+v[k]*tv[k,1]+(1-u[k]-v[k])*tv[k,2]
def green(x,s,r_):          # lawn or bed all round this point, no paving
    for i in range(7):
        q=ground(x+(r_*math.cos(i) if i else 0),s+(r_*math.sin(i) if i else 0))
        if q is None:return False
        h_,w_=GQ.shape[:2];c=GQ[int(np.clip(q[4]%1*h_,0,h_-1)),int(np.clip(q[3]%1*w_,0,w_-1))]
        if c.min()>.38 or c[1]-c[2]<.03:return False
    return True
def gz(x,s):q=ground(x,s);return float(q[2]) if q is not None else hg(x,s)
PLT=[(o,k,float(np.interp(-x,(-112,-54,0,78),(0,.14,.92,1)))*3.2+15.2+.35+.5*rnd.random()) for o,x,k in plants.build(M,ROOT,E(163.48),gz,green,os.environ.get('BED','A'))];print('plants',len(PLT),flush=True)
# recessed lamps
LAMP=[]
def light(kind,name,loc,col,parent=None,**k):
    l=bpy.data.lights.new(name,kind);l.color=col
    for a,v in k.items():setattr(l,a,v)
    o=bpy.data.objects.new(name,l);o.location=loc;o.parent=parent;bpy.context.collection.objects.link(o);return o
WARM=(1,.72,.45);d1,d2=B(M),B(M)
for q in D['lamps']:
    x,s,z,fz,lv=q[:5]
    if lv not in(1,2):continue
    par_=ROOT if lv==1 else L2G;b=d1 if lv==1 else d2;b.lathe(x,s,E(z)-.03,[(.0001,0),(.15,0),(.17,.02)],'spot',14)
    o=light('SPOT','lamp',(x,-s,E(z)-.08),(1,.84,.67) if lv==1 and x>36 and s>42 else WARM,par_,shadow_soft_size=.16,spot_size=2.2,spot_blend=.8)
    wash=1
    for (ax,as_),(tx,ts) in AIM.items():
        if lv==1 and abs(ax-x)+abs(as_-s)<.1:o.rotation_euler=Vector((tx,ts,-1)).to_track_quat('-Z','Y').to_euler();o.data.spot_size=2.55;o.data.spot_blend=1;o.data.shadow_soft_size=.4;wash=1.7
    LAMP.append((o,lv,20.7+1.7*clamp((s+2)/68)+.15*rnd.random() if lv==1 else 21.5+1.3*rnd.random(),wash*(.7 if lv==1 and x>36 and s>42 else 1.0 if z<180 else 2.6)))
# step lights: charred entry wall only, 12 in up (the porch wall ones were dropped from the design)
M.add('step','#ffe2ba',.5,e='#ffc078',en=11,ed=.2,nosamp=1)
for x,s,z,ew in[(x_,33.05,165.23,0) for x_ in(38.86,45.84)]:
    d1.box(x,s,E(z)-.11,.03 if ew else .42,.42 if ew else .03,.2,'step')
    o=light('SPOT','step',(x+.08*ew,-s+.08*(1-ew),E(z)),WARM,ROOT,shadow_soft_size=.1,spot_size=2.4,spot_blend=.9);o.rotation_euler=Vector((.7*ew,.7*(1-ew),-1)).to_track_quat('-Z','Y').to_euler();LAMP.append((o,1,21.2,.07))
d1.obj('disc1',(0,0,0),SLG);d2.obj('disc2',(0,0,0),RFG)
def area(loc,to,w,h,col):
    o=light('AREA','a',loc,col,ROOT,shape='RECTANGLE',size=w,size_y=h);o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
STICK=area((40.2,-53.95,E(cabinets.IT+2.99)),(40.2,-53.95,E(160)),.05,8.2,(1,.80,.60))
f=E(F);FIRE=area((21.5,-53.8,f+1.75),(30,-53.8,f+1.0),5,.6,(1,.38,.1));PEND=light('POINT','pend',(25.4,-35.2,f+7.2),WARM,ROOT,shadow_soft_size=1.0)
TREEL=light('POINT','treel',(20.2,-36.2,f+5),(1,.6,.28),ROOT,shadow_soft_size=1.2);TABL=light('POINT','tabl',(25.1,-35.1,f+4.0),(1,.55,.24),ROOT,shadow_soft_size=.5)
PEND.visible_glossy=TREEL.visible_glossy=TABL.visible_glossy=False
PORCH=light('POINT','porch',(45.8,-19,E(173.6)),WARM,ROOT,shadow_soft_size=.3);SWASH=area((27.4,-28.6,E(182.6)),(27.4,-25.0,E(172)),17,.5,(1,.93,.86));SWASH.visible_glossy=False;ROOFL=light('POINT','rfl',(33.2,-36.6,E(189.6)),(1,.45,.16),ROOT,shadow_soft_size=.8)     # washes the plaster behind the stair, neutral so it reads grey
ALC=[area(((ax0+ax1)/2,-(as1-.14),E(z)-.05),((ax0+ax1)/2,-(as0+.25),E(z)-1.2),ax1-ax0-.1,.05,(1,.70,.42)) for z in props.ALC_HEADS]
hx,hs,hz=props.HOOD;UNDER=area((hx,-hs,hz+F-TABLE-.03),(hx,-hs,0),2.6,1.1,(1,.86,.70))
b=B(M);BASE=[]                    # basement lights, seen down the stair
for q in D['lamps']:
    if q[4]==0 and 14<q[0]<27 and 21<q[1]<34:b.lathe(q[0],q[1],E(q[2])-.03,[(.0001,0),(.15,0),(.17,.02)],'spot',14);BASE.append((light('SPOT','base',(q[0],-q[1],E(q[2])-.08),WARM,ROOT,shadow_soft_size=.16,spot_size=2.4,spot_blend=.8),520))
b.obj('disc0',(0,0,0),ROOT);BASE+=[(light('POINT','well',(27.5,-27.2,E(163.0)),WARM,ROOT,shadow_soft_size=.4),150),(light('POINT','well',(20.6,-27.2,E(161.5)),WARM,ROOT,shadow_soft_size=.4),130)]
for o,_ in BASE[-2:]:o.visible_glossy=False
HALL=light('POINT','hall',(43.4,-29.5,E(171.5)),(1,.66,.38),ROOT,shadow_soft_size=.6)
APPL=[(light('POINT','appl',(x,-s,E(z)),(1,.88,.72),ROOT,shadow_soft_size=r_),e_*(2.4 if x<40 else 1)) for x,s,z,r_,e_ in((37.2,42.95,171.6,.06,16),(37.2,42.95,169.9,.06,16),(37.2,42.95,167.6,.06,16),(37.2,42.95,166.0,.06,12),(46.95,45.87,167.9,.05,7),(46.95,45.87,169.75,.05,6),(46.9,43.63,167.95,.05,3.5))]
APPL+=[(area((40.2,-49.2,E(174.3)),(44.5,-43.4,E(168.6)),4,2.2,(1,.90,.80)),170)];APPL[-1][0].visible_glossy=False
HALL.visible_glossy=False       # keep the bulb out of the mirror
OUTL=[(area((x,-s,E(z)),(x+.5*a,-(s+.5*b_),E(z)-.5),(L if b_ else .06),(.06 if b_ else L),(1,.60,.27)),16*L) for x,s,z,(a,b_),L in STRIPS]
for x,sy,z,to,e in((52,-37,E(162.4),0,260),(52,-47,E(162.4),0,260),(52,-57,E(162.4),0,260)):OUTL.append((light('SPOT','ext',(x,sy,z),WARM,ROOT,shadow_soft_size=.15,spot_size=2.4,spot_blend=.7),e))
for x,sy,z,e in((60.5,-29,E(160.6),420),(48.5,-10,E(164.2),160),(44.6,-5.6,E(163.9),420),(34.2,-(-8.4),E(161.6),260),(-6,-10,E(162.6),380),(0,-55,E(161.8),380)):o=light('SPOT','up',(x,sy,z),WARM,ROOT,shadow_soft_size=.15,spot_size=1.6,spot_blend=.8);o.rotation_euler=(math.pi-.25,0,0);OUTL.append((o,e))
# ---- the desk
paper=bpy.data.materials.new('paper');paper.use_nodes=True;t=NT(paper.node_tree);im=t('ShaderNodeTexImage');im.image=bpy.data.images.load(f'{EXP}/paper.jpg');pb=t.n['Principled BSDF'];nz=t('ShaderNodeTexNoise',{'Scale':3.,'Detail':6.});t.l.new(t('ShaderNodeBump',{'Strength':.12,'Distance':.05,'Height':nz.outputs[0]}).outputs[0],pb.inputs['Normal']);t.l.new(im.outputs[0],pb.inputs['Base Color']);pb.inputs['Roughness'].default_value=.85
def plain(n,c,r_=.5,m=0,e=0):
    q=bpy.data.materials.new(n);q.use_nodes=True;p=q.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=lin(c);p.inputs['Roughness'].default_value=r_;p.inputs['Metallic'].default_value=m
    if e:p.inputs['Emission Color'].default_value=lin(c);p.inputs['Emission Strength'].default_value=e
    return q
def raw(n,V_,F_,mat,uv=None,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(V_,[],F_);me.materials.append(mat)
    if uv:me.uv_layers.new().data.foreach_set('uv',[c for q in uv for c in q])
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);return o
def cube(n,x0,x1,y0,y1,z0,z1,m):return raw(n,[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
PAPER=raw('paper',[(-26,-75.5,0),(74,-75.5,0),(74,10.5,0),(-26,10.5,0)],[(0,1,2,3)],paper,[(0,0),(1,0),(1,1),(0,1)])
cols=[]
ISL=(40.6,50.4,cabinets.IT);K48=40.                       # the sheet lies on the kitchen island, the model at 1:40
PC=Vector((29,-31,-.08));ENVM=Matrix.Translation(PC)@Matrix.Scale(K48,4)@Matrix.Translation(-Vector((ISL[0],-ISL[1],E(ISL[2]))))
bpy.context.view_layer.update();ENVC=bpy.data.collections.new('ENV');sc.collection.children.link(ENVC)
for o in list(ROOT.children_recursive):
    if o.type!='MESH':continue
    c=o.matrix_world@(sum((Vector(q) for q in o.bound_box),Vector())/8);n=o.name
    if n not in stat and n!='terrain' and not n.startswith('disc') and (-c.y<21 or (c.z>E(174.5) and -c.y>47 and c.x>18)) or n.startswith(('strings','eave','snow','gdn','roofd')):continue
    q=o.copy();q.parent=None;q.matrix_world=ENVM@o.matrix_world;ENVC.objects.link(q)
    for k,sl in enumerate(q.material_slots):
        r_=M.rev.get(sl.material.name)
        if r_:sl.link='OBJECT';sl.material=M.get(*r_,env=True)
NOENV=bpy.data.collections.new('NOENV');NOENV.children.link(ENVC);NOENV.collection_children[0].light_linking.link_state='EXCLUDE'
ONLY=bpy.data.collections.new('ONLY');ONLY.children.link(ENVC)
def envl(kind,p,col,e_,to=None,**k):      # lights of the full-size room, position in house feet
    o=light(kind,'env',ENVM@Vector((p[0],-p[1],E(p[2]))),col,None,**k);o.light_linking.receiver_collection=ONLY;o.visible_camera=False
    if to:o.rotation_euler=(ENVM@Vector((to[0],-to[1],E(to[2])))-o.location).to_track_quat('-Z','Y').to_euler()
    return o,e_*K48**2
ELAMP=[envl('SPOT',(q[0],q[1],q[2]-.08),WARM,700,shadow_soft_size=.16*48,spot_size=2.2,spot_blend=.8) for q in D['lamps'] if q[4]==1 and q[1]>28 and q[0]>14]
EDAY=[envl('AREA',(30,51,174.4),(1,.93,.84),1500,(30,51,160),size=14*48),envl('AREA',(47.8,57,171.5),(.86,.93,1),900,(40,57,169),shape='RECTANGLE',size=16*48,size_y=4.5*48),envl('AREA',(42,65.6,171.5),(.86,.93,1),700,(40,57,169),shape='RECTANGLE',size=11*48,size_y=4.5*48)]
EFIRE=envl('AREA',(21.7,53.8,166.5),(1,.38,.1),900,(30,53.8,165.7),shape='RECTANGLE',size=5*48,size_y=.6*48);ETREE=envl('POINT',(20.2,36.2,170),(1,.6,.28),500,shadow_soft_size=58)
# the same sheet, life-size, for the last shot; and snow-covered ground once we are inside
LITTLE=raw('little',[tuple(ENVM.inverted()@Vector((x,y,.05))) for x,y in((-26,-75.5),(74,-75.5),(74,10.5),(-26,10.5))],[(0,1,2,3)],paper,[(0,0),(1,0),(1,1),(0,1)])
GROUND=raw('ground',[(-900,-900,-1.2),(900,-900,-1.2),(900,900,-1.2),(-900,900,-1.2)],[(0,1,2,3)],plain('gr','#c9d2e2',.9))
pen=raw('pencil',[(0,1.4*math.cos(a*math.pi/3),1.4+1.4*math.sin(a*math.pi/3)) for a in range(6)]+[(62,1.4*math.cos(a*math.pi/3),1.4+1.4*math.sin(a*math.pi/3)) for a in range(6)]+[(69,0,1.4)],[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)]+[(6+i,6+(i+1)%6,12) for i in range(6)],plain('pen','#b3541f',.35));pen.location=(34,26,-.08);pen.scale=(.36,)*3;pen.rotation_euler=(0,0,.35)
# ---- stud frame, joists and steel; replaced by the finished house as the colour passes
FIN+=[o for g in(SLG,RFG) for o in g.children if o.type=='MESH'];FIN=[o for o in FIN if o.name.split('.')[0]!='eave']
FR_=frame.build(M,(ROOT,L2G,RFG),E,[p for p in WALLS if p['g'] in('L1','CORE')],[p for p in WALLS if p['g'] in('L2','CORE')],[p for p in WALLS if p['g']=='ROOF'],[p['p'] for p in D['parts'] if p['g']=='L2' and p['k']=='slab'],[p['p'] for p in D['parts'] if p['g']=='ROOF' and p['k']=='roof' and p['z'][0]<186],random.Random(11),wave,[p['p'] for p in D['parts'] if p['g']=='ROOF' and p['m']=='roof_plank'])
FR_=[q for q in FR_ if len(q[0].data.vertices)];FRZ={q[0].name:q[0].location.z for q in FR_};CLIP=[0]
def clip_mode(on):          # crisp edge between frame and finished house only while the colour travels
    if CLIP[0]==on:return
    CLIP[0]=on
    for L,c in((FIN,1),([q[0] for q in FR_],2)):
        for me in {o.data.name:o.data for o in L}.values():
            for k,m_ in enumerate(me.materials):r_=RV[m_.name];me.materials[k]=M.get(*r_,clip=c if on else 0)
class RV_:
    def __getitem__(s,n):return M.rev[n]
RV=RV_()
# ---- room light
SUN=light('SUN','sun',(0,0,300),(1,.86,.70),angle=.22);SUN.rotation_euler=(Vector((0,0,0))-Vector((-1.0,.75,1.25))).to_track_quat('-Z','Y').to_euler()
KEY=light('AREA','key',(330,420,230),(1,.55,.26),size=160);KEY.rotation_euler=(Vector((60,20,0))-KEY.location).to_track_quat('-Z','Y').to_euler();KEY.visible_camera=False
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'].inputs
lp=w.node_tree.nodes.new('ShaderNodeLightPath');bg2=w.node_tree.nodes.new('ShaderNodeBackground');mxw=w.node_tree.nodes.new('ShaderNodeMixShader');wl=w.node_tree.links
wl.new(lp.outputs['Is Camera Ray'],mxw.inputs[0]);wl.new(w.node_tree.nodes['Background'].outputs[0],mxw.inputs[1]);wl.new(bg2.outputs[0],mxw.inputs[2]);wl.new(mxw.outputs[0],w.node_tree.nodes['World Output'].inputs[0])
FILL=light('AREA','fill',(20,-20,200),(1,.88,.76),size=260)
for o in(SUN,KEY,FILL):o.light_linking.receiver_collection=NOENV;o.light_linking.blocker_collection=NOENV
FILL.visible_camera=False
# ---- snow
NF=5200;sr=np.random.RandomState(7);f0=sr.rand(NF,3)*[230,230,120]+[-75,-150,0];sz=.10+.13*sr.rand(NF)**2;ph=sr.rand(NF)*6.28;g_=(1+5**.5)/2;OC=np.array([(-1,g_,0),(1,g_,0),(-1,-g_,0),(1,-g_,0),(0,-1,g_),(0,1,g_),(0,-1,-g_),(0,1,-g_),(g_,0,-1),(g_,0,1),(-g_,0,-1),(-g_,0,1)])/math.hypot(1,g_);IC=((0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1))          # round flakes
SM=plain('flake','#e9eef8',.8,0,.45);SM.cycles.emission_sampling='NONE';SNOW=raw('snow',np.zeros((NF*12,3)).tolist(),[(12*i+a,12*i+b_,12*i+c_) for i in range(NF) for a,b_,c_ in IC],SM)
def snow(t):
    a=ss(t,20.6,22.4);SNOW.hide_render=a<=0
    if a<=0:return
    p=f0.copy();p[:,2]=(p[:,2]-5.2*(t-20))%120;p[:,0]+=1.6*np.sin(ph+t*.9);p[:,1]+=1.2*np.cos(ph*1.7+t*.8);k=sz*a
    ins=(p[:,0]>-.5)&(p[:,0]<50.6)&(p[:,1]<1)&(p[:,1]>-67.5)&(p[:,2]<33);k=np.where(ins,0,k)
    c=CO.location;d=np.sqrt(((p-np.array(c))**2).sum(1));r0=30-24*ss(t,23.5,27.2);k=k*np.clip((d-r0)/(r0*.4),0,1)   # none right at the lens: a blurred flake would veil the frame
    k=np.minimum(k,d*.0045)          # a flake just outside the kitchen glass stays a speck
    SNOW.data.vertices.foreach_set('co',(p[:,None]+OC[None]*k[:,None,None]).reshape(-1));SNOW.data.update()
# ---- camera: t, eye(x,s,z), target(x,s,z), lens, fstop-like blur radius (ft), focus shift
KEYS=[(0,(30.5,34.7,140),(30.5,33.7,0),35,.4),(.95,(30.5,34.7,140),(30.5,33.7,0),35,.4),(3.0,(44,108,96),(31,36,0),35,.8),(4.6,(55.7,112.1,90),(31, 36, 4),35,1.0),(7.6,(83.8,104.7,84),(32, 36, 5),35,1.0),(10.6,(110.2,85.1,78),(33, 35, 8),35,0.9),(13.4,(125.2,57.0,73),(33, 34, 11),35,0.8),(16.6,(127.6,24.7,67),(33, 33, 12),35,0.8),(19.6,(120.5,0.5,59),(34, 32, 13),35,0.7),(22.2,(109.2,-10.7,46),(34, 31, 14),35,0.6),(24.2,(96.7,-15.1,31),(36, 29, 15),33,0.4),
 (25.8,(81,-10,19.5),(39.5,26,16),29,.22),(27.2,(60.5,-2.5,15.9),(44.5,22,15.0),27,.10),(28.5,(47.2,9.5,15.2),(45.5,25,14.8),25,.05),(29.35,(46.2,19.8,15.0),(41.7,30,14.6),23,.03),(29.95,(44.9,24.6,15.1),(32,31.8,15.2),21,.025),(31.0,(40.8,29.6,15.4),(25,35.4,17.6),21,.025),(32.8,(34.0,32.6,15.9),(22.0,36.2,17.6),21,.03),(34.4,(33.6,37.6,15.6),(23.5,47.5,13.6),21,.02),(36.0,(34.0,43.0,15.6),(31.5,55,13.0),21,.02),(37.8,(34.9,46.8,15.5),(41.6,56.4,13.4),21,.02),
 (39.6,(35.6,50.6,15.6),(45.0,53.2,13.9),21,.02),(41.4,(36.0,53.4,15.7),(45.0,45.6,14.5),22,.02),(43.4,(36.9,54.0,15.6),(42.0,44.1,14.2),22.5,.02)]
KT=[k[0] for k in KEYS]
def cr(t,vals):
    i=max(0,min(len(KT)-2,sum(1 for q in KT if q<=t)-1));h=KT[i+1]-KT[i];u=clamp((t-KT[i])/h);v=[np.array(q,float) for q in vals]
    def m(j):
        if j in(0,1,len(v)-1):return v[j]*0
        a,b_=KT[j]-KT[j-1],KT[j+1]-KT[j];return ((v[j]-v[j-1])/a*b_+(v[j+1]-v[j])/b_*a)/(a+b_)
    return v[i]*(2*u**3-3*u*u+1)+m(i)*h*(u**3-2*u*u+u)+v[i+1]*(3*u*u-2*u**3)+m(i+1)*h*(u**3-u*u)
cam=bpy.data.cameras.new('cam');CO=bpy.data.objects.new('cam',cam);bpy.context.collection.objects.link(CO);sc.camera=CO;cam.dof.use_dof=True;cam.clip_start=.05;cam.clip_end=30000;cam.sensor_width=1080
END=47.8
SWAP=29.42                      # inside the hall, facing the wall: the giant room gives way to open air
WARP=[(0,0),(2.95,2.95),(4.4,4.15),(10.3,8.5),(12,10)]     # film time -> time the main level was choreographed in
def setup(t):
    u=float(np.interp(t,*zip(*WARP)));H=H0*(1-ss(t,2.95,4.3));ROOT.location.z=H
    wp=WIPE[0]-.05<t<WIPE[1]+.05;clip_mode(int(wp));sc.cycles.transparent_max_bounces=64 if wp else 12
    for o in FIN:o.hide_render=t<=WIPE[0]-.05
    for o,k,a,d in FR_:
        v=back(t,a,d,0) if k=='z' else ss(t,a,a+d);gone=t>=WIPE[1]+.05 or (v<.002);o.hide_render=gone
        if not gone:
            if k=='z':o.scale=(1,1,v)
            else:o.location.z=FRZ[o.name]+70*(1-v)**1.6
    for o,k,a,d,w_ in [(*q,u) for q in ANI]:
        v=back(w_,a,d,.0 if k=='z' and a<3.5 else 1.1);h=v<.002
        for c in (o,*o.children_recursive):c.hide_render=h
        if not h:o.scale=(1,1,v) if k=='z' else (v,v,v)
    for o,z_,a in DRP:          # set down from above: falls, one small bounce
        u_=(t-a)/.62
        for c in(o,*o.children_recursive):c.hide_render=u_<=0
        if u_>0:o.location.z=z_+(34*(1-(u_/.66)**2) if u_<.66 else .5*max(0,1-((u_-.83)/.17)**2) if u_<1 else 0);k_=min(1,.15+u_*4);o.scale=(k_,)*3
    for o,k,a in PLT:
        v=back(t,a,.75,1.1)
        for c in(o,*o.children_recursive):c.hide_render=v<.002
        if v>=.002:o.scale=(k*v,)*3
    val['front'].default_value=float(np.interp(clamp((t-15.2)/3.2),(0,.14,.92,1),(112,54,0,-78)))      # most of the sweep is spent on the house itself
    n=ss(t,19.0,20.5);val['night'].default_value=ss(t,20.3,22.4);val['snow'].default_value=ss(t,20.8,24.8)
    SUN.data.energy=3.3*(1-n)+.02;SUN.data.color=tuple(np.array((1,.86,.70))*(1-n)+np.array((.45,.6,1))*n);pk=ss(t,15.0,17.4)*(1-n);KEY.data.energy=1.5e5*(1-n)+3.0e5*n+7.5e5*pk;KEY.data.color=tuple(np.array((1,.55,.26))*(1-pk)+np.array((1,.80,.60))*pk)
    c=np.array((.92,.80,.68))*.42*(1-n)+np.array((.032,.052,.108))*n;bg[0].default_value=(*c,1);bg[1].default_value=1
    inn=t>=SWAP;ENVC.hide_render=inn;PAPER.hide_render=pen.hide_render=inn;LITTLE.hide_render=GROUND.hide_render=not inn
    sky=np.array((.80,.90,1.))*1.5*(1-n)+np.array((.032,.052,.108))*n;bg2.inputs[0].default_value=(*sky,1);FILL.data.energy=2.2e5*(1-n)+1.6e5*n;FILL.data.color=tuple(np.array((1,.88,.76))*(1-n)+np.array((.42,.58,1))*n);FILL.hide_render=inn
    valE['front'].default_value=-1e8;valE['night'].default_value=.3+.45*n;valE['snow'].default_value=n
    for o,e_ in ELAMP:o.data.energy=e_*(.55*(1-n)+.11*n);o.hide_render=inn
    for o,e_ in EDAY:o.data.energy=e_*(1-n)**1.5;o.hide_render=inn or n>.98
    for (o,e_),a_,b_ in((EFIRE,.6,.42),(ETREE,.4,.5)):o.data.energy=e_*(a_*(1-n)+b_*n);o.hide_render=inn
    for o,lv,a,k in LAMP:v=ss(t,a,a+.25);o.data.energy=LE*k*v*(1 if lv==1 else .8);o.hide_render=v<=0
    v=ss(t,20.8,22.4);FIRE.data.energy=260*v*(1+.08*math.sin(t*17)+.06*math.sin(t*29));PEND.data.energy=420*v;STICK.data.energy=70*v
    for o in ALC:o.data.energy=3.2*v
    ROOFL.data.energy=90*ss(t,20.6,21.4);ROOFL.hide_render=t<20.6 or t>30.7;ig=ss(t,30.1,32.3) if t>=SWAP else 1;val['ign'].default_value=E(F)-.5+20.5*ig if t>=SWAP else 1e6;TREEL.data.energy=(210 if t>=SWAP else 170)*v*ig;val['edge'].default_value=11*ss(t,15.2,15.7)*(1-ss(t,17.8,18.4));TABL.data.energy=90*v;HALL.data.energy=170*v;[setattr(o.data,'energy',e_*v) for o,e_ in APPL];PORCH.data.energy=420*ss(t,20.2,20.9);UNDER.data.energy=34*v;SWASH.data.energy=420*v
    for o,e_ in BASE:o.data.energy=e_*ss(t,20.9,21.5);o.hide_render=t<20.9 or t>36.5
    for o,e_ in OUTL:o.data.energy=e_*ss(t,20.3,21.1);o.hide_render=t<20.3 or t>30.7
    for o in EAVE:o.hide_render=t<20.4
    for x in LAMP:
        if x[1]==2 and t<x[2]:x[0].hide_render=True
    if t>30.3:
        for o,lv,a_,k_ in LAMP:
            x,y=o.location.x,-o.location.y
            if lv==2 or y<24.5 or (x<18 and y<29) or (x>38.5 and y<43.3) or (x<13.7):o.hide_render=True
        PORCH.hide_render=True
    else:PORCH.hide_render=t<20.2
    DO.rotation_euler=(0,0,math.radians(92)*ss(t,27.7,29.1))
    e,g=cr(t,[k[1] for k in KEYS]),cr(t,[k[2] for k in KEYS]);L=float(cr(t,[[k[3]] for k in KEYS])[0]);R_=max(.012,float(cr(t,[[k[4]] for k in KEYS])[0]))
    e=Vector((e[0],-e[1],e[2]));g=Vector((g[0],-g[1],g[2]));CO.location=e;CO.rotation_euler=(g-e).to_track_quat('-Z','Y').to_euler()
    bpy.context.view_layer.update();snow(t);
    if t>43.4:                      # last move: rise over the island while turning until the plan is upright, as in the first frame
        u=clamp((t-43.4)/4.4);u=u**3*(u*(6*u-15)+10);v_=g-e;T0=e+v_*.36;hd=math.atan2(v_.y,v_.x);e0=math.asin(-v_.z/v_.length);T1=Vector((40.6375,-50.4675,cabinets.IT-TABLE))
        T_=T0.lerp(T1,u);d_=v_.length*.36*(1-u)+2.69*u;el=e0*(1-u)+math.radians(89.6)*u;d_=min(d_,(cabinets.IT-TABLE+2.69-T_.z)/max(.05,math.sin(el))) if u>.02 else d_;      # stays below the lamp on the way
        h_=hd*(1-u)+math.pi/2*u;e=T_-Vector((math.cos(el)*math.cos(h_),math.cos(el)*math.sin(h_),-math.sin(el)))*d_;g=T_
        CO.location=e;CO.rotation_euler=(math.pi/2-el,0,h_-math.pi/2);L=L*(1-u)+26.9*u;R_=.015       # ends just under the lamp over the island
    if os.environ.get('CAM'):         # close-up check: CAM=ex,es,ez,gx,gs,gz,lens with heights in feet above the main floor
        q=[float(v) for v in os.environ['CAM'].split(',')];e,g=Vector((q[0],-q[1],q[2]+F-TABLE)),Vector((q[3],-q[4],q[5]+F-TABLE));CO.location=e;CO.rotation_euler=(g-e).to_track_quat('-Z','Y').to_euler();L=q[6]
    gl=2.6<t<45.5                   # no lamp glare on the stone while the plan is read from above
    for o in LIGHTS:o.visible_glossy=gl and o.name.split('.')[0] not in NOGL
    cam.lens=L*30;cam.dof.focus_distance=(g-e).length*(1-.2*ss(t,25,27));cam.dof.aperture_fstop=max(.05,L*30/1000/2/R_)
    sc.view_settings.exposure=.4*(1-n)+.35*pk+n*(1.3-1.1*ss(t,26.8,30.2))
LIGHTS=[o for o in bpy.data.objects if o.type=='LIGHT'];NOGL={o.name.split('.')[0] for o in LIGHTS if not o.visible_glossy};LE=700;valE={k:M.grpE.nodes[k].outputs[0] for k in('front','snow','night')};val={k:M.grp.nodes[k].outputs[0] for k in('front','snow','night','ign','edge')}
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.04;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_input_passes='RGB_ALBEDO_NORMAL';cy.max_bounces=5;cy.diffuse_bounces=3;cy.glossy_bounces=3;cy.transparent_max_bounces=12;cy.sample_clamp_indirect=4;cy.sample_clamp_direct=30;cy.caustics_reflective=cy.caustics_refractive=False;cy.use_light_tree=True
sc.render.use_persistent_data=True;sc.render.resolution_x=WD;sc.render.resolution_y=WD*9//16;sc.render.image_settings.file_format='PNG';sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
if os.environ.get('THREADS'):sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ['THREADS'])
print('built',len(bpy.data.objects),'objects',flush=True)
if __name__=='__main__':
    if ',' in FR or '-' not in FR:fr=[int(x) for x in FR.split(',')]
    else:a,b_=FR.split('/')[0].split('-');fr=range(int(a),int(b_)+1,int((FR.split('/')+['1'])[1]))
    os.makedirs(OUT,exist_ok=True)
    for f_ in fr:
        p=f'{OUT}/{f_:04d}.png'
        if os.path.exists(p) or os.path.exists(p+'.lock'):continue
        open(p+'.lock','w').close();T=time.time();setup(PACE(f_/FPS));sc.render.filepath=p;bpy.ops.render.render(write_still=True);os.remove(p+'.lock');print('frame',f_,round(time.time()-T,1),flush=True)
