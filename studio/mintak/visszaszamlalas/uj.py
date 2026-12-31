"""Álló Short: Éjfélkor KÖTELEZŐ becsukni a szemed (2026-12-31 20:00, próba 4. rész). python3 uj.py info | t 0 9 .6 t.jpg | x t.jpg SNITT:mp ... | full
Mappa: hosszu, hangosbemondo, tukrok (uj.py -> tuk.py), majd ezek. Hang: hangok.py, tomeg.py (a tömeg), uj.py info, aud_uj.py"""
import os;os.environ['ALLO']='1'
from tuk import *
import tuk,cast,film as M
D['a3'][1]='– mondta a tömeg.'
_hb=cast.hair
def hair(c,p,front=1,sway=0,rim=None):
    if p['hair']=='muff':   # long hair with white earmuffs
        _hb(c,{**p,'hair':'long'},front,sway,rim)
        if front:
            smooth(c,[(-146,-60),(-140,-170),(-70,-246),(0,-258),(70,-246),(140,-170),(146,-60)],close=False);line(c,26,INK);smooth(c,[(-146,-60),(-140,-170),(-70,-246),(0,-258),(70,-246),(140,-170),(146,-60)],close=False);line(c,17,'f0e8f4')
            for q in(-1,1):
                for a in range(9):el(c,q*146+34*cos(a*.7),-6+48*sin(a*.7),17,17);line(c,8,INK)
                for a in range(9):el(c,q*146+34*cos(a*.7),-6+48*sin(a*.7),17,17);fill(c,'fbf6ff' if q<0 else 'c8bcdc')
                el(c,q*146,-6,38,52);fill(c,'fbf6ff' if q<0 else 'c8bcdc');brush(c,[(q*146-16,-30),(q*146-4,-8),(q*146-14,20)],4,'a89cc4',.7)
        return
    _hb(c,p,front,sway,rim)
cast.hair=hair
DAN=dict(skin=('e8b892','b27c66','80504a'),iris='3a6a8a',hair='curly',hk='3a2620',hl='7a5038',hs='20141a',cloth=('4a7ab4','2a4a7c','86b0e0'),coat=('f4e6c8','b8a08c'),jaw=.96,cw=.97,neck=1.0,sw=.92)
LIL=dict(skin=('f4ccb4','c08c84','8c5a5c'),iris='5a7a3a',hair='muff',hk='8a4e2c',hl='d08c50',hs='54301f',cloth=('f4eef8','b0a4c8','ffffff'),coat=('ffffff','c4b8d8'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='c04c50')
RED=('d8342e','8e1c26','ff7a5c')
def kn(c,x,y,w,r=0):
    """one knot"""
    c.save();c.translate(x,y);c.rotate(r);c.scale(w/40,w/40)
    smooth(c,[(-36,-14),(-20,-26),(10,-26),(36,-16),(42,4),(30,22),(0,28),(-30,22),(-42,4)]);fill(c,RED[0],1,5);c.save();smooth(c,[(-36,-14),(-20,-26),(10,-26),(36,-16),(42,4),(30,22),(0,28),(-30,22),(-42,4)]);c.clip();c.rectangle(12,-40,60,90);fill(c,RED[1]);c.restore()
    brush(c,[(-32,12),(-6,-4),(24,-22)],5,INK,.9);brush(c,[(-20,22),(6,8),(36,-6)],5,INK,.8);brush(c,[(-26,-8),(-8,-16),(10,-20)],6,RED[2],.8);c.restore()
def tail(c,x,y0,y1,w,t,n,ph=0,seed=1):
    """hanging scarf end, knotted all the way"""
    r=random.Random(seed);X=lambda y:x+10*sin(y*.012+ph)+3*sin(t*1.6+y*.01)
    P=[(X(y),y) for y in np.linspace(y0,y1,14)];L=[(a-w*.42,b) for a,b in P]+[(a+w*.42,b) for a,b in P[::-1]];path(c,L);fill(c,RED[0],1,5);path(c,[(a+w*.08,b) for a,b in P]+[(a+w*.42,b) for a,b in P[::-1]]);fill(c,RED[1])
    for i in range(n):y=lerp(y0+w*.5,y1-w*.4,i/max(1,n-1));kn(c,X(y),y,w*.62,r.uniform(-.25,.25))
def scarf(c,x,y,s,t):
    c.save();c.translate(x,y+1.6*sin(t*1.7));c.scale(s,s);tail(c,-54,300,1300,74,t,17,0,2);tail(c,40,310,1300,74,t+1,17,1.6,3)
    P=[(-128,206),(-60,250),(0,262),(60,250),(128,206),(150,262),(110,322),(0,350),(-110,322),(-150,262)];smooth(c,P);fill(c,RED[0],1,5);c.save();smooth(c,P);c.clip();c.rectangle(30,180,200,200);fill(c,RED[1]);[brush(c,[(-120+i*40,230),(-100+i*36,280),(-96+i*34,330)],4,INK,.5) for i in range(7)];c.restore();[kn(c,X,Y,34,R_) for X,Y,R_ in((-96,276,.5),(-34,308,.1),(34,306,-.1),(98,272,-.5))];c.restore()
def ext_(c,p,x,y,s):
    w=436*p.get('sw',1)*s;y+=736*s;c.rectangle(x-w,y,2*w,1300-y);fill(c,p['cloth'][0],1,5*s);c.rectangle(x+60*s,y,w-60*s,1300-y);fill(c,p['cloth'][1])
def seam(c,p,x,y,s):
    w=425*p.get('sw',1)*s;y+=728*s;c.rectangle(x-w,y,w+60*s,50*s);fill(c,p['cloth'][0]);c.rectangle(x+60*s,y,w-60*s,50*s);fill(c,p['cloth'][1])
def dani(c,x,y,s,t,**k):ext_(c,DAN,x,y,s);act(c,DAN,x,y,s,t,**k);seam(c,DAN,x,y,s)
def lili(c,x,y,s,t,**k):ext_(c,LIL,x,y,s);act(c,LIL,x,y,s,t,**k);seam(c,LIL,x,y,s);scarf(c,x,y,s,t)
def drop(c,x,y,s,t,sp=.55):
    for q,o in((-1,0),(1,.45)):
        v=((t*sp+o)%1);X=x+q*50*s;e=y+(34+96*v)*s;brush(c,[(X,y+18*s),(X-q*3*s,(y+18*s+e)/2),(X,e)],7*s,'e6f6ff',.6,.4,1);el(c,X,e,6*s,9*s);fill(c,'f4fcff',.95,2)
# ---------- the crowd
r_=random.Random(12);SK=[('eec4a4','b88a78','82585a'),('dba880','a87458','7f4e44'),('c89470','946450','68443e'),('f4d0ba','c0948c','8a6064'),('a8744e','7a5040','543430')]
CO=[('c8702c','8a4420','f0a060'),('3a7a6a','245048','6aaa98'),('6a4a9a','443070','9a7aca'),('d0a030','946c20','f4d070'),('8a3a5a','5c2440','c06a8a'),('3a6a9a','24466c','6a9aca'),('5a6a3a','3c4828','8a9a60'),('a83a30','70242a','d86a58')]
HR=[('3a2620','74503c','221410'),('8a5a2c','c89050','5c3a1c'),('1c1822','4a4254','0e0c14'),('c49a5a','f0d08c','8a6638'),('8a3a24','c86a44','5a2214'),('b8b4bc','e8e4ec','807c88')]
CAPS=[('c8443a','8c2a2c','5c181c'),('3a6a8a','264862','183044'),('e0b040','a47a28','6c4c14'),('5a4a7a','3c3056','241c38')]
PP=[]
for i,h in enumerate(['short','long','ball','bun','cap','long','slick','longcap','curly','cap','bun','short','longcap','old']):
    f=h in('long','bun','longcap');k=HR[(i*5+1)%6] if h!='old' else HR[5];PP.append(dict(skin=SK[(i*3)%5],iris='4a3a2a',hair=h,hk=k[0],hl=k[1],hs=k[2],cap=CAPS[i%4],cloth=CO[i%8],coat=(CO[i%8][2],CO[i%8][0]),fem=int(f),jaw=.88 if f else 1.,cw=.95 if f else 1.,neck=.82 if f else 1.08,sw=.8 if f else 1.,lip='b05058',age=1 if h=='old' or i==10 else 0,glas=int(i in(6,10)),muf=CO[(i+3)%8]))
def one(c,i,x,y,s,t,**k):
    p=PP[i%14];act(c,p,x,y,s,t,**k);a=p['muf'];c.save();c.translate(x,y+1.6*sin(t*1.7+k.get('o',0)));c.scale(s,s);P=[(-112,212),(0,262),(112,212),(134,268),(80,326),(0,340),(-80,326),(-134,268)];smooth(c,P);fill(c,a[0],1,5);c.save();smooth(c,P);c.clip();c.rectangle(26,180,200,200);fill(c,a[1]);[brush(c,[(-90+j*45,240),(-84+j*42,330)],4,INK,.45,1,1) for j in range(5)];c.restore();c.restore()
ST=dict(c=dict(lid=1,smile=1.1,brow=-.1),m=dict(lid=1,mouth=.35),s=dict(lid=1,mouth=1.0,brow=-.1),n=dict(lid=1,smile=0),l=dict(look=(-.9,.1),wide=.6,brow=0),o=dict(look=(0,.05),wide=.6,brow=0),r=dict(look=(.9,.1),wide=.6,brow=0))
_S={}
def spr(i,st):
    if (i,st) not in _S:_S[i,st]=layer(lambda c:one(c,i,450,270,1,0,bl=0,**ST[st]),900,1070)
    return _S[i,st]
def put_(c,i,st,x,y,s):c.save();c.translate(x,y);c.scale(s,s);c.set_source_surface(spr(i%14,st),-450,-270);c.paint();c.restore()
R1=[(268,.26),(330,.31),(404,.37),(494,.45),(604,.54)]
def crowd(c,t,st,rows=R1,hole=None,seed=0,shade=1):
    """rows of people, all swaying in the same rhythm. st(row, x, number) -> state"""
    for j,(y,s) in enumerate(rows):
        g=s*330;n=int(760/g)+2;b=5*s*abs(sin(t*2.6))
        for i in range(-n//2,n//2+2):
            x=960+(i+.5*(j%2))*g
            if not 560<x<1360 or (hole and hole(j,x)):continue
            k=(i*5+j*3+seed)%14
            if j==len(rows)-1:p=PP[k];c.rectangle(x-400*s*p['sw'],y+700*s,800*s*p['sw'],600);fill(c,p['cloth'][1])
            put_(c,k,st(j,x,k),x,y-b+((i*37+j*11)%7-3)*s*5,s)
        if shade and j<len(rows)-1:c.rectangle(0,0,W,H);fill(c,'2a1a5a',.10)
def mst(k,t):
    e=tk(k,t);return 's' if e>.42 else 'm' if e>.1 else 'c'
# ---------- the square, fireworks, clock
def gable(c,x,y,w,h,k,seed):
    r=random.Random(seed);c.rectangle(x-w/2,y-h,w,h+40);fill(c,k,1,6);c.rectangle(x+w*.18,y-h,w*.32,h+40);fill(c,'140c30',.35);path(c,[(x-w*.58,y-h),(x,y-h-w*.55),(x+w*.58,y-h)]);fill(c,'e4e4fa',1,6);path(c,[(x-w*.46,y-h+4),(x,y-h-w*.38),(x+w*.46,y-h+4)]);fill(c,k,1,4)
    for a in(-.26,.12):
        for b in range(3):
            l=r.random()<.75;c.rectangle(x+a*w,y-h+24+b*78,w*.2,48);fill(c,'ffd070' if l else '3a3468',1,4);c.new_path();c.move_to(x+(a+.1)*w,y-h+24+b*78);c.line_to(x+(a+.1)*w,y-h+72+b*78);line(c,3)
            if l:glow(c,x+(a+.1)*w,y-h+48+b*78,70,'ffc050',.35)
def dial(c,x,y,r,T,sec=1):
    glow(c,x,y,r*2.4,'ffe0a0',.55);el(c,x,y,r*1.12,r*1.12);fill(c,'6a4a2a',1,max(4,r*.05));el(c,x,y,r,r);fill(c,'fff4d4',1,max(3,r*.035))
    for i in range(12):
        a=i*pi/6;q=.76 if i%3==0 else .84;c.new_path();c.move_to(x+r*q*sin(a),y-r*q*cos(a));c.line_to(x+r*.93*sin(a),y-r*.93*cos(a));line(c,r*(.075 if i%3==0 else .035))
    for a,l,w in((T/43200*2*pi,.48,.10),(T/3600*2*pi,.74,.07)):c.new_path();c.move_to(x-r*.12*sin(a),y+r*.12*cos(a));c.line_to(x+r*l*sin(a),y-r*l*cos(a));line(c,r*w)
    if sec:a=T/60*2*pi;c.new_path();c.move_to(x-r*.2*sin(a),y+r*.2*cos(a));c.line_to(x+r*.86*sin(a),y-r*.86*cos(a));line(c,r*.032,'d8342e')
    el(c,x,y,r*.08,r*.08);fill(c,'d8342e',1,3)
TX,TY=960,150
def ter(c):
    vg(c,0,0,W,H,[(0,'141038'),(.35,'3a2470'),(.6,'8a4a80'),(1,'2a1a48')]);r=random.Random(8)
    for i in range(120):el(c,r.uniform(0,W),r.uniform(0,340),1.6,1.6);fill(c,'e8e4ff',r.uniform(.3,.9))
    glow(c,960,420,760,'ffb060',.5)
    for i,(x,w,h,k) in enumerate(((430,170,280,'5a3a7a'),(600,160,210,'a85a6a'),(752,150,262,'4a6a9a'),(1168,150,250,'9a4a5a'),(1322,160,216,'5a5a9a'),(1490,170,290,'7a4a7a'))):gable(c,x,430,w,h,k,i)
    c.rectangle(858,20,204,460);fill(c,'6a4a80',1,7);c.rectangle(990,20,72,460);fill(c,'44305e');c.rectangle(842,262,236,20);fill(c,'e4e4fa',1,5);path(c,[(836,24),(960,-130),(1084,24)]);fill(c,'e4e4fa',1,7);c.rectangle(0,430,W,660);fill(c,'2a1c4c')
def lights(c,t):
    for q in(0,1):
        P=[(640+i*32,(222 if q else 40)+34*sin((i/21)*pi*2+q*2)+18*sin(i/21*pi)) for i in range(22)];brush(c,P,4,INK,.9,1,1)
        for i,(x,y) in enumerate(P[::2]):k=('ffd24a','ff6a5a','6ae0d0','c08aff')[i%4];on=.6+.4*sin(t*4+i*1.7);glow(c,x,y+9,34,k,.7*on);el(c,x,y+9,6,8);fill(c,k,1,2)
FC=['ffd24a','ff6a5a','6ae8e0','c890ff','a0f070','ffffff']
def fw(c,x,y,u,k,R=170,seed=1,n=26):
    """one burst; u = 0..1.5 s, run it backwards for the way back"""
    if not 0<u<1.6:return
    r=random.Random(seed);a=1-ss(u,.7,1.6);e=1-math.exp(-3.4*u);glow(c,x,y,R*1.7,k,.65*math.exp(-u*3)+.18*a)
    for i in range(n):
        g=2*pi*i/n+r.uniform(-.08,.08);q=R*r.uniform(.78,1.06)
        for m,(b,w,kk) in enumerate(((1,5.5,k),(.62,4,'fff4d8'))):
            z=q*e*b;z0=q*b*(1-math.exp(-3.4*max(0,u-.17)));dy=60*u*u;brush(c,[(x+z0*cos(g),y+z0*sin(g)+dy*.8),(x+(z+z0)/2*cos(g),y+(z+z0)/2*sin(g)+dy*.9),(x+z*cos(g),y+z*sin(g)+dy)],w*1.6,kk,a,.1,1);el(c,x+z*cos(g),y+z*sin(g)+dy,w*.9,w*.9);fill(c,'ffffff',a)
def rocket(c,x,y0,y1,q,k):
    """q 0..1 way up"""
    y=lerp(y0,y1,q);L=[(x+7*sin((y+j*26)*.05),y+j*26) for j in range(8)];brush(c,L,16,k,.75,1,.05);glow(c,x,y,70,k,.9);el(c,x,y,8,12);fill(c,'ffffff')
SHOW=[(740,150,0,0),(1180,120,.9,1),(860,60,1.7,2),(1100,200,2.5,3),(720,230,3.2,4)]
def show(c,t,P=3.9,R=150,rev=0):
    for x,y,o,k in SHOW:
        u=(t+o)%P;u=1.6-u if rev else u;fw(c,x,y,u,FC[k],R,k+1)
def flash(c,t,a=.13):
    b=int(t/.85);q=(t/.85)%1;dim(c,FC[b%5],a*math.exp(-q*3))
def big(c,s,u,k='ffd24a',y=250,z=300,a=1,pop=.45):
    b=1+pop*math.exp(-max(0,u)*11);c.save();c.translate(960,y);c.scale(b,b);F_(c);c.set_font_size(z);e=c.text_extents(s);c.move_to(-e[4]/2,z*.35);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*INK,a);c.set_line_width(34);c.stroke_preserve();c.set_source_rgba(1,1,1,a);c.set_line_width(12);c.stroke_preserve();col(c,k,a);c.fill();c.restore()
def backd(c,x,y,s,t):
    back(c,DAN,x,y,s,t);c.save();c.translate(x,y+1.5*sin(t*1.7));c.scale(s,s);r=random.Random(6);Q=[(r.uniform(-1,1),r.uniform(-1,1)) for _ in range(150)];Q=sorted([(a*128,-70+b*165) for a,b in Q if a*a+b*b<1]+[(128*cos(a),-70+165*sin(a)) for a in np.arange(0,2*pi,.3)],key=lambda p:-p[1])
    for a,b in Q:el(c,a,b,34,32);fill(c,DAN['hk'] if a<36 else DAN['hs'],1,4)
    for a,b in Q[::3]:brush(c,[(a-15,b+5),(a,b-10),(a+15,b+4)],4,DAN['hl'],.75 if a<36 else .3)
    c.restore()
def puff(c,x,y,t,a=.3,o=0):
    q=(t*.55+o)%1;el(c,x+46*q,y-26*q,14+40*q,10+26*q);fill(c,'ffffff',a*(1-q))
# ---------- shots
def tableau(c,t,eye,T,neigh='c',st=None,lid=0,lm=0,wide=.7,brow=-.7,z=1.06,mouth=0):
    """the picture the film starts and ends with"""
    cam(c,z,960,430);bgp(c,'ter');dial(c,TX,TY-30,92,T);show(c,t);lights(c,t);snow(c,t,60,3,.8)
    crowd(c,t,st or (lambda j,x,k:'c'),hole=lambda j,x:j>2 and 780<x<1240)
    lili(c,1112,480,.66,t,lid=1,smile=1.0*(1-min(1,lm*3)),mouth=lm,bl=0,tilt=.04,look=(0,0));dani(c,866,410,.80,t,look=eye,wide=wide,brow=brow,lid=lid,bl=0,mouth=mouth,turn=eye[0]*.25);puff(c,890,520,t)
def S_hook(c,t,u,d):
    x=lerp(0,-1,ss(u,.1,.3))+2*ss(u,.8,1.0)-1*ss(u,1.6,1.8);f=lambda j,x_,k:'o' if (k%4==1 and u<.45) or (k%4==2 and u<.95) else 'c'
    tableau(c,t,(x,0),-13+u,st=f,z=1.06+.05*u);flash(c,t);vig(c,.4)
RW=[(300,.15),(340,.18),(388,.215),(444,.255),(512,.30),(594,.36),(694,.43)]
def S_wide(c,t,u,d):
    cam(c,1.02+.07*u,960,430);bgp(c,'ter');dial(c,TX,TY-30,92,-10+u);show(c,t+.6);lights(c,t);crowd(c,t,lambda j,x,k:'c',RW,seed=4);snow(c,t,110,3,.9);flash(c,t);vig(c,.45)
def S_c3(c,t,u,d):
    k='ka';cam(c,1.05+.05*u,960,460);bgp(c,'ter',5);show(c,t);m=tk(k,t)
    for i,x,y,s in((1,790,520,.72),(6,1130,510,.74),(2,960,560,.80)):one(c,i,x,y-10*m,s,t,lid=1,bl=0,mouth=m,smile=0,o=i)
    big(c,'3',t-VO[k],y=170,z=280);flash(c,t);vig(c,.4)
def S_c2(c,t,u,d):
    k='kb';cam(c,1.05+.05*u,960,460);bgp(c,'ter',6);show(c,t);m=tk(k,t);one(c,10,960,500-10*m,1.12,t,lid=1,bl=0,mouth=m);big(c,'2',t-VO[k],y=130,z=250);flash(c,t);vig(c,.4)
def S_c1(c,t,u,d):
    k='kc';cam(c,1.05+.05*u,960,460);bgp(c,'ter',3);m=tk(k,t);show(c,t)
    for i,x,y,s in((8,800,470,.86),(5,1130,500,.80)):one(c,i,x,y-10*m,s,t,lid=1,bl=0,mouth=m,o=i)
    big(c,'1',t-VO[k],y=130,z=250);flash(c,t);vig(c,.4)
def S_c0(c,t,u,d):
    k='kd';cam(c,1.02+.05*u,960,430);bgp(c,'ter');dial(c,TX,TY-30,92,0);[fw(c,x,y,u*1.0+.05-o,FC[i],R,i+3) for i,(x,y,R,o) in enumerate(((760,150,240,0),(1170,130,240,.08),(960,60,260,.16),(700,40,200,.3),(1230,260,190,.36)))];crowd(c,t,lambda j,x,n:mst(k,t),RW[2:],seed=2);big(c,'0',t-VO[k],y=250,z=340);dim(c,'ffffff',.55*math.exp(-u*6));vig(c,.3)
def S_eye(c,t,u,d):
    """his open eye, the rockets reflected in it"""
    cam(c,1.02+.08*u,960,430);s0,s1,s2=DAN['skin'];c.rectangle(0,0,W,H);fill(c,s0);smooth(c,[(1090,-40),(1130,200),(1240,420),(1180,700),(1300,1100),(1500,1100),(1500,-40)]);fill(c,s1)
    smooth(c,[(610,400),(760,250),(960,210),(1160,260),(1310,420),(1200,640),(960,700),(720,620)]);fill(c,s1,.55)
    P=[(630,190),(740,96),(920,56),(1120,80),(1290,170),(1120,138),(920,124),(750,160)];smooth(c,P);fill(c,DAN['hk'],1,8)
    for q in range(17):a=q/16;X=lerp(660,1230,a);Y=165-100*sin(a*pi*.9+.1);brush(c,[(X-10,Y+38),(X+14,Y+8),(X+52,Y-10)],9,DAN['hl'] if q%3==0 else DAN['hs'],.8)
    b=8*ss(u,.15,.4);P=[(660,470),(760,340-b),(950,276-b),(1130,330-b),(1270,470),(1130,580),(950,612),(780,576)];smooth(c,P);fill(c,'f4eef0',1,10);c.save();smooth(c,P);c.clip();x,y=960+14*sin(u*2.4),438;el(c,x,y,158,160);fill(c,DAN['iris'],1,9)
    for i in range(40):a=i*2*pi/40;brush(c,[(x+82*cos(a),y+82*sin(a)),(x+146*cos(a),y+146*sin(a))],7,'8ac8e8' if i%2 else '1c3c58',.7)
    el(c,x,y,86,88);fill(c,'0a0814');c.save();el(c,x,y,156,158);c.clip();[fw(c,x+a,y+b_,(u+o)%1.5,FC[k],R,k+2,18) for a,b_,o,k,R in((-46,-40,.15,0,78),(52,-10,.75,1,70),(0,44,1.2,2,60))];c.restore();el(c,x-66,y-78,26,28);fill(c,'ffffff',.95)
    path(c,[(600,200),(1320,200),(1320,360),(1130,350),(950,304),(760,366),(600,470)]);fill(c,s2,.55);c.restore()
    brush(c,[(646,478),(760,336-b),(950,270-b),(1130,326-b),(1290,484)],30,INK,1,.3,.4);brush(c,[(690,520),(800,592),(950,622),(1120,592),(1240,506)],9,s2,1);brush(c,[(690,360),(820,240),(960,206),(1120,236),(1260,370)],10,s2,.8)
    for i in range(9):a=i/8;X=lerp(700,1262,a);Y=lerp(420,440,a)-150*sin(a*pi*.96+.05)-b;brush(c,[(X,Y+8),(X+(a-.5)*46,Y-26),(X+(a-.5)*100,Y-46)],11,INK,1,1,.1)
    flash(c,t,.16);vig(c,.35)
def sky_(c):
    vg(c,0,0,W,H,[(0,'100c30'),(.5,'34206c'),(.85,'8a4a80'),(1,'c87870')]);r=random.Random(5)
    for i in range(170):el(c,r.uniform(0,W),r.uniform(0,700),1.8,1.8);fill(c,'e8e4ff',r.uniform(.3,.9))
    for i,(x,w,h) in enumerate(((640,170,120),(800,150,190),(1130,160,170),(1290,170,110))):gable(c,x,820,w,h,'34265e',i)
def S_fire(c,t,u,d):
    cam(c,1.04+.04*u,960,430);bgp(c,'sky_')
    for i,(x,y,o,R) in enumerate(((800,250,.35,230),(1130,170,.75,220),(930,130,1.25,260),(1170,400,1.6,170),(740,470,1.9,170))):
        if u<o:rocket(c,x,900,y,ss(u,o-.55,o),FC[i]) if u>o-.55 else None
        else:fw(c,x,y,u-o,FC[i],R,i+1,32)
    backd(c,960,830,.62,t);snow(c,t,50,3,.8);flash(c,t,.10);vig(c,.35)
def S_m1(c,t,u,d):
    """everybody goes on counting"""
    k='ke';on=ss(t,VO[k]+.25,VO[k]+.5);cam(c,1.06+.04*u,960,430);bgp(c,'ter');dial(c,TX,TY-30,92,-(t-VO[k]));lights(c,t);crowd(c,t,lambda j,x,n:mst(k,t),hole=lambda j,x:j>2 and 780<x<1240,seed=0);lili(c,1112,480,.66,t,lid=1,mouth=tk(k,t),bl=0)
    dani(c,866,430,.80,t,look=(lerp(0,.95,on),lerp(-.8,.0,on)),smile=1.1*(1-on),wide=.9*on,brow=lerp(-.1,-.9,on),bl=0,turn=.25*on);snow(c,t,60,3,.8);big(c,'−1',t-VO[k],'8ae8ff',y=170,z=280) if t>VO[k]-.03 else None;dim(c,'10205a',.16);vig(c,.5)
def S_dan2(c,t,u,d):
    q=ss(u,.05,.25)-2*ss(u,.55,.8);cam(c,1.04+.06*u,960,430);bgp(c,'ter',5);crowd(c,t,lambda j,x,k:'c',R1[:4],seed=7);dani(c,960,440,1.05,t,look=(q,0),turn=.4*q,wide=1.,brow=-1.,mouth=.15,bl=0);puff(c,1000,580,t*1.5,.45);dim(c,'10205a',.16);vig(c,.5)
def S_m2(c,t,u,d):
    k='kf';cam(c,1.05+.09*u,960,440);bgp(c,'ter',6);m=tk(k,t);[one(c,i,x,y-8*m,s,t,lid=1,bl=0,mouth=m,o=i) for i,x,y,s in((3,760,470,.62),(11,1170,470,.64),(13,960,520,1.0))];big(c,'−2',t-VO[k],'8ae8ff',y=140,z=260);dim(c,'10205a',.18);vig(c,.55)
def S_fall(c,t,u,d):
    """bursts shrink back into rockets, and the rockets sink"""
    cam(c,1.08-.02*u,960,430);bgp(c,'sky_')
    for i,(x,y,o,R) in enumerate(((800,250,.75,230),(1130,170,1.05,220),(950,330,.45,200),(1190,430,1.35,170),(730,110,1.5,190))):
        v=o-u
        if v>0:fw(c,x,y,min(1.3,v*1.5+.02),FC[i],R,i+1,32)
        else:rocket(c,x,y,1000,ss(-v,-.1,.9),FC[i]) if v>-1 else None
    backd(c,960,830,.62,t);snow(c,-t,70,3,1.);dim(c,'10205a',.14);vig(c,.45)
def S_clk(c,t,u,d):
    cam(c,1.02+.06*u,960,430);bgp(c,'sky_',5);c.rectangle(640,-20,640,1120);fill(c,'6a4a80',1,8)
    for y in range(20,1080,86):brush(c,[(640,y),(1280,y+2)],4,INK,.35,1,1);[brush(c,[(640+x+(y//86%2)*70,y),(640+x+(y//86%2)*70,y+86)],4,INK,.35,1,1) for x in range(0,640,140)]
    T=-60*(3+26*u*u+12*u);dial(c,960,400,215,T,0);a=-u*22;c.new_path();c.move_to(960,400);c.line_to(960+180*sin(a),400-180*cos(a));line(c,9,'d8342e')
    for r in range(3):c.new_path();c.arc_negative(960,400,266,-.4-u*3-r*2.1,-1.5-u*3-r*2.1);line(c,12,'8ae8ff',.7);e=-1.5-u*3-r*2.1;X,Y=960+266*cos(e),400+266*sin(e);c.save();c.translate(X,Y);c.rotate(e-pi/2);path(c,[(34,0),(-6,-26),(-6,26)]);fill(c,'8ae8ff',.9,4);c.restore()
    snow(c,-t*2.2,150,6,1.4);dim(c,'10205a',.12);vig(c,.5)
def S_shake(c,t,u,d):
    j=9*sin(u*17)*ss(u,.1,.3);cam(c,1.04+.04*u,960,430);bgp(c,'ter',4);crowd(c,t,lambda j_,x,k:'c',R1[:4],seed=3);lili(c,1120+j,440,.92,t,lid=1,smile=.6,bl=0,tilt=.004*j+.03);dani(c,800,420,.92,t,look=(1.,0),turn=.8,wide=.8,brow=-1,mouth=tk('na',t),bl=0,tilt=.05);grip(c,DAN,985+j,735,.78,-1);dim(c,'10205a',.12);vig(c,.45)
def S_opn(c,t,u,d):
    k=VO['a5']+.18;q=ss(t,k,k+.12);cam(c,1.04+.10*u,960,430);bgp(c,'ter',7);lili(c,960,430,1.2,t,lid=1-q,wide=.55*q,brow=-.7*q,bl=0,look=(0,0))
    if q>0:[glow(c,960+x*1.2,428,90,'e8f8ff',.8*math.exp(-(t-k)*5)) for x in(-54,54)]
    dim(c,'10205a',.12);vig(c,.5)
def gz(x):return 'l' if x>1040 else 'r' if x<880 else 'o'
def S_all(c,t,u,d):
    """a thousand eyes, row after row"""
    cam(c,1.02+.12*ss(u,0,d),960,430);bgp(c,'ter');dial(c,TX,TY-30,92,-300);lights(c,t);crowd(c,t*0+.6,lambda j,x,k:'o' if u>.16+.11*j else 'n',RW,seed=4);dim(c,'10205a',.18);vig(c,.55)
def S_ring(c,t,u,d):
    cam(c,1.02+.10*u,960,430);bgp(c,'ter');crowd(c,.6,lambda j,x,k:gz(x),[(180,.34),(262,.42),(368,.52),(500,.64)],seed=9);dim(c,'10205a',.28);puff(c,1090,560,t,.4);backd(c,960,640,.86,t);vig(c,.6)
def S_la(c,t,u,d):
    cam(c,1.04+.05*u,960,430);bgp(c,'ter',6);crowd(c,.6,lambda j,x,k:'o',R1[:4],seed=5);dim(c,'10205a',.3);lili(c,960,410,1.08,t,look=(0,0),brow=-1.2,wide=.3,mouth=tk('la',t),tilt=.05*ss(u,.6,1.1));drop(c,960,410,1.08,t);vig(c,.45)
def snowy(c):
    vg(c,0,0,W,H,[(0,'5a4a8a'),(1,'8a7ab8')])
def S_scarf(c,t,u,d):
    """down along the scarf: knots, knots, and a heap of it in the snow"""
    q=ss(u,.35,d-.35);Y=lerp(0,2500,q);cam(c,1.0+.03*u,960,430);bgp(c,'ter',9);c.save();c.translate(0,-Y)
    path(c,[(640,-60),(1280,-60),(1330,2900),(590,2900)]);fill(c,LIL['cloth'][0]);path(c,[(1080,-60),(1280,-60),(1330,2900),(1110,2900)]);fill(c,LIL['cloth'][1]);[(el(c,1130,300+i*330,24,24),fill(c,'c8b8e0',1,5)) for i in range(8)]
    tail(c,850,-80,2760,120,t,27,0,5);tail(c,980,-80,2760,120,t+1,27,2,6)
    c.rectangle(0,2700,W,900);fill(c,'dcd8f4',1,7);r=random.Random(3)
    el(c,960,3040,330,60);fill(c,'8a80c0',.6)
    for m in range(8):
        n=9-m
        for i in range(n):kn(c,960+(i-(n-1)/2)*62+r.uniform(-8,8),3010-m*40+r.uniform(-8,8),52,r.uniform(-.5,.5))
    c.restore();dim(c,'10205a',.10);vig(c,.4)
def S_tie(c,t,u,d):
    q=ss(u,.15,.95);cam(c,1.02+.08*u,960,430);c.rectangle(0,0,W,H);fill(c,LIL['cloth'][0]);path(c,[(1120,0),(1300,0),(1300,1080),(1080,1080)]);fill(c,LIL['cloth'][1])
    tail(c,960,-60,250,104,t,3,0,8);y=430;w=lerp(150,56,q);h=lerp(120,40,q);sp=lerp(70,190,q)
    for ww,k in((70,INK),(56,RED[1])):smooth(c,[(960,220),(960-w,y-h),(960-w*.3,y+h),(960+sp,y+20+130*(1-q))],close=False);line(c,ww,k)
    for ww,k in((70,INK),(56,RED[0])):smooth(c,[(960,220),(960+w,y-h),(960+w*.3,y+h),(960-sp,y+20+130*(1-q))],close=False);line(c,ww,k)
    if q>.8:kn(c,960,y,lerp(40,96,ss(q,.8,1)))
    P={**LIL};grip(c,P,960-sp-20,y+130*(1-q)+22,1.1);grip(c,P,960+sp+20,y+130*(1-q)+22,1.1,-1)
    if u>.95:[brush(c,[(960+120*cos(a),y+100*sin(a)),(960+(150+90*(u-.95))*cos(a),y+(130+90*(u-.95))*sin(a))],10,'ffd24a',max(0,1-(u-.95)*2.5)) for a in np.arange(0,2*pi,pi/5)]
    dim(c,'10205a',.10);vig(c,.45)
def S_beg(c,t,u,d):
    k=VO['lb']+D['lb'][0]*.45;q=ss(t,k,k+.7);cam(c,1.04+.06*u,960,430);bgp(c,'ter',6);lili(c,960,400,1.1,t,look=(0,0),brow=-1.2,wide=.25,mouth=tk('lb',t),tilt=-.04);drop(c,960,400,1.1,t+.4);[palm(c,LIL,960+f*lerp(290,205,q),lerp(1240,800,q),lerp(.9,1.25,q),-.18*f,-f) for f in(-1,1)];dim(c,'10205a',.12);vig(c,.45)
def S_dan3(c,t,u,d):
    """he looks round: they all shut their eyes again"""
    cam(c,1.05+.05*u,960,430);bgp(c,'ter',3);crowd(c,t,lambda j,x,k:'c' if u>.25+.12*j else 'o',R1[:4],seed=7);x=lerp(-1,1,ss(u,.3,.8))*(1-ss(u,1.0,1.2));dani(c,960,440,1.05,t,look=(x,0),turn=.4*x,wide=.6,brow=-1.1,mouth=.1,bl=0,lid=.15);puff(c,1000,580,t*1.4,.45);dim(c,'10205a',.10);vig(c,.5)
def S_end(c,t,u,d):
    k=next((q for q in('ki','kh','kg') if t>=VO[q]-.02),None);T=lambda j,x,n:mst(k,t) if k else 'c';tr=.32*ss(u,.6,1.6)*(1+.5*sin(t*13))*(1-ss(u,d-.5,d-.1));z=lerp(1.12,1.06,ss(u,0,d));e=ss(u,d-.45,d-.05)
    tableau(c,t,(.0,0),lerp(-3.06+(t-VO['kg'])*.98,-13,e),st=T,lid=tr,lm=tk(k,t) if k else 0,wide=lerp(1.,.7,e),brow=lerp(-1.1,-.7,e),z=z)
    if k:big(c,{'kg':'3','kh':'2','ki':'1'}[k],t-VO[k],y=135,z=220,pop=.2,a=1-ss(t,EN['ki']+.5,EN['ki']+.8))
    flash(c,t,.08);vig(c,.4);a=ss(u,.05,.2);c.save();c.identity_matrix();c.rectangle(0,1200,OW,400);fill(c,'0c0814',.82*a);p=1+.03*sin(u*9);txt(c,'BECSUKOD',540,1322,124*p,'ffd24a',a=a);txt(c,'vagy',540,1392,54,'ffffff',a=a);txt(c,'NÉZED?',540,1520,140*p,'ff5a3a',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B','OW'):M.__dict__[k]=v
for k in('ka','kb','kc','kd'):M.COL[k]=(1,.86,.4)
for k in('ke','kf'):M.COL[k]=(.6,.93,1)
M.COL['na']=(.62,.82,1);M.COL['la']=M.COL['lb']=(1,.70,.64)
_cp=M.caps
M.caps=lambda c,t:_cp(c,t) if t<VO['kg']-.05 else None
def plan():
    SH=[];V={}
    def shot(f,e):SH.append((f,e))
    def say(k,at):V[k]=at;return at+D[k][0]
    e=say('a1',.02);w=D['a1'][0];shot(S_hook,2.1);shot(S_wide,e+.12)
    b=1.02                                       # one beat of the countdown
    s=e+.18
    for i,(k,f) in enumerate((('ka',S_c3),('kb',S_c2),('kc',S_c1),('kd',S_c0))):say(k,s+i*b);shot(f,s+(i+1)*b-.05+(.55 if i==3 else 0))
    s=s+4*b+.6;e=say('a2',s);w=D['a2'][0];shot(S_eye,s+w*.40);shot(S_fire,e+.75)
    s=e+.95;e=say('ke',s);shot(S_m1,e+.55);s=e+.7;e=say('a3',s);shot(S_dan2,e+.2);s=e+.3;e=say('kf',s);shot(S_m2,e+.4)
    s=e+.6;e=say('a4',s);w=D['a4'][0];shot(S_fall,s+w*.50);shot(S_clk,e+.55)
    s=e+.65;e=say('na',s);shot(S_shake,e+.35)
    s=e+.5;e=say('a5',s);w=D['a5'][0];shot(S_opn,s+w*.50);shot(S_all,e+.45);s=e+.55;e=say('a6',s);shot(S_ring,e+1.0)
    s=e+1.15;e=say("la",s);shot(S_la,e+.45);s=e+.6;e=say('a7',s);shot(S_scarf,e+1.2);s=e+1.3;e=say('a8',s);shot(S_tie,e+.55)
    s=e+.75;e=say('lb',s);shot(S_beg,e+.4);shot(S_dan3,e+1.9)
    s=e+2.05
    for i,k in enumerate(('kg','kh','ki')):e=say(k,s+i*b)
    shot(S_end,e+2.3)
    M.SHOTS=[(f,[],0) for f,_ in SH];M.SC.clear();VO.clear();M.EN.clear();a=0
    for i,(f,e) in enumerate(SH):e=round(e*F)/F;M.SC.append((i,a,e));a=e
    for k,s in V.items():VO[k]=s;M.EN[k]=s+D[k][0]
    M.DUR=a
plan()
if __name__=='__main__':
    if sys.argv[1]=='x':
        o=[cv2.resize(M.frame(int(a),M.SC[int(a)][1]+float(b)),(360,640),interpolation=cv2.INTER_AREA) for a,b in(z.split(':') for z in sys.argv[3:])];cv2.imwrite(sys.argv[2],np.hstack(o)[:,:,::-1])
    else:
        if sys.argv[1]=='info':[print(i,M.SHOTS[i][0].__name__,round(a,2),round(b-a,2)) for i,a,b in M.SC]
        M.main()
