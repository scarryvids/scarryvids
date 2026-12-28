"""Vertical Short: We Were FIVE in the Cave (2026-12-27 evening). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,tuk
from tuk import *
_act=cast.act
P1=dict(skin=('d8a886','a07060','78504a'),iris='5a7a9a',hair='old',hk='b8b4b4',hl='e8e4e4',hs='86828a',cloth=('c8402c','842a24','e8705a'),age=1,jaw=1.02,neck=1.12,beard=1,hel=('d8402c','8e2620'),num='1')
P2=dict(skin=('9a6444','6c4230','4a2c26'),iris='2a1a14',hair='long',hk='1c1418',hl='4a383c',hs='0e090c',cloth=('e0a828','9a6c1c','f8d060'),fem=1,jaw=.88,cw=.95,neck=.84,sw=.82,lip='7a3a34',hel=('f0b824','a87414'),num='2')
P3=dict(skin=('eac0a0','b48470','8a5a50'),iris='3a5a3a',hair='short',hk='a04a22',hl='d07a3c',hs='6a2c14',cloth=('3f8a5a','265a3c','6ab47e'),jaw=1.1,cw=1.05,neck=1.2,beard=1,hel=('46a868','28683e'),num='3')
P4=dict(skin=('f0ccb4','b8908a','8a6068'),iris='4a7aa0',hair='long',hk='d8b060',hl='f4dc98',hs='9a7434',cloth=('8a4ab0','582e78','b47cd4'),fem=1,jaw=.86,cw=.93,neck=.8,sw=.8,lip='b85a64',hel=('a05ac8','643484'),num='4')
P5=dict(skin=('e8b894','ae7c66','845448'),iris='4a5a3a',hair='short',hk='3a2620',hl='6c4a3a',hs='221412',cloth=('2f7ad0','1f4e8c','68a8ec'),jaw=.95,neck=1.03,hel=('3a8ae8','2458a0'),num='5')
RES=dict(skin=('cfb8a4','96807a','6a5658'),iris='7a8a90',hair='curly',hk='4a4040',hl='7c7070',hs='2e2628',cloth=('6a6458','46423c','8c8676'),age=1,tired=1,jaw=.9,cw=.94,neck=.95,beard=1)
TH=dict(skin=('b4ab98','7c7468','564e48'),iris='e8ece0',hair='short',hk='2a241e',hl='4a4034',hs='1a1612',cloth=('5a4c3c','3c3228','74644e'),jaw=.9,cw=.95,neck=.8,hel=('6a5a46','443828'),num='6',mud=1)
ALL=[P1,P2,P3,P4,P5]
def dome(c):path(c,[(-150,-66),(-166,-190,-96,-276,0,-278),(96,-276,166,-190,150,-66),(70,-98,-70,-98,-150,-66)])
def helmet(c,p,on=1):
    a,b=p['hel']
    for q in(-1,1):brush(c,[(q*124,-60),(q*118,40),(q*88,146)],9,'2a2430',1,.8,.8)
    dome(c);fill(c,a,1,6);c.save();dome(c);c.clip();smooth(c,[(50,-300),(96,-190),(84,-60),(200,-40),(200,-300)]);fill(c,b)
    for x in(-78,78):brush(c,[(x*.55,-276),(x*1.05,-180),(x*1.1,-70)],6,b if x<0 else INK,.7,.4,.4)
    smooth(c,[(-104,-228),(-126,-160),(-116,-150),(-88,-214)]);fill(c,'ffffff',.45)
    if p.get('mud'):
        for x,y,w,h in((-90,-120,40,26),(60,-230,54,30),(104,-120,34,40),(-30,-262,40,18)):smooth(c,[(x-w,y),(x-w*.3,y-h),(x+w*.7,y-h*.6),(x+w,y+h*.4),(x,y+h)]);fill(c,'33281c',.85)
    c.restore();path(c,[(-168,-52),(-160,-92,-70,-112,0,-112),(70,-112,160,-92,168,-52),(90,-84,-90,-84,-168,-52)]);fill(c,b,1,5)
    if p.get('mud'):   # the number is smeared on with a finger
        brush(c,[(30,-206),(-14,-190),(-28,-146),(-8,-122),(20,-130),(22,-152),(-4,-160),(-24,-146)],17,'d8ccb0',1,.6,.4);brush(c,[(2,-122),(4,-96)],6,'d8ccb0',.9)
    else:F_(c);c.set_font_size(92);e=c.text_extents(p['num']);c.move_to(-e[4]/2-2,-118);c.text_path(p['num']);col(c,INK);c.set_line_width(12);c.stroke_preserve();fill(c,'ffffff')
    rrect(c,-34,-268,68,50,18);fill(c,'2a2c34',1,5);el(c,0,-243,21,21);fill(c,'fff6d0' if on>.3 else '58606a',1,4)
    if on>0:glow(c,0,-243,90,'fff0b0',.9*on);glow(c,0,-243,330,'ffd890',.42*on)
def hact(c,p,x,y,s,t,on=1,look=(0,0),wide=0,brow=0,mouth=0,turn=0,lid=0,rim=None,tilt=0,o=0,bl=1,smile=0,dirt=0):
    q={**p};c.save();c.translate(x,y+1.6*sin(t*1.7+o));c.scale(s,s);H=lambda:(c.translate(0,190),c.rotate(tilt+.011*sin(t*.9+o)),c.translate(0,-190))
    if p['hair']=='long':c.save();H();cast.hair(c,p,0,2*sin(t*1.3+o));c.restore()
    torso(c,p,sin(t*1.7+o),rim)
    c.rectangle(-438*p.get('sw',1),752,876*p.get('sw',1),900);fill(c,p['cloth'][0]);c.rectangle(100,752,338*p.get('sw',1),900);fill(c,p['cloth'][1])
    brush(c,[(-250,330),(-120,520),(-40,900)],22,INK,.9,1,1);brush(c,[(250,330),(120,520),(40,900)],22,INK,.9,1,1);brush(c,[(-250,330),(-120,520),(-40,900)],13,'d8d0c0',1,1,1);brush(c,[(250,330),(120,520),(40,900)],13,'a8a094',1,1,1)
    c.save();H();L=max(lid,cast.blink(t,o) if bl else 0);st.face(c,p,look=look,lid=min(1,L),mouth=mouth,brow=brow,wide=wide,turn=turn)
    if p.get('beard'):
        cast.beard(c,p,turn*22);X=turn*29
        if mouth>.05:el(c,X,126+mouth*8,25,3+mouth*12);fill(c,'2a0c14',1,3)
        else:brush(c,[(X-28,126),(X,128),(X+28,126)],5,INK,1,.2,.2)
    if smile:X=turn*29;[brush(c,[(X+k*30,127),(X+k*40,120-6*smile),(X+k*45,112-9*smile)],4,INK,.95,.5,.1) for k in(-1,1)]
    if dirt:
        for a,b,w in((-70,60,30),(64,84,24),(-30,-40,26),(80,-6,18)):smooth(c,[(a-w,b),(a,b-w*.5),(a+w,b+2),(a+w*.2,b+w*.6)]);fill(c,'4a3a2c',.38*dirt)
    if p.get('mud'):
        for a,b,w in((-74,50,44),(60,96,46),(-20,160,40),(90,10,26)):smooth(c,[(a-w,b),(a-w*.2,b-w*.7),(a+w,b-4),(a+w*.4,b+w*.8)]);fill(c,'3a2e20',.8)
        for k in(-1,1):glow(c,k*54*.95+turn*22,-1,60,'f0fff0',.35)
    cast.hair(c,p,1,2*sin(t*1.3+o),rim)
    if p.get('hel'):helmet(c,p,on)
    c.restore();c.restore()
# ---------- places
def spike(c,x,w,h,y0,k,k2,d=1):
    path(c,[(x-w,y0),(x-w*.6,y0+d*h*.3),(x-w*.32,y0+d*h*.62),(x-w*.04,y0+d*h),(x+w*.18,y0+d*h*.7),(x+w*.5,y0+d*h*.34),(x+w,y0)]);fill(c,k,1,5);path(c,[(x+w*.1,y0),(x-w*.04,y0+d*h),(x+w*.18,y0+d*h*.7),(x+w*.5,y0+d*h*.34),(x+w,y0)]);fill(c,k2,.8)
    for i in range(4):a=.15+.17*i;brush(c,[(x-w*(.72-a*.7),y0+d*h*a),(x-w*.1,y0+d*h*(a+.05)),(x+w*(.6-a*.6),y0+d*h*(a-.01))],3,INK,.45)
def hall(c):
    vg(c,0,0,W,H,[(0,'10202e'),(.5,'24465a'),(1,'122430')]);r=random.Random(4)
    glow(c,960,460,760,'5a94a0',.6)
    for x in range(380,1600,95):spike(c,x+r.uniform(-20,20),r.uniform(40,70),r.uniform(160,420),-10,'2c5264','1c3a4a')
    for x in range(400,1600,110):spike(c,x+r.uniform(-20,20),r.uniform(44,80),r.uniform(120,300),830,'2c5264','1c3a4a',-1)
    for x,w,h in((700,96,520),(830,54,300),(1090,60,330),(1230,110,560),(500,120,600),(1420,120,600)):spike(c,x,w,h,-10,'1c3648','10222e')
    path(c,[(0,800),(500,770),(800,806),(1200,776),(1920,810),(1920,1080),(0,1080)]);fill(c,'142834',1,6);[brush(c,[(r.uniform(500,1400),r.uniform(840,1060)) for _ in(0,)]*1+[(960+r.uniform(-400,400),r.uniform(830,1060)),(960+r.uniform(-400,400),r.uniform(830,1060))],4,'2c5264',.5) for i in range(8)]
def rock(c,k=('3a6478','28485a','16303e')):
    vg(c,0,0,W,H,[(0,k[2]),(.45,k[0]),(1,k[2])]);r=random.Random(9)
    for i in range(46):
        x,y,w=r.uniform(500,1420),r.uniform(-20,1100),r.uniform(60,170);P=[(x+w*cos(a)*r.uniform(.7,1.1),y+w*.6*sin(a)*r.uniform(.7,1.1)) for a in np.linspace(0,2*pi,8)[:-1]];path(c,P);fill(c,k[i%3],.75,3);brush(c,[P[4],P[5],P[6]],5,'8ac0c8',.3)
def rock1(c):rock(c,('8a4a44','5c302e','34191c'))
def rock2(c):rock(c,('8a7034','5e4a22','352812'))
def rock3(c):rock(c,('3f7a5a','28523e','142e24'))
def rock4(c):rock(c,('6a4a88','46305e','281a38'))
def rock5(c):rock(c,('3a5e94','264068','14243c'))
def meadow(c):
    vg(c,0,0,W,560,[(0,'58b4e8'),(1,'d0f0f8')]);glow(c,1150,130,420,'fff8d0',.9);el(c,1150,130,54,54);fill(c,'fffbe0')
    for x,y,s in((760,170,1),(1010,250,.7),(1330,240,1)):[(el(c,x+a*s,y+b*s,w*s,w*.62*s),fill(c,'ffffff',.95)) for a,b,w in((-60,8,50),(0,-10,66),(64,8,48))]
    smooth(c,[(0,470),(400,380),(760,450),(1100,370),(1500,440),(1920,390),(1920,1100),(0,1100)]);fill(c,'7ab8a0',1,4);firs(c,520,'3f7a5a',34,(60,130),5)
    smooth(c,[(0,540),(600,500),(1200,530),(1920,500),(1920,1100),(0,1100)]);fill(c,'8ac850',1,5);smooth(c,[(0,760),(700,720),(1300,770),(1920,730),(1920,1100),(0,1100)]);fill(c,'6cb040');r=random.Random(2)
    for i in range(150):x,y=r.uniform(560,1360),r.uniform(560,1070);z=.5+(y-540)/500;brush(c,[(x,y),(x+4*z,y-20*z),(x+10*z,y-34*z)],6*z,'4a8a30',.8,.8,.05)
    for i in range(40):x,y=r.uniform(600,1320),r.uniform(580,1060);el(c,x,y,7,7);fill(c,r.choice(('ffffff','ffe04a','f08ab0')),1,2)
def shaft(c,cx=960,cy=300,R0=120,bright=1):
    c.rectangle(0,0,W,H);fill(c,'060c14');r=random.Random(8);ks=['0a141e','10202c','183040','224656','356878','5a98a0']
    for i,k in enumerate(ks):
        R=R0*(1+(len(ks)-1-i)**1.35*.72+.12);P=[(cx+R*cos(a)*r.uniform(.88,1.1),cy+R*sin(a)*r.uniform(.88,1.12)+(R-R0)*.22) for a in np.linspace(0,2*pi,17)[:-1]];path(c,P);fill(c,k,1,5)
        for j in range(16):a=j*pi/8+.2*i;brush(c,[(cx+R*.98*cos(a),cy+R*.98*sin(a)+(R-R0)*.22),(cx+R*.85*cos(a+.05),cy+R*.85*sin(a+.05)+(R-R0)*.2)],5,INK,.6)
    P=[(cx+R0*cos(a)*r.uniform(.92,1.06),cy+R0*sin(a)*r.uniform(.92,1.06)) for a in np.linspace(0,2*pi,19)[:-1]];path(c,P);fill(c,'d8f4ff',1,6);c.save();path(c,P);c.clip();vg(c,cx-R0*1.2,cy-R0*1.2,R0*2.4,R0*2.4,[(0,'6ac0f0'),(1,'f0fcff')]);[brush(c,[(cx+R0*1.1*cos(a),cy+R0*1.1*sin(a)),(cx+R0*.86*cos(a+.06),cy+R0*.86*sin(a+.06))],9,'5aa040',1,1,.1) for a in np.linspace(0,2*pi,44)];c.restore();glow(c,cx,cy,R0*3.4,'d0f4ff',.6*bright)
def shaftb(c):shaft(c)
def pitb(c):shaft(c,960,360,96,.6);dim(c,'03060c',.12)
def eyes(c,x,y,s,a,bl=0):
    if a<=0:return
    for q,z in((-1,1),(1,.86)):glow(c,x+q*34*s,y+q*3*s,50*s,'d8ffe8',.55*a);el(c,x+q*34*s,y+q*3*s,11*s*z,13*s*z*(1-bl));fill(c,'f0fff4',a);el(c,x+q*34*s,y+q*3*s,3*s,4*s*(1-bl));fill(c,'101810',a)
def lurk(c,x,y,s,a,k='050a10'):
    """a thin hunched shape without a lamp"""
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(-60,30),(-86,-60,-50,-130,0,-132),(54,-130,84,-60,58,34),(110,70,150,150,160,420),(200,1500),(-200,1500),(-160,420),(-150,140,-110,70,-60,30)]);fill(c,k,a);c.restore()
def longhand(c,x,y,s,q=1,r=0,k=('b4ab98','7c7468')):
    """pale hand with far too long fingers, coming over an edge from the right"""
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    for i in range(4):
        w=[(120,-10+i*16),(40-i*4,-50+i*22),(-60*q-i*8,-34+i*30),(-120*q+i*14,30+i*34)]
        for ww,kk in((38,INK),(27,k[0] if i<3 else k[1])):brush(c,w,ww,kk,1,1,.55)
        a=w[2];brush(c,[(a[0]-4,a[1]-12),(a[0]+3,a[1]),(a[0]+2,a[1]+10)],3.5,INK,.7);b=w[3];el(c,b[0]+2,b[1]-2,7,12,.8);fill(c,'5a4a3a',1,2)
    c.restore()
# ---------- shots
SP=[(760,330,.40,0),(960,270,.42,2),(1160,330,.40,3),(850,560,.52,1),(1075,560,.54,4)]   # x,y,size,person
def group(c,t,look=(0,0),wide=0,on=None,o5=1,say=None,**k):
    for j,(x,y,s,i) in enumerate(SP):hact(c,ALL[i],x,y,s,t,on=(o5 if i==4 else 1),look=look if not callable(look) else look(i),wide=wide,o=j*1.3,mouth=(.9*tk(('on','tw','th','fo','fi')[i]+say,t) if say else 0),**k)
def S_group(c,t,u,d):
    q=ss(u,VO['a2']-.1-(t-u),d);cam(c,1.16-.06*ss(u,0,1.6)+.08*q,960,440);bgp(c,'hall');lurk(c,1068,150,.62,.92,'0a1620');eyes(c,1068,105,.5,.9*ss(u,.5,.9)*(1-ss(u,1.7,1.9)));group(c,t,brow=.1);vig(c,.45)
def cnt(i,p,day=0):
    k=('on','tw','th','fo','fi')[i]+p
    def f(c,t,u,d):
        z=1+.16*math.exp(-u*14);cam(c,z*(1.02+.03*u),960,470);bgp(c,'meadow' if day else f'rock{i+1}',5);hact(c,ALL[i],960+(-1)**i*18,500,1.12,t,on=0 if day else 1,look=(0,0),mouth=.95*tk(k,t),turn=(-1)**i*.12,brow=-.1 if not day else .2,smile=.8*day*(1-tk(k,t)),bl=0,o=i,dirt=day*.9,rim=None);vig(c,.12 if day else .5)
    return f
def beam(c,x,y,r,dk=.97):
    c.save();g=C.RadialGradient(x,y,r*.45,x,y,r);g.add_color_stop_rgba(0,.01,.02,.05,0);g.add_color_stop_rgba(1,.01,.02,.05,dk);c.set_source(g);c.rectangle(-200,-200,2400,1500);c.fill();c.restore()
def S_dark1(c,t,u,d):
    k=VO['x1']-(t-u);x=lerp(760,1120,ss(u,.05,k-.15))-250*ss(u,k-.05,k+.12);cam(c,1.1,960,440);bgp(c,'hall');lurk(c,1090,330,.95,1,'060d14');beam(c,x,430+30*sin(u*3),250);eyes(c,1090,262,.95,ss(u,k-.02,k+.06),cast.blink(u,3.9-k-.55));vig(c,.4)
def S_frozen(c,t,u,d):cam(c,1.12+.03*u,960,440,3*sin(t*40)*.4);bgp(c,'hall');group(c,t,look=lambda i:(1 if i in(0,1,2) else -.9,-.3),wide=1,brow=-.8,bl=0);vig(c,.6)
def S_lead(c,t,u,d):cam(c,1.03+.02*u,960,470);bgp(c,'rock1',5);k=VO['on6']-(t-u);hact(c,P1,960,500,1.18,t,look=(lerp(-.8,0,ss(u,k+.6,k+.8)),0),brow=.6,turn=-.2,mouth=.95*tk('on6',t));vig(c,.5)
def S_strips(c,t,u,d):
    c.rectangle(0,0,W,H);fill(c,'060c14');h=110;ks=[k+'2' for k in('on','tw','th','fo','fi')]+['x2']
    for i,k in enumerate(ks):
        y=70+i*(h+5);a=ss(t,VO[k]-.05,VO[k]+.03);b=.08*math.exp(-max(0,t-VO[k])*10)*a;c.save();c.rectangle(640,y,640,h);c.clip()
        if i<5:bgp(c,f'rock{i+1}',9);hact(c,ALL[i],960+(-1)**i*70,y+72,.37*(1+b),t,on=a,mouth=.9*tk(k,t),look=((-.9 if t<VO['x2']-.1 else 0),(0 if t<VO['x2']-.1 else .9)),wide=.3+.7*(t>VO['x2']),bl=0,o=i);c.rectangle(600,y,720,h);fill(c,'04080e',.84*(1-a))
        else:
            c.rectangle(600,y,720,h);fill(c,'03060a');lurk(c,960,y+66,.6,1,'0a141c');eyes(c,960,y+58,1.0,a)
        c.restore();c.rectangle(600,y+h,720,5);fill(c,'000000')
def blanket_(c,x,y,s):
    for q in(-1,1):path(c,[(x+q*70*s,y+215*s),(x+q*210*s,y+235*s,x+q*400*s,y+330*s,x+q*470*s,y+800*s),(x+q*30*s,y+800*s),(x+q*60*s,y+560*s,x+q*30*s,y+400*s,x+q*70*s,y+215*s)]);fill(c,'c8ccd0' if q<0 else '848c98',1,6);[brush(c,[(x+q*(120+i*70)*s,y+(270+i*20)*s),(x+q*(140+i*76)*s,y+460*s),(x+q*(130+i*90)*s,y+760*s)],5,INK,.5) for i in range(4)]
def S_found(c,t,u,d):
    cam(c,1.0+.06*u,960,500);bgp(c,'rock',3);x=960;hact(c,RES,x,430,.86,t,on=0,look=(.3*sin(u*2),.5),brow=-.9,wide=.7,dirt=1,o=2);blanket_(c,x,430+0,.86);beam(c,960+14*sin(u*2),470+10*sin(u*3),620,.95);vig(c,.4)
def S_cry(c,t,u,d):
    cam(c,1.05+.05*u,960,470);bgp(c,'rock',6);y=470+3*sin(t*23);hact(c,RES,960,y,1.3,t,on=0,look=(0,.7),brow=-1.1,wide=.2,lid=.35,mouth=.18,dirt=1,bl=0);blanket_(c,960,y,1.3)
    for q in(-1,1):
        Y=(u*.8+.4*(q>0))%1;X=960+q*66*1.3;yy=y+30+170*Y;path(c,[(X,yy-26),(X-14,yy+2,X+14,yy+2,X,yy-26)]);brush(c,[(X,y+20),(X+q*4,yy-10)],7,'c0e8ff',.7);el(c,X+q*4,yy,9,13);fill(c,'e0f6ff',.95,3)
    vig(c,.5)
def S_warn(c,t,u,d):
    k=VO['re1']-(t-u);q=ss(u,k+1.3,k+1.8);cam(c,1.02+.05*u,960,460);bgp(c,'rock',6);hact(c,RES,960,440,1.42,t,on=0,look=(lerp(0,.95,q),0),brow=-.9,wide=.6+.6*q,mouth=.9*tk('re1',t),dirt=1,turn=.15*q,bl=0);vig(c,.6)
def wallb(c):
    rock(c,('4a7486','34586a','1e3c4c'));r=random.Random(6)
    for i,(s,y,z) in enumerate((('ONE',150,60),('ONE  ONE',250,58),('ONE  TWO',350,58),('ONE TWO THREE',455,50),('ONE TWO THREE',560,50),('FOUR FIVE SIX',650,54))):
        if not z:s='ONE TWO THREE'
        c.save();c.translate(960+(-30 if i%2 else 20),y);c.rotate((-.05,.04,-.03,.05,-.02,.02)[i]);c.select_font_face('Comic Relief',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(z or 64);e=c.text_extents(s);x=-e[4]/2
        for ch in s:
            c.save();c.translate(x,r.uniform(-7,7));c.rotate(r.uniform(-.14,.14));c.move_to(3,4);col(c,'0a1a22');c.show_text(ch);c.move_to(0,0);col(c,'e8f4f0');c.show_text(ch);c.new_path();c.restore();x+=c.text_extents(ch)[4]
        c.restore()
def S_wall(c,t,u,d):
    k=VO['re2']-(t-u);q=ss(u,k+1.5,d-.35);cam(c,1.0+.02*u,960,500);bgp(c,'wallb');beam(c,960,lerp(200,560,q),lerp(290,360,q),.985);glow(c,960,lerp(200,560,q),380,'ffe0a0',.18);vig(c,.3)
def slope(c):
    hall(c);path(c,[(0,960),(640,860),(900,740),(1280,560),(1920,300),(1920,1100),(0,1100)]);fill(c,'0e1e28',1,7);[brush(c,[(560+i*90,930-i*44),(620+i*90,900-i*42),(660+i*90,890-i*44)],7,'3a6a7c',.7) for i in range(9)]
def S_climb(c,t,u,d):
    k=VO['d2']-(t-u);e=ss(u,k,k+.6);w=u*22;cam(c,1.02+.03*u,960,520);bgp(c,'slope');Y=lambda x:lerp(740,560,(x-900)/380) if x>900 else lerp(860,740,(x-640)/260)
    n=[(P1,1235),(P2,1155),(None,1080),(P3,1005),(P4,930),(P5,845)]
    x=lerp(640,720,ss(u,k,d))+w*.6;a=e;lurk(c,x,Y(x)-150,.42,a,'04080c');eyes(c,x,Y(x)-168,.45,a,cast.blink(u,1.2))
    for i,(p,x) in enumerate(n):
        x+=w-20;y=Y(x)+6;h=190;fig(c,x,y,h,(p or RES)['cloth'][0],'2a2c38',(p or RES)['skin'][0],t=u*.8+i*.23,walk=.75,hat=p['hel'][0] if p else '4a4040')
        if p:hy=y-h*.96;f=1 if i<5 else (.35+.65*(sin(t*31)*sin(t*13)>-.2));glow(c,x+4,hy,34,'fff6d0',1*f);glow(c,x+16,hy+10,150,'ffd890',.5*f)
    vig(c,.45)
def S_ear(c,t,u,d):
    q=ss(t,VO['d3'],EN['d3']) if t<VO['fo3']-.05 else 1;x3=ss(t,VO['x3']-.1,VO['x3']+.05);cam(c,1.02+.05*q+.12*x3,900,440);bgp(c,'rock5',7);dim(c,'02060c',.3)
    X=lerp(1240,1112,q)-14*x3;Y=lerp(330,370,q);z=lerp(.8,1.25,q)+.1*x3;lurk(c,X,Y,z,.97,'03070c');eyes(c,X-6*z,Y-50*z,z*.9,lerp(.35,1,q))
    hact(c,P5,806,480,1.14,t,on=.7+.3*(sin(t*31)*sin(t*13)>-.2),look=(lerp(.2,1.05,q),0),wide=.5+.8*x3,brow=-.6-.4*x3,mouth=.95*tk('fi3',t) or .12*x3,turn=-.15,bl=0,dirt=.7);vig(c,.5)
def S_shaft(c,t,u,d):
    cam(c,1.0+.12*ss(u,0,d),960,420);bgp(c,'shaftb');rays(c,t);rope(c,t);[(el(c,960+sin(i*7+t*.3)*230,(i*61+t*26)%800,3,3),fill(c,'e8fbff',.6)) for i in range(16)];vig(c,.3)
def rays(c,t):
    for i,a in enumerate((-.5,-.2,.12,.42)):
        c.save();c.translate(960,300);c.rotate(a+.02*sin(t+i));g=C.LinearGradient(0,0,0,800);g.add_color_stop_rgba(0,.85,.97,1,.32);g.add_color_stop_rgba(1,.85,.97,1,0);path(c,[(-30,0),(30,0),(100,800),(-100,800)]);c.set_source(g);c.fill();c.restore()
def rope(c,t,x=985):
    P=[(x-30,300),(x-6+5*sin(t*1.2),560),(x+9*sin(t*1.2+.6),820),(x+14*sin(t*1.2+1),1100)];brush(c,P,20,INK,1,.5,1);brush(c,P,12,'e08a3a',1,.5,1)
def S_ropecount(c,t,u,d):
    i=max([0]+[j for j,k in enumerate(('on','tw','th','fo','fi')) if t>=VO[k+'4']-.06]);T0=VO[('on','tw','th','fo','fi')[i]+'4']-.06;p=next(s for s in SP if s[3]==i);pv=next(s for s in SP if s[3]==max(0,i-1));q=ss(t,T0,T0+.13) if i else 1;x,y,s=[lerp(pv[j],p[j],q) for j in range(3)]
    cam(c,1.5,x,y+40);bgp(c,'hall');dim(c,'a0e0f0',.10);group(c,t,say='4',brow=.1,dirt=.8);glow(c,960,-100,900,'d0f4ff',.4);vig(c,.35)
def S_empty(c,t,u,d):cam(c,1.05+.05*u,960,470);bgp(c,'hall');beam(c,960+150*sin(u*2.4-1),440,300,.96);vig(c,.4)
def S_relief(c,t,u,d):
    e=EN['e3'];h=ss(t,e-.05,e+.55);off=t>e+.62;fl=0 if off else (1 if t<e-.5 else float(sin(t*47)*sin(t*19)>-.1));cam(c,1.02+.03*u,960,470);bgp(c,'rock5',6);dim(c,'02060c',.25)
    hact(c,P5,940,480,1.16,t,on=fl,look=(0,-.7),smile=1.3*(1-h),lid=.2*(1-h),brow=-.3,dirt=.8,bl=0,wide=.4*h);glow(c,940,-60,700,'d0f4ff',.45)
    longhand(c,lerp(1500,1195,h),lerp(820,756,h),1.05,1,-.1)
    if off:dim(c,'010206',.93)
    vig(c,.5)
def S_up(c,t,u,d):
    cam(c,1.04,960,420);bgp(c,'shaftb');rays(c,t);rope(c,t);v=u*46
    for p,y0,h in((P3,470,120),(P4,690,190),(TH,1010,300)):
        y=y0-v*(h/200);h2=h*(1-.10*u);x=lerp(962,990,(y-300)/600);dk=p is TH
        fig(c,x,y,h2,p['cloth'][0],'2a2c38',p['skin'][0],hat=p['hel'][0],t=u*.5,walk=.3)
        for q in(-1,1):brush(c,[(x+q*h2*.12,y-h2*.76),(x+q*h2*.14,y-h2*.95),(x+q*2,y-h2*1.12)],h2*.06,INK,1,1,1);brush(c,[(x+q*h2*.12,y-h2*.76),(x+q*h2*.14,y-h2*.95),(x+q*2,y-h2*1.12)],h2*.042,p['cloth'][0],1,1,1)
        if not dk:glow(c,x,y-h2*.98,h2*.35,'ffe8b0',.7)
    vig(c,.35)
def hole(c,x,y,w):
    el(c,x,y,w,w*.3);fill(c,'5a4a34',1,7);el(c,x,y+w*.03,w*.88,w*.24);fill(c,'05080c',1,4)
def tripod(c,x,y,h):
    for q in(-1,0,1):
        P=[(x,y-h),(x+q*h*.42,y+(20 if q else -30))]
        for w,k in((18,INK),(10,'d8dce0' if q<1 else '98a0a8')):c.new_path();c.move_to(*P[0]);c.line_to(*P[1]);line(c,w,k)
    el(c,x,y-h,20,20);fill(c,'e0402c',1,5)
def S_grass(c,t,u,d):
    cam(c,1.1-.05*ss(u,0,d),960,520);bgp(c,'meadow');hole(c,960,700,150);tripod(c,960,700,330);brush(c,[(960,380),(960,690)],8,INK,1,1,1);brush(c,[(960,380),(960,690)],5,'e08a3a',1,1,1)
    for i,(p,x,y,h) in enumerate(((P1,1190,760,300),(P2,730,660,220),(P3,800,640,215),(None,1120,650,205),(P4,700,770,290),(TH,1060,640,212))):fig(c,x,y,h,(p or RES)['cloth'][0],'3a3c48',(p or RES)['skin'][0],hat=p['hel'][0] if p else '4a4040',t=.1*i,walk=.1,flip=-1 if x>960 else 1)
    vig(c,.12)
def S_hole(c,t,u,d):
    cam(c,1.25+.12*u,960,600);bgp(c,'meadow');hole(c,960,620,230);r=random.Random(3);[brush(c,[(960+230*cos(a),620+69*sin(a)+8),(960+236*cos(a)+4*sin(t*2+a*3),620+69*sin(a)-24),(960+246*cos(a)+8*sin(t*2+a*3),620+69*sin(a)-44)],9,'4a8a30',1,.9,.05) for a in np.linspace(.1,pi-.1,26)];vig(c,lerp(.1,.45,u/d))
def S_thing(c,t,u,d):
    k=VO['x5']-(t-u);q=ss(u,k-.28,k+.02);cam(c,1.02+.05*u+.1*ss(u,k,k+.2),960,470);bgp(c,'meadow',5);hact(c,TH,960,lerp(560,500,q),1.16,t,on=0,look=(0,lerp(1,0,q)),lid=.8*(1-q),wide=1.4*q,tilt=lerp(.22,.04,q),mouth=.8*tk('x5',t),smile=2.4*q*(1-min(1,2*tk('x5',t))),brow=.2,bl=0);vig(c,lerp(.1,.5,q))
def arm(c,x,y,s,p,t):
    """raised fist"""
    P=[(x,y+330*s),(x+20*s,y+120*s),(x,y-60*s)]
    for w,k in((112*s,INK),(98*s,p['cloth'][0])):brush(c,P,w,k,1,1,.8)
    el(c,x,y-90*s,56*s,58*s);fill(c,p['skin'][0],1,6*s+1);[brush(c,[(x+(-34+i*22)*s,y-128*s),(x+(-34+i*22)*s,y-88*s)],4,INK,.7) for i in range(4)]
def S_cheer(c,t,u,d):
    q=ss(t,VO['g1']+D['g1'][0]*.5,VO['g1']+D['g1'][0]*.62);z=ss(t,EN['g1']-.35,EN['g1']+.3);cam(c,1.0+.03*u+.75*z,lerp(960,1016,z),lerp(470,640,z));bgp(c,'meadow',3);b=lambda i:-22*abs(sin(t*8+i))*q*(1-z*.6)
    pp=[(P1,745,360,.42),(P2,890,310,.40),(P3,1040,310,.42),(P4,1185,360,.42),(RES,800,640,.46)]
    for i,(p,x,y,s) in enumerate(pp):
        if q>.2 and p is not RES:arm(c,x+(-62 if i<2 else 62),y-90+b(i)+60*(1-q),.42,p,t)
        hact(c,p,x,y+b(i),s,t,on=0,mouth=.9*q*(.6+.4*sin(t*9+i)),smile=1*(1-q),brow=-.4,o=i,lid=.2*q,dirt=.8)
        if p is RES:blanket_(c,x,y+b(i),s)
    hact(c,TH,1020,610,.54,t*.0+1,on=0,look=(0,0),wide=1.3,smile=2.6,bl=0,tilt=.03+.10*z);vig(c,lerp(.1,.65,z))
def S_five(c,t,u,d):
    cam(c,1.02+.03*u,960,460);c.rectangle(0,0,W,H);fill(c,'04080e');bgp(c,'rock5',6);dim(c,'020610',.72);a=.28*float(sin(t*37)*sin(t*11)>.25)
    hact(c,P5,960,510,1.14,t,on=a,look=(0,-1.1),wide=.9,brow=-1,mouth=.8*tk('h1',t),dirt=1.6,bl=0);dim(c,'020814',.38);glow(c,960,-40,620,'a8d8f0',.38);vig(c,.8)
def S_pit(c,t,u,d):
    q=u/d;cam(c,1.5-.38*ss(u,0,d*.8),960,400);bgp(c,'pitb');cx,cy,R=960,360,96
    for i,a in enumerate((-2.5,-1.9,-.95,-.35,.35)):x,y=cx+R*1.0*cos(a),cy+R*1.0*sin(a);el(c,x,y,20,24,a+pi/2);fill(c,'0c1a24',1);el(c,x+20*cos(a),y+20*sin(a),42,24,a+pi/2);fill(c,'0c1a24')
    a=2.6;x,y=cx+R*.86*cos(a),cy+R*.86*sin(a);el(c,x,y,24,31,a+pi/2-.5);fill(c,'060c12');el(c,x-22,y+16,52,30,a+pi/2);fill(c,'060c12');eyes(c,x+2,y,.22,1)
    w=.5*sin(t*3.2);bx,by=cx-10,cy+R*.62;brush(c,[(x-10,y+30),(bx-38,by+30),(bx,by)],13,'060c12',1,1,1)
    for i in range(5):f=-1.9+i*.36+w;brush(c,[(bx,by),(bx+24*cos(f),by+24*sin(f)),(bx+58*cos(f+.12),by+58*sin(f+.12))],8,'060c12',1,.9,.3)
    vig(c,.55)
    a=ss(t,EN['h2']+.1,EN['h2']+.3)
    if a>0:c.save();c.identity_matrix();txt(c,'DID YOU HEAR ME?',540,1330,98,'ffd23a',a=a);txt(c,'Listen again, right after four.',540,1420,54,'ffffff',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B','hall'):M.__dict__[k]=v
M.hall=hall
M.COL.update({'on':(1,.55,.45),'tw':(1,.85,.35),'th':(.55,1,.65),'fo':(.85,.65,1),'re':(.8,.9,1)})
_m=lambda p,i,g,po:(cnt(i,p,p=='5'),[(g,('on','tw','th','fo','fi')[i]+p)],po)
M.build([(S_group,[(.08,'a1'),(.1,'a2')],.12),*[_m('1',i,.03,.03) for i in range(5)],(S_dark1,[(1.25,'x1')],.75),
(S_frozen,[(.1,'b1')],.25),(S_lead,[(.1,'on6')],.2),(S_strips,[(.12,'on2'),(.02,'tw2'),(.02,'th2'),(.02,'fo2'),(.02,'fi2'),(.28,'x2')],.55),
(S_found,[(.1,'c1')],.1),(S_cry,[(.1,'c2')],.45),(S_warn,[(.05,'re1')],.25),(S_wall,[(.1,'re2')],.75),
(S_climb,[(.1,'d1'),(.12,'d2')],.2),(S_ear,[(.05,'d3')],.1),(cnt(3,'3'),[(.03,'fo3')],.02),(S_ear,[(.03,'fi3'),(.0,'x3')],.75),
(S_shaft,[(.35,'e1')],.3),(S_ropecount,[(.08,'on4'),(.02,'tw4'),(.02,'th4'),(.02,'fo4'),(.02,'fi4')],.1),(S_empty,[(.75,'e2')],.2),(S_relief,[(.05,'e3')],.95),
(S_up,[(.15,'f1')],.35),(S_grass,[(.1,'f2')],.15),*[_m('5',i,.05,.06) for i in range(4)],(S_hole,[],1.15),(S_thing,[(.35,'x5')],.6),(S_cheer,[(.1,'g1')],.75),
(S_five,[(.8,'h1')],.3),(S_pit,[(.1,'h2')],2.1)])
if __name__=='__main__':M.main()
