"""Vertical Short: In This Town, the Bell Counts Who's ASLEEP (2026-12-29 evening). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,cast,tuk
from tuk import *
KEE=dict(skin=('d9a07c','a06c58','744a44'),iris='6a8aa0',hair='cap',hk='c8c2bc',hl='eeeae4',hs='948e8c',cap=('2f6f78','1f4c56','143840'),cloth=('8a3f34','5e2824','b86452'),coat=('7a5638','503624'),beard=1,age=.8,tired=1,jaw=1.02,neck=1.1)
OLD=dict(skin=('ecc8ae','b98f7c','8a6258'),iris='5a7fa0',hair='bun',hk='d8d4dc',hl='ffffff',hs='a29cb0',cloth=('d8708a','9c4664','f0a0b0'),age=1,fem=1,jaw=.92,cw=.96,neck=.84,sw=.8,lip='c06870')
BIG=dict(skin=('8a5a40','643c30','482a26'),iris='2a1a12',hair='curly',hk='1c1618',hl='4a3c3a',hs='0e0a0c',cloth=('e0b040','a87c24','f8d878'),jaw=1.05,neck=1.0,sw=.74,beard=1)
BR=('dca23c','9a6420','5e3a14','ffe49a')
D=M.D
for k,v in(('a2b',"So it rings 211."),('a3',"Last night, it rang 212."),('a9b',"211.")):D[k][1]=v
def zz(c,x,y,s,t,n=3,a=1,k='dff0ff'):
    """sleepy letters that rise and grow"""
    for i in range(n):
        q=((t*.55+i/n)%1);z=s*(.45+.9*q);c.save();c.translate(x+s*(.2+1.1*q)+s*.16*sin(t*3+i*2),y-s*2.6*q);c.rotate(.18*sin(t*2+i));f=a*min(1,q*6)*min(1,(1-q)*3)
        F_(c);c.set_font_size(z);c.move_to(0,0);c.text_path('Z' if i%2 else 'z');c.set_source_rgba(*INK,.9*f);c.set_line_width(z*.16+3);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();col(c,k,f);c.fill();c.restore()
def moonface(c,x,y,r):
    el(c,x,y,r,r);fill(c,BR[0],1,4);el(c,x-r*.12,y-r*.12,r*.8,r*.8);fill(c,'f0c060')
    for q in(-1,1):brush(c,[(x+q*r*.62,y-r*.12),(x+q*r*.36,y+r*.1),(x+q*r*.12,y-r*.08)],r*.13,BR[2],1,.4,.4)
    brush(c,[(x-r*.22,y+r*.46),(x,y+r*.56),(x+r*.22,y+r*.46)],r*.12,BR[2],1,.4,.4)
def bell(c,x,y,s,a=0,b=0,fing=0):
    """hangs from (x,y); a: angle of the bell, b: angle of the clapper; fing: pale fingers round the rim"""
    c.save();c.translate(x,y);c.scale(s,s);c.save();c.rotate(a)
    el(c,0,572,286,44);fill(c,'1a0e12',1,8)
    c.save();c.translate(0,430);c.rotate(b-a);brush(c,[(0,0),(0,150)],16,'3a2a24',1,1,1);el(c,0,168,38,42);fill(c,'4a3a34',1,7);el(c,-10,156,11,13);fill(c,'a08a78');c.restore()
    P=lambda:path(c,[(0,44),(-92,44,-128,92,-140,180),(-156,330,-184,440,-288,526),(-306,548,-300,578,-280,584),(-180,540,180,540,280,584),(300,578,306,548,288,526),(184,440,156,330,140,180),(128,92,92,44,0,44)])
    P();fill(c,BR[0],1,9);c.save();P();c.clip()
    path(c,[(40,30),(70,200,80,380,190,600),(330,600),(330,30)]);fill(c,BR[1],.9);path(c,[(110,30),(130,240,150,400,250,600),(330,600),(330,30)]);fill(c,BR[2],.55)
    path(c,[(-86,60),(-118,200,-130,380,-226,540),(-196,540),(-104,400,-88,200,-56,60)]);fill(c,BR[3],.85)
    for yy,w in((176,10),(200,6),(404,10),(428,6),(520,9)):q=(yy-44)/540;ww=150+150*max(0,q-.45)*1.9;brush(c,[(-ww,yy-6),(0,yy+16),(ww,yy-6)],w,BR[2],.9,1,1)
    c.restore();[moonface(c,(i-1)*98,304-abs(i-1)*8,37) for i in range(3)]
    for q in(-1,0,1):c.new_path();c.arc(q*36,28,24,0,2*pi);line(c,22);c.new_path();c.arc(q*36,28,24,0,2*pi);line(c,12,BR[1])
    if fing:
        for q,g in((-1,1),(1,1)):
            for i in range(4):
                X=q*(118+i*38);yy=560+i*4-abs(i-1.5)*3;brushF(c,[(X-q*10,yy+26),(X,yy-14*fing),(X+q*3,yy-64*fing),(X+q*5,yy-104*fing-(6 if i in(1,2) else -8))],25)
    c.restore();c.restore()
def brushF(c,Pp,w,k='c4d2d6',k2='7f939e'):
    brush(c,Pp,w+11,INK,1,.9,.62);brush(c,Pp,w,k,1,.9,.6);a=Pp[-2];b=Pp[-1];brush(c,[(a[0]-w*.3,a[1]),(a[0],a[1]-w*.16),(a[0]+w*.3,a[1])],4,k2,1);el(c,b[0],b[1]+w*.32,w*.20,w*.32);fill(c,'5e6a78',1,2)
def yoke(c,y=18):
    c.rectangle(600,y-46,720,74);fill(c,'5a3a2e',1,8);c.rectangle(600,y+4,720,24);fill(c,'38221e');[brush(c,[(620+i*90,y-24+i%3*8),(700+i*90,y-28+i%2*12)],4,INK,.5) for i in range(8)]
def belfry(c):
    vg(c,0,0,W,H,[(0,'16205a'),(.55,'5a7ac0'),(.8,'b8d0f0'),(1,'dcecfa')]);r=random.Random(4);[(el(c,r.uniform(640,1290),r.uniform(0,420),2.6,2.6),fill(c,'ffffff',.85)) for _ in range(50)]
    el(c,1130,190,58,58);fill(c,'fff8dc');glow(c,1130,190,330,'e8f0ff',.55);el(c,1112,176,11,9);fill(c,'e6dcb8',.8)
    path(c,[(600,700),(760,600),(900,680),(1060,580),(1330,700),(1330,1080),(600,1080)]);fill(c,'7a98d0');towns(c,760,.62,3);towns(c,860,.86,8)
    for q,x in((-1,640),(1,1280)):c.rectangle(x-(0 if q<0 else 62),0,62,H);fill(c,'48506e' if q<0 else '343a56',1,8);[brush(c,[(x-(0 if q<0 else 62),y),(x+(62 if q<0 else 0),y+4)],4,INK,.6,1,1) for y in range(60,1080,96)]
    c.rectangle(600,900,720,200);fill(c,'565e7e',1,8);path(c,[(600,900),(600,874),(760,862),(960,872),(1160,860),(1320,874),(1320,900)]);fill(c,'f2f8ff',1,6)
def towns(c,y,s,seed):
    r=random.Random(seed);x=640
    while x<1300:
        w=r.uniform(74,110)*s;h=r.uniform(60,96)*s;k=r.choice(('3f5a96','54509a','3a6a92','6a5494'));c.rectangle(x,y-h,w,h+60);fill(c,k,1,4);path(c,[(x-9*s,y-h),(x+w/2,y-h-52*s),(x+w+9*s,y-h)]);fill(c,'f4faff',1,4);c.rectangle(x+w*.36,y-h*.62,w*.26,h*.34);fill(c,'2a2f66' if r.random()<.7 else 'ffd676',1,3);x+=w+r.uniform(8,24)*s
def counter(c,x,y,s,v0,v1=None,q=1,red=0):
    """brass counting box; the last digits roll from v0 to v1"""
    v1=v0 if v1 is None else v1;c.save();c.translate(x,y);c.scale(s,s);rrect(c,-216,-92,432,206,26);fill(c,INK,.4);rrect(c,-222,-104,444,206,26);fill(c,BR[1],1,8);rrect(c,-208,-92,416,180,18);fill(c,BR[0],1,4)
    txt(c,'ASLEEP',0,-48,46,BR[2])
    for i,(a,b) in enumerate(zip(str(v0),str(v1))):
        X=-126+i*126;c.save();rrect(c,X-54,-34,108,112,12);fill(c,'141a34' if not red else '4a0e18',1,6);rrect(c,X-54,-34,108,112,12);c.clip();k='fff4d0' if not red else 'ffb0a0'
        if a==b:txt(c,b,X,60,104,k)
        else:w=ss(q,0,1);txt(c,a,X,60-124*w,104,k);txt(c,b,X,184-124*w,104,k)
        c.rectangle(X-54,18,108,4);fill(c,'000000',.55);c.restore()
    for q_ in(-1,1):el(c,q_*196,-70,8,8);fill(c,BR[3],1,3)
    c.restore()
def flakes(c,t,n=60,seed=3,v=1.):
    r=random.Random(seed)
    for i in range(n):z=r.random();x=640+(r.random()*680+t*(20+50*z)+12*sin(t*1.4+i))%680;y=(r.random()*H+t*(80+170*z)*v)%H;el(c,x,y,2.5+5*z,2.5+5*z);fill(c,'ffffff',.5+.45*z)
def ring(t,T,A=.30,f=1.25):
    """swing angle: every hit in T throws the bell to the other side"""
    a=0
    for i,s in enumerate(T):
        if t>=s:a=A*(1 if i%2 else -1)*cos((t-s)*2*pi*f)*math.exp(-(t-s)*.9)
    return a
# ---------- the keeper, his hand and lantern
def lantern(c,x,y,s,t,arm=1,p=KEE):
    a=.07*sin(t*2.3);c.save();c.translate(x,y);c.scale(s,s)
    if arm:grip(c,{**p,'cloth':(p['coat'][0],p['coat'][1],'a07850')},0,0,1.0,1)
    c.rotate(a);c.new_path();c.arc(0,64,56,pi,2*pi);line(c,16);c.new_path();c.arc(0,64,56,pi,2*pi);line(c,8,'c8ccd8')
    path(c,[(-60,78),(-30,44),(30,44),(60,78)]);fill(c,'46506a',1,6);vg(c,-52,80,104,132,[(0,'fff0b0'),(1,'ffb040')]);c.rectangle(-52,80,104,132);line(c,7);f=8*sin(t*13);path(c,[(0,102+f),(30,140,24,190,0,196),(-24,190,-30,140,0,102+f)]);fill(c,'ff8a28');path(c,[(0,136),(14,160,12,186,0,190),(-12,186,-14,160,0,136)]);fill(c,'fff8d0')
    for q in(-1,1):brush(c,[(q*26,82),(q*26,210)],6,'46506a',1,1,1)
    rrect(c,-66,208,132,30,8);fill(c,'46506a',1,6);c.restore();glow(c,x,y+140*s,560*s,'ffb850',.62+.05*sin(t*11))
def keeper(z=1.12,y=440,look=(0,0),look2=None,sw=.5,wide=0,brow=0,mouth=0,turn=0,smile=0,bg='belfry',bl_=5,lant=(1150,640,.95),tint=None,dz=.035,x=950,tilt=0,extra=None,v=.4):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.22) if look2 else 0;cam(c,1.0+dz*u,960,440);bgp(c,bg,bl_)
        if extra:extra(c,t,u,d)
        act(c,KEE,x,y,z,t,look=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look)),wide=wide*(g if look2 else 1),brow=brow*(g if look2 else 1),mouth=mouth*(g if look2 else 1),turn=turn,smile=smile*(1-g),tilt=tilt*(g if look2 else 1),bl=0 if wide>.5 else 1)
        if tint:dim(c,*tint)
        if lant:lantern(c,*lant,t)
        vig(c,v)
    return f
# ---------- 1: the bell counts
HT=[0.,.62,1.24]
def S_hook(c,t,u,d):
    if u<d*.60:
        a=ring(u+.02,HT,.27,.8);j=7*math.exp(-min([u-h for h in HT if u>=h])*9);cam(c,1.05+.03*u,960,430,0,j*sin(u*80));bgp(c,'belfry');zz(c,690,740,64,u+.9,3);zz(c,1130,760,58,u+.3,3);bell(c,960,30,.80,a,a*1.9+.12*sin(u*7));yoke(c)
        n=sum(u>=h for h in HT)-1;q=cl((u-HT[n])/.16);counter(c,960,606,1.02,208+n,209+n,q);flakes(c,u);vig(c,.3)
    else:
        v=u-d*.60;cam(c,1.0+.06*v,960,520);bgp(c,'village');[zz(c,x,y,s,v+i*.37,3) for i,(x,y,s) in enumerate(((700,560,54),(820,410,44),(1060,430,46),(1180,590,56),(905,730,64),(1110,770,60)))];glow(c,960,170,240,'ffd070',.55+.35*sin(v*9));flakes(c,t,70);vig(c,.35)
def vh(c,x,y,w,h,k,rf='f4faff'):
    c.rectangle(x-w/2,y-h,w,h);fill(c,k,1,7);c.rectangle(x+w*.18,y-h,w*.32,h);fill(c,INK,.22);path(c,[(x-w*.62,y-h+8),(x-w*.1,y-h-w*.55),(x+w*.1,y-h-w*.55),(x+w*.62,y-h+8),(x+w*.4,y-h+20),(x,y-h+10),(x-w*.4,y-h+22)]);fill(c,rf,1,7);path(c,[(x+w*.1,y-h-w*.55),(x+w*.62,y-h+8),(x+w*.2,y-h+6)]);fill(c,'a8c0e8',.8)
    for q in(-.24,.24):c.rectangle(x+q*w-w*.11,y-h*.7,w*.22,h*.34);fill(c,'1c2358',1,5);c.rectangle(x+q*w-w*.14,y-h*.36,w*.28,h*.07);fill(c,'f4faff',1,3)
def village(c):
    vg(c,0,0,W,H,[(0,'141c56'),(.5,'4a68b4'),(.52,'9ab8e6'),(1,'e6f2ff')]);r=random.Random(9);[(el(c,r.uniform(640,1290),r.uniform(0,380),2.6,2.6),fill(c,'ffffff',.85)) for _ in range(46)]
    path(c,[(600,470),(800,360),(960,440),(1130,340),(1330,470),(1330,560),(600,560)]);fill(c,'6a88c8')
    c.rectangle(890,170,140,400);fill(c,'5a628a',1,8);c.rectangle(970,170,60,400);fill(c,INK,.25);c.rectangle(906,120,108,100);fill(c,'ffd070',1,7);path(c,[(872,124),(960,-10),(1048,124)]);fill(c,'f4faff',1,8);path(c,[(960,-10),(1048,124),(980,124)]);fill(c,'a8c0e8');c.save();c.translate(960,128);c.scale(.13,.13);path(c,[(0,44),(-92,44,-128,92,-140,180),(-156,330,-184,440,-288,526),(-280,584),(280,584),(288,526),(184,440,156,330,140,180),(128,92,92,44,0,44)]);fill(c,BR[1],1,30);c.restore()
    for a in((800,560,130,90,'54509a'),(1120,560,140,100,'3a6a92'),(690,700,170,130,'8a4a6a'),(1220,720,170,130,'4a5aa0'),(890,860,200,150,'3f7a8a'),(1130,900,190,140,'7a5494')):vh(c,*a)
# ---------- 2-4
def S_count(c,t,u,d):
    k=.28;a=ring(u,[k],.2,.8);cam(c,1.25+.05*u,960,560,0,5*math.exp(-max(0,u-k)*9)*sin(u*80) if u>k else 0);bgp(c,'belfry',2);bell(c,960,-120,.94,a,a*1.8);counter(c,960,620,1.12,210,211,cl((u-k)/.18));flakes(c,t,30);vig(c,.4)
def S_212(c,t,u,d):
    k=VO['a3']-(t-u)+D['a3'][0]*.50
    if u<k+.95:
        H_=[.05,k];a=ring(u,H_,.30,.7);j=9*math.exp(-max(0,u-k)*7)*sin(u*90) if u>k else 0;q=cl((u-k)/.22);cam(c,lerp(1.12,1.34,ss(u,k-.1,k+.25))+.03*u,960,lerp(480,560,ss(u,k-.1,k+.25)),j,j);bgp(c,'belfry',2);dim(c,'100a40',.22);bell(c,960,-110,.90,a,a*1.9,fing=1);counter(c,960,582,1.12,211,212,q,red=u>k+.1);glow(c,960,582,460,'ff5040',.45*ss(u,k,k+.2));flakes(c,t,40);vig(c,.5)
    else:keeper(1.75,470,look=(0,.7),look2=(.0,.0),sw=.25,wide=1.,brow=-.9,mouth=.2,lant=None,tint=('100a40',.12),x=960,dz=.08)(c,t,u-k-.95,d-k-.95)
def handp(c,x,y,s,r,q=1,k='4a62a6'):
    """print of a very long hand in the snow"""
    c.save();c.translate(x,y);c.rotate(r);c.scale(s*q,s*.86);smooth(c,[(-34,10),(-36,-30),(0,-44),(36,-30),(34,14),(20,56),(-18,56)]);fill(c,k);path(c,[(-34,16),(-30,60,24,66,36,14),(28,50,-24,50,-34,16)]);fill(c,'ffffff',.7)
    for a,b,e,d in((-28,-30,-58,-132),(-10,-40,-18,-172),(12,-40,22,-176),(30,-28,60,-136),(34,6,92,-50)):brush(c,[(a,b),((a+e)/2+4,(b+d)/2),(e,d)],19,k,1,1,.75)
    c.restore()
def snowroad(c):
    vg(c,0,0,W,H,[(0,'141c56'),(.36,'5a7ac4'),(.38,'b4ccf0'),(1,'eef6ff')]);r=random.Random(5);[(el(c,r.uniform(640,1290),r.uniform(0,300),2.6,2.6),fill(c,'ffffff',.85)) for _ in range(36)]
    firs(c,430,'26346e',h=(120,220),seed=4,x0=560,x1=1360,edge='c8dcf8');c.rectangle(916,180,88,250);fill(c,'39406e',1,7);c.rectangle(928,140,64,62);fill(c,'ffd070',1,6);path(c,[(900,146),(960,50),(1020,146)]);fill(c,'f4faff',1,7);glow(c,960,170,230,'ffd070',.7)
    for a in((790,440,92,64,'54509a'),(1130,440,96,68,'3a6a92')):vh(c,*a)
    path(c,[(600,470),(800,440,1120,440,1330,470),(1330,1080),(600,1080)]);fill(c,'dceafc');path(c,[(930,450),(990,450),(1200,1080),(700,1080)]);fill(c,'c6daf6');brush(c,[(930,452),(850,700),(700,1080)],7,'9ab4e0',.8,1,1);brush(c,[(990,452),(1080,700),(1200,1080)],7,'9ab4e0',.8,1,1)
def S_prints(c,t,u,d):
    q=u/d;cam(c,1.0+.10*q,960,lerp(640,560,q));bgp(c,'snowroad');n=int(2+7*cl(u/(d*.62)))
    for i in range(min(9,n)):z=(1-i/9.6)**1.7;y=474+z*500;handp(c,960+(1 if i%2 else -1)*(12+118*z),y,.10+1.12*z,(.12 if i%2 else -.12),1 if i%2 else -1)
    glow(c,960,960,620,'ffb850',.32+.03*sin(t*12));flakes(c,t,60,v=.8);vig(c,.5)
# ---------- 5: the beds from above
def bedtop(c,p,t,wood,quilt,q2,pat,look=0,x=960):
    """bed seen from above; p None = empty"""
    vg(c,0,0,W,H,[(0,wood[0]),(1,wood[1])]);[brush(c,[(600,y),(1320,y+3)],5,INK,.4,1,1) for y in range(40,1080,120)]
    rrect(c,694,40,532,1100,40);fill(c,INK,.35);rrect(c,684,24,552,1100,40);fill(c,wood[2],1,9);rrect(c,712,62,496,1100,30);fill(c,'eaf0fa',1,6);rrect(c,756,92,408,250,70);fill(c,'ffffff',1,7);path(c,[(800,300),(960,330),(1120,300),(1100,322),(960,346),(820,322)]);fill(c,'b8c8e4')
    if p:act(c,p,x,268,.68,t,lid=1,bl=0,tilt=.10,smile=.6,mouth=.10*(1+sin(t*3)))
    else:path(c,[(880,190),(960,250),(1050,190),(1010,240),(960,266),(910,240)]);fill(c,'c6d4ec')
    b=4*sin(t*2.2) if p else 0;Y=430 if p else 470;path(c,[(700,Y+b),(840,Y-26+b,1080,Y-26+b,1220,Y+b),(1232,1120),(688,1120)]);fill(c,quilt,1,8);c.save();path(c,[(700,Y+b),(840,Y-26+b,1080,Y-26+b,1220,Y+b),(1232,1120),(688,1120)]);c.clip()
    for i in range(6):
        for j in range(7):
            if (i+j)%2:X,Z=700+i*90,Y+56+j*92+b;c.rectangle(X,Z,90,92);fill(c,q2,.9);el(c,X+45,Z+46,17,17);fill(c,pat)
    path(c,[(1080,Y-40),(1130,700,1130,900,1150,1120),(1240,1120),(1240,Y-40)]);fill(c,INK,.22);c.restore();path(c,[(700,Y+b),(840,Y-26+b,1080,Y-26+b,1220,Y+b),(1222,Y+58+b),(1080,Y+34+b,840,Y+34+b,698,Y+58+b)]);fill(c,'f6faff',1,7)
def beam(c,x,y,r,dk=.9):
    c.save();g=C.RadialGradient(x,y,r*.42,x,y,r);g.add_color_stop_rgba(0,.03,.04,.16,0);g.add_color_stop_rgba(1,.03,.04,.16,dk);c.set_source(g);c.rectangle(-200,-200,2400,1500);c.fill();c.restore();glow(c,x,y,r,'ffc060',.28)
def S_bed1(c,t,u,d):cam(c,1.06+.05*u,960,440);bedtop(c,OLD,t,('8a5a44','6a4034','a87048'),'d8506a','f0a0b0','fff0d0');zz(c,1090,230,64,u+.6);beam(c,lerp(840,985,ss(u,0,.4)),330,640,.8);vig(c,.4)
def S_bed2(c,t,u,d):cam(c,1.06+.05*u,960,440);bedtop(c,BIG,t,('4a6a7a','34505e','5a8494'),'2f8a7a','7ac8b0','ffe070');zz(c,1100,230,64,u+.4);beam(c,lerp(1120,955,ss(u,0,.35)),330,640,.8);vig(c,.4)
def S_bed3(c,t,u,d):cam(c,1.10+.08*u,960,400);bedtop(c,None,t,('5a5478','403a5c','746c98'),'8a86b8','b0acd6','e4e0ff');beam(c,960+60*sin(u*4),330,560,.93);vig(c,.6)
# ---------- 6: back up the tower
def tower(c):
    vg(c,0,0,W,H,[(0,'141838'),(.5,'3a4068'),(1,'565e86')]);r=random.Random(3)
    for j in range(17):
        for i in range(7):x=590+i*112+(j%2)*56;c.rectangle(x,j*66,108,62);fill(c,r.choice(('ffffff','141838','8a94c0')),.07);c.rectangle(x,j*66,112,66);line(c,3,INK,.35)
    path(c,[(1080,90),(1080,40,1180,40,1180,90),(1180,230),(1080,230)]);fill(c,'9ab8e6',1,9)
    for i in range(9):
        x=640+i*74;y=1010-i*92;c.rectangle(x,y,90,1100);fill(c,('7a82aa','6a7298')[i%2],1,6);c.rectangle(x,y,90,16);fill(c,'aab4d8',1,4)
    c.rectangle(600,-10,720,40);fill(c,'0a0c20')
def S_stairs(c,t,u,d):
    q=u/d;p=q*4.2;i=int(p);h=ss(p-i,0,1);x=lerp(800,1010,q);y=1010-(x-640)/74*92+6;cam(c,1.06+.06*u,960,lerp(560,440,q));bgp(c,'tower');fig(c,x,y,400,'7a5638','3a2c34',skin='d9a07c',hr='c8c2bc',hat='2f6f78',t=u*1.5,walk=.8);lx,ly=x+58,y-196;lantern(c,lx,ly,.42,t,arm=0);zz(c,960,150,70,t,2,ss(u,d*.45,d*.6));vig(c,.6)
def S_hear(c,t,u,d):
    keeper(1.45,480,look=(.2,.1),look2=(.3,-.9),sw=.35,wide=.8,brow=-.6,mouth=0,bg='tower',lant=None,x=950,tint=('100a40',.22),turn=.1,dz=.05,extra=lambda c,t,u,d:glow(c,760,860,760,'ffb850',.6))(c,t,u,d);[zz(c,x,y,s,t*1.1+o,2) for x,y,s,o in((1070,190,104,0),(690,180,84,.4))]
# ---------- 7: what sleeps inside the bell
def crea(c,x,y,s,op=0,rot=pi,t=0,br=0):
    """moon-pale long face; op 0 asleep - 1 wide open"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);sk,sd,s2='c4d2d6','8fa3ae','5e7080'
    P=lambda:smooth(c,[(-150,-60),(-160,40),(-128,150),(-70,218),(0,240),(70,218),(128,150),(160,40),(150,-60),(112,-150),(62,-200),(0,-216),(-62,-200),(-112,-150)],k=.62)
    for q in(-1,1):smooth(c,[(q*142,-30),(q*206,-74),(q*226,-20),(q*190,50),(q*150,50)]);fill(c,sd,1,7);smooth(c,[(q*160,-16),(q*198,-46),(q*206,-14),(q*170,26)]);fill(c,s2,.8)
    P();fill(c,sk,1,8);c.save();P();c.clip();path(c,[(60,-240),(110,-60,90,120,20,260),(260,260),(260,-240)]);fill(c,sd,.85);path(c,[(-170,120),(-90,210,90,210,170,120),(170,260),(-170,260)]);fill(c,s2,.35)
    for i in range(3):brush(c,[(-70,-150+i*24),(0,-164+i*24),(70,-150+i*24)],5,s2,.6)
    c.restore()
    for q in(-1,1):
        X,Y=q*70,-14;el(c,X,Y,62+16*op,58+20*op);fill(c,s2 if op<.05 else '27304a',.55+.35*op)
        if op<.98:
            el(c,X,Y,52,46);fill(c,sd if q<0 else '7c909c',1,5);brush(c,[(X-44,Y-12),(X,Y-24),(X+44,Y-12)],4,s2,.9);brush(c,[(X-54,Y+8),(X-26,Y+30),(X+26,Y+30),(X+54,Y+8)],10,INK,1,.4,.4);[brush(c,[(X-34+i*23,Y+24+(i in(1,2))*5),(X-40+i*27,Y+44+(i in(1,2))*5)],5,INK) for i in range(4)]
        if op>.02:
            h=50*op;el(c,X,Y,54,h);fill(c,'fff6cc',1,7);c.save();el(c,X,Y,54,h);c.clip();el(c,X,Y,52,48);line(c,9,'ffb030',.8);el(c,X,Y,7,8);fill(c,INK);c.restore();glow(c,X,Y,120,'ffd860',.5*op)
    for q in(-1,1):brush(c,[(q*13,66),(q*10,82),(q*15,92)],7,s2,1)
    m=br*13*(1-op);w=lerp(74,118,op);Pm=[(-w,132-26*op),(-w*.5,150),(0,156),(w*.5,150),(w,132-26*op)]
    if m>1:smooth(c,[(-30,150),(0,146),(30,150),(20,152+m*1.6),(-20,152+m*1.6)]);fill(c,'1a1224',1,5)
    if op>.05:
        h=30*op;G=lambda:smooth(c,[(-w,106),(-w*.55,136),(0,146),(w*.55,136),(w,106),(w*.6,140+h*.8),(0,150+h),(-w*.6,140+h*.8)],k=.6);G();fill(c,'d9d2b4',1,8);c.save();G();c.clip();[brush(c,[(i*17,90),(i*16,200)],4.5,INK,.9,1,1) for i in range(-8,9)];brush(c,[(-w,112),(-w*.5,138+h*.45),(0,147+h*.5),(w*.5,138+h*.45),(w,112)],5,INK,1,1,1);c.restore()
    else:brush(c,Pm,8,INK,1,.25,.25)
    [brush(c,[(q*w,120-26*op),(q*(w+9),134-26*op),(q*(w-2),146-26*op)],5,s2) for q in(-1,1)]
    c.restore()
def under(c):
    c.rectangle(0,0,W,H);fill(c,'101640');[path(c,[(600,y),(1320,y-10),(1320,y+90),(600,y+96)]) or fill(c,'4a3230' if i%2 else '3c2828',1,6) for i,y in enumerate(range(-20,1080,110))]
    el(c,970,434,350,350);fill(c,INK,.45);el(c,960,420,346,346);fill(c,BR[1],1,10);el(c,956,414,326,326);fill(c,BR[0],1,4);c.new_path();c.arc(956,414,312,pi*.85,pi*1.6);line(c,14,BR[3],.9);el(c,960,424,288,288);fill(c,BR[2],1,9)
    g=C.RadialGradient(960,430,40,960,430,284);[g.add_color_stop_rgba(o,*hx(k),1) for o,k in((0,'0a0714'),(.7,'1a1020'),(1,'4a2c1a'))];c.set_source(g);el(c,960,424,284,284);c.fill()
def rimhands(c,k=1,o=0):
    for a0 in(-.92,pi+.92):
        for i in range(4):
            a=a0+(i-1.5)*.155;f=lambda r_,b=0:(960+cos(a+b)*r_,424+sin(a+b)*r_);brushF(c,[f(215),f(272),f(322+4*sin(o+i)),f(362+(10 if i in(1,2) else -4))],30)
def body(c,t,br=0):
    """folded grey limbs round the face"""
    c.save();el(c,960,424,284,284);c.clip();s=1+.018*br
    c.translate(960,430);c.scale(s,s);c.translate(-960,-430)
    for r_,a0,w,k in((214,.2,92,'46566a'),(196,2.2,84,'54657a'),(206,4.1,88,'3c4a5e')):
        for ww,kk,rr,aa in((w+16,INK,r_,1),(w,k,r_,1),(9,'9fb4c0',r_-w*.28,.5)):c.new_path();c.arc(960,430,rr,a0,a0+2.0);line(c,ww,kk,aa)
    c.restore()
def S_look(c,t,u,d):
    keeper(1.3,520,look=(0,.0),look2=(.0,-1.5),sw=.05,wide=1.,brow=-1.,mouth=.12,lant=(1160,760,.9),x=950,tint=('100a40',.25),dz=.10,tilt=0)(c,t,u,d);c.save();c.translate(960,-10);path(c,[(-330,-10),(-330,84),(-120,128,120,128,330,84),(330,-10)]);fill(c,BR[1],1,9);path(c,[(-330,84),(-120,128,120,128,330,84),(330,60),(120,100,-120,100,-330,60)]);fill(c,BR[3],.8);c.restore();vig(c,.3)
def S_in(z=1.0,mist=1,close=0):
    def f(c,t,u,d):
        b=.5+.5*sin(t*2*pi/1.5) if mist else 0;cam(c,z+(.10 if not close else .05)*u,960,430 if not close else 424);bgp(c,'under');body(c,t,b);crea(c,960,430,.86,0,pi+.04*sin(t*1.1)*mist,t,b);rimhands(c,1,t)
        if mist:
            for i in range(3):q=((t/1.5+.5+i*.12)%1);el(c,960+(i-1)*46*q,300-120*q,26+60*q,20+44*q);fill(c,'dcecff',.22*(1-q))
            zz(c,1040,330,84,t*1.2,2)
        dim(c,'100a40',.10 if mist else .20);glow(c,820,900,760,'ffb850',.34+.03*sin(t*12));vig(c,.6 if mist else .85)
    return f
def S_ring(c,t,u,d):
    k=VO['a9']-(t-u)+D['a9'][0]*.62;a=ring(u,[k],.34,.8);j=12*math.exp(-max(0,u-k)*7)*sin(u*90) if u>k else 0;q=cl((u-k)/.2)
    cam(c,1.18+.10*ss(u,k,k+.2),960,560,j,j);bgp(c,'belfry',2);dim(c,'100a40',.35);bell(c,960,-70,.94,a,a*1.9,fing=1);counter(c,960,640,1.14,212,211,q,red=u<k+.1);glow(c,960,640,420,'ffd070',.5*ss(u,k,k+.2));flakes(c,t,30);vig(c,.55)
def S_end(c,t,u,d):
    k=VO['a9b']-(t-u);o=ss(u,k+.30,k+.44);r=pi*(1-ss(u,k+.62,k+1.25));e=EN['a9b']-(t-u);z=1.18+.05*u+.22*ss(u,e,d)
    cam(c,z,960,lerp(424,520,ss(u,e+.05,e+.5)),3*sin(t*50)*ss(u,e,e+.3));bgp(c,'under');body(c,t);crea(c,960,430,.92+.08*o,o,r,t);rimhands(c,1,0);dim(c,'100a40',.18+.02*o);glow(c,960,900,700,'ffb850',.30);vig(c,.75)
    a=ss(u,e+.34,e+.46)
    if a>0:
        c.save();c.identity_matrix();vg(c,0,1250,OW,700,[(0,'0a0a2c',0),(.18,'0a0a2c',.94*a),(1,'0a0a2c',a)]);txt(c,'RUN',540,1490,190,'ffffff',a=a);txt(c,'or HIDE?',540,1640,140,'ffd070',a=ss(u,e+.50,e+.66));c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B'):M.__dict__[k]=v
SH=[(S_hook,[(0,'a1')],.10),(keeper(look=(0,.05),wide=.35,brow=.2,smile=.4,lant=(1150,650,.95)),[(.03,'a2')],.08),(S_count,[(.03,'a2b')],.15),(S_212,[(.05,'a3')],.45),(S_prints,[(.05,'a4')],.22),
(S_bed1,[(.03,'a5')],.05),(S_bed2,[(.03,'a5b')],.14),(S_bed3,[(.08,'a5c')],.30),(S_stairs,[(.03,'a6')],-1.15),(S_hear,[],1.35),(S_look,[(.08,'a7')],.16),(S_in(),[(.08,'a7b')],1.1),(S_in(1.3,0,1),[(.10,'a8')],.75),(S_ring,[(.05,'a9')],.45),(S_end,[(.10,'a9b')],1.9)]
M.build(SH)
if __name__=='__main__':M.main()
