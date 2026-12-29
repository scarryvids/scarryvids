"""Vertical Short: My Speaker Says Goodnight to THREE People (2026-12-28 evening). python3 uj.py info | t 0 9 .6 t.jpg | full
Everything is drawn, then turned to cold greys (mono); only the light of the speaker is painted in colour afterwards (light functions)."""
import os;os.environ['ALLO']='1'
import film as M,cast,tuk
from tuk import *
CY,VI,RD='27dcff','b65cff','ff3346'
AN=dict(skin=('f2cdb4','a98478','6c4c50'),iris='4a5a5a',hair='long',hk='33252a',hl='7a626a',hs='1a1216',cloth=('e8e0d8','a49a98','ffffff'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='9a4a50')
MK=dict(skin=('e6bc9c','a87c68','6c4a44'),iris='5a5a5a',hair='short',hk='7a5a44',hl='b89474',hs='463226',cloth=('4a5262','2a303e','74809a'),jaw=1.0,neck=1.08,stub='5a4034')
MKC={**MK,'coat':('3a4050','222734')}
GS=('c9ccd6','83889a','555a6a')
LUT=np.stack([np.clip(np.arange(256)*a+b,0,255) for a,b in((1.05,9),(.955,4),(.90,1))],1).astype(np.uint8)
def desat(c,m=.88):
    s=c.get_target();s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(OH,OW,4);g=cv2.cvtColor(a,cv2.COLOR_BGRA2GRAY);a[:,:,:3]=cv2.addWeighted(LUT[g],m,a[:,:,:3].copy(),1-m,0);s.mark_dirty()
def shot(cm,base,light=None,v=.45,m=.9):
    def f(c,t,u,d):
        c.save();cm(c,t,u,d);base(c,t,u,d);c.restore();desat(c,m)
        if light:c.save();cm(c,t,u,d);light(c,t,u,d);c.restore()
        vig(c,v,k=(.01,.01,.04))
    return f
def lit(c,x,y,r,k,a,sy=1):
    """coloured light falling on the scene"""
    for o,q in((C.OPERATOR_OVERLAY,1.),(C.OPERATOR_ADD,.42)):c.save();c.set_operator(o);glow(c,x,y,r,k,min(1,a*q),sy);c.restore()
def cm_(z=1.02,dz=.03,x=960,y=480,x2=None,y2=None,z2=None,a=.1,b=.9,sh=0):
    def f(c,t,u,d):
        q=ss(u,a*d,b*d);cam(c,(lerp(z,z2,q) if z2 else z+dz*u),lerp(x,x2,q) if x2 else x,lerp(y,y2,q) if y2 else y,sh*sin(t*47),sh*cos(t*39))
    return f
# ---------- props
def spk(c,x,y,s):
    """smart speaker, base centre at x,y"""
    c.save();c.translate(x,y);c.scale(s,s);el(c,8,2,116,18);fill(c,'0a0c14',.55)
    path(c,[(-96,-236),(-104,-120),(-96,-14),(-60,10,60,10,96,-14),(104,-120),(96,-236)]);fill(c,'4c5262',1,7);c.save();path(c,[(-96,-236),(-104,-120),(-96,-14),(-60,10,60,10,96,-14),(104,-120),(96,-236)]);c.clip()
    for i in range(-14,15):brush(c,[(i*8,-250),(i*8.4,20)],1.6,'2a2e3c',.9,1,1)
    for i in range(24):brush(c,[(-110,-236+i*11),(0,-228+i*11),(110,-236+i*11)],1.4,'70788c',.5,1,1)
    path(c,[(30,-250),(120,-250),(120,20),(20,20)]);fill(c,'12141e',.5);c.restore()
    el(c,0,-236,97,27);fill(c,'20242f',1,7);el(c,0,-237,60,15);fill(c,'2e3340',1,3);c.restore()
def ring(c,x,y,s,k,a,t,sp=0,big=1):
    if a<=0:return
    c.save();c.translate(x,y-236*s);c.scale(s,s);lv=a*(.72+.28*sp)
    for w,al,o in((46,.20,C.OPERATOR_ADD),(26,.45,C.OPERATOR_ADD),(13,1,C.OPERATOR_OVER)):
        c.save();c.set_operator(o);c.save();c.scale(1,.28);c.new_path();c.arc(0,0,82,0,2*pi);c.restore();c.set_line_width(w*(.8+.5*sp));col(c,k,al*lv);c.stroke();c.restore()
    for i in range(2):
        a0=t*3.2+i*pi;c.save();c.scale(1,.28);c.new_path();c.arc(0,0,82,a0,a0+1.0);c.restore();c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(8);col(c,'ffffff',.95*lv);c.stroke()
    c.restore();c.save();c.set_operator(C.OPERATOR_ADD);glow(c,x,y-250*s,430*s*big,k,.55*lv);path(c,[(x-80*s,y-240*s),(x+80*s,y-240*s),(x+270*s,y-900*s),(x-270*s,y-900*s)]);g=C.LinearGradient(0,y-240*s,0,y-860*s);g.add_color_stop_rgba(0,*hx(k),.20*lv);g.add_color_stop_rgba(1,*hx(k),0);c.set_source(g);c.fill();c.restore()
def shoes(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(0,1):
        X=q*96;path(c,[(X-62,-86),(X-8,-88),(X+4,-56,X+48,-44,X+84,-34),(X+104,-24,X+104,-4,X+96,0),(X-66,0)]);fill(c,'c8ccd6' if q else 'aab0be',1,6);c.rectangle(X-70,-4,172,15);fill(c,'2a2e3a',1,5);smooth(c,[(X-60,-86),(X-34,-96),(X-10,-88),(X-34,-78)]);fill(c,'20242e',1,4);[brush(c,[(X-2+i*15,-66+i*9),(X+16+i*15,-78+i*10)],5,'2a2e3a') for i in range(3)]
    c.restore()
def keys(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(-92,-46),(92,-46),(70,0,40,10,0,10),(-40,10,-70,0,-92,-46)]);fill(c,'8a90a2',1,6);el(c,0,-46,92,18);fill(c,'3a3f4e',1,5)
    for r,xx in((-.5,-24),(.25,4)):
        c.save();c.translate(xx,-58);c.rotate(r);el(c,0,-28,20,20);fill(c,'e4e8f0',1,5);el(c,0,-34,7,7);fill(c,'3a3f4e',1,3);c.rectangle(-6,-8,12,34);fill(c,'e4e8f0',1,4);c.restore()
    c.save();c.translate(66,-44);c.rotate(.10);rrect(c,-8,-8,104,46,10);fill(c,'f4f6fa',1,5);el(c,4,4,5,5);fill(c,'3a3f4e');txt(c,'MARK',50,28,32,INK);c.restore();c.restore()
def wallp(c,a='5c6478',b='2c3142'):
    vg(c,0,0,W,H,[(0,a),(1,b)])
    for x in range(0,W,72):c.rectangle(x,0,30,H);fill(c,'ffffff',.035)
def hall(c):
    wallp(c);c.rectangle(0,640,W,460);fill(c,'3c4254',1,6);[(c.rectangle(x,676,130,360),fill(c,'464d61',1,4)) for x in range(20,W,158)];c.rectangle(0,628,W,22);fill(c,'79819a',1,5)
    # the couple on the wall: two people
    c.rectangle(1038,66,216,250);fill(c,INK,.35);c.rectangle(1030,56,216,250);fill(c,'dfe3ec',1,7);c.rectangle(1048,74,180,214);fill(c,'9aa2b6',1,4);c.save();c.rectangle(1048,74,180,214);c.clip();act(c,MK,1174,172,.34,1,smile=1.2,bl=0);act(c,AN,1100,196,.32,1,smile=1.2,bl=0,tilt=.06);c.restore()
    c.rectangle(676,600,590,26);fill(c,'9098ac',1,7);c.rectangle(690,626,560,34);fill(c,'5a6178',1,6)
    for x in(690,1222):c.rectangle(x,660,28,430);fill(c,'5a6178',1,6)
    c.rectangle(676,778,590,24);fill(c,'9098ac',1,6);shoes(c,1068,776,.94);keys(c,1092,598,.80)
SX,SY,SS=858,602,1.0
def bhall(c,t,u,d):ps(c,B('hall'));spk(c,SX,SY,SS)
def names(n0,cur=None):
    def f(c,t,u,d):
        sp=tk(cur,t) if cur else .15+.1*sin(t*3);k=VI if cur=='sp3' else CY;ring(c,SX,SY,SS,k,1,t,sp);lit(c,SX,SY-250,620,k,.55+.3*sp)
        txt(c,'GOODNIGHT,',858,128,50,'d8fbff')
        for i,(s,kk) in enumerate((('KATE',CY),('MARK',CY),('GUEST',VI))):
            on=i<n0 or (i==n0 and bool(cur));a=ss(t,VO[cur]+D[cur][0]*.45,VO[cur]+D[cur][0]*.6) if i==n0 and cur else float(on);y=192+i*64
            if a>0:
                if i==2:lit(c,858,y-18,300,VI,.7*a,.4)
                (F_(c),c.set_font_size(66 if i==2 else 58),c.move_to(858-c.text_extents(s)[4]/2,y),c.text_path(s),line(c,12,'2a0a4a' if i==2 else '08303c',a)) ;txt(c,s,858,y,66 if i==2 else 58,'ffffff' if i<2 else 'f0dcff',a=a)
            if a<1:txt(c,s if i<2 else '?',858,y,58 if i<2 else 70,'ffffff' if i<2 else 'e2b8ff',a=(.38 if i<2 else 1)*(1-a))
    return f
# ---------- Anna
def bface(p=AN,z=1.15,y=430,bg='hall',look=(0,0),look2=None,sw=.5,wide=0,brow=0,turn=0,turn2=None,mouth=0,say=None,lid=0,phone=0,x=960,extra=None,tilt=0,dk=.25):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.3) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));bgp(c,bg,8);dim(c,'06081a',dk)
        if extra:extra(c,t,u,d)
        act(c,p,x,y,z,t,look=l,wide=wide*(g if look2 else 1),brow=brow,turn=lerp(turn,turn2,g) if turn2 is not None else turn,mouth=.8*tk(say,t) if say else mouth*(g if look2 else 1),lid=lid,bl=0 if wide>.6 else 1,tilt=tilt)
    return f
# ---------- phone with the history
def handph(c,x,y,s,scr,t,rot=-.03):
    sk=GS;c.save();c.translate(x,y+3*sin(t*1.6));c.rotate(rot+.008*sin(t*1.2));c.scale(s,s)
    path(c,[(-120,250),(210,180),(270,420),(330,900),(-60,900),(-110,520)]);fill(c,sk[1],1,7);path(c,[(-90,560),(290,480),(400,1000),(-60,1000)]);fill(c,'9a9fae',1,7)
    rrect(c,-190,-380,380,760,54);fill(c,'0a0c12',1,9);c.save();rrect(c,-168,-356,336,712,38);c.clip();scr(c,t);path(c,[(60,-360),(170,-360),(170,-100),(-60,356),(-168,356)]);fill(c,'ffffff',.05);c.restore()
    for i in range(4):rrect(c,-226,40+i*66,66,56,26);fill(c,sk[0],1,6)
    path(c,[(300,420),(260,300,250,190,214,90),(196,40,150,50,158,110),(170,190,150,260,176,380)]);fill(c,sk[0],1,7);path(c,[(166,66),(178,52,196,60,200,84),(186,92,172,92,164,84)]);fill(c,'eef0f6',1,3);c.restore()
def hist(c,t):
    vg(c,-168,-356,336,712,[(0,'141a2a'),(1,'0a0d18')]);txt(c,'WHO USES IT',0,-292,34,'9ab4cc')
    for i,(n,s,k) in enumerate((('Kate','you',CY),('Mark','husband',CY),('Guest','no photo',VI))):
        y=-250+i*112;rrect(c,-152,y,304,96,20);fill(c,'1c2438' if i<2 else '2e1c48');el(c,-104,y+48,32,32);fill(c,k,.9 if i==2 else .55)
        if i==2:txt(c,'?',-104,y+64,46,'ffffff')
        else:el(c,-104,y+38,11,12);fill(c,'0e1420');el(c,-104,y+66,20,14);fill(c,'0e1420')
        txt(c,n,-54,y+44,36,'ffffff',0);txt(c,s,-54,y+76,24,'8aa0b8',0)
    a=ss(t,VO['a3']+D['a3'][0]*.30,VO['a3']+D['a3'][0]*.42);b=ss(t,VO['a4']+.05,VO['a4']+.3)
    if a>0:
        rrect(c,-152,102,304,212,20);fill(c,VI,.22*a);rrect(c,-152,102,304,212,20);line(c,5,VI,a);txt(c,'FIRST USED',0,146,28,'d8c0ff',a=a);txt(c,'4 YEARS',0,206,62,'ffffff',a=a);txt(c,'AGO',0,252,44,'ffffff',a=a)
        if b>0:txt(c,'you moved in',0,294,32,VI,a=b)
def bnone(bg='hall',bl=8,dk=.35):
    def f(c,t,u,d):bgp(c,bg,bl);dim(c,'06081a',dk)
    return f
def lphone(c,t,u,d):lit(c,900,430,600,VI,.45);handph(c,915,430,1.0,hist,t)
def bub(c,when,key,t,u):
    """one saved voice command, pinned to the top of the screen"""
    a=ss(u,.0,.18);c.save();c.identity_matrix();c.translate(540,250-40*(1-a));rrect(c,-400,-84,800,168,40);fill(c,'160e26',.90*a);rrect(c,-400,-84,800,168,40);line(c,6,VI,a);el(c,-320,0,46,46);fill(c,VI,a);txt(c,'?',-320,24,68,'ffffff',a=a);txt(c,'GUEST',-250,-12,46,'ffffff',0,a=a);txt(c,when,-250,44,38,'cdb4f4',0,a=a)
    for i in range(9):h=10+54*tk(key,t)*abs(sin(i*2.1+t*9));rrect(c,206+i*19,-h/2,10,h,5);fill(c,VI,a)
    c.restore()
# ---------- the guest: we only ever see long fingers and a tall shadow
def finger(c,P,w,k='a4a9b8',hl='d4d8e2'):
    Q=[]
    for ww,kk in((w+11,INK),(w,k)):
        c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);col(c,kk);c.set_line_width(ww);c.stroke()
    for p in P[1:-1]:el(c,*p,w*.54,w*.50);fill(c,k);brush(c,[(p[0]-w*.3,p[1]-4),(p[0]+w*.3,p[1]+2)],3,'5a6072',.9)
    x,y=P[-1];el(c,x,y,w*.30,w*.38);fill(c,hl,1,3)
def tallsh(c,x,y,s,a,k='05060e'):
    """tall soft shadow, feet at y"""
    c.save();c.translate(x,y);c.scale(s,s);P=[(-34,0),(-40,-260),(-74,-420),(-66,-560),(-30,-600),(-34,-660),(-26,-712),(0,-726),(26,-712),(34,-660),(30,-600),(66,-560),(74,-420),(40,-260),(34,0)];smooth(c,P);fill(c,k,a)
    for q in(-1,1):brush(c,[(q*60,-548),(q*96,-400),(q*84,-230)],26,k,a,.9,.6);[brush(c,[(q*84,-240),(q*(84+j*9),-190),(q*(80+j*12),-140)],8,k,a,1,.3) for j in(-1,0,1)]
    c.restore()
# G1: asleep on the sofa, the lamp goes down by itself
def living(c):
    wallp(c,'8a92a6','4a5064');c.rectangle(0,820,W,300);fill(c,'565d72',1,6);c.rectangle(1172,300,12,520);fill(c,'2a2e3a',1,4);rrect(c,672,430,540,330,60);fill(c,'5c647a',1,9);rrect(c,652,560,90,290,40);fill(c,'6c758c',1,8);rrect(c,1140,560,90,290,40);fill(c,'48506a',1,8)
def b_sofa(c,t,u,d):
    q=ss(u,.35,d*.9);bgp(c,'living',3);c.save();c.translate(0,0);tallsh(c,752,900,.94,.62*q);c.restore()
    act(c,MK,1050,440,.60,t,lid=1,bl=0,tilt=-.10,smile=.4);act(c,AN,880,480,.58,t,lid=1,bl=0,tilt=.22,smile=.5,o=1)
    path(c,[(690,720),(860,664,1060,664,1220,716),(1270,1100),(640,1100)]);fill(c,'c2c8d6',1,8);[brush(c,[(760+i*110,700),(740+i*120,1090)],6,'8890a4',.8) for i in range(5)]
    path(c,[(1120,190),(1236,190),(1270,320),(1086,320)]);fill(c,'f8f8f4' if q<.8 else '7a8092',1,7);glow(c,1178,300,900,'ffffff',.75*(1-q));dim(c,'04060f',.62*q)
def l_sofa(c,t,u,d):lit(c,700,820,430,VI,.35+.4*tk('he1',t));bub(c,'2022 · 10:48 PM','he1',t,u)
# G2: rain, and long fingers round the edge of the door
def rainroom(c):
    wallp(c,'3a4156','1a1e2c');c.rectangle(676,120,270,460);fill(c,'aab2c6',1,8);vg(c,694,138,234,424,[(0,'5a6784'),(1,'2a3248')]);c.rectangle(0,900,W,200);fill(c,'20242f',1,6)
def b_rain(c,t,u,d):
    bgp(c,'rainroom');c.save();c.rectangle(694,138,234,424);c.clip();r=random.Random(3)
    for i in range(70):x=694+r.random()*250;v=900+500*r.random();y=138+((r.random()*500+t*v)%470);brush(c,[(x,y),(x-5,y+44)],3,'dfe8fa',.75)
    c.restore();c.rectangle(804,138,12,424);fill(c,'aab2c6',1,4);c.rectangle(694,340,234,12);fill(c,'aab2c6',1,4);path(c,[(700,900),(930,900),(1010,1090),(620,1090)]);fill(c,'8a9ac0',.22)
    q=ss(u,.35,1.0);c.rectangle(1010,-20,400,1140);fill(c,'0c0e16',1,0);x=1016
    for i in range(4):y=330+i*74;finger(c,[(x+60,y+8),(x+4-58*q,y-10+i*4),(x+10-96*q,y+34+i*3),(x+14-88*q,y+86)],25-i)
    c.rectangle(1036,-20,400,1140);fill(c,'7a8298',1,9);c.rectangle(1090,60,300,430);fill(c,'868fa6',1,6);c.rectangle(1090,560,300,480);fill(c,'868fa6',1,6)
def l_rain(c,t,u,d):lit(c,1010,470,420,VI,.55+.3*tk('he2',t));bub(c,'2023 · 1:12 AM','he2',t,u)
# G3: from above, the blanket is pulled up
def bedtop(c):
    vg(c,0,0,W,H,[(0,'8a90a4'),(1,'5a6076')]);rrect(c,640,90,640,1100,40);fill(c,'c8cdda',1,8);rrect(c,730,150,470,300,90);fill(c,'eef0f6',1,8);[brush(c,a,5,'a8aec0') for a in([(750,190),(810,240)],[(1180,190),(1120,240)],[(760,420),(820,380)])]
def b_bed(c,t,u,d):
    q=ss(u,.2,d*.85);bgp(c,'bedtop');c.save();c.translate(960,360);c.rotate(.12);c.scale(.92,.92);act(c,AN,0,0,1,t,lid=1,bl=0,turn=.2,smile=.3);c.restore()
    y=lerp(760,592,q);path(c,[(600,y+20),(800,y-24,1120,y-24,1330,y+16),(1400,1200),(560,1200)]);fill(c,'5c6680',1,9);path(c,[(600,y+20),(800,y-24,1120,y-24,1330,y+16),(1330,y+76),(1120,y+36,800,y+36,600,y+80)]);fill(c,'e4e8f2',1,7)
    for q2,x in((-1,800),(1,1130)):
        for i in range(4):X=x+q2*(i-1.5)*34;finger(c,[(X+q2*60,y+330),(X+q2*18,y+130),(X+q2*4,y+20),(X-q2*2,y-26+abs(i-1.5)*8)],24)
    dim(c,'04060f',.30);path(c,[(560,1100),(560,300),(760,160,1000,240,1100,420),(1200,700,1300,900,1400,1100)]);fill(c,'04060f',.28)
def l_bed(c,t,u,d):lit(c,1200,900,620,VI,.45+.3*tk('he3',t));bub(c,'2024 · 3:07 AM','he3',t,u)
# G4: from the upstairs window, his car leaves
def drive(c):
    vg(c,0,0,W,H,[(0,'aab4cc'),(.4,'dfe4ee'),(.42,'8a93a8'),(1,'5c6478')]);r=random.Random(8)
    for i in range(7):x=640+i*100;h=r.randint(70,130);c.rectangle(x,440-h,84,h);fill(c,'7a8298',1,5);path(c,[(x-8,440-h),(x+42,396-h),(x+92,440-h)]);fill(c,'5a6176',1,5)
    c.rectangle(0,440,W,700);fill(c,'9aa2b4',1,6);path(c,[(930,440),(1000,440),(1240,1100),(700,1100)]);fill(c,'4e556a',1,6)
    for i in range(6):y=470+i*i*20;c.rectangle(962+i*1.5,y,5+i*2,16+i*7);fill(c,'e4e8f0')
def b_drive(c,t,u,d):
    q=ss(u,0,d);bgp(c,'drive');s=lerp(1.0,.52,q);x,y=lerp(985,976,q),lerp(790,590,q);c.save();c.translate(x,y);c.scale(s,s);el(c,0,4,110,14);fill(c,'10121c',.6);path(c,[(-84,-90),(-64,-146,-50,-152,0,-152),(50,-152,64,-146,84,-90)]);fill(c,'2c3242',1,6);path(c,[(-66,-94),(-50,-136,-40,-138,0,-138),(40,-138,50,-136,66,-94)]);fill(c,'c4d0e4',1,4);el(c,24,-104,17,20);fill(c,'1a1e2a');rrect(c,-102,-94,204,84,20);fill(c,'2c3242',1,6);[(c.rectangle(q2*76-18,-74,36,20),fill(c,'ffffff',1,4)) for q2 in(-1,1)];c.rectangle(-30,-50,60,20);fill(c,'e8ecf4',1,3);c.restore()
    for q2 in(-1,1):c.rectangle(960+q2*304-30-q2*18,-20,60,1140);fill(c,'e8ecf4',1,8)
    c.rectangle(560,300,800,24);fill(c,'e8ecf4',1,7)
    path(c,[(560,-20),(850,-20),(800,300,830,700,790,1100),(560,1100)]);fill(c,'6c758c',1,9);[brush(c,[(690+i*40,-20),(680+i*36,500),(676+i*34,1090)],7,'48506a',.8,1,1) for i in range(3)]
    for i in range(4):y=430+i*64;finger(c,[(690,y+30),(760,y-6),(822,y+6),(846,y+52)],24-i)
def l_drive(c,t,u,d):lit(c,760,540,480,VI,.5+.3*tk('he4',t));bub(c,'2025 · 7:40 AM','he4',t,u)
# ---------- locks
def door_(c):
    wallp(c);c.rectangle(664,-20,592,1140);fill(c,'aab1c4',1,9);c.rectangle(700,-20,520,1140);fill(c,'5a627a',1,8);c.rectangle(1150,-20,70,1140);fill(c,'454c62')
    for y,h in((360,250),(690,390)):c.rectangle(760,y,400,h);fill(c,'666f89',1,7);c.rectangle(784,y+24,352,h-48);fill(c,'5a627a',1,4)
    path(c,[(780,300),(780,170),(800,60,1120,60,1140,170),(1140,300)]);fill(c,'2a2f40',1,9)
    el(c,960,336,15,15);fill(c,'d4d8e2',1,5);el(c,960,336,6,6);fill(c,'0c0e16')
    rrect(c,1084,470,92,210,18);fill(c,'c4c9d6',1,7)
PANE=[(792,288),(792,176),(812,78,1108,78,1128,176),(1128,288)]
def pane(c,on,sil=0):
    c.save();path(c,PANE);c.clip();vg(c,780,60,360,240,[(0,'e8ecf4'),(1,'aeb6c8')]) if on else (c.rectangle(780,60,360,240),fill(c,'2e3448'))
    if sil>0:c.save();c.translate(960,lerp(420,236,sil));smooth(c,[(-150,200),(-120,90),(-46,70),(-58,10),(-50,-60),(0,-84),(50,-60),(58,10),(46,70),(120,90),(150,200)]);fill(c,'1a1e2a',.9);c.restore()
    for i in range(12):brush(c,[(790+i*32,60),(780+i*32,300)],4,'ffffff',.16,1,1)
    c.restore();brush(c,[(960,70),(960,290)],9,'c4c9d6',1,1,1)
def handle(c,q=0,lock=1,dy=0):
    el(c,1130,512,26,26);fill(c,'8a91a4',1,5);c.save();c.translate(1130,512);c.rotate(pi/2*lock);rrect(c,-8,-24,16,48,7);fill(c,'eef0f6',1,4);c.restore()
    c.save();c.translate(1130,620);c.rotate(-.35*q);rrect(c,-150,-17,170,34,16);fill(c,'eef0f6',1,6);c.restore()
def b_clack(c,t,u,d):
    n=min(2,int(u/d*3));q=ss(u-n*d/3,.05,.13);bgp(c,'door_',5);dim(c,'06081a',.25);c.save();c.translate(960,440)
    if n==0:rrect(c,-170,-230,340,460,60);fill(c,'c4c9d6',1,10);el(c,0,0,120,120);fill(c,'8a91a4',1,8);c.rotate(pi/2*q);rrect(c,-34,-112,68,224,30);fill(c,'f4f6fa',1,8)
    elif n==1:c.rectangle(-300,-330,170,900);fill(c,'e4e8f0',1,8);c.rectangle(-110,-330,460,900);fill(c,'39425a',1,8);c.rectangle(-200,-60,260,120);fill(c,'aab1c4',1,8);c.translate(-60,0);c.rotate(lerp(-1.3,0,q));rrect(c,-30,-28,230,56,26);fill(c,'f4f6fa',1,8)
    else:
        for y in(-1,1):c.rectangle(-290,y*96-24,600,48);fill(c,'8a91a4',1,8)
        rrect(c,110,-110,130,220,20);fill(c,'c4c9d6',1,9);x=lerp(-190,-20,q);rrect(c,x-90,-36,330,72,34);fill(c,'f4f6fa',1,8);rrect(c,x-60,-120,50,110,22);fill(c,'dfe3ec',1,8)
    c.restore()
def l_clack(c,t,u,d):n=min(2,int(u/d*3));h=math.exp(-max(0,u-n*d/3-.1)*7);lit(c,960,440,640,VI,.35+.6*h)
def b_pull(c,t,u,d):
    k=D['a6'][0]*.42-(t-VO['a6']);p=1 if t>VO['a6']+D['a6'][0]*.4 else 0;j=p*7*abs(sin(u*15));c.save();c.translate(j*.5,j*.3);bgp(c,'door_');pane(c,0);handle(c,ss(t,VO['a6']+D['a6'][0]*.3,VO['a6']+D['a6'][0]*.42));q=ss(u,.0,.45);grip(c,{**AN,'skin':GS},lerp(1200,1050,q)+j,lerp(1000,628,q)+j,1.05,-1);c.restore()
def l_lock(k,a=.6):
    def f(c,t,u,d):lit(c,1130,512,330,k,a);el(c,1130,512,33,33);line(c,6,k,.95)
    return f
def b_bell(c,t,u,d):
    k=D['a7'][0]*.55+VO['a7'];q=ss(t,k,k+.4);bgp(c,'door_');pane(c,t>k-.12,q);handle(c)
    if t>k-.12:glow(c,960,190,520,'ffffff',.35)
    back(c,{**AN,'coat':AN['cloth'],'hair':'short'},960,680,.92,t)
    path(c,[(840,560),(850,470,1070,470,1080,560),(1130,760,1110,900,1120,980),(800,980),(810,900,790,760,840,560)]);fill(c,AN['hk'],1,8);[brush(c,[(900+i*30,500),(870+i*42,720),(860+i*46,960)],6 if i%2 else 3,AN['hl'] if i%2 else INK,.6) for i in range(5)]
# ---------- through the peephole
def porch(c):
    vg(c,0,0,W,H,[(0,'20263a'),(.55,'39415a'),(1,'161a26')]);c.rectangle(0,640,W,460);fill(c,'4a5268',1,6)
    for x in(690,1230):c.rectangle(x-22,60,44,700);fill(c,'8a93a8',1,7)
    c.rectangle(560,30,800,50);fill(c,'8a93a8',1,7);snow(c,2,60,4,1);el(c,960,96,30,24);fill(c,'ffffff',1,5);glow(c,960,110,620,'ffffff',.55)
def flowers(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(-90,-40),(90,-40),(26,210),(-26,210)]);fill(c,'dfe3ec',1,7);path(c,[(20,-40),(90,-40),(26,210),(0,210)]);fill(c,'9aa2b4')
    for i,(a,b,r) in enumerate(((-84,-70,38),(84,-74,38),(-40,-122,42),(42,-126,42),(0,-72,46))):
        for j in range(6):q=j*pi/3+i;el(c,a+cos(q)*r*.62,b+sin(q)*r*.62,r*.5,r*.42,q);fill(c,('f0f2f8','b4bccc')[i%2],1,4)
        el(c,a,b,r*.36,r*.36);fill(c,'2a2f3e',1,3)
    c.restore()
def peep(z0=.72,z1=.72,y0=400,y1=400,fl=1,sm=1.7,wide=.55,tl0=0,tl1=0,say=None):
    def f(c,t,u,d):
        q=ss(u,0,d);z=lerp(z0,z1,q);c.save();c.new_path();c.arc(960,440,296,0,2*pi);c.clip();bgp(c,'porch',3);act(c,MKC,960,lerp(y0,y1,q),z,0,look=(0,.02),wide=wide,bl=0,smile=sm,tilt=lerp(tl0,tl1,q))
        # the smile: too wide, and it never moves
        c.save();c.translate(960,lerp(y0,y1,q));c.scale(z,z);c.translate(0,190);c.rotate(lerp(tl0,tl1,q));c.translate(0,-190);P=[(-66,104),(-34,124),(0,130),(34,124),(66,104),(40,146),(0,156),(-40,146)];smooth(c,P);fill(c,'f4f6fa',1,5);[brush(c,[(x,112+(12-abs(x)*.12)),(x*.94,150-abs(x)*.2)],2.5,INK,.8,1,1) for x in(-44,-30,-15,0,15,30,44)];[brush(c,[(s*66,92),(s*78,106),(s*70,120)],5) for s in(-1,1)];c.restore()
        if fl:
            flowers(c,1010,lerp(690,700,q),.92,t);rrect(c,972,770,84,64,28);fill(c,MK['skin'][0],1,6)
        c.restore()
        c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,-20,W,1140);c.new_sub_path();c.arc(960,440,292,0,2*pi);col(c,'07080e');c.fill();c.restore();c.new_path();c.arc(960,440,296,0,2*pi);line(c,20,'2c3142');c.new_path();c.arc(960,440,308,0,2*pi);line(c,5,'8a91a4');c.save();c.new_path();c.arc(960,440,292,0,2*pi);c.clip();g=C.RadialGradient(960,440,150,960,440,296);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,.03,.75);c.set_source(g);c.paint();path(c,[(720,300),(790,190,900,160,960,158),(880,200,780,280,750,360)]);fill(c,'ffffff',.16);c.restore()
    return f
def lpeep(k,a=.5):
    def f(c,t,u,d):
        c.save();c.set_operator(C.OPERATOR_ADD);c.new_path();c.arc(960,440,310,pi*.1,pi*.9);c.set_line_width(14);col(c,k,a);c.stroke();c.restore();lit(c,960,800,520,k,a)
    return f
def b_reach(c,t,u,d):
    k=VO['a9']+D['a9'][0]*.42;q=ss(u,.05,.8);b=ss(t,k+.1,k+.3);bgp(c,'door_');pane(c,1,1);handle(c);grip(c,{**AN,'skin':GS},lerp(1190,1096,q)+34*b,lerp(960,548,q)+70*b,1.0,-1)
def l_reach(c,t,u,d):
    k=VO['a9']+D['a9'][0]*.5;q=ss(t,k,k+.18);l_lock(VI,.5*(1-q))(c,t,u,d);lit(c,700,760,1000,RD,.95*q)
def l_ann(k,a=.8,x=700,y=600,on=None,r=760):
    def f(c,t,u,d):q=ss(t,on(),on()+.2) if on else 1;lit(c,x,y,r,k,a*q)
    return f
def b_spk(c,t,u,d):ps(c,B('hall'));spk(c,SX,SY,SS)
def l_spk(k,key=None,a=1,base=.35):
    def f(c,t,u,d):sp=tk(key,t) if key else .3+.2*sin(t*9);ring(c,SX,SY,SS,k,a,t,sp,1.3);lit(c,SX,SY-240,760,k,base+.55*sp)
    return f
# ---------- the stairs
def stairs(c):
    wallp(c,'3a4054','1c2030')
    c.rectangle(770,-20,380,480);fill(c,'0c0e16',1,8)
    for i in range(11):
        q=i/10;y=lerp(1060,440,q**.82);w=lerp(420,170,q**.8);h=lerp(80,32,q);k=.35+.5*(1-q);c.rectangle(960-w,y-h,2*w,h);fill(c,(k*.62,k*.66,k*.78),1,5);c.rectangle(960-w,y-h-9,2*w,14);fill(c,(k*.9,k*.94,k),1,4)
    for q in(-1,1):path(c,[(960+q*440,1100),(960+q*176,410),(960+q*176,300),(960+q*440,760)]);fill(c,'2a3042',1,8);brush(c,[(960+q*450,730),(960+q*178,290)],20,'9aa2b6',1,1,1)
def b_stairs(on=None,man=1):
    def f(c,t,u,d):
        q=ss(t,on(),on()+.12) if on else 1;ps(c,B('stairs'))
        if q>0:
            c.save();c.rectangle(784,-20,352,440);c.clip();vg(c,784,-20,352,440,[(0,'f8faff',q),(1,'c0c8d8',q)]);m=ss(t,on()+.25,on()+.9) if on else 1
            if man:fig(c,lerp(1190,985,m),416,370,'1a1e2a','141824',skin='1a1e2a',hr='10131c')
            c.restore();path(c,[(784,410),(1136,410),(1330,1090),(590,1090)]);fill(c,'ffffff',.13*q);glow(c,960,240,620,'ffffff',.42*q)
        if q<1:dim(c,'04060f',.35*(1-q))
    return f
# ---------- last picture: she stands between two doors, and the shadow on the wall is not hers
def endroom(c):
    wallp(c,'6a7288','343a4c');c.rectangle(0,820,W,280);fill(c,'2c3244',1,6);c.rectangle(1050,120,180,700);fill(c,'aab1c4',1,8);c.rectangle(1068,138,144,682);fill(c,'5a627a',1,7);el(c,1140,330,9,9);fill(c,'ffffff',1,4);path(c,[(1084,270),(1084,190,1196,190,1196,270)]);fill(c,'e8ecf4',1,6)
def b_end(c,t,u,d):
    ps(c,B('endroom'));tallsh(c,790,836,1.05,.82);brush(c,[(835,270),(915,330),(925,480)],25,'05060e',.86,.9,.6);[brush(c,[(922,465),(928+j*13,520),(924+j*16,572)],9,'05060e',.86,1,.3) for j in(-1,0,1)]
    c.save();c.translate(1140,262);smooth(c,[(-40,10),(-34,-10),(-14,-16),(-18,-40),(0,-56),(18,-40),(14,-16),(34,-10),(40,10)]);fill(c,'1a1e2a');c.restore()
    c.rectangle(640,640,120,460);fill(c,'5a6178',1,6);c.rectangle(630,628,144,20);fill(c,'9098ac',1,6);spk(c,704,628,.44)
    c.save();c.translate(1000,530);c.scale(.56,.56);back(c,{**AN,'coat':AN['cloth'],'hair':'short'},0,0,1,t);path(c,[(-128,-110),(-120,-210,120,-210,128,-110),(176,60,160,190,166,250),(-166,250),(-160,190,-176,60,-128,-110)]);fill(c,AN['hk'],1,8);[brush(c,[(-60+i*30,-170),(-96+i*46,20),(-110+i*52,235)],6 if i%2 else 3,AN['hl'] if i%2 else INK,.6) for i in range(5)];c.restore()
    for j in range(4):brush(c,[(900+j*13,566),(906+j*13,600),(904+j*15,650-abs(j-1.5)*8)],11,'05060e',.92,1,.4)
def l_end(c,t,u,d):
    ring(c,704,628,.44,VI,1,t,.3);lit(c,740,520,760,VI,.85);a=ss(u,.15,.4)
    c.save();c.identity_matrix();vg(c,0,1190,OW,760,[(0,'07080e',0),(.12,'07080e',.94),(1,'07080e',1)]);txt(c,'WHO SAID GOODNIGHT',540,1385,76,'ffffff',a=a);txt(c,'TO YOU?',540,1500,108,'cf94ff',a=a);c.restore()
def S_black(c,t,u,d):dim(c,'000000',1)
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B'):M.__dict__[k]=v
M.COL.update({'sp':(.45,.92,1),'he':(.84,.66,1),'ma':(1,.86,.5)})
SP0=cm_(1.02,.02,960,430)
SH=[(shot(SP0,bhall,names(0),.3),[(.05,'a1')],.05),(shot(SP0,bhall,names(0,'sp1'),.3),[(.05,'sp1')],.05),(shot(SP0,bhall,names(1,'sp2'),.3),[(.05,'sp2')],.12),(shot(cm_(1.05,.10,900,400),bhall,names(2,'sp3'),.45),[(.10,'sp3')],.45),
(shot(cm_(1.0,.03),bface(look=(-.7,.2),look2=(0,.0),sw=.6,brow=.3,wide=.35),l_ann(VI,.55)),[(.1,'a2')],.2),(shot(cm_(1.0,.03),bface(z=1.3,look=(0,1.1),brow=.4,lid=.12),l_ann(VI,.7,960,900)),[(.05,'a22')],.2),
(shot(cm_(1.0,.02),bnone(),lphone),[(.1,'a3'),(.15,'a4')],.35),
(shot(cm_(1.02,.03),b_sofa,l_sofa),[(.25,'he1')],.35),(shot(cm_(1.02,.03),b_rain,l_rain),[(.2,'he2')],.3),(shot(cm_(1.02,.03,y=500),b_bed,l_bed),[(.55,'he3')],.2),(shot(cm_(1.02,.02),b_drive,l_drive),[(.15,'he4')],.35),
(shot(cm_(1.0,.06),bface(z=1.35,look=(0,1.0),look2=(-.8,.1),sw=1.25,wide=.95,brow=-.5,mouth=.2),l_ann(VI,.7,960,900)),[(.1,'a5')],.15),
(shot(cm_(1.5,.08,846,420),b_spk,l_spk(VI,'he5')),[(.1,'he5')],.1),(shot(cm_(1.02,.02,y=440),b_clack,l_clack),[],1.25),
(shot(cm_(1.05,.02,980,520),b_pull,l_lock(VI)),[(.05,'a6')],.15),(shot(cm_(1.02,.03,960,440),b_bell,l_lock(VI,.4)),[(.05,'a7')],.45),
(shot(cm_(1.0,.02,y=440),peep(),lpeep(VI,.25)),[(.1,'a8')],.2),(shot(cm_(1.03,.03,y=440),peep(.92,1.0,400,400,0,tl0=.0,tl1=.10),lpeep(VI,.25)),[(.15,'ma1')],.35),
(shot(cm_(1.05,.02,1000,500),b_reach,l_reach),[(.05,'a9')],.1),(shot(cm_(1.0,.03),bface(z=1.3,look=(.5,.1),look2=(-.9,.2),sw=.15,wide=.8,brow=-.6,turn=.3,turn2=-.5),l_ann(RD,1.)),[(.1,'a10')],.1),
(shot(cm_(1.35,.05,846,430),b_spk,l_spk(RD,'sp4')),[(.1,'sp4')],.2),(shot(cm_(1.05,.04,y=440),peep(1.0,1.08,400,400,0,tl0=.10,tl1=.10),lpeep(RD,.7)),[(.05,'sp5')],.3),
(shot(cm_(1.35,0,900,470,1108,640,1.85,.05,.7),b_spk,l_spk(RD,'sp6',base=.55)),[(.1,'sp6')],.45),
(shot(cm_(1.02,.03,y=480),b_stairs(lambda:VO['a11']+.35),l_ann(RD,.4,960,1080)),[(.05,'a11')],.15),
(shot(cm_(1.0,.03),bface(bg='stairs',z=1.0,y=520,look=(0,-.1),look2=(.1,-1.1),sw=.3,wide=1.1,brow=-.9,mouth=.25,extra=lambda c,t,u,d:(c.rectangle(784,-20,352,440),fill(c,'e8ecf6'),fig(c,1050,420,400,'1a1e2a','141824',skin='1a1e2a',hr='10131c'),glow(c,960,200,560,'ffffff',.4)),dk=.1),l_ann(RD,.8,700,900)),[(.15,'ma2')],.35),
(shot(cm_(1.04,.03,y=440),peep(1.18,1.32,400,390,0,tl0=.10,tl1=.14,wide=.8),lpeep(RD,.7)),[(.1,'a12')],.75),
(shot(cm_(1.10,.12,y=440),peep(1.5,1.6,345,340,0,tl0=.14,tl1=.14,wide=1.),lpeep(RD,.9)),[(.1,'ma3')],.45),
(shot(cm_(1.02,.02,y=520),b_end,l_end),[],2.0),(S_black,[],.5)]
M.build(SH)
if __name__=='__main__':M.main()
