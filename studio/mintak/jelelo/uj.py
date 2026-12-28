"""Álló Short: „NE FORDULJ MEG” (2026-12-28 20:00). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
from tuk import *
import tuk,cast,film as M
_h0=cast.hair
def hair(c,p,front=1,sway=0,rim=None):
    """adds a short bob ('bob')"""
    if p['hair']!='bob':return _h0(c,p,front,sway,rim)
    k,hl,hs=p['hb'];s=sway
    if not front:
        P=[(-128,-80),(-158,0,-168,90,-150+s,176),(-120+s,206,-60,196,-40,190),(40,190),(60,196,120+s,206,152+s,176),(170,90,160,0,128,-80)];path(c,P);fill(c,hs,1,4.5);return
    L=[(6,-196),(-50,-236,-124,-206,-142,-110),(-162,-20,-172,80,-152+s,180),(-136+s,196,-116+s,192,-104+s,176),(-108,120,-120,60,-114,10),(-104,-40,-70,-86,-30,-112),(-6,-130,10,-160,6,-196)]
    Q=[(-6,-200),(60,-240,130,-204,146,-106),(164,-20,172,80,154+s,180),(138+s,196,118+s,192,106+s,176),(110,120,122,60,118,10),(112,-50,92,-90,60,-116),(26,-140,-4,-160,-6,-200)]
    clump(c,L,k,4.5);clump(c,Q,hs,4.5)
    for i in range(5):x=-124-i*7;brush(c,[(-6-i*12,-196+i*3),(-88-i*7,-130),(x+2,0),(x+4+s,166)],5 if i%2 else 3,hl if i%2 else INK,.75,.05,.05)
    for i in range(4):x=124+i*8;brush(c,[(14+i*16,-200+i*3),(98+i*7,-130),(x-2,0),(x-4+s,166)],3,hl if i%2 else INK,.6,.05,.05)
    if rim:brush(c,[(112,-176),(146,-96),(158,20),(156+s,160)],8,rim,.8)
cast.hair=hair
HOS=dict(skin=('e0b08c','a87862','7c5048'),iris='4a5a6a',hair='short',hk='3a2620',hl='74503c',hs='221410',cloth=('e4dcc8','a8a294','fffaec'),jaw=.98,neck=1.05,stub='4a3a34')
EMM=dict(skin=('f0c8ac','b88a7a','8a5c56'),iris='3a7a8a',hair='bob',hk='9a6c34',hl='fff0b8',hs='b08a44',hb=('e8c878','fff0b8','b08a44'),cloth=('c8342e','86201f','f0705c'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='b84e50')
GHO=dict(skin=('b4c8dc','6c86a4','465c7a'),cloth=('0e1828','080e1a','1c2c44'))    # the hands over there
REF=dict(skin=('8aa4c0','5a7490','3c5470'),cloth=('5a3644','3a2230','7a4c5a'))
# ---------- signing hands: every finger bends on its own
BASE=[(-46,-120),(-17,-130),(13,-130),(42,-118)];TIP=[(-64,-216),(-22,-250),(17,-246),(57,-206)]
POSE=dict(open=(0,0,0,0,0),flat=(0,0,0,0,.75),fist=(1,1,1,1,1),point=(1,1,1,0,1),ok=(0,0,0,.72,.55),claw=(.42,.42,.42,.42,.2),two=(1,1,0,0,1))
def hand(c,p,x,y,s,r=0,flip=1,pose='open',mix=None,extra=0,backside=0,sleeve=1,a=1):
    """wrist at the origin, fingers up. The index finger is on the thumb's side; flip mirrors. mix=(other pose, 0..1); extra = one finger too many"""
    P0=POSE[pose];P1,q=(POSE[mix[0]],mix[1]) if mix else (P0,0);K=[lerp(u,v,q) for u,v in zip(P0,P1)];sk,sd,sd2=p['skin']
    if a<1:c.push_group()
    c.save();c.translate(x,y);c.rotate(r);c.scale(s*flip,s)
    if sleeve:path(c,[(-46,-6),(46,-6),(84,560),(-84,560)]);fill(c,p['cloth'][0],1,5);path(c,[(12,-6),(46,-6),(84,560),(24,560)]);fill(c,p['cloth'][1]);path(c,[(-54,-10),(54,-10),(58,40),(-58,40)]);fill(c,p['cloth'][2],1,5)
    path(c,[(-34,0),(-40,-40),(36,-40),(33,0)]);fill(c,sk,1,5)
    B=list(BASE);T=list(TIP);KK=K[:4];w=26
    if extra:B=[(-52,-116),(-29,-128),(-5,-132),(20,-130),(44,-118)];T=[(-86,-204),(-46,-246),(-8,-258),(30,-246),(66,-204)];KK=[K[0]]+K[:4];w=22
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    def seg_(pts,w):
        for ww,k in((w+9,INK),(w,sk)):
            c.new_path();c.move_to(*pts[0]);[c.line_to(*z) for z in pts[1:]];c.set_line_width(ww);col(c,k);c.stroke()
    G=[]
    for (bx,by),(tx,ty),k in zip(B,T,KK):
        l=1-.30*k;m=(lerp(bx,tx,.5*l),lerp(by,ty,.5*l));e=(lerp(tx,m[0]*.94,min(1,k*1.05)),lerp(ty,by+46,k));G.append(((bx,by),m,e,k))
    for b,m,e,k in G:
        if k<.5:seg_([b,m,e],w)
        else:seg_([b,m],w)
    th=K[4];tb=(40,-50);tm=(lerp(74,58,th),lerp(-88,-84,th));te=(lerp(102,-4,th),lerp(-128,-96,th))
    if th<.5:seg_([tb,tm,te],28)
    Pm=[(-40,-24),(-62,-80),(-60,-134),(-20,-146),(24,-146),(56,-128),(58,-80),(60,-52),(36,-18),(0,-10)];smooth(c,Pm);fill(c,sk,1,5);smooth(c,[(-52,-90),(-48,-140),(0,-142),(48,-128),(50,-76),(0,-60)]);fill(c,sk)
    for b,m,e,k in G:
        if k<.5:c.new_path();c.move_to(*b);c.line_to(*m);c.line_to(*e);c.set_line_width(w);col(c,sk);c.stroke()
    c.save();smooth(c,Pm);c.clip();smooth(c,[(26,-150),(34,-90),(20,-10),(90,-10),(90,-150)]);fill(c,sd,.75);c.restore()
    for b,m,e,k in G:
        if k>=.5:seg_([m,(e[0],e[1])],w-1);brush(c,[(m[0]-9,m[1]+3),(m[0],m[1]-3),(m[0]+9,m[1]+3)],3,sd2,.7)
        else:
            X,Y=m;brush(c,[(X-9,Y),(X+9,Y-1)],3,sd2,.8)
            if backside:el(c,e[0],e[1]-2,8,10);fill(c,'f0dcc8' if p is not GHO else 'd8e8f4',.8,2.5)
    if th<.5:c.new_path();c.move_to(36,-54);c.line_to(*tm);c.line_to(*te);c.set_line_width(28);col(c,sk);c.stroke()
    else:seg_([tb,(lerp(60,52,th),-92),te],26)
    if not backside and K[0]<.5:brush(c,[(-46,-96),(-10,-88),(30,-104)],4,sd2,.8);brush(c,[(-44,-70),(-8,-66),(12,-28)],4,sd2,.8)
    c.restore()
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
SG=[('open',-.1,(0,0)),('point',.5,(20,-20)),('flat',.25,(-30,10)),('ok',-.15,(10,-40)),('fist',.1,(-10,20)),('claw',.0,(24,-10)),('flat',-.35,(-20,-30)),('two',.2,(0,-14))]
def sgn(c,p,x,y,s,t,seed=0,rate=2.3,gap=230,am=1,**k):
    """two hands talking, x = middle between them"""
    z=t*rate;i=int(math.floor(z));f=ss(z-i,.0,.55)
    for h in(-1,1):
        g=lambda j:SG[(j*5+seed*3+(h>0)*2+j//3)%len(SG)];A,B=g(i),g(i+1);r=lerp(A[1],B[1],f)*am;dx=lerp(A[2][0],B[2][0],f)*am;dy=lerp(A[2][1],B[2][1],f)*am
        hand(c,p,x+h*(gap/2*s*1.35+dx*s),y+(dy+10*sin(t*3+h))*s*1.5,s,h*(.10-r*.8),-h,A[0],(B[0],f),**k)
# ---------- places
def rain(c,t,n=90,a=.35,seed=1,v=1500,l=60):
    r=random.Random(seed)
    for i in range(n):
        z=.5+r.random();x=r.uniform(560,1380);y=(r.uniform(0,H+200)+t*v*z)%(H+200)-100;brush(c,[(x,y),(x-l*.12*z,y+l*z)],3*z,'bcd6f4',a*z,1,.2)
def drip(c,t,n=26,seed=3,a=.5):
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(640,1280);y=(r.uniform(0,H)+t*r.uniform(8,60))%H;l=r.uniform(30,120);brush(c,[(x+3,y-l),(x-2,y-l*.5),(x,y)],5,'cfe4fa',a*.6,.05,1);el(c,x,y,6,8);fill(c,'dcecfc',a)
def wall_(c,k0='22304e',k1='0e1526'):
    vg(c,0,0,W,H,[(0,k0),(1,k1)]);r=random.Random(4)
    for y in range(0,H,44):
        for x in range(-90+(y//44%2)*46,W,92):
            if r.random()<.6:c.rectangle(x+2,y+2,88,40);fill(c,r.choice(['2a3a5c','1e2c4a','31436a','253454']),.75,2.5)
def facade(c):
    """the house across the street"""
    vg(c,0,0,W,H,[(0,'0a1024'),(1,'1a2846')]);c.rectangle(560,60,800,1100);fill(c,'2a3a5e',1,8);c.save();c.rectangle(560,60,800,1100);c.clip();r=random.Random(4)
    for y in range(60,H,30):
        for x in range(540+(y//30%2)*32,1380,64):
            if r.random()<.5:c.rectangle(x,y,62,28);fill(c,r.choice(['31436a','253454','384c78']),.7,2)
    c.restore();c.rectangle(530,40,860,34);fill(c,'44587e',1,7)
    for x in(640,1160):
        for y in(130,790):
            c.rectangle(x-12,y-12,144,204);fill(c,'5a6e92',1,6);c.rectangle(x,y,120,180);fill(c,'0c1426',1,4);brush(c,[(x+60,y),(x+60,y+180)],8,'5a6e92',1,1,1);path(c,[(x,y),(x+50,y),(x,y+90)]);fill(c,'8aa8d0',.18)
    c.rectangle(1330,60,14,1100);fill(c,'16203a',1,4)
FX,FY,FW,FH=800,330,320,390
def fwin(c,lit=0,open_=0,t=0,glow_=1):
    """Emma's window in the facade: lit 0..1, open_ 0..1"""
    c.rectangle(FX-26,FY-26,FW+52,FH+52);fill(c,'6a80a6',1,7);c.rectangle(FX,FY,FW,FH);fill(c,'04070f',1,5)
    if lit:c.rectangle(FX,FY,FW,FH);fill(c,'f0b458',lit);glow(c,960,430,220,'fff0b0',.8*lit)
    c.rectangle(FX-44,FY+FH+22,FW+88,26);fill(c,'8296ba',1,6)
def fbars(c,op=0):
    """two casements; op=1 opens them towards us"""
    for q in(-1,1):
        hx_=FX if q<0 else FX+FW;w=(FW/2)*(1-op*1.55);x2=hx_-q*w;dy=36*op
        P=[(hx_,FY),(x2,FY-dy),(x2,FY+FH+dy),(hx_,FY+FH)];path(c,P);fill(c,'a8c4e8',.10+.12*op);path(c,P);line(c,24,INK);path(c,P);line(c,14,'8296ba')
def bigwin(c):
    """the dark window seen close: only black behind the panes"""
    wall_(c,'2a3c62','141f3a');c.rectangle(610,40,700,960);fill(c,'5c7096',1,9);c.rectangle(650,80,620,880);fill(c,'03050c',1,7);glow(c,960,380,420,'16284a',.8);c.rectangle(560,960,800,54);fill(c,'7a90b6',1,8)
def bars(c):
    c.rectangle(948,80,24,880);fill(c,'5c7096',1,6);path(c,[(650,80),(860,80),(650,520)]);fill(c,'a8c8f0',.09);path(c,[(1100,80),(1190,80),(980,700),(972,560)]);fill(c,'a8c8f0',.07)
def room(c):
    """his flat: blue wall, yellow lamp, door with hooks, wet shoes that are not his"""
    vg(c,0,0,W,H,[(0,'3c4a6a'),(.75,'2a3450'),(1,'1a2036')])
    for x in range(20,W,120):c.rectangle(x,0,56,860);fill(c,'44547a',.35)
    c.rectangle(0,860,W,24);fill(c,'56688c',1,5);vg(c,0,884,W,200,[(0,'5a4438'),(1,'32241f')]);[brush(c,[(0,y),(W,y)],3,INK,.5,1,1) for y in(930,990)]
    c.rectangle(1050,170,240,700);fill(c,'6a7ca0',1,8);c.rectangle(1070,190,200,680);fill(c,'8a6a50',1,6)
    for y,h in((220,250),(510,310)):c.rectangle(1096,y,148,h);fill(c,'74563e',1,5)
    el(c,1096,560,11,11);fill(c,'d8b050',1,4)
    c.rectangle(660,560,150,300);fill(c,'4a3428',1,6);c.rectangle(646,546,178,22);fill(c,'6e4e3a',1,5);[(c.rectangle(676,y,118,64),fill(c,'5a4030',1,4),el(c,735,y+32,6,6),fill(c,'d8b050',1,2.5)) for y in(590,670,750)]
def lamp(c,on=1,x=735,y=546):
    c.rectangle(x-8,y-120,16,112);fill(c,'b08a4a',1,4);el(c,x,y-6,44,12);fill(c,'8a6a38',1,4)
    if on>0:glow(c,x,y-170,760,'ffc860',.62*on);glow(c,x,y-150,260,'fff0b0',.6*on)
    path(c,[(x-44,y-240),(x+44,y-240),(x+82,y-110),(x-82,y-110)]);fill(c,tuple(lerp(a,b,on) for a,b in zip(hx('3a3a44'),hx('ffd874'))),1,6);path(c,[(x+16,y-240),(x+44,y-240),(x+82,y-110),(x+34,y-110)]);fill(c,'c8862c' if on>.5 else '24242e',.6)
def shoes(c,x,y,s,k='c8342e'):
    c.save();c.translate(x,y);c.scale(s,s);el(c,20,34,150,22);fill(c,'9ac0e8',.45)
    for q in(0,1):
        c.save();c.translate(q*84-30,q*12);path(c,[(-40,-70),(8,-70),(10,-26),(40,-10,66,-2,66,24),(-42,24)]);fill(c,k,1,5);c.rectangle(-44,18,112,14);fill(c,'f0e8dc',1,4);path(c,[(-40,-70),(8,-70),(8,-52),(-40,-52)]);fill(c,'8a1e1c');brush(c,[(-20,-44),(0,-20),(30,-6)],4,'ff9a8a',.8);c.restore()
    c.restore()
def night_room(c):room(c);c.rectangle(0,0,W,H);fill(c,'060b1c',.72)
def ownwin(c,t=0):
    """frame of his own window, seen from inside (over the picture)"""
    for x,w in((600,56),(1264,60)):c.rectangle(x,-10,w,1100);fill(c,'16203a',1,7)
    c.rectangle(560,-20,800,40);fill(c,'16203a',1,7)
# ---------- shots
def sil(c,x,y,s,a,k='1c2c2a'):
    """long wet hair and shoulders, only a shadow"""
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(0,-180),(-90,-180,-110,-80,-104,20),(-108,90,-126,130,-210,190),(-236,250,-240,400,-240,560),(240,560),(240,400,236,250,210,190),(126,130,108,90,104,20),(110,-80,90,-180,0,-180)]);fill(c,k,a);c.restore()
def shade(c,t,a=1):sil(c,960+5*sin(t*.9),300+4*sin(t*1.3),1.25,a,'0d1830')
def ghosthands(c,t,x,y,s,**k):sgn(c,GHO,x,y,s,t,backside=0,**k)
def S_hook(c,t,u,d):
    """the dark window: two pale palms push towards us: don't"""
    z=1.05+.07*u;cam(c,z,960,500);bgp(c,'bigwin');c.save();c.rectangle(650,80,620,880);c.clip()
    shade(c,t);q=ss(u,.0,.25);b=sin(u*8.5);w=max(0,b)
    for h in(-1,1):hand(c,GHO,960+h*(150+14*b),lerp(800,735,q)-18*w,1.34+.10*w,h*(.10+.05*b),-h,'open')
    c.restore();bars(c);drip(c,t,14);rain(c,t,46,.3);vig(c,.55)
def S_across(c,t,u,d):
    cam(c,1.03+.035*u,960,520);bgp(c,'facade');fwin(c);c.save();c.rectangle(FX,FY,FW,FH);c.clip();ghosthands(c,t,960,690,.56,seed=1);c.restore();fbars(c);rain(c,t,70,.35);ownwin(c);glow(c,640,1000,560,'ffc860',.35)
    back(c,{**HOS,'coat':('e4dcc8','a8a294')},960,985,.92,t);vig(c,.45)
def warmin(c):
    vg(c,0,0,W,H,[(0,'f0b860'),(1,'a8603c')]);[(c.rectangle(x,0,54,H),fill(c,'e0a24c',.5)) for x in range(0,W,108)];c.rectangle(1120,150,150,190);fill(c,'fff0d0',1,7);c.rectangle(1136,166,118,158);fill(c,'7ab0b8',1,4);path(c,[(1136,324),(1180,230),(1210,280),(1230,250),(1254,324)]);fill(c,'4a7a5a',1,3)
def emmawin(c,t,u,mouth=0,seed=3,z=1.0):
    """how it should look: lamp on, face to be seen"""
    bgp(c,'warmin',3);lamp(c,1,720,620);act(c,EMM,960,400,.98*z,t,look=(0,.05),smile=.6,brow=.1);sgn(c,EMM,960,790,.72,t,seed=seed,gap=290)
def S_usual(c,t,u,d):
    cam(c,1.03+.02*u,960,490);emmawin(c,t,u);
    for x,w in((560,96),(1264,120)):c.rectangle(x,-10,w,1100);fill(c,'5c7096',1,8)
    c.rectangle(560,-20,800,60);fill(c,'5c7096',1,8);rain(c,t,34,.4);vig(c,.35)
def hero(c,t,look=(0,0),look2=None,q=0,s=1.05,y=430,hands=None,**k):
    l=tuple(lerp(a,b,q) for a,b in zip(look,look2 or look));act(c,HOS,960,y,s,t,look=l,rim='ffd070',**k)
    if hands is not None:sgn(c,HOS,960,y+385*s,.80*s/1.05,t,seed=hands,gap=300)
def S_ask(c,t,u,d):
    cam(c,1.02+.03*u,960,500);bgp(c,'room',2);lamp(c);shoes(c,1165,868,.8);hero(c,t,(0,.0),wide=.45,brow=-.5,hands=2,s=.92,y=440);vig(c,.4)
def S_behind(c,t,u,d):
    """close: the hands point past him"""
    cam(c,1.04+.05*u,960,500);bgp(c,'bigwin');c.save();c.rectangle(650,80,620,880);c.clip();k=VO['eb'];e=D['eb'][0];a=ss(t,k+e*.22,k+e*.32);b=ss(t,k+e*.56,k+e*.66)
    shade(c,t)
    # 'valaki' points at us; 'ő is jelel' talks; 'ne nézz oda' palms
    if a<1:hand(c,GHO,1090,745-20*sin(u*9),1.35,-.35,1,'point');hand(c,GHO,800,770,1.15,-.1,1,'flat')
    elif b<.5:sgn(c,GHO,960,725,1.12,t,seed=4,rate=3.2)
    else:
        w=max(0,sin((t-k-e*.6)*8.5))
        for h in(-1,1):hand(c,GHO,960+h*150,735-18*w,1.34+.1*w,h*.12,-h,'open')
    c.restore();bars(c);drip(c,t,14,7);rain(c,t,40,.3,2);vig(c,.6)
def S_chill(c,t,u,d):
    q=ss(u,.55,1.0);cam(c,1.06+.05*u,960,460);bgp(c,'room',6);lamp(c,.9);dim(c,'0a1430',.25)
    hero(c,t,(0,0),(1.15,.1),q,1.28,450,wide=.9*q,brow=-.9,mouth=.08,bl=0)
    vig(c,.6)
def S_what(c,t,u,d):
    cam(c,1.05+.04*u,960,500);bgp(c,'room',4);lamp(c);dim(c,'0a1430',.12);shoes(c,1165,868,.8);hero(c,t,(0,0),wide=.7,brow=-.8,hands=5,s=.98,y=430,bl=0);vig(c,.5)
def S_stop(c,t,u,d):
    """the signing slows down, stops, and then: don't believe me"""
    k=VO['ec'];q=ss(t,k-.05,k+.5);cam(c,1.05+.12*ss(u,0,d),960,470);bgp(c,'bigwin');c.save();c.rectangle(650,80,620,880);c.clip()
    shade(c,t);v=.4+.6*q;w=sin((t-k)*7)*q*(1-ss(u,d-.7,d-.4));hand(c,GHO,830,750-20*q,1.25,-.12,1,'flat',('open',1-q));hand(c,GHO,1090-46*w*q,745-16*q,1.25,.16-.22*w,-1,'open',('point',q))
    e=ss(u,d-.75,d-.35)
    for x in(-1,1):el(c,960+x*36,330,10,6.5*e*(1-blink(t,.4)));fill(c,'bcd4ec',.75*e)
    c.restore();bars(c);drip(c,t,16,9);rain(c,t,40,.3,3);vig(c,.7)
def S_glass(c,t,u,d):
    """his own reflection in the pane - and the hands above his shoulder"""
    k=VO['a5'];e=D['a5'][0];q=ss(t,k+e*.28,k+e*.44);w=ss(t,k+e*.68,k+e*.8);cam(c,1.05+.05*u+.14*q,lerp(960,985,q),lerp(500,460,q));bgp(c,'facade',5);c.rectangle(0,0,W,H);fill(c,'060c1e',.55)
    if q>0:sgn(c,REF,960,lerp(640,455,q),.72,t,seed=6,rate=3.4,gap=350,am=1.0,a=.95*q)
    c.push_group();act(c,{**HOS,'skin':REF['skin'],'cloth':('8a9ab4','56688a','a8bcd8'),'hk':'1c2438','hl':'4a5c80','hs':'10162a','stub':None},960,500,.92,t,look=(lerp(0,.95,q),-.2*q),wide=.8*q,brow=-.8,bl=0);c.pop_group_to_source();c.paint_with_alpha(.94)
    c.rectangle(0,0,W,H);fill(c,'1a3a70',.16)
    path(c,[(660,0),(840,0),(600,700),(600,300)]);fill(c,'cfe4ff',.10);path(c,[(1130,0),(1200,0),(860,1080),(780,1080)]);fill(c,'cfe4ff',.07);drip(c,t,22,4,.6);ownwin(c);vig(c,.55)
def S_come(c,t,u,d):
    """beckoning - and if you count, one finger too many"""
    cam(c,1.05+.045*u,960,480);bgp(c,'bigwin');c.save();c.rectangle(650,80,620,880);c.clip();k=VO['ed'];e=D['ed'][0];b=.5-.5*math.cos((t-k)*7);st=ss(t,k+e*.42,k+e*.55)
    shade(c,t);hand(c,GHO,1085,765-14*b*(1-st),1.5,.10,-1,'open',('claw',b*(1-st)),extra=1);hand(c,GHO,795,lerp(1300,770,st),1.2,-.18+.12*sin(t*3)*st,1,'flat');c.restore();bars(c);drip(c,t,14,11);rain(c,t,40,.3,4);vig(c,.6)
def floor_(c):
    vg(c,0,0,W,430,[(0,'323e5e'),(1,'2a3450')]);c.rectangle(1010,-20,330,440);fill(c,'8a6a50',1,8);c.rectangle(1060,-20,230,360);fill(c,'74563e',1,6);c.rectangle(0,400,W,40);fill(c,'56688c',1,6);vg(c,0,440,W,650,[(0,'6e5242'),(1,'3a261e')])
    for x in range(-600,2600,170):brush(c,[(960+(x-960)*.55,440),(960+(x-960)*1.5,1090)],4,INK,.6,1,1)
    glow(c,700,520,560,'ffc860',.5)
def S_go(c,t,u,d):
    """his socks, walking backwards - past a pair of wet shoes that are not his"""
    cam(c,1.03+.04*u,960,520);bgp(c,'floor_',1)
    for i,(x,y) in enumerate(((1120,640),(1010,690),(930,600))):
        for q in(0,1):el(c,x+q*46,y+q*26,30,13,-.3);fill(c,'a8c8ee',.40);el(c,x+q*46-34,y+q*26+10,12,9);fill(c,'a8c8ee',.40)
    shoes(c,1130,540,1.25)
    for q in(-1,1):
        w=sin(u*5.2+q*pi/2);x=850+q*88-20*u;y=700-max(0,w)*46+q*14;path(c,[(x-62,-20),(x+62,-20),(x+50,y-60),(x-46,y-60)]);fill(c,'2c3850',1,7);path(c,[(x+14,-20),(x+62,-20),(x+50,y-60),(x+10,y-60)]);fill(c,'1c263a');path(c,[(x-40,y-66),(x+42,y-66),(x+44,y-10),(x+58,y+30,x+50,y+66,x+4,y+66),(x-48,y+66,-0+x-50,y+20,x-42,y-10)]);fill(c,'c8c0ae',1,6);path(c,[(x-40,y-66),(x+42,y-66),(x+42,y-44),(x-40,y-44)]);fill(c,'5a7a9a',1,4);el(c,x,y+72,70,12);fill(c,'0a0608',.35)
    vig(c,.5)
def S_lampon(c,t,u,d):
    cam(c,1.03+.03*u,960,500);bgp(c,'facade');fwin(c,1);c.save();c.rectangle(FX,FY,FW,FH);c.clip();c.save();c.translate(960,520);c.scale(.52,.52);c.translate(-960,-470);emmawin(c,t,u,z=1.05);c.restore();c.restore();fbars(c);glow(c,960,520,620,'ffcf70',.5);rain(c,t,60,.35);ownwin(c);k=ss(u,0,.2);vig(c,.3)
def S_dark(c,t,u,d):
    cam(c,1.12+.12*u,960,520);bgp(c,'facade');fwin(c);c.save();c.rectangle(FX,FY,FW,FH);c.clip();b=.5-.5*math.cos(u*6);hand(c,GHO,1010,700,.62,.08,-1,'open',('claw',b),extra=1);c.restore();fbars(c);rain(c,t,70,.35);ownwin(c);dim(c,'040818',.25);vig(c,.6)
def S_turn(c,t,u,d):
    q=ss(u,.15,.62);z=1.12+.1*q;cam(c,z,960,470);c.save();c.translate(-700*q,0);bgp(c,'room',5+int(0));lamp(c);c.translate(1920,0);bgp(c,'room',5);c.restore()
    act(c,HOS,960,450,1.2,t,look=(1.1-.9*q*0,0),turn=lerp(-.7,1.0,q),wide=.8,brow=-.9,mouth=.1,bl=0,rim='ffd070')
    if .1<q<.95:
        for i in range(12):y=60+i*88;brush(c,[(620,y),(960,y+6),(1300,y)],14,'ffe0a0',.35*sin(pi*q),.1,.1)
    vig(c,.5)
def tears(c,x,y,s,t):
    for q,o in((-1,0),(1,.45)):
        v=((t*.55+o)%1);X=x+q*50*s;e=y+(34+96*v)*s;brush(c,[(X,y+18*s),(X-q*3*s,(y+18*s+e)/2),(X,e)],7*s,'e6f6ff',.6,.4,1);el(c,X,e,6*s,9*s);fill(c,'f4fcff',.95,2)
        brush(c,[(X-24*s,y+13*s),(X,y+18*s),(X+24*s,y+12*s)],6*s,'e6f6ff',.75,.3,.3)
def S_emma(c,t,u,d):
    k=VO['b1'];cam(c,1.02+.06*u,960,480);bgp(c,'room',4);lamp(c);shoes(c,1165,868,.8);act(c,EMM,960,420,1.12,t,look=(0,0),brow=-1.2,wide=.35,mouth=.10+.05*sin(t*6),bl=1,rim='ffe090');tears(c,960,420,1.12,t);sgn(c,EMM,960,825,.74,t,seed=1,rate=1.6,am=.6,gap=330);vig(c,.35)
def S_emma2(c,t,u,d):
    k=VO['ee'];e=D['ee'][0];a=ss(t,k-.05,k+.22);b=ss(t,k+e*.40,k+e*.55);cam(c,1.05+.05*u,960,480);bgp(c,'room',5);lamp(c);act(c,EMM,960,380,1.0,t,look=(lerp(-1,0,b),0),brow=-1.2,wide=.7,mouth=.12,bl=0,rim='ffe090');tears(c,960,380,1.0,t+.3)
    hand(c,EMM,lerp(840,790,a),lerp(980,800,a),.95,lerp(-.1,-1.0,a*(1-b)),1 if 1 else -1,'point',('flat',b));w=sin((t-k)*9)*b;hand(c,EMM,1130-30*w,lerp(1010,790,b),.95,.15-.3*w,-1,'open',('point',b));vig(c,.4)
def S_empty(c,t,u,d):
    k=VO['b2'];cam(c,1.08+.16*ss(u,0,d),960,520);bgp(c,'facade');fwin(c);fbars(c);c.save();c.rectangle(FX,FY,FW,FH);c.clip();glow(c,960,520,200,'16284a',.7);c.restore();rain(c,t,70,.35);ownwin(c);vig(c,.6)
def curtain(c,t):
    for q in(-1,1):
        x=960+q*150;P=[(x-26,FY+4),(x+26,FY+4)]+[(x+26+q*(20+70*ss(j/6,0,1))+22*sin(t*5+j*.9),FY+j*78) for j in range(1,7)]+[(x-26+q*(20+70*ss(j/6,0,1))+22*sin(t*5+j*.9+.4),FY+j*78+10) for j in range(6,0,-1)];smooth(c,P,k=.8);fill(c,'9ab0d0',.9,5)
def S_open(c,t,u,d):
    q=ss(u,.0,.35)*(1+.05*sin(u*14)*math.exp(-u*3));cam(c,1.26+.05*u,960,650);bgp(c,'facade');fwin(c);curtain(c,t);fbars(c,q)
    # wet hand prints on the sill and going down the wall: six fingers
    for i,(x,y,r) in enumerate(((890,800,.2),(1060,850,-.15),(930,950,.1))):
        g=ss(u,.35+i*.22,.45+i*.22)
        if g>0:hand(c,dict(skin=('0a1020',)*3,cloth=GHO['cloth']),x,y,.55,r+pi,1,'open',extra=1,sleeve=0,a=.8*g)
    rain(c,t,70,.35);ownwin(c);vig(c,.6)
def S_out(c,t,u,d):
    k=VO['b4'];e=D['b4'][0];f=t-(k+e*.62);on=1 if f<0 else (0 if f<.09 else .7 if f<.16 else 0);cam(c,1.04+.02*u,960,500)
    bgp(c,'room',3);lamp(c,on);act(c,HOS,830,470,.78,t,look=(.55 if f<0 else 0,0),turn=.4,wide=.6,brow=-.8,bl=0);act(c,EMM,1120,500,.72,t,look=(-.5,0),turn=-.4,wide=.5,brow=-1,bl=0,o=2);hand(c,EMM,1040,800,.58,-.5,-1,'flat');hand(c,HOS,925,810,.62,.45,1,'flat')
    dim(c,'050c22',.84*(1-on));glow(c,960,1000,700,'3a66b0',.30*(1-on));vig(c,.5)
def ink(c,s,x,y,z,p):
    c.select_font_face('Comic Relief',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(z);n=len(s)*p;w=c.text_extents(s)[4];X=x-w/2
    for i,ch in enumerate(s):
        a=cl(n-i)
        if a>0:c.move_to(X,y);c.text_path(ch);c.set_line_width(12);col(c,'2a6aa8',.45*a);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();col(c,'e8f6ff',a);c.fill()
        X+=c.text_extents(ch)[4]
    q=int(min(len(s)-1,n));return x-w/2+c.text_extents(s[:q])[4]+(n-q)*c.text_extents(s[q])[4]
def darkbg(c):vg(c,0,0,W,H,[(0,'0a1430'),(1,'03060f')]);glow(c,960,520,620,'2a4a80',.45)
def bigpalm(c,t,x=950,y=905):
    hand(c,{**HOS,'skin':('6a84a8','44587c','30405e'),'cloth':('56648a','36425e','7484a8')},x,y,3.7,-.03+.008*sin(t*1.5),1,'open',('flat',.35))
def tipat(X,Y,s,r,flip=-1,tx=57,ty=-206):return X-s*(cos(r)*flip*tx-sin(r)*ty),Y-s*(sin(r)*flip*tx+cos(r)*ty)
def S_write(c,t,u,d):
    k,k2=VO['b5'],VO['b6'];cam(c,1.0+.02*u,960,530);bgp(c,'darkbg');bigpalm(c,t);LN=[('NE',0,.22),('FORDULJ',.22,.66),('MEG',.66,1)];p=cl((t-(k+.5))/(k2+D['b6'][0]*.8-(k+.5)));tip=(890,520)
    for i,(s,a,b) in enumerate(LN):
        q=cl((p-a)/(b-a))
        if q>0:
            X=ink(c,s,935,540+i*94,86,q)
            if q<1 or i==2:tip=(X,520+i*94)
    f=ss(u,.0,.45);o=ss(u,d-2.5,d-1.8);tx,ty=tip;ty+=5*sin(t*13)*(p<1);r=-.62;x,y=tipat(tx+6,ty+10,1.3,r);x+=300*(1-f);y+=300*(1-f)
    hand(c,GHO,lerp(x,985,o),lerp(y,740,o),1.3+.75*o,r+.60*o,-1,'open',('point',1-o),extra=o>.3,backside=1)
    vig(c,.5);a=ss(u,d-2.2,d-1.8);c.save();c.identity_matrix();c.rectangle(0,1290,OW,300);fill(c,'03060f',.75*a);txt(c,'SZERINTED KI',540,1392,88,'ffffff',a=a);txt(c,'FOGTA A KEZEM?',540,1484,88,'ffd23a',a=a);txt(c,'Iratkozz fel, naponta két új történet!',540,1560,45,'ffffff',a=a);c.restore()
def E1():return VO['b6']+D['b6'][0]
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B','OW'):M.__dict__[k]=v
M.COL['ea']=M.COL['eb']=M.COL['ec']=M.COL['ed']=(.62,.82,1);M.COL['ee']=(1,.62,.52);M.COL['ha']=M.COL['hb']=(1,.9,.55)
M.build([(S_hook,[(.12,'ea')],.1),(S_across,[(.05,'a1')],.12),(S_usual,[(.05,'a2')],.15),(S_ask,[(.1,'ha')],.15),(S_behind,[(.1,'eb')],.2),(S_chill,[(.05,'a4')],.15),(S_what,[(.05,'hb')],.1),(S_stop,[(.2,'ec')],.7),(S_glass,[(.1,'a5')],.3),
(S_come,[(.1,'ed')],.2),(S_go,[(.1,'a6')],.35),(S_lampon,[(.05,'a7')],.1),(S_dark,[(.1,'a8')],.35),(S_turn,[(.2,'a9')],.25),(S_emma,[(.15,'b1')],.35),(S_emma2,[(.15,'ee')],.35),(S_empty,[(.1,'b2')],.15),(S_open,[(.3,'b3')],.6),(S_out,[(.1,'b4')],.5),(S_write,[(.35,'b5'),(.1,'b6')],2.7)])
if __name__=='__main__':M.main()
