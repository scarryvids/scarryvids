"""Vertical Short: I Walked 11,000 Steps Last Night (2026-12-27). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import inspect,film as M,tuk
from tuk import *
HE=dict(skin=('e8b996','b07e68','86574c'),iris='4a6a7a',hair='short',hk='6a3a22',hl='a0643c',hs='3e2016',cloth=('6e8494','4a5c70','92a8b4'),jaw=.96,neck=1.02,stub='5a3a30',tired=1)
HEC={**HE,'cloth':('c4b8a0','8e846e','ded4be'),'coat':('3a5648','243a32')}
HEN={**HE,'tired':0,'skin':('e4c4ac','a8877a','705650')}
HENC={**HEC,'tired':0,'skin':HEN['skin']}
WO_=dict(skin=('c88e6a','94604a','6c4238'),iris='5a3a20',hair='long',hk='2a1a1c',hl='5e3c38',hs='160e12',cloth=('b8483c','7e2c2c','d87460'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='a8484a')
BOY=dict(skin=('dca680','ac7658','80503f'),iris='4a6a7a',hk='5c3220',hl='94583a',hs='381c14',cloth=('3f8a86','28605e','68b4ae'),bow=('ffffff','cccccc'))
_s=inspect.getsource(tuk.kid).replace('def kid(','def boy(').replace('for q in(-1,1):   # braids','for q in():   # braids')
a=_s.index("P=[(-126,44)");b=_s.index("];path(c,P);fill(c,p['hk'],1,4.5)")
_s=_s[:a]+"P=[(-124,6),(-140,-40),(-144,-104),(-128,-160),(-104,-176),(-84,-214),(-46,-206),(-8,-238),(24,-214),(70,-224),(92,-190),(128,-160),(144,-96),(140,-40),(124,6),(114,-36),(104,-78),(78,-50),(56,-92),(28,-48),(2,-92),(-28,-50),(-54,-94),(-80,-50),(-104,-76),(-112,-32)"+_s[b:]
_s=_s.replace("brush(c,[(0,-216),(-2,-160),(0,-70)],3.4,INK,.6);",'')
exec(_s)
# ---------- props
def calendar(c,x,y,s,mon,n,first,day,k='c23a34'):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-94,6,200,236);fill(c,INK,.35);c.rectangle(-100,0,200,236);fill(c,'f8f0dc',1,6);c.rectangle(-100,0,200,62);fill(c,k,1,5);txt(c,mon,0,44,34,'ffffff')
    for d in range(1,n+1):
        i=first+d-1;X=-78+(i%7)*26;Y=94+(i//7)*30
        if d==day:el(c,X,Y-7,14,14);fill(c,'ffd23a',1,3)
        txt(c,str(d),X,Y,17,'2a1a1c')
    c.restore()
def shoeicon(c,x,y,s,k):
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(-60,-40),(-20,-40),(0,-14,30,-6,58,2),(70,10,70,26,66,30),(-62,30)]);fill(c,k);c.rectangle(-64,34,132,12);fill(c,'ffffff');c.restore()
def health(steps,sub,bars=None,ring_=1,k='3ae0a0'):
    def f(c,t):
        vg(c,-168,-356,336,712,[(0,'101c2c'),(1,'0a1018')]);txt(c,'LAST NIGHT',0,-292,34,'9ab8cc')
        if bars is None:
            c.set_line_cap(C.LINE_CAP_ROUND)
            for a,kk in((1,'20384a'),(ring_,k)):
                if a>0:c.new_path();c.arc(0,-96,134,-pi/2,-pi/2+2*pi*a-.001);col(c,kk);c.set_line_width(26);c.stroke()
            shoeicon(c,0,-160,.62,k);txt(c,steps,0,-64 if len(steps)>3 else -56,70 if len(steps)>3 else 88,'ffffff');txt(c,'STEPS',0,-20,30,'9ab8cc')
            rrect(c,-146,84,292,96,20);fill(c,'1a2c3e');txt(c,sub,0,144,29 if len(sub)>14 else 34,'ffd23a')
            for i in range(12):h=20+70*abs(sin(i*1.7))*(1 if ring_>.05 else 0)+4;c.rectangle(-140+i*24,310-h,15,h);fill(c,k,.8)
        else:
            for i in range(7):
                q=bars(i);h=330*q;rrect(c,-150+i*44,150-330,32,330,10);fill(c,'1c2e40')
                if q>.05:rrect(c,-150+i*44,150-h,32,h,10);fill(c,'ff6a4a' if i<6 or q<.99 else 'ff6a4a')
                txt(c,'MTWTFSS'[i],-134+i*44,196,28,'ffffff')
            txt(c,'11,042',0,262,56,'ffffff');txt(c,'every night',0,312,34,'ffd23a')
    return f
def handph(c,x,y,s,scr,t,rot=-.04,sl=('6e8494','4a5c70'),sk=HE['skin'],ring_=0):
    c.save();c.translate(x,y+3*sin(t*1.6));c.rotate(rot+.008*sin(t*1.2));c.scale(s,s)
    path(c,[(-120,250),(210,180),(270,420),(330,900),(-60,900),(-110,520)]);fill(c,sk[1],1,7);path(c,[(-90,560),(290,480),(400,1000),(-60,1000)]);fill(c,sl[1],1,7)
    rrect(c,-190,-380,380,760,54);fill(c,'0a0c12',1,9);c.save();rrect(c,-168,-356,336,712,38);c.clip();scr(c,t);path(c,[(60,-360),(170,-360),(170,-100),(-60,356),(-168,356)]);fill(c,'ffffff',.05);c.restore()
    for i in range(4):rrect(c,-226,40+i*66,66,56,26);fill(c,sk[0],1,6)
    if ring_:rrect(c,-214,116,34,42,8);fill(c,'f0c040',1,5)
    path(c,[(300,420),(260,300,250,190,214,90),(196,40,150,50,158,110),(170,190,150,260,176,380)]);fill(c,sk[0],1,7);path(c,[(166,66),(178,52,196,60,200,84),(186,92,172,92,164,84)]);fill(c,'f4d4c0',1,3);c.restore()
# ---------- places
def room_d(c,spring=0):
    vg(c,0,0,W,H,[(0,'f0b48a' if not spring else 'e8dca0'),(1,'a86a62' if not spring else 'a8b078')])
    for x in range(0,W,90):c.rectangle(x,0,36,H);fill(c,'ffffff',.10)
    c.rectangle(560,60,400,420);fill(c,'f8ecd8',1,9);vg(c,584,84,352,372,[(0,'f8c890'),(1,'f8e4d0')] if not spring else [(0,'8ad0f0'),(1,'d8f4e8')])
    if spring:
        for i in range(26):r=random.Random(i);el(c,590+r.random()*330,90+r.random()*330,26,22);fill(c,r.choice(['f8a8c0','f8c8d8','8ac868']),1,3)
    else:
        for x,h in((600,150),(690,220),(800,170)):c.rectangle(x,456-h,84,h);fill(c,'9a7484',1,4);path(c,[(x-8,456-h),(x+42,410-h),(x+92,456-h)]);fill(c,'fff8f4',1,4)
        c.rectangle(584,436,352,20);fill(c,'ffffff',1,3)
    c.rectangle(752,84,16,372);fill(c,'f8ecd8',1,4);c.rectangle(584,262,352,14);fill(c,'f8ecd8',1,4)
    c.rectangle(0,900,W,200);fill(c,'7a4a42' if not spring else '7a7048',1,6)
def room_w(c):room_d(c)
def room_s(c):room_d(c,1)
def bedside(c):
    vg(c,0,0,W,H,[(0,'d88a72'),(1,'8a4c50')]);[(c.rectangle(x,0,36,700),fill(c,'ffffff',.08)) for x in range(0,W,90)]
    c.rectangle(0,690,W,400);fill(c,'9a6248',1,7);[brush(c,[(0,y),(W,y)],4,'5e3830',.7,1,1) for y in(770,870,980)]
    path(c,[(1100,690),(1500,690),(900,1090),(300,1090)]);fill(c,'ffd8a0',.35)
    c.rectangle(610,250,60,470);fill(c,'5a3428',1,7);rrect(c,640,520,900,190,40);fill(c,'e8dcd0',1,7);rrect(c,660,400,300,150,60);fill(c,'fff6ea',1,7)
def nbed(c):
    vg(c,0,0,W,H,[(0,'2a3450'),(1,'141a2c')]);[(c.rectangle(x,0,36,H),fill(c,'ffffff',.04)) for x in range(0,W,90)]
    c.rectangle(650,60,190,240);fill(c,'e8ecf8',1,6);c.rectangle(664,74,162,212);fill(c,'4a5a8a',1,4);c.rectangle(738,74,14,212);fill(c,'e8ecf8')
    rrect(c,700,250,520,330,40);fill(c,'4a3430',1,9);rrect(c,760,370,400,170,60);fill(c,'dfe4f0',1,7)
def blanket(c,y,k='6a7aa8'):path(c,[(716,y),(840,y-34,1080,y-34,1204,y),(1330,1100),(590,1100)]);fill(c,k,1,8);path(c,[(1040,y-20),(1204,y),(1330,1100),(1100,1100)]);fill(c,INK,.25);path(c,[(716,y),(840,y-34,1080,y-34,1204,y),(1214,y+50),(1080,y+16,840,y+16,704,y+50)]);fill(c,'e4e8f4',1,6)
def mapbg(c):
    c.rectangle(0,0,W,H);fill(c,'101a2a');r=random.Random(5)
    for i in range(9):
        for j in range(8):
            x=560+i*96;y=-20+j*140;c.rectangle(x+10,y+12,76,116);fill(c,'1a2a3e');
            for q in range(4):c.rectangle(x+16+(q%2)*36,y+20+(q//2)*54,28,40);fill(c,r.choice(['24384e','2a4058','20344a']))
    path(c,[(560,430),(760,380,900,520,1360,440),(1360,500),(900,580,760,440,560,490)]);fill(c,'1e5a78')
RT=[(790,640),(790,540),(886,540),(886,400),(1078,400),(1078,262),(1174,262),(1174,190)]
def yhouse(c):
    vg(c,0,0,W,H,[(0,'f8b890'),(.35,'fbdcb8'),(.6,'fdeee0')]);glow(c,700,240,700,'fff0c0',.8);firs(c,520,'8a6a86',h=(160,320),seed=9)
    vg(c,0,500,W,580,[(0,'f8ecec'),(1,'b8b4d4')])
    c.rectangle(740,240,440,330);fill(c,'f4c030',1,8);c.rectangle(1080,240,100,330);fill(c,'c08a20');[brush(c,[(740,y),(1180,y)],3,'a87818',.6,1,1) for y in range(270,560,30)]
    path(c,[(690,250),(960,60),(1230,250)]);fill(c,'fdfaff',1,8);path(c,[(724,250),(960,86),(1196,250)]);fill(c,'9a4a3a',1,5);path(c,[(690,250),(960,60),(1230,250),(1190,250),(960,92),(730,250)]);fill(c,'ffffff',1,5)
    c.rectangle(1060,80,54,110);fill(c,'8a4a40',1,6);c.rectangle(1052,70,70,20);fill(c,'ffffff',1,4)
    for x in(770,1064):c.rectangle(x,320,92,110);fill(c,'fff4e0',1,6);c.rectangle(x+9,329,74,92);fill(c,'ffd890',1,3);brush(c,[(x+46,320),(x+46,430)],7,'fff4e0',1,1,1);c.rectangle(x-8,430,108,16);fill(c,'ffffff',1,4)
    c.rectangle(898,330,124,240);fill(c,'fff4e0',1,7);c.rectangle(910,342,100,228);fill(c,'2f7a78',1,5);el(c,994,460,6,6);fill(c,'f0c040',1,3)
    path(c,[(890,570),(1030,570),(1190,1090),(700,1090)]);fill(c,'d8d0e4',1,4)
    for i in range(26):   # a path trodden every night, there and back
        q=(i/25)**1.6;y=590+q*500;s=.16+q*.85
        for d in(-1,1):x=960+d*(20+q*88)+(8+q*26)*(1 if i%2 else -1);el(c,x,y,22*s,40*s,.05*d);fill(c,'8a86b0')
def hallbg(c):
    vg(c,0,0,W,H,[(0,'e8b868'),(1,'9a6238')]);[(c.rectangle(x,0,40,H),fill(c,'fff0c0',.12)) for x in range(0,W,100)]
    c.rectangle(1120,150,120,150);fill(c,'8a5a30',1,6);c.rectangle(1132,162,96,126);fill(c,'a8c8c0',1,3);c.rectangle(690,520,110,560);fill(c,'7a4a2c',1,6)
    for i,k in enumerate(('3a5648','3f8a86','b8483c')):path(c,[(700+i*40,190),(730+i*40,190),(744+i*40,470),(690+i*40,470)]);fill(c,k,1,5)
    c.rectangle(680,176,150,16);fill(c,'7a4a2c',1,5);glow(c,960,100,900,'fff0b0',.5)
def doorframe(c):
    for x,w in((560,130),(1230,130)):c.rectangle(x,-20,w,1120);fill(c,'f4c030',1,8)
    for x in(676,1212):c.rectangle(x,-20,32,1120);fill(c,'fff4e0',1,6)
def kitch_n(c):
    vg(c,0,0,W,H,[(0,'24403e'),(1,'10201f')]);[(c.rectangle(x,y,84,84),fill(c,'2e4e4a' if (x//90+y//90)%2 else '2a4845')) for x in range(0,W,90) for y in range(0,700,90)]
    c.rectangle(690,70,200,240);fill(c,'5a7a74',1,8);c.rectangle(706,86,168,208);fill(c,'0a1020',1,4);el(c,1130,170,74,74);fill(c,'e8e0c8',1,7);brush(c,[(1130,170),(1130,116)],7,INK,1,1,1);brush(c,[(1130,170),(1160,190)],9,INK,1,1,1);glow(c,960,30,760,'ffe8a0',.5)
def innerdoor(c):
    vg(c,0,0,W,H,[(0,'5a4a5a'),(1,'2c2434')]);c.rectangle(690,-20,540,1120);fill(c,'e4d8c4',1,8);c.rectangle(720,-20,480,1120);fill(c,'7a3a34',1,7)
    for y in(-10,560):c.rectangle(760,y,400,480 if y<0 else 440);fill(c,'8e4840',1,6)
def pillow_(c):
    vg(c,0,0,W,H,[(0,'c8d8a8'),(1,'8aa078')]);path(c,[(560,300),(1360,200),(1400,1100),(520,1100)]);fill(c,'e8ecd8',1,7);path(c,[(1300,0),(1420,0),(900,1100),(620,1100)]);fill(c,'fff8c8',.35)
    smooth(c,[(640,200),(960,150),(1290,190),(1320,420),(1290,700),(960,740),(640,710),(606,440)]);fill(c,'fffaf0',1,8);smooth(c,[(760,320),(960,270),(1160,320),(1180,470),(960,600),(750,480)]);fill(c,'dfe0cc',.8)
    for a in([(650,220),(720,300)],[(1280,210),(1200,300)],[(640,690),(730,600)],[(1280,690),(1190,600)]):brush(c,a,5,'a8a890',.8)
# ---------- shots
def S_hook(c,t,u,d):
    cam(c,1.0+.03*u,957,440);bgp(c,'room_w',4);calendar(c,1163,70,.80,'DECEMBER',31,1,27);n=int(lerp(10310,11042,ss(u,0,1.7)));handph(c,885,410,.95+.02*ss(u,1.6,1.8),health(f'{n:,}','12:04 – 3:51 AM',ring_=lerp(.8,.999,ss(u,0,1.7))),t);vig(c,.3)
def S_asleep(c,t,u,d):
    cam(c,1.05+.05*u,950,lerp(520,600,ss(u,.1,d)));bgp(c,'bedside');c.save();c.translate(806,440);c.rotate(-1.35);c.scale(.62,.62);act(c,HE,0,0,1,t,lid=1,bl=0,body=0,turn=.2);c.restore()
    path(c,[(900,470),(1000,370,1200,390,1540,420),(1540,700),(880,700),(860,600,870,520,900,470)]);fill(c,'5f86a0',1,8);path(c,[(900,470),(960,420,980,560,960,700),(880,700),(860,600,870,520,900,470)]);fill(c,'dfe8ec',1,6)
    for x,y in((1190,800),(1120,850),(1230,910),(1130,970)):el(c,x,y,34,12);fill(c,'bcd8e4',.7,3)
    el(c,930,850,180,34);fill(c,'bcd8e4',.75,4)      # wet, snowy shoes
    for x in(840,960):
        path(c,[(x-60,770),(x-10,770),(x+10,806,x+50,812,x+84,822),(x+98,834,x+96,852,x+90,856),(x-64,856)]);fill(c,'5a3a2c',1,7);c.rectangle(x-68,850,162,16);fill(c,'2a1a1a',1,5);smooth(c,[(x-20,786),(x+20,802),(x+70,814),(x+84,830),(x+30,826),(x-10,810)]);fill(c,'ffffff',1,4);smooth(c,[(x-70,846),(x-20,838),(x+40,848),(x+100,842),(x+96,868),(x-68,868)]);fill(c,'f4faff',1,4)
    vig(c,.4)
def S_week(c,t,u,d):
    cam(c,1.0+.03*u,957,440);bgp(c,'room_w',5);calendar(c,1163,70,.80,'DECEMBER',31,1,27);handph(c,885,410,.97,health('','',bars=lambda i:.93*ss(u,.0+i*.10,.2+i*.10)),t);vig(c,.35)
def S_map(c,t,u,d):
    cam(c,1.0+.025*u,960,480);bgp(c,'mapbg');k=VO['a4']-(t-u);e=ss(u,.1,D['a4'][0]*.72+k)
    seg=[math.dist(a,b) for a,b in zip(RT,RT[1:])];tot=sum(seg)
    for n,(kk,w,ph) in enumerate((('ff6a4a',34,.0),('ffb03a',18,0),('fff4c0',7,0))):
        L=tot*e;P=[RT[0]]
        for (a,b),l in zip(zip(RT,RT[1:]),seg):
            q=min(1,L/l);P.append((lerp(a[0],b[0],q),lerp(a[1],b[1],q)));L-=l
            if L<=0:break
        c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);col(c,kk,.35 if n==0 else 1);c.set_line_width(w);c.stroke()
    x,y=P[-1];el(c,x,y,17,17);fill(c,'ffffff',1,5)
    el(c,790,640,24,24);fill(c,'4ac0f0',1,6);rrect(c,692,676,196,56,14);fill(c,'4ac0f0',1,5);txt(c,'MY HOME',790,716,34,'0a1420')
    a=ss(u,D['a4'][0]*.72+k-.05,D['a4'][0]*.72+k+.2)
    if a>0:
        glow(c,1174,150,260,'ffd23a',.7*a);c.save();c.translate(1174,176);c.scale(a,a);path(c,[(0,14),(-60,-60,-62,-130,0,-134),(62,-130,60,-60,0,14)]);fill(c,'ffd23a',1,7);path(c,[(-30,-66),(0,-100),(30,-66),(20,-66),(20,-42),(-20,-42),(-20,-66)]);fill(c,INK);c.restore()
    vig(c,.45)
def rec(c,t,s='REC'):
    for x,y,a,b in((700,60,1,1),(1220,60,-1,1),(700,620,1,-1),(1220,620,-1,-1)):
        c.new_path();c.move_to(x,y+60*b);c.line_to(x,y);c.line_to(x+60*a,y);line(c,8,'ffffff',.9)
    if int(t*2)%2:el(c,740,104,15,15);fill(c,'ff3a30',1,4)
    txt(c,s,770,120,44,'ffffff',0)
def S_setcam(c,t,u,d):
    q=ss(u,0,.4);cam(c,1.02+.02*u,960,460,3*sin(t*17)*(1-ss(u,.6,1)));bgp(c,'nbed',4);dim(c,'ffb060',.16);act(c,HE,960,430,1.06,t,look=(.1*sin(t*3),.1),brow=-.45,turn=.1)
    grip(c,HE,708,770,1.25,1);grip(c,HE,1212,770,1.25,-1);rec(c,t);vig(c,.35)
def nightcam(mode):
    def f(c,t,u,d):
        cam(c,1.03+.02*u,960,500);bgp(c,'nbed')
        if mode=='sit':
            k=VO['a6']-(t-u);q=ss(u,k+.75,k+1.15);e=ss(u,k+1.35,k+1.42)
            act(c,HEN,960,lerp(450,300,q),lerp(.52,.66,q),t,lid=1-e,wide=1.2*e,bl=0,brow=-.1,look=(0,0));blanket(c,lerp(560,660,q))
        else:
            blanket(c,620);path(c,[(800,640),(960,600),(1130,650),(1100,760),(860,740)]);fill(c,'dfe4f0',.5)
            j=6*sin(u*7);x=930;[(c.rectangle(x-100+i*108,690,92,420),fill(c,'222838',1,7)) for i in(0,1)];act(c,{**HENC,'cloth':('3a5648','243a32','5a7a68')},x,240,.64,t,wide=1.15,bl=0,look=(0,0),smile=.9*ss(u,.5,.9),tilt=.05+.01*j/6);path(c,[(x-262,640),(x+262,640),(x+270,960),(x-270,960)]);fill(c,HENC['coat'][0],1,7);path(c,[(x-256,560),(x+256,560),(x+256,660),(x-256,660)]);fill(c,HENC['coat'][0]);path(c,[(x+60,560),(x+240,560),(x+262,960),(x+70,960)]);fill(c,HENC['coat'][1]);brush(c,[(x,540),(x+3,955)],6,INK,.9,1,1);[(el(c,x-24,y,9,9),fill(c,'d8d0c0',1,3)) for y in(610,700,790)]
        vig(c,.55)
    f.cctv='00:00' if mode=='sit' else '00:03';return f
def S_lens(c,t,u,d):
    k=VO['he1'];q=ss(u,.1,1.5);cam(c,1.02+.02*u,960,480);bgp(c,'nbed',5);act(c,HENC,lerp(1500,955,q),lerp(520,430,q),lerp(1.0,1.62,q),t,look=(0,0),wide=1.25,bl=0,tilt=lerp(.35,.10,q),smile=1.5*(1-ss(t,k-.2,k)),mouth=.9*tk('he1',t),brow=-.1);vig(c,.6)
S_lens.cctv='00:04'
def S_follow(c,t,u,d):
    q=u/d;cam(c,1.25+.05*u,960,620);bgp(c,'yhouse');
    c.save();b=8*abs(sin(t*5));back(c,{**HEC,'cloth':('3a5648','243a32','5a7a68')},880,600+b,.62,t);brush(c,[(880,790+b),(884,1090)],5,INK,.8,1,1)
    path(c,[(1040,850+b),(1130,960+b),(1200,760+b),(1132,725+b),(1092,820+b)]);fill(c,HEC['coat'][1],1,6);c.translate(1165,660+b);c.rotate(.12);rrect(c,-52,-92,104,180,14);fill(c,'0a0c12',1,6);rrect(c,-43,-80,86,154,8);fill(c,'16283c');brush(c,[(-24,60),(-24,10),(14,10),(14,-46)],9,'ff8a4a',1,1,1);el(c,14,-50,11,11);fill(c,'ffd23a',1,3);[(rrect(c,-66,-6+i*24,34,20,9),fill(c,HE['skin'][0],1,4)) for i in range(4)];c.restore();vig(c,.35)
def S_yellow(c,t,u,d):
    k=VO['b2']-(t-u);s=D['b2'][0];o=ss(u,k+s*.55,k+s*.85);z=1.15+.9*ss(u,k+s*.3,d);cam(c,z,960,lerp(380,450,ss(u,k+s*.3,d)));bgp(c,'yhouse')
    if o>0:
        c.rectangle(910,342,100,228);fill(c,'ffd890',1,5);c.save();c.rectangle(910,342,100,228);c.clip();glow(c,960,440,200,'fff4c0',.8);fig(c,968,575,205,'b8483c','3a2a34',skin='c88e6a',hr='2a1a1c',lh='2a1a1c');c.restore();w=100*(1-.78*o);path(c,[(910,342),(910+w,342-14*o),(910+w,570+18*o),(910,570)]);fill(c,'2f7a78',1,5)
    vig(c,.35)
def wom(say,z=1.1,look=(0,0),look2=None,brow=-.3,smile=.6,sw=.4,y=430,dz=.02,lid=.05):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.35) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));cam(c,1.02+dz*u,960,470);bgp(c,'hallbg',4);m=.85*tk(say,t);act(c,WO_,960,y,z,t,look=l,brow=brow,mouth=m,smile=smile*(1-min(1,m*3)),turn=-.08,lid=lid,rim='fff0c0',o=1)
        if z<1.3:doorframe(c)
        vig(c,.35)
    return f
def S_boy(c,t,u,d):
    k=VO['b3']-(t-u);q=ss(u,.1,.8);g=ss(u,k+D['b3'][0]*.45,k+D['b3'][0]*.6);sm=ss(u,k+D['b3'][0]*.7,k+D['b3'][0]*.9);m=tk('bo1',t);z=ss(t,VO['bo1']-.2,VO['bo1']+.2)
    cam(c,1.02+.02*u+.22*z,lerp(960,1040,z),lerp(480,450,z));bgp(c,'hallbg',4);x=lerp(1260,1085,q);boy(c,BOY,x,430,.86,t,look=(-.1*g,lerp(.7,-.12,g)),smile=1.5*sm*(1-min(1,3*m)),mouth=.9*m,wide=.5*g,brow=.1,tilt=-.05)
    c.save();c.translate(630,-90);c.scale(1.05,1.05);torso(c,WO_);c.restore();c.rectangle(500,690,320,420);fill(c,'3e3450',1,8);doorframe(c);vig(c,.35)
def fram(c,x,y,w,h,bg,fn,cap):
    c.rectangle(x+8,y+12,w,h);fill(c,INK,.4);c.rectangle(x,y,w,h);fill(c,'7a4a2c',1,7);c.rectangle(x+14,y+14,w-28,h-28);fill(c,'f8f0e0',1,4);c.save();c.rectangle(x+22,y+22,w-44,h-66);c.clip();vg(c,x,y,w,h,[(0,bg[0]),(1,bg[1])]);fn(c);c.restore();txt(c,cap,x+w/2,y+h-22,24,'5a3a28',font='Comic Relief')
def photos(c):
    vg(c,0,0,W,H,[(0,'e8b868'),(1,'9a6238')]);[(c.rectangle(x,0,40,H),fill(c,'fff0c0',.12)) for x in range(0,W,100)]
    k=dict(wide=1.2,bl=0,smile=1.5,look=(0,0));T=1.
    fram(c,684,30,270,320,('2a3a6a','4a5a8a'),lambda c:(act(c,WO_,880,160,.42,T,smile=1.2,bl=0,o=1),act(c,HENC,775,160,.44,T,**k)),'our first night')
    fram(c,980,60,262,310,('1c2a4a','5a4a7a'),lambda c:(act(c,HENC,1111,175,.5,T,**k),el(c,1190,110,18,18),fill(c,'f4efd8')),'summer')
    fram(c,730,400,470,370,('203050','3a5a70'),lambda c:(act(c,WO_,1100,560,.52,T,smile=1.3,bl=0,o=1),act(c,HENC,850,545,.56,T,**k),boy(c,BOY,975,640,.40,T,smile=1.5,bl=0)),'us three')
def S_photos(c,t,u,d):
    q=ss(t,VO['b5']+.0,VO['b5']+1.0);z=ss(t,VO['b5']+D['b5'][0]*.38,EN['b5']);cam(c,1.0+.02*u+1.35*z,lerp(960,850,z),lerp(lerp(400,470,q),545,z));bgp(c,'photos');vig(c,.4)
def hest(c,t,u,d,z=1.2,**k):cam(c,1.02+.06*u,960,470);bgp(c,'yhouse',7);act(c,HEC,960,440,z,t,**k);vig(c,.4)
def S_stun(c,t,u,d):hest(c,t,u,d,1.28,look=(0,0),wide=1.0,brow=-1,mouth=.15,bl=0)
def S_run(c,t,u,d):
    c.translate(W,0);c.scale(-1,1);cam(c,1.05,960,560,0,5*abs(sin(t*9)));bgp(c,'yhouse',3);x=lerp(900,1190,u/d);fig(c,x,985,520,'3a5648','2a3040',hr='6a3a22',t=u*2.3,walk=1.25)
    for i in range(6):q=(u*2.2+i/6)%1;el(c,x-60-150*q,985-40*sin(pi*q)-i*3,16*(1-q)+3,12*(1-q)+3);fill(c,'ffffff',.9,3)
    vig(c,.35)
def S_locks(c,t,u,d):
    n=[.12+i*.3 for i in range(4)];h=sum(math.exp(-(u-k)*18) for k in n if u>=k);cam(c,1.1+.04*u,960,430,5*h*sin(t*90));bgp(c,'innerdoor')
    for i,k in enumerate(n):
        y=130+i*170;q=ss(u,k-.12,k);c.rectangle(1050,y-46,130,92);fill(c,'b8bcc0',1,7);c.rectangle(1212,y-34,60,68);fill(c,'8a8e94',1,6);x=lerp(1010,1090,q);rrect(c,x,y-16,170,32,12);fill(c,'e0b040',1,6);el(c,x+30,y,20,20);fill(c,'c08a20',1,5)
        if 0<=u-k<.18:[brush(c,[(1235+50*cos(a),y+50*sin(a)),(1235+90*cos(a),y+90*sin(a))],8,'fff0b0',.9) for a in(-1,-.3,.4,2.3,3,-2.2)]
    i=min(3,sum(u>k+.1 for k in n));q=ss(u,n[i]-.12,n[i]);y=lerp(130+max(0,i-1)*170,130+i*170,ss(u,n[i]-.2,n[i]-.1));grip(c,HEC,lerp(1005,1080,q),y+10,.9,-1) if u<n[3]+.35 else None
    vig(c,.55)
def mug(c,x,y,s,k,t,o):
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(40,-56),(86,-60,86,10,36,2)],0);line(c,18,INK);path(c,[(40,-56),(86,-60,86,10,36,2)],0);line(c,9,k);path(c,[(-46,-80),(46,-80),(40,30),(-40,30)]);fill(c,k,1,6);path(c,[(14,-80),(46,-80),(40,30),(16,30)]);fill(c,INK,.25);el(c,0,-80,46,13);fill(c,'2a1610',1,5)
    for q in(-1,1):p=(t*.5+o*.37+q*.3)%1;brush(c,[(q*14,-96-p*20),(q*14+9*sin(t*2+o),-124-p*30),(q*14-5,-150-p*40)],6,'ffffff',.4*(1-p),.1,.1)
    c.restore()
def S_coffee(c,t,u,d):
    k=VO['c2']-(t-u);cam(c,1.02+.02*u,960,480);bgp(c,'kitch_n',3);nod=ss(u,d*.45,d*.62)-ss(u,d*.62,d*.68);act(c,HE,960,330,.98,t,look=(0,.1),lid=.28+.5*nod,wide=0,brow=-.35,tilt=.05*sin(u*1.3)+.06*nod,bl=0);[glow(c,960+q*53,352,34,'8a3040',.55) for q in(-1,1)]
    c.rectangle(0,700,W,400);fill(c,'6a4030',1,8);c.rectangle(0,700,W,20);fill(c,'9a6248')
    ks=('c84a3a','e8dcc0','3f8a86','e0a83a','5a6a9a','d8d4cc','8a4a6a','6a9a5a','d8784a')
    for i in range(9):
        r=i//5;x=(732+i*114) if r==0 else (790+(i-5)*114);y=(690,800)[r];a=ss(u,.05+i*.12,.17+i*.12)
        if a>0:mug(c,x,y+(1-a)*-60,.86*(.6+.4*a),ks[i],t,i)
    vig(c,.5)
def lids(c,q):
    c.save();c.identity_matrix();
    for s in(-1,1):
        y=960+s*(1100*(1-q));path(c,[(-20,960+s*1100),(-20,y+s*0),(300,y-s*260*(q-1 if 0 else 0)-s*0,780,y,1100,y),(1100,960+s*1100)]);c.rectangle(0,0,0,0);fill(c,'000000')
    c.restore()
def eyelids(c,q):
    """q=0 open, 1 closed: two curved lids over the whole picture"""
    if q<=0:return
    c.save();c.identity_matrix();m=lerp(-500,975,q);cv=lerp(420,0,q)
    path(c,[(-40,-20),(-40,m+cv*.9),(300,m-cv*.5,780,m-cv*.5,1120,m+cv*.9),(1120,-20)]);fill(c,'050205');m2=1920-m+20;path(c,[(-40,1940),(-40,m2-cv*.9),(300,m2+cv*.5,780,m2+cv*.5,1120,m2-cv*.9),(1120,1940)]);fill(c,'050205');c.restore()
def S_close(c,t,u,d):
    q=.55*ss(u,.2,.7)-.45*ss(u,.8,1.)+.9*ss(u,1.25,1.9);cam(c,1.02+.03*u,960,480);bgp(c,'kitch_n',lerp(6,6,0));c.rectangle(0,700,W,400);fill(c,'6a4030',1,8)
    ks=('c84a3a','e8dcc0','3f8a86','e0a83a','5a6a9a','d8d4cc','8a4a6a','6a9a5a','d8784a')
    for i in range(9):r=i//5;mug(c,(732+i*114) if r==0 else (790+(i-5)*114),(690,800)[r],.86,ks[i],t,i)
    dim(c,'050a10',.15);eyelids(c,min(1,q));vig(c,.5)
def S_zero(c,t,u,d):
    cam(c,1.02+.03*u,945,440);bgp(c,'room_s',9);handph(c,930,400,1.04,health('0','no movement',ring_=0),t,sl=('e8dcc0','b8a888'));eyelids(c,1-ss(u,.05,.55));vig(c,.35)
def lock_(c,t):
    vg(c,-168,-356,336,712,[(0,'5a9ac0'),(.6,'f0b8c0'),(1,'8ab878')]);txt(c,'8:15',0,-170,130,'ffffff');txt(c,'Tuesday',0,-104,42,'ffffff');rrect(c,-150,-76,300,92,22);fill(c,'ffd23a',1,5);txt(c,'MARCH 9',0,-10,58,INK)
def S_march(c,t,u,d):
    q=ss(u,.0,.5);cam(c,1.0+.025*u,957,440);bgp(c,'room_s',2);calendar(c,1163,60,.84,'MARCH',31,0,9,'3f8a5a');handph(c,880,420,.94,lock_,t,sl=('e8dcc0','b8a888'),ring_=1)
    r=random.Random(3)
    for i in range(10):x=r.uniform(660,1260)+30*sin(t+i);y=(r.random()*900+t*60)%900;el(c,x,y,9,6,t+i);fill(c,'f8b8cc',.9,2)
    vig(c,.35)
def note(c,x,y,s,r,p):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.rectangle(-206,-136,430,300);fill(c,INK,.3);path(c,[(-216,-150),(214,-150),(214,110),(174,150),(-216,150)]);fill(c,'fff2b8',1,6);path(c,[(214,110),(174,110),(174,150)]);fill(c,'d8c880',1,5);c.select_font_face('Comic Relief')
    n=int(p*28+.01)
    for s_,yy,z in(('Thank you.',-40,66),("It's my turn now.",60,50)):
        c.set_font_size(z);e=c.text_extents(s_);c.move_to(-e[4]/2,yy);col(c,'23305a');c.show_text(s_[:max(0,n)]);c.new_path();n-=len(s_)
    c.restore()
def fingers(c,x,y,s,a=1):
    """left hand coming in from below, wedding ring on it"""
    sk,sd,sd2=HE['skin'];c.save();c.translate(x,y);c.scale(s,s);path(c,[(-70,120),(120,110),(200,700),(-140,700)]);fill(c,sk[0:0] or sk,1,7);path(c,[(-120,360),(180,340),(260,900),(-200,900)]);fill(c,'e8dcc0',1,7)
    for i,(dx,l,r) in enumerate(((-62,150,-.16),(-14,190,-.04),(36,184,.06),(84,140,.18))):
        c.save();c.translate(dx,130);c.rotate(r);rrect(c,-25,-l,50,l+40,24);fill(c,sk if i<3 else sd,1,6);rrect(c,-14,-l+8,28,30,12);fill(c,'f8dccc',1,3)
        if i==1:rrect(c,-30,-86,60,26,8);fill(c,'f0c040',1,5);brush(c,[(-18,-78),(6,-78)],5,'fff4c0')
        c.restore()
    c.restore()
def S_note(c,t,u,d):
    k=VO['he2'];z=ss(t,k-.35,k+.15);cam(c,1.02+.02*u+.28*z,960,lerp(480,420,z));bgp(c,'pillow_');h=ss(u,D['c6'][0]*.45,D['c6'][0]*.8);note(c,960,425-26*z,.90,-.06,1);fingers(c,990,lerp(1180,715,h),.95);vig(c,lerp(.35,.6,z))
    a=ss(t,EN['he2']+.38,EN['he2']+.55)
    if a>0:c.save();c.identity_matrix();c.rectangle(0,1270,OW,300);fill(c,'0a0a10',.72*a);txt(c,'CHECK YOUR STEPS',540,1390,88,'ffffff',a=a);txt(c,'FROM LAST NIGHT.',540,1500,88,'ffd23a',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B','boy'):M.__dict__[k]=v
M.COL.update({'he':(1,.55,.45),'wo':(1,.82,.55),'bo':(.6,1,.9)})
M.build([(S_hook,[(.08,'a1')],.05),(S_asleep,[(.05,'a2')],.45),(S_week,[(.05,'a3')],.12),(S_map,[(.1,'a4')],.4),
(S_setcam,[(.1,'a5')],.2),(nightcam('sit'),[(.2,'a6')],.55),(nightcam('dress'),[(.1,'a7')],.45),(S_lens,[(.1,'a8'),(.3,'he1')],.55),
(S_follow,[(.1,'b1')],.15),(S_yellow,[(.05,'b2')],.3),(wom('wo1',look=(0,0),brow=-.4,smile=.3),[(.1,'wo1')],.15),(wom('wo2',1.22,look=(0,0),look2=(-.5,-.3),sw=.7),[(.05,'wo2')],.2),
(S_boy,[(.05,'b3'),(.2,'bo1')],.35),(S_photos,[(.05,'b4'),(.15,'b5')],.3),(wom('wo3',1.25,smile=.8,brow=-.6),[(.1,'wo3')],.2),(wom('wo4',1.5,smile=.5,brow=-.8,dz=.05,y=440),[(.05,'wo4')],.25),(S_stun,[],.85),
(S_run,[],.0),(S_locks,[],.0,1020),(S_coffee,[(.1,'c2')],.15),(S_close,[(.05,'c3')],.75),(S_zero,[(.45,'c4')],.45),(S_march,[(.1,'c5')],.55),(S_note,[(.1,'c6'),(.4,'he2')],2.2)])
# one line over two shots: running, then the locks
i=[x[0] for x in M.SHOTS].index(S_run);s0=M.SC[i][1];L=D['c1'][0]+.45;half=round((s0+.05+D['c1'][0]*.40)*30)/30;end=round((s0+max(L,half-s0+1.35))*30)/30;dl=end-s0
for k in list(M.VO):
    if M.VO[k]>=s0-1e-6:M.VO[k]+=dl;M.EN[k]+=dl
M.VO['c1']=s0+.05;M.EN['c1']=s0+.05+D['c1'][0]
M.SC[:]=[(j,a,b) if j<i else (j,s0,half) if j==i else (j,half,end) if j==i+1 else (j,round((a+dl)*30)/30,round((b+dl)*30)/30) for j,a,b in M.SC];M.DUR+=dl
if __name__=='__main__':M.main()
