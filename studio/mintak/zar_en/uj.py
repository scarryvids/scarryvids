"""Vertical Short: In This Town, Your Neighbor LOCKS YOU IN at Night (2026-12-29 morning). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,cast,tuk
from tuk import *
_h0=cast.hair
def hair(c,p,front=1,sway=0,rim=None):
    if p['hair']!='bob':return _h0(c,p,front,sway,rim)
    k,hl,hs=p['hb'];s=sway
    if not front:
        P=[(-128,-80),(-158,0,-168,90,-150+s,176),(-120+s,206,-60,196,-40,190),(40,190),(60,196,120+s,206,152+s,176),(170,90,160,0,128,-80)];path(c,P);fill(c,hs,1,4.5);return
    L=[(6,-196),(-50,-236,-124,-206,-142,-110),(-162,-20,-172,80,-152+s,180),(-136+s,196,-116+s,192,-104+s,176),(-108,120,-120,60,-114,10),(-104,-40,-70,-86,-30,-112),(-6,-130,10,-160,6,-196)]
    Q=[(-6,-200),(60,-240,130,-204,146,-106),(164,-20,172,80,154+s,180),(138+s,196,118+s,192,106+s,176),(110,120,122,60,118,10),(112,-50,92,-90,60,-116),(26,-140,-4,-160,-6,-200)]
    clump(c,L,k,4.5);clump(c,Q,hs,4.5)
    for i in range(5):x=-124-i*7;brush(c,[(-6-i*12,-196+i*3),(-88-i*7,-130),(x+2,0),(x+4+s,166)],5 if i%2 else 3,hl if i%2 else INK,.75,.05,.05)
    for i in range(4):x=124+i*8;brush(c,[(14+i*16,-200+i*3),(98+i*7,-130),(x-2,0),(x-4+s,166)],3,hl if i%2 else INK,.6,.05,.05)
cast.hair=hair
NO=dict(skin=('f2c8a6','bd8a72','8c5a50'),iris='2f7f74',hair='bob',hk='8a3a20',hl='f0905a',hs='7a2e1a',hb=('c25a30','f49a62','84341c'),cloth=('f2c14a','bd8a2c','ffdf8a'),fem=1,jaw=.9,cw=.95,neck=.8,sw=.78,lip='c05a50')
RO=dict(skin=('ecc8ae','b98f7c','8a6258'),iris='5a7fa0',hair='bun',hk='d8d4dc',hl='ffffff',hs='a29cb0',cloth=('d8708a','9c4664','f0a0b0'),age=1,fem=1,jaw=.92,cw=.96,neck=.84,sw=.8,lip='c06870')
TOM=dict(skin=('b98058','855640','5e3c30'),iris='3a2a1c',hair='short',hk='1c1618',hl='4a3c3a',hs='0e0a0c',cloth=('5a9a6a','386a4a','82bc8e'),jaw=1.02,neck=1.08,beard=1)
WET=('b9c4c6','7f8f96','56666e')
GOLD,GOLD2='f4c23c','a8741c'
# ---------- doors seen from outside
def siding(c,a,b):
    vg(c,0,0,W,H,[(0,a),(1,b)])
    for y in range(0,H,54):c.rectangle(0,y,W,5);fill(c,INK,.20);c.rectangle(0,y+5,W,5);fill(c,'ffffff',.13)
def door(c,k,k2,k3,wall_=('9fd4cc','5f9ea6'),inside='ffd98a'):
    """x 720-1200, pane y 60-400, brass lock at 1130,560"""
    siding(c,*wall_);c.rectangle(676,-20,568,1140);fill(c,'fff4e2',1,9);c.rectangle(1210,-20,34,1140);fill(c,'d8c4b0');c.rectangle(720,-20,480,1140);fill(c,k,1,8);c.rectangle(1168,-20,32,1140);fill(c,k2)
    for y,h in((440,250),(730,340)):c.rectangle(770,y,270 if y<700 else 380,h);fill(c,k3,1,6);c.rectangle(792,y+22,226 if y<700 else 336,h-44);fill(c,k,1,4)
    PN(c,24);fill(c,'fff4e2',1,7);PN(c);fill(c,inside,1,6)
    rrect(c,1080,452,92,230,20);fill(c,GOLD2,1,7);rrect(c,1086,458,72,218,16);fill(c,GOLD);path(c,[(1118,500),(1130,500),(1134,526),(1114,526)]);fill(c,INK);el(c,1124,500,9,10);fill(c,INK)
def PN(c,g=0):path(c,[(800-g,400+g),(800-g,200),(800-g,20-g,1120+g,20-g,1120+g,200),(1120+g,400+g)])
def knob(c,x=1124,y=622):el(c,x,y+6,40,38);fill(c,INK,.4);el(c,x,y,38,38);fill(c,GOLD,1,7);el(c,x-10,y-12,13,9,-.6);fill(c,'fff2c0')
def pane(c,fn,shade=0,bars=0):
    c.save();PN(c);c.clip();fn();
    if shade:c.rectangle(700,0,520,420);fill(c,'0c1030',shade)
    path(c,[(800,300),(1010,20),(1080,20),(800,392)]);fill(c,'ffffff',.13);c.restore()
    if bars:brush(c,[(800,322),(1120,322)],15,INK,1,1,1);brush(c,[(800,322),(1120,322)],8,'fff4e2',1,1,1)
    PN(c);line(c,7)
def nplate(c,x,y,q=0,name='DANIEL',paper=1,s=1.):
    """brass name plate; her paper label is taped over the old name (q: falls off)"""
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-110,-34,220,68,12);fill(c,GOLD2,1,6);rrect(c,-102,-27,204,54,8);fill(c,'e8bc50');txt(c,name,0,17,46,'4a2c10')
    if paper and q<1:
        c.translate(8+q*30,q*q*620);c.rotate(-.06+q*1.5);c.rectangle(-92,-30,150,60);fill(c,'fffaf0',1,5);txt(c,'NORA',-17,17,46,'2f5fa8');[(c.save(),c.translate(a,-26),c.rotate(b),c.rectangle(-22,-8,44,16),fill(c,'cfe4ec',.9,2),c.restore()) for a,b in((-86,-.7),(54,.6))]
    c.restore()
def keyhand(c,p,x,y,r,s=1.,push=0):
    """key in the lock, seen from the front; r turns bow and fist together"""
    c.save();c.translate(x+push,y+push);c.scale(s,s);c.save();c.rotate(r);rrect(c,-13,-14,26,96,8);fill(c,GOLD2,1,6);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);el(c,0,96,52,40);fill(c,GOLD,1,7);el(c,0,96,24,17);fill(c,'5a3a18',1,5);c.restore()
    c.translate(-sin(r)*112,cos(r)*112);c.rotate(r*.35);grip(c,p,22,34,.98,1);c.restore()
def d_coral(c):door(c,'f0705a','b8443c','d8584a')
def d_blue(c):door(c,'4a86c8','2c5a94','3a70b0',('f4d8a0','c89a6a'))
def d_green(c):door(c,'62a860','3c7444','4e9050',('f0b0a0','b87070'))
def d_rose(c):door(c,'e88aa8','a8547a','d07092',('6a78b8','384070'))
def d_coraln(c):door(c,'c0506a','7c2c4c','a43e58',('3c6a88','1e3854'))
def dusk(c,a=.26):dim(c,'4a2a7a',a)
def S_hook(c,t,u,d):
    q=ss(t,VO['a1']+1.15,VO['a1']+1.5);j=4*math.exp(-max(0,t-VO['a1']-1.5)*12)*sin(t*80) if t>VO['a1']+1.5 else 0
    cam(c,1.02+.05*u,975,430,0,j);bgp(c,'d_coral');pane(c,lambda:(act(c,NO,960,228,.66,t,look=(.55,1.0),wide=.9,brow=-.9,mouth=.15,bl=0)));knob(c);nplate(c,905,500)
    keyhand(c,{**RO,'skin':RO['skin']},1124,500,pi/2*q*.9,1.0);dusk(c,.12);glow(c,1300,100,900,'ffb070',.30);vig(c,.4)
def bunback(c,p,x,y,s,t):
    c.save();c.translate(x,y+4*abs(sin(t*4.2)));c.scale(s,s);back(c,{**p,'coat':p['cloth']},0,0,1,t);el(c,4,-236,74,62);fill(c,p['hk'],1,6);[brush(c,[(-50+i*22,-250-abs(i-2)*-6),(-20+i*12,-280),(30+i*8,-240)],4,p['hs'],.9) for i in range(4)];c.restore()
def S_bang(c,t,u,d):
    h=abs(sin(u*11));cam(c,1.04,960,470,3*h);bgp(c,'d_coral')
    def f():act(c,NO,960,235,.62,t,look=(.2,.5),wide=.8,brow=-.8,mouth=1.1*tk('he1',t),bl=0)
    pane(c,f);c.save();PN(c);c.clip();[palm(c,NO,x,360+8*h*(1 if i else -1),.46,(-.1,.1)[i],(1,-1)[i],0) for i,x in enumerate((838,1084))];c.restore();knob(c);nplate(c,905,500)
    dusk(c,.12);bunback(c,RO,lerp(930,1010,ss(u,0,d)),lerp(720,830,ss(u,0,d)),lerp(.78,.98,u/d),t);vig(c,.4)
# ---------- the lake from above
R_=random.Random(12);HK=[R_.choice(['f4a03c','5aa8c8','6ab470','f0d070','b88ad0','f0f0e8','e86a50']) for _ in range(40)];HK[0]='f28ab0';HK[1]='f0705a'
TR=[(R_.uniform(640,1280),R_.uniform(0,1080)) for _ in range(150)]
def HP(i,k=1.):a=pi/2-2*pi*i/40;return 960+cos(a)*232*k,420+sin(a)*318*k,a
def lakebg(c):
    vg(c,0,0,W,H,[(0,'3f8a72'),(1,'2a6a5e')])
    for x,y in TR:
        q=((x-960)/232)**2+((y-420)/318)**2
        if q>1.5:el(c,x+6,y+8,24,22);fill(c,'14363a',.5);el(c,x,y,22,22);fill(c,'2f7a5a',1,3);el(c,x-6,y-7,9,8);fill(c,'5aa878',.8)
    el(c,960,420,262,350);fill(c,'d8b888',1,4);el(c,960,420,200,284);fill(c,'e8d4a0',1,3);el(c,960,420,178,260);fill(c,'2f8aa4',1,4);el(c,960,412,160,240);fill(c,'48a8ba')
    for i in range(12):x=860+R_.random()*180;y=230+R_.random()*380;brush(c,[(x,y),(x+24,y-5),(x+48,y)],4,'a8e4e4',.6)
def hous(c,i,on=1,big=1.,hi=0):
    x,y,a=HP(i);c.save();c.translate(x,y);c.scale(big,big);c.rectangle(-15,-6,30,24);fill(c,HK[i],1,3.5);path(c,[(-21,-5),(0,-25),(21,-5)]);fill(c,'7a3a44' if i else '6a2a5a',1,3.5);c.rectangle(-5,3,11,11);fill(c,'ffe27a' if on else '1c2440',1,2.5);c.restore()
    if on:glow(c,x,y+6,46*big,'ffd060',.55)
    if hi:el(c,x,y,40*big,40*big);line(c,6,'ffffff',hi)
def S_ring(c,t,u,d):
    n=int(40*cl((t-VO['a2']-.05)/(D['a2'][0]*.93)));cam(c,1.0+.03*u,960,430);bgp(c,'lakebg');dim(c,'1a1450',.45)
    for i in range(40):hous(c,(i+2)%40 if i<38 else(0 if i==39 else 1),i>=n)
    x,y,_=HP((n+1)%40);glow(c,x,y,80,'fff0b0',.8 if n<40 else 0)
    txt(c,'10:00 PM',960,300,54,'bfe8f0');txt(c,str(n),960,490,210,'ffffff');txt(c,'LOCKED',960,560,58,GOLD);vig(c,.45)
def arrow(c,i,q,k=GOLD):
    """golden arc from house i to house i+1, outside the ring"""
    if q<=0:return
    P=[]
    for j in range(9):
        a=pi/2-2*pi*(i+j/8*q)/40;r=1.12+.05*sin(pi*j/8);P.append((960+cos(a)*232*r,420+sin(a)*318*r))
    c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];line(c,13);c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];line(c,7,k);el(c,*P[-1],9,9);fill(c,'fff2b0',1,4)
def lakechain(c,t,n,gap=0,on=1):
    bgp(c,'lakebg');dim(c,'2a1a60',.32);[hous(c,i,1,1.) for i in range(40)]
    for i in range(1,39):arrow(c,i,cl(n-i+1))
def S_chain(c,t,u,d):
    s0=VO['a7']-(t-u);w=D['a7'][0];a,b=s0+w*.38,s0+w*.70
    if u<a:door2(c,t,u,a,'d_blue',TOM,NO)
    elif u<b:door2(c,t,u-a,b-a,'d_green',WOMAN,TOM)
    else:
        cam(c,1.0,960,430);lakechain(c,t,38*ss(u,b,d-.15));arrow(c,0,1);vig(c,.4)
WOMAN=dict(skin=('e8bc98','b07e66','7e544a'),iris='4a3a2a',hair='long',hk='2a2230',hl='6a5a78',hs='16121c',cloth=('8a6ac0','5c4490','b09ae0'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='b05060')
def door2(c,t,u,d,bg,who,hand):
    q=ss(u,.35,.62);j=3*math.exp(-max(0,u-.62)*12)*sin(u*80) if u>.62 else 0;cam(c,1.04+.04*u,975,430,0,j);bgp(c,bg);pane(c,lambda:(act(c,who,960,236,.62,t,look=(.2,.3),smile=1.1),palm(c,who,1070,350+6*sin(u*9),.42,.25*sin(u*9),1,0)));knob(c);keyhand(c,hand,1124,500,pi/2*.9*q);glow(c,600,60,900,'ffb070',.3);vig(c,.35)
def S_gap(c,t,u,d):
    cam(c,lerp(1.0,1.75,ss(u,0,.7)),960,lerp(430,640,ss(u,0,.7)));lakechain(c,t,38);arrow(c,0,1);x,y,_=HP(0);hous(c,0,1,1.25);el(c,x,y,52+6*sin(t*6),52+6*sin(t*6));line(c,7,'ffffff');vig(c,.55)
# ---------- Rose by the fence, in the morning
def garden(c):
    vg(c,0,0,W,H,[(0,'8fd8e8'),(.5,'d8f2ea'),(.52,'7cc07a'),(1,'4a9460')]);r=random.Random(5)
    for x,y,s in((760,120,60),(1130,190,48)):[(el(c,x+a*s,y+b*s,s*q,s*q*.8),fill(c,'ffffff',.9)) for a,b,q in((-1,.1,.7),(0,0,1),(1,.15,.7))]
    c.rectangle(690,300,250,280);fill(c,'e88aa8',1,7);path(c,[(664,304),(815,170),(966,304)]);fill(c,'6a2a5a',1,7);c.rectangle(740,370,70,80);fill(c,'fff4e2',1,6);c.rectangle(750,380,50,60);fill(c,'5a8aa0',1,3);c.rectangle(850,400,60,180);fill(c,'fff4e2',1,6)
    for i in range(46):x,y=r.uniform(640,1290),r.uniform(560,690);el(c,x,y,30,26);fill(c,r.choice(['3c8450','56a464']),1,3)
    for i in range(34):x,y=r.uniform(640,1290),r.uniform(540,690);[(el(c,x+cos(j*1.26)*9,y+sin(j*1.26)*9,8,8),fill(c,'f2587a' if i%3 else 'ffd0dc',1,2)) for j in range(5)];el(c,x,y,5,5);fill(c,'ffe070')
def rose(say=None,bg='garden',z=1.15,y=430,look=(0,.0),look2=None,sw=.5,brow=-.2,smile=.5,tint=None,dz=.03,x=960,wide=0,extra=None,o=0):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.3) if look2 else 0;cam(c,1.0+dz*u,960,440);bgp(c,bg,5);act(c,RO,x,y,z,t,look=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look)),brow=brow,smile=smile,wide=wide*(g if look2 else 1),mouth=.8*tk(say,t) if say else 0,bl=1)
        if extra:extra(c,t,u,d)
        if tint:dim(c,*tint)
        vig(c,.4)
    return f
def gonebg(c):
    door(c,'62a860','3c7444','4e9050',('a8b4d8','6a74a8'));c.rectangle(720,-20,480,860);fill(c,'2a2038',1,8);vg(c,728,0,464,836,[(0,'1a1428'),(1,'4a3448')]);c.rectangle(1040,150,90,130);fill(c,'5a4458',1,5)
    path(c,[(720,-20),(690,-20),(560,-20),(560,1000),(720,840)]);fill(c,'4e9050',1,8);path(c,[(640,1100),(700,840),(1220,840),(1290,1100)]);fill(c,'c8b8b0',1,7);c.rectangle(690,836,540,26);fill(c,'e8dcd0',1,6)
def slipper(c,x,y,r,k='e86a50'):
    c.save();c.translate(x,y);c.rotate(r);c.scale(1.25,1.1);el(c,4,8,40,72);fill(c,INK,.35);el(c,0,0,36,68);fill(c,'f0d8b8',1,6);path(c,[(-37,4),(-40,-80,40,-80,37,4),(12,18,-12,18,-37,4)]);fill(c,k,1,6);el(c,0,-34,13,12);fill(c,'fff4e2',1,4);c.restore()
def wetfeet(c,P,s=1.,k='3a5a78'):
    for i,(x,y,z,r) in enumerate(P):
        c.save();c.translate(x,y);c.rotate(r);c.scale(z*s,z*s*.8);el(c,0,8,13,26);fill(c,k,.75);[(el(c,-13+j*7,-24-(3-abs(j-1.5))*2,4.2,5),fill(c,k,.75)) for j in range(5)];c.restore()
def S_gone(c,t,u,d):
    cam(c,1.02+.05*u,960,520);bgp(c,'gonebg');slipper(c,900,690,-.12);slipper(c,1010,712,.22);dim(c,'2a3a80',.12);path(c,[(730,0),(1190,0),(1190,836),(730,836)]);fill(c,'000000',.12);wetfeet(c,[(930,560,1.5,.05),(1010,500,1.35,.05),(945,440,1.2,0),(1010,390,1.05,0)],1,'8ab0c8');vig(c,.55)
# ---------- night, from the inside
def hallin(c):
    vg(c,0,0,W,H,[(0,'3a3a6a'),(1,'1a1a3a')])
    for x in range(0,W,80):c.rectangle(x,0,34,H);fill(c,'ffffff',.035)
    c.rectangle(676,-20,568,1140);fill(c,'6a6a9a',1,9);c.rectangle(720,-20,480,1140);fill(c,'8a3a58',1,8);c.rectangle(1168,-20,32,1140);fill(c,'5a2440')
    for y,h in((440,250),(730,340)):c.rectangle(880,y,270,h);fill(c,'742e4c',1,6);c.rectangle(902,y+22,226,h-44);fill(c,'8a3a58',1,4)
    PN(c,24);fill(c,'7a7aa8',1,7);PN(c);fill(c,'8ab8d8',1,6)
    rrect(c,752,452,92,230,20);fill(c,'5a4420',1,7);rrect(c,758,458,72,218,16);fill(c,'b08a3c')
def lever(c,q=0,x=798,y=520):c.save();c.translate(x,y);c.rotate(.42*q);rrect(c,-18,-17,190,36,17);fill(c,'e8bc50',1,7);el(c,0,0,27,27);fill(c,'b08a3c',1,6);c.restore()
def rainy(c,t):
    r=random.Random(3)
    for i in range(26):x=800+r.random()*320;y=(r.random()*420+t*(30+60*r.random()))%430;brush(c,[(x,y-24),(x+2*sin(i),y)],4,'e4f4ff',.5,.2,1);el(c,x,y,3.6,5);fill(c,'e4f4ff',.75)
def KN(t,k,n=3,gap=.36,lead=1.45):
    """three knocks before the line k: returns shake 0-1 and the list of times"""
    T=[VO[k]-lead+i*gap for i in range(n)];return max([math.exp(-(t-a)*16) if t>=a else 0 for a in T]),T
def manpane(c,t,h=0,x=960,z=1.):
    vg(c,780,0,360,420,[(0,'5a88b8'),(1,'a8d0e0')]);c.save();c.translate(x+2*sin(t*1.3),250);c.scale(z,z);smooth(c,[(-190,240),(-170,120),(-70,84),(-62,30),(-84,-30),(-78,-110),(0,-150),(78,-110),(84,-30),(62,30),(70,84),(170,120),(190,240)]);fill(c,'1c2a44',.93);[brush(c,[(-70+i*23,-118+abs(i-3)*8),(-78+i*25,-60),(-70+i*23,-26+(i%2)*14)],12,'101a30',.95,.6,.1) for i in range(7)];c.restore()
def S_knock(c,t,u,d):
    h,_=KN(t,'kn1');cam(c,1.03+.035*u,960,430,0,7*h*sin(t*70));bgp(c,'hallin');pane(c,lambda:(manpane(c,t),palm(c,{**NO,'skin':WET},1066,392-10*h,.62,.10,1,0),rainy(c,t)),0);lever(c)
    path(c,[(800,424),(1120,424),(1240,1100),(680,1100)]);fill(c,'a8d8f0',.10);glow(c,960,240,640,'8ad0ff',.32);txt_clock(c,'12:00 AM',ss(u,.05,.3),-122);vig(c,.6)
def txt_clock(c,s,a=1,y=0):
    c.save();c.identity_matrix();rrect(c,540-190,150+y,380,104,30);fill(c,'0c1030',.85*a);rrect(c,540-190,150+y,380,104,30);line(c,5,GOLD,a);txt(c,s,540,224+y,62,'ffe9a8',a=a);c.restore()
def nora(z=1.15,y=440,bg='hallin',look=(0,0),look2=None,sw=.5,wide=0,brow=0,smile=0,say=None,mouth=0,tint=None,extra=None,turn=0,dz=.03,clock_=None,bl_=6,x=960):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.25) if look2 else 0;cam(c,1.0+dz*u,960,440);bgp(c,bg,bl_)
        if extra:extra(c,t,u,d)
        act(c,NO,x,y,z,t,look=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look)),wide=wide*(g if look2 else 1),brow=brow*(g if look2 else 1),smile=smile*(1-g),turn=turn,mouth=.85*tk(say,t) if say else mouth*(g if look2 else 1),bl=0 if wide>.6 else 1)
        if tint:dim(c,*tint)
        if clock_:txt_clock(c,clock_)
        vig(c,.5)
    return f
def livin(c):
    vg(c,0,0,W,H,[(0,'f0a868'),(1,'a8585a')])
    for x in range(0,W,84):c.rectangle(x,0,34,H);fill(c,'ffe0a0',.12)
    c.rectangle(690,90,190,240);fill(c,'fff0d8',1,8);c.rectangle(706,106,158,208);fill(c,'22305a',1,4);el(c,820,160,22,22);fill(c,'fff4c8');rrect(c,1080,300,150,30,10);fill(c,'8a4a3a',1,6);path(c,[(1110,160),(1200,160),(1230,250),(1080,250)]);fill(c,'ffe8b0',1,6);c.rectangle(1148,250,14,50);fill(c,'5a3428',1,3);glow(c,1155,230,420,'ffe8a0',.6)
def S_handle(c,t,u,d):
    k=VO['a5']+D['a5'][0]*.55;q=ss(u,.0,.45);p=ss(t,k,k+.15);j=5*p*sin(t*38)
    cam(c,1.42+.05*u,890,560,j*.4,0);bgp(c,'hallin');pane(c,lambda:(manpane(c,t),rainy(c,t)));lever(c,p);grip(c,NO,lerp(1120,900,q)+j,lerp(900,585,q)+44*p,.95,1);glow(c,900,300,520,'8ad0ff',.3);vig(c,.6)
# ---------- tea with Rose
def kitch_(c):
    vg(c,0,0,W,H,[(0,'f8e4b0'),(1,'d8a878')]);c.rectangle(0,620,W,480);fill(c,'5aa8a0',1,7)
    c.rectangle(820,60,290,330);fill(c,'fffaf0',1,8);vg(c,838,78,254,294,[(0,'9ae0ec'),(.62,'e8f6e8'),(.64,'48a8ba'),(1,'48a8ba')]);c.rectangle(958,78,14,294);fill(c,'fffaf0',1,3)
    for q,a in((-1,800),(1,1130)):path(c,[(a-q*20,40),(a+q*70,40),(a+q*50,400),(a+q*4,400)]);fill(c,'f28ab0',1,6)
    c.rectangle(680,470,570,18);fill(c,'a86a48',1,5);[(rrect(c,700+i*66,416,44,54,8),fill(c,k,1,5)) for i,k in enumerate(('e86a50','5aa8c8'))]
def cup(c,x,y,s,k='5aa8c8'):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.arc(74,4,30,-pi/2,pi/2);line(c,20);c.new_path();c.arc(74,4,30,-pi/2,pi/2);line(c,10,k);path(c,[(-74,-54),(74,-54),(64,30,40,60,0,60),(-40,60,-64,30,-74,-54)]);fill(c,k,1,7);el(c,0,-54,74,16);fill(c,'8a4a28',1,6);c.restore()
def tea(c,t,u,d):
    cup(c,960,690,1.05,'fff4e2');rs=RO['skin']
    for q in(-1,1):
        path(c,[(960+q*108,642),(960+q*112,756),(960+q*230,1000),(960+q*420,1000),(960+q*270,780)]);fill(c,RO['cloth'][0 if q<0 else 1],1,7)
        for i in range(4):rrect(c,960+q*62-30,650+i*24,62,26,13);fill(c,rs[0 if q<0 else 1],1,5)
    for i in range(3):P=[(930+i*30+10*sin(t*2+i+j*.9),610-j*26) for j in range(3)];brush(c,P,9,'ffffff',.35,.1,.1)
# ---------- night street
def street(c):
    vg(c,0,0,W,H,[(0,'1c1c54'),(.42,'5a4a94'),(.46,'2c3a6a'),(1,'1a2348')]);el(c,1130,120,46,46);fill(c,'fff6d8');glow(c,1130,120,300,'fff0c0',.5);r=random.Random(2);[(el(c,r.uniform(640,1280),r.uniform(0,300),2.4,2.4),fill(c,'ffffff',.8)) for _ in range(40)]
    for x,y,w,k in((640,400,150,'5a7ab0'),(1120,400,170,'8a6a9a'),(810,420,96,'4a6a8a'),(1010,420,92,'9a6a6a')):
        c.rectangle(x,y-w*.72,w,w*.86);fill(c,k,1,6);path(c,[(x-14,y-w*.72),(x+w/2,y-w*1.25),(x+w+14,y-w*.72)]);fill(c,'2a1c3c',1,6);c.rectangle(x+w*.36,y-w*.42,w*.28,w*.56);fill(c,'1c1a34',1,5)
        if 1:c.rectangle(x+w*.42,y-w*.36,w*.16,w*.14);fill(c,'ffd070',1,3)
    path(c,[(880,454),(1040,454),(1330,1100),(590,1100)]);fill(c,'8a86b4',1,7)
def S_alone(c,t,u,d):
    cam(c,1.02+.07*u,960,480);bgp(c,'street');path(c,[(930,640),(990,640),(1070,1090),(760,1090)]);fill(c,'0a0a24',.62);fig(c,960,650,300,'9a5070','2c2844',skin='3a2e4e',hr='e0dce8',lh=None);el(c,960,350,15,13);fill(c,'e0dce8',1,3);[(el(c,960+q*7,373,3,3.4),fill(c,'fff6d8')) for q in(-1,1)]
    c.save();c.translate(1002,540);c.rectangle(-13,-4,26,34);fill(c,'ffd860',1,4);el(c,0,-8,10,6);fill(c,'5a4420',1,3);c.restore();glow(c,1002,556,260,'ffc850',.7);dim(c,'0a0a30',.10);vig(c,.7)
def S_lockher(c,t,u,d):
    k=VO['a10']+D['a10'][0]*.62;q=ss(t,k,k+.28);j=4*math.exp(-max(0,t-k-.28)*12)*sin(t*80) if t>k+.28 else 0
    cam(c,1.03+.05*u,985,440,0,j);bgp(c,'d_rose');pane(c,lambda:(vg(c,780,0,360,420,[(0,'ffe0a0'),(1,'f0a860')]),el(c,900,300,60,16)));knob(c);dim(c,'141450',.28);glow(c,960,230,420,'ffd070',.45);keyhand(c,NO,1124,500,pi/2*.9*q,1.0);txt_clock(c,'9:58 PM',1,-122);vig(c,.5)
def rwin(say=None,z0=1.0,look=(0,.15),look2=None,sw=.4,brow=-.7,smile=.35,hand=1,ear=0,wide=0,dz=.03):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.3) if look2 else 0;cam(c,z0+dz*u,960,lerp(440,300,(z0-1)*1.4));bgp(c,'d_rose')
        def fn():
            vg(c,780,0,360,420,[(0,'ffe8b0'),(1,'f0a860')]);act(c,RO,960,268,.60,t,look=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look)),brow=brow,smile=smile,wide=wide*g,mouth=.85*tk(say,t) if say else 0)
            if hand:palm(c,RO,836,395,.50,-.08,1,0)
            if ear:q=ss(u,.75,1.15);c.save();c.translate(26*(1-q),230*(1-q));path(c,[(1040,640),(1100,640),(1090,300),(1064,290)]);fill(c,RO['cloth'][0],1,5);palm(c,RO,1074,330,.40,-.42,1,0,1);c.restore()
        pane(c,fn,0,0);knob(c);dim(c,'141450',.14);glow(c,960,230,460,'ffd070',.35);vig(c,.5)
    return f
# ---------- her own house: the door stands open
def myhouse(c):
    vg(c,0,0,W,H,[(0,'14144a'),(.6,'3a3a80'),(.62,'1c2a50'),(1,'10183a')]);r=random.Random(7);[(el(c,r.uniform(620,1300),r.uniform(0,260),2.6,2.6),fill(c,'ffffff',.8)) for _ in range(36)]
    c.rectangle(700,230,520,440);fill(c,'5a9aa8',1,9);[(c.rectangle(700,y,520,4),fill(c,INK,.25)) for y in range(262,670,34)];path(c,[(654,240),(960,30),(1266,240)]);fill(c,'7a3a5a',1,9);c.rectangle(1100,60,56,90);fill(c,'8a5a5a',1,6)
    for x in(740,1072):c.rectangle(x,340,108,130);fill(c,'fff4e2',1,7);c.rectangle(x+10,350,88,110);fill(c,'ffd070',1,3);c.rectangle(x+49,350,10,110);fill(c,'fff4e2',1,3)
    c.rectangle(876,330,170,340);fill(c,'fff4e2',1,8);c.rectangle(846,664,230,26);fill(c,'b8a8b8',1,6);path(c,[(850,690),(1072,690),(1230,1100),(690,1100)]);fill(c,'8a86b4',1,7)
def myhouse2(c,q,sil=0,t=0):
    """q 1 = open, 0 = closed"""
    ps(c,B('myhouse'))
    if q>.02:vg(c,888,342,146,322,[(0,'fff0b8'),(1,'ffc058')]);c.rectangle(888,342,146,322);line(c,5);path(c,[(888,690),(1034,690),(1034+150*q,1080),(888-150*q,1080)]);fill(c,'ffd880',.42*q)
    w=146*(1-q);x=888
    if q>.02:e=38*sin(pi*q*.5);path(c,[(x,342),(x+w-(70 if q>.98 else 70*q),342-e*0),(x+w-70*q,342+e),(x+w-70*q,664+e),(x,664)]) if q<.5 else path(c,[(x,342),(x-86,362),(x-86,700),(x,664)])
    else:c.rectangle(888,342,146,322)
    fill(c,'f0705a',1,7)
    if q<.02:c.rectangle(918,372,86,92);fill(c,'fff4e2',1,5);c.rectangle(926,380,70,76);fill(c,'ffd070',1,3);el(c,1016,520,8,8);fill(c,GOLD,1,4)
    glow(c,960,500,520,'ffc860',.25+.35*q)
FEET=[(960+(26+i*9)*(1 if i%2 else -1),1000-i*52,1.75-i*.17,0) for i in range(7)]
def S_open(c,t,u,d):
    cam(c,1.0+.22*ss(u,.2,d),960,lerp(480,540,ss(u,.2,d)));myhouse2(c,1,t=t);wetfeet(c,FEET,1,'2a3a68');vig(c,.6)
def curtain(c,q):
    for s,a in((-1,800),(1,1120)):
        w=lerp(24,164,q);path(c,[(a,0),(a-s*w,0),(a-s*(w-10),200),(a-s*w,420),(a,420)]);fill(c,'b8485a' if s<0 else '8a3048',1,6);[brush(c,[(a-s*w*i/4,0),(a-s*(w*i/4-4),200),(a-s*w*i/4,420)],4,INK,.5) for i in(1,2,3)]
def S_close(c,t,u,d):
    s0=t-u;a=VO['a13']-s0;k=a+D['a13'][0]*.50
    if u<a+.62:
        q=1-ss(u,a+.05,a+.4);cam(c,1.25+.05*u,960,540,0,6*math.exp(-max(0,u-a-.4)*10)*sin(u*70) if u>a+.4 else 0);myhouse2(c,q);wetfeet(c,FEET,1,'2a3a68');vig(c,.6)
    else:
        v=u-a-.62;r=ss(u,k,k+.2);j=5*math.exp(-max(0,u-k-.2)*12)*sin(u*80) if u>k+.2 else 0;cam(c,1.05+.05*v,960,420,0,j);bgp(c,'d_coraln')
        def fn():
            vg(c,780,0,360,420,[(0,'ffe8b0'),(1,'f0a050')]);c.save();c.translate(960,250);c.scale(1,1);smooth(c,[(-190,240),(-170,120),(-70,84),(-62,30),(-84,-30),(-78,-110),(0,-150),(78,-110),(84,-30),(62,30),(70,84),(170,120),(190,240)]);fill(c,'1c2038');[brush(c,[(-70+i*23,-118+abs(i-3)*8),(-78+i*25,-60),(-70+i*23,-26+(i%2)*14)],12,'10142a',.95,.6,.1) for i in range(7)];c.restore();curtain(c,ss(u,k+.45,d-.1))
        pane(c,fn);knob(c);c.save();c.translate(1124,500);c.rotate(pi/2*r);rrect(c,-9,-26,18,52,7);fill(c,INK);c.restore();nplate(c,905,500,ss(u,k+.05,k+.75));glow(c,960,230,420,'ffd070',.35);vig(c,.55)
def S_end(c,t,u,d):
    h,_=KN(t,'he3');cam(c,1.03+.02*u,960,430,0,7*h*sin(t*70));bgp(c,'hallin')
    def fn():vg(c,780,0,360,420,[(0,'5a88b8'),(1,'a8d0e0')]);act(c,NO,955,238,.66,t,look=(0,.1),wide=.8,brow=-1.,mouth=.9*tk('he3',t),bl=0);c.rectangle(780,0,360,420);fill(c,'1c2a5a',.34);palm(c,NO,1070,392-10*h,.60,.10,1,0);rainy(c,t)
    pane(c,fn);lever(c);path(c,[(800,424),(1120,424),(1240,1100),(680,1100)]);fill(c,'a8d8f0',.10);glow(c,960,240,640,'8ad0ff',.30)
    q=ss(t,EN['he3']+.1,EN['he3']+.8);grip(c,TOM,lerp(640,836,q),lerp(980,596,q),.92,-1) if q>0 else None
    a=ss(t,EN['he3']+.15,EN['he3']+.4);vig(c,.6)
    c.save();c.identity_matrix();txt_clock(c,'12:00 AM',1,-122)
    if a>0:vg(c,0,1240,OW,720,[(0,'0a0a24',0),(.16,'0a0a24',.93*a),(1,'0a0a24',a)]);txt(c,'WOULD YOU',540,1450,96,'ffffff',a=a);txt(c,'OPEN?',540,1590,150,GOLD,a=a)
    c.restore()
def S_black(c,t,u,d):dim(c,'000000',1)
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B'):M.__dict__[k]=v
M.COL.update({'he':(1,.86,.45),'ro':(1,.72,.82),'kn':(.62,.88,1)})
SH=[(S_hook,[(.05,'a1')],.08),(S_bang,[(.05,'he1')],.3),(S_ring,[(.05,'a2')],.3),
(rose(look=(.1,.1),smile=.9),[(.05,'a3')],.1),(rose('ro1',look=(0,.1),look2=(-.5,.1),sw=1.2,brow=-.4,smile=.2),[(.05,'ro1')],.12),(S_gone,[(.05,'ro2')],.3),
(nora(bg='livin',look=(-.2,.1),smile=1.6,look2=(.9,.0),sw=1.0,wide=.6,brow=-.5,clock_='11:59 PM'),[(.05,'a4')],.1),(S_knock,[(1.65,'kn1')],.3),(S_handle,[(.1,'a5')],.2),(nora(bg='hallin',z=1.3,look=(0,1.0),look2=(0,.05),sw=.9,wide=1.,brow=-.8,mouth=.12,tint=('1a2a6a',.22)),[(.05,'a6')],.3),
(S_chain,[(.05,'a7')],.1),(S_gap,[(.1,'a8')],.3),(nora(bg='kitch_',look=(.2,.1),say='he2',brow=-.2),[(.05,'he2')],.12),(rose('ro3','kitch_',z=1.05,y=390,look=(0,.0),smile=1.1,brow=.1,extra=tea),[(.08,'ro3')],.3),
(S_alone,[(.05,'a9')],.2),(S_lockher,[(.05,'a10')],.25),(rwin(brow=-.9,smile=.4),[(.05,'a11')],.15),(rwin('ro4',1.22,ear=1,hand=0,brow=-.8,smile=.5),[(.05,'ro4')],.2),(rwin('ro5',1.42,look=(0,.1),look2=(-.9,-.1),sw=.55,wide=.9,brow=-1.,smile=0,hand=0),[(.05,'ro5')],.3),
(S_open,[(.1,'a12')],.15),(S_close,[(.1,'a13')],.75),(S_end,[(1.65,'he3')],1.75),(S_black,[],.35)]
M.build(SH)
if __name__=='__main__':M.main()
