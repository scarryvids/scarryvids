"""Álló Short: Egyedül volt a liftben (2026-12-29 20:00). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
from tuk import *
import tuk,cast,film as M
UGY=dict(skin=('dcae8c','a4785e','785046'),iris='4a5a5a',hair='short',hk='6c6a70',hl='b4b2b8',hs='424048',cloth=('3c6a58','26463c','5c8c78'),age=.6,jaw=1.02,cw=1.0,neck=1.1,stub='8a8488',tired=1)
NO=dict(skin=('e8c0a4','ac8070','7e5650'),iris='3a4a3a',hair='long',hk='2a1a1e',hl='6a4044',hs='160e14',cloth=('e8dcc8','b0a290','fff4e0'),coat=('d89a2c','9a661c'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.76,lip='b04c4c')
# ---------- props
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcfgd','F':'afge',' ':''}
def led(c,s,x,y,h,k='ff3a24',a=1):
    """seven-segment digits, x = left, y = top"""
    w=h*.5;g=h*.05;T=h*.105
    for ch in s:
        P=dict(a=(0,0,1,0),b=(1,0,1,.5),c=(1,.5,1,1),d=(0,1,1,1),e=(0,.5,0,1),f=(0,0,0,.5),g=(0,.5,1,.5))
        for n,(x0,y0,x1,y1) in P.items():
            on=n in SEG[ch];dx,dy=(g,0) if y0==y1 else (0,g);c.new_path();c.move_to(x+x0*w+dx,y+y0*h+dy);c.line_to(x+x1*w-dx,y+y1*h-dy);c.set_line_cap(C.LINE_CAP_ROUND)
            if on:c.set_line_width(T*2.2);col(c,k,.22*a);c.stroke_preserve();c.set_line_width(T);col(c,k,a);c.stroke_preserve();c.set_line_width(T*.35);col(c,'ffd0b0',.8*a);c.stroke()
            else:c.set_line_width(T);col(c,'3a1412',.8);c.stroke()
        x+=w*1.42
def man_(c,x,y,s,on=1):
    k='ffb03a' if on>0 else '3a2418'
    if on>0:glow(c,x,y,60*s,'ff9a2a',.5*on)
    el(c,x,y-26*s,11*s,11*s);fill(c,k);rrect(c,x-16*s,y-11*s,32*s,40*s,11*s);fill(c,k)
def panel(c,y,val,n,t=0,s=1.,shake=0):
    """the weight display: number and little people"""
    c.save();c.translate(960+shake,y);c.scale(s,s);rrect(c,-275,0,550,250,22);fill(c,'2c3634',1,9);rrect(c,-252,20,504,210,12);fill(c,'120606',1,5);txt(c,'TERHELÉS',-236,48,22,'c8d4cc',0)
    glow(c,-20,130,300,'ff3a24',.28);v=str(val);led(c,v,-20-len(v)*50,62,118);txt(c,'kg',150,180,62,'ff5a3a',0);[man_(c,-90+i*60,214,.62,1 if i<n else 0) for i in range(4)] if 0 else None
    c.restore()
    for i in range(4):man_(c,960+(-105+i*70)*s+shake,y+305*s,1.25*s,1 if i<n else 0)
def lift_(c):
    """inside of the lift, seen from the door"""
    vg(c,0,0,W,H,[(0,'5e7672'),(1,'33484a')]);path(c,[(0,-200),(660,90),(660,860),(0,1300)]);fill(c,'48605e',1,7);path(c,[(W,-200),(1260,90),(1260,860),(W,1300)]);fill(c,'2e4244',1,7)
    for q in(.33,.66):brush(c,[(660*q,-200+290*q),(660*q,1300-440*q)],4,INK,.5,1,1);brush(c,[(W-660*q,-200+290*q),(W-660*q,1300-440*q)],4,INK,.5,1,1)
    c.rectangle(660,90,600,770);fill(c,'6e8884',1,7);path(c,[(0,-200),(W,-200),(1260,90),(660,90)]);fill(c,'8ea6a0',1,7);path(c,[(760,20),(1160,20),(1110,66),(810,66)]);fill(c,'f4ffe8',1,5);path(c,[(0,1300),(660,860),(1260,860),(W,1300)]);fill(c,'2c2a34',1,7)
    for i in range(7):brush(c,[(660+i*100,860),(960+(660+i*100-960)*2.6,1300)],3,'4a4654',.7,1,1)
    c.rectangle(700,130,520,440);fill(c,'c8b070',1,7);c.rectangle(716,146,488,408);vg(c,716,146,488,408,[(0,'4c6a70'),(1,'2c444c')]);path(c,[(760,146),(900,146),(740,554),(716,554),(716,280)]);fill(c,'b8d8dc',.16);path(c,[(1000,146),(1040,146),(880,554),(840,554)]);fill(c,'b8d8dc',.12)
    c.rectangle(690,640,540,22);fill(c,'c8ccc4',1,5);c.rectangle(690,652,540,10);fill(c,'7a8484')
    glow(c,960,60,760,'e8ffe0',.42)
FOG=[(800,300,.0,1.),(1112,232,1.1,.85),(1108,430,2.2,1.1)]
def mist(c,x,y,s,a,t=0,o=0,seed=0):
    """a breath on glass"""
    b=.5+.5*sin(t*2.6+o);r=(70+20*b)*s;rr=random.Random(seed+5);c.save()
    for i in range(7):an=i*.9+seed;q=r*(.30+.14*rr.random());glow(c,x+cos(an)*q,y+sin(an)*q*.8,r*rr.uniform(.8,1.15),'eef8f6',.30*a,rr.uniform(.75,.95))
    glow(c,x,y,r*.95,'ffffff',(.30+.35*b)*a,.85)
    for i in range(3):X=x+(-.5+.42*i+rr.uniform(-.1,.1))*r;l=r*rr.uniform(.35,1.1);brush(c,[(X,y+r*.35),(X+2,y+r*.4+l*.5),(X,y+r*.4+l)],4*s,'dcf0f0',.42*a,.2,1);el(c,X,y+r*.4+l,3.4*s,4.6*s);fill(c,'eefafa',.6*a)
    c.restore()
def mists(c,t,n=3,a=1,s=1):
    for i,(x,y,o,k) in enumerate(FOG):
        if i<n:mist(c,x,y,k*s,a if not isinstance(a,(list,tuple)) else a[i],t,o,i)
def tv(c,t,fn,x=686,y=62,w=548,h=330,clk='02:04'):
    """monitor with the camera picture"""
    rrect(c,x-26,y-26,w+52,h+52,20);fill(c,'232c2c',1,9);c.save();c.rectangle(x,y,w,h);c.clip();fn(c);c.rectangle(x,y,w,h);fill(c,'0a4a4a',.30)
    for i in range(0,h,8):c.rectangle(x,y+i,w,3);fill(c,'021010',.26)
    Y=y+(t*90)%h;c.rectangle(x,Y,w,26);fill(c,'d0fff0',.08);txt(c,'LIFT',x+18,y+36,28,'eafff4',0);txt(c,clk,x+w-92,y+36,28,'eafff4',0)
    if int(t*2)%2:el(c,x+96,y+27,8,8);fill(c,'ff3030')
    path(c,[(x,y),(x+w*.35,y),(x,y+h*.6)]);fill(c,'ffffff',.06);c.restore()
def camlift(c,t,who=1,fogs=0,k=.74,dy=0,**kw):
    c.save();c.translate(960,232+dy);c.scale(k,k);c.translate(-960,-330);ps(c,B('lift_'))
    if fogs:mists(c,t,3,fogs)
    if who:act(c,NO,960,390,.66,t,**kw)
    c.restore()
def desk_(c):
    vg(c,0,0,W,H,[(0,'1a2c2a'),(.6,'14201f'),(1,'0a1212')])
    for x in range(560,1400,140):c.rectangle(x,0,6,H);fill(c,'0a1414',.6)
    c.rectangle(0,850,W,240);fill(c,'2a3632',1,7);c.rectangle(0,850,W,16);fill(c,'5a6e64')
def headset(c,x,y,s,turn=0,tilt=0):
    c.save();c.translate(x+turn*10*s,y);c.scale(s,s);path(c,[(-140,10),(-168,-250,168,-250,140,10)],close=False);line(c,24,INK);path(c,[(-140,10),(-168,-250,168,-250,140,10)],close=False);line(c,14,'2e3a3c')
    for q in(-1,1):rrect(c,q*140-24,-34,48,92,20);fill(c,'39484a' if q<0 else '222e32',1,6)
    path(c,[(-140,54),(-138,130,-110,158,-64,160)],close=False);line(c,13,INK);path(c,[(-140,54),(-138,130,-110,158,-64,160)],close=False);line(c,6,'5a6a6c');el(c,-58,160,17,12);fill(c,'1a2224',1,5);c.restore()
def doors(c,x,y,w,h,op=0,num='F',inside=None,frame=1):
    """lift doors seen from the corridor"""
    if frame:c.rectangle(x-34,y-30,w+68,h+30);fill(c,'8a968e',1,8)
    c.save();c.rectangle(x,y,w,h);c.clip();c.rectangle(x,y,w,h);fill(c,'060a0c')
    if inside and op>.01:inside(c)
    for q in(-1,1):
        X=x+(w/2)*(q>0)+q*op*w*.46;c.rectangle(X,y,w/2,h);g=C.LinearGradient(X,0,X+w/2,0);[g.add_color_stop_rgb(o,*hx(k)) for o,k in((0,'7c8a8a'),(.3,'b4c2be'),(.55,'8e9c9a'),(1,'5e6c70'))];c.set_source(g);c.fill_preserve();line(c,6)
    c.restore();c.rectangle(x,y,w,h);line(c,7)
def lobbybg(c):
    vg(c,0,0,W,H,[(0,'4a3e36'),(.75,'382e2a'),(1,'241c1a')])
    for x in range(20,W,92):c.rectangle(x,300,82,520);fill(c,'54463c',.8,2.5)
    c.rectangle(0,820,W,20);fill(c,'7a6654',1,5);vg(c,0,840,W,240,[(0,'5c5048'),(1,'2a2220')]);glow(c,960,120,700,'ffdc9a',.35)
def boothbg(c):
    """his room: green wall, window onto the lobby with the lift doors"""
    vg(c,0,0,W,H,[(0,'2c4640'),(1,'14221f')]);c.rectangle(646,40,628,470);fill(c,'50685e',1,8);c.save();c.rectangle(664,58,592,434);c.clip();ps(c,layer(lobbybg),0,-250);c.restore();c.rectangle(664,58,592,434);line(c,6)
    c.rectangle(0,560,W,20);fill(c,'50685e',1,5)
def booth(c,t,num='4',op=0,ins=None,lit=0):
    bgp(c,'boothbg');c.save();c.rectangle(664,58,592,434);c.clip();doors(c,1020,170,200,340,op,inside=ins);c.rectangle(1076,72,88,66);fill(c,'140606',1,5);led(c,num,1104,84,42)
    if lit:glow(c,1120,330,320,'e8ffe0',.55*lit)
    path(c,[(664,58),(790,58),(664,330)]);fill(c,'ffffff',.06);c.restore();rrect(c,676,72,300,96,10);fill(c,'e8e2c8',1,6);txt(c,'FÖLDSZINT',826,114,40,'8a2420');txt(c,'ÜGYELET',826,154,36,'1c2c2a')
def hero(c,t,x=940,y=470,s=1.,say=None,tint=1,**k):
    m=tk(say,t) if say else k.pop('mouth',0);k.pop('mouth',None);act(c,UGY,x,y,s,t,mouth=m,rim='ff6a4a' if tint else None,**k);headset(c,x,y+1.6*sin(t*1.7),s,k.get('turn',0))
def console(c,y=800):c.rectangle(0,y,W,300);fill(c,'22302c',1,7);c.rectangle(0,y,W,14);fill(c,'5a7266')
# ---------- shots
def S_hook(c,t,u,d):
    j=2.5*sin(u*50)*math.exp(-u*5);cam(c,1.02+.035*u,960,430);bgp(c,'desk_');tv(c,t,lambda c:camlift(c,t,look=(.5*sin(u*2.2),-.1),brow=-.8,wide=.3));panel(c,432,300,4,t,.86,j);vig(c,.35)
def S_booth(c,t,u,d):
    k=ss(u,.5,.9);cam(c,1.0+.03*u,960,480);booth(c,t);hero(c,t,900,500,.86,look=(lerp(-.6,.1,k),lerp(.4,.3,k)),turn=lerp(-.35,0,k),brow=-.1);console(c)
    b=int(t*5)%2;el(c,1130,838,26,16);fill(c,'ff4030' if b else '5a1a14',1,5);glow(c,1130,830,200,'ff4030',.5*b);vig(c,.45)
def S_woman(say,look=(0,-.05),z=1.0,fogs=0,tilt=0,**k):
    def f(c,t,u,d):
        cam(c,z*(1.03+.03*u),960,440);bgp(c,'lift_',2)
        if fogs:mists(c,t,3,fogs)
        act(c,NO,960,430,1.0,t,look=look,mouth=tk(say,t),tilt=tilt,**k);fl=.0 if int(t*11)%23 else .25;dim(c,'021a18',.06+fl);vig(c,.4)
    f.__qualname__='S_'+say;return f
def S_led1(c,t,u,d):cam(c,1.04+.08*u,960,460);bgp(c,'desk_');panel(c,330,300,4,t,1.0);vig(c,.6)
def S_ha(c,t,u,d):cam(c,1.03+.03*u,960,470);bgp(c,'boothbg',5);hero(c,t,960,440,1.12,'ha',look=(0,.25),brow=.1);vig(c,.45)
def S_hb(c,t,u,d):
    q=ss(u,.25,.5);cam(c,1.12+.03*u,960,450);bgp(c,'boothbg',5);hero(c,t,960,440,1.12,'hb',look=(lerp(0,-.95,q),.25),turn=-.25*q,brow=-.5,wide=.2);v=u*38
    path(c,[(826,300+v),(812,330+v,816,344+v,828,344+v),(840,344+v,842,328+v,826,300+v)]);fill(c,'d4f0ff',.95,3);vig(c,.5)
def S_alone(c,t,u,d):
    k=VO['a4']+D['a4'][0]*.56;cam(c,1.02+.02*u,960,430);bgp(c,'desk_');tv(c,t,lambda c:camlift(c,t,look=(-.6*sin(u*1.7),-.1),brow=-.6,k=.74+.03*u));w=(t-k)*7;tap=max(0,sin(w)) if 0<w<3*pi+.1 else 0;panel(c,432,300,4,t,.86,5*tap*sin(t*90))
    if t>k-.3:q=ss(t,k-.3,k);hand_(c,lerp(1350,1168,q),lerp(760,600,q)+(1-tap)*16)
    vig(c,.35)
def hand_(c,x,y):
    """knuckles knocking on the display"""
    c.save();c.translate(x,y);c.rotate(-.7);sk,sd,sd2=UGY['skin'];path(c,[(-40,40),(44,40),(80,600),(-70,600)]);fill(c,UGY['cloth'][0],1,6);path(c,[(14,40),(44,40),(80,600),(24,600)]);fill(c,UGY['cloth'][1])
    rrect(c,-54,-40,108,92,30);fill(c,sk,1,6)
    for i in range(4):rrect(c,-56+i*28,-66+abs(i-1.3)*5,28,56,13);fill(c,sk if i<3 else sd,1,5)
    c.restore()
def S_hot(c,t,u,d):
    k=VO['wc'];q=ss(t,k+D['wc'][0]*.42,k+D['wc'][0]*.55);cam(c,1.05+.045*u,960,430);bgp(c,'lift_',2);mists(c,t,3,.10+.20*q);act(c,NO,960,430,1.03,t,look=(lerp(0,.9,q),-.1),turn=.2*q,brow=-.9,wide=.6*q,mouth=tk('wc',t),sway=1,lid=.1*(1-q),tilt=.03*q)
    # her hair moves although there is no wind
    for i in range(4):
        w=sin(t*2.6+i*.4)*.5+.5;X=1072+i*10;brush(c,[(X-20,560+i*22),(X+34+46*w,570+i*18-20*w),(X+58+88*w,606+i*22-46*w)],6,NO['hk'],.9,.6,.05)
    palm(c,{**NO,'cloth':('d89a2c','9a661c','f0be5c')},778,930-150*q,.86,.92,-1,backside=1);dim(c,'2a0c04',.10);vig(c,.5)
def skirt(c,x,y,s):
    """the coat goes on below the drawn bust"""
    path(c,[(x-334*s,y+735*s),(x+334*s,y+735*s),(x+350*s,1500),(x-350*s,1500)]);fill(c,NO['cloth'][0],1,5);path(c,[(x+84*s,y+735*s),(x+334*s,y+735*s),(x+350*s,1500),(x+90*s,1500)]);fill(c,NO['cloth'][1])
def belt(c,x,y,s):
    c.rectangle(x-344*s,y+708*s,688*s,62*s);fill(c,NO['coat'][0],1,5);c.rectangle(x+90*s,y+708*s,254*s,62*s);fill(c,NO['coat'][1]);rrect(c,x-44*s,y+696*s,88*s,86*s,12);line(c,14*s,'f4e4b0')
def S_mirror(c,t,u,d):
    k=VO['a5'];e=D['a5'][0];z=1.03+.10*ss(t,k+e*.3,k+e*.75);cam(c,z,960,380);bgp(c,'lift_');A=[ss(t,k+e*x,k+e*(x+.09)) for x in(.52,.62,.72)];mists(c,t,3,A,1.05);skirt(c,958,560,.62);act(c,NO,958,560,.62,t,look=(0,-.1),brow=-.8,wide=.3,bl=0);belt(c,958,560,.62);dim(c,'021a18',.16);vig(c,.6)
def S_push(c,t,u,d):
    k=VO['hc'];q=ss(t,k+.05,k+.25);cam(c,1.02+.05*u,960,460,3*sin(u*60)*math.exp(-abs(t-k-.25)*6),0);bgp(c,'boothbg',5);hero(c,t,960,345,1.0,'hc',look=(0,.1),brow=.7,wide=.9);console(c,610)
    g=t>k+.22;glow(c,960,660,320,'40ff80',.55 if g else .15);el(c,960,682,120,50);fill(c,'16221e',1,7);el(c,960,672-(0 if g else 14),94,38);fill(c,'50ff90' if g else '2a8a50',1,6)
    palm(c,UGY,1105,lerp(930,775,q),.9,-.75,1,backside=1);vig(c,.5)
def corr(c,num):
    bgp(c,'lobbybg');c.rectangle(884,34,152,96);fill(c,'140606',1,7);led(c,num,938,48,64)
def S_exit(c,t,u,d):
    q=ss(u,.0,.45);g=ss(u,.42,1.25);cam(c,1.03+.02*u,960,470);corr(c,'4');X,Y,S=lerp(960,935,g),lerp(420,440,g),lerp(.52,.88,g)
    def her():
        skirt(c,X,Y,S);act(c,NO,X,Y,S,t,look=(-.1,.1),smile=1.1*(1-tk('wd',t)),brow=-.7,lid=.25,mouth=tk('wd',t));belt(c,X,Y,S);tears(c,X,Y,S,t)
    def ins(c):
        c.save();c.translate(960,420);c.scale(.85,.85);c.translate(-960,-360);ps(c,B('lift_'));mists(c,t,3,.95,1.1);c.restore()
        if u<.45:her()
    doors(c,716,170,488,740,q,inside=ins);glow(c,960,430,620,'f0ffe0',.35*q)
    if u>=.45:her()
    vig(c,.35)
def tears(c,x,y,s,t):
    for q,o in((-1,0),(1,.45)):
        v=((t*.55+o)%1);X=x+q*50*s;e=y+(34+96*v)*s;brush(c,[(X,y+18*s),(X-q*3*s,(y+18*s+e)/2),(X,e)],7*s,'e6f6ff',.6,.4,1);el(c,X,e,6*s,9*s);fill(c,'f4fcff',.95,2)
def S_relief(c,t,u,d):
    k=VO['a6'];e=D['a6'][0];q=ss(t,k+e*.5,k+e*.66);w=ss(t,E1('a6')-.15,E1('a6')+.2);cam(c,1.03+.05*u,960,460);bgp(c,'boothbg',4);glow(c,960,1000,500,'ff3a24',.35);hero(c,t,960,lerp(425,445,q),1.1,look=(0,lerp(-.3,1.2,q)),lid=.95*(1-q),smile=1.1*(1-q),brow=lerp(-.1,-.8,q),wide=1.0*w,mouth=.12*w,bl=0,tilt=-.03*(1-q));vig(c,.45)
def S_led2(c,t,u,d):cam(c,1.02+.03*u,960,430);bgp(c,'desk_');tv(c,t,lambda c:camlift(c,t,0,1.),clk='02:11');panel(c,432,240,3,t,.86);vig(c,.5)
def E1(k):return VO[k]+D[k][0]
def S_house(c,t,u,d):
    """the block cut open: the cabin comes down to the lit room at the bottom"""
    cam(c,1.02+.012*u,960,470);vg(c,0,0,W,H,[(0,'0c1020'),(1,'2a2438')]);r=random.Random(3)
    for i in range(50):el(c,r.uniform(560,1360),r.uniform(0,200),1.8,1.8);fill(c,'fff0d0',.7)
    X0,Y0,FHH=690,96,118;c.rectangle(X0-16,Y0-26,536,FHH*5+60);fill(c,'6a4a40',1,9);path(c,[(X0-36,Y0-22),(X0+552,Y0-22),(X0+536,Y0-52),(X0-20,Y0-52)]);fill(c,'8a5e4c',1,7);SX=1022
    for n in range(5):
        y=Y0+(4-n)*FHH;c.rectangle(X0,y,316,FHH-14);fill(c,'221e30' if n else '3a6a58',1,6)
        if n:
            for j in range(3):x=X0+18+j*98;c.rectangle(x,y+26,70,62);fill(c,['2c3450','34304c','2a2c46'][j],1,4);brush(c,[(x+35,y+26),(x+35,y+88)],3,'12101c',1,1,1)
        c.rectangle(SX-6,y,138,FHH-14);fill(c,'100e18',1,6);led(c,str(n) if n else 'F',1168,y+36,40,'ffb03a' if n else '50ff90')
    y=Y0+4*FHH;glow(c,X0+150,y+50,260,'a0ffd0',.4);c.rectangle(X0+20,y+66,150,12);fill(c,'9ab8a4',1,4);c.rectangle(X0+36,y+78,12,42);fill(c,'5a7a68',1,3);c.rectangle(X0+142,y+78,12,42);fill(c,'5a7a68',1,3);c.rectangle(X0+50,y+30,50,36);fill(c,'1a2a28',1,4);c.rectangle(X0+55,y+35,40,25);fill(c,'ff6a4a')
    c.save();c.translate(X0+214,y+102);fig(c,0,0,86,'3c6a58','1c2624',hr='6c6a70',flip=-1);c.restore()
    k=VO['a8'];q=ss(t,k+.25,E1('a9' if 0 else 'a8')+.55);yy=lerp(Y0,Y0+4*FHH,q)+1.5*sin(t*30)*(0<q<1);c.rectangle(SX+58,Y0-26,8,yy-Y0+26);fill(c,'8a8a90',1,2.5);glow(c,SX+62,yy+60,190,'f0ffd8',.6);c.rectangle(SX,yy+2,126,FHH-20);fill(c,'dcecd0',1,7)
    # nobody to be seen - only three breaths
    for i,(a,b) in enumerate(((30,44),(66,34),(98,56))):mist(c,SX+a,yy+b,.26,1,t*1.2,i*1.4,i);glow(c,SX+a,yy+b,34,'5a8a90',.55)
    vig(c,.4)
def S_lobby(c,t,u,d):
    k=VO['a9'];g=E1('a9')+.12;b=t>k+D['a9'][0]*.35;q=ss(t,g,g+.25);cam(c,1.0+.05*u,960,430);booth(c,t,'F' if b else '1',0,lit=.8 if t>g else 0);hero(c,t,850,520,.86,look=(lerp(0,.95,ss(t,k+D['a9'][0]*.4,k+D['a9'][0]*.6)),-.1),turn=.25*q,brow=-.8,wide=.4+.6*q,bl=0);console(c);vig(c,.5)
def S_open(c,t,u,d):
    q=ss(u,.05,1.0);cam(c,1.02+.06*u,960,430);corr(c,'F');fl=.35 if int(t*17)%13==0 else 1
    def ins(c):
        c.save();c.translate(960,420);c.scale(.85,.85);c.translate(-960,-360);ps(c,B('lift_'));mists(c,t,3,1,1.15);c.restore()
    doors(c,716,170,488,740,q,inside=ins);glow(c,960,430,620,'f0ffe0',.35*q*fl);path(c,[(716,910),(1204,910),(1400,1080),(520,1080)]);fill(c,'f0ffe0',.22*q*fl);dim(c,'060a14',.28 if fl==1 else .5);vig(c,.6)
CNT=dict(b2=(240,160,3,2),b3=(160,80,2,1),b4=(80,0,1,0))
def S_cnt(k):
    def f(c,t,u,d):
        v0,v1,n0,n1=CNT[k];s=VO[k]-.10;on=t>s;v=v1 if t>s+.10 else (random.Random(int(t*30)).randrange(v1,v0) if on else v0);b=16*math.exp(-max(0,t-s)*5)*sin((t-s)*22)*on;z={'b2':0,'b3':.02,'b4':.05}[k];cam(c,1.04+z+.03*u,960,440);bgp(c,'desk_');A=[1. if i<n1 else (1-ss(t,s,s+.35) if i<n0 else 0) for i in range(3)]
        tv(c,t,lambda c:(camlift(c,t,0,A,dy=-b),0),clk='02:12');panel(c,432,v,n1 if on else n0,t,.86);vig(c,.5+z)
    f.__qualname__='S_'+k;return f
def S_end(c,t,u,d):
    """he behind his window; the breaths are on this side... or on his"""
    k=VO['x1'];cam(c,1.02+.05*u,960,430);bgp(c,'boothbg',5);dim(c,'041010',.3);glow(c,960,960,520,'ff3a24',.22);q=ss(u,.7,1.0);hero(c,t,960,395,.95,look=(lerp(-.75,.75,q)*(1-ss(t,k-.1,k+.1)),-.05),wide=1.1,brow=-1.1,mouth=.10,bl=0)
    path(c,[(640,0),(820,0),(600,620),(560,620)]);fill(c,'d8fff0',.08);path(c,[(1130,0),(1180,0),(940,1080),(890,1080)]);fill(c,'d8fff0',.06)
    for i,(x,y,s,a) in enumerate(((735,300,1.25,.25),(1170,250,1.15,.85),(1150,560,1.35,1.4))):mist(c,x,y,s,ss(u,a,a+.4),t,i*1.3,i)
    vig(c,.55);a=ss(t,E1('x1')+.25,E1('x1')+.6);c.save();c.identity_matrix();c.rectangle(0,1262,OW,338);fill(c,'060e0e',.80*a);txt(c,'HÁNY KILÓT MUTAT',540,1362,84,'ffffff',a=a);txt(c,'A TE LIFTED?',540,1456,92,'ff5a3a',a=a);txt(c,'Iratkozz fel, naponta két új történet!',540,1548,45,'ffffff',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B','OW'):M.__dict__[k]=v
for k in('wa','wb','wc','wd'):M.COL[k]=(1,.80,.36)
M.COL['ha']=M.COL['hb']=M.COL['hc']=(.62,1,.80);M.COL['x1']=(1,.45,.36)
M.build([(S_hook,[(.12,'a1')],.15),(S_booth,[(.05,'a2')],.1),(S_woman('wa',brow=-.7),[(.12,'wa')],.15),(S_led1,[(.05,'a3')],.2),(S_ha,[(.1,'ha')],.1),(S_woman('wb',brow=.2,look=(.1,-.1)),[(.12,'wb')],.2),(S_hb,[(.15,'hb')],.2),(S_alone,[(.05,'a4')],.2),
(S_hot,[(.1,'wc')],.25),(S_mirror,[(.1,'a5')],.45),(S_push,[(.05,'hc')],.15),(S_exit,[(.45,'wd')],.2),(S_relief,[(.1,'a6')],.3),(S_led2,[(.15,'a7')],.45),(S_house,[(.1,'a8')],.25),(S_lobby,[(.1,'a9')],.6),(S_open,[(.15,'b1')],.4),
(S_cnt('b2'),[(.35,'b2')],.25),(S_cnt('b3'),[(.3,'b3')],.3),(S_cnt('b4'),[(.4,'b4')],.55),(S_end,[(1.8,'x1')],2.2)])
if __name__=='__main__':M.main()
