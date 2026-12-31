"""Vertical Short: In This Town, Nobody Looks UP After 9 PM (2026-12-30 evening). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,cast,tuk
from tuk import *
D=M.D
HER=dict(skin=('eebd98','bd8670','8c5650'),iris='2f7f8a',hair='long',hk='3a2450',hl='8a5ab0',hs='221432',cloth=('fff0d8','ccb49c','ffffff'),coat=('ff7a4a','c04a34'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='d0504e')
NEI=dict(skin=('d8a684','a4745e','744a42'),iris='5a6a7a',hair='old',hk='cfc8cc',hl='f2eef0',hs='948c98',cloth=('f2e6cc','b8a68c','ffffff'),coat=('3f8a6a','265a48'),beard=1,age=1,glas=1,jaw=1.0,neck=1.06)
P1=dict(skin=('8a5a40','643c30','482a26'),iris='2a1a12',hair='curly',hk='1c1618',hl='4a3c3a',hs='0e0a0c',cloth=('f0c040','b4882a','ffe48a'),coat=('2f7f9a','1c5468'),jaw=1.05,neck=1.05,sw=.86)
P2=dict(skin=('ecc8ae','b98f7c','8a6258'),iris='5a7fa0',hair='bun',hk='e0dce4',hl='ffffff',hs='a8a2b4',cloth=('d84a7a','9a3058','f48aac'),age=1,fem=1,jaw=.92,cw=.96,neck=.84,sw=.76,lip='c06870')
P3=dict(skin=('f0c09a','c08a6c','8e5c50'),iris='3a7a5a',hair='short',hk='b8501e',hl='f09a4a',hs='7a2e12',cloth=('6a4aa8','442e74','9a7ad4'),jaw=1.02,neck=1.08,sw=.86)
SKY=[(0,'12082e'),(.45,'3a1a6a'),(.78,'8a3a8a'),(1,'e0707a')]
# ---------- stars that come in pairs
def _pairs():
    r=random.Random(12);Q=[]
    for s,n,md in((44,7,165),(26,16,104),(14,34,62)):
        k=0
        while k<n:
            x,y=r.uniform(675,1245),r.uniform(40,760)
            if all(math.hypot(x-a,(y-b)*1.35)>md*.62+m*1.5 for a,b,m,*_ in Q) and 694+s*1.7<x<1226-s*1.7:Q.append((x,y,s,r.uniform(-.28,.28),r.random()*6))
            k+=1
    return Q
PAIR=_pairs()
def spark(c,x,y,r,k='fff6d8',a=1):
    path(c,[(x,y-r),(x+r*.12,y-r*.12,x+r*.12,y-r*.12,x+r,y),(x+r*.12,y+r*.12,x+r*.12,y+r*.12,x,y+r),(x-r*.12,y+r*.12,x-r*.12,y+r*.12,x-r,y),(x-r*.12,y-r*.12,x-r*.12,y-r*.12,x,y-r)]);fill(c,k,a);el(c,x,y,r*.27,r*.27);fill(c,'ffffff',a)
def eye(c,x,y,s,op,lk=(0,0),q=1,k='ffe9a0'):
    """one glowing eye; op: how far the lids are open"""
    glow(c,x,y,s*2.6,'ffc860',.40*op);h=max(1.2,s*.62*op);A=lambda:path(c,[(x-s,y+s*.06*q),(x-s*.5,y-h*1.25,x+s*.45,y-h*1.25,x+s,y-s*.06*q),(x+s*.5,y+h*1.1,x-s*.45,y+h*1.1,x-s,y+s*.06*q)])
    A();fill(c,k,1,max(2,s*.12),'2a0c3a')
    if op>.15:
        c.save();A();c.clip();el(c,x+lk[0]*s*.3,y+lk[1]*s*.2,s*.50,s*.50);fill(c,'f08a20');el(c,x+lk[0]*s*.3,y+lk[1]*s*.2,s*.40,s*.42);fill(c,'ffb838');el(c,x+lk[0]*s*.3,y+lk[1]*s*.2,s*.15,s*.36);fill(c,'14061e');el(c,x-s*.16,y-s*.18,s*.09,s*.09);fill(c,'ffffff',.95);c.restore()
def stars(c,t,on=1,op=0,ev=0,lk=(0,0),mul=1,only=None):
    """on: brightness as stars, ev: 0 stars - 1 eyes, op: eyelids"""
    for i,(x,y,s,r,o) in enumerate(PAIR):
        if only and i>=only:break
        c.save();c.translate(x,y);c.rotate(r);tw=1+.22*sin(t*3.1+o)
        for q in(-1,1):
            X=q*s*(.95+.22*ev)
            if ev<1:spark(c,X,0,s*.62*tw*mul*max(.02,on),a=(1-ev)*cl(on*1.5))
            if ev>0 and op>0:eye(c,X,0,s*.86*(.7+.3*ev)*mul,op,lk,q)
        c.restore()
def dust(c):
    r=random.Random(5)
    for i in range(330):x,y=r.uniform(600,1320),r.uniform(0,900);z=r.random();el(c,x,y,1+2.2*z*z,1+2.2*z*z);fill(c,'ffe8f8',.35+.5*z)
def sky(c):
    vg(c,0,0,W,H,SKY)
    for x,y,a,s in((780,560,.30,.45),(960,380,.34,.5),(1150,200,.30,.45)):glow(c,x,y,430,'ff8ad0',a,s)
    dust(c)
def hback(c,x,y,s,t=0):
    """her from behind: coral coat, long hair"""
    c.save();c.translate(x,y+1.5*sin(t*1.7));c.scale(s,s);torso(c,{**HER,'cloth':(HER['coat'][0],HER['coat'][1],'ffa07a'),'coat':None});w=3*sin(t*1.4)
    P=[(0,-226),(-90,-222,-142,-160,-146,-70),(-160,40,-156,130,-160+w,226),(-136,262,-110,240,-84,280),(-50,246,-20,262,0,284),(24,256,60,242,88,280),(112,240,138,262,160+w,226),(156,130,160,40,146,-70),(142,-160,90,-222,0,-226)]
    path(c,P);fill(c,HER['hk'],1,7);c.save();path(c,P);c.clip();path(c,[(60,-240),(120,0,90,240,110,420),(240,420),(240,-240)]);fill(c,HER['hs'],.9)
    for i in range(9):a=-1+i/4;brush(c,[(a*20,-216),(a*110,-90),(a*124,120),(a*136+w,340)],6 if i%2 else 4,HER['hl'] if i%2 else INK,.6,.1,.1)
    c.restore();c.restore()
def roofs(c,y=880):
    for x,w,h,k in((590,150,150,'2a1450'),(735,120,60,'351a5e'),(1075,130,70,'351a5e'),(1195,150,170,'2a1450')):
        c.rectangle(x,y-h,w,600);fill(c,k,1,7);path(c,[(x-16,y-h),(x+w/2,y-h-90),(x+w+16,y-h)]);fill(c,'4a2474',1,7);c.rectangle(x+w*.34,y-h+46,w*.32,70);fill(c,'1a0a36',1,5);[c.rectangle(x+w*.34,y-h+58+j*18,w*.32,5) for j in range(3)];fill(c,'5a3488')
# ---------- umbrellas
def umb(c,x,y,r,k,k2,rot=0,stick=1):
    """from the front; the rim is at y"""
    c.save();c.translate(x,y);c.rotate(rot)
    if stick:c.rectangle(-5,-20,10,r*1.55);fill(c,'3a2440',1,4)
    c.rectangle(-5,-r*.86,10,30);fill(c,'3a2440',1,4);n=5;xs=[-r+2*r*i/n for i in range(n+1)];top=(0,-r*.74)
    P=[(-r,0),(-r*.94,-r*.52,-r*.45,-r*.74,0,-r*.74),(r*.45,-r*.74,r*.94,-r*.52,r,0)]
    for i in range(n,0,-1):P.append((xs[i]-r*.1,-r*.12,xs[i-1]+r*.1,-r*.12,xs[i-1],0))
    path(c,P);fill(c,k,1,8);c.save();path(c,P);c.clip()
    for i in range(n):
        if i%2:path(c,[top,(lerp(0,xs[i],.8),-r*.6,xs[i],-r*.3,xs[i],8),(xs[i+1],8),(xs[i+1],-r*.3,lerp(0,xs[i+1],.8),-r*.6,*top)]);fill(c,k2)
    path(c,[(r*.45,-r),(r*.75,-r*.4),(r*.7,20),(r*1.2,20),(r*1.2,-r)]);fill(c,INK,.25);brush(c,[(-r*.78,-r*.22),(-r*.6,-r*.5),(-r*.24,-r*.64)],12,'ffffff',.4);c.restore();c.restore()
def umbtop(c,x,y,r,k,k2,rot=0):
    """from above"""
    c.save();c.translate(x+14,y+20);el(c,0,0,r,r);fill(c,'0a0420',.45);c.restore();c.save();c.translate(x,y);c.rotate(rot);n=8;G=[(r*cos(2*pi*i/n),r*sin(2*pi*i/n)) for i in range(n)]
    P=[G[0]];[P.append((G[i][0]*.86+G[(i+1)%n][0]*.10,G[i][1]*.86+G[(i+1)%n][1]*.10,G[i][0]*.10+G[(i+1)%n][0]*.86,G[i][1]*.10+G[(i+1)%n][1]*.86,*G[(i+1)%n])) for i in range(n)]
    path(c,P);fill(c,k,1,8);c.save();path(c,P);c.clip();[(path(c,[(0,0),(G[i][0]*1.1,G[i][1]*1.1),(G[(i+1)%n][0]*1.1,G[(i+1)%n][1]*1.1)]),fill(c,k2)) for i in range(0,n,2)];[brush(c,[(0,0),g],4,INK,.6,1,1) for g in G];c.restore();el(c,0,0,11,11);fill(c,'ffe9a0',1,5);c.restore()
# ---------- street
def street(c):
    vg(c,0,0,W,H,[(0,'2a1258'),(.5,'7a3490'),(.7,'c8607e')])
    for x,w,h,k,rf in((600,190,560,'e8604e','7a2440'),(778,130,440,'2fa89a','14605e'),(1010,130,430,'f0a03a','a0561e'),(1130,200,570,'5a5ad0','2e2a80')):
        c.rectangle(x,700-h,w,h+40);fill(c,k,1,7);c.rectangle(x+w*.72,700-h,w*.28,h+40);fill(c,INK,.22);path(c,[(x-14,700-h),(x+w/2,700-h-84),(x+w+14,700-h)]);fill(c,rf,1,7)
        for j in range(3):
            for i in range(2):
                a,b=x+22+i*(w-44)*.55,740-h+j*128;c.rectangle(a,b,(w-44)*.42,78);fill(c,'2a1440',1,6);[(c.rectangle(a+4,b+8+q*17,(w-44)*.42-8,9),fill(c,'c8a4d8',.8)) for q in range(4)]
    path(c,[(560,720),(1360,720),(1360,1100),(560,1100)]);fill(c,'4a2a6e',1,7)
    for j in range(6):
        for i in range(9):x=560+i*96+(j%2)*48;rrect(c,x,734+j*56,88,46,14);fill(c,'5c3882' if (i+j)%3 else '6c4494',1,3)
def lamp(c,x,y,s=1,on=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-7,0,14,600);fill(c,'241038',1,5);path(c,[(-46,0),(-28,-56),(28,-56),(46,0)]);fill(c,'241038',1,6);c.restore();glow(c,x,y+40,300*s,'ffc060',.55);vg(c,0,0,0,0,[(0,'ffffff'),(1,'ffffff')])
    path(c,[(x-40*s,y+4),(x+40*s,y+4),(x+190*s,y+620*s),(x-190*s,y+620*s)]);fill(c,'ffd070',.13)
def banner(c,y=40,s=1.,sw=0):
    c.save();c.translate(960,y);c.rotate(sw);c.scale(s,s);brush(c,[(-420,-26),(-250,-6),(0,0),(250,-6),(420,-26)],7,INK,1,1,1);rrect(c,-262,-6,524,150,14);fill(c,'ffd23a',1,9);rrect(c,-248,8,496,122,8);line(c,5,'1a1220');txt(c,'AFTER 9 PM',0,56,50,'1a1220');txt(c,'EYES DOWN',-22,116,60,'d8262e');path(c,[(196,66),(222,66),(222,90),(240,90),(209,122),(178,90),(196,90)]);fill(c,'d8262e',1,4);c.restore()
def down(c,p,x,y,s,t,o=0,lift=0,**k):
    """person who stares at the ground; lift 0..1 the eyes rise"""
    act(c,p,x,y+5*abs(sin(t*4.2+o)),s,t,look=(0,lerp(2.1,-1.2,lift)),lid=lerp(.70,0,lift),tilt=.02*sin(t*4.2+o),bl=0,o=o,**k)
def S_hook(c,t,u,d):
    """a whole street under umbrellas, dry night, everybody stares at the ground; one looks up and gets covered"""
    cam(c,1.03+.055*u,960,500);bgp(c,'street',2);lamp(c,705,190,.8);lamp(c,1215,190,.8);banner(c,18,1.0,.012*sin(t*2))
    for p,x,o in((P3,750,.4),(P2,965,1.9),(P1,1180,3.)):down(c,p,x,395,.40,t,o);umb(c,x,338,150,*{.4:('3fb0c8','2a8098'),1.9:('f08a3a','c8621e'),3.:('8ad060','5aa038')}[o],.05*sin(t*2.1+o))
    q=ss(u,.55,.80);h=ss(u,1.08,1.24);sl=ss(u,.12,.0)
    down(c,P2,745,650,.62,t,.7);umb(c,745,560,215,'e8406a','ff9ab4',-.07+.03*sin(t*2))
    down(c,P1,1185,640,.64,t,2.2);umb(c,1185,545,220,'2fa8b8','9ae8e0',.07+.03*sin(t*2+1))
    down(c,P3,960,620,.92,t,1.3,lift=q*(1-ss(u,1.3,1.5)),brow=-.3*q,wide=.5*q)
    y=lerp(470,640,h)+7*math.exp(-max(0,u-1.24)*8)*sin(u*50)*(u>1.24);umb(c,960,y,300,'ffd23a','ff8a2a',lerp(.05,-.02,h)+.02*sin(t*2.3),0)
    # a pale light passes over them from above
    X=lerp(560,1360,(u*.42)%1);path(c,[(X-40,-20),(X+60,-20),(X+210,1100),(X-160,1100)]);fill(c,'fff0b0',.12);vig(c,.25)
def clock_(c,x,y,r,h,m):
    el(c,x,y,r*1.12,r*1.12);fill(c,'2a1440',1,8);el(c,x,y,r,r);fill(c,'fff0c8',1,6)
    for i in range(12):a=i*pi/6;brush(c,[(x+r*.8*sin(a),y-r*.8*cos(a)),(x+r*.92*sin(a),y-r*.92*cos(a))],11 if i%3==0 else 6,INK,1,1,1)
    for a,l,w in(((h+m/60)*pi/6,.52,20),(m*pi/30,.78,13)):brush(c,[(x-.1*r*sin(a),y+.1*r*cos(a)),(x+l*r*sin(a),y-l*r*cos(a))],w,'d8262e',1,1,.7)
    el(c,x,y,14,14);fill(c,INK)
def S_move(c,t,u,d):
    """Monday, daytime: she arrives with a box; the neighbour's sign is already there"""
    cam(c,1.03+.05*u,960,470);bgp(c,'dayst',3);act(c,HER,960,340,1.02,t,look=(lerp(-.6,.1,ss(u,.3,.5)),-.2),smile=1.4,brow=.2,mouth=.0)
    c.save();c.translate(960,760+6*sin(t*5));c.rotate(.02*sin(t*4));c.rectangle(-210,-120,420,330);fill(c,'d89a5a',1,9);c.rectangle(-210,-120,420,60);fill(c,'b8783e',1,7);c.rectangle(-34,-120,68,330);fill(c,'f0d8a0',.9,4);c.restore()
    for q in(-1,1):grip(c,{**HER,'cloth':(HER['coat'][0],HER['coat'][1],'ffa07a')},960+q*206,770+6*sin(t*5),.62,q)
    vig(c,.15)
def dayst(c):
    street(c);c.save();c.rectangle(0,0,W,H);fill(c,'e8ecf0',.42);c.restore()
    for x,y,a in((640,60,170),(820,20,200),(1010,70,190),(1200,30,210),(740,130,120),(1130,140,140)):el(c,x,y,a,70);fill(c,'dfe4ea',1)
def S_top(c,t,u,d):
    """seen from the sky: only umbrellas, then one face"""
    q=ss(u,d*.16,d*.50);cam(c,1.0+.10*u,960,470);bgp(c,'cobble')
    act(c,HER,960,400,.86,t,look=(0,lerp(.8,-.05,q)),lid=.35*(1-q),wide=.55*q,brow=.25,mouth=.12*q,bl=0)
    U=[(690,180,150,('e8406a','ff9ab4')),(1230,150,160,('2fa8b8','9ae8e0')),(700,760,170,('3f8ae0','9ac8ff')),(1240,740,165,('8ad060','d0f0a0')),(960,980,170,('b060e0','e0b0ff')),(960,-60,150,('f08a3a','ffd08a'))]
    for i,(x,y,r,k) in enumerate(U):a=i*1.1;umbtop(c,x+(x-960)*.07*u+10*sin(t*2+a),y+(y-450)*.07*u+8*cos(t*2+a),r,*k,t*.25+a)
    umbtop(c,lerp(960,1330,q),lerp(420,300,q),lerp(330,250,q),'ffd23a','ff8a2a',.3+q*1.2)
    glow(c,960,400,560,'ffe0a0',.22*q);vig(c,.4)
def cobble(c):
    c.rectangle(0,0,W,H);fill(c,'2c1650');r=random.Random(3)
    for j in range(16):
        for i in range(9):x=590+i*88+(j%2)*44;rrect(c,x+r.uniform(-3,3),j*70-10,80,62,20);fill(c,r.choice(('4a2c74','553482','402668')),1,4)
def S_stars(c,t,u,d):
    cam(c,1.02+.05*u,960,430);bgp(c,'sky');stars(c,t,on=1+.3*sin(u*3));c.save();roofs(c,960);c.restore();hback(c,960,850,.50,t);vig(c,.2)
def S_wow(c,t,u,d):
    cam(c,1.06+.06*u,960,430);bgp(c,'sky',4);act(c,HER,960,430,1.5,t,look=(.0,-1.25),wide=.6,brow=.35,smile=.9,bl=0,tilt=-.03);glow(c,960,40,760,'ffd8ff',.42)
    for q in(-1,1):
        for a,b,r in((-7,-8,7),(8,-4,5)):spark(c,960+q*54*.94*1.5+a*1.5,430+b*1.5+3,r*1.5*(1+.3*sin(t*5+a)))
    vig(c,.25)
# ---------- the neighbour's kitchen, daytime, grey clouds in the window
def cloudwin(c,x,y,w,h,t=0):
    c.rectangle(x-20,y-20,w+40,h+40);fill(c,'fff4e0',1,8);c.save();c.rectangle(x,y,w,h);c.clip();vg(c,x,y,w,h,[(0,'8a94a8'),(1,'c4ccd6')])
    for a,b,r,k in((.1,.25,.34,'a8b2c2'),(.55,.15,.40,'b4bcca'),(.95,.3,.36,'a0aaba'),(.3,.6,.42,'d4dae2'),(.8,.7,.44,'cad2dc'),(.05,.9,.36,'e2e6ec')):el(c,x+w*a+14*sin(t*.8+a*9),y+h*b,w*r,h*r*.6);fill(c,k,1,4,'7a8498')
    c.restore();c.rectangle(x,y,w,h);line(c,7);c.rectangle(x+w/2-6,y,12,h);fill(c,'fff4e0',1,4)
def nk(c):
    vg(c,0,0,W,H,[(0,'f4a884'),(1,'e07a5c')])
    for x in range(560,1360,80):
        for y in range(30,760,90):el(c,x+(y//90%2)*40,y,9,9);fill(c,'ffd8b8',.8)
    cloudwin(c,980,70,250,300)
    for q in(-1,1):path(c,[(1105+q*170,30),(1105+q*96,40),(1105+q*120,220,1105+q*150,300,1105+q*168,400),(1105+q*206,400),(1105+q*206,30)]);fill(c,'2f8f8a',1,7)
    c.rectangle(660,90,230,16);fill(c,'8a4a34',1,6)
    for i,(k,h) in enumerate((('2f8f8a',70),('ffe08a',54),('6a4aa8',80))):rrect(c,676+i*70,90-h,56,h,10);fill(c,k,1,5)
    c.rectangle(560,760,800,400);fill(c,'9a4a3c',1,7)
def table(c,y=800):
    c.rectangle(560,y,800,400);fill(c,'fff0d0',1,8)
    for i in range(9):
        for j in range(4):
            if (i+j)%2:c.rectangle(560+i*92,y+4+j*70,92,70);fill(c,'e8604e',.75)
    c.rectangle(560,y,800,10);fill(c,'ffffff',.8)
def mug(c,x,y,s,r=0,steam=0,t=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.new_path();c.arc(62,4,34,0,2*pi);line(c,26);c.new_path();c.arc(62,4,34,0,2*pi);line(c,13,'3f8ae0');path(c,[(-60,-66),(60,-66),(52,66),(-52,66)]);fill(c,'3f8ae0',1,7);path(c,[(22,-66),(60,-66),(52,66),(18,66)]);fill(c,'2a62ac');el(c,0,-66,60,16);fill(c,'6a3a22',1,6)
    if steam:
        for q in(-1,0,1):brush(c,[(q*26,-90),(q*26+10*sin(t*3+q),-126),(q*26-10*sin(t*3+q),-164)],9,'ffffff',.6)
    c.restore()
def nh(p=NEI):return {**p,'cloth':(p['coat'][0],p['coat'][1],'6ab494')}
def S_told(c,t,u,d):
    cam(c,1.03+.05*u,960,480);bgp(c,'nk',2);act(c,NEI,1040,330,1.0,t,look=(-.55,.3),turn=-.2,smile=.7,brow=.2,mouth=0);c.save();c.rectangle(0,0,W,806);c.clip();mug(c,1075,730-4*sin(t*2),.85,0,1,t);grip(c,nh(),1010,742-4*sin(t*2),.62);c.restore();table(c)
    hback(c,768,690,.86,t);c.save();c.translate(870,250);g=1+.05*sin(t*5);a=ss(u,.12,.28);c.scale(g*a+.01,g*a+.01);smooth(c,[(-96,0),(-80,-58),(0,-78),(80,-58),(96,0),(80,54),(10,70),(-40,120),(-44,64),(-80,50)]);fill(c,'2a1258',1,8);[spark(c,x,y,r) for x,y,r in((-36,-14,30),(36,-14,30),(0,34,16))];c.restore();vig(c,.2)
CK=.44
def S_drop(c,t,u,d):
    """close on the cup: it slips, falls, bursts"""
    k=d*CK;q=cl(u/k);y=lerp(330,850,q*q);j=9*math.exp(-max(0,u-k)*8)*sin(u*90) if u>k else 0
    cam(c,1.08+.05*u,960,520,j,j);vg(c,0,0,W,H,[(0,'e07a5c'),(1,'a84a3c')]);[(c.rectangle(560+i*110,0,54,900),fill(c,'ffd8b8',.12)) for i in range(8)];c.rectangle(560,860,800,300);fill(c,'5a8a9a',1,8)
    for i in range(8):
        for z in range(2):c.rectangle(560+i*110,872+z*110,104,104);fill(c,'6aa0b0' if (i+z)%2 else 'e8f4f4',1,4)
    a=ss(u,0,.12);palm(c,nh(),960+40,-60+20*a+10*sin(t*30),1.15,pi-.12,1)
    if u<k:
        mug(c,960+20*q,y,1.5,q*1.5)
    else:
        v=u-k;r=random.Random(4);el(c,960,880,min(300,900*v),min(46,150*v));fill(c,'6a3a22',1,6)
        for i in range(15):
            an=r.uniform(-pi,0);sp=r.uniform(300,900);X=960+cos(an)*sp*min(v,.5);Y=min(890+r.uniform(-10,30),860+sin(an)*sp*v+1500*v*v);c.save();c.translate(X,Y);c.rotate(r.uniform(0,6)+v*r.uniform(-9,9)*(v<.5));z=r.uniform(.7,1.6);path(c,[(-26*z,-14*z),(20*z,-26*z),(30*z,14*z),(-10*z,24*z)]);fill(c,'3f8ae0' if i%3 else 'ffffff',1,6);c.restore()
        for i in range(12):an=-pi*i/11;L=ss(v,0,.14);A=1-ss(v,.14,.32);brush(c,[(960+cos(an)*110,850+sin(an)*70),(960+cos(an)*(130+170*L),850+sin(an)*(90+170*L))],12,'ffffff',A)
    vig(c,.3)
def nei(k,z=1.4,look=(0,0),brow=-.7,wide=.9,dk=0,x=960,dz=.06,y=430):
    def f(c,t,u,d):
        cam(c,1.03+dz*u,960,450);bgp(c,'nk',6);act(c,NEI,x,y,z,t,look=look,mouth=tk(k,t)*1.1,brow=brow,wide=wide,bl=0,tilt=.012*sin(t*9)*wide)
        if dk:dim(c,'1c0a40',dk);glow(c,960,900,560,'ffb060',.25)
        vig(c,.3+dk)
    return f
def sheet(c):
    vg(c,0,0,W,H,[(0,'f4a884'),(1,'e07a5c')])
def S_cal(c,t,u,d):
    """nine years of calendar pages, a cloud on every day"""
    q=u/d;cam(c,lerp(1.42,1.0,ss(q,0,1)),960,lerp(300,440,q));bgp(c,'sheet')
    for j in range(3):
        for i in range(3):
            n=j*3+i;x,y=672+i*200,46+j*268;c.rectangle(x+8,y+10,176,240);fill(c,INK,.3);c.rectangle(x,y,176,240);fill(c,'fffaf0',1,6);c.rectangle(x,y,176,54);fill(c,('d8404a','2f8f8a','6a4aa8')[(i+j)%3],1,5);txt(c,str(2018+n),x+88,y+42,42,'ffffff')
            for a in range(4):
                for b in range(4):
                    X,Y=x+26+a*41,y+82+b*43;[(el(c,X+dx,Y+dy,r,r*.85),fill(c,'8a94a8')) for dx,dy,r in((-9,3,10),(0,-3,12),(10,3,10))]
    k=ss(u,d*.42,d*.52)
    if k>0:
        c.save();c.translate(960,420);c.rotate(-.09);z=1.4-.5*k;c.scale(z,z);rrect(c,-250,-76,500,152,18);fill(c,'2a1258',.92*k,10);txt(c,'CLOUDY',0,40,112,'ffffff',a=k);c.restore()
    vig(c,.25)
def S_what(c,t,u,d):
    q=ss(u,d*.3,d*.7);cam(c,1.04+.07*u,960,440);bgp(c,'nk',6);act(c,HER,960,420,1.42,t,look=(lerp(.1,.55,q),lerp(0,-.75,q)),mouth=tk('he1',t),brow=-.8,wide=.5,bl=0);vig(c,.35)
def S_curt(c,t,u,d):
    """he pulls the curtain shut while he asks"""
    q=ss(u,.05,.50);cam(c,1.02+.05*u,960,450);bgp(c,'nk',3);cloudwin(c,980,70,250,300,t)
    X=lerp(1290,965,q);path(c,[(X,20),(1320,20),(1320,420),(X-10+8*sin(t*9),420)]);fill(c,'2f8f8a',1,8);[brush(c,[(lerp(X,1320,i/5),24),(lerp(X,1320,i/5)-8,220),(lerp(X,1320,i/5),416)],8,'1c5e5c',.8,1,1) for i in range(1,5)]
    dim(c,'1c0a40',.42*q);act(c,NEI,900,440,1.34,t,look=(lerp(.9,.1,ss(u,.45,.65)),lerp(-.6,.0,ss(u,.45,.65))),mouth=tk('ne3',t)*.9,brow=-.6,wide=.75,bl=0,turn=.1);glow(c,900,980,520,'ffb060',.22);vig(c,.5)
def S_think(c,t,u,d):
    """into her eye: the stars are still in it, two by two"""
    q=ss(u,0,d);cam(c,1.0+.22*q,960,440);vg(c,0,0,W,H,[(0,'bd8670'),(.3,'eebd98'),(1,'d8a080')])
    ey=430;A=lambda:path(c,[(660,470),(740,250,1130,220,1262,440),(1160,640,780,650,660,470)]);A();fill(c,'f4ecf0',1,6);c.save();A();c.clip();el(c,960,ey,196,202);fill(c,'1c5460',1,9);el(c,960,ey,176,182);fill(c,'2f7f8a')
    for i in range(40):a=i*pi/20;brush(c,[(960+92*cos(a),ey+94*sin(a)),(960+168*cos(a),ey+174*sin(a))],6,'6ac8c8' if i%2 else '1f5f6a',.75)
    el(c,960,ey,126,130);fill(c,'14082a')
    c.save();el(c,960,ey,122,126);c.clip();c.translate(960,ey+4);c.scale(.40,.40);c.translate(-960,-400);b=1-ss(u,d*.70,d*.78)+ss(u,d*.88,d*.96);stars(c,t,on=b,mul=1.25);c.restore()
    path(c,[(600,100),(1320,100),(1320,470),(1262,440),(1130,250,740,280,660,470),(600,470)]);fill(c,'8c5650',.45);c.restore()
    brush(c,[(640,480),(760,300),(960,238),(1160,300),(1275,444)],34,INK,1,.4,.5);[brush(c,[(700+i*88,350-abs(3-i)*-22-60),(676+i*94,270-abs(3-i)*-24-70)],15,INK,1,1,.1) for i in range(7)];brush(c,[(690,520),(960,632),(1235,500)],9,'8c5650',1);brush(c,[(660,110),(900,30),(1270,130)],52,HER['hk'],1,.3,.2);vig(c,.35)
def S_blink(c,t,u,d):
    """the sky again: all the stars go out at once, and open"""
    s=t-u;k=VO['a7']-s+.18;op=ss(u,k+.42,k+.78);cl_=ss(u,k-.10,k+.04);z=ss(u,k+.4,d)
    b2=1.;e=u-(k+1.55)
    if 0<e<.26:b2=abs(1-e/.13)
    cam(c,1.03+.03*u+.10*z,960,410,*([4*sin(u*70)*math.exp(-(u-k-.5)*4)]*2 if u>k+.5 else (0,0)));bgp(c,'sky')
    if u<k+.06:stars(c,t,on=1-cl_)
    else:
        dim(c,'08021c',.35)
        if op>0:stars(c,t,ev=1,op=op*b2,on=0,lk=(0,.5),mul=1.08)
        g=ss(u,k+.86,k+1.12)*b2   # and then the big one behind them
        if u>k+.80:
            A=ss(u,k+.80,k+.92);c.push_group();glow(c,960,330,620,'08021c',1.6,.62);glow(c,960,330,480,'08021c',1.4,.6);c.pop_group_to_source();c.paint_with_alpha(A)
            for q in(-1,1):c.save();c.translate(960+q*142,330);c.rotate(q*.10);eye(c,0,0,108,max(.02,g),(-q*.12,.75),q);c.restore()
    c.save();c.translate(0,60*z);roofs(c,1000);hback(c,960,880,.50,t);c.restore();vig(c,.35)
    a=ss(u,k+1.02,k+1.18)
    if a>0:c.save();c.identity_matrix();vg(c,0,1200,OW,740,[(0,'0c0424',0),(.2,'0c0424',.92*a),(1,'0c0424',a)]);txt(c,'Would you look',540,1470,104,'ffffff',a=a);txt(c,'AGAIN?',540,1650,190,'ffd23c',a=ss(u,k+1.16,k+1.30));c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B'):M.__dict__[k]=v
M.COL['ne']=(.62,1,.80);M.COL['he']=(1,1,1)
SH=[(S_hook,[(0,'a1')],.30),(S_move,[(.08,'a2')],.35),(S_top,[(.10,'a2b')],.75),(S_stars,[(.25,'a3')],.55),(S_wow,[(.10,'a3b')],.65),(S_told,[(.08,'a4')],.30),(S_drop,[(.05,'a4b')],.45),
(nei('ne1',1.72,(0,.0),-.8,1.1),[(.12,'ne1')],.45),(S_cal,[(.08,'ne2')],.40),(S_what,[(.08,'he1')],.55),(S_curt,[(.25,'ne3')],.50),(S_think,[(.35,'a6')],1.0),(S_blink,[(.75,'a7')],2.05)]
M.build(SH)
if __name__=='__main__':M.main()
