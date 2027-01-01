# Draws the sheet of paper the house grows out of: architect line work (cropped, no title block) + own labels.
# usage: python paper.py <plan.pdf with electrical/notes/titleblock layers> <fontdir> <out.jpg> <model.json>
import sys,json,numpy as np,pymupdf
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
pdf,fonts,out,model=sys.argv[1:5]
X0,X1,S0,S1=-26,74,-10.5,75.5; K=60            # paper extent in model feet, px per foot
OX,OS=39.45,15.6                              # sheet feet -> model feet
W,H=int((X1-X0)*K),int((S1-S0)*K)
def layer(keep):
    d=pymupdf.open(pdf);o=d.get_ocgs();on=[x for x,v in o.items() if keep(v['name'])]
    d.set_layer(-1,on=on,off=[x for x in o if x not in on]);d=pymupdf.open('pdf',d.tobytes());z=K/18
    clip=pymupdf.Rect((-14+OX)*18,(-9+OS)*18,(62+OX)*18,(75+OS)*18)
    pm=d[0].get_pixmap(matrix=pymupdf.Matrix(z,z),clip=clip,colorspace='gray');return np.frombuffer(pm.samples,np.uint8).reshape(pm.height,pm.stride)[:,:pm.width]
bad=('A-Electrical','A-Electrical Symbols','A-Electrical Notes','08  ELECTRICAL','A-Notes','Text','A-Interior Elevation Fill 1')
line=layer(lambda n:n not in bad and 'TITLEBLOCK' not in n)
walls=layer(lambda n:n in('A-Wall','A-Wall 1','A-Wall 3','A-Wall 4','A-Wall 5','A-Glazing','A-Door','Visible Edges(MW)','Visible Edges(MARVIN)'))
# wall cavities = small-thickness regions enclosed by wall lines
lab,n=nd.label(walls>150);dt=nd.distance_transform_edt(walls>150)
mx=nd.maximum(dt,lab,np.arange(n+1));ar=nd.sum(np.ones_like(lab),lab,np.arange(n+1))
ok=(mx<.36*K)&(mx>.1*K)&(ar>.12*K*K);ok[0]=False
poche=nd.binary_closing(ok[lab],iterations=3);poche=nd.binary_dilation(poche,iterations=3)
sheet=np.full((H,W),255,np.uint8);oy,ox=int((-9-S0)*K),int((-14-X0)*K);h,w=line.shape
body=255*(nd.grey_erosion(line,size=(7,7))/255.)**2.2;body[poche]=0   # thick, dark line work
sheet[oy:oy+h,ox:ox+w]=body
ink=np.array([10,10,12]);pap=np.array([252,249,243]);a=(sheet/255.)[...,None]
im=Image.fromarray((ink*(1-a)+pap*a).astype(np.uint8));d=ImageDraw.Draw(im)
P=lambda x,s:((x-X0)*K,(s-S0)*K);F=lambda i,s:ImageFont.truetype(f'{fonts}/ArchitectsDaughter-Regular.ttf',int(s*K))
rng=np.random.default_rng(3)
def field(cell,amp):      # smooth random field over the sheet
    a=Image.fromarray(rng.random((H//cell+3,W//cell+3)).astype('f4')).resize(((W//cell+3)*cell,(H//cell+3)*cell),Image.BICUBIC);return (np.asarray(a)[:H,:W]-.5)*2*amp
def hand(x,s,t,size,rot=0):          # lettering put down by hand: every letter sits a little differently
    f=F(0,size);w=int(f.getlength(t)*1.3+size*K);L=Image.new('L',(w,int(size*K*2.2)));u=size*K*.4
    for ch in t:
        g_=Image.new('L',(int(size*K*2.4),L.height));ImageDraw.Draw(g_).text((size*K*.7,size*K*1.5+rng.normal(0,.03)*size*K),ch,font=f,fill=255,anchor='ls',stroke_width=max(1,int(size*K*.022)),stroke_fill=255)
        g_=g_.rotate(rng.normal(0,2.2),center=(size*K,size*K));L.paste(255,(int(u-size*K*.7),0),g_);u+=f.getlength(ch)*rng.uniform(1.02,1.12)
    b_=L.getbbox();L=L.crop(b_).rotate(rot+rng.normal(0,.7),expand=True,resample=Image.BICUBIC);c_,e_=P(x,s);return L,(int(c_-L.width/2),int(e_-L.height/2))
D=json.load(open(model))['DATA'];g=(70,68,66)
sx0,sx1,sa,sb,sw=30.954,34.3,48.928,58.672,.784            # sofa as in the model: band with mitred corners, three seats
d.polygon([P(*q) for q in((sx0,sa),(sx1,sa),(sx1,sb),(sx0,sb))],outline=g,width=8)
d.line([P(*q) for q in((sx0,sa+sw),(sx1-sw,sa+sw),(sx1-sw,sb-sw),(sx0,sb-sw))],fill=g,width=6)
for a_,b_ in((sa,sa+sw),(sb,sb-sw)):d.line([P(sx1,a_),P(sx1-sw,b_)],fill=g,width=5)
for q in(52.44,55.16):d.line([P(sx0,q),P(sx1-sw,q)],fill=g,width=5)
LAB=[]
for x,s,t in((12.7,11,'OFFICE'),(27,8,'BED 4'),(38.2,9.2,'BATH 4'),(27.6,19,'WC'),(35.7,18.9,'MUD'),(42,28,'ENTRY'),(25.2,39.6,'DINING'),(27.3,46.2,'LIVING'),(44.6,62,'KITCHEN'),(43.6,38.4,'PANTRY'),(6.2,35,'PATIO')):
    LAB.append((hand(x,s,t,1.75),True))
gx=[v/12.5-OX for v in(490,530,582,659,717,756,936,1011,1043,1074,1113)];tx=["3'-2\"","4'-2 1/2\"","6'-1 1/2\"","4'-8\"","3'-1 1/2\"","14'-4 1/2\"","5'-11 1/2\"","2'-7\"","2'-6\"","3'-1 1/2\""]
gs=[v/12.5-OS for v in(191,232,269,433,467,554,707,782,942,1004,1030)];ts=["3'-2 1/2\"","3'-0 1/2\"","13'-1 1/2\"","2'-8 1/2\"","6'-11\"","12'-3 1/2\"","5'-11 1/2\"","12'-9\"","5'-0\"","2'-0\""]
def tick(x,s):a,b=P(x,s);d.line([a-15,b+15,a+15,b-15],fill=tuple(ink),width=8)
s=71.6;d.line([P(gx[0],s),P(gx[-1],s)],fill=tuple(ink),width=5)
for i,x in enumerate(gx):
    tick(x,s)
    if i<10:LAB.append((hand((x+gx[i+1])/2,s-.75,tx[i],.95 if gx[i+1]-x>3.4 else .74),False))
x=-7.5;d.line([P(x,gs[0]),P(x,gs[-1])],fill=tuple(ink),width=5)
for i,s in enumerate(gs):
    tick(x,s)
    if i<10:
        LAB.append((hand(x-.8,(s+gs[i+1])/2,ts[i],.95 if gs[i+1]-s>4 else .74,90),False))
# soft pencil set-out under the ink: walls ruled past their corners
G=Image.new('L',(W,H),0);gd=ImageDraw.Draw(G)
def pencil(a,b,c,e,v,w):
    n=14;q=[(a+(c-a)*k/n+rng.normal(0,1.1),b+(e-b)*k/n+rng.normal(0,1.1)) for k in range(n+1)];gd.line(q,fill=v,width=w,joint='curve')
for p in D['parts']:
    if p['g']!='L1' or p['k']!='wall':continue
    q=p['p'];xs=[c[0] for c in q];ss=[c[1] for c in q];x0,x1,s0,s1=min(xs),max(xs),min(ss),max(ss)
    if max(x1-x0,s1-s0)<4:continue
    for off in(0,1):
        o1,o2=rng.uniform(1.0,2.8,2);j1,j2=rng.normal(0,.06,2)
        if x1-x0>s1-s0:y=(s0,s1)[off];pencil(*P(x0-o1,y+j1),*P(x1+o2,y+j2),125,4)
        else:y=(x0,x1)[off];pencil(*P(y+j1,s0-o1),*P(y+j2,s1+o2),125,4)
# loose diagonal pencil shading on the patio side and in the entry
def hatch(x0,x1,s0,s1,v=70,step=.55):
    k=-(s1-s0)
    while k<x1-x0:
        a,b,c,e=x0+k,s1,x0+k+(s1-s0),s0
        if a<x0:b-=x0-a;a=x0
        if c>x1:e+=c-x1;c=x1
        pencil(*P(a+rng.normal(0,.12),b+rng.normal(0,.12)),*P(c+rng.normal(0,.12),e+rng.normal(0,.12)),v,5);k+=step*rng.uniform(.8,1.25)
hatch(42.8,48.4,24.5,33.6);hatch(18.6,37,34.2,40.3,45,.8)
gray=np.asarray(im.convert('L')).astype('f4')/255
# uneven ink: thins and thickens, dry patches, wobbling edges
yy,xx=np.mgrid[0:H,0:W].astype('f4');dx=field(150,3.6)+field(46,1.5);dy=field(150,3.6)+field(46,1.5)
gray=nd.map_coordinates(gray,[yy+dy,xx+dx],order=1,mode='nearest');inkv=np.clip((gray-.02)/.9+field(70,.1)*(gray<.8),0,1)
fine=nd.gaussian_filter(rng.normal(0,1,(H,W)).astype('f4'),1.3);fine/=fine.std();streak=nd.gaussian_filter(rng.normal(0,1,(H,W)).astype('f4'),(14,1.6));streak=nd.rotate(streak,0);streak/=streak.std()
dark=1-inkv;dark*=np.clip(.95+.035*fine+.05*streak,0,1)
pc=np.asarray(G).astype('f4')/255*np.clip(.75+.45*fine,0,1);dark=np.maximum(dark,pc*.62)
A=Image.fromarray((np.clip(dark,0,1)*255).astype('u1'))
for (L,q),clear in LAB:
    if clear:halo=Image.new('L',(L.width+60,L.height+44),0);ImageDraw.Draw(halo).rounded_rectangle([12,10,L.width+48,L.height+34],24,fill=255);from PIL import ImageFilter;A.paste(0,(q[0]-30,q[1]-22),halo.filter(ImageFilter.GaussianBlur(7)))
    A.paste(245,q,L)
a=(np.asarray(A)/255.)[...,None];im=Image.fromarray((pap*(1-a)+ink*a).clip(0,255).astype('u1'))
im.save(out,quality=93);print(im.size)
