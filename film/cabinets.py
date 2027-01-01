# Kitchen and pantry cabinets by the cabinet maker's elevations. Measurements in cm as dimensioned there; model in feet.
cm=1/30.48;F=164.73
CT=F+89.2*cm                       # perimeter counter
IT=F+88.6*cm                       # island top
ISLAND=(38.81,42.63,48.08,60.235)
S=lambda v:47.18+v*cm              # sink wall: 0 at the south end of the tall cabinets, growing south
X=lambda u:48.7-u*cm               # south window wall: 0 at the east wall, growing west
FX0=35.94;W=lambda u:FX0+u*cm      # fridge wall: 0 at the west end, growing east
TOP=303.3                          # fronts run up to the ceiling
BASE=(0,60,110,160,220,257.6,377.6,477.6,522.6);SOUTH=(63.5,123.5,223.5,323.5,383.5)
OVEN60=(-138.4,-78.4);OVEN76=(-78.4,-1.9)
def apply(D,niche,M):
    P=D['parts'];M.add('dk_bronze','#3a2d22',.45,.6,brush=1);M.add('channel_k','#3a2d22',.85);M.add('mirror_m','#c9ccce',.03,1)
    R=lambda x0,x1,s0,s1:[(x0,s0),(x1,s0),(x1,s1),(x0,s1)];Z=lambda a,b:[F+a*cm,F+b*cm]
    def new(m,x0,x1,s0,s1,a,b,k='furn'):P.append(dict(m=m,g='L1',k=k,r='kitchen',p=R(x0,x1,s0,s1),z=Z(a,b)))
    def put(i,x0,x1,s0,s1,a,b,m=None):P[i].update(p=R(x0,x1,s0,s1),z=Z(a,b));P[i]['m']=m or P[i]['m']
    D['lines']=[l for l in D['lines'] if not(l[7]=='L1' and str(l[6]).startswith('seam') and l[0]>35.9 and l[1]>33.9)]
    xf=46.65;sf=64.44;e=.0055;h=.0115;q=.1       # fronts, half joint, how proud (more than the random swell scene.put gives the fronts, or that buries them), channel depth
    sh=new                                       # joints: 3-4 mm, tone on tone
    vE=lambda s,a,b,m='seam_k',x=xf:new(m,x-h,x+.02,s-e,s+e,a,b);hE=lambda z,s0,s1,m='seam_k',x=xf:new(m,x-h,x+.02,s0,s1,z-.17,z+.17)
    vS=lambda x,a,b,m='seam_k',s=sf:new(m,x-e,x+e,s-h,s+.02,a,b);hS=lambda z,x0,x1,m='seam_k',s=sf:new(m,x0,x1,s-h,s+.02,z-.17,z+.17)
    # sink wall, base units: front 10-84.5, grip channel 84.5-88, top 88-89.2; two-pullout units have a second channel
    put(1010,xf,48.7,S(0),S(257.6),10,84.5);new('sahara',xf,48.7,S(477.6),66.4,10,84.5)
    new('sahara',xf,48.7,S(257.6),S(477.6),10,45.5);new('sahara',xf,48.7,S(257.6),S(477.6),49,84.5)
    new('dk_bronze',xf+q,48.7,S(257.6),S(477.6),45.5,49);new('dk_bronze',xf+q,48.7,S(0),66.4,84.5,88)
    put(1011,46.99,48.7,S(0),66.4,0,10,'sahara');put(1012,46.62,48.7,S(0),66.4,88,89.2);P[1013]['p']=R(48.62,48.7,S(0),66.4);P[1013]['z'][0]=CT
    for v in BASE[1:]:vE(S(v),10,84.5)
    hE(66.7,S(257.6),S(377.6))                   # fixed panel that carries the knobs
    # south wall
    put(1023,36.05,xf,sf,66.4,10,45.5);new('sahara',36.05,X(323.5),sf,66.4,45.5,84.5);new('sahara',X(123.5),xf,sf,66.4,45.5,84.5);new('sahara',X(323.5),X(123.5),sf,66.4,49,84.5)
    new('dk_bronze',X(323.5),X(123.5),sf+q,66.4,45.5,49);new('dk_bronze',36.05,xf+q,sf+q,66.4,84.5,88)
    put(1024,36.05,47,64.78,66.4,0,10,'sahara');put(1025,36.0,46.62,64.41,66.4,88,89.2);P[1026]['z'][0]=CT
    for u in SOUTH:vS(X(u),10,84.5)
    # tall units: 60 pantry, 75.8 pantry, 60 pantry, 60 ovens, 76.5 ovens; bronze grip channels between the first three
    put(1027,xf,48.7,S(-198.4),S(0),10,TOP);put(1028,46.99,48.7,S(-341.9),S(0),0,10,'sahara')
    new('sahara',xf,48.7,S(-277.1),S(-201.3),10,TOP);new('sahara',xf,48.7,S(-341.9),S(-280),10,TOP)
    for a,b in((-280,-277.1),(-201.3,-198.4)):          # upright grip channel: back and both cheeks matt dark, so it reads as one straight line
        new('channel_k',xf+.05,48.7,S(a),S(b),10,TOP)
        for v,w in((a+.35,a+.7),(b-.7,b-.35)):new('channel_k',xf-h,xf+.2,S(v),S(w),10,TOP)
    for v,a,b in((-340,10,TOP),(-138.4,10,49),(-138.4,161,TOP),(-78.4,10,49),(-78.4,161,TOP),(-1.9,10,TOP)):vE(S(v),a,b)
    for a,b in((-340,-280),(-277.1,-201.3),(-198.4,-138.4),(-138.4,-1.9)):hE(222,S(a),S(b))          # separate top boxes over all five units (sheet A4)
    hE(49,S(-138.4),S(-1.9));hE(161,S(-138.4),S(-1.9))
    niche(1027,'W',S(-138.4)+.02,S(-1.9)-.02,F+49*cm+.02,F+161*cm-.02,1.35)
    # fridge wall: wine 45.7, freezer 90, fridge 90, side panels 1.9
    put(1037,FX0,W(229.5),40.55,43.16,5,TOP);put(1038,FX0,W(229.5),40.55,43.1,0,5,'graphite');niche(1037,'S',W(6.7),W(42.8),F+34*cm,F+197.9*cm,2.05)
    for i in(711,712):P.append(dict(P[i],p=R(43.4,43.75,40.5,43.3)))
    # sink, hobs and hood are built in props
    for i in(1014,1015,1016,1054,1055,1056):P[i].update(p=R(47.5,47.52,58,58.02),z=[F+2.8,F+2.81])
    # pantry
    s1=40.5;pf=40.57;nf=35.99
    put(1047,38.68,48.7,34.1,nf,10,84.5);put(1048,38.68,48.7,34.1,nf-.02,88,89.2);put(1049,38.68,pf,34.1,s1,10,84.5);put(1050,38.68,pf+.03,34.1,s1,88,89.2)
    new('dk_bronze',38.68,48.7,34.1,nf-q,84.5,88);new('dk_bronze',38.68,pf-q,34.1,s1,84.5,88);new('sahara',38.68,pf-.3,34.1,s1,0,10);new('sahara',38.68,48.7,34.1,nf-.3,0,10)
    put(1051,38.68,39.67,34.1,s1,149,222);put(1052,38.68,42.49,34.1,35.3,149,222)
    for v in(15.3,75.3):new('seam_k',pf-.02,pf+h,s1-v*cm-e,s1-v*cm+e,10,84.5)
    for x in(42.11,45.06):new('seam_k',x-e,x+e,nf-.02,nf+h,10,84.5)
    new('seam_k',39.65,39.67+h,s1-79*cm-e,s1-79*cm+e,149,222);P[1053].update(p=R(38.9,40.3,38.1,39.83),z=[CT-.01,CT+.012])
