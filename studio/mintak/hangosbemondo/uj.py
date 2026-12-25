"""Álló Short: A hangosbemondó (2026-12-25 17:00). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M
from film import *
ARO=dict(skin=('e2b594','ad7c66','84564c'),iris='4a5a5a',hair='short',hk='3a2820',hl='6e4c3a',hs='241814',cloth=('8a6a3a','5e4628','aa8a54'),jaw=.98,neck=1.05,stub='3a3038')
AROK={**ARO,'cloth':('2f5660','1e3a44','4a7a84'),'coat':('35626c','214650')}
AROP={**AROK,'skin':('c2cccc','8496a0','5c6c7c'),'iris':'8a9aa0','tired':1,'hk':'4a4444','hl':'8a8686'}
LAN=dict(skin=('cfd8d8','8c9ea8','60727e'),iris='7a9098',hair='long',hk='8a7a6a',hl='c0b4a4',hs='56493f',cloth=('6a4a52','452e36','8a6a72'),fem=1,jaw=.86,cw=.92,neck=.78,sw=.76,lip='8a7078',tired=1)
ANY=dict(skin=('dcae90','a87a66','7c544a'),iris='4a4030',hair='bun',hk='6a4a3a',hl='9a7a64',hs='46302a',cloth=('c8d8dc','8ea4b0','e4eef0'),age=.7,fem=1,jaw=.92,cw=.95,neck=.82,sw=.8,lip='a06460')
def fogb(c,y,h,a,k='8fb6b4'):vg(c,0,y,W,h,[(0,k,0),(.5,k,a),(1,k,0)])
def fog(c,t,a=.3,seed=1,k='a8c8c6',y0=560,y1=980):
    r=random.Random(seed)
    for i in range(9):
        w=r.uniform(380,700);x=(r.uniform(0,W+900)+t*r.uniform(14,40))%(W+900)-450;glow(c,x,r.uniform(y0,y1),w,k,a*r.uniform(.5,1),.28)
def candle(c,x,y,s,t,o=0,on=1):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-9,-34,18,36,3);fill(c,'f2e8d0',1,3)
    if on>0:
        h=22+3*sin(t*11+o);glow(c,0,-48,150,'ffb850',.75*on+.06*sin(t*13+o));path(c,[(-7,-38),(-12,-50,-2,-54,1.5*sin(t*7+o),-38-h),(5,-54,12,-48,7,-38)]);fill(c,'ffc84a',on);path(c,[(-3,-38),(-4,-46,0,-48,0,-52),(3,-46,4,-42,3,-38)]);fill(c,'fff6d0',on)
    c.restore()
# --- night street with the loudspeaker on its post
WINS=[(x+dx,y) for x,n in((470,2),(770,0),(1065,2),(1380,2)) for dx in ((0,120) if n else (0,)) for y in(500,660) if n]
def house(c,x,w,y,k,k2,roof,seed=0):
    c.rectangle(x,y,w,900-y);fill(c,k,1,6);c.rectangle(x+w*.72,y,w*.28,900-y);fill(c,k2);path(c,[(x-26,y+6),(x+w*.18,y-120),(x+w*.82,y-120),(x+w+26,y+6)]);fill(c,roof,1,6);path(c,[(x+w*.6,y-117),(x+w*.82,y-117),(x+w+20,y+3),(x+w*.7,y+3)]);fill(c,INK,.3);c.rectangle(x+w*.24,y-160,40,70);fill(c,k2,1,5)
def win(c,x,y,w,h,lit=0):
    c.rectangle(x-6,y-6,w+12,h+12);fill(c,'1a2a30',1,5);c.rectangle(x,y,w,h);fill(c,'16242c');c.rectangle(x,y,w*.45,h*.45);fill(c,'4a6a70',.3);brush(c,[(x+w/2,y),(x+w/2,y+h)],5,'1a2a30',1,1,1);c.rectangle(x-12,y+h+4,w+24,12);fill(c,'9ab0ae',1,4)
HW=[(425,500),(425,680),(560,500),(560,680),(1130,520),(1130,690),(1265,520),(1265,690),(60,540),(220,540),(1560,540),(1720,540)]
def street(c):
    vg(c,0,0,W,H,[(0,'0c1c24'),(.45,'24464c'),(.75,'4e7a7a'),(1,'2c4a4e')]);el(c,1240,170,52,52);fill(c,'dfe8d8',.8);glow(c,1240,170,420,'cfe8dc',.45)
    for x,w,h in((700,130,330),(850,90,400),(970,140,300)):c.rectangle(x,880-h,w,h);fill(c,'2e5054');path(c,[(x-10,880-h),(x+w/2,800-h),(x+w+10,880-h)]);fill(c,'264448')
    fogb(c,560,380,.5)
    house(c,20,330,440,'4a5a4c','36453c','28363a');house(c,385,290,400,'6a5a4a','4c4038','34302e');house(c,1090,300,420,'4c6468','37494e','2a3a40');house(c,1500,340,440,'5e4a4a','443638','302a2e')
    for x,y in HW:win(c,x,y,72,100)
    c.rectangle(1190,640,130,34);fill(c,'e8e8d8',1,4);txt(c,'MALOM U.',1255,665,23,INK)
    c.rectangle(470,800,80,100);fill(c,'3a2a24',1,5);c.rectangle(1210,810,80,90);fill(c,'2a3034',1,5)
    vg(c,0,890,W,190,[(0,'5a7a7a'),(1,'2a4246')]);path(c,[(700,900),(1020,900),(1330,1080),(420,1080)]);fill(c,'7a9896',.35)
def candles(c,t,q,skip=None):
    for i,(x,y) in enumerate(HW):
        a=cl(q*len(HW)-[3,6,0,5,1,7,4,2,8,9,10,11][i])
        if a>0:c.save();c.rectangle(x,y,72,100);c.clip();c.rectangle(x,y,72,100);fill(c,'c87a34',.45*a);c.restore();glow(c,x+36,y+60,190,'ffb050',.42*a);candle(c,x+36,y+98,1.15,t,i,a)
def horn(c,x,y,s,t,talk=0,r=0):
    c.save();c.translate(x,y);c.rotate(r);j=1+.025*talk*sin(t*70);c.scale(s*j,s*j)
    c.rectangle(-14,20,28,60);fill(c,'5a6a6c',1,5)
    path(c,[(30,-34),(150,-22),(150,22),(30,34)]);fill(c,'5c6a6a',1,6)
    el(c,0,0,128,128);fill(c,'aeb8ae',1,8);el(c,0,0,128,128);c.save();c.clip();smooth(c,[(40,-140),(60,0),(20,140),(160,160),(160,-160)]);fill(c,'74827e');c.restore()
    el(c,0,0,96,96);fill(c,'39474a',1,5);el(c,4,4,60,60);fill(c,'1c282c');el(c,6,6,30,30);fill(c,'8a968e',1,5);el(c,-2,-2,11,11);fill(c,'d8e0d4')
    path(c,[(-104,-52),(-84,-88),(-46,-112),(-40,-104),(-76,-80),(-94,-48)]);fill(c,'e4ece0',.8);path(c,[(60,92),(66,124),(76,120),(72,150),(84,112),(74,114),(72,86)]);fill(c,'8a4a2c',.7)
    c.restore()
def waves(c,x,y,t,a,n=4,r0=150,dr=330):
    for i in range(n):
        q=(t*.8+i/n)%1;el(c,x,y,r0+dr*q,r0+dr*q);line(c,7*(1-q)+2,'e8f4e8',a*.6*(1-q))
def post(c,x,y0,s=1):c.rectangle(x-15*s,y0,30*s,1200);fill(c,'3e4c4e',1,6);c.rectangle(x+3*s,y0,12*s,1200);fill(c,'26343a')
def S_hook(c,t,u,d):
    z=1.02+.02*u;cam(c,z,860,520);bgp(c,'street');candles(c,t,.25+.5*u/d);fog(c,t,.30);post(c,855,290);k=tk('a1',t);horn(c,726,320,.92,t,.6+k,-.05);horn(c,984,300,.92,t,.6+k,.06);waves(c,726,320,t,.8);waves(c,984,300,t+.3,.6);vig(c,.5)
def S_wins(c,t,u,d):
    cam(c,1.55+.05*u,1230,650);bgp(c,'street')
    candles(c,t,.15+.85*ss(u,.1,d*.8));fog(c,t,.22);vig(c,.55)
def hornbg(c):
    vg(c,0,0,W,H,[(0,'0c1c24'),(.6,'2e565a'),(1,'5c8886')]);c.rectangle(1130,640,900,460);fill(c,'1a3036');path(c,[(1080,650),(1300,480),(1990,480),(2100,650)]);fill(c,'142830');c.rectangle(-60,720,700,400);fill(c,'1a3036');path(c,[(-60,730),(60,590),(520,590),(690,730)]);fill(c,'142830');glow(c,560,820,200,'ffb050',.6);glow(c,1330,780,200,'ffb050',.6);fogb(c,620,460,.6)
def S_horn(c,t,u,d):
    k=tk('gs',t);cam(c,1.06+.03*u,960,500);bgp(c,'hornbg',4);fog(c,t,.3);post(c,960,560,1.6);waves(c,960,470,t,k,4,330,420);horn(c,960,470,2.15,t,k);vig(c,.5)
def kitchen(c):
    vg(c,0,0,W,H,[(0,'8a7a52'),(.6,'a8925e'),(1,'5a4a34')])
    for x in range(0,W,96):c.rectangle(x,0,40,820);fill(c,'7a6a44',.35)
    c.rectangle(1130,110,250,330);fill(c,'e8dcc0',1,8);c.rectangle(1146,126,218,298);fill(c,'14282e',1,4);brush(c,[(1255,126),(1255,424)],12,'e8dcc0',1,1,1);
    el(c,730,220,92,92);fill(c,'5a3a28',1,7);el(c,730,220,76,76);fill(c,'f0e8d0',1,4)
    for i in range(12):a=i*pi/6;brush(c,[(730+60*sin(a),220-60*cos(a)),(730+70*sin(a),220-70*cos(a))],6,INK,1,1,1)
    brush(c,[(730,220),(730-42*sin(pi/3),220-42*cos(pi/3))],9,INK,1,1,1);brush(c,[(730,220),(730,162)],7,INK,1,1,1);el(c,730,220,7,7);fill(c,'b8402c')
    glow(c,960,120,900,'ffd890',.5)
def S_home(c,t,u,d):
    q=ss(u,.1,.5);cam(c,1.02+.014*u,960,510);bgp(c,'kitchen',2);act(c,ARO,965,500,1.02,t,look=(lerp(0,.75,q),lerp(.8,-.35,q)),wide=.75*q,brow=-.6*q,turn=.25*q,lid=.2*(1-q))
    c.save();c.translate(905,870);path(c,[(-60,-70),(60,-70),(50,60),(-50,60)]);fill(c,'c85040',1,6);el(c,0,-70,60,14);fill(c,'5a2c1c',1,5);path(c,[(60,-50),(110,-50,110,20,55,20)],0);line(c,14,'c85040');[brush(c,[(i*22,-90-10*((t*.8+i*.3)%1)),(i*22+10*sin(t*2+i),-130),(i*22-4,-170)],7,'ffffff',.3) for i in(-1,1)];c.restore();vig(c,.45)
def ward(c):
    vg(c,0,0,W,H,[(0,'9ac0bc'),(.6,'c4dcd4'),(1,'7a9c98')]);c.rectangle(0,640,W,14);fill(c,'5a8a86')
    c.rectangle(640,90,330,420);fill(c,'e8f0ec',1,8);c.rectangle(660,110,290,380);fill(c,'10242c',1,4);brush(c,[(805,110),(805,490)],12,'e8f0ec',1,1,1);glow(c,720,420,130,'ffb050',.6);glow(c,890,360,110,'ffb050',.5)
    c.rectangle(1120,120,150,150);fill(c,'f4f8f4',1,6);c.rectangle(1180,140,30,110);fill(c,'c84a40');c.rectangle(1140,180,110,30);fill(c,'c84a40')
def S_mom(c,t,u,d):
    q=ss(u,1.5,2.);cam(c,1.02+.02*u,960,500);bgp(c,'ward',3);act(c,ANY,970,500,1.08,t,look=(-.7,-.1),turn=-.4,wide=.8,brow=-1.,mouth=.12);
    vig(c,.4)
def S_go(c,t,u,d):
    cam(c,1.1+.03*u,960,560);bgp(c,'street',0);candles(c,t,.6);c.save();x=lerp(955,1060,cl(u/d));fig(c,x,1000,430,'35626c','22303a',hr='3a2820',t=u*1.3,walk=1);c.restore();fog(c,t,.4,2,y0=760,y1=1000);vig(c,.5)
def walls(c):
    vg(c,0,0,W,H,[(0,'2a4a50'),(1,'1c343a')])
    for y in range(0,1080,60):
        for x in range(-60+(y//60%2)*60,W,120):c.rectangle(x,y,116,56);fill(c,('34565a','2e4e54','3a5c5e')[(x*7+y*3)//60%3],1,3)
    for x in(690,1010):
        c.rectangle(x-14,210,268,470);fill(c,'b8c4b8',1,7);c.rectangle(x,224,240,442);fill(c,'e09a48');vg(c,x,224,240,442,[(0,'8a4a28'),(1,'f0b058')]);c.rectangle(x-30,676,300,34);fill(c,'c8d4c8',1,6)
def S_eyes(c,t,u,d):
    cam(c,1.04+.02*u,970,500);bgp(c,'walls')
    for j,(x,top,hr,h) in enumerate(((810,'5a4a5a','c8c4c8',400),(1130,'6a4a3a','2a2020',430))):
        c.save();c.rectangle(x-120,224,240,442);c.clip();xf=x+(48 if j else -48);fig(c,xf,860+(30 if j else 0),h*1.35,top,'2a2430',hr=hr,skin='7a5a48');c.restore();[(el(c,xf+q*13,(360,352)[j],4.5,4.5),fill(c,'fff0d0')) for q in(-1,1)]
        c.rectangle(x-120,224,240,442);fill(c,'5a2c14',.25)
        brush(c,[(x,224),(x,666)],10,'b8c4b8',1,1,1);candle(c,x+(-66 if j else 66),676,1.9,t,j)
    q=u/d;c.save();c.translate(0,0);act(c,AROK,960,890,.62,t,look=(.9*sin(u*2.2),-.7),wide=.6,brow=-.7,turn=.4*sin(u*2.2),mouth=.1);c.restore();fog(c,t,.3,3,y0=820,y1=1080);vig(c,.5)
def hall_(c):
    vg(c,0,0,W,H,[(0,'0a1820'),(.6,'234248'),(1,'547c7a')]);el(c,1180,190,60,60);fill(c,'dfe8d8',.8);glow(c,1180,190,420,'cfe8dc',.4)
    c.rectangle(600,600,720,330);fill(c,'42585a',1,7);c.rectangle(1130,600,190,330);fill(c,'2e4246');path(c,[(560,606),(640,500),(1280,500),(1360,606)]);fill(c,'22343a',1,7)
    c.rectangle(850,230,220,700);fill(c,'4c6466',1,7);c.rectangle(1000,230,70,700);fill(c,'34484c');path(c,[(825,236),(960,40),(1095,236)]);fill(c,'22343a',1,7);brush(c,[(960,44),(960,-20)],8,INK,1,1,1)
    el(c,960,430,62,62);fill(c,'e8e4c8',1,7);brush(c,[(960,430),(928,412)],9,INK,1,1,1);brush(c,[(960,430),(960,384)],7,INK,1,1,1)
    c.rectangle(915,265,90,90);fill(c,'e0503a',1,7);glow(c,960,310,330,'ff5a3c',.6);c.rectangle(925,770,75,160);fill(c,'20282c',1,6)
    for x in(650,740,1140,1230):win(c,x,660,60,110)
    txt(c,'VÁROSHÁZA',960,640,38,'e8e4c8');txt(c,'HOMÁLYVÁR',960,580,34,'b8ccc4');vg(c,0,920,W,160,[(0,'5a7a7a'),(1,'2a4246')])
def S_hall(c,t,u,d):
    cam(c,1.02+.16*ss(u,0,d+1),960,380);bgp(c,'hall_');fig(c,962,985,170,'35626c','22303a',hr='3a2820');fog(c,t,.35,4,y0=760);vig(c,.45)
def studio_(c):
    vg(c,0,0,W,H,[(0,'2c2a34'),(.6,'443a40'),(1,'1c1820')])
    for x in range(0,W,150):c.rectangle(x,0,146,860);fill(c,'3c343c' if x//150%2 else '463c42',1,4)
    c.rectangle(690,60,220,300);fill(c,'8a9a94',1,8);c.rectangle(706,76,188,268);fill(c,'1c3a40',1,4);el(c,840,140,24,24);fill(c,'dfe8d8',.8);brush(c,[(800,76),(800,344)],10,'8a9a94',1,1,1);fogb(c,200,140,.0)
    c.rectangle(1080,70,190,84);fill(c,'1a1216',1,6);c.rectangle(1088,78,174,68);fill(c,'d83a2c');txt(c,'ADÁS',1175,130,48,'ffe8d8');glow(c,1175,112,330,'ff4a34',.6)
    r=random.Random(4)
    for i in range(5):c.save();c.translate(1130+i%2*90,230+i//2*110);c.rotate(r.uniform(-.1,.1));c.rectangle(-36,-44,72,88);fill(c,'d8ccb0',1,3);[brush(c,[(-26,-26+j*14),(24,-27+j*14)],3,'4a4a5a',.7) for j in range(4)];c.restore()
def mic(c,x=960,y=800,s=1.,red=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-9,70,18,170);fill(c,'8a8e94',1,5);el(c,0,250,110,26);fill(c,'4a4e56',1,6);rrect(c,-56,-86,112,170,50);fill(c,'b8bcc0',1,7);c.save();rrect(c,-56,-86,112,170,50);c.clip();c.rectangle(14,-90,60,190);fill(c,'74787e')
    for i in range(6):c.rectangle(-60,-62+i*22,120,9);fill(c,'2a2e36')
    c.rectangle(-9,-90,18,190);fill(c,'9a9ea4',1,3);c.restore();c.restore()
def desk(c):c.rectangle(0,930,W,160);fill(c,'5c3e30',1,7);c.rectangle(0,930,W,16);fill(c,'8a6248')
def dust(c,t,n=40):
    r=random.Random(2)
    for i in range(n):el(c,(r.uniform(560,1360)+20*sin(t*.5+i)),(r.uniform(0,H)-t*r.uniform(6,20))%H,2.6,2.6);fill(c,'ffe8d0',r.uniform(.1,.45))
def X_girl(say=None,look=(0,.2),look2=None,sw=.5,brow=-.6,z=1.0,x=960,smile=0,mc=1,lid=.18,zz=.02):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.5) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));cam(c,1.02+zz*u,960,480);bgp(c,'studio_',3);m=tk(say,t) if say else 0
        act(c,LAN,x,470,z,t,look=l,brow=brow,mouth=m,lid=lid,smile=smile*(1-min(1,m*3)),rim='ff7a5c');dust(c,t)
        if mc:desk(c);mic(c,790,800,1)
        vig(c,.6)
    return f
def X_aro(p,say=None,look=(0,0),look2=None,sw=.5,wide=0,brow=0,z=1.1,turn=0,mc=0,mouth=0,zz=.02,lid=0,smile=0,vg_=.55,bg='studio_'):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.4) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));cam(c,1.02+zz*u,960,480);bgp(c,bg,3);m=tk(say,t) if say else mouth
        act(c,p,960,470,z,t,look=l,wide=wide*(g if look2 else 1),brow=brow,mouth=m,turn=turn,lid=lid,smile=smile);dust(c,t)
        if mc:desk(c);mic(c,800,800,1)
        vig(c,vg_)
    return f
NAMES=['Vas Emil','Bíró Lenke','Tar Jakab','Szép Ilona','Kelemen Áron']
def deskbg(c):
    vg(c,0,0,W,H,[(0,'5c3e30'),(1,'3a261e')]);[brush(c,[(0,y),(700,y+16*sin(y)),(1920,y+8)],5,'38241c',.6,1,1) for y in range(40,1080,90)];glow(c,960,420,800,'ffc890',.35)
    c.save();c.translate(960,470);c.rotate(-.03);c.rectangle(-245,-420,510,880);fill(c,'0a070c',.5);c.rectangle(-260,-440,510,880);fill(c,'ece2c8',1,6);txt(c,'NEM ÉRT HAZA',-5,-350,54,'a83428');c.rectangle(-220,-325,430,5);fill(c,'a83428');c.restore()
def namerow(c,i,s,p,strike):
    c.save();c.translate(960,470);c.rotate(-.03);c.select_font_face('Comic Relief');c.set_font_size(56);y=-235+i*96;c.move_to(-205,y);col(c,'243058');c.show_text(s[:int(len(s)*p+.01)]);c.new_path();e=c.text_extents(s)[4]
    if strike>0:brush(c,[(-215,y-16),(-215+(e+20)*strike*.5,y-24),(-215+(e+20)*strike,y-14)],8,'a83428',.9)
    c.restore()
def S_list(c,t,u,d):
    cam(c,1.02+.03*u,960,470);bgp(c,'deskbg')
    for i,s in enumerate(NAMES):namerow(c,i,s,1,1 if i<3 else ss(u,.5,1.) if i==3 else 0)
    if 1:
        q=ss(u,0,.35);c.save();c.translate(960+ (1-q)*60,870+(1-q)*200)
        for s in(-1,1):
            c.save();c.scale(s,1);path(c,[(330,320),(300,120),(262,40),(232,-20),(206,-30),(200,10),(214,70),(190,160),(230,330)]);fill(c,'e2b594',1,6);path(c,[(350,340),(322,170),(214,190),(200,340)]);fill(c,'35626c',1,6);c.restore()
        c.restore()
    vig(c,.55)
def below(c):
    vg(c,0,0,W,H,[(0,'16303a'),(.4,'33585c'),(1,'5a8482')])
    for x,w,h,k in((100,360,300,'4a5a4c'),(1420,400,340,'5e4a4a')):c.rectangle(x,620-h,w,h);fill(c,k,1,6)
    house(c,700,520,330,'6a5a4a','4c4038','34302e')
    c.rectangle(0,740,W,340);vg(c,0,740,W,340,[(0,'6a8c8a'),(1,'38585a')]);c.rectangle(700,700,520,44);fill(c,'4c4038')
    c.rectangle(905,500,130,244);fill(c,'2a1a14',1,8);win(c,765,440,90,120);win(c,1090,440,90,120)
def S_free(c,t,u,d):
    q=ss(u,.0,1.1);o=ss(u,.5,.9);b=1-ss(u,d-.9,d-.55);cam(c,1.03+.03*u,960,600);bgp(c,'below')
    c.rectangle(912,506,116,234);fill(c,'ffcf80',o);glow(c,970,640,420,'ffc060',.7*o)
    if o>.2:fig(c,975,742,205,'c8a878','4a3a40',hr='d8d4d4',lh=None)
    c.rectangle(765,440,90,120);fill(c,'c87a34',.45*b);candle(c,810,556,1.5,t,0,b)
    if b<.6:[brush(c,[(810+4*sin(t*4+i),505-i*18),(816+8*sin(t*3+i),490-i*18)],6,'e8eeee',.5*(1-b)) for i in range(3)]
    fig(c,lerp(780,905,q),lerp(960,800,q),lerp(330,225,q),'6a4a52','3a2a34',hr='8a7a6a',lh='8a7a6a',t=u*1.3,walk=1-ss(u,1.,1.2));fog(c,t,.3,5,y0=780);vig(c,.45)
def mwin(c):
    walls(c);c.rectangle(560,20,800,700);fill(c,'b8c4b8',1,10);vg(c,590,50,740,650,[(0,'5a3020'),(1,'c87a3c')]);path(c,[(590,50),(740,50),(720,400),(620,700),(590,700)]);fill(c,'e8dcc8',1,5);path(c,[(1330,50),(1200,50),(1215,400),(1300,700),(1330,700)]);fill(c,'c0b0a0',1,5)
def S_mwin(c,t,u,d):
    cam(c,1.12-.02*u,960,540);bgp(c,'mwin');c.save();c.rectangle(590,50,740,650);c.clip();act(c,ANY,1000,330,.84,t,look=(-.75,.25),turn=-.35,brow=-1.1,lid=.15);c.restore();c.rectangle(540,700,840,54);fill(c,'c8d4c8',1,8);candle(c,775,706,4.2,t)
    fog(c,t,.22,6,y0=850,y1=1080);vig(c,.5)
def S_micbig(c,t,u,d):
    cam(c,1.02+.05*u,960,540);bgp(c,'studio_',12);dim(c,'100810',.25);g=.6+.4*sin(t*5);desk(c);mic(c,960,600,2.1);c.save();c.translate(1130,905);c.rotate(-.1);c.rectangle(-60,-30,260,60);c.restore();glow(c,960,560,600,'ff4a34',.25*g);vig(c,.6)
def S_empty(c,t,u,d):
    cam(c,1.04+.1*ss(u,0,d),960,lerp(480,640,ss(u,0,d)));bgp(c,'deskbg')
    for i,s in enumerate(NAMES):namerow(c,i,s,1,1)
    c.save();c.translate(960,470);c.rotate(-.03);c.rectangle(-210,245+20,420,5);fill(c,'243058',.6)
    if int(t*2)%2:c.rectangle(-205,205,6,52);fill(c,'a83428')
    c.restore();x=1130;c.save();c.translate(1120,760);c.rotate(-.75);c.rectangle(-190,-14,250,28);fill(c,'2f5660',1,5);path(c,[(-190,-14),(-240,0),(-190,14)]);fill(c,'d8c8a0',1,5);c.restore();vig(c,.6)
def S_end(c,t,u,d):
    k='b3';on=ss(t,EN[k]+.35,EN[k]+.45);cam(c,1.04+.035*u,960,470);bgp(c,'studio_',3)
    act(c,AROP,960,410,1.12,t,look=(lerp(-.3,0,ss(u,.3,.7)),lerp(.7,0,ss(u,.3,.7))),wide=.25*on,brow=-.25,lid=.12*(1-on),smile=.35*on,mouth=tk(k,t)*.8,bl=0);dust(c,t);desk(c);mic(c,770,815,1.05)
    glow(c,960,200,900,'ff3a28',.2*on);vig(c,.7);a=ss(t,EN[k]+.5,EN[k]+.8)
    c.save();c.identity_matrix();txt(c,'TE KINEK A NEVÉT',540,1310,84,'ffffff',a=a);txt(c,'MONDANÁD BE?',540,1405,84,'ff5a44',a=a);txt(c,'Iratkozz fel, naponta három új történet!',540,1490,46,'ffffff',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in M.__dict__:M.__dict__[k]=v
M.COL['gs']=(.75,1,.9);M.COL['ga']=M.COL['gb']=(.75,1,.9);M.COL['ae']=(1,.85,.6)
M.build([(S_hook,[(.1,'a1')],.05,855),(S_wins,[(.05,'a2')],.1,960),(S_horn,[(.2,'gs')],.1,960),(S_home,[(.1,'a3')],.12,960),(S_mom,[(.08,'a4')],.1,960),(S_go,[(.05,'a5')],.08,1120),(S_eyes,[(.05,'a6')],.3,970),
(S_hall,[(.05,'a7')],-1.8,960),(X_girl(look=(0,.9),look2=(0,-.05),sw=.8),[],1.88,940),(X_aro(AROK,'ae',look=(-.1,.1),brow=-.5,wide=.3,turn=-.15),[(.05,'ae')],.2,960),(X_girl('ga',brow=-.7,z=1.12),[(.1,'ga')],.25,940),(X_girl('gb',brow=-.9,z=1.45,look=(0,0),mc=0,zz=.04),[(.05,'gb')],.15,960),(X_aro(AROK,look=(0,0),look2=(0,.35),sw=.15,wide=1.1,brow=-.9,mouth=.2,z=1.35,zz=.05),[],.6,960),
(S_list,[(.05,'a8')],-1.0,960),(S_free,[],2.05,890),(X_aro(AROP,look=(-.6,.1),turn=-.25,mc=1,brow=-.8,lid=.12),[(.05,'a9')],-2.0,940),(S_mwin,[],2.2,940),(S_micbig,[(.05,'b1')],.1,960),(S_empty,[(.05,'b2')],.2,960),(S_end,[(.12,'b3')],2.15,960)])
if __name__=='__main__':M.main()
