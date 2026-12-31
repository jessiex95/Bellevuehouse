# Draws the sheet of paper the house grows out of: architect line work (cropped, no title block) + own labels.
# usage: python paper.py <plan.pdf with electrical/notes/titleblock layers> <fontdir> <out.jpg> <model.json>
import sys,json,numpy as np,pymupdf
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
pdf,fonts,out,model=sys.argv[1:5]
X0,X1,S0,S1=-58,116,-42,104; K=36            # paper extent in model feet, px per foot
OX,OS=39.45,15.6                              # sheet feet -> model feet
W,H=(X1-X0)*K,(S1-S0)*K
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
poche=nd.binary_closing(ok[lab],iterations=2);poche=nd.binary_dilation(poche,iterations=3)
sheet=np.full((H,W),255,np.uint8);oy,ox=int((-9-S0)*K),int((-14-X0)*K);h,w=line.shape
body=255-((255-nd.grey_erosion(line,size=(3,3)).astype(float))*.92);body[poche]=34
sheet[oy:oy+h,ox:ox+w]=body
ink=np.array([44,42,40]);pap=np.array([238,232,222]);a=(sheet/255.)[...,None]
im=Image.fromarray((ink*(1-a)+pap*a).astype(np.uint8));d=ImageDraw.Draw(im)
P=lambda x,s:((x-X0)*K,(s-S0)*K);F=lambda i,s:ImageFont.truetype(f'{fonts}/f{i}.ttf',int(s*K))
D=json.load(open(model))['DATA'];g=(150,144,136)
for i in list(range(910,923))+list(range(923,929)):            # sofa and tables, as in the model
    d.polygon([P(*q) for q in D['parts'][i]['p']],outline=g,width=3)
for x,s,t in((12.7,11,'OFFICE'),(27,8,'BED 4'),(38.2,9.2,'BATH 4'),(27.6,19,'WC'),(35.7,18.9,'MUD'),(42,28,'ENTRY'),(25.2,39.6,'DINING'),(27.3,46.2,'LIVING'),(44.6,62,'KITCHEN'),(43.6,38.4,'PANTRY'),(6.2,35,'PATIO')):
    f=F(2,1.3);b=d.textbbox(P(x,s),t,font=f,anchor='mm');d.rectangle([b[0]-8,b[1]-6,b[2]+8,b[3]+6],fill=tuple(pap));d.text(P(x,s),t,font=f,fill=tuple(ink),anchor='mm')
gx=[v/12.5-OX for v in(490,530,582,659,717,756,936,1011,1043,1074,1113)];tx=["3'-2\"","4'-2 1/2\"","6'-1 1/2\"","4'-8\"","3'-1 1/2\"","14'-4 1/2\"","5'-11 1/2\"","2'-7\"","2'-6\"","3'-1 1/2\""]
gs=[v/12.5-OS for v in(191,232,269,433,467,554,707,782,942,1004,1030)];ts=["3'-2 1/2\"","3'-0 1/2\"","13'-1 1/2\"","2'-8 1/2\"","6'-11\"","12'-3 1/2\"","5'-11 1/2\"","12'-9\"","5'-0\"","2'-0\""]
f=F(3,.82)
def tick(x,s):a,b=P(x,s);d.line([a-9,b+9,a+9,b-9],fill=tuple(ink),width=5)
s=71.6;d.line([P(gx[0],s),P(gx[-1],s)],fill=tuple(ink),width=3)
for i,x in enumerate(gx):
    tick(x,s)
    if i<10:d.text(P((x+gx[i+1])/2,s-.62),tx[i],font=f,fill=tuple(ink),anchor='mm')
x=-7.5;d.line([P(x,gs[0]),P(x,gs[-1])],fill=tuple(ink),width=3)
for i,s in enumerate(gs):
    tick(x,s)
    if i<10:
        t=Image.new('L',(200,40));ImageDraw.Draw(t).text((100,20),ts[i],font=f,fill=255,anchor='mm');t=t.rotate(90,expand=True);a,b=P(x-.62,(s+gs[i+1])/2);im.paste(tuple(ink),(int(a-20),int(b-100)),t)
a,b=P(74,60);c,e=P(96,71);d.rectangle([a,b,c,e],outline=tuple(ink),width=5)
d.text(P(75.3,62.8),'FOREVER HOME',font=F(2,2.35),fill=tuple(ink),anchor='lm')
d.text(P(75.4,66.3),'MAIN LEVEL   1/4" = 1\'-0"',font=F(3,1.0),fill=tuple(ink),anchor='lm');d.text(P(75.4,68.3),'24 DEC 2026',font=F(3,1.0),fill=tuple(ink),anchor='lm')
red=(203,38,30);d.text(P(68,-1.5),'build this',font=F(1,5.4),fill=red,anchor='lm');d.text(P(70,3.4),'by Xmas!',font=F(1,5.4),fill=red,anchor='lm')
pts=[P(67+(-1-0)*t*13.2,2.2+5.2*t+3*np.sin(t*3.14)*-.5) for t in np.linspace(0,1,30)];d.line(pts,fill=red,width=11,joint='curve')
q=pts[-1];d.line([(q[0]+62,q[1]-52),q,(q[0]+66,q[1]+22)],fill=red,width=11,joint='curve')
im.save(out,quality=93);print(im.size)
