"""Álló Short: Az üres ház vízórája (2026-12-27 20:00). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
from tuk import *
import tuk,film as M
HER=dict(skin=('dca680','a67256','7c4c3e'),iris='4a5a3a',hair='ball',hk='3a2a20',hl='6a4c38',hs='221612',cap=('2f7486','1d4c5c','143844'),cloth=('c8a45a','8e6c36','e4c684'),coat=('b06a34','7c4622'),jaw=1.02,neck=1.1,stub='3a302a',age=.35)
NEI=dict(skin=('e8c8ac','b48e78','86645a'),iris='6a8a4a',hair='bun',hk='d8d4cc',hl='f6f2ea',hs='a09a94',cloth=('6a9a62','44704a','9cc48a'),age=1,fem=1,jaw=.92,cw=.96,neck=.84,sw=.8,lip='b0685c',glas=1)
DIS=dict(skin=('c98f6a','966048','6c4238'),iris='3a2a20',hair='long',hk='241a24',hl='564058',hs='120c14',cloth=('5a4a86','3c3060','8474b4'),fem=1,jaw=.9,cw=.95,neck=.82,sw=.82,lip='a84a50')
GIR=dict(skin=('eebf98','c48c6c','925a4a'),iris='6a4a2a',hk='4a3424',hl='7c5a3c',hs='2e2018',cloth=('f0c24a','b88a2a','ffe08a'),bow=('4aa08a','2c6a5c'))
# ---------- props
def glass_(c,x,y,s,lv=1,hair=0,t=0,r=0,k='bfe8f0'):
    """drinking glass, centre at x,y, 200 high"""
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);G=lambda:path(c,[(-62,-100),(62,-100),(50,100),(-50,100)])
    G();fill(c,'e8fbff',.22);c.save();G();c.clip()
    if lv>0:
        yy=88-170*lv;c.save();c.translate(0,yy);c.rotate(-r);c.rectangle(-140,0,280,300);fill(c,k,.62);c.rectangle(-140,0,280,9);fill(c,'ffffff',.8);c.restore()
    c.rectangle(-70,84,140,20);fill(c,'dff4f8',.75);c.restore()
    if hair:
        P=[(-30,80)]
        for i in range(1,13):a=i/12*hair;P.append((-30+70*a*sin(i*.62+t*.9)*.62+34*a,80-168*a+16*sin(i*1.3+t*1.3)*a))
        if hair>.75:P+=[(P[-1][0]+16+5*sin(t*2),-112),(74+6*sin(t*2.2),-92),(82+7*sin(t*2.4),-30+10*sin(t*1.7))]
        brush(c,P,7,'0a060a',1,.4,.2)
    G();line(c,6,INK);brush(c,[(-44,-84),(-38,70)],8,'ffffff',.75);brush(c,[(36,-84),(30,20)],4,'ffffff',.45);el(c,0,-100,62,9);line(c,5,INK);c.restore()
def digits(c,x,y,v,w=62,h=92,n=5):
    """rolling counter"""
    for i in range(n):
        p=10**(n-1-i);q=v/p;d=int(q)%10;f=(v%p)/p;f=max(0,(f*p-(p-1))) if p>1 else ss(v%1,.5,1)
        X=x+(i-n/2)*w;c.save();c.rectangle(X+3,y-h/2,w-6,h);c.clip();c.rectangle(X,y-h/2,w,h);fill(c,'14181a')
        for j in(0,1):txt(c,str((d+j)%10),X+w/2,y+h*.33+(j-f)*h,h*.92,'f8f4e4')
        vg(c,X,y-h/2,w,h,[(0,'000000',.65),(.3,'000000',0),(.7,'000000',0),(1,'000000',.65)]);c.restore();c.rectangle(X+3,y-h/2,w-6,h);line(c,4,INK)
def pipe(c,x0,y0,x1,y1,w=70,k=('6e7a6c','465248','a8b49c')):
    dx,dy=x1-x0,y1-y0;l=math.hypot(dx,dy);c.save();c.translate(x0,y0);c.rotate(math.atan2(dy,dx));c.rectangle(0,-w/2,l,w);fill(c,k[0],1,7);c.rectangle(0,w*.1,l,w*.4-3);fill(c,k[1]);c.rectangle(0,-w*.36,l,w*.13);fill(c,k[2],.8);r=random.Random(int(x0+y0))
    for i in range(int(l/90)):X=r.uniform(0,l);smooth(c,[(X,-w*.4),(X+26,-w*.2),(X+18,w*.3),(X-14,w*.4),(X-22,0)]);fill(c,'a0522a',.6)
    c.restore()
def nut(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    for i,(k) in enumerate(('c89a4a','a87a34','7a5424')):c.rectangle(-34,-58+i*39,68,39);fill(c,k,1,5)
    c.restore()
def meter(c,x,y,s,v,ang,t,pipes=1):
    c.save();c.translate(x,y);c.scale(s,s)
    if pipes:pipe(c,-900,30,900,30,90);nut(c,-262,30,1.1);nut(c,262,30,1.1)
    el(c,0,14,236,232);fill(c,'b8863a',1,9);c.save();el(c,0,14,236,232);c.clip();smooth(c,[(60,-240),(110,0),(40,260),(300,260),(300,-240)]);fill(c,'7c5624');c.restore()
    el(c,0,0,214,210);fill(c,'2c6c98',1,7);el(c,0,0,186,182);fill(c,'f2f0e2',1,5)
    for i in range(40):a=i*pi/20;brush(c,[(172*sin(a),-168*cos(a)),((158 if i%5 else 146)*sin(a),-(154 if i%5 else 142)*cos(a))],4,INK,.8,1,1)
    digits(c,0,-52,v);txt(c,'m³',0,36,36,INK)
    # red star wheel
    c.save();c.translate(0,92);c.rotate(ang);[(c.save(),c.rotate(i*pi/3),path(c,[(-13,0),(0,-56),(13,0)]),fill(c,'d0342c' if i else 'f0c040',1,4),c.restore()) for i in range(6)];el(c,0,0,14,14);fill(c,'f0c040',1,4);c.restore()
    el(c,0,0,186,182);c.save();c.clip();path(c,[(-190,-60),(-60,-200),(10,-200),(-190,30)]);fill(c,'ffffff',.28);c.restore();c.restore()
def drops(c,x,y,t,n=10,sp=1,k='cfeef0'):
    r=random.Random(4)
    for i in range(n):
        q=(t*1.1*sp+r.random())%1;vx=r.uniform(-240,240);X,Y=x+vx*q,y-r.uniform(140,300)*q+520*q*q;el(c,X,Y,6,9);fill(c,k,.9*(1-q),2.5)
def card(c,x,y,s,a,b,r=-.04,hl=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.rectangle(-186,-108,384,232);fill(c,'060a08',.45);c.rectangle(-196,-120,384,232);fill(c,'f4ecd0',1,7);[(c.rectangle(-196,-60+i*44,384,3),fill(c,'8ab0b8',.7)) for i in range(4)];txt(c,a,-4,-66,46,'9a3a28');txt(c,b,-4,72,150,'20305a',font='Comic Relief');c.restore()
# ---------- places
def win(c,x,y,w,h):
    c.rectangle(x-6,y-6,w+12,h+12);fill(c,'f4ecd8',1,5);c.rectangle(x,y,w,h);fill(c,'5a7a80',1,3);c.rectangle(x,y,w*.45,h*.45);fill(c,'a8c8c8',.6);brush(c,[(x+w/2,y),(x+w/2,y+h)],7,'f4ecd8',1,1,1)
def weeds(c,y,k,seed=1,h=(60,170),n=90,w=9):
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(0,W);hh=r.uniform(*h);b=r.uniform(-50,50);brush(c,[(x,y),(x+b*.3,y-hh*.55),(x+b,y-hh)],w,k[i%len(k)],1,1,.05)
def boards(c,x,y,w,h):
    for a,b in((.22,-.07),(.55,.05),(.84,-.04)):c.save();c.translate(x+w/2,y+h*a);c.rotate(b);c.rectangle(-w/2-24,-16,w+48,32);fill(c,'8a6a48',1,5);brush(c,[(-w/2,-4),(0,2),(w/2,-3)],3,'5a4028',.8);[(el(c,q*(w/2+6),0,4,4),fill(c,INK)) for q in(-1,1)];c.restore()
def yard(c):
    vg(c,0,0,W,H,[(0,'e6e8a8'),(.45,'b4cc94'),(1,'5c8258')]);glow(c,1500,60,800,'fff6c0',.9)
    r=random.Random(6)
    for i in range(24):x=i*86;el(c,x,430+r.uniform(-30,30),r.uniform(80,130),r.uniform(110,170));fill(c,r.choice(['5f8a56','537c50','6c965c']),1,4)
    # the empty house
    c.rectangle(650,210,620,420);fill(c,'93a388',1,8);c.rectangle(1090,210,180,420);fill(c,'6c7e6a')
    for x,h in((700,190),(842,120),(930,240),(1064,150),(1190,260),(1240,140)):path(c,[(x-16,210),(x+18,210),(x+6,210+h),(x-6,210+h*.8)]);fill(c,'a0582e',.55)
    path(c,[(600,222),(730,60),(1190,60),(1320,222)]);fill(c,'7c4630',1,8);path(c,[(1100,60),(1190,60),(1320,222),(1150,222)]);fill(c,'54301f')
    for i in range(9):brush(c,[(650+i*70,218),(745+i*50,64)],4,INK,.5)
    path(c,[(840,120),(900,112),(910,160),(850,170)]);fill(c,'1c1614',1,4)
    for x in(700,1100):c.rectangle(x,300,120,150);fill(c,'14201c',1,7);boards(c,x,300,120,150)
    c.rectangle(890,320,140,310);fill(c,'4c5a48',1,7);c.rectangle(904,336,112,130);fill(c,'3a473a',1,4);boards(c,890,400,140,150)
    c.rectangle(846,250,100,44);fill(c,'e8e4cc',1,4);txt(c,'1',896,286,38,INK)
    weeds(c,680,('4c7444','3c6038','6a9454'),2,(70,200))
    c.rectangle(0,660,W,430);fill(c,'5c7c4c');weeds(c,720,('7ca45c','4c7444','3c6038'),3,(40,100))
def pit(c):
    vg(c,0,0,W,H,[(0,'2e4a3e'),(.5,'1e342e'),(1,'0e1c1a')])
    for y in range(0,H,120):
        for x in range(-120+(y//120%2)*110,W,220):c.rectangle(x,y,214,114);fill(c,('2c463c','284038','345044')[(x*3+y)//10%3],1,4)
    r=random.Random(8)
    for i in range(16):x=r.uniform(560,1360);y=r.choice([0,240,480]);path(c,[(x-20,y),(x+20,y),(x+5,y+r.uniform(100,300)),(x-6,y+100)]);fill(c,r.choice(['8a4a26','4c7a44','5a8a4c']),.5)
    for i in range(30):el(c,r.uniform(560,1360),r.uniform(0,H),r.uniform(20,60),r.uniform(8,20));fill(c,'5c8a48',.35)
def lane(c):
    vg(c,0,0,W,H,[(0,'f0eab0'),(.5,'c4d89c'),(1,'86a868')]);glow(c,700,40,900,'fff8d0',.9)
    for i in range(20):el(c,i*104,470+30*sin(i*2.3),100,150);fill(c,('7aa466','6a9458')[i%2],1,4)
    c.rectangle(1180,130,460,520);fill(c,'e4b088',1,7);path(c,[(1130,146),(1240,-10),(1700,-10),(1700,146)]);fill(c,'a8583c',1,7);win(c,1230,250,110,150)
    for x in range(20,W,84):path(c,[(x,560),(x+30,524),(x+60,560),(x+60,1090),(x,1090)]);fill(c,'e8e4d0' if x<1000 else 'd4d0b8',1,5)
    c.rectangle(0,640,W,30);fill(c,'c8c2a4',1,5)
def doorbg(c):
    vg(c,0,0,W,H,[(0,'93a388'),(1,'5c6e5a')]);r=random.Random(5)
    for i in range(26):x=r.uniform(0,W);h=r.uniform(100,460);path(c,[(x-20,0),(x+20,0),(x+6,h),(x-6,h*.8)]);fill(c,r.choice(['a0582e','4c6a4a']),.4)
    for i in range(12):x,y=r.uniform(500,1700),r.uniform(0,900);smooth(c,[(x,y),(x+60,y+10),(x+80,y+60),(x+30,y+90),(x-20,y+50)]);fill(c,'b8a888',.7,3)
    c.rectangle(700,90,430,1000);fill(c,'39473a',1,10);c.rectangle(728,118,374,970);fill(c,'6e4a34',1,6)
    for x in(752,930):
        for y,h in((150,260),(460,460)):c.rectangle(x,y,148,h);fill(c,'5a3a28',1,5)
    boards(c,728,170,374,330);el(c,1066,560,20,20);fill(c,'b8863a',1,5)
    c.rectangle(1290,130,330,470);fill(c,'39473a',1,10);c.rectangle(1312,152,286,426);fill(c,'9cb4ac',1,5)
def sil(c,x,y,s,a,k='1c2c2a'):
    """long wet hair and shoulders, only a shadow"""
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(0,-180),(-90,-180,-110,-80,-104,20),(-108,90,-126,130,-210,190),(-236,250,-240,400,-240,560),(240,560),(240,400,236,250,210,190),(126,130,108,90,104,20),(110,-80,90,-180,0,-180)]);fill(c,k,a);c.restore()
def bathbg(c):
    vg(c,0,0,W,H,[(0,'6a8c7e'),(1,'38564e')])
    for y in range(0,760,84):
        for x in range(0,W,84):c.rectangle(x,y,80,80);fill(c,('86a894','7a9c8a','90b09c')[(x//84*5+y//84*3)%3],1,3)
    for x,h in((720,300),(1010,420),(1190,240)):path(c,[(x-16,0),(x+16,0),(x+4,h),(x-6,h*.8)]);fill(c,'a0582e',.55)
    c.rectangle(0,760,W,330);fill(c,'3c5248',1,6)
def aer(c):
    vg(c,0,0,W,H,[(0,'2c4030'),(1,'1c2c26')]);r=random.Random(3)
    for i in range(160):el(c,r.uniform(560,1360),r.uniform(0,H),r.uniform(6,24),r.uniform(5,14));fill(c,r.choice(['3c5a3c','34503a','48683f']),.7)
# ---------- shots
RW=lambda t,v=9:-t*v
def S_hook(c,t,u,d):
    z=1.03+.03*u;cam(c,z,960,540);bgp(c,'yard');c.save();c.rectangle(600,560,720,560);fill(c,'1a2622',1,10);c.restore();[(c.rectangle(600,560+i*70,720,66),fill(c,'2c463c' if i%2 else '263c34',1,4)) for i in range(8)]
    j=2.5*sin(t*47);meter(c,960+j,590,.92,384.9-u*.9,RW(t,11),t);drops(c,715,600,t,9);drops(c,1215,600,t+.4,9);weeds(c,930,('4c7444','6a9454'),9,(40,120),60);vig(c,.35)
def S_nei(c,t,u,d):
    q=ss(u,1.9,2.6);cam(c,1.02+.03*u,960,500);bgp(c,'lane',2);act(c,NEI,960,370,.92,t,look=(0,0),smile=1.1,brow=-.15,lid=.1)
    for x,f,o in((820,1,0),(1130,-1,1)):
        y=720-(60*q if not o else 0)+3*sin(t*2+o);glass_(c,x,y-60,.78,.92);grip(c,NEI,x+f*4,y,.86,f)
    vig(c,.3)
def S_offer(c,t,u,d):
    q=ss(u,.1,1.3);cam(c,1.02+.03*u,960,500);bgp(c,'lane',6);act(c,NEI,960,380,1.2,t,look=(0,.05),smile=1.5,brow=-.1,mouth=tk('gw',t),bl=0);s=lerp(.8,1.35,q);y=lerp(840,720,q);glass_(c,960,y-60*s,s,.92,.0,t);grip(c,NEI,966,y,1.0*s);vig(c,.35)
def S_drink(c,t,u,d):
    q=ss(u,.1,d-.45);cam(c,1.02+.02*u,960,500);bgp(c,'lane',5)
    act(c,NEI,800,560,.56,t,look=(.7,-.1),smile=1.5,bl=0);glass_(c,730,790,.42,.92);grip(c,NEI,732,820,.46)
    man(c,HER,1050,420,.98,t,look=(0,-.6),lid=1,tilt=.07,brow=-.2);y=530-12*sin(u*9)*(1-q);glass_(c,1060,y-30,.8,.9*(1-q),0,t,.62);grip(c,HER,1096,y+20,.8,-1);vig(c,.3)
def S_knock(c,t,u,d):
    k=VO['a4'];s=D['a4'][0];w=ss(t,k+s*.72,k+s*.86);cam(c,1.32+.03*u,lerp(930,1400,w),lerp(470,440,w));bgp(c,'doorbg')
    c.save();c.rectangle(1312,152,286,426);c.clip();x=lerp(1700,1250,ss(t,k+s*.78,k+s+.75));sil(c,x,420,.95,.55);c.rectangle(1312,152,286,426);fill(c,'c8dcd2',.38)
    r=random.Random(3)
    for i in range(26):X=1312+r.random()*286;q=(r.random()+t*.12*r.random())%1;brush(c,[(X,152+426*max(0,q-.25)),(X+3,152+426*q)],5,'eefaf4',.6,.1,1);el(c,X+3,152+426*q,5,7);fill(c,'eefaf4',.8)
    c.restore();c.rectangle(1449,152,10,426);fill(c,'39473a',1,4);c.rectangle(1300,360,310,10);fill(c,'39473a',1,4)
    n=t-(k+s*.52);hit=max(0,sin(n*2*pi*3.2)) if 0<n<.95 else 0
    back(c,HER,880,690,.95,t);c.save();c.translate(880,690+1.5*sin(t*1.7));c.scale(.95,.95);P=[(-146,-60),(-160,-190,-90,-262,0,-262),(90,-262,160,-190,146,-60),(60,-30,-60,-30,-146,-60)];path(c,P);fill(c,HER['cap'][0],1,6);c.save();path(c,P);c.clip();smooth(c,[(50,-280),(90,-120),(60,0),(220,0),(220,-280)]);fill(c,HER['cap'][1]);c.restore();c.restore()
    grip(c,HER,1095-10*hit,470-22*hit,.9*(1-.05*hit),-1)
    if hit>.6:[brush(c,[(1090+90*cos(a),400+70*sin(a)),(1090+130*cos(a),400+104*sin(a))],8,'f8f0d0',.9) for a in(-2.6,-2.0,-1.4,-.8)]
    vig(c,.45)
def S_shaft(c,t,u,d):
    q=ss(u,.0,d);cam(c,1.0+.10*u,960,430);c.rectangle(0,0,W,H);fill(c,'0a1412')
    for i in range(9,0,-1):
        a=150+i*i*13;y=330+i*22;el(c,960,y,a,a*.94);fill(c,('2c4a3e','254036')[i%2] if i<7 else ('1c302a','182a25')[i%2],1,7)
        for j in range(7):b=j*.9+i*1.7;brush(c,[(960+a*.97*cos(b),y+a*.9*sin(b)),(960+a*.86*cos(b),y+a*.8*sin(b))],9,'5a8a48' if j%2 else 'a0582e',.55)
    el(c,960,330,158,150);c.save();c.clip();vg(c,700,100,520,460,[(0,'f6f4c0'),(1,'b8d89c')]);glow(c,960,250,240,'ffffff',.8);c.restore();el(c,960,330,158,150);line(c,9,INK)
    x=960
    for i in range(6):s=.55+i*.24;y=430+i*i*17+i*62;pipe(c,x-95*s,y,x+95*s,y,17*s,('a05a30','6c3a1e','d08a58'))
    for q2 in(-1,1):pipe(c,x+q2*52,430,x+q2*165,1100,20,('8a5030','5a3018','c08050'))
    yy=lerp(330,420,q);z=.74+.12*q;man(c,HER,960,yy,z,t,look=(0,.95),wide=.25,brow=-.35);c.rectangle(960-330*z*1.3,yy+752*z,660*z*1.3,46*z);fill(c,'5a3a24',1,6);c.rectangle(960-330*z*1.3,yy+796*z,660*z*1.3,600);fill(c,'3a4a5a',1,6);c.rectangle(924,yy+746*z,72,58*z);fill(c,'c89a4a',1,5);c.rectangle(0,0,W,H);fill(c,'0a1c18',.18)
    lx,ly=1090,yy+330;grip(c,HER,lx,ly,.6);c.save();c.translate(lx-4,ly-24);rrect(c,-30,-40,60,70,10);fill(c,'2a2e36',1,5);el(c,0,-10,46,46);fill(c,'fffbe0',1,6);c.restore();f=ss(u,.9,1.05);glow(c,lx-4,ly-34,620,'fff2b0',.95*f);glow(c,lx-4,ly-34,150,'ffffff',.9*f)
    r=random.Random(2)
    for i in range(9):X=r.uniform(680,1240);Y=(r.random()*1100+t*r.uniform(500,800))%1100;brush(c,[(X,Y),(X,Y+36)],5,'cfeee8',.6)
    vig(c,.5)
def torch(c,x,y,r=640,a=.5):glow(c,x,y,r,'fff0b0',a)
def S_num(c,t,u,d):
    k=VO['a6'];s=D['a6'][0];b=ss(t,k+s*.56,k+s*.66);cam(c,1.02+.05*b+.012*u,960,520+25*b);bgp(c,'pit',2);torch(c,960,470,800,.55)
    p=ss(u,0,.3);card(c,960,lerp(-160,196,p),1.12-.1*b,'TAVALY','412',-.05);meter(c,960,600,.98,380.6-.12*u,RW(t,4),t)
    if b>0:c.save();rrect(c,960-172,600-108,344,112,18);line(c,13,'ffd23a',b);c.restore()
    glass_(c,1230,470,.55,.0,.45,t);drops(c,690,620,t,6,.8);vig(c,.6)
def S_less(c,t,u,d):
    cam(c,1.1+.14*ss(u,.1,.6),960,470);bgp(c,'pit',5);torch(c,960,900,760,.6);act(c,HER,960,450,1.3,t,look=(.0,.55),wide=1.1*ss(u,.1,.35),brow=-.8,mouth=.12,rim='ffe9a0',bl=0);vig(c,.6)
def desk_(c):
    c.rectangle(0,880,W,220);fill(c,'2a2440',1,7);c.rectangle(1110,650,330,220);fill(c,'1a1830',1,7);c.rectangle(1128,668,294,184);fill(c,'5a78c8')
def offi(c):
    vg(c,0,0,W,H,[(0,'46407c'),(1,'201c40')])
    c.rectangle(680,60,560,250);fill(c,'14122c',1,8)
    r=random.Random(5)
    for i in range(9):y=84+i*24;brush(c,[(700,y+8),(1220,y+8)],2,'5a78c8',.35,1,1)
    P=[(700+i*40,200+60*sin(i*1.3)+r.uniform(-20,20)) for i in range(14)];brush(c,P,8,'62e0c0',1,1,1);txt(c,'VÍZMŰVEK',960,370,56,'b8b0f0');glow(c,960,200,600,'6a8aff',.35)
def S_dis(say,shock=0,z=1.08):
    def f(c,t,u,d):
        g=ss(u,.1,.5) if shock else 0;cam(c,1.03+(.05 if shock else .02)*u,960,480);bgp(c,'offi',3);act(c,DIS,940,430,z,t,look=(lerp(.7,0,g),lerp(.45,0,g)) if shock<2 else (0,0),lid=.22*(1-g) if shock<2 else 0,wide=.7*g if shock<2 else 1.1,brow=(.15-.8*g) if shock<2 else -1.1,mouth=tk(say,t),bl=0 if shock else 1)
        q=z/1.08;c.save();c.translate(940,430+1.6*sin(t*1.7));c.scale(z,z);c.new_path();c.arc(0,-40,158,pi*1.08,pi*1.92);line(c,24,INK);c.new_path();c.arc(0,-40,158,pi*1.08,pi*1.92);line(c,14,'e8e4f4');rrect(c,-176,-40,50,96,20);fill(c,'e05a4a',1,6);rrect(c,126,-40,50,96,20);fill(c,'9a3834',1,6);brush(c,[(-150,50),(-130,130),(-62,150)],9,INK,1,1,1);el(c,-56,150,16,12);fill(c,'2a2630',1,4);c.restore()
        if shock:dim(c,'06041a',.3*g+(.18 if int(t*11)%5==0 else 0))
        vig(c,.4+.25*g)
    f.__qualname__='S_dis%d'%shock;return f
def S_back(c,t,u,d):
    k=VO['a8'];s=D['a8'][0];q=ss(t,k+s*.3,k+s*.45);cam(c,1.72+.1*u,960,lerp(570,655,q));bgp(c,'pit',4);torch(c,960,500,700,.55);meter(c,960,600,1.0,380.3-2.2*max(0,u-.2),RW(t,13),t)
    
    for w,kk in((19,INK),(10,'ffd23a')):c.new_path();c.arc_negative(960,692,78,pi*.95,pi*.12);line(c,w,kk,q)
    path(c,[(1012,722),(1062,722),(1036,680)]);fill(c,'ffd23a',q,4 if q>.5 else 0);vig(c,.5)
def S_come(c,t,u,d):
    """cut-away pipe: green water with something long and black in it rushes at us"""
    cam(c,1.05+.08*u,960,500);c.rectangle(0,0,W,H);fill(c,'0a1210')
    for i in range(12,0,-1):
        q=((i+t*2.2)%12)/12;a=70+560*q**1.7;x=960+40*sin(q*3+t)*(1-q);el(c,x,440+60*q,a,a)
        fill(c,('3a6a50','2e5642')[i%2],.0);line(c,14+40*q,('5c8a5c','8a5230')[i%2],.5+.5*q)
    glow(c,960,440,200,'000000',1);q=ss(u,0,d)
    r=random.Random(7)
    for i in range(26):
        b=i*2*pi/26+.3*sin(i);l=lerp(120,760,q)*r.uniform(.6,1.1);P=[(960+(l*j/6)*cos(b+.35*sin(j*.8+t*4+i)),440+(l*j/6)*sin(b+.35*sin(j*.8+t*4+i))) for j in range(7)];brush(c,P,24,'050608',1,1,.05)
    for x in(-1,1):e=ss(u,.35,.7);el(c,960+x*34*(1+.5*q),436,15*(1+.4*q),10*e*(1+.4*q));fill(c,'e6f4d8',e)
    vig(c,.7)
def S_ear(c,t,u,d):
    cam(c,1.05+.05*u,960,480);bgp(c,'pit',4);torch(c,760,860,760,.5);pipe(c,1122,-30,1122,1110,120);nut(c,1122,250,1.5);man(c,HER,930,450,1.08,t,look=(.9*ss(u,.4,.8),0),tilt=.10,wide=.45,brow=-.7,bl=0)
    [ (c.new_path(),c.arc(1122,480,90+i*46+30*((t*1.6)%1),-.5,.5),line(c,8,'e8f8e0',.7*(1-i/3))) for i in range(3)];vig(c,.6)
def S_bath(c,t,u,d):
    cam(c,1.02+.06*u,960,500);bgp(c,'bathbg',2);glow(c,960,250,620,'d8f0d0',.55)
    y=5*sin(t*1.8);sil(c,960+6*sin(t*1.1),430+y,.95,1,'0c1412')
    path(c,[(640,640),(1280,640),(1236,900),(1180,960),(740,960),(684,900)]);fill(c,'dcdcc4',1,9);path(c,[(1080,640),(1280,640),(1236,900),(1180,960),(1060,960)]);fill(c,'a4ac94');rrect(c,610,606,700,48,24);fill(c,'eeeeda',1,8)
    r=random.Random(11)
    for i in range(13):x=842+i*20;e=r.uniform(700,930);X=842+i*20+(i-6)*7;brush(c,[(x,540),(X,630),(X+10*sin(t*1.1+i*.5),lerp(640,e,.5)),(X+20*sin(t*1.1+i*.4),e)],54,'0c1412',1,1,.04)
    for i in range(3):brush(c,[(700+i*170,700),(706+i*170,780),(700+i*170,860)],12,'a0582e',.5)
    for i in range(4):q=(t*.5+i/4)%1;brush(c,[(780+i*110,560-240*q),(800+i*110+20*sin(t+i),500-240*q),(776+i*110,430-240*q)],26,'ffffff',.35*sin(pi*q),.1,.1)
    vig(c,.6)
CELL=[(i,j) for j in range(8) for i in range(5)]
def S_town(c,t,u,d):
    cam(c,1.0+.03*u,960,500);bgp(c,'aer');q=ss(u,.0,d-.1)*9.4
    X=lambda i:716+i*122;Y=lambda j:176+j*82
    c.set_line_cap(C.LINE_CAP_ROUND)
    def net(w,k,a,lim):
        c.new_path();yy=80+min(lim,9)*82;c.move_to(960,80);c.line_to(960,min(yy,Y(7)+34));col(c,k,a);c.set_line_width(w*1.5);c.stroke()
        for j in range(8):
            g=cl(lim-1-j)
            if g>0:c.new_path();c.move_to(960-252*g,Y(j)+34);c.line_to(960+252*g,Y(j)+34);col(c,k,a);c.set_line_width(w);c.stroke()
    net(24,INK,1,20);net(16,'6a8a92',1,20);net(16,'0c1410',1,q);net(6,'7ae08a',.9,q)
    def hs(x,y,s,lit,dark=0):
        c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-36,-14,72,44);fill(c,'4a5a50' if dark else 'e4c8a0',1,5);path(c,[(-46,-12),(0,-46),(46,-12)]);fill(c,'2a2a28' if dark else 'b0583c',1,5);c.rectangle(-12,-4,24,22);fill(c,'0c1410' if dark else ('9af08a' if lit else 'ffe07a'),1,4);c.restore()
    glow(c,960,74,200,'7ae08a',.5);hs(960,62,1.5,0,1)
    for i,j in CELL:
        l=q-1-j>.45+abs(i-2)*.2
        if l:glow(c,X(i),Y(j),80,'7ae08a',.55)
        hs(X(i),Y(j)-2,.86,l)
    vig(c,.45)
def kitch(c):
    vg(c,0,0,W,H,[(0,'f4c878'),(1,'c87e48')])
    for x in range(0,W,110):c.rectangle(x,0,50,800);fill(c,'eab25e',.6)
    c.rectangle(690,60,300,330);fill(c,'fff4d8',1,8);c.rectangle(712,82,256,286);fill(c,'bfe0b0',1,4);brush(c,[(840,82),(840,368)],12,'fff4d8',1,1,1);el(c,760,330,70,60);fill(c,'7aa466',1,3)
    c.rectangle(1080,180,240,20);fill(c,'9a5a34',1,5);[(rrect(c,1090+i*60,120,46,60,8),fill(c,('d0503c','4aa08a','f4e4c0')[i],1,5)) for i in range(3)]
def S_kid(c,t,u,d):
    q=ss(u,.25,d);cam(c,1.04+.05*u,960,480);bgp(c,'kitch',4);kid(c,GIR,960,370,1.06,t,smile=1.2*(1-q*.6),look=(0,lerp(0,.7,q)),brow=.2);y=lerp(860,690,q);glass_(c,960,y-60,.95,.92,.8*ss(u,.2,.8),t);grip(c,GIR,890,y+16,.62);grip(c,GIR,1030,y+16,.62,-1);c.rectangle(0,930,W,170);fill(c,'9a5a34',1,7);vig(c,.35)
def S_valve(c,t,u,d):
    k=VO['b4'];s=D['b4'][0];q=ss(t,k-.1,k+s*.5);st=1-ss(t,k+s*.42,k+s*.55);cam(c,1.04+.03*u,960,500,3*sin(t*50)*st);bgp(c,'pit',3);torch(c,900,480,780,.6);pipe(c,960,-20,960,1100,130);nut(c,960,170,1.9);nut(c,960,860,1.9)
    for i in range(7):
        if st>.03:w=(t*1.3+i/7)%1;brush(c,[(912+i*16,1100-1200*w),(912+i*16,1040-1200*w)],10,'8af09a',.7*st)
    a=q*4.4;c.save();c.translate(960,510);c.rotate(a);el(c,0,0,206,206);line(c,62,INK);el(c,0,0,206,206);line(c,46,'c03a2c');el(c,-4,-4,212,212);line(c,9,'f08a6a',.7)
    for i in range(4):c.save();c.rotate(i*pi/2);c.rectangle(-19,0,38,190);fill(c,'a83024',1,6);c.restore()
    el(c,0,0,52,52);fill(c,'c89a4a',1,7);el(c,0,0,20,20);fill(c,'7a5424',1,4);c.restore()
    b=.35*sin(a*1.4);grip(c,HER,960+206*cos(b),510+206*sin(b)+0,1.05,-1);grip(c,HER,960-206*cos(b),510+206*sin(-b),1.05);vig(c,.55)
def S_listen(c,t,u,d):
    q=ss(u,.35,.55);cam(c,1.08+.05*u,960,480);bgp(c,'pit',5);torch(c,760,900,760,.45);pipe(c,1200,-30,1200,1110,110);nut(c,1200,300,1.4);man(c,HER,920,440,1.2,t,look=(lerp(0,1,q),0),wide=.9*q,brow=-.9,mouth=.1,bl=0);vig(c,.7)
KN=[]
def S_belly(c,t,u,d):
    q=ss(u,.0,.85);cam(c,1.0,960,540);bgp(c,'pit',5);torch(c,960,800,760,.55);yy=lerp(420,20,q);n=max([math.exp(-(t-k)*9)*(t>=k) for k in KN] or [0]);c.rectangle(560,yy+880,800,500);fill(c,'3a4a5a',1,6);man(c,HER,960,yy,1.18,t,look=(0,1),wide=1,brow=-1,mouth=.2,bl=0,lid=.1)
    c.rectangle(540,yy+884,840,52);fill(c,'5a3a24',1,6);c.rectangle(918,yy+878,84,64);fill(c,'c89a4a',1,6);c.rectangle(540,yy+936,840,400);fill(c,'3a4a5a',1,6);by=yy+610;[ (el(c,960,by,60+260*((t-k)/.6),50+220*((t-k)/.6)),line(c,10,'fff0b0',.8*(1-(t-k)/.6))) for k in KN if 0<=t-k<.6];el(c,960,by,70+36*n,60+34*n);fill(c,'5c4420',.35*n)
    palm(c,{**HER,'cloth':HER['cloth']},1186,by+70-8*n,.86,-1.25,1,backside=1);vig(c,.65)
def S_end(c,t,u,d):
    k='b7';a=ss(t,EN[k]+.05,EN[k]+.3);cam(c,1.02+.035*u,960,480);c.rectangle(0,0,W,H);bgp(c,'pit',4)
    el(c,960,170,300,250);line(c,40,'16241f');el(c,960,170,290,240);c.save();c.clip();vg(c,600,-80,720,560,[(0,'f6f4c0'),(1,'a8cc90')]);act(c,{**NEI,'skin':('b8a894','8a7a70','5c504c')},960,190,.66,t,look=(0,.8),smile=1.6,bl=0,lid=.08,rim='fff6c0');glass_(c,1125,290,.42,.92);grip(c,NEI,1127,318,.44,-1);c.restore();el(c,960,170,290,240);line(c,9,INK)
    c.rectangle(0,692,W,400);fill(c,'39584a',1,8);c.rectangle(0,692,W,20);fill(c,'5c8a5c');torch(c,960,620,520,.75);h=lerp(.35,1,ss(u,.1,d-1.2));glass_(c,960,570,1.3,0,h,t);vig(c,.6)
    c.save();c.identity_matrix();c.rectangle(0,1270,OW,320);fill(c,'06120f',.72*a);txt(c,'TE ITTÁL MA',540,1372,92,'ffffff',a=a);txt(c,'CSAPVIZET?',540,1470,92,'8af09a',a=a);txt(c,'Iratkozz fel, naponta három új történet!',540,1554,45,'ffffff',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B') and k not in ('OW',):M.__dict__[k]=v
M.COL['gw']=(1,.85,.55);M.COL['gk']=M.COL['gl']=M.COL['gm']=(.75,.78,1)
M.build([(S_hook,[(.1,'a1')],.12),(S_nei,[(.05,'a2')],.12),(S_offer,[(.05,'gw')],.1),(S_drink,[(.05,'a3')],.4),(S_knock,[(.05,'a4')],.75),(S_shaft,[(.05,'a5')],.15),(S_num,[(.15,'a6')],.3),(S_less,[(.1,'a7')],.25),
(S_dis('gk'),[(.05,'gk')],.12),(S_back,[(.05,'a8')],.3),(S_dis('gl',1),[(.35,'gl')],.3),(S_come,[(.1,'gm')],.45),(S_ear,[(.05,'b1')],0),(S_town,[(.1,'b2')],.15),(S_kid,[(.1,'b3')],.45),(S_valve,[(.0,'b4')],.35),(S_listen,[(.75,'b5')],.15),(S_belly,[(.35,'b6')],.95),(S_end,[(.1,'b7')],2.6)])
# the ear shot is split: the second sentence is heard over the bath
i=[x[0] for x in M.SHOTS].index(S_ear);s=M.SC[i];cut=round((VO['b1']+D['b1'][0]*.5)*30)/30
M.SHOTS.insert(i+1,(S_bath,[],0));M.SC[:]=[(j,a,b) for j,(a,b) in enumerate([(a,b) for _,a,b in M.SC[:i]]+[(s[1],cut),(cut,s[2]+.0)]+[(a,b) for _,a,b in M.SC[i+1:]])]
_l=next(x for x in M.SC if M.SHOTS[x[0]][0] is S_belly);KN+=[_l[1]+.95+D['b6'][0]-.55+i*.24+(.0) for i in range(3)]
if __name__=='__main__':M.main()
