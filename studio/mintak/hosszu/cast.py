from bg import *
import st
_hair=st.hair
def hair(c,p,front=1,sway=0,rim=None):
    k,hl,hs=p['hk'],p['hl'],p['hs'];h=p['hair']
    if h=='bun':
        if not front:el(c,6,-236,66,56);fill(c,hs,1,4)
        else:
            P=[(-126,30),(-150,-60,-140,-190,-20,-222),(80,-236,150,-170,128,30),(116,-20,112,-70,84,-104),(40,-140,-20,-134,-60,-108),(-98,-84,-114,-30,-126,30)];clump(c,P,k,4);c.save();path(c,P);c.clip();smooth(c,[(30,-260),(74,-150),(80,-60),(200,40),(200,-260)]);fill(c,hs,.9)
            for i in range(5):brush(c,[(-10+i*6,-216),(-70+i*4,-160+i*6),(-118+i*3,-50+i*10)],3.5,hl if i%2 else INK,.6,.05,.05)
            c.restore()
        return
    if h=='old':
        if front:
            for q in(-1,1):path(c,[(q*112,30),(q*146,10,q*150,-70,q*122,-110),(q*104,-80),(q*112,-40)]);fill(c,k if q<0 else hs,1,3.5);brush(c,[(q*124,-90),(q*134,-40),(q*124,10)],3,INK,.5)
            for i in range(3):brush(c,[(-60+i*40,-190+abs(i-1)*8),(-20+i*34,-206+abs(i-1)*8),(30+i*26,-186+i*6)],3,hs,.6)
        return
    if h=='ball':
        if front:
            path(c,[(-126,20),(-138,-40),(-124,-90),(124,-90),(138,-40),(124,14),(112,-30),(106,-70),(-106,-70),(-114,-26)]);fill(c,k,1,3);a,b,_=p['cap'];P=[(-132,-74),(-150,-250,150,-250,132,-74)];path(c,P);fill(c,a,1,4);c.save();path(c,P);c.clip();smooth(c,[(30,-260),(70,-160),(66,-60),(190,-40),(190,-260)]);fill(c,b);brush(c,[(0,-206),(-6,-140),(0,-74)],3,INK,.6);c.restore();path(c,[(-140,-70),(-120,-112,120,-112,140,-70),(170,-40,150,-24,120,-34),(60,-58,-60,-58,-120,-34),(-150,-24,-170,-40,-140,-70)]);fill(c,b,1,4);path(c,[(-140,-70),(-120,-112,20,-108,40,-100),(20,-60,-60,-54,-120,-34),(-150,-24,-170,-40,-140,-70)]);fill(c,a);el(c,-8,-146,24,24);fill(c,'f4e8d0',1,3.5)
        return
    if h=='longcap':_hair(c,{**p,'hair':'long'},front,sway,rim);_hair(c,{**p,'hair':'cap'},front) if front else None;return
    if h=='curly':
        if front:
            r=random.Random(3);pts=[(-118,-20),(-130,-70),(-122,-120),(-100,-165),(-60,-196),(-16,-210),(30,-208),(74,-192),(108,-158),(126,-112),(130,-64),(118,-16)]
            for x,y in pts:el(c,x,y,38,36);fill(c,k if x<40 else hs,1,4)
            path(c,[(-112,-60),(-90,-170),(0,-200),(90,-170),(112,-60),(60,-84),(20,-70),(-30,-88),(-70,-68)]);fill(c,k);path(c,[(40,-196),(90,-170),(112,-60),(70,-80),(60,-130)]);fill(c,hs)
            for x in(-84,-44,-2,40,82):el(c,x,-82,26,22);fill(c,k if x<40 else hs,1,3.5)
            for i in range(16):x,y=r.uniform(-90,30),r.uniform(-190,-100);brush(c,[(x-14,y+6),(x,y-6),(x+14,y+4)],3,hl,.8)
        return
    _hair(c,p,front,sway,rim)
def snowhair(c,p):
    r=random.Random(5)
    for i in range(46):a=r.uniform(pi*1.05,pi*1.95);q=r.uniform(.72,1.02);el(c,cos(a)*132*q,-60+sin(a)*170*q,r.uniform(5,14),r.uniform(4,9));fill(c,'f4f8ff',.95)
def beard(c,p,d):
    k=p['hk'];X=lambda x:x+d*.8
    P=[(X(-114),20),(X(-108),90),(X(-80),156),(X(-34),194),(X(0),200),(X(36),194),(X(82),156),(X(109),90),(X(115),20),(X(92),74),(X(58),92),(X(30),100),(X(0),98),(X(-30),100),(X(-58),92),(X(-92),74)];smooth(c,P,k=1);fill(c,k,1,3.5)
    c.save();smooth(c,P,k=1);c.clip();c.rectangle(X(46),0,200,240);fill(c,p['hs'],.8);c.restore()
def glasses(c,d):
    for q in(-1,1):rrect(c,q*56+d-42,-24,84,58,20);fill(c,'ffffff',.10);rrect(c,q*56+d-42,-24,84,58,20);line(c,6,'2a2430')
    brush(c,[(d-14,-2),(d,-8),(d+14,-2)],5,'2a2430',1,1,1)
LEV=dict(skin=('dba880','a87458','7f4e44'),iris='4a3a2a',hair='ball',hk='30211c',hl='5c4038',hs='1c1210',cap=('e0622c','a03e1c','7a2c14'),cloth=('d85a28','9a3a1c','f08a50'),jaw=1,neck=1.08,beard=0,stub='3a2a28')
LEVN={**LEV,'hair':'short','cloth':('3a5a8a','26406a','5a7aaa')}
GER=dict(skin=('e6b894','b48068','8a5850'),iris='4a5a3a',hair='curly',hk='5a3622',hl='8a5a38',hs='3a2016',cloth=('6a3a3a','452428','8a5450'),jaw=1,neck=1.05,tired=1)
ZSO=dict(skin=('dcae8c','a67860','7c5048'),iris='3a2a20',hair='short',hk='14121a',hl='3a3848',hs='08070c',cloth=('3f6a50','274838','5a8a6c'),jaw=1.05,neck=1.12,beard=1)
PET=dict(skin=('ecd0bc','b08c8c','80606c'),iris='4a6a8a',hair='longcap',hk='c49a5a',hl='e6c484',hs='8a6638',cap=('8a3048','5c1e32','421424'),cloth=('5a6a94','3a466c','7c8cb4'),coat=('6a7aa4','42507a'),fem=1,jaw=.86,cw=.93,neck=.8,sw=.8,lip='a8606a')
PEG={**PET,'skin':('d2d6de','8c95ac','626c88'),'iris':'16203a','lip':'5a6a90'}
KAT=dict(skin=('d9a884','a47460','78504c'),iris='4a3020',hair='long',hk='1c1620',hl='4a3c50',hs='0c0a10',cloth=('4a5a6a','303c4a','6a7a8a'),vest=('b8402c','7d2828'),tag='KATI',fem=1,jaw=.9,cw=.96,neck=.84,sw=.84,lip='a04a4a')
OWO=dict(skin=('e4c0a8','b08878','846058'),iris='5a6a7a',hair='bun',hk='c8c4c8',hl='eeeaee',hs='8c8894',cloth=('7a4a6a','523048','9a6a8a'),age=1,fem=1,jaw=.92,cw=.96,neck=.84,sw=.8,lip='a86a68')
OMA=dict(skin=('dcb498','a87e6c','7c5850'),iris='5a5a5a',hair='old',hk='c4c0c0',hl='e8e4e4',hs='8a8688',cloth=('5a6a4a','3c4a34','7a8a68'),age=1,jaw=.98,neck=1.05,glas=1)
MGR=dict(skin=('e0b090','ac7c68','805650'),iris='3a4a3a',hair='bun',hk='8a3a24',hl='b85c3c',hs='5a2214',cloth=('3a6a72','244850','5a8a92'),fem=1,jaw=.94,cw=.98,neck=.9,sw=.86,glas=1,lip='b0484c')
def blink(t,o=0):
    x=(t+o)%3.9;return 1-abs(x-.09)/.09 if x<.18 else 0
def act(c,p,x,y,s,t,look=(0,0),wide=0,brow=0,mouth=0,turn=0,lid=0,rim=None,tilt=0,snowy=0,o=0,body=1,sway=1,bl=1,smile=0):
    c.save();c.translate(x,y+1.6*sin(t*1.7+o));c.scale(s,s);hair_b=p['hair'] in('long','longcap')
    H=lambda:(c.translate(0,190),c.rotate(tilt+.011*sin(t*.9+o)),c.translate(0,-190))
    if hair_b or p['hair']=='bun':c.save();H();hair(c,p,0,2*sin(t*1.3+o)*sway);c.restore()
    if body:torso(c,p,sin(t*1.7+o),rim)
    c.save();H();L=max(lid,blink(t,o) if bl else 0);st.face(c,p,look=look,lid=min(1,L),mouth=mouth,brow=brow,wide=wide,turn=turn)
    if p.get('beard'):
        beard(c,p,turn*22);X=turn*29
        if mouth>.05:el(c,X,126+mouth*8,25,3+mouth*12);fill(c,'2a0c14',1,3)
        else:brush(c,[(X-28,126),(X,128),(X+28,126)],5,INK,1,.2,.2)
    if smile:X=turn*29;[brush(c,[(X+q*30,127),(X+q*40,120-6*smile),(X+q*45,112-9*smile)],4,INK,.95,.5,.1) for q in(-1,1)]
    hair(c,p,1,2*sin(t*1.3+o)*sway,rim)
    if p.get('glas'):glasses(c,turn*22)
    if snowy:snowhair(c,p)
    c.restore();c.restore()
