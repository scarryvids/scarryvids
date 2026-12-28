"""Vertical Short: They Paid Me for a Fire That Hadn't Happened (2026-12-28 morning). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,cast,tuk
from tuk import *
_h=cast.hair
exec(open('bob.py').read())
HE=dict(skin=('a06c4c','704634','4c2c26'),iris='2c1a12',hair='curly',hk='3a3234',hl='8a8284',hs='201a1e',cloth=('d8a03a','94641e','f2c46c'),jaw=1.02,neck=1.08,glas=1,beard=1,age=.4)
HEC={**HE,'coat':('5a4a6a','382c48')}
WI=dict(skin=('c88a62','925e46','683e34'),iris='3a2416',hair='bun',hk='2a1a1e',hl='6a4a4c',hs='160e14',cloth=('3f9a94','25625f','74c4bc'),coat=('58b0a8','2f7672'),fem=1,jaw=.9,cw=.95,neck=.82,sw=.8,lip='b0504e')
AG=dict(skin=('f0c8a8','bc8c80','845a5c'),iris='4a7a6a',hair='bun',hk='d8a648',hl='f6d88a',hs='96682a',cloth=('b85a7a','783650','dc86a2'),fem=1,jaw=.88,cw=.95,neck=.8,sw=.78,lip='b84a58',bob=1,head=1)
AMB='ffb43a'
# ---------- the clock: it is on screen in every shot, always later
def chip(c,s,k=AMB,sc=1,blink_=1,t=0):
    c.save();c.identity_matrix();c.translate(540,196);c.scale(sc,sc);rrect(c,-206,-62,412,124,24);fill(c,INK,.45);rrect(c,-210,-70,412,124,24);fill(c,'16101a',1,8);rrect(c,-194,-54,380,92,14);fill(c,'2a1210' if k!=AMB else '241810');txt(c,s,-4,24,72,k);c.restore()
def clk(s,f,k=AMB):
    def g(c,t,u,d):
        f(c,t,u,d);chip(c,s(t,u) if callable(s) else s,k,1+.10*math.exp(-u*7),t=t)
    return g
# ---------- props
def caricon(c,x,y,s,k='2a5a8a'):
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(-60,14),(-60,-8),(-52,-16,-40,-18,-30,-20),(-18,-40,-10,-42,6,-42),(26,-42,30,-34,40,-20),(56,-16,62,-10,62,14)]);fill(c,k);path(c,[(-20,-20),(-12,-34),(2,-34),(2,-20)]);fill(c,'fff8e8');path(c,[(8,-20),(8,-34),(22,-34),(30,-20)]);fill(c,'fff8e8')
    for q in(-32,34):el(c,q,14,14,14);fill(c,k);el(c,q,14,6,6);fill(c,'fff8e8')
    c.restore()
def letter(c,x,y,s,r=0,hl=0,stamp=1):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.rectangle(-222,-300,460,640);fill(c,INK,.35);c.rectangle(-230,-316,460,640);fill(c,'fffaec',1,7);path(c,[(120,-316),(230,-316),(230,324),(20,324)]);fill(c,'d8c8b0',.35)
    path(c,[(-196,-256),(-174,-284),(-152,-256),(-158,-256),(-158,-236),(-190,-236),(-190,-256)]);fill(c,'2a5a8a');txt(c,'LARKFIELD INSURANCE',-140,-244,24,'2a5a8a',0);caricon(c,186,-250,.42);c.rectangle(-200,-222,400,5);fill(c,'2a5a8a')
    txt(c,'CLAIM: FIRE',0,-150,56,INK);txt(c,'$200,000',0,-58,86,'2a7a4a')
    if stamp:
        c.save();c.translate(0,16);c.rotate(-.07);rrect(c,-110,-32,220,70,12);line(c,8,'d03a2c');txt(c,'PAID',0,24,60,'d03a2c');c.restore()
    if hl:c.rectangle(-196,196,392*hl,86);fill(c,'ffd23a',.85)
    txt(c,'We are sorry for your loss.',0,126,30,INK);txt(c,'12 Hill Street',0,170,28,'6a5a5a');txt(c,'TONIGHT, 11:40 PM',0,254,42,'c03024' if hl else INK);c.restore()
def cat(c,x,y,s,t,k=('e88a3a','a8541e','fbd8a4')):
    c.save();c.translate(x,y);c.scale(s,s);smooth(c,[(-150,60),(-120,-10),(0,-40),(120,-10),(160,80),(150,260),(0,300),(-150,260)]);fill(c,k[0],1,7);smooth(c,[(-50,40),(0,20),(50,40),(60,200),(0,250),(-60,200)]);fill(c,k[2])
    tw=6*sin(t*5)*(sin(t*1.3)>.4)
    for q in(-1,1):path(c,[(q*28,-140),(q*(94+tw*.3),-214),(q*112,-92)]);fill(c,k[0] if q<0 else k[1],1,7);path(c,[(q*48,-136),(q*86,-184),(q*96,-108)]);fill(c,'f0a0a0')
    smooth(c,[(0,-150),(-80,-138),(-124,-70),(-112,0),(-60,40),(0,48),(60,40),(112,0),(124,-70),(80,-138)]);fill(c,k[0],1,7)
    for a in([(-22,-146),(-18,-120),(-20,-100)],[(0,-150),(0,-118),(0,-92)],[(22,-146),(18,-120),(20,-100)]):brush(c,a,9,k[1])
    smooth(c,[(-46,6),(0,-20),(46,6),(30,38),(0,44),(-30,38)]);fill(c,k[2])
    for q in(-1,1):   # half-closed, offended
        el(c,q*52,-48,30,24);fill(c,'d8e05a',1,5);el(c,q*52,-46,8,20);fill(c,'0c0810');path(c,[(q*18,-84),(q*90,-84),(q*90,-66),(q*18,-50)]);fill(c,k[0]);brush(c,[(q*18,-50),(q*52,-60),(q*88,-68)],8,INK,1,.6,.3)
        for j in(-1,0,1):brush(c,[(q*50,10+j*8),(q*150,2+j*20)],3,'fff4e0',.9,.6,.1)
    path(c,[(-12,-8),(12,-8),(0,8)]);fill(c,'e06a7a',1,4);brush(c,[(-24,28),(0,16),(24,28)],5,INK,1,.3,.3);c.restore()
def aphone(c,x,y,z,p,q=1):
    """phone at the ear"""
    c.save();c.translate(x+q*150*z,y+60*z);c.rotate(q*.2);path(c,[(-44*z,60*z),(56*z,60*z),(130*z,600*z),(-70*z,600*z)]);fill(c,p['cloth'][1],1,6);rrect(c,-30*z,-130*z,60*z,220*z,16*z);fill(c,'20242e',1,6);[(rrect(c,-56*z,(-46+i*34)*z,94*z,30*z,15*z),fill(c,p['skin'][0 if i<2 else 1],1,5)) for i in range(4)];c.restore()
# ---------- places
def kitch(c):
    vg(c,0,0,W,H,[(0,'9ad0b4'),(1,'5c9a8a')])
    for x in range(0,W,80):
        for y in range(380,720,80):c.rectangle(x,y,76,76);fill(c,'d8ecd8' if (x//80+y//80)%2 else 'b8dcc8')
    c.rectangle(690,60,250,270);fill(c,'fff4e0',1,8);vg(c,706,76,218,238,[(0,'7a5aa8'),(.6,'f08a6a'),(1,'ffc870')]);c.rectangle(808,76,14,238);fill(c,'fff4e0',1,4)
    for q in(-1,1):path(c,[(815+q*150,46),(815+q*50,46),(815+q*90,180,815+q*110,240,815+q*150,344)]);fill(c,'e8604a' if q<0 else 'b84034',1,6)
    c.rectangle(1010,250,300,20);fill(c,'8a5a3a',1,5)
    for i,k in enumerate(('e8604a','f0c040','4a7ab0','fff4e0')):rrect(c,1024+i*64,176,50,74,10);fill(c,k,1,5);c.rectangle(1028+i*64,164,42,16);fill(c,'8a5a3a',1,4)
    c.rectangle(0,700,W,400);fill(c,'c8784a',1,8);c.rectangle(0,700,W,26);fill(c,'f0a870');glow(c,960,100,900,'ffe0a0',.35)
def table_(c):
    vg(c,0,0,W,H,[(0,'d08850'),(1,'8a4a30')]);[brush(c,[(0,y),(700,y+10*sin(y)),(W,y+6)],5,'8a4e2e',.6,1,1) for y in range(40,H,110)]
    el(c,712,190,92,92);fill(c,'fff4e0',1,6);el(c,712,190,64,64);fill(c,'5a2c1c',1,5);path(c,[(1130,40),(1300,20),(1320,170),(1150,180)]);fill(c,'e8604a',1,6)
def offi(c):
    vg(c,0,0,W,H,[(0,'e8c8a0'),(1,'b08468')])
    c.rectangle(690,40,540,330);fill(c,'fff4e0',1,8);vg(c,708,58,504,294,[(0,'2c2a5a'),(1,'c86a7a')]);r=random.Random(4)
    for i in range(9):
        x=712+i*56;h=r.uniform(90,220);c.rectangle(x,352-h,52,h);fill(c,'2a2444',1,3);[(c.rectangle(x+8+(j%2)*20,362-h+(j//2)*26,11,14),fill(c,'ffd070',.9)) for j in range(int(h/14)) if r.random()<.5 and 362-h+(j//2)*26<334]
    c.rectangle(0,620,W,480);fill(c,'9a6a5a',1,8);[(c.rectangle(x,470,190,150),fill(c,'6a5a7a',1,6),c.rectangle(x+14,484,162,120),fill(c,'a8d8e8')) for x in(560,1210)]
HW=[(764,390,104,120),(1052,390,104,120),(764,574,104,120),(1052,574,104,120)]
def ho(c):
    vg(c,0,0,W,H,[(0,'2a1c50'),(.45,'6a3a78'),(.75,'c86a7a'),(1,'3a2a4a')]);r=random.Random(3)
    for i in range(60):el(c,r.uniform(560,1360),r.uniform(0,260),1.9,1.9);fill(c,'ffe8f0',r.uniform(.3,.9))
    for x,s in((640,1),(1290,1.15)):
        c.rectangle(x-12,520,24,250);fill(c,'2a1a34',1,5)
        for i in range(8):a=i*pi/4;el(c,x+62*cos(a)*s,440+76*sin(a)*s,60*s,58*s);fill(c,'2e2450' if i%2 else '382a5c')
    c.rectangle(720,340,480,420);fill(c,'b8503c',1,8);c.rectangle(1080,340,120,420);fill(c,'7c3034')
    for y in range(356,756,20):
        for x in range(724+(y//20%2)*22,1190,44):c.rectangle(x,y,40,16);col(c,'d86a4c' if x<1080 else '94403c',.35);c.fill()
    path(c,[(676,346),(960,120),(1244,346)]);fill(c,'4a3a5c',1,9);path(c,[(960,120),(1244,346),(1090,346)]);fill(c,'2e2440');path(c,[(676,346),(960,120),(1244,346)]);line(c,9);c.rectangle(1080,110,60,130);fill(c,'94403c',1,7);c.rectangle(1070,96,80,22);fill(c,'5a4a6c',1,6)
    el(c,960,260,42,42);fill(c,'1c1630',1,8)
    for x,y,w,h in HW:c.rectangle(x-8,y-8,w+16,h+16);fill(c,'fff0dc',1,6);c.rectangle(x,y,w,h);fill(c,'1c1a34',1,4)
    path(c,[(872,560),(960,510),(1048,560)]);fill(c,'fff0dc',1,7);c.rectangle(896,560,128,200);fill(c,'fff0dc',1,7);c.rectangle(910,574,100,186);fill(c,'2f6a7a',1,5);el(c,996,672,7,7);fill(c,'f0c040',1,3);txt(c,'12',960,632,50,'ffe8b0')
    c.rectangle(0,760,W,330);fill(c,'3a5a4a',1,7);path(c,[(906,760),(1014,760),(1120,1090),(800,1090)]);fill(c,'9a8aa0',1,5)
def hlights(c,on,at=1):
    for i,(x,y,w,h) in enumerate(HW):
        a=on[i]
        if a>0:
            c.rectangle(x,y,w,h);fill(c,'ffd070',a);path(c,[(x,y),(x+26,y),(x+12,y+h),(x,y+h)]);fill(c,'f08a4a',.8*a);path(c,[(x+w,y),(x+w-26,y),(x+w-12,y+h),(x+w,y+h)]);fill(c,'f08a4a',.8*a);glow(c,x+w/2,y+h/2,190,'ffc860',.55*a)
        brush(c,[(x+w/2,y),(x+w/2,y+h)],7,'fff0dc',1,1,1);brush(c,[(x,y+h/2),(x+w,y+h/2)],7,'fff0dc',1,1,1)
    if on[4]>0:el(c,960,260,38,38);fill(c,'ffd070',on[4]);glow(c,960,260,170,'ffc860',.55*on[4])
    brush(c,[(960,220),(960,300)],6,'fff0dc',1,1,1);brush(c,[(920,260),(1000,260)],6,'fff0dc',1,1,1)
def bedr(c):
    vg(c,0,0,W,H,[(0,'4a3a78'),(1,'241c44')]);[(el(c,x+(y//110%2)*60,y,10,10),fill(c,'8a78c0',.55)) for x in range(0,W,120) for y in range(40,700,110)]
    rrect(c,650,330,620,400,50);fill(c,'7a4a5a',1,9);rrect(c,690,430,250,150,60);fill(c,'e8dcf0',1,7);rrect(c,980,430,250,150,60);fill(c,'d8c8e8',1,7)
def street(c):
    vg(c,0,0,W,H,[(0,'1a1438'),(.6,'3c2a58'),(1,'1c1630')])
    for x,h,k in((560,360,'2a2048'),(760,300,'30244e'),(1010,380,'2a2048'),(1230,320,'30244e')):c.rectangle(x,560-h,200,h);fill(c,k,1,5);[(c.rectangle(x+30+i*80,590-h+j*90,40,50),fill(c,'ffc860' if (i+j)%3==0 else '1c1634',.9,3)) for i in(0,1) for j in(0,1)]
    c.rectangle(0,560,W,520);fill(c,'2c2640',1,6);c.rectangle(1246,120,12,450);fill(c,'14101e',1,4);glow(c,1220,130,300,'ffd890',.8)
CR=('b03a5a','701f3a','e87a92')
def rearcar(c,x,y,s,t):
    """the car from behind, two heads in the window"""
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,6,290,26);fill(c,'0a0614',.6)
    for q in(-1,1):rrect(c,q*196-46,-70,92,84,20);fill(c,'100c18',1,6)
    path(c,[(-190,-250),(-160,-370,-130,-390,0,-392),(130,-390,160,-370,190,-250)]);fill(c,CR[0],1,8);path(c,[(-158,-258),(-134,-350,-110,-362,0,-364),(110,-362,134,-350,158,-258)]);fill(c,'2a2440',1,6)
    for q,k,b in((-1,HE['hs'],0),(1,WI['hs'],1)):
        rrect(c,q*76-48,-300,96,60,20);fill(c,'4a3a50',1,5);el(c,q*76,-306,30,34);fill(c,k,1,5)
        if b:el(c,q*76,-342,16,14);fill(c,k,1,4)
    path(c,[(-250,-60),(-262,-190,-230,-252,-190,-256),(190,-256),(230,-252,262,-190,250,-60)]);fill(c,CR[0],1,8);path(c,[(90,-254),(190,-256),(230,-252,262,-190,250,-60),(120,-60)]);fill(c,CR[1],.8)
    c.rectangle(-256,-84,512,40);fill(c,'c8c4d0',1,6);rrect(c,-66,-168,132,56,8);fill(c,'fff4e0',1,5);txt(c,'LKF 1140',0,-128,28,INK)
    for q in(-1,1):rrect(c,q*196-44,-196,88,58,16);fill(c,'ff5a4a' if q<0 else 'd83a3a',1,6)
    c.restore()
def windshield(c,t,he={},wi={},dash=1,on=0,hold=0,ph_=0):
    """both of them through the windscreen, seen from the front"""
    ps(c,B('street',7))
    for x in(808,1112):rrect(c,x-118,330,236,420,60);fill(c,'5a4660',1,7);rrect(c,x-62,238,124,120,40);fill(c,'6a5470',1,6)
    act(c,WI,1108,400,.60,t,o=1.3,rim='ffd890',**wi);act(c,HEC,812,390,.62,t,rim='8ab0ff',**he)
    if ph_:aphone(c,812,390,.62,HEC,1)
    if hold:
        for q,p,x in((-1,HE,914),(1,WI,1006)):path(c,[(x-q*0-50,690),(x+50,690),(x+q*120,800),(x+q*20,800)]);fill(c,p['cloth'][1],1,6)
        rrect(c,900,630,110,70,34);fill(c,HE['skin'][0],1,6);[(rrect(c,918+i*28,622,27,58,13),fill(c,WI['skin'][0],1,5)) for i in range(4)]
    glow(c,960,790,420,AMB,.35+.03*sin(t*9))
    c.save();c.new_path();el(c,776,770,150,120);line(c,30,INK);el(c,776,770,150,120);line(c,18,'3a2c44');c.restore()
    path(c,[(560,716),(760,690,1160,690,1360,716),(1360,1100),(560,1100)]);fill(c,CR[0],1,9);path(c,[(1040,694),(1360,716),(1360,1100),(1000,1100)]);fill(c,CR[1],.6);[brush(c,[(960+q*120,720),(960+q*190,1080)],6,CR[1],.9,1,1) for q in(-1,1)];path(c,[(640,730),(800,712,1000,710,1000,716),(940,740,760,744,640,752)]);fill(c,CR[2],.6)
    # frame: roof and pillars
    path(c,[(560,-20),(1360,-20),(1360,716),(1282,716),(1236,190),(1150,150,770,150,684,190),(638,716),(560,716)]);fill(c,CR[0],1,9);path(c,[(1236,190),(1282,716),(1360,716),(1360,-20),(1200,-20)]);fill(c,CR[1],.8)
    rrect(c,890,168,140,46,16);fill(c,'1c1626',1,6)
    path(c,[(700,210),(790,190),(700,690),(660,690)]);fill(c,'ffffff',.10);path(c,[(1000,176),(1040,176),(930,690),(870,690)]);fill(c,'ffffff',.06)
    for x in(700,1000):brush(c,[(x+20,712),(x+190,664)],9,'14101a',1,1,1)
# ---------- shots
def S_hook(c,t,u,d):
    cam(c,1.02+.05*u,960,440);bgp(c,'kitch',4);letter(c,960,436,.90,-.03+.008*sin(t*2));[grip(c,HE,960+q*226,640,.85,-q) for q in(-1,1)];vig(c,.3)
def S_nofire(c,t,u,d):
    g=ss(u,.35,.6)-2*ss(u,.95,1.25);cam(c,1.02+.02*u,960,480);bgp(c,'kitch',3);act(c,HE,960,430,1.02,t,look=(1.0*g,0),turn=.45*g,brow=.55,wide=.3,bl=0);letter(c,1000,900,.46,-.08);grip(c,HE,872,900,.7,1);vig(c,.35)
def S_money(c,t,u,d):
    q=1-(1-ss(u,.0,.35))**2;q2=ss(u,D['a3'][0]*.58,D['a3'][0]*.72);cam(c,1.04+.03*u,960,470);bgp(c,'table_')
    c.save();c.translate(956,lerp(-300,290,q));c.rotate(-.06);c.scale(.92,.92);c.rectangle(-268,-122,552,270);fill(c,INK,.35);c.rectangle(-276,-136,552,270);fill(c,'d8f0dc',1,7);c.rectangle(-258,-118,516,234);line(c,4,'2a7a4a');txt(c,'LARKFIELD INSURANCE',-240,-74,26,'2a5a8a',0);caricon(c,220,-84,.42);txt(c,'$200,000.00',0,22,74,'1c5a34');brush(c,[(70,92),(110,72),(130,98),(170,76),(230,92)],5,'23305a',1,.5,.3);txt(c,'12 Hill Street',-236,88,28,INK,0);c.restore()
    if q2>0:letter(c,lerp(1500,1010,q2),580,.52,.08*q2);vig(c,.4)
    else:vig(c,.4)
def S_letter(c,t,u,d):
    k=VO['le2']-(t-u);h=ss(u,k,k+D['le2'][0]*.8);z=1.12+.24*ss(u,k-.35,k+.25)+.01*u;cam(c,z,960,lerp(520,600,ss(u,k-.35,k+.25)));bgp(c,'table_',3);letter(c,960,450,1.,-.02,h);vig(c,.55)
def S_laugh(c,t,u,d):
    k=D['a4'][0]*.42;q=ss(u,k,k+.35);cam(c,1.02+.02*u,960,480);bgp(c,'kitch',4);j=5*abs(sin(u*11))*(1-q);act(c,HE,960,440+j,1.1,t,look=(.1,.1),smile=1.3*(1-q*.6),mouth=.6*abs(sin(u*11))*(1-q),lid=.35*(1-q),brow=-.1,tilt=.03)
    if q>0:aphone(c,960,440+(1-q)*500,1.1,HE)
    vig(c,.35)
def agent(say=None,z=1.15,look=(0,.1),look2=None,sw=.5,wide=0,brow=.0,smile=0,tint=None,papers=0,dz=.025):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.3) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));m=.85*tk(say,t) if say else 0;cam(c,1.02+dz*u,960,470);bgp(c,'offi',5);act(c,AG,960,430,z,t,look=l,mouth=m,wide=wide,brow=brow,smile=smile*(1-min(1,m*3)),rim='a8e0f0',o=.6,bl=0 if wide>.6 else 1)
        if papers:
            for i,(x,r) in enumerate(((760,-.25),(1130,.2))):c.save();c.translate(x,800+8*sin(t*6+i));c.rotate(r+.02*sin(t*7));c.rectangle(-110,-60,220,300);fill(c,'fffaec',1,7);[brush(c,[(-86,-24+j*32),(80,-26+j*32)],6,'9a9aa8',1,1,1) for j in range(4)];caricon(c,66,-20,.36);c.restore()
        if tint:dim(c,*tint)
        vig(c,.4)
    return f
def man_(say=None,z=1.15,bg='kitch',look=(0,.05),look2=None,sw=.5,wide=0,brow=0,smile=0,dz=.025,mouth=0,ph_=1,tint=None,lid=0,turn=0):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.3) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));m=.8*tk(say,t) if say else mouth;cam(c,1.02+dz*u,960,470);bgp(c,bg,5);act(c,HE,960,440,z,t,look=l,mouth=m,wide=wide,brow=brow,smile=smile*(1-min(1,m*3)),lid=lid,turn=turn,bl=0 if wide>.6 else 1)
        if ph_:aphone(c,960,440,z,HE)
        if tint:dim(c,*tint)
        vig(c,.4)
    return f
def S_addr(c,t,u,d):
    z=1.0+1.5*ss(u,0,d*.9);cam(c,z,960,lerp(430,620,ss(u,0,d*.9)));bgp(c,'ho');hlights(c,[1,1,1,1,1]);vig(c,.35)
def S_hung(c,t,u,d):
    cam(c,1.02+.04*u,960,440);bgp(c,'kitch',7);c.save();c.translate(960,430);c.rotate(-.05);path(c,[(-120,250),(210,180),(270,420),(330,900),(-60,900),(-110,520)]);fill(c,HE['skin'][1],1,7);rrect(c,-190,-360,380,720,54);fill(c,'0a0c12',1,9);rrect(c,-168,-336,336,672,38);fill(c,'2a2038');txt(c,'Larkfield',0,-200,56,'ffffff');txt(c,'Insurance',0,-138,56,'ffffff')
    if int(u*3.2)%2==0:txt(c,'CALL ENDED',0,10,50,'ff5a4a')
    el(c,0,190,62,62);fill(c,'e04040',1,6);brush(c,[(-26,200),(0,182),(26,200)],15,'ffffff',1,.9,.9)
    for i in range(4):rrect(c,-226,40+i*66,66,56,26);fill(c,HE['skin'][0],1,6)
    path(c,[(300,420),(260,300,250,190,214,90),(196,40,150,50,158,110),(170,190,150,260,176,380)]);fill(c,HE['skin'][0],1,7);c.restore();vig(c,.45)
def S_gas(c,t,u,d):
    k=D['b1'][0]*.62;q=ss(u,k,k+.35);cam(c,1.02+.03*u,960,440);vg(c,0,0,W,H,[(0,'5c9a8a'),(1,'2c5450')]);[(c.rectangle(x,y,76,76),fill(c,'8ac0ac' if (x//80+y//80)%2 else '78b09c')) for x in range(560,1360,80) for y in range(0,320,80)]
    path(c,[(620,330),(1300,330),(1380,560),(540,560)]);fill(c,'e8e4dc',1,8)
    for x in(790,1130):
        el(c,x,440,130,52);fill(c,'3a3440',1,7);el(c,x,440,70,27);fill(c,'5a5260',1,5)
        if x<1000 and q<1:
            for i in range(13):a=i*pi/6.5;h=(44+8*sin(t*21+i*2))*(1-q);X,Y=x+78*cos(a),436+30*sin(a);path(c,[(X-11,Y),(X-12,Y-h*.5,X-3,Y-h*.6,X,Y-h),(X+4,Y-h*.6,X+12,Y-h*.5,X+11,Y)]);fill(c,'3a8aff',.9);path(c,[(X-5,Y),(X,Y-h*.55),(X+5,Y)]);fill(c,'c8f0ff')
            glow(c,x,420,260,'4a9aff',.6*(1-q))
    c.rectangle(540,560,840,260);fill(c,'d8d0c8',1,8)
    for x in(790,960,1130):
        el(c,x,650,56,56);fill(c,'2a2630',1,7);c.save();c.translate(x,650);c.rotate((1.57*(1-q)) if x==790 else 0);rrect(c,-9,-50,18,60,8);fill(c,'f0e8e0',1,4);c.restore()
    grip(c,HE,lerp(805,790,q),672,.95,1);dim(c,'140c30',.28);vig(c,.5)
def S_heat(c,t,u,d):
    q=ss(u,.15,.7);cam(c,1.05+.04*u,960,460);vg(c,0,0,W,H,[(0,'c89a6a'),(1,'7a5444')]);[(c.rectangle(x,0,34,H),fill(c,'d8ae7c',.6)) for x in range(0,W,86)]
    for i in range(7):rrect(c,640+i*76,240,66,470,30);fill(c,'f4ecdc' if i%2 else 'e8dcc8',1,7);brush(c,[(654+i*76,280),(654+i*76,670)],8,'ffffff',.9)
    c.rectangle(1172,600,120,40);fill(c,'b8a890',1,6);c.save();c.translate(1130,330);c.rotate(q*2.2);el(c,0,0,66,66);fill(c,'e8604a',1,8);rrect(c,-10,-56,20,58,8);fill(c,'fff4e0',1,4);c.restore();grip(c,HE,1140,370,1.0,-1)
    for i in range(3):brush(c,[(700+i*110,210-20*sin(t*2+i)),(716+i*110,150),(700+i*110,90)],10,'ff9a6a',.6*(1-q),.1,.1)
    dim(c,'140c30',.30);vig(c,.5)
def S_dark(c,t,u,d):
    cam(c,1.05+.02*u,960,450);bgp(c,'ho');dim(c,'0a0628',.35);L=D['b3'][0];on=[1-ss(u,.12+i*(L*.95/5),.16+i*(L*.95/5)) for i in range(5)];hlights(c,[on[1],on[0],on[3],on[2],on[4]]);vig(c,.5)
def S_wife(c,t,u,d):
    k=D['b4'][0]*.45;q=ss(u,k,k+.5);cam(c,1.03+.02*u,960,470);bgp(c,'bedr',2);act(c,WI,960,lerp(600,430,q),.98,t,lid=lerp(1,.35,q),brow=lerp(0,.8,q),tilt=lerp(.35,.05,q),bl=0,look=(-.4,0),mouth=.25*q*(1-ss(u,k+.7,k+1)));path(c,[(560,lerp(760,800,q)),(760,720,1160,720,1360,lerp(760,800,q)),(1360,1100),(560,1100)]);fill(c,'e8a84a',1,8);[brush(c,[(660+i*150,780),(640+i*150,1080)],7,'b87a2a',.8) for i in range(5)]
    path(c,[(420,300),(700,330),(700,420),(420,520)]);glow(c,960,480,700,'ffe8b0',.30);dim(c,'140c38',.22);grip(c,HE,1180,lerp(760,560,q),1.0,-1);vig(c,.55)
def S_cat(c,t,u,d):
    cam(c,1.03+.02*u,960,480,0,4*abs(sin(t*7)));bgp(c,'ho',8);dim(c,'0a0628',.3);act(c,HEC,960,330,.86,t,look=(.2,.6),brow=.4,wide=.1);c.rectangle(560,930,476,200);fill(c,HEC['cloth'][0]);c.rectangle(1036,930,330,200);fill(c,HEC['cloth'][1]);cat(c,960,660,.84,t);
    for q in(-1,1):path(c,[(960+q*300,620),(960+q*250,700,960+q*150,760,960+q*20,770),(960+q*20,860),(960+q*200,880,960+q*330,820,960+q*380,700)]);fill(c,HEC['cloth'][0 if q<0 else 1],1,7);rrect(c,960+q*70-52,752,104,70,32);fill(c,HE['skin'][0 if q<0 else 1],1,6)
    vig(c,.45)
def S_car(c,t,u,d):
    cam(c,1.0+.03*u,960,470);c.save();c.translate(960,-40);c.scale(.78,.78);c.translate(-960,0);ps(c,B('ho'));c.restore();c.rectangle(0,540,W,560);fill(c,'2c2640',1,7);[(path(c,[(620+i*210,600),(740+i*210,600),(734+i*210,614),(610+i*210,614)]),fill(c,'c8b8d0',.7)) for i in range(4)];c.save();c.translate(960,-40);c.scale(.78,.78);c.translate(-960,0);hlights(c,[0]*5);c.restore();dim(c,'0a0628',.38);rearcar(c,960,800,1.0,t);vig(c,.5)
def S_watch(z0=1.0,zoom=.03,to=0,dk=.34):
    def f(c,t,u,d):
        q=ss(u,0,d);c.save();cam(c,z0+zoom*u,960,470);c.save();c.translate(960,30);c.scale(.86,.86);c.translate(-960,0);ps(c,B('ho'));hlights(c,[0]*5);c.restore();dim(c,'0a0628',dk)
        if z0<1.2:
            path(c,[(500,-20),(1420,-20),(1420,1100),(500,1100),(500,700),(700,700),(1220,700),(1258,640),(1200,130),(1150,100,770,100,720,130),(662,640),(700,700),(500,700)]);fill(c,'1a1226',1,0)
            path(c,[(720,130),(770,100,1150,100,1200,130),(1258,640),(1220,700),(700,700),(662,640)]);line(c,12,'3a2c48');rrect(c,860,120,200,74,24);fill(c,'2a2036',1,7);rrect(c,874,132,172,50,16);fill(c,'5a4a7a')
            for x in(790,1130):glow(c,x,760,160,AMB,.12)
            back(c,HEC,776,560,.62,t);[(el(c,776+76*cos(a)*rr,540+88*sin(a)*rr,27,26),fill(c,HE['hk'] if cos(a)<.3 else HE['hs'],1,4)) for rr in(1,.62,.2) for a in [i*pi/5+rr for i in range(10)]];c.save();c.translate(1144,1.5*sin(t*1.7+.6));el(c,4,418,40,34);fill(c,WI['hs'],1,5);c.restore();back(c,{**WI,'hair':'short'},1144,570,.56,t+.4)
            c.rectangle(900,800,120,400);fill(c,'1a1226')
            for x in(776,1144):rrect(c,x-172,800,344,400,60);fill(c,'4a3a58',1,8);rrect(c,x-140,836,280,400,40);line(c,5,'382a46')
        c.restore();vig(c,.55)
    return f
def S_laugh2(c,t,u,d):
    q=ss(u,D['b9'][0]*.45,D['b9'][0]*.55);j=4*abs(sin(u*10))*q;cam(c,1.04+.02*u,960,430);windshield(c,t,dict(look=(.5,.05),turn=.35,smile=1.2*q,mouth=.45*q*abs(sin(u*10)),lid=.2*q,tilt=.02,brow=.3*(1-q)),dict(look=(-.5,.05),turn=-.35,smile=1.3*q,mouth=.5*q*abs(sin(u*10+1)),lid=.25*q,tilt=-.05),hold=1);vig(c,.45)
def S_ring(c,t,u,d):
    cam(c,1.04+.05*u,960,440);vg(c,0,0,W,H,[(0,'1a1226'),(1,'0c0814')]);path(c,[(540,200),(1380,200),(1400,1100),(520,1100)]);fill(c,'2e2238',1,8);letter(c,1130,520,.60,.16);glow(c,900,440,560,'8ad0ff',.45);sh=5*sin(t*70)*(1 if int(t*2.2)%2 else 0)
    c.save();c.translate(880+sh,440);c.rotate(-.10);c.scale(.86,.86);rrect(c,-190,-380,380,760,54);fill(c,'0a0c12',1,9);rrect(c,-168,-356,336,712,38);fill(c,'2a4a6a');txt(c,'Incoming call',0,-240,36,'b8d4e8');txt(c,'Larkfield',0,-150,60,'ffffff');txt(c,'Insurance',0,-86,60,'ffffff');path(c,[(-50,20),(0,-32),(50,20),(36,20),(36,74),(-36,74),(-36,20)]);fill(c,'ffd23a',1,6)
    for q,k in((-1,'e04040'),(1,'3ac060')):el(c,q*92,240,48,48);fill(c,k,1,5);brush(c,[(q*92-20,246),(q*92,232),(q*92+20,246)],11,'ffffff',1,.9,.9)
    c.restore();vig(c,.5)
def S_relief(c,t,u,d):
    q=ss(u,.35,.8);cam(c,1.25+.05*u,lerp(880,900,q),400);windshield(c,t,dict(look=(lerp(0,.35,q),.05),smile=1.4*q,lid=.15*q,brow=lerp(.6,.0,q)),dict(look=(-.4,0),turn=-.2,smile=1.2*q),ph_=1);vig(c,.5)
def S_icon(c,t,u,d):
    k=D['ag6'][0];q=ss(u,.05,k*.75);cam(c,lerp(1.1,2.9,q)+.12*u,lerp(960,1146,q),lerp(420,290,q));vg(c,0,0,W,H,[(0,'2e2238'),(1,'140e1c')]);glow(c,960,500,800,AMB,.25);letter(c,960,460,1.0,-.04);dim(c,'140a28',.30);glow(c,1132,205,150,'ffe0a0',.35*q);vig(c,.65)
def S_pin(c,t,u,d):
    ks=(.18,);q=ss(u,.16,.22);h=math.exp(-(u-.2)*16) if u>.2 else 0;cam(c,1.05+.05*u,960,440,0,7*h*sin(t*90));ps(c,B('street',6));path(c,[(500,560),(1420,500),(1420,1100),(500,1100)]);fill(c,CR[1],1,9);path(c,[(500,610),(1420,556),(1420,1100),(500,1100)]);fill(c,'3a2c40',1,8);path(c,[(500,-20),(760,-20),(700,560),(500,570)]);fill(c,'221a2c',1,8)
    y=lerp(0,92,q)
    c.save();c.rectangle(800,0,320,536);c.clip();rrect(c,949,380+y,22,240,8);fill(c,'c8c4d0',1,6);smooth(c,[(932,400+y),(926,340+y),(940,316+y),(980,316+y),(994,340+y),(988,400+y)],k=.8);fill(c,'14101a',1,7);brush(c,[(942,336+y),(940,380+y)],7,'8a8098');c.rectangle(936,400+y,48,10);fill(c,'ff5a40',1,4);c.restore();el(c,960,536,54,15);fill(c,'1a1220',1,6)
    if q<1:pass
    else:[brush(c,[(x,250+30*abs(i-1)),(x,372)],8,'ffffff',.5*(1-ss(u,.2,.5)),.1,.9) for i,x in enumerate((890,960,1030)) if i!=1]
    j=ss(u,.34,.44)*5*sin(t*60);rrect(c,800,640,330,96,40);fill(c,'1e1626',1,8);rrect(c,830,664+j*.3,240,44,22);fill(c,'c8c4d0',1,7);grip(c,HEC,lerp(1330,990,ss(u,.2,.36))+j,lerp(820,690,ss(u,.2,.36)),.95,1);vig(c,.6)
def S_dash(c,t,u,d):
    q=u>.42;h=math.exp(-(u-.42)*10) if q else 0;cam(c,1.05+.08*u+.03*h,960,430);vg(c,0,0,W,H,[(0,'221a2e'),(1,'0e0a14')]);path(c,[(500,190),(1420,190),(1460,1100),(460,1100)]);fill(c,'33263e',1,9);rrect(c,690,300,540,250,30);fill(c,'0e0a10',1,10);rrect(c,712,322,496,206,18);fill(c,'2a0e0e' if q else '241810');glow(c,960,430,520,'ff4a30' if q else AMB,.5);txt(c,'11:39' if q else '11:38',960,494,186,'ff5a40' if q else AMB)
    for i in range(3):el(c,790+i*170,650,42,42);fill(c,'1a1420',1,7);brush(c,[(790+i*170,650),(790+i*170+16,618)],8,'c8c4d0',1,1,1)
    vig(c,.6)
def S_end(c,t,u,d):
    cam(c,1.02+.10*u,960,400,2*sin(t*40));w=ss(u,.0,.25);g=lerp(0,.8,ss(u,.55,.7));k=dict(wide=1.3*w,brow=-1*w,bl=0,mouth=.18*w);windshield(c,t,dict(look=(0,0),**k),dict(look=(0,0),**k));dim(c,'c02818',.10+.06*sin(t*12.56));vig(c,.75);a=ss(u,.35,.55)
    c.save();c.identity_matrix();c.rectangle(0,1290,OW,270);fill(c,'0a0610',.78*a);txt(c,'WHAT WOULD YOU DO',540,1405,76,'ffffff',a=a);txt(c,'IN 60 SECONDS?',540,1505,96,'ffd23a',a=a);c.restore()
def S_black(c,t,u,d):dim(c,'000000',1)
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B'):M.__dict__[k]=v
M.COL.update({'ag':(1,.70,.82),'le':(.70,.90,1),'ow':(1,.85,.45)})
RED='ff5a40'
SH=[(clk('7:02 PM',S_hook),[(.08,'a1')],.05),(clk('7:02 PM',S_nofire),[(.1,'a2')],.45),(clk('7:03 PM',S_money),[(.1,'a3')],.2),(clk('7:04 PM',S_letter),[(.15,'le1'),(.3,'le2')],.35),
(clk('7:09 PM',S_laugh),[(.1,'a4')],.3),(clk('7:10 PM',agent('ag1',look=(-.4,.7),look2=(0,.1),sw=.8,brow=.2)),[(.15,'ag1')],.15),(clk('7:10 PM',S_addr),[(.05,'a5')],.2),
(clk('7:10 PM',agent('ag2',1.35,look=(0,.0),wide=.45,brow=-.4)),[(.15,'ag2')],.15),(clk('7:10 PM',man_('ow1',1.25,brow=.4)),[(.1,'ow1')],.2),(clk('7:11 PM',agent('ag3',1.55,look=(0,0),look2=(.1,.75),sw=.5,wide=1.1,brow=-1,dz=.06)),[(1.15,'ag3')],.3),(clk('7:11 PM',S_hung),[(.1,'a6')],.45),
(clk('11:00 PM',S_gas),[(.15,'b1')],.15),(clk('11:04 PM',S_heat),[(.1,'b2')],.2),(clk('11:09 PM',S_dark),[(.05,'b3')],.45),(clk('11:20 PM',S_wife),[(.1,'b4')],.15),(clk('11:22 PM',S_cat),[(.05,'b5')],.4),
(clk('11:30 PM',S_car),[(.1,'b6')],.1),(clk('11:31 PM',S_watch()),[(.05,'b7')],.4),(clk('11:38 PM',S_watch(1.35,.10,dk=.44)),[(.15,'b8')],.5),(clk('11:38 PM',S_laugh2),[(.05,'b9')],.35),
(clk('11:38 PM',S_ring),[(.45,'c1')],.3),(clk('11:38 PM',agent('ag4',1.3,look=(0,0),wide=.9,brow=-1,papers=1)),[(.1,'ag4')],.2),(clk('11:38 PM',S_relief),[(.2,'ag5')],.8),(clk('11:38 PM',S_icon),[(.1,'ag6')],.55),
(clk('11:38 PM',S_pin),[],.85),(clk(lambda t,u:'11:39 PM' if u>.42 else '11:38 PM',S_dash),[],1.0),(clk('11:39 PM',S_end,RED),[],2.0),(S_black,[],1.3)]
M.build(SH)
if __name__=='__main__':M.main()
