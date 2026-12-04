from PIL import Image, ImageDraw, ImageFont
import os, hashlib
W=H=1024
DIR='.'
OUT=DIR+'/entry.png'
img=Image.new('RGB',(W,H),(247,242,232)); d=ImageDraw.Draw(img)
NAVY=(13,32,56); INK=(22,26,34); RED=(198,38,38); YEL=(246,198,64); TEAL=(18,128,128); BLUE=(52,102,170); GREY=(98,106,120); PAPER=(255,252,246); LINE=(205,196,176)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def F(p,s): return ImageFont.truetype(p,s)
def T(x,y,s,f,fill=INK,anchor=None): d.text((x,y),s,font=f,fill=fill,anchor=anchor)
def RR(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def wrap(s,font,width):
    out=[]; cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=width: cur=t
        else:
            if cur: out.append(cur)
            cur=w
    if cur: out.append(cur)
    return out
def badge(x,y,n,color=RED):
    d.ellipse([x,y,x+28,y+28],fill=color,outline=(255,255,255),width=2); T(x+14,y+14,str(n),F(FB,15),(255,255,255),'mm')
def chip(x,y,s,color):
    f=F(FB,8); w=d.textlength(s,font=f)+14; RR([x,y,x+w,y+16],8,(255,255,255),color,1); T(x+7,y+3,s,f,color); return w
def sky(box,top,bottom):
    x,y,x2,y2=box; h=y2-y
    for i in range(h):
        t=i/max(1,h-1); col=tuple(int(top[j]*(1-t)+bottom[j]*t) for j in range(3)); d.line([x,y+i,x2,y+i],fill=col)
def scene(kind,box,color):
    x,y,x2,y2=box; w=x2-x; h=y2-y; cx=x+w//2; cy=y+h//2
    sky(box,(226,238,246),(250,246,235)); d.rectangle([x,y2-14,x2,y2],fill=(226,218,198))
    if kind=='kyiv':
        sky(box,(210,224,238),(248,232,214))
        for i,bh in enumerate([.45,.68,.55,.78,.5,.62]):
            bx=x+12+i*(w//7); by=y2-14-int(h*bh); d.rectangle([bx,by,bx+w//9,y2-14],fill=RED if i%2 else (150,54,48))
            for wy in range(by+7,y2-22,11):
                d.rectangle([bx+5,wy,bx+10,wy+4],fill=(255,255,255)); d.rectangle([bx+w//11,wy,bx+w//11+5,wy+4],fill=(255,255,255))
        d.polygon([(x+w-104,y+10),(x+w-70,y+38),(x+w-92,y+38)],fill=RED); d.ellipse([x+w-82,y+4,x+w-62,y+24],fill=YEL); d.ellipse([x+w-62,y+16,x+w-38,y+36],fill=(150,150,150)); d.ellipse([x+w-48,y+8,x+w-30,y+24],fill=(185,185,185))
        d.rectangle([x+w-104,y+42,x+w-30,y+64],fill=(255,255,255),outline=RED,width=2); T(x+w-67,y+53,'MALL',F(FB,13),RED,'mm')
        d.line([x+18,y+18,x+58,y+34],fill=INK,width=2); d.ellipse([x+52,y+28,x+66,y+42],fill=INK)
    elif kind=='climate':
        r=min(24,h//2-4); gx=cx-10; gy=cy
        d.ellipse([gx-r,gy-r,gx+r,gy+r],fill=(120,190,220),outline=BLUE,width=3)
        d.polygon([(gx-14,gy-6),(gx+2,gy-14),(gx+8,gy+2),(gx-6,gy+10)],fill=(110,170,110)); d.polygon([(gx+6,gy+8),(gx+16,gy+14),(gx+2,gy+18)],fill=(110,170,110))
        d.ellipse([x+16,y2-24,x+34,y2-6],fill=RED); d.rectangle([x+23,y+8,x+27,y2-16],fill=(255,255,255),outline=TEAL,width=2); d.rectangle([x+24,y+14,x+26,y2-16],fill=RED)
        for i,bh in enumerate([10,16,22,30]): d.rectangle([x+w-92+i*18,y2-14-bh,x+w-80+i*18,y2-14],fill=RED if i==3 else TEAL)
        T(x+w-56,y+10,'+2.05°',F(FB,14),RED,'mm')
    elif kind=='parliament':
        for r in range(3):
            count=11-r*2
            for i in range(count):
                px=x+24+i*((w-48)//max(1,count-1)); py=y+12+r*11; d.ellipse([px-4,py-4,px+4,py+4],fill=BLUE)
        d.line([x+16,y2-12,x+w-16,y2-12],fill=NAVY,width=3); T(x+w-42,y2-24,'850',F(FB,14),NAVY,'mm')
    elif kind=='chip':
        d.rectangle([cx-42,cy-30,cx+42,cy+30],fill=(255,255,255),outline=color,width=4); d.rectangle([cx-18,cy-13,cx+18,cy+13],fill=color)
        for i in [-28,-14,0,14,28]: d.line([cx+i,cy-44,cx+i,cy-30],fill=color,width=3); d.line([cx+i,cy+30,cx+i,cy+44],fill=color,width=3)
        d.line([x+14,y+16,x+54,y+16],fill=RED,width=3); d.line([x+54,y+16,x+70,y+38],fill=RED,width=3); T(x+w-34,y+12,'-14%',F(FB,14),RED,'mm')
    elif kind=='tent':
        for i in range(3):
            tx=x+16+i*(w//3); d.polygon([(tx,y2-18),(tx+w//7,y+18),(tx+2*w//7,y2-18)],outline=BLUE,width=3); d.polygon([(tx+w//10,y2-18),(tx+w//7,y+34),(tx+2*w//10,y2-18)],fill=BLUE)
        for i in range(5): d.arc([x+8+i*28,y2-22,x+42+i*28,y2-6],180,360,fill=BLUE,width=3)
        for i in range(8): d.line([x+14+i*22,y+8,x+8+i*22,y+24],fill=BLUE,width=2)
    elif kind=='train':
        T(cx,y+8,'BEIJING → HOME',F(FB,10),NAVY,'mm')
        d.rectangle([x+14,cy-8,x+w-14,cy+18],fill=RED); d.rectangle([x+24,cy-2,x+58,cy+10],fill=(255,255,255)); d.rectangle([x+68,cy-2,x+102,cy+10],fill=(255,255,255)); d.rectangle([x+112,cy-2,x+146,cy+10],fill=(255,255,255))
        d.line([x+8,y2-8,x+w-8,y2-8],fill=INK,width=3)
    elif kind=='space':
        d.ellipse([x+18,cy-24,x+82,cy+40],fill=(90,170,220),outline=BLUE,width=3); d.ellipse([x+w-58,y+8,x+w-14,y+52],fill=(230,190,120),outline=(180,130,70),width=3); d.arc([x+w-72,y+22,x+w-4,y+44],0,180,fill=(180,130,70),width=3)
        d.polygon([(cx-6,cy-18),(cx+24,cy-6),(cx+2,cy+4)],fill=YEL,outline=INK); d.arc([x+20,y+8,x+w-20,y+h-8],200,340,fill=TEAL,width=3)
    elif kind=='mountain':
        d.polygon([(x+8,y2-14),(cx-18,y+8),(cx+28,y2-14)],fill=GREY); d.polygon([(cx+2,y2-14),(cx+38,y+22),(x+w-8,y2-14)],fill=(120,130,140)); d.polygon([(cx-28,y+22),(cx-18,y+8),(cx-6,y+22)],fill=(255,255,255))
        for i in range(4): d.arc([x+10+i*30,y2-20,x+44+i*30,y2-4],180,360,fill=BLUE,width=3)
    elif kind=='boat':
        d.polygon([(x+10,cy+8),(x+w-10,cy+8),(x+w-28,cy+26),(x+28,cy+26)],fill=BLUE); d.rectangle([cx-24,cy-8,cx+24,cy+8],fill=(255,255,255),outline=BLUE,width=2); d.ellipse([cx-6,cy-20,cx+6,cy-8],fill=YEL)
        for i in range(5): d.arc([x+6+i*28,y2-20,x+40+i*28,y2-4],180,360,fill=BLUE,width=3)
        T(x+24,y+10,'224',F(FB,15),RED,'mm')
    elif kind=='tanker':
        d.polygon([(x+8,cy+10),(x+w-8,cy+10),(x+w-24,cy+28),(x+24,cy+28)],fill=(90,100,112)); d.rectangle([cx-30,cy-8,cx+30,cy+10],fill=GREY); d.polygon([(cx+24,cy-24),(cx+42,cy-2),(cx+20,cy+2)],fill=RED); d.ellipse([cx+28,cy-28,cx+42,cy-14],fill=YEL)
        for i in range(4): d.arc([x+8+i*30,y2-18,x+42+i*30,y2-4],180,360,fill=BLUE,width=2)
    elif kind=='scales':
        d.rectangle([x+14,y+10,x+w-14,y+17],fill=NAVY)
        for i in range(4): d.rectangle([x+22+i*((w-44)//3),y+17,x+30+i*((w-44)//3),y2-10],fill=NAVY)
        d.line([cx,y+20,cx,y2-12],fill=RED,width=3); d.line([x+24,y+26,x+w-24,y+26],fill=RED,width=3); d.polygon([(x+18,y+40),(x+38,y+40),(x+28,y+26)],outline=RED); d.polygon([(x+w-38,y+40),(x+w-18,y+40),(x+w-28,y+26)],outline=RED)
    elif kind=='building':
        d.rectangle([cx-46,y+20,cx+46,y2-8],fill=(110,150,95)); d.polygon([(cx-56,y+20),(cx,y+4),(cx+56,y+20)],fill=RED)
        for i in [-28,-10,10,28]: d.rectangle([cx+i-5,y+24,cx+i+5,y2-12],fill=(255,255,255))
    elif kind=='quake':
        d.polygon([(x+8,y2-14),(x+52,y+18),(x+92,y2-14)],fill=(170,190,160)); d.line([(x+10,cy),(x+34,cy),(x+42,cy-20),(x+52,cy+20),(x+62,cy-10),(x+72,cy),(x+w-10,cy)],fill=RED,width=4); T(x+w-30,y+10,'M5.3',F(FB,14),RED,'mm')

def scene(kind,box,color):
    x,y,x2,y2=box; w=x2-x; h=y2-y
    tile=Image.open(DIR+f'/scenes/tile-{kind}.png').convert('RGB')
    from PIL import ImageOps
    dark=tuple(max(0,int(c*0.35)) for c in color); mid=tuple(min(255,int(c*0.75+70)) for c in color)
    tile=ImageOps.colorize(tile.convert('L'),black=dark,white=(252,247,238),mid=mid)
    scale=max(w/tile.width,h/tile.height); nw=int(tile.width*scale+1); nh=int(tile.height*scale+1)
    tile=tile.resize((nw,nh),Image.LANCZOS); left=(nw-w)//2; top=(nh-h)//2
    img.paste(tile.crop((left,top,left+w,top+h)),(x,y)); d.rectangle(box,outline=(190,180,160),width=1)

def panel(x,y,w,h,n,reg,head,summary,kind,status,color,lead=False):
    RR([x,y,x+w,y+h],10,PAPER,LINE,1); d.rounded_rectangle([x+1,y+1,x+w-1,y+30],radius=9,fill=(243,238,226)); d.rectangle([x+1,y+18,x+w-1,y+30],fill=(243,238,226))
    badge(x+8,y+6,n,RED); T(x+42,y+10,reg,F(FB,10 if lead else 8),GREY)
    hy=y+36
    if kind=='kyiv':
        scene(kind,[x+10,y+34,x+w-10,y+h-10],color)
        RR([x+16,y+h-78,x+w-16,y+h-16],8,(255,255,255))
        T(x+24,y+h-72,'Kyiv mall struck in Russian attacks',F(FB,19),INK)
        T(x+24,y+h-48,'Russian attacks kill 24 across Ukraine',F(FR,12),GREY)
        chip(x+24,y+h-32,status,color); return
    text_w=282 if w>500 else w-20
    for line in wrap(head,F(FB,22 if lead else 14),text_w)[:2]: T(x+10,hy,line,F(FB,22 if lead else 14),INK); hy+=24 if lead else 16
    for line in wrap(summary,F(FR,12 if lead else 9),text_w)[:(2 if w>500 else 1)]: T(x+10,hy,line,F(FR,12 if lead else 9),GREY); hy+=15 if lead else 11
    if w>500:
        signal={'climate':'+2.05°C • El Niño peak','parliament':'850 seats • vote advances'}.get(kind,'')
        T(x+10,hy+8,signal,F(FB,14),color)
        scene(kind,[x+302,y+34,x+w-10,y+h-10],color); chip(x+10,y+h-26,status,color)
    else:
        sy=hy+2; scene(kind,[x+10,sy,x+w-10,y+h-10],color); chip(x+w-96,y+h-26,status,color)

# masthead
RR([0,0,W,104],0,NAVY); T(24,12,'THE WORLD IN ONE DAY',F(FS,42),(255,255,255)); T(26,60,'Thursday • 3 December 2026',F(FB,26),YEL)
RR([742,14,1000,90],10,(255,255,255)); T(756,22,'29 dated stories',F(FB,17),NAVY); T(756,44,'13 drawn scenes • 11 regions',F(FR,13),INK); T(756,64,'sources + status on every story',F(FR,12),GREY)
stats=[('24','Ukraine strike deaths','1'),('+2.05°C','November climate mark','2'),('850','India lower-house seats','3'),('224','feared dead off Mauritania','9'),('20:14','UTC Clipper flyby','7'),('$96','Brent after Hormuz hit','10')]
x=14
for val,label,ref in stats:
    RR([x,112,x+160,158],9,(18,20,26),(18,20,26),1); T(x+10,117,val,F(FB,21),YEL); T(x+10,141,label,F(FR,9),(255,255,255)); badge(x+126,116,ref,RED); x+=166
panel(14,166,430,286,1,'EUROPE • WAR','Kyiv mall struck in Russian attacks','Russian attacks kill 24 across Ukraine','kyiv','CONFIRMED',RED,True)
panel(458,166,552,140,2,'CLIMATE','November passes 2°C','First month above the threshold','climate','OFFICIAL',TEAL,True)
panel(458,312,552,140,3,'ASIA • POLITICS','India backs 850 seats','Upper house supports a bigger lower house','parliament','REPORTED',BLUE,True)
stories=[(4,'TECH • MARKETS','AI alarm hits Bitcoin','Encryption warning spreads','chip','DEVELOPING',(122,82,180)),(5,'MIDDLE EAST','Gaza camps flooded','Storm swamps tent camps','tent','CONFIRMED',BLUE),(6,'ASIA • DIPLOMACY','Kim leaves Beijing','Visit ends after Xi talks','train','REPORTED',RED),(7,'SPACE','Clipper skims Earth','Flyby 20:14 UTC','space','OFFICIAL',TEAL),(8,'ASIA • DISASTER','Nepal toll rises','3,915 missing declared dead','mountain','OFFICIAL',GREY),(9,'AFRICA • MIGRATION','224 feared dead','Boat disaster off Mauritania','boat','DEVELOPING',BLUE),(10,'ENERGY • GULF','Hormuz tanker hit','Mine blast; Brent $96','tanker','DEVELOPING',RED),(11,'ASIA • LAW','Ex-first lady upheld','Five-year term kept','scales','OFFICIAL',NAVY),(12,'AFRICA','Abiy to presidency','Offices merged','building','REPORTED',(90,130,70)),(13,'OCEANIA','Queensland M5.3','Offshore quake rattles coast','quake','CONFIRMED',RED)]
for idx,s in enumerate(stories):
    col=idx%5; row=idx//5; panel(14+col*201,460+row*142,195,134,*s)
# bottom
RR([14,750,430,980],10,(226,238,244),(190,205,214),1); T(26,760,'WORLD MAP — story pins',F(FB,14),NAVY)
mx0,my0,mx1,my1=26,788,418,952
def proj(lon,lat):
    return (mx0+(lon+180)/360*(mx1-mx0), my0+(78-lat)/138*(my1-my0))
for lon in range(-180,181,30):
    x,_=proj(lon,0); d.line([x,my0,x,my1],fill=(198,216,228),width=1)
for lat in range(-60,76,20):
    _,y=proj(0,lat); d.line([mx0,y,mx1,y],fill=(198,216,228),width=1)
_,eq=proj(0,0); d.line([mx0,eq,mx1,eq],fill=(170,195,212),width=1)
continents=[
[(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-70,55),(-65,50),(-60,46),(-70,44),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,42),(-124,47),(-130,54),(-140,60),(-152,60),(-162,61)],
[(-79,9),(-72,12),(-64,10),(-52,5),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-20),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-67,-46),(-69,-52),(-71,-54),(-74,-50),(-73,-44),(-72,-37),(-70,-30),(-70,-23),(-70,-18),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
[(-9,37),(-9,43),(-2,44),(0,46),(-5,48),(0,50),(5,53),(8,55),(10,57),(18,56),(24,58),(28,60),(30,64),(32,70),(45,68),(60,69),(75,72),(90,75),(105,77),(120,73),(135,72),(150,70),(162,66),(170,66),(178,65),(170,60),(162,58),(156,52),(142,50),(140,40),(135,35),(129,33),(122,30),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(91,22),(88,22),(85,19),(80,13),(77,8),(72,20),(66,25),(61,25),(57,26),(50,29),(48,30),(44,29),(43,12),(39,21),(35,28),(34,31),(36,36),(30,36),(27,37),(23,36),(19,40),(12,44),(7,44),(3,43),(0,39),(-2,37)],
[(-6,35),(10,37),(20,32),(30,31),(33,27),(35,24),(38,20),(40,15),(43,12),(48,11),(51,12),(48,5),(41,-2),(40,-10),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-10),(9,-1),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,15),(-16,21),(-15,27),(-10,31)],
[(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(140,-17),(136,-15),(135,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
[(129,33),(133,34),(137,35),(140,36),(141,40),(140,42),(138,39),(135,34),(131,32)],
[(-5,50),(-3,53),(-5,56),(-3,58),(0,54),(1,51)]
]
for c in continents: d.polygon([proj(lon,lat) for lon,lat in c],fill=(176,199,154),outline=(106,132,96))
for label,lon,lat in [('AMERICAS',-100,58),('EUROPE',16,62),('AFRICA',20,-6),('ASIA',92,56),('OCEANIA',136,-30)]:
    lx,ly=proj(lon,lat); T(lx,ly,label,F(FB,8),(90,110,120),'mm')
pinll=[(30,50,1),(-24,26,2),(78,21,3),(-100,40,4),(34,31,5),(116,40,6),(-160,8,7),(84,28,8),(-17,20,9),(56,26,10),(127,37,11),(38,9,12),(150,-27,13),(-77,39,14),(36,33,15),(-150,0,16),(-96,41,17),(53,32,18),(35,33,19),(38,35,20),(-52,-10,21),(-90,36,22),(20,4,23),(-74,41,24),(-122,37,25),(141,-4,26),(-2,54,27),(-66,8,28),(105,35,29)]
offsets={5:(-4,2),15:(3,-3),18:(2,3),19:(-2,-4),20:(4,1),14:(0,-3),17:(-3,3),22:(3,4),24:(3,-2)}
for lon,lat,n in pinll:
    px,py=proj(lon,lat); ox,oy=offsets.get(n,(0,0)); px+=ox; py+=oy
    col=RED if n<=13 else NAVY; d.ellipse([px-8,py-8,px+8,py+8],fill=col,outline=(255,255,255),width=1); T(px,py,str(n),F(FB,7),(255,255,255),'mm')
T(26,966,'Red pins: drawn scenes 1–13 • Navy pins: briefs 14–29',F(FR,9),GREY)
briefs=['Huang faces Senate on China chips','UN charges war crimes in Lebanon','UN: El Niño strongest on record','Buffett tributes after death at 96','Iran vows swift retaliation','Hezbollah supporters clash in Beirut','Syria navy chief death reported','Brazil writes crime fight into constitution','US jobless claim hits 1969 low','Hunger warnings worsen in 3 countries','Epstein files bill reaches Trump desk','Salesforce sinks 10.7%','Papua unrest kills at least 17','UK to ban ransom payments by public bodies','González returns to Venezuela spotlight','Pentagon alleges China space test']
RR([444,750,1010,980],10,PAPER,LINE,1); T(456,760,'MORE OF THE DAY — 14–29',F(FB,14),NAVY)
for i,b in enumerate(briefs):
    col=0 if i<8 else 1; row=i%8; x=456+col*278; y=788+row*23; badge(x,y,14+i,NAVY); T(x+32,y+5,wrap(b,F(FR,10),232)[0],F(FR,10),INK)
T(24,992,'All stories dated Thursday 3 December 2026, any time zone. Status chips show how each story is presented in the image.',F(FR,11),GREY); T(1000,992,'29 • 13 • 11',F(FB,11),NAVY,'ra')
img.save(OUT,optimize=True)
b=open(OUT,'rb').read(); print(OUT,len(b),hashlib.sha256(b).hexdigest())
