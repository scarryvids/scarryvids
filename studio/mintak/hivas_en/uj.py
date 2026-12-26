"""Vertical Short: The Call Came From MY House (2026-12-25 evening). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,cast,st
from film import *
_h=cast.hair
SHE=dict(skin=('e8bd9e','b0808a','7a5268'),iris='4a6a78',hair='bun',hk='2c2030',hl='6a5078',hs='170f1c',cloth=('34506e','203450','5a7aa0'),fem=1,jaw=.88,cw=.95,neck=.8,sw=.78,lip='b0525c',bob=1,head=1)
SHEC={**SHE,'head':0,'cloth':('d89a28','9a6420','f4c45c'),'coat':('e4a830','a06a20')}
IT={**SHEC,'skin':('d6c8a8','9a8a7c','5e5054'),'iris':'1a1418','lip':'7a4a4a'}
CAL=dict(skin=('d2a684','94695c','664640'),iris='5a6e4a',hair='cap',hk='6a5a50',hl='a09084',hs='40342f',cap=('5a6a44','3a4630','2a3424'),cloth=('6a5a4a','44382f','8a7a66'),age=.8,jaw=.95,neck=1,beard=1,tired=1)
def hair(c,p,front=1,sway=0,rim=None):
    if not p.get('bob'):return _h(c,p,front,sway,rim)
    k,hl,hs=p['hk'],p['hl'],p['hs']
    if not front:
        P=[(-120,-120),(-172,-30,-176,90,-160+sway,176),(-120,206,-60,196,0,196),(60,196,120,206,164+sway,176),(178,90,172,-30,120,-120)];path(c,P);fill(c,hs,1,5);return
    A=[(-20,-226),(-110,-232,-160,-150,-160,-40),(-164,50,-168,110,-158+sway,184),(-136+sway,196,-112,192,-96,172),(-112,120,-114,60,-114,0),(-108,-60,-70,-110,20,-150)]
    Bb=[(-20,-226),(100,-240,162,-150,160,-40),(166,50,170,110,160+sway,184),(140+sway,196,116,192,100,172),(114,120,118,60,117,0),(114,-70,80,-130,20,-150),(-10,-130,-50,-112,-88,-66),(-74,-130,-50,-190,-20,-226)]
    path(c,Bb);fill(c,hs,1,5);path(c,A);fill(c,k,1,5)
    path(c,[(-20,-226),(50,-226,106,-190,126,-110),(90,-150,40,-160,-6,-140),(-46,-122,-76,-96,-96,-52),(-104,-130,-70,-200,-20,-226)]);fill(c,k,1,4)
    for a,b,e in(((-34,-216),(-116,-150),(-140,-30)),((-140,0),(-146,80),(-138,170)),((-24,-206),(-70,-160),(-88,-84)),((-6,-212),(20,-186),(70,-160))):brush(c,[a,b,e],7,hl,.8,.05,.05)
    for a,b,e in(((60,-206),(120,-140),(138,-20)),((138,20),(146,90),(140,170)),((-126,-60),(-136,60),(-124,168))):brush(c,[a,b,e],3,hl if a[0]>0 else INK,.6,.05,.05)
    if rim:brush(c,[(100,-190),(156,-100),(164,30),(162,170)],8,rim,.85)
    if p.get('head'):
        for w,q in((26,INK),(16,'c8d0d8')):c.new_path();c.move_to(-166,10);c.curve_to(-190,-290,190,-290,166,10);line(c,w,q)
        rrect(c,-196,-34,54,100,24);fill(c,'2a3440',1,5);rrect(c,-188,-22,20,76,10);fill(c,'5ac8e8',.9)
        rrect(c,146,-34,46,100,22);fill(c,'1c242e',1,5)
        for w,q in((14,INK),(7,'9aa6b2')):c.new_path();c.move_to(-170,60);c.curve_to(-166,130,-130,164,-74,160);line(c,w,q)
        rrect(c,-88,146,40,26,12);fill(c,'11161e',1,4)
cast.hair=hair
# ---------- places
def cc(c):
    vg(c,0,0,W,H,[(0,'0c1830'),(.6,'16294a'),(1,'0a1226')]);r=random.Random(4)
    c.rectangle(560,60,800,300);fill(c,'0a1020',1,8)
    for i in range(3):
        x=580+i*260;c.rectangle(x,80,240,260);fill(c,'123a58',1,4);glow(c,x+120,210,230,'3aa0d8',.35)
        for j in range(7):c.rectangle(x+16,100+j*32,r.uniform(60,200),12);fill(c,r.choice(['4ac0e8','e86a4a','6ae0a8','2a6a94']),.8)
    for x,y in((60,420),(330,470),(1330,470),(1610,420)):
        c.rectangle(x,y,240,160);fill(c,'0a1020',1,6);c.rectangle(x+12,y+12,216,136);fill(c,'2a88b8');glow(c,x+120,y+80,300,'48b8f0',.35)
        for j in range(4):c.rectangle(x+28,y+30+j*28,r.uniform(50,170),10);fill(c,'a8e4f8',.7)
    c.rectangle(0,650,W,430);fill(c,'101a30',1,6)
    for x in(200,700,1200,1700):c.rectangle(x,0,120,16);fill(c,'9ac8e8',.6)
def coatchair(c):
    vg(c,0,0,W,H,[(0,'14243f'),(1,'0c1428')]);c.rectangle(0,820,W,300);fill(c,'0e182c',1,6)
    c.rectangle(1130,70,470,300);fill(c,'0a1020',1,8);c.rectangle(1146,86,438,268);fill(c,'1c5474');glow(c,1360,220,500,'3aa0d8',.35)
    c.rectangle(640,96,640,18);fill(c,'5a6a80',1,5)     # rail with hook
    path(c,[(952,104),(952,150),(990,176),(1000,140)]);line(c,12,'aab4c0')
    glow(c,960,520,620,'f0b040',.28)
    P=[(900,186),(860,200,800,230,760,262),(716,420,700,640,690,800),(740,824,780,820,806,812),(790,900,780,960,776,1010),(880,1040,1040,1040,1144,1010),(1140,960,1130,900,1114,812),(1150,820,1190,824,1230,800),(1216,640,1204,420,1160,262),(1120,230,1060,200,1020,186),(990,226,930,226,900,186)]
    path(c,P);fill(c,'e4a830',1,8);c.save();path(c,P);c.clip();path(c,[(1000,180),(1040,460),(1010,1050),(1260,1050),(1260,200)]);fill(c,'a06a20',.85)
    for Q in([(806,812),(822,600),(812,430)],[(1114,812),(1098,600),(1108,430)],[(960,250),(966,600),(956,1030)],[(870,560),(880,760),(864,960)]):brush(c,Q,6,INK,.8)
    c.restore()
    for y in(420,560,700,840):el(c,936,y,15,15);fill(c,'5a3418',1,4)
    for q in(-1,1):path(c,[(960+q*8,226),(960+q*110,190),(960+q*150,330),(960+q*60,420)]);fill(c,'f0bc48' if q<0 else 'b87c28',1,6);rrect(c,960+q*118-56,700,112,24,6);fill(c,'8a5a1c',1,5)
def attic2(c):
    vg(c,0,0,W,H,[(0,'241a1c'),(1,'0e0a0e')])
    for i in range(12):
        x0=lerp(-300,W+300,i/12);x1=lerp(-300,W+300,(i+1)/12);path(c,[(960+(x0-960)*.35,0),(960+(x1-960)*.35,0),(x1,760),(x0,760)]);fill(c,'4a3428' if i%2 else '3c2a22',1,4)
    for x in(-1,1):path(c,[(960+x*60,-20),(960+x*130,-20),(960+x*620,800),(960+x*520,800)]);fill(c,'5e4230',1,7)
    c.rectangle(520,190,880,44);fill(c,'5e4230',1,7);c.rectangle(520,218,880,16);fill(c,'2a1a16')
    for i in range(24):   # two years of tally marks
        g=i//5;x=690+g*112+(i%5)*18
        if i%5<4:brush(c,[(x,196),(x+2,226)],4,'e8d0a0',.9)
        else:brush(c,[(x-82,222),(x-14,198)],4,'e8d0a0',.9)
    el(c,960,96,54,54);fill(c,'1a2444',1,9);brush(c,[(960,44),(960,148)],7,'2a1a16',1,1,1);brush(c,[(908,96),(1012,96)],7,'2a1a16',1,1,1);glow(c,960,96,170,'6a8ad0',.35)
    c.rectangle(0,760,W,320);fill(c,'33241e',1,7)
    for y in(840,930,1030):brush(c,[(0,y),(W,y)],5,'160e0e',.9,1,1)
def stash(c):
    """his things on the attic floor"""
    rrect(c,650,800,440,130,56);fill(c,'4a6a7a',1,7);rrect(c,650,800,130,130,50);fill(c,'d8ccb0',1,6)
    for x in(840,930,1010):brush(c,[(x,806),(x+8,866),(x-4,926)],5,INK,.7)
    for i,k in enumerate(('8a3a3a','3a6a5a','c89a3a')):c.rectangle(1120,890-i*26,110-i*10,24);fill(c,k,1,4)
    c.rectangle(1150,776,34,60);fill(c,'e8e0d0',1,4);brush(c,[(1167,776),(1174,730)],7,'4aa0c0')
def slatlight(c,a=.62,t=0,k='07050a'):
    """light comes up through the boards: dark bands over the picture"""
    c.save();c.identity_matrix()
    for i in range(-1,9):y=i*262+60+6*sin(t*.8);path(c,[(-20,y),(1100,y-70),(1100,y+62),(-20,y+132)]);fill(c,k,a)
    c.restore()
def kitchen(c):
    c.rectangle(0,0,W,H);fill(c,'4a3a30')
    for i in range(-2,22):
        for j in range(-2,14):c.rectangle(i*100,j*100,98,98);fill(c,'b8a07a' if (i+j)%2 else '7c5a46');
    c.rectangle(0,0,W,150);fill(c,'7a8a6a',1,8);c.rectangle(0,120,W,30);fill(c,'c8b890',1,5)
    for x in(690,810):el(c,x,64,42,42);fill(c,'2a2a30',1,6);el(c,x,64,24,24);line(c,6,'6a6a74')
    rrect(c,1010,20,210,86,18);fill(c,'aab4b8',1,6);rrect(c,1030,34,170,58,14);fill(c,'5a666c')
    glow(c,960,520,760,'ffd890',.55)
def table(c):
    el(c,972,476,268,262);fill(c,'120a0a',.45);el(c,960,450,262,256);fill(c,'a4683c',1,8);el(c,960,450,232,226);line(c,5,'7a4a2a')
    for i in range(5):brush(c,[(760+i*16,360+i*44),(960,350+i*44),(1160-i*16,362+i*44)],3,'7a4a2a',.6)
    el(c,846,356,58,58);fill(c,'e8e4d8',1,5);el(c,846,356,38,38);fill(c,'d0ccc0',1,3);el(c,1080,350,34,34);fill(c,'c84a3a',1,5);el(c,1080,350,24,24);fill(c,'3a1c14');path(c,[(1110,336),(1142,336),(1142,366),(1110,366)]);line(c,9,'c84a3a')
    glow(c,960,400,330,'fff0c0',.45)
def grin(c,q):
    sk,sd,sd2=IT['skin'];path(c,[(-50,104),(50,104),(52,152),(-46,152)]);fill(c,sk);w=lerp(30,82,q);u=lerp(0,30,q)
    P=[(-w,124-u),(-w*.55,136),(0,146),(w*.55,136),(w,124-u),(w*.55,146+u*.25),(0,158+u*.3),(-w*.55,146+u*.25)];smooth(c,P,k=1);fill(c,'1a0a10',1,5);c.save();smooth(c,P,k=1);c.clip();smooth(c,[(-w,118-u),(0,142),(w,118-u),(w*.6,143),(0,155),(-w*.6,143)]);fill(c,'d8ceb4');[brush(c,[(x,120),(x,170)],2.5,'5a4a48',1,1,1) for x in range(-70,80,14)];c.restore()
    for a in(-1,1):brush(c,[(a*(w+4),112-u),(a*(w+10),124-u),(a*(w+4),138-u)],4,sd2,.9)
def itback(c,t,tilt=0,face=0,mouth=0,lift=0,z=1):
    """the figure at the table, seen from straight above; face 0..1 = it looks up"""
    y=726
    for q in(-1,1):   # arms on the table, long hands
        path(c,[(960+q*150,y+6),(960+q*196,y-60,960+q*176,y-150,960+q*120,y-190),(960+q*78,y-170),(960+q*100,y-110,960+q*96,y-60,960+q*70,y-16)]);fill(c,'e4a830' if q<0 else 'a87020',1,7)
        tap=5*max(0,sin(t*6+q))
        for i in range(5):
            a=-pi/2-q*(.0+.17*(i-2.6));L=112+(18 if i in(1,2,3) else -14)-(38 if i==4 else 0);x0,y0=960+q*100+(i-2)*9*-q,y-206;P=[(x0,y0),(x0+cos(a)*L*.55,y0+sin(a)*L*.55-tap),(x0+cos(a)*L-q*4,y0+sin(a)*L)]
            brush(c,P,23,INK,1,.9,.5);brush(c,P,15,IT['skin'][0 if q<0 else 1],1,.9,.5)
        el(c,960+q*100,y-196,36,30);fill(c,IT['skin'][0 if q<0 else 1],1,6)
    P=[(960-232,y+30),(960-214,y-74,960-90,y-96,960,y-90),(960+90,y-96,960+214,y-74,960+232,y+30),(960+236,y+120,960+120,y+176,960,y+176),(960-120,y+176,960-236,y+120,960-232,y+30)]
    path(c,P);fill(c,'e4a830',1,8);c.save();path(c,P);c.clip();path(c,[(1010,y-120),(1060,y),(1020,y+200),(1260,y+200),(1260,y-120)]);fill(c,'a06a20',.85);brush(c,[(960,y+60),(964,y+176)],6,INK,.8,1,1);brush(c,[(780,y-30),(800,y+50),(790,y+130)],6,INK,.7);brush(c,[(1140,y-30),(1120,y+50),(1130,y+130)],6,INK,.7);c.restore()
    path(c,[(860,y-60),(900,y-116,1020,y-116,1060,y-60),(1080,y+30,1010,y+64,960,y+64),(910,y+64,840,y+30,860,y-60)]);fill(c,'f0bc48',1,6)
    if face<.5:
        c.save();c.translate(960,y-24);c.rotate(tilt);c.scale(1,1-.25*face*2)
        P=[(-4,-122),(80,-124,118,-60,114,10),(112,84,60,108,0,108),(-60,108,-112,84,-114,10),(-118,-60,-80,-124,-4,-122)];path(c,P);fill(c,SHE['hk'],1,7);c.save();path(c,P);c.clip();path(c,[(30,-130),(70,-40),(40,110),(140,110),(140,-130)]);fill(c,SHE['hs'],.9)
        for i in range(8):a=i*pi/4+.3;brush(c,[(10*cos(a),-20+10*sin(a)),(62*cos(a+.15),-16+62*sin(a+.15)),(104*cos(a+.1),-6+104*sin(a+.1))],7 if i%2 else 4,SHE['hl'] if i%2 else INK,.7,.1,.1)
        brush(c,[(-6,-118),(2,-60),(0,-14)],6,SHE['skin'][1],.9);c.restore();c.restore()
    else:
        q=(face-.5)*2;c.save();c.translate(960,y-26);c.rotate(tilt);c.scale(.80,.80*lerp(.55,1,q));act(c,IT,0,0,1,1.,look=(0,-.05),wide=1.5,brow=-.2,body=0,bl=0,smile=0,mouth=0);grin(c,q);c.restore()
def beams(c,gap=0,blur_=0):
    """the attic hatch: thick boards close to the eye, 'gap' slides them apart"""
    for i,y in enumerate((-60,225,528,885,1150)):
        o=(y-560)*gap*.9+(0 if y!=560 else 0);h=78 if i!=2 else 40;yy=y+o
        c.rectangle(0,yy,W,h);fill(c,'22161a',1,10);c.rectangle(0,yy+h-16,W,16);fill(c,'7a5230',.9)
        for x in(700,1010,1230):brush(c,[(x,yy+20),(x+90,yy+30),(x+200,yy+22)],4,'0e080a',.8)
def screen(c):
    c.rectangle(0,0,W,H);fill(c,'0a1220');c.rectangle(610,40,700,1000);fill(c,'0e2236',1,10);c.save();c.rectangle(610,40,700,1000);c.clip()
    c.rectangle(610,40,700,96);fill(c,'c03a34');txt(c,'INCOMING 911 CALL',960,106,52,'ffffff')
    c.rectangle(640,330,640,500);fill(c,'183a4a',1,5);c.save();c.rectangle(640,330,640,500);c.clip()
    for a in((600,480,1320,400),(600,700,1320,640),(760,300,800,860),(1060,300,1130,860)):brush(c,[a[:2],a[2:]],34,'3a6a7a',1,1,1)
    r=random.Random(8)
    for x in(670,700,860,930,1000,1170,1230):
        for y in(360,540,590,740,790):rrect(c,x,y+r.uniform(-6,6),44,34,4);fill(c,'2a5262',1,3)
    c.restore();c.restore();glow(c,960,560,700,'3aa8e0',.16)
def hhouse(c):
    vg(c,0,0,W,H,[(0,'0a0e24'),(.7,'2a2f56'),(1,'1a1c34')]);r=random.Random(6)
    for i in range(50):el(c,r.uniform(0,W),r.uniform(0,420),1.8,1.8);fill(c,'dfe6ff',.7)
    for x in(560,1370):
        c.rectangle(x-14,430,28,430);fill(c,'14121e',1,5)
        for i in range(9):a=-pi/2+(i-4)*.27;brush(c,[(x,520),(x+cos(a)*110,520+sin(a)*130),(x+cos(a+.12)*200,520+sin(a+.12)*230)],15,'14121e',1,1,.1)
    c.rectangle(720,420,480,450);fill(c,'5e6a86',1,8);c.rectangle(1050,420,150,450);fill(c,'3c4560');[brush(c,[(720,y),(1200,y)],3,'2c3450',.7,1,1) for y in range(456,860,34)]
    path(c,[(676,430),(960,130),(1244,430)]);fill(c,'463450',1,9);path(c,[(960,130),(1244,430),(1090,430)]);fill(c,'2c2036');path(c,[(676,430),(960,130),(1244,430)]);line(c,9)
    el(c,960,320,44,44);fill(c,'0c0c16',1,9)
    for x,y,w,h in((764,480,100,110),(1010,480,100,110),(764,660,130,120)):c.rectangle(x,y,w,h);fill(c,'121626',1,9);brush(c,[(x+w/2,y),(x+w/2,y+h)],6,'c8c4d0',1,1,1);c.rectangle(x-8,y+h,w+16,12);fill(c,'c8c4d0',1,4)
    c.rectangle(994,650,120,220);fill(c,'7a2c34',1,8);el(c,1094,764,8,8);fill(c,'e8c050',1,3);txt(c,'14',1054,704,40,'f4e4b0')
    c.rectangle(0,868,W,220);fill(c,'1c2238',1,7);path(c,[(980,870),(1130,870),(1300,1080),(900,1080)]);fill(c,'4a5270',.7)
def pcar(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);b=int(t*5)%2
    P=[(-270,0),(-276,-66,-240,-88,-160,-96),(-110,-154,-60,-166,30,-166),(110,-166,150,-140,190,-98),(250,-92,272,-66,268,0)];path(c,P);fill(c,'e4e8f0',1,6);path(c,[(-272,-46),(270,-46),(268,0),(-270,0)]);fill(c,'2a3a66',1,4)
    path(c,[(-132,-98),(-88,-144,-60,-150,-12,-150),(-12,-98)]);fill(c,'1c2a40',1,5);path(c,[(6,-98),(6,-150),(90,-150,130,-130,160,-98)]);fill(c,'1c2a40',1,5)
    for q in(-160,160):el(c,q,2,50,50);fill(c,'11131f',1,5);el(c,q,2,24,24);fill(c,'9aa2b8',1,4)
    c.rectangle(-64,-192,60,28);fill(c,'ff3a3a' if b else '6a1a22',1,5);c.rectangle(-4,-192,60,28);fill(c,'3a7aff' if not b else '1a2a6a',1,5);glow(c,-34 if b else 26,-180,520,'ff3a3a' if b else '3a7aff',.6);c.restore()
def ph(c,x,y,s,t,rot=0,shake=0):
    c.save();c.translate(x+shake*4*sin(t*70),y);c.rotate(rot);c.scale(s,s);rrect(c,-190,-380,380,760,54);fill(c,'0a0c12',1,9);rrect(c,-168,-356,336,712,38);fill(c,'16324a');glow(c,0,-90,240,'f0b040',.35)
    txt(c,'Incoming call',0,-250,36,'b8d4e8');txt(c,'Home',0,-160,92,'ffffff')
    path(c,[(-76,40),(0,-40),(76,40),(54,40),(54,116),(-54,116),(-54,40)]);fill(c,'f0c050',1,6);c.rectangle(-16,66,32,50);fill(c,'8a4a24',1,4)
    for q,k in((-1,'e04040'),(1,'3ac060')):el(c,q*92,250,46,46);fill(c,k,1,5);brush(c,[(q*92-20,256),(q*92,242),(q*92+20,256)],11,'ffffff',1,.9,.9)
    c.restore()
def ui(c,x,y,w,rows,a=1,k='c03a34'):
    rrect(c,x-w/2,y,w,40+len(rows)*58,18);fill(c,'081424',.88*a,5);rrect(c,x-w/2,y,16,40+len(rows)*58,8);fill(c,k,a)
    for i,(s,z,q) in enumerate(rows):txt(c,s,x+8,y+62+i*58,z,q,a=a)
# ---------- shots
def her(c,t,x=960,y=430,s=1.15,bg='cc',bl=7,z=1,rim='58c8f0',tint=None,p=SHE,**k):
    bgp(c,bg,bl);act(c,p,x,y,s,t,rim=rim,**k);glow(c,960,1080,620,'48b8f0',.32)
def S_hook(c,t,u,d):
    cam(c,1.02+.03*u,960,480);her(c,t,960,440,1.12,look=(lerp(0,-.1,u),.55),wide=.4,brow=-.5,mouth=.75*tk('n1a',t),bl=0)
    b=.65+.35*sin(t*9);c.translate(0,48);c.rectangle(600,790,720,300);fill(c,'0a1220',1,9);c.rectangle(640,812,640,84);fill(c,'c03a34',b);txt(c,'INCOMING 911 CALL',960,872,50,'ffffff');txt(c,'14 Alder Lane',960,962,56,'ffd23a');c.translate(0,-48);vig(c,.4)
def S_screen(c,t,u,d):
    cam(c,1.0+.05*u,960,520);bgp(c,'screen');q=(t*1.3)%1;el(c,790,660,20+120*q,20+120*q);line(c,8*(1-q)+1,'ff5a4a',1-q);path(c,[(790,676),(755,620,765,586,790,586),(815,586,825,620,790,676)]);fill(c,'ff5a4a',1,6);el(c,790,618,10,10);fill(c,'ffffff')
    n=int(cl(u/.5)*14);txt(c,'CALLER LOCATION',960,204,38,'7ac8e8');txt(c,'14 Alder Lane'[:n],960,280,72,'ffffff')
    # her own house key, same address on the tag
    a=ss(u,.75,1.15);c.save();c.translate(1052,lerp(1250,640,a));c.rotate(-.16+.03*sin(t*3));el(c,0,-86,44,44);line(c,14,INK);el(c,0,-86,44,44);line(c,8,'d8b050')
    c.save();c.translate(-34,-40);c.rotate(.5);c.rectangle(-9,0,18,170);fill(c,'d8b050',1,5);[(c.rectangle(9,110+i*22,20,12),fill(c,'d8b050',1,4)) for i in range(3)];el(c,0,-6,34,34);fill(c,'d8b050',1,5);el(c,0,-12,11,11);fill(c,'0e2236',1,4);c.restore()
    rrect(c,-76,-46,220,150,20);fill(c,'e4a830',1,7);el(c,-48,-22,9,9);fill(c,'0e2236',1,4);txt(c,'14 Alder',36,30,44,INK);txt(c,'Lane',36,76,44,INK);c.restore();vig(c,.4)
def him(z=1.5,look=(0,0),look2=None,say=None,sw=.6,wide=.3,brow=-.7,x=960,y=440,turn=0,dk=.62,mouth=0,phone_=1,finger=0,tilt=0):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.3) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));cam(c,1.02+.025*u,960,500);bgp(c,'attic2',7);glow(c,960,1100,900,'ffb850',.5);act(c,CAL,x+1.5*sin(t*31),y,z,t,look=l,wide=wide,brow=brow,turn=turn,mouth=(.8*tk(say,t) if say else mouth),o=1,tilt=tilt)
        if phone_:c.save();c.translate(x+190*z*.72,y+92);c.rotate(.22);rrect(c,-34,-150,68,250,18);fill(c,'20242e',1,6);glow(c,-30,-60,150,'8ad0ff',.4);[ (rrect(c,-60,-60+i*38,104,32,16),fill(c,CAL['skin'][0 if i<2 else 1],1,5)) for i in range(4)];path(c,[(-40,100),(60,90),(150,600),(-60,600)]);fill(c,CAL['cloth'][1],1,6);c.restore()
        slatlight(c,dk,t);vig(c,.7)
    return f
def S_alone(c,t,u,d):
    k=EN['n2'];g=ss(t,k+.05,k+.3);cam(c,1.12+.03*u,960,470);her(c,t,look=(lerp(-.5,0,g),lerp(.5,.05,g)),wide=.3+.3*g,brow=-.5,mouth=.9*tk('he1',t),turn=-.12*(1-g));vig(c,.45)
def S_attic(c,t,u,d):
    cam(c,1.03+.03*u,960,560);bgp(c,'attic2');stash(c);glow(c,960,1000,620,'ffb850',.35)
    # he sits hunched under the roof, light between the boards
    c.save();c.translate(1010,560);act(c,CAL,0,0,.52,t,look=(-.3,.9),wide=.3,brow=-.7,mouth=.6*tk('ca2',t),o=1);c.restore();c.save();c.translate(1108,612);c.rotate(.2);rrect(c,-16,-62,32,110,8);fill(c,'20242e',1,4);[(rrect(c,-28,-20+i*17,48,15,7),fill(c,CAL['skin'][0],1,3.5)) for i in range(4)];c.restore()
    for x,q in((925,0),(1085,1)):path(c,[(x-74,900),(x-70,800),(x-62,722,x-30,700,x,700),(x+34,700,x+62,722,x+70,800),(x+76,900)]);fill(c,'44566a' if not q else '2c3a4c',1,7);brush(c,[(x-30,730),(x-8,790),(x-20,870)],5,INK,.8)
    for x in(890,1050):path(c,[(x-40,900),(x-36,868),(x+60,866),(x+86,892),(x+84,906),(x-40,908)]);fill(c,'2a2220',1,6)
    for y in(838,928,1028):glow(c,960,y,560,'ffc060',.55,.05)
    vig(c,.72)
def S_he2(c,t,u,d):
    cam(c,1.1+.02*u,960,470);her(c,t,look=(-.35,-.6),turn=-.3,wide=.35,brow=.35,mouth=.9*tk('he2',t));vig(c,.45)
def S_stash(c,t,u,d):
    q=ss(u,.1,d);cam(c,1.55,lerp(860,1060,q),lerp(300,840,ss(u,d*.33,d*.62)));bgp(c,'attic2');stash(c);glow(c,960,1000,620,'ffb850',.4)
    for y in(838,928,1028):glow(c,960,y,560,'ffc060',.5,.05)
    vig(c,.6)
def S_cold(c,t,u,d):
    k=VO['he3'];g=ss(t,k-.3,k);cam(c,1.1+.09*u,960,460);her(c,t,look=(0,lerp(.6,0,g)),wide=.5+.6*g,brow=-.6-.3*g,mouth=.8*tk('he3',t),bl=0,s=1.2);dim(c,'0a1838',.14);vig(c,.65)
def kit(say=None,z0=1.05,dz=.03,cy=560,tilt=0,jerk=0,face=None,phone_=0,gap=0):
    def f(c,t,u,d):
        if face:q=ss(u,face[0],face[1])
        else:q=0
        m=tk(say,t) if say else 0;cam(c,z0+dz*u+(.75*ss(u,face[1]-.1,d) if face else 0),960,lerp(cy,690,ss(u,face[0],d)) if face else cy,(3*sin(t*50)*q if face else 0));bgp(c,'kitchen');table(c)
        tl=tilt+(jerk*(.22*round(sin(t*7.3)*1.6)/1.6)*(m>.12) if jerk else .02*sin(t*1.1));itback(c,t if not face else 0,tl*(1-q),q,0);dim(c,'140a10',.18);beams(c,gap+(.55*ss(u,face[0],d) if face else 0))
        if phone_:
            a=ss(u,.1,.8);c.save();c.translate(1080,lerp(-420,130,a)+4*sin(t*9));c.rotate(2.86);path(c,[(-60,100),(60,100),(130,800),(-110,800)]);fill(c,CAL['cloth'][0],1,8);rrect(c,-50,-230,100,360,26);fill(c,'20242e',1,8);rrect(c,-36,-210,72,120,10);fill(c,'7ac8f0');glow(c,0,-150,200,'8ad0ff',.45);[(rrect(c,-78,-60+i*48,146,42,20),fill(c,CAL['skin'][0 if i<3 else 1],1,6)) for i in range(4)];c.restore()
            for i in range(3):r=((t*.9+i/3)%1);c.new_path();c.arc(1010,560,60+r*260,pi*1.15,pi*1.85);line(c,9*(1-r)+1,'ffe8b0',.7*(1-r)) if say else c.new_path()
        vig(c,.6)
    return f
def S_coat(c,t,u,d):
    q=ss(u,.0,.35);cam(c,lerp(1.25,1.08,q)+.02*u,960,lerp(420,540,q));bgp(c,'coatchair');back_(c,t);vig(c,.5)
def back_(c,t):pass
def S_look(c,t,u,d):
    g=ss(u,.35,.55);cam(c,1.12,960,470);her(c,t,look=(lerp(0,1.15,g),lerp(.4,.0,g)),turn=.5*g,wide=.9,brow=-.8,bl=0);vig(c,.5)
def S_what(c,t,u,d):cam(c,1.2+.04*u,960,470);her(c,t,look=(0,.1),wide=.7,brow=-.7,mouth=.8*tk('he4',t),bl=0);vig(c,.55)
def S_hear(c,t,u,d):
    m=tk('en2',t);cam(c,1.25+.05*u,960,470,1.5*sin(t*40)*(m>.2));her(c,t,look=(.0,0),wide=1.25,brow=-1,mouth=.12,bl=0,s=1.2)
    c.save();c.identity_matrix();y0=1290
    for i in range(41):h=8+150*m*abs(sin(i*1.7+t*9))*(1-abs(i-20)/22);c.rectangle(140+i*20,y0-h/2,11,h);fill(c,'ffd23a',.95)
    c.restore();vig(c,.6)
def S_out(c,t,u,d):cam(c,1.22+.05*u,960,470,3*sin(t*44)*ss(u,.05,.2));her(c,t,look=(0,.05),wide=1,brow=-.6,mouth=1.1*tk('he5',t),bl=0,s=1.2);vig(c,.5)
def S_ended(c,t,u,d):
    cam(c,1.05,960,540);c.rectangle(0,0,W,H);fill(c,'060a14');c.rectangle(610,300,700,420);fill(c,'0e1a2a',1,10);txt(c,'CALL ENDED',960,500,88,'ff5a4a',a=1 if int(u*4)%2==0 else .55);txt(c,'14 Alder Lane',960,600,54,'8aa8c0');vig(c,.6)
def S_police(c,t,u,d):
    k=VO['n5'];on=1-ss(t,EN['n5']-.25,EN['n5']-.2);cam(c,1.03+.05*u,960,600);bgp(c,'hhouse');b=int(t*5)%2
    if on>0:el(c,960,320,38,38);fill(c,'ffc860',on);brush(c,[(960,280),(960,360)],6,'3a2a2a',1,1,1);brush(c,[(920,320),(1000,320)],6,'3a2a2a',1,1,1);glow(c,960,320,170,'ffc860',.6*on)
    for i,(x,y,w,h) in enumerate(((764,480,100,110),(1010,480,100,110),(764,660,130,120))):   # torches move inside
        c.save();c.rectangle(x,y,w,h);c.clip();glow(c,x+w/2+w*.5*sin(t*1.9+i*2),y+h*.5,70,'e8f4ff',.9);c.restore();brush(c,[(x+w/2,y),(x+w/2,y+h)],6,'c8c4d0',1,1,1)
    c.save();c.rectangle(676,130,570,740);c.clip();glow(c,700 if b else 1200,800,640,'ff3a3a' if b else '3a6aff',.38);c.restore()
    fig(c,1130,900,190,'1c2844','141a2c',hat='141a2c',t=t*.6,walk=0);pcar(c,815,975,.60,t);vig(c,.5)
def S_six(c,t,u,d):
    cam(c,1.03+.02*u,960,500);bgp(c,'cc',5);vg(c,0,0,W,H,[(0,'ffb070',.30),(1,'ff9060',.12)]);rrect(c,770,100,380,120,16);fill(c,'0a0e16',1,8);txt(c,'6:00 AM',960,186,76,'ff6a4a')
    g=ss(t,VO['n6']+1.6,VO['n6']+1.9);act(c,SHEC,960,500,1.0,t,look=(0,lerp(0,1.1,g)),brow=-.5,lid=.12,rim='ffc090');glow(c,960,1100,460,'8ad0ff',.75*g);vig(c,.45)
def S_phone(c,t,u,d):
    cam(c,1.02+.05*u,960,520);c.rectangle(0,0,W,H);fill(c,'0e1424');bgp(c,'cc',12);dim(c,'060a18',.5);glow(c,960,520,700,'6ac0f0',.4);ph(c,960,440,1.05,t,-.05,1 if int(t*2.2)%2 else 0)
    for q,P in((1,[(1150,600),(1210,560,1250,600,1230,680),(1220,800,1330,900,1360,1090),(1100,1090),(1120,900,1140,760,1150,600)]),):path(c,P);fill(c,SHE['skin'][0],1,7)
    path(c,[(1040,1000),(1420,900),(1500,1090),(1040,1090)]);fill(c,'e4a830',1,8);vig(c,.5)
def S_end(c,t,u,d):
    k='en3';w=ss(t,VO[k]+.25,VO[k]+1.0);cam(c,1.1+.055*u,960,470);bgp(c,'cc',14);dim(c,'04060f',.72);glow(c,960,1000,700,'8ad0ff',.75);act(c,SHEC,960,430,1.2,t,look=(0,lerp(.7,.02,ss(t,EN[k]-.3,EN[k]))),wide=1.2*w,brow=-1*w,mouth=.10*w,bl=0,rim='8ad8ff')
    vig(c,.7);a=ss(t,EN[k]+.15,EN[k]+.4)
    c.save();c.identity_matrix();c.rectangle(0,1310,OW,230);fill(c,'04060f',.7*a);txt(c,'WOULD YOU',540,1400,92,'ffffff',a=a);txt(c,'GO HOME?',540,1500,100,'ffd23a',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in M.__dict__:M.__dict__[k]=v
M.COL.update({'ca':(1,.80,.45),'cb':(1,.80,.45),'he':(.62,.90,1),'en':(1,.52,.48)})
M.build([(S_hook,[(.1,'n1a')],.05),(S_screen,[(.05,'n1b')],.35),
(him(1.45,(-.5,.5),(0,.1),'ca1',.8),[(.25,'ca1')],.25),
(S_alone,[(.1,'n2'),(.2,'he1')],.2),
(S_attic,[(.2,'ca2')],.35),
(S_he2,[(.05,'he2')],.3),
(S_stash,[(.15,'ca3')],.15),
(him(1.6,(0,0),None,'ca4',brow=-1.1,wide=.15,tilt=.06,dk=.5),[(.05,'ca4')],.3),
(S_cold,[(.05,'n3'),(.25,'he3')],.3),
(him(1.5,(.3,.2),(-.2,1.1),'ca5',1.4,wide=.5,turn=.15),[(.15,'ca5')],.3),
(kit(z0=1.0,dz=.03,cy=540),[(.25,'ca6')],.2),
(S_look,[],.75),(S_coat,[],1.05),
(kit(z0=1.25,dz=.03,cy=620),[(.1,'ca7')],.25),
(S_what,[(.05,'he4')],.25),
(kit(z0=1.02,dz=.03,cy=540,phone_=1),[(.1,'n4')],.35),
(kit('en1',1.4,.03,640,jerk=1),[(.15,'en1')],.35),
(S_hear,[(.15,'en2')],.35),
(him(1.6,(-.1,1.1),(0,.0),'ca8',.5,wide=.9),[(.1,'ca8')],.15),
(S_out,[(.05,'he5')],.2),
(him(1.7,(0,.9),None,'ca9',wide=1.,dk=.7),[(.1,'ca9')],.9),
(kit(z0=1.15,dz=.02,cy=620,face=(.75,1.25)),[(.15,'cb1')],1.15),
(S_ended,[],1.1),
(S_police,[(.2,'n5')],.85),
(S_six,[(.2,'n6')],.1),(S_phone,[(.15,'n7')],.45),
(S_end,[(.2,'en3')],1.9)])
if __name__=='__main__':M.main()
