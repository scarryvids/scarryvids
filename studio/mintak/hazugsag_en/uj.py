"""Vertical Short: In This Town, You Get ONE Lie a Day (2026-12-30 morning). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import inspect,st
# mouth that can vanish: p['nm'] 0 = normal, 1 = smooth skin
_s=inspect.getsource(st.face)
_a="    my=126;lipc=p.get('lip',sd2)\n";_b="    brush(c,[(X(-14,1.3),ly+3),(X(0,1.3),ly+6),(X(15,1.3),ly+3)],3,sd2,.8)\n"
assert _a in _s and _b in _s
_s=_s.replace(_a,"    nm=p.get('nm',0)\n    c.push_group();c.save();c.translate(X(0,1.3),132);c.scale(max(.02,1-nm),1-.4*nm);c.translate(-X(0,1.3),-132)\n"+_a).replace(_b,_b+"    c.restore();c.pop_group_to_source();c.paint_with_alpha(cl((1-nm)*3))\n    if nm>.5:smooth(c,[(X(-40,1.3),118),(X(0,1.3),110),(X(34,1.3),118),(X(30,1.3),142),(X(0,1.3),150),(X(-38,1.3),142)]);fill(c,'ffffff',.05*nm)\n")
exec(_s,st.__dict__)
import film as M,cast,tuk
from tuk import *
D=M.D
Y=dict(w='ffd23c',w2='f2b21e',tile='fff3c4',cab='3aa6a0',cab2='23716e',top='fff8e6',red='e8503a')
UNC=dict(skin=('f0c09a','c08a6c','8e5c50'),iris='3a7a5a',hair='short',hk='c2521e',hl='f49a4a',hs='842f12',cloth=('2f8f8a','1f5f62','5abcb2'),jaw=1.06,neck=1.12)
LIA=dict(skin=('c98e62','93603f','683f30'),iris='4a2c18',hair='old',hk='3a2620',hl='6a4a40',hs='1c1210',cloth=('f4e8d0','bca88c','ffffff'),coat=('8a4ab0','5a2c7a'),jaw=1.06,neck=1.1)
DADD=dict(skin=('dca47e','a86f56','764a40'),iris='4a3020',hair='curly',hk='2c2026',hl='5c4650',hs='160f14',cloth=('3a58a0','243a70','6484cc'),jaw=1.,neck=1.05,glas=1)
MOM=dict(skin=('f4cdb0','c29078','905e58'),iris='3a8a6a',hair='long',hk='a83c22',hl='ee7e48',hs='6a2014',cloth=('f6f0e2','c4b8a8','ffffff'),coat=('5ab88c','36805e'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='cc4a4a')
KD={**KIDP,'cloth':('e85a4a','a8342e','ff8a74'),'hk':'c2502a','hl':'f08850','hs':'7c2c16','bow':('4ac0c8','268088')}
COP=dict(skin=('c4ccd0','8794a0','5a6676'),iris='2a3644',hair='ball',hk='242430',hl='4a4a5a',hs='14141c',cap=('26356e','182248','0e1630'),cloth=('30427e','1e2a56','5468a8'),jaw=.94,cw=.95,neck=1.15,tired=1)
OL=dict(skin=('e8c4ac','b88e7a','866054'),iris='5a7fa0',hair='bun',hk='dcd8e0',hl='ffffff',hs='a29cb0',cloth=('d86a90','9a4068','f4a6bc'),age=1,fem=1,jaw=.92,cw=.96,neck=.84,sw=.8,lip='c06870')
SHO=dict(skin=('8a5a40','643c30','482a26'),iris='2a1a12',hair='cap',hk='1c1618',hl='4a3c3a',hs='0e0a0c',cap=('e85a3a','a83420','74200f'),cloth=('3aa060','22683e','6acc8c'),jaw=1.05,neck=1.1)
# ---------- places
def rainwin(c,x,y,w,h,night=0):
    c.rectangle(x-22,y-22,w+44,h+44);fill(c,'ffffff',1,8);vg(c,x,y,w,h,[(0,'7a94b4'),(1,'b4c8d6')] if not night else [(0,'101a44'),(1,'2c3f7a')]);c.rectangle(x,y,w,h);line(c,6)
    c.save();c.rectangle(x,y,w,h);c.clip();r=random.Random(5)
    for i in range(6):q=x+r.random()*w;el(c,q,y+h,60,h*.35);fill(c,'5a8a7a' if not night else '14204a',.9)
    for i in range(40):a,b=x+r.random()*w,y+r.random()*h;brush(c,[(a,b),(a-10,b+34)],4,'ffffff',.55,1,.3)
    c.restore();c.rectangle(x+w/2-6,y,12,h);fill(c,'ffffff',1,4);c.rectangle(x,y+h/2-6,w,12);fill(c,'ffffff',1,4)
def kit(c,night=0):
    vg(c,0,0,W,H,[(0,Y['w']),(1,Y['w2'])]);[(c.rectangle(x,0,26,700),fill(c,'ffffff',.16)) for x in range(0,W,72)]
    rainwin(c,690,120,230,270,night)
    c.rectangle(1010,250,300,20);fill(c,Y['cab2'],1,6)
    for i,(k,h) in enumerate((('e8503a',86),('ffffff',66),('3aa6a0',94),('f08a3a',72))):rrect(c,1024+i*62,250-h,50,h,10);fill(c,k,1,5);c.rectangle(1030+i*62,250-h-14,38,16);fill(c,'5a3a2a',1,4)
    for y in range(5):
        for x in range(12):c.rectangle(600+x*66,440+y*52,62,48);fill(c,Y['tile'] if (x+y)%3 else 'ffe07a',1,3)
    c.rectangle(560,690,800,34);fill(c,Y['top'],1,7);c.rectangle(560,724,800,400);fill(c,Y['cab'],1,7);[(rrect(c,620+i*180,760,150,300,10),fill(c,Y['cab2'],.5,5)) for i in range(4)]
def kitd(c):kit(c)
def kitn(c):
    kit(c,1);c.rectangle(0,0,W,H);fill(c,'2a1a5a',.42);glow(c,960,40,900,'ffcc60',.55)
def hall(c):
    vg(c,0,0,W,H,[(0,'38306e'),(1,'584690')]);[(c.rectangle(x,0,24,H),fill(c,'ffffff',.05)) for x in range(0,W,70)]
    c.rectangle(0,820,W,300);fill(c,'2c2456',1,7)
def rainst(c):
    vg(c,0,0,W,H,[(0,'5a7a9a'),(.6,'a8c0cc'),(1,'8098a8')])
    for x,w,h,k in((600,190,560,'c86a5a'),(790,170,470,'e0a84a'),(960,180,600,'5a9a94'),(1140,190,500,'b0709a')):
        c.rectangle(x,720-h,w,h);fill(c,k,1,7);[(c.rectangle(x+24+i*78,760-h+j*130,52,76),fill(c,'fff0c0' if (i+j)%2 else '3a4a6a',1,5)) for i in range(2) for j in range(4)]
    c.rectangle(560,720,800,400);fill(c,'5c6c7c',1,7)
def rain(c,t,n=60,a=.6,v=1300,k='e8f4ff',w=4):
    r=random.Random(2)
    for i in range(n):z=.5+.5*r.random();x=640+r.random()*700;y=(r.random()*1200+t*v*z)%1200-60;brush(c,[(x,y),(x-14*z,y+58*z)],w*z,k,a*z,1,.3)
# ---------- tally: how many lies
def tally(c,x,y,s,n,q=1,t=0):
    """yellow ticket LIES n/1, the number stamps in"""
    c.save();c.translate(x,y);c.rotate(-.05);z=s*(1+.35*(1-q));c.scale(z,z);rrect(c,-190,-62,380,136,24);fill(c,INK,.4);rrect(c,-196,-72,380,136,24);fill(c,'ffffff' if n<2 else 'ff3b30',1,8);txt(c,'LIES',-78,24,76,'1a1220' if n<2 else 'ffffff');txt(c,f'{n}/1',96,28,92,'e8402c' if n<2 else 'fff04a');c.restore()
def spoon(c,x,y,r,s=1,milk=1):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);brush(c,[(30,0),(250,0)],26,INK,1,1,1);brush(c,[(30,0),(250,0)],15,'d4dce4',1,1,1);el(c,0,0,66,42);fill(c,'d4dce4',1,7);el(c,0,-6,54,28);fill(c,'fffdf4' if milk else 'a8b4c0',1,3)
    if milk:[(c.new_path(),c.arc(a,b,11,0,2*pi),line(c,9,k)) for a,b,k in((-24,-10,'e8503a'),(8,-14,'f0a02a'),(26,-4,'3aa6a0'),(-4,0,'e8503a'))]
    c.restore()
def bowl(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,0,210,52);fill(c,'fffdf4',1,8);[(c.new_path(),c.arc(a,b,15,0,2*pi),line(c,12,k)) for a,b,k in((-110,-6,'e8503a'),(-50,14,'f0a02a'),(10,-12,'3aa6a0'),(70,12,'e8503a'),(120,-6,'f0a02a'))];path(c,[(-210,4),(-190,190,190,190,210,4),(120,64,-120,64,-210,4)]);fill(c,'e8503a',1,8);c.restore()
# ---------- shots
def S_hook(c,t,u,d):
    """breakfast, no mouth: the spoon bumps against smooth skin"""
    b=(u*1.55+.14)%1;hit=math.exp(-max(0,b-.42)*16) if b>.42 else 0;p=ss(b,.0,.42)-ss(b,.62,1.);z=1.10+.10*ss(u,d*.5,d*.62)+.03*u
    cam(c,z,960,470);bgp(c,'kitd',3);act(c,{**UNC,'nm':1},960-7*hit,400-5*hit,1.42,t,look=(.25,.95*p+.2),wide=.55+.5*hit,brow=-.3-.5*hit,bl=0,tilt=-.03*hit)
    X=lerp(1210,1000,p);YY=lerp(800,584,p);r=.42-.10*p;spoon(c,X,YY,r,.92);grip(c,UNC,X+230*cos(r)*.92,YY+230*sin(r)*.92,.92,1)
    for i in range(5):   # milk that finds no way in
        q=(b-.42)*1.9-i*.05
        if 0<q<1:el(c,985+(i-2)*34*(1+q),600+q*q*330-40*q,9,13);fill(c,'ffffff',1,4)
    vig(c,.2)
def S_two(c,t,u,d):
    """second lie of the day: the mouth zips away"""
    k=d*.50;q=ss(u,k,k+.16);n=1 if u<d*.24 else 2;j=5*math.exp(-max(0,u-k)*9)*sin(u*80) if u>k else 0
    cam(c,1.06+.05*u+.10*q,960,440,j,j);bgp(c,'rainst',4);rain(c,t,46,.5);act(c,{**LIA,'nm':q,'_t':0},960,420,1.34,t,look=(.0,0),wide=.95*q,brow=-.9*q,mouth=(.5+.5*sin(u*21))*(1-q),smile=0,bl=0)
    a=ss(u,.02,.12) if n==1 else ss(u,d*.24,d*.24+.12);tally(c,960,120,.98,n,a);vig(c,.25)
def S_row(c,t,u,d):
    """bus stop, all without mouths, all turn to you"""
    cam(c,1.0+.09*u,960,470);bgp(c,'rainst',2);g=ss(u,.12,.4)
    for p,x,y,s,o in((SHO,780,360,.74,0),(OL,1150,400,.72,1.3),(UNC,960,560,.86,2.2)):act(c,{**p,'nm':1},x,y,s,t,look=(lerp((960-x)/300+.7,(960-x)/500,g),.1),wide=.35*g,brow=-.2,bl=0,o=o)
    c.rectangle(600,-10,720,70);fill(c,'e8503a',1,8);rain(c,t,60,.6);vig(c,.35)
def paper_(c):
    """the child's picture: mum, dad, me... and somebody tall behind dad"""
    rrect(c,-250,-190,500,390,10);fill(c,'fffdf2',1,7);G=lambda P,k,w=9:brush(c,P,w,k,.95,.7,.7)
    for i in range(9):G([(-230,150+i*4),(-80,140+i*5),(90,154+i*3),(230,146+i*4)],'5ab84a',6)
    r=random.Random(8);el(c,-196,-140,26,26);fill(c,'ffd23c',1,4,'e8a020')
    X=128;[G([(X-20+r.uniform(-6,6),140),(X-14+r.uniform(-9,9),0),(X+r.uniform(-9,9),-120)],'4a4652',8) for _ in range(9)];el(c,X-4,-134,31,36);fill(c,'5a5662',1,5);[(el(c,X-4+q*11,-140,5,6),fill(c,'ffffff')) for q in(-1,1)];G([(X-22,-70),(X-66,-20),(X-80,44)],'4a4652',8);G([(X+14,-70),(X+58,-10),(X+62,70)],'4a4652',8)
    for x,h,k,hk in((-150,86,'3aa676','c8401e'),(60,92,'3a58c0','2c2026'),(-46,52,'e8503a','c8602a')):
        y=146-h;[G([(x+q*12,146),(x+q*8,y+20)],k,8) for q in(-1,1)];path(c,[(x-28,y+36),(x+28,y+30),(x+14,y-26),(x-12,y-26)]);fill(c,k,.9,5,k);[G([(x,y-10),(x+q*46,y+10+q*6)],k,7) for q in(-1,1)];el(c,x,y-54,34,32);fill(c,'ffd8b8',1,6,'5a3a2a');G([(x-32,y-66),(x-6,y-94),(x+30,y-70)],hk,18);[(el(c,x+q*12,y-58,4.5,6),fill(c,'1a1220')) for q in(-1,1)];c.new_path();c.arc(x,y-50,16,.3,pi-.3);line(c,5,'e8402c')
        if x==60:[(el(c,x+q*13,y-58,11,11),line(c,4,'1a1220')) for q in(-1,1)]
def S_mom(c,t,u,d):
    cam(c,1.04+.04*u,960,470);bgp(c,'kitd',3);act(c,MOM,1050,330,1.04,t,look=(-.5,.7),turn=-.2,smile=.9,brow=.1,lid=.1);kid(c,KD,800,640,.78,t,look=(.5,-.7),smile=1.4,wide=.2,mouth=.25);vig(c,.2)
def S_draw(c,t,u,d):
    q=ss(u,0,.22);cam(c,1.0+.10*u,1000,lerp(430,470,q));bgp(c,'kitd',6);act(c,MOM,960,240,.98,t,look=(-.05,1.0),mouth=tk('hm1',t),brow=.15,lid=.1,bl=0)
    c.save();c.translate(960,lerp(1000,690,q));c.rotate(-.04+.012*sin(t*3));c.scale(1.02,1.02);paper_(c);c.restore()
    for q_ in(-1,1):grip(c,KD,960+q_*236,lerp(1010,770,q),.60,q_)
    if u>d*.62:tally(c,960,70,.72,1,ss(u,d*.62,d*.62+.12))
    vig(c,.2)
# door
def dooror(c):
    bgp(c,'hall');c.rectangle(676,-20,568,900);fill(c,'e8d8f0',1,9);c.rectangle(716,-20,488,880);fill(c,'e8503a',1,8);c.rectangle(1166,-20,38,880);fill(c,'a82e22');[(rrect(c,760,y,400,190,8),fill(c,'c83c2a',1,6)) for y in(610,)]
    c.rectangle(752,60,416,500);fill(c,'fff4e2',1,8);vg(c,776,84,368,452,[(0,'16225a'),(1,'3c56a0')]);c.rectangle(776,84,368,452);line(c,6);el(c,1134,640,30,30);fill(c,'f4c23c',1,7)
KT=(.0,.26,.52)
def S_knock(c,t,u,d):
    h=max([math.exp(-(u-a)*15) for a in KT if u>=a] or [0]);cam(c,1.06+.05*u,960,400+3*h,7*h*sin(u*90),4*h);dooror(c);fl=math.exp(-abs(u-.95)*9)
    c.save();c.rectangle(776,84,368,452);c.clip();glow(c,960,250,420,'dfe8ff',.25+.7*fl)
    c.save();c.translate(960,330);c.scale(.94,.94);smooth(c,[(-110,-60),(-104,60),(-60,140),(-66,190),(-190,230),(-230,400),(230,400),(190,230),(66,190),(60,140),(104,60),(110,-60),(80,-110),(-80,-110)]);fill(c,'0a1030',.9);path(c,[(-150,-70),(-118,-200,118,-200,150,-70),(170,-40),(-170,-40)]);fill(c,'0a1030',.95);c.restore()
    hy=300+26*h;path(c,[(1020,hy+50),(1100,hy+50),(1130,560),(1040,560)]);fill(c,'0a1030',1,6);rrect(c,1000,hy-44,120,104,34);fill(c,'9ab0d8',1,7);[(rrect(c,1002+i*29,hy-52,28,66,13),fill(c,'b8c8e8',1,5)) for i in range(4)];rain(c,t,44,.75);c.restore();dim(c,'0a0a30',.14);vig(c,.5)
def dadq(z=1.3,k='a5',look=(.1,.0),brow=-.35,wide=.25,x=960):
    def f(c,t,u,d):
        cam(c,1.03+.05*u,960,460);bgp(c,'kitn',6);act(c,DADD,x,430,z,t,look=look,mouth=tk(k,t),brow=brow,wide=wide,turn=.12,bl=0);glow(c,1300,500,560,'6a8aff',.30);vig(c,.45)
    return f
def nstreet(c):
    vg(c,0,0,W,H,[(0,'0c1238'),(.6,'2c3c7c'),(1,'1a2350')])
    for x,w,h in((600,200,420),(800,150,340),(950,190,460),(1140,190,380)):c.rectangle(x,640-h,w,h);fill(c,'18204e',1,6);[(c.rectangle(x+26+i*74,690-h+j*110,44,60),fill(c,'0e1434',1,4)) for i in range(2) for j in range(3)]
    c.rectangle(560,640,800,460);fill(c,'222c62',1,6)
def cop(c,t,s=1.3,y=430,x=960,**k):
    nm=k.pop('nm',0);act(c,{**COP,'nm':nm},x,y,s,t,**k)
    c.save();c.translate(x+122*s,y+356*s);c.rotate(.12+.02*sin(t*2));c.scale(s,s);smooth(c,[(-50,-44),(0,-60),(50,-44),(48,20),(0,60),(-48,20)]);fill(c,'f4c23c',1,6);txt(c,'POLCIE',0,2,25,'5a3410');F_(c);el(c,0,26,9,9);fill(c,'a8741c');c.restore()
def frame_(c,o=0):
    for x,w in((560,110+o),(1250-o,120)):c.rectangle(x,-20,w,1140);fill(c,'e8d8f0',1,9)
    c.rectangle(1230-o,-20,26,1140);fill(c,'e8503a',1,6)
def S_cop1(c,t,u,d):
    cam(c,1.03+.06*u,960,450);bgp(c,'nstreet',4);rain(c,t,40,.45);cop(c,t,1.22,440,look=(0,0),smile=1.3*(1-tk('hc1',t)),mouth=.8*tk('hc1',t),brow=.2,lid=.04,bl=0);glow(c,760,520,600,'ffcc70',.28);rain(c,t+3,14,.6,w=6);frame_(c);vig(c,.4)
def S_cop2(c,t,u,d):
    cam(c,1.05+.10*u,960,440);bgp(c,'nstreet',6);rain(c,t,40,.45);cop(c,t,1.56,430,look=(-.75*ss(u,.05,.15)*(1-ss(u,.32,.42)),0),smile=1.6*(1-tk('hc2',t)),mouth=.8*tk('hc2',t),brow=.1,lid=0,wide=.3,bl=0);glow(c,760,520,600,'ffcc70',.25);vig(c,.5)
def S_gone(c,t,u,d):
    k=VO['a7']-(t-u)+.04;q=ss(u,k,k+.30);j=7*math.exp(-max(0,u-k)*7)*sin(u*85) if u>k else 0
    cam(c,1.05+.05*u+.22*ss(u,k,k+.4),960,470,j,j);bgp(c,'nstreet',6);rain(c,t,40,.45);cop(c,t,1.56,430,look=(0,.0),smile=1.6*(1-q)*(q<.3),wide=1.15*q,brow=-.9*q,nm=q,bl=0);glow(c,760,520,600,'ffcc70',.25);vig(c,.5)
def S_lies(c,t,u,d):
    cam(c,1.12+.05*u,960,450);bgp(c,'nstreet',6);rain(c,t,40,.45);cop(c,t,1.42,470,look=(0,0),wide=.9,brow=-.6,nm=1,bl=0);dim(c,'100a40',.38)
    for i,(s,y) in enumerate((('POLICE?',300),('ALONE?',560))):
        a=ss(u,.0+i*.26,.10+i*.26)
        if a>0:
            c.save();c.translate(960,y);c.rotate(-.06+.10*i);z=1.35-.35*a;c.scale(z,z);rrect(c,-230,-92,460,170,20);fill(c,'ff3b30',a,9);txt(c,s,0,-26,56,'ffffff',a=a);txt(c,'LIE',0,60,92,'fff04a',a=a);c.restore()
    vig(c,.4)
def floor_(c):
    vg(c,0,0,W,H,[(0,'3a2a5a'),(1,'9a6a4a')])
    for i in range(-6,7):path(c,[(960+i*36,330),(960+(i+1)*36,330),(960+(i+1)*150,1090),(960+i*150,1090)]);fill(c,('a8744c','96643f')[i%2],1,5)
    c.rectangle(0,0,W,332);fill(c,'4a3c82',1,7);c.rectangle(0,300,W,34);fill(c,'e8d8f0',1,6);c.rectangle(812,-20,296,350);fill(c,'e8d8f0',1,8);c.rectangle(838,-20,244,350);fill(c,'2c3c7c',1,6);rrect(c,846,338,228,40,8);fill(c,'3aa676',1,6)
def longfoot(c,x,y,z,q):
    """wet print, far too long, with toes like fingers"""
    c.save();c.translate(x,y);c.scale(q*z,z*.62);k='1c3f86'
    for kk,g,a in((k,0,.85),('cfe6ff',-9,.35)):
        smooth(c,[(-34+g,170),(-22+g,60),(-50+g,-60),(-30,-108),(20,-116),(54,-80),(34,50),(34,170),(0,200)]);fill(c,kk,a if g==0 else 0)
    for i,(a,b) in enumerate(((-46,-176),(-22,-172),(2,-168),(26,-158),(48,-142))):brush(c,[(a*.95,b+26),(a,b+10),(a*1.02,b-(26 if i==0 else 14))],25 if i==0 else 19,k,.85,.8,.6)
    brush(c,[(-16,110),(-12,30),(-22,-50)],8,'e4f2ff',.6);c.restore()
def S_feet(c,t,u,d):
    q=u/d;cam(c,1.0+.10*q,960,lerp(470,640,q));bgp(c,'floor_');c.save();c.rectangle(838,0,244,330);c.clip();rain(c,t,60,.8);c.save();c.translate(960,150);c.scale(.36,.36);cop(c,t,1.,0,0,nm=1,wide=.8,brow=-.6,bl=0);c.restore();c.restore()
    n=int(1+7*cl(u/(d*.72)))
    for i in range(min(7,n)):z=(i/6)**1.35;longfoot(c,960+(1 if i%2 else -1)*(26+96*z),415+z*560,.26+1.0*z,1 if i%2 else -1)
    dim(c,'140a40',.18);vig(c,.5)
def shadow(c,q,t,x=985,h=0):
    """huge shadow on the wall behind her: cast by something behind the viewer"""
    if q<=0:return
    y=lerp(1000,196,q);c.push_group();c.save();c.translate(x+6*sin(t*1.3),y);c.scale(1.5,1.5);smooth(c,[(-250,900),(-236,300),(-214,170),(-60,96),(-44,40),(-72,-20),(-60,-100),(0,-128),(60,-100),(72,-20),(44,40),(60,96),(214,170),(236,300),(250,900)]);fill(c,'1c0f3a');c.restore()
    if h>0:   # it lifts both hands
        for f,X in((-1,722),(1,1196)):
            Y=lerp(760,330,h)+5*sin(t*1.9+f);brush(c,[(X-f*30,Y+520),(X+f*12,Y+230),(X,Y)],62,'1c0f3a',1,1,.8);smooth(c,[(X-40,Y+30),(X-44,Y-40),(X,Y-62),(X+44,Y-40),(X+38,Y+30),(X,Y+56)]);fill(c,'1c0f3a')
            for a,b,e in((-34,-64,150),(-13,-22,196),(11,24,204),(33,66,160)):brush(c,[(X+a,Y-34),(X+(a+b)/2+4*sin(t*3+a),Y-34-e*.45),(X+b-6*f,Y-34-e)],25,'1c0f3a',1,1,.45)
            brush(c,[(X-f*30,Y+6),(X-f*74,Y-24),(X-f*86,Y-86)],25,'1c0f3a',1,1,.45)
    c.pop_group_to_source();c.paint_with_alpha(.86)
def momf(k,z=1.2,dz=.05,l0=(0,.05),l1=None,sw=.4,sh0=0,sh1=0,nmk=None,wide=.0,brow=.3,smile=.0,arms=0):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.22) if l1 else 0;q=0
        if nmk:k0=VO[nmk]-(t-u)+.30;q=ss(u,k0,k0+.28)
        j=8*math.exp(-max(0,u-k0)*7)*sin(u*85) if nmk and u>k0 else 0;s=lerp(sh0,sh1,cl(u/min(d,2.2)))
        cam(c,1.03+dz*u,960,450,j,j);bgp(c,'kitn',5);shadow(c,s,t,h=ss(u,EN[nmk]-(t-u)-.1,EN[nmk]-(t-u)+.75) if nmk else 0);act(c,{**MOM,'nm':q},900,430,z,t,look=tuple(lerp(a,b,g) for a,b in zip(l0,l1 or l0)),wide=wide*max(g,1 if not l1 else 0)+.5*q,brow=brow-1.0*g,mouth=tk(k,t) if k else 0,smile=smile*(1-g)*(1-(tk(k,t) if k else 0)),bl=0)
        dim(c,'1c0f4a',.10+.22*s);glow(c,760,900,620,'ffb850',.22);vig(c,.45+.2*s)
        if nmk:
            e=EN[nmk]-(t-u);a=ss(u,e+.34,e+.50);pass
            if a>0:
                c.save();c.identity_matrix();vg(c,0,1190,OW,760,[(0,'140a34',0),(.18,'140a34',.92*a),(1,'140a34',a)]);txt(c,'TURN AROUND',540,1470,126,'ffffff',a=a);txt(c,"or DON'T?",540,1630,140,'ffd23c',a=ss(u,e+.52,e+.68));c.restore()
    return f
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B'):M.__dict__[k]=v
SH=[(S_hook,[(0,'a1')],.22),(S_two,[(.03,'a2')],-1.05),(S_row,[],1.25),(S_mom,[(.05,'a3')],.15),(S_draw,[(.10,'hm1')],.75),(S_knock,[(.75,'a4')],.25),(dadq(1.3,'a5',(.1,.02)),[(.06,'a5')],.18),(S_cop1,[(.16,'hc1')],.42),
(dadq(1.5,'a6',(.1,.0),-.5,.4),[(.05,'a6')],.22),(S_cop2,[(.45,'hc2')],.40),(S_gone,[(.30,'a7')],.40),(S_lies,[(.03,'a8')],.35),(S_feet,[(.12,'a8b')],.85),
(momf('hm2',1.22,.04,(0,.05),smile=.9),[(.10,'hm2'),(.06,'a9')],.18),(momf('hm3',1.26,.07,(0,.0),(.18,-1.9),.55,.0,.55,wide=.9,smile=.6),[(.15,'hm3')],.45),(momf(None,1.26,.03,(.18,-1.9),sh0=.55,sh1=1.0,nmk='a10',wide=.9,brow=-.7),[(.10,'a10')],2.0)]
M.build(SH)
if __name__=='__main__':M.main()
