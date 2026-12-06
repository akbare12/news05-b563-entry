from PIL import Image, ImageDraw, ImageFont
import math, random
W=H=1024
img=Image.new('RGB',(W,H),(24,32,42)); d=ImageDraw.Draw(img,'RGBA')
random.seed(563)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def F(p,s): return ImageFont.truetype(p,s)
def txt(x,y,s,f,c=(20,24,28),anchor='la'): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(s,f,mw):
    words=s.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def block(x,y,s,f,mw,lh,c=(20,24,28),maxn=9):
    for ln in wrap(s,f,mw)[:maxn]: txt(x,y,ln,f,c); y+=lh
    return y
INK=(22,28,34); MUT=(92,98,104); RED=(178,34,40); TEAL=(16,52,64); GOLD=(196,148,44)
CREAM=(246,241,230); PAPER=(252,250,244)
# masthead (light cream shade variant, geometry differs from fleet)
d.rectangle([0,0,W,84],fill=(250,244,226))
d.rectangle([0,84,W,88],fill=TEAL)
txt(18,10,'THE DAILY SIGNAL',F(FS,34),TEAL)
txt(20,52,'WORLD NEWS  •  ONE PAGE  •  EVERY NUMBER SOURCED',F(FB,11),RED)
txt(1006,8,'Saturday',F(FS,30),TEAL,'ra')
txt(1006,44,'5 December 2026',F(FB,19),(150,105,20),'ra')
# ticker
d.rectangle([0,88,W,112],fill=RED)
txt(14,93,'BREAKING  Gambia votes with marbles  •  123 drones over Kyiv  •  Fort Hood execution set 1pm CST  •  Bitcoin below $50k',F(FB,13),(255,255,255))
# KPI strip
kpis=[('1.15M','Gambia voters'),('123','drones Kyiv'),('25','cruise missiles'),('26','Fujian deaths'),('5 + ~30','Reko Diq dead/hostage'),('1961','last US mil. execution'),('3rd','night over Riyadh')]
d.rectangle([0,112,W,158],fill=(30,44,54))
kw=W/7
for i,(v,l) in enumerate(kpis):
    x=i*kw
    if i: d.line([x,118,x,152],fill=(200,190,168),width=1)
    txt(x+kw/2,116,v,F(FB,19),(245,200,110),'ma'); txt(x+kw/2,140,l,F(FR,9.5),(200,212,218),'ma')
# ---- scene painter: motif in box (x,y,w,h) ----
def scene(x,y,w,h,kind,sky,ground):
    d.rectangle([x,y,x+w,y+h],fill=sky)
    d.rectangle([x,y+h*0.72,x+w,y+h],fill=ground)
    cx,cy=x+w/2,y+h*0.5; s=min(w,h)
    if kind=='ballot':
        d.rectangle([cx-s*.28,cy-s*.05,cx+s*.28,cy+s*.34],fill=(240,238,230),outline=INK,width=2)
        d.rectangle([cx-s*.28,cy-s*.05,cx+s*.28,cy+s*.06],fill=RED)
        for i,c in enumerate([(30,110,180),(220,160,30),(40,150,80)]):
            d.ellipse([cx-s*.2+i*s*.17,cy-s*.34,cx-s*.08+i*s*.17,cy-s*.22],fill=c,outline=(255,255,255))
        d.line([cx-s*.42,cy+s*.34,cx+s*.42,cy+s*.34],fill=INK,width=3)
    elif kind=='skyline':
        for i in range(7):
            bw=w/7; bh=h*(0.3+0.11*((i*37)%4))
            d.rectangle([x+i*bw+2,y+h*.72-bh,x+(i+1)*bw-2,y+h*.72],fill=(38,44,58))
            for wy in range(3):
                if (i+wy)%2: d.rectangle([x+i*bw+6,y+h*.72-bh+6+wy*11,x+i*bw+12,y+h*.72-bh+12+wy*11],fill=(250,210,110))
        for i in range(5):
            px=x+w*(0.12+0.19*i); py=y+h*(0.14+0.07*(i%2))
            d.line([px-8,py,px+8,py],fill=(240,240,240),width=2); d.line([px,py-6,px,py+6],fill=(240,240,240),width=2)
            d.ellipse([px-2,py-2,px+2,py+2],fill=RED)
        d.polygon([(x+w*.78,y+h*.1),(x+w*.86,y+h*.42),(x+w*.7,y+h*.42)],fill=(255,170,60,120))
    elif kind=='court':
        d.polygon([(cx-s*.42,cy-s*.22),(cx,cy-s*.42),(cx+s*.42,cy-s*.22)],fill=(235,230,218),outline=INK)
        for i in range(5):
            px=cx-s*.34+i*s*.17; d.rectangle([px,cy-s*.18,px+s*.07,cy+s*.3],fill=(245,242,232),outline=INK)
        d.rectangle([cx-s*.44,cy+s*.3,cx+s*.44,cy+s*.38],fill=(210,202,182),outline=INK)
        d.ellipse([cx-6,cy-s*.33,cx+6,cy-s*.21],fill=GOLD)
    elif kind=='missile':
        d.arc([x+8,y+6,x+w-8,y+h*1.15],200,340,fill=(255,255,255),width=3)
        px,py=x+w*.72,y+h*.2; d.polygon([(px,py),(px+16,py+4),(px+2,py+9)],fill=(240,240,240))
        for i in range(6): d.ellipse([x+w*.2+i*7,y+h*.62-i*5,x+w*.2+i*7+9,y+h*.62-i*5+9],fill=(255,190,90,160))
    elif kind=='jet':
        d.polygon([(cx-s*.42,cy+s*.1),(cx+s*.1,cy-s*.16),(cx+s*.44,cy-s*.02),(cx+s*.12,cy+s*.08),(cx+s*.2,cy+s*.3),(cx-s*.02,cy+s*.16),(cx-s*.3,cy+s*.3)],fill=(225,232,238),outline=INK)
        d.ellipse([cx+s*.08,cy-s*.12,cx+s*.26,cy-s*.02],fill=(70,140,190))
        d.arc([x+6,y+h*.55,x+w-6,y+h*1.25],180,360,fill=(120,200,230),width=3)
    elif kind=='tunnel':
        d.pieslice([cx-s*.42,cy-s*.4,cx+s*.42,cy+s*.44],180,360,fill=(60,58,60))
        d.rectangle([cx-s*.42,cy+s*.02,cx+s*.42,cy+s*.36],fill=(60,58,60))
        d.pieslice([cx-s*.3,cy-s*.28,cx+s*.3,cy+s*.36],180,360,fill=(25,22,22))
        d.rectangle([cx-s*.3,cy+s*.04,cx+s*.3,cy+s*.36],fill=(25,22,22))
        for i in range(5):
            fx=cx-s*.2+i*s*.1; d.polygon([(fx,cy+s*.3),(fx+s*.05,cy+s*.02-((i*13)%3)*4),(fx+s*.1,cy+s*.3)],fill=(240,120,40) if i%2 else (250,190,60))
    elif kind=='mine':
        d.polygon([(x+4,y+h*.72),(cx-s*.1,y+h*.18),(cx+s*.2,y+h*.72)],fill=(150,110,80))
        d.polygon([(cx,y+h*.72),(cx+s*.28,y+h*.3),(x+w-4,y+h*.72)],fill=(120,88,64))
        d.rectangle([cx-s*.07,cy+s*.08,cx+s*.07,cy+s*.34],fill=(30,26,24))
        d.line([cx,cy+s*.08,cx,cy-s*.2],fill=INK,width=2)
    elif kind=='coin':
        d.ellipse([cx-s*.3,cy-s*.36,cx+s*.02,cy-s*.04],fill=(247,183,49),outline=(180,120,20),width=3)
        txt(cx-s*.14,cy-s*.2,'B',F(FB,int(s*.22)),(120,80,10),'mm')
        pts=[(x+w*.08,y+h*.34),(x+w*.34,y+h*.44),(x+w*.55,y+h*.4),(x+w*.76,y+h*.62),(x+w*.94,y+h*.8)]
        d.line(pts,fill=RED,width=4)
        for px,py in pts: d.ellipse([px-3,py-3,px+3,py+3],fill=RED)
    elif kind=='pylon':
        d.line([cx,cy-s*.42,cx-s*.3,cy+s*.36],fill=INK,width=3); d.line([cx,cy-s*.42,cx+s*.3,cy+s*.36],fill=INK,width=3)
        d.line([cx-s*.4,cy-s*.3,cx+s*.4,cy-s*.3],fill=INK,width=3); d.line([cx-s*.34,cy-s*.12,cx+s*.34,cy-s*.12],fill=INK,width=2)
        d.line([cx-s*.22,cy+s*.05,cx+s*.22,cy+s*.05],fill=INK,width=2)
        d.polygon([(cx+s*.14,cy-s*.05),(cx+s*.02,cy+s*.16),(cx+s*.12,cy+s*.16),(cx,cy+s*.38),(cx+s*.24,cy+s*.1),(cx+s*.14,cy+s*.1)],fill=GOLD)
    elif kind=='dome':
        d.pieslice([cx-s*.36,cy-s*.36,cx+s*.36,cy+s*.36],180,360,fill=(215,200,170),outline=INK)
        d.rectangle([cx-s*.4,cy,cx+s*.4,cy+s*.34],fill=(235,226,205),outline=INK)
        for i in range(4): d.rectangle([cx-s*.3+i*s*.17,cy+s*.08,cx-s*.2+i*s*.17,cy+s*.3],fill=(90,120,140))
        d.line([cx,cy-s*.36,cx,cy-s*.48],fill=INK,width=2); d.polygon([(cx,cy-s*.48),(cx+s*.16,cy-s*.43),(cx,cy-s*.38)],fill=RED)
    elif kind=='tanker':
        d.polygon([(x+w*.08,cy+s*.12),(x+w*.9,cy+s*.12),(x+w*.8,cy+s*.32),(x+w*.18,cy+s*.32)],fill=(52,64,78))
        d.rectangle([x+w*.2,cy-s*.02,x+w*.66,cy+s*.12],fill=(200,90,50))
        d.rectangle([x+w*.72,cy-s*.24,x+w*.84,cy+s*.12],fill=(240,240,238),outline=INK)
        for i in range(3):
            fx=x+w*(0.3+0.13*i); d.polygon([(fx,cy-s*.02),(fx+7,cy-s*.3-((i*7)%3)*4),(fx+14,cy-s*.02)],fill=(245,140,50))
        d.arc([x+4,y+h*.6,x+w-4,y+h*1.3],180,360,fill=(110,190,225),width=3)
    elif kind=='plant':
        d.rectangle([cx-s*.36,cy-s*.02,cx+s*.1,cy+s*.34],fill=(190,196,200),outline=INK)
        d.rectangle([cx+s*.16,cy-s*.4,cx+s*.3,cy+s*.34],fill=(215,120,90),outline=INK)
        for i in range(3): d.ellipse([cx+s*.14+i*4,cy-s*.52-i*7,cx+s*.34+i*4,cy-s*.4-i*7],fill=(235,235,235,190))
        d.ellipse([cx-s*.24,cy+s*.06,cx-s*.02,cy+s*.28],fill=(120,200,160))
    elif kind=='dam':
        d.polygon([(x+w*.12,y+h*.2),(x+w*.88,y+h*.2),(x+w*.74,y+h*.72),(x+w*.26,y+h*.72)],fill=(175,182,188),outline=INK)
        for i in range(4): d.line([x+w*(0.3+0.13*i),y+h*.24,x+w*(0.36+0.11*i),y+h*.68],fill=(140,150,158),width=2)
        d.rectangle([x,y+h*.72,x+w,y+h],fill=(90,160,205))
        for i in range(4): d.arc([x+6+i*w/4,y+h*.76,x+(i+1)*w/4-6,y+h*.98],180,360,fill=(220,240,250),width=2)
def pill(x,y,label,col):
    f=F(FB,9); tw=d.textlength(label,font=f)+12
    d.rounded_rectangle([x,y,x+tw,y+15],7,fill=col); txt(x+6,y+2.5,label,f,(255,255,255)); return x+tw+5
def numbadge(x,y,n):
    d.ellipse([x,y,x+24,y+24],fill=RED,outline=(255,255,255),width=2)
    txt(x+12,y+12,str(n),F(FB,12),(255,255,255),'mm')
STATUS={'CONFIRMED':(34,120,70),'REPORTED':(176,116,20),'CLAIM':(140,60,140)}
heroes=[
 (1,'AFRICA · ELECTION','Gambia votes with marbles as Barrow seeks third term','ballot',(196,224,238),(120,170,110),
  '1.15M voters, 7 candidates. Voters drop a marble into a candidate drum — the bell rings, the vote counts.',
  'WHY: a third-term test for West African democracy.','CONFIRMED','wire reports'),
 (2,'EUROPE · WAR','Russian barrage hits Kyiv and Kaniv overnight','skyline',(30,38,62),(24,28,40),
  '123 drones and 25 cruise missiles; 4 killed. Ukraine faces all-day power cuts after grid strikes.',
  'WHY: air defence and the winter grid are stretched thin.','CONFIRMED','officials + wires'),
 (3,'AMERICAS · JUSTICE','Fort Hood: Hasan execution set for 1pm CST','court',(240,226,196),(190,170,130),
  'Firing squad scheduled — would be the first US military execution since 1961. Hasan killed 13 in 2009.',
  'WHY: a 17-year legal saga reaches its final hour.','CONFIRMED','scheduled · US Army'),
]
hy=166; hw=(W-28)/3; HH=252
for i,(n,kick,head,kind,sky,gnd,body,why,st,src) in enumerate(heroes):
    x=8+i*(hw+6)
    d.rectangle([x,hy,x+hw,hy+HH],fill=PAPER,outline=(205,196,178),width=1)
    scene(x+4,hy+4,hw-8,118,kind,sky,gnd); numbadge(x+8,hy+8,n)
    txt(x+8,hy+126,kick,F(FB,9),RED)
    yy=block(x+8,hy+139,head,F(FB,16),hw-16,19,INK,2)
    yy=block(x+8,yy+2,body,F(FR,11),hw-16,14,(55,60,66),3)
    block(x+8,hy+HH-34,why,F(FB,9),hw-16,11,TEAL,2)
    px=pill(x+8,hy+HH-17,st,STATUS[st]); txt(px,hy+HH-14,src,F(FR,9),MUT)
cards=[
 (4,'MIDDLE EAST','Houthi missile downed over Riyadh, 3rd night; Farasan pier hit, limited damage','missile',(250,222,180),(210,180,120),'REPORTED'),
 (5,'HORMUZ','US F-16 down off Oman; pilot ejected, rescued by drone boat. Cause disputed','jet',(190,222,240),(70,140,190),'CLAIM'),
 (6,'ASIA · DISASTER','Fujian tunnel truck fire kills 26','tunnel',(200,205,215),(120,118,120),'CONFIRMED'),
 (7,'ASIA · SECURITY','Reko Diq mine attack: 5 killed, ~24–30 hostages incl. foreigners; 950+ secured','mine',(240,220,190),(190,155,110),'REPORTED'),
 (8,'MARKETS','Bitcoin below $50k, ~$41–45k intraday on quantum/AI encryption fears','coin',(235,238,245),(210,214,224),'REPORTED'),
 (9,'EUROPE · ENERGY','Ukraine all-day power cuts after grid strikes','pylon',(215,228,240),(150,175,150),'CONFIRMED'),
 (10,'DIPLOMACY','Doha Forum opens amid Iran/US stalemate; Araghchi attends','dome',(245,232,205),(200,180,140),'REPORTED'),
 (11,'HORMUZ · SHIPPING','Tankers hit and on fire off Fujairah, UAE, near Hormuz','tanker',(200,228,242),(80,150,200),'REPORTED'),
 (12,'EUROPE · INCIDENT','Sarov explosion: 5 dead, radiation reported normal','plant',(222,232,226),(160,185,165),'REPORTED'),
 (13,'EUROPE · WAR','Kaniv dam hit, traffic closed — strike claim unverified','dam',(205,228,242),(90,160,205),'CLAIM'),
]
cy0=426; cw=640; ch=94
for i,(n,kick,head,kind,sky,gnd,st) in enumerate(cards):
    col=i%2; row=i//2; x=8+col*(cw/2+3); y=cy0+row*(ch+4)
    w2=cw/2-3
    d.rectangle([x,y,x+w2,y+ch],fill=(36,48,60),outline=(70,88,104),width=1)
    scene(x+3,y+3,104,ch-6,kind,sky,gnd); numbadge(x+6,y+6,n)
    txt(x+114,y+6,kick,F(FB,8.5),(245,200,110))
    block(x+114,y+19,head,F(FB,11.5),w2-122,14,(242,244,246),4)
    pill(x+w2-72,y+ch-17,st,STATUS[st])
# right column: map + ALSO (dark)
rx=656; rw=W-rx-8
d.rectangle([rx,cy0,rx+rw,cy0+236],fill=(226,238,244),outline=(180,198,208),width=1)
txt(rx+8,cy0+5,'WORLD MAP — pins match story numbers',F(FB,9.5),TEAL)
# dotted continents (rough blobs)
blobs=[(0.06,0.22,0.24,0.34),(0.2,0.55,0.13,0.3),(0.44,0.2,0.15,0.2),(0.47,0.42,0.17,0.34),(0.62,0.18,0.3,0.3),(0.78,0.62,0.15,0.18)]
for bx,by,bw2,bh2 in blobs:
    for gx in range(int(bw2*38)):
        for gy in range(int(bh2*38)):
            px=rx+8+(bx+gx/38)* (rw-16); py=cy0+26+(by+gy/38)*196
            if ((gx*7+gy*13)%5)!=0: d.ellipse([px,py,px+2.4,py+2.4],fill=(140,175,150))
pins=[(1,0.43,0.52),(2,0.56,0.3),(3,0.14,0.36),(4,0.6,0.44),(5,0.65,0.46),(6,0.8,0.44),(7,0.68,0.42),(10,0.61,0.47),(11,0.66,0.5),(12,0.58,0.26),(13,0.55,0.33)]
for n,px,py in pins:
    X=rx+8+px*(rw-16); Y=cy0+26+py*196
    d.ellipse([X-8,Y-8,X+8,Y+8],fill=RED,outline=(255,255,255),width=2)
    txt(X,Y,str(n),F(FB,8.5),(255,255,255),'mm')
ay=cy0+242
d.rectangle([rx,ay,rx+rw,cy0+5*(ch+4)-4],fill=(242,234,214),outline=(205,196,178),width=1)
txt(rx+10,ay+6,'ALSO TODAY',F(FB,13),RED)
also=[
 (14,'Waltz named White House press secretary','REPORTED'),
 (15,'Hezbollah: Qassem launches protest campaign','REPORTED'),
 (16,'China-linked hackers claim Artex breach; China denies','CLAIM'),
 (17,'Bolton sentenced to 6 months prison (4 Dec final)','REPORTED'),
 (18,'US jobs fell 6,000 in November (4 Dec final)','REPORTED'),
 (19,'Tunisia: 23 migrants dead (4 Dec final)','REPORTED'),
 (20,'Gambia: marble-and-drum voting, bell confirms each vote','CONFIRMED'),
 (21,'Bitcoin fear: quantum/AI threat to encryption debated','REPORTED'),
 (22,'Reko Diq: 950+ people secured after mine attack','REPORTED'),
]
yy=ay+28
for n,s,st in also:
    d.ellipse([rx+10,yy,rx+28,yy+18],fill=GOLD)
    txt(rx+19,yy+9,str(n),F(FB,9),(26,34,44),'mm')
    yy=block(rx+34,yy+1,s,F(FR,10.5),rw-108,13,INK,2)
    pill(rx+rw-70,yy-13,st,STATUS[st]); yy+=1
# footer DATE CHECK
fy=cy0+5*(ch+4)+4
d.rectangle([0,fy,W,H],fill=TEAL); d.line([0,fy,W,fy],fill=GOLD,width=3)
txt(14,fy+7,'DATE CHECK',F(FB,12),(240,205,130))
block(14,fy+24,'Bolton sentence, US jobs −6,000 and Tunisia migrant deaths are 4 December finals — kept out of today’s leads (stories 17–19).',F(FR,10.5),W-28,13,(245,242,232),1)
block(14,fy+39,'Hormuz F-16 cause and Kaniv dam strike are CLAIM only. Fort Hood execution is scheduled, not yet carried out. Labels: CONFIRMED / REPORTED / CLAIM.',F(FR,10.5),W-28,13,(245,242,232),1)
img.save('entry.png'); print('saved',img.size)
