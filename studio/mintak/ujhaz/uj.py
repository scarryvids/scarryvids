"""Álló Short: Minden reggel eggyel több ház (2026-12-30 20:00). python3 uj.py info | t 0 9 .6 t.jpg | full
Mappa: hosszu, hangosbemondo, tukrok (uj.py -> tuk.py), majd ezek."""
import os;os.environ['ALLO']='1'
from tuk import *
import tuk,cast,film as M
_hh=cast.hair
def hair(c,p,front=1,sway=0,rim=None):
    if p['hair']=='braid':
        if front:_hh(c,{**p,'hair':'bun'},1,sway,rim)
        else:smooth(c,[(-128,-60),(-134,60),(-96,170),(0,206),(110,170),(136,60),(130,-60)]);fill(c,p['hs'],1,4)
        return
    _hh(c,p,front,sway,rim)
cast.hair=hair
POS=dict(skin=('dfa884','a87058','78483e'),iris='4a6a7a',hair='ball',hk='3a2418',hl='6a4630',hs='20140e',cap=('27508c','183460','102444'),cloth=('2f5fa6','1e3f74','6a94d4'),coat=('4a7cc4','2c5594'),jaw=1.02,neck=1.08,stub='4a3830',tired=1)
WIF=dict(skin=('f0cbb0','bc8a7a','8a5a54'),iris='5a7a4a',hair='braid',hk='a8542c',hl='e08a4c',hs='6e3018',cloth=('8c2438','5c1426','b8445a'),coat=('a63048','6e1a30'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='b84c4c')
def braid(c,s_=1,sway=0):
    """a thick braid over ONE shoulder; the wrong wife has it on the other side"""
    for j in range(8):
        x=-128+3*j+sway*j*.3;y=150+j*46;w=34-j*1.2
        for q in(-1,1):smooth(c,[(x,y-26),(x+q*w,y-20),(x+q*(w+3),y+12),(x+q*6,y+34),(x-q*5,y+16)]);fill(c,WIF['hk'] if q<0 else WIF['hs'],1,4);brush(c,[(x+q*8,y-12),(x+q*(w-8),y-4),(x+q*10,y+18)],3,WIF['hl'],.7)
    y+=40;path(c,[(x-20,y-12),(x+20,y-12),(x+17,y+10),(x-17,y+10)]);fill(c,'f0c04a',1,4);path(c,[(x-15,y+10),(x+15,y+10),(x+22,y+52),(x,y+64),(x-20,y+50)]);fill(c,WIF['hk'],1,4)
def wife(c,x,y,s,t,wrong=0,**k):
    c.save();c.translate(x,0);
    if wrong:
        c.scale(-1,1);l=k.get('look',(0,0));k['look']=(-l[0],l[1])
        for q in('turn','tilt'):k[q]=-k.get(q,0)
    path(c,[(-343*s,y+720*s),(343*s,y+720*s),(352*s,1600),(-352*s,1600)]);fill(c,WIF['cloth'][0],1,5);path(c,[(84*s,y+720*s),(343*s,y+720*s),(352*s,1600),(90*s,1600)]);fill(c,WIF['cloth'][1])
    act(c,WIF,0,y,s,t,**k);c.translate(0,y+1.6*sin(t*1.7));c.scale(s,s);braid(c,1,sin(t*1.2))
    rrect(c,-350,700,700,64,8);fill(c,WIF['cloth'][2],1,5);c.rectangle(84,703,264,58);fill(c,WIF['coat'][0]);el(c,0,732,30,38);fill(c,WIF['cloth'][2],1,5)
    for i in range(3):el(c,46,486+i*66,13,13);fill(c,'f0c04a',1,4);el(c,43,483+i*66,4,4);fill(c,'fff0b0')
    c.restore()
def horn(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-20,-14,40,28,4);fill(c,'f0c04a',1,4);brush(c,[(-18,-12),(0,4),(18,-12)],4,INK,1,1,1);c.restore()
def post(c,x,y,s,t,bag=1,**k):
    act(c,POS,x,y,s,t,**k);c.save();c.translate(x,y+1.6*sin(t*1.7));c.scale(s,s)
    d=k.get('turn',0)*8;c.translate(0,190);c.rotate(k.get('tilt',0));c.translate(0,-190);el(c,-8,-146,28,28);fill(c,'dfe4ea',1,4);horn(c,-8,-146,.95);c.restore()
    if bag:
        c.save();c.translate(x,y);c.scale(s,s);path(c,[(176,276),(222,290),(-190,770),(-256,770)]);fill(c,'8a5430',1,5);path(c,[(200,284),(222,290),(-190,770),(-214,770)]);fill(c,'5e3520');c.restore()
# ---------- places
def sky(c,a='8f9cc4',b='f2c8a8',e='d8c8cc'):vg(c,0,0,W,H,[(0,a),(.42,b),(.62,e),(1,'8a8ea0')])
def house(c,x,y,s,new=0,lit=0,num=None,seed=1,wall_=None):
    """front of a house: x middle, y ground, about 400 wide and 470 high"""
    r=random.Random(seed);c.save();c.translate(x,y);c.scale(s,s);w=wall_ or ('fbf6ee' if new else r.choice(['c8b48c','bca488','b8ac94']));ws='d8ccd0' if new else '8a7664'
    c.rectangle(96,-460,48,120);fill(c,'e08a68' if new else '7a4a3a',1,5)
    c.rectangle(-180,-290,360,290);fill(c,w,1,7);c.rectangle(70,-290,110,290);fill(c,ws);
    if not new:
        for i in range(7):X=r.uniform(-170,150);Y=r.uniform(-280,-40);smooth(c,[(X,Y),(X+30,Y+6),(X+36,Y+30),(X+10,Y+40),(X-10,Y+20)]);fill(c,'7a6858',.45)
    path(c,[(-220,-276),(0,-440),(220,-276)]);fill(c,'e4694a' if new else '7c4636',1,7);path(c,[(0,-440),(220,-276),(90,-276)]);fill(c,'b04434' if new else '52302a')
    for i in range(6):brush(c,[(-170+i*66,-282),(-85+i*33,-374)],3,INK,.45)
    el(c,0,-336,24,24);fill(c,'ffd98a' if lit else '3a3444',1,5)
    c.rectangle(-140,-226,112,112);k='ffd98a' if lit else '46506a';fill(c,k,1,7)
    if not lit:path(c,[(-140,-226),(-90,-226),(-140,-150)]);fill(c,'aab4cc',.6)
    brush(c,[(-84,-226),(-84,-114)],6,INK,1,1,1);brush(c,[(-140,-170),(-28,-170)],6,INK,1,1,1);c.rectangle(-150,-114,132,14);fill(c,'e8e0d4' if new else '94826c',1,4)
    c.rectangle(30,-206,104,206);fill(c,'3f8a86' if new else '5a4030',1,7);c.rectangle(46,-188,72,64);fill(c,'2e6a68' if new else '46301f',1,4)
    if not new:el(c,120,-96,7,7);fill(c,'e0b040',1,3)
    if num:rrect(c,-30+30,-262,72,42,6);fill(c,'f4ecd8',1,4);txt(c,str(num),36,-230,34,INK)
    if lit:glow(c,-84,-170,230,'ffd070',.55)
    c.restore()
def fog(c,t,y,k='e8dfe4',a=.5,n=7,s=1.,seed=1):
    r=random.Random(seed)
    for i in range(n):x=(r.uniform(300,1620)+t*r.uniform(-22,22));glow(c,x,y+r.uniform(-30,40)+8*sin(t+i),r.uniform(260,420)*s,k,a*r.uniform(.5,1),.34)
def ground(c,y):vg(c,0,y,W,H-y,[(0,'9a93a0'),(1,'5a566a')]);[brush(c,[(600+i*61,y+26+(i*37)%90),(650+i*61,y+24+(i*37)%90)],5,'c4bcc4',.5) for i in range(12)]
def street_(c):
    sky(c);glow(c,960,470,700,'ffd8a0',.55)
    for i in range(9):house(c,480+i*120,600,.34,0,0,None,i+20,'a49cac')
    ground(c,640)
def S_hook(c,t,u,d):
    """the new house pushes itself up between the old ones"""
    q=ss(u,-.75,1.15);q=q if u<1.15 else 1+.02*math.exp(-(u-1.15)*7)*sin((u-1.15)*30);sh=5*(1-ss(u,1.0,1.3));cam(c,1.04+.03*u,960,480,sh*sin(u*63),sh*.7*sin(u*71));bgp(c,'street_');fog(c,t,560,a=.35)
    house(c,660,800,1.05,0,0,None,2);house(c,1262,800,1.05,0,0,None,5)
    c.save();c.rectangle(0,0,W,830);c.clip();house(c,960,820+470*1.12*(1-q),1.12,1,u>1.25,None,3);c.restore()
    r=random.Random(4);p=1-ss(u,1.1,1.6)
    path(c,[(720,836),(740,806),(800,822),(860,800),(930,824),(1000,800),(1070,822),(1130,802),(1196,836)]);fill(c,'5a4a48',1,6)
    for i in range(22):
        w=(u*1.5+r.random())%1;x=960+r.uniform(-240,240)*(1+.35*w);h=r.uniform(60,190);Y=815-h*4*w*(1-w);z=r.uniform(6,16);path(c,[(x-z,Y),(x,Y-z),(x+z,Y-2),(x+z*.4,Y+z)]);fill(c,'6a5650',p,3)
    for i in range(6):glow(c,740+i*88,810+10*sin(t*3+i),150,'d8c8c4',.55*p,.6)
    fog(c,t,850,a=.5,seed=3)
    # counter
    k=u>1.15;b=1+.35*math.exp(-max(0,u-1.15)*6)*k;c.save();c.translate(960,140);c.scale(b,b);rrect(c,-190,-84,380,150,22);fill(c,'1e2c4a',1,8);rrect(c,-176,-70,352,122,14);line(c,4,'dfe4ea');txt(c,('42' if k else '41')+' HÁZ',0,24,92,'ffd24a' if k else 'ffffff');c.restore();vig(c,.25)
def hill(c):
    sky(c,'7f8cb8','e8bfae','b8b4c4');path(c,[(0,240),(500,150),(960,110),(1420,150),(W,240),(W,1090),(0,1090)]);fill(c,'74806e',1,6);path(c,[(1100,118),(1420,150),(W,240),(W,1090),(1280,1090)]);fill(c,'566254')
    for n in range(6):y=262+n*92;brush(c,[(560,y+8),(960,y-4),(1360,y+8)],16+n*2,'b0a8a4',.8,1,1)
def S_hill(c,t,u,d):
    """six rows of seven: forty-two"""
    cam(c,1.02+.06*u,960,430);bgp(c,'hill');P=4*7+3
    for n in range(6):
        for i in range(7):
            x=960+(i-3)*(74+n*3);y=256+n*92-6*(1-((i-3)/3)**2);j=n*7+i
            if j==24:
                q=ss(u,.1,.5);h=q+.25*sin(q*pi);c.save();c.translate(x,y);c.scale(1,max(.02,h));c.translate(-x,-y);glow(c,x,y-30,120,'ffd070',.8*q);house(c,x,y,.205,1,1,None,3);c.restore()
            else:house(c,x,y,.185,0,0,None,j)
        fog(c,t,300+n*92,a=.17,n=4,s=.7,seed=n)
    vig(c,.4)
def lane_(c):
    sky(c);glow(c,1100,420,640,'ffd8a0',.6)
    for i in range(5):house(c,480+i*250,690,.72,0,0,None,i+3)
    ground(c,690)
def S_post(c,t,u,d):
    cam(c,1.03+.03*u,960,470);c.save();c.translate(-60*u,0);bgp(c,'lane_',4);c.restore();fog(c,t,640,a=.45);b=abs(sin(u*5.2));post(c,960,400-10*b,.98,t,look=(lerp(.0,.5,ss(u,.8,1.1)),0),brow=-.1,smile=.5,tilt=.02*sin(u*5.2))
    for i in range(3):q=((u*.8+i*.33)%1);el(c,1020+90*q,520-60*q,18+44*q,12+30*q);fill(c,'ffffff',.32*(1-q))
    vig(c,.35)
def S_split(c,t,u,d):
    """yesterday above, today below"""
    k=VO['a2']+D['a2'][0]*.70;on=t>k-.15
    for m,(y0,s_,n) in enumerate((('TEGNAP','41',0),('MA','42',1))):
        c.save();Y=0 if not m else 415;c.rectangle(0,Y,W,412);c.clip();a=1 if not m else ss(t,k-.35,k-.1)
        c.save();c.translate(0,Y);vg(c,0,0,W,420,[(0,'5a6a9a' if not m else '8f9cc4'),(.7,'a8a0b8' if not m else 'f2c8a8'),(1,'8a8a9c')]);c.rectangle(0,350,W,100);fill(c,'78727f')
        for i in(-1,1):house(c,960+i*216,370,.62,0,0,None,2 if i<0 else 5)
        if m and a>0:house(c,960,370+290*(1-a),.64,1,1,None,3)
        if m:c.rectangle(0,372,W,60);fill(c,'78727f')
        if not m:brush(c,[(880,362),(960,356),(1040,363)],7,'5a6a4a',1,.5,.5)
        fog(c,t+m*5,380,a=.35,n=5,s=.8,seed=m)
        if not m or a>.0:rrect(c,672,18,214,64,10);fill(c,'1e2c4a',1,6);txt(c,y0,779,66,44,'ffffff');rrect(c,1124,14,124,92,12);fill(c,'c03a2c' if m else '1e2c4a',a,6);txt(c,s_,1186,86,76,'ffffff',a=a)
        c.restore();c.restore()
    c.rectangle(0,408,W,12);fill(c,'f4ecd8',1,5);c.rectangle(0,828,W,300);fill(c,'34303f');vig(c,.25)
def newfront(c):
    sky(c);glow(c,960,360,760,'fff0d0',.6);house(c,560,780,1.3,0,0,None,2);house(c,1420,780,1.3,0,0,None,5);ground(c,770)
def S_new(c,t,u,d):
    cam(c,1.02+.11*u,985,450);bgp(c,'newfront',2);fog(c,t,640,a=.4);house(c,960,790,1.42,1,0,42,3);path(c,[(990,790),(1160,790),(1250,1080),(900,1080)]);fill(c,'e8dcd4',.8,5);fog(c,t,850,a=.6,seed=5);vig(c,.4)
def S_win(c,t,u,d):
    k=VO['a3']+D['a3'][0]*.62;on=t>k;fl=(.35 if on and t<k+.28 and int(t*18)%2 else 1)*on;cam(c,1.02+.04*u,960,430);c.rectangle(0,0,W,H);fill(c,'f4ece4');vg(c,0,0,W,H,[(0,'cfc4cc',.9),(1,'9a90a4',.9)])
    for y in range(40,H,92):brush(c,[(0,y),(W,y+2)],3,'a89cac',.7,1,1)
    c.rectangle(690,110,540,620);fill(c,'fbf6ee',1,9);c.rectangle(724,144,472,552);fill(c,'2a3048',1,7);c.save();c.rectangle(724,144,472,552);c.clip()
    if fl:
        vg(c,724,144,472,552,[(0,'ffe6a4',fl),(1,'f0a850',fl)]);x=lerp(560,985,ss(t,k+.1,E1('a3')+.15));c.save();c.translate(x,360);c.scale(.95,.95)
        # her shadow, braid on one side
        path(c,[(0,-150),(-80,-150,-104,-90,-100,-10),(-98,60,-62,118,-40,130),(-40,180),(-60,216,-210,226,-270,300),(-310,400,-320,560,-320,700),(320,700),(320,560,310,400,270,300),(210,226,60,216,40,180),(40,130),(62,118,98,60,100,-10),(104,-90,80,-150,0,-150)]);fill(c,'5a2418',.9*fl)
        for j in range(6):el(c,104,110+j*40,30,25);fill(c,'5a2418',.88*fl)
        c.restore()
        for q in(-1,1):path(c,[(960+q*240,144),(960+q*150,144),(960+q*190,400,960+q*170,560,960+q*196,700),(960+q*240,700)]);fill(c,'d8a060',.8*fl,4)
    else:path(c,[(724,144),(900,144),(724,420)]);fill(c,'aab4cc',.3)
    c.restore();c.rectangle(951,144,18,552);fill(c,'fbf6ee',1,5);c.rectangle(724,340,472,16);fill(c,'fbf6ee',1,5);c.rectangle(660,726,600,36);fill(c,'fbf6ee',1,7);glow(c,960,420,620,'ffd070',.5*fl);dim(c,'141a34',.32*(1-fl));vig(c,.45)
def shelf_(c):
    vg(c,0,0,W,H,[(0,'5a6a5c'),(1,'2c3a34')]);c.rectangle(600,40,720,740);fill(c,'7a5236',1,9)
    r=random.Random(5)
    for i in range(3):
        for j in range(3):
            x=640+i*216;y=78+j*232;n=34+j*3+i;c.rectangle(x,y,204,170);fill(c,'2c1c16',1,6);c.rectangle(x,y+172,204,42);fill(c,'e8d8b0',1,5);txt(c,str(n),x+102,y+207,36,INK)
            if n==35:c.rectangle(x+34,y+14,136,150);fill(c,'f4ecd8',1,4);[txt(c,a_,x+102,y+b_,z_,'c03a2c') for a_,b_,z_ in(('TILOS',58,34),('NEVETNI',94,26),('20:00 UTÁN',130,19))]
            elif n!=42:
                for m in range(r.randint(3,5)):c.save();c.translate(x+30+m*30,y+168);c.rotate(r.uniform(-.12,.16));c.rectangle(0,-124,22,124);fill(c,r.choice(['f4ecd8','e4d8c0','c8d8e4','e8c0a8']),1,4);c.restore()
def slot42(c,t,tape=1,let=0):
    x,y=1072,542
    for a,b in((0,0),(204,0),(0,170),(204,170)):
        for m in range(4):brush(c,[(x+a,y+b),(x+a+(60-m*14)*(1 if not a else -1),y+b+(12+m*16)*(1 if not b else -1))],2.5,'d8d8dc',.5)
    if let>0:c.save();c.translate(x+100,y+168-20*let);c.rotate(-.10+.03*sin(t*22)*(let<1));c.rectangle(-84,-110*let-6,168,112);fill(c,'fff8e6',1,6);brush(c,[(-82,-110*let-4),(0,-110*let+58),(82,-110*let-4)],5,INK,.8,1,1);el(c,0,-110*let+58,15,15);fill(c,'c03a2c',1,4);c.restore();c.rectangle(x,y+172,204,42);fill(c,'e8d8b0',1,5);txt(c,'42',x+102,y+207,36,'c03a2c')
def S_rule(c,t,u,d):
    q=ss(u,0,d);cam(c,1.02+.42*ss(u,.3,1.7),lerp(960,1110,ss(u,.3,1.7)),lerp(430,590,ss(u,.3,1.7)));bgp(c,'shelf_');slot42(c,t)
    # red tape cross
    k=VO['a4']+D['a4'][0]*.62;a,b=ss(t,k,k+.14),ss(t,k+.2,k+.34)
    for A,(x0,y0,x1,y1) in((a,(1060,540,1290,715)),(b,(1290,540,1060,715))):
        if A>0:c.set_line_cap(C.LINE_CAP_BUTT);[(c.new_path(),c.move_to(x0,y0),c.line_to(lerp(x0,x1,A),lerp(y0,y1,A)),c.set_line_width(w),col(c,kk),c.stroke()) for w,kk in((40,INK),(30,'d8362c'))]
    vig(c,.5)
def S_letter(c,t,u,d):
    cam(c,1.42+.08*u,1130,650);bgp(c,'shelf_');q=ss(u,.05,.5);slot42(c,t,1,q)
    for (x0,y0,x1,y1) in((1060,540,1112,580),(1290,540,1236,581),(1060,715,1110,677),(1290,715,1240,678)):[(c.new_path(),c.move_to(x0,y0),c.line_to(x1,y1),c.set_line_cap(C.LINE_CAP_BUTT),c.set_line_width(w),col(c,kk),c.stroke()) for w,kk in((40,INK),(30,'d8362c'))]
    glow(c,1172,610,240,'fff0c0',.5*q);vig(c,.5)
def S_name(c,t,u,d):
    cam(c,1.03+.09*u,960,420);bgp(c,'shelf_',8);dim(c,'101828',.35);c.save();c.translate(960,310);c.rotate(-.05+.01*sin(t*3));c.rectangle(-262,-160,540,350);fill(c,'0a0810',.45);c.rectangle(-276,-176,540,350);fill(c,'fff8e6',1,8)
    rrect(c,152,-152,92,104,4);fill(c,'2f8a84',1,5);house(c,198,-62,.17,1,1,None,3);[(el(c,150,-90,r,r),line(c,4,'5a4a6a',.7)) for r in(34,46)]
    for s,y,z,k in(('Somlai Áron',-22,66,'1e3a78'),('Homályvár',56,50,'1e3a78'),('42.',134,66,'c03a2c')):txt(c,s,-34,y,z,k,font='Comic Relief')
    c.restore()
    for f in(-1,1):grip(c,{**POS,'cloth':('2f5fa6','1e3f74','dfe4ea')},960+f*250,490,1.05,f)
    # his badge says the same
    c.save();c.translate(960,630);c.rotate(.02);rrect(c,-200,-46,400,92,12);fill(c,'dfe4ea',1,6);horn(c,-150,0,1.2);txt(c,'SOMLAI ÁRON',32,16,38,'1e2c4a');c.restore();vig(c,.45)
def porch(c):
    vg(c,0,0,W,H,[(0,'fbf6ee'),(1,'c8bcc8')])
    for y in range(40,900,92):brush(c,[(0,y),(W,y+2)],3,'b8acb8',.7,1,1)
    c.rectangle(0,900,W,190);fill(c,'a89ca4',1,7);c.rectangle(696,40,528,872);fill(c,'fffdf6',1,9)
def leaf(c,o,x=726,y=70,w=468,h=836):
    """door leaf, opens inward; NO handle"""
    ww=w*(1-o*.86);e=o*46;path(c,[(x,y),(x+ww,y+e),(x+ww,y+h-e),(x,y+h)]);fill(c,'3f8a86',1,8);c.save();path(c,[(x,y),(x+ww,y+e),(x+ww,y+h-e),(x,y+h)]);c.clip();c.rectangle(x+ww*.68,y,ww*.32,h);fill(c,'2e6a68')
    for yy,hh in((.08,.30),(.46,.44)):
        for q in(.10,.55):c.rectangle(x+ww*q,y+h*yy,ww*.35,h*hh);fill(c,'337570',1,5)
    c.restore()
def num42(c):rrect(c,900,86,120,74,10);fill(c,'f4ecd8',1,6);txt(c,'42',960,144,58,'c03a2c')
def inside(c):
    vg(c,0,0,W,H,[(0,'f0b868'),(.7,'c87c40'),(1,'8a4c30')])
    for x in range(620,1320,56):c.rectangle(x,0,22,620);fill(c,'e0a050',.45)
    glow(c,960,120,620,'fff0b0',.7);path(c,[(900,0),(1020,0),(1060,90),(860,90)]);fill(c,'fff0b0',1,6)
    c.rectangle(560,620,800,460);fill(c,'7a4a30',1,6)
    for x in(690,1140):c.rectangle(x,190,110,140);fill(c,'8a5a34',1,6);c.rectangle(x+14,204,82,112);fill(c,'f4e8d0',1,3)
def table(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-300,0,600,46,12);fill(c,'e8d8b8',1,6);c.rectangle(-250,46,34,300);fill(c,'6a4028',1,5);c.rectangle(216,46,34,300);fill(c,'6a4028',1,5)
    for q in(-1,1):path(c,[(q*140-90,-44),(q*140+90,-44),(q*140+50,6),(q*140-50,6)]);fill(c,'f8f4ec',1,6);el(c,q*140,-44,90,20);fill(c,'e89a30',1,5)
    c.restore()
def steam(c,x,y,s,t):
    for q in(-1,0,1):p=(t*.5+q*.33)%1;brush(c,[(x+q*26*s,y-p*40*s),(x+(q*26+16*sin(t*2+q))*s,y-(40+p*60)*s),(x+(q*26-8)*s,y-(90+p*80)*s)],9*s,'ffffff',.55*(1-p),.1,.1)
def S_knock(c,t,u,d):
    k=VO['a7']+.05;n=t-k;hit=max(0,sin(n*2*pi*3.4)) if 0<n<.88 else 0;cam(c,1.04+.05*u,960,430,3*hit,0);bgp(c,'porch');leaf(c,0);num42(c);fog(c,t,840,a=.4)
    x,y=880,700;back(c,POS,x,y,.95,t);c.save();c.translate(x,y+1.5*sin(t*1.7));c.scale(.95,.95);P=[(-146,-60),(-160,-190,-90,-262,0,-262),(90,-262,160,-190,146,-60),(60,-30,-60,-30,-146,-60)];path(c,P);fill(c,POS['cap'][0],1,6);c.save();path(c,P);c.clip();smooth(c,[(50,-280),(90,-120),(60,0),(220,0),(220,-280)]);fill(c,POS['cap'][1]);c.restore();c.restore()
    grip(c,{**POS,'cloth':('2f5fa6','1e3f74','dfe4ea')},1100-12*hit,420-24*hit,.95,-1)
    if hit>.6:[brush(c,[(1092+92*cos(a),350+70*sin(a)),(1092+140*cos(a),350+106*sin(a))],9,'c03a2c',.95) for a in(-2.6,-2.0,-1.4,-.8)]
    vig(c,.4)
def doorway(c,t,fn,o=1):
    bgp(c,'porch');c.save();c.rectangle(726,70,468,836);c.clip();ps(c,B('inside',3));fn(c);c.restore();c.rectangle(726,70,468,836);line(c,8)
    if o<1:leaf(c,o)
def S_open(c,t,u,d):
    q=ss(u,.1,.75);cam(c,1.03+.05*u,960,430)
    def fn(c):table(c,1010,560,.5,t);wife(c,960,360,.72,t,1,smile=1.1*ss(u,.6,.9),look=(0,0),lid=.0,brow=-.1)
    doorway(c,t,fn,q);glow(c,960,420,560,'ffd070',.5*q);path(c,[(726,906),(1194,906),(1330,1080),(590,1080)]);fill(c,'ffd070',.35*q);vig(c,.35)
def kitchen(c):
    vg(c,0,0,W,H,[(0,'9cc0c4'),(1,'4c7480')])
    for y in range(520,760,60):
        for x in range(600,1330,60):c.rectangle(x,y,57,57);fill(c,'dcecec' if (x+y)//60%2 else 'b8d4d8',1,2.5)
    c.rectangle(700,60,250,320);fill(c,'f4f0e4',1,8);c.rectangle(718,78,214,284);vg(c,718,78,214,284,[(0,'8f9cc4'),(1,'f2c8a8')]);brush(c,[(825,78),(825,362)],9,'f4f0e4',1,1,1);c.rectangle(1010,90,230,190);fill(c,'e8dcc0',1,7);brush(c,[(1125,90),(1125,280)],5,INK,1,1,1);[(el(c,1125+q*18,190,7,7),fill(c,'c89a4a',1,3)) for q in(-1,1)];c.rectangle(0,740,W,360);fill(c,'5a4a44',1,6)
def S_robe(c,t,u,d):
    """this morning at home: the memory"""
    cam(c,1.02+.04*u,960,420);bgp(c,'kitchen',3);wife(c,960,330,.80,t,0,smile=1.0,brow=-.1);dim(c,'fff0d8',.12);rrect(c,692,30,330,70,12);fill(c,'2a5a66',1,6);txt(c,'MA REGGEL, OTTHON',857,76,29,'ffffff');vig(c,.4,(1,.95,.85))
def S_smile(c,t,u,d):
    cam(c,1.02+.10*u,960,430);bgp(c,'inside',4);wife(c,960,400,1.12,t,1,smile=1.0+.9*ss(u,.2,d),brow=0,wide=.35*ss(u,.2,d),bl=0);rrect(c,712,30,150,70,12);fill(c,'c03a2c',1,6);txt(c,'MOST',787,78,38,'ffffff');vig(c,.4)
def S_wa(c,t,u,d):
    k=VO['wa']+D['wa'][0]*.45;cam(c,1.02+.03*u,960,430);bgp(c,'inside',3);wife(c,900,410,.98,t,1,mouth=tk('wa',t),look=(.05,0),tilt=.05*ss(t,k-.3,k),brow=-.2,smile=.8*(1-tk('wa',t)));q=ss(t,k-.35,k);w=sin((t-k)*8)*.22*q;palm(c,{**WIF},1170,lerp(1100,640,q),.86,-.15+w,1);vig(c,.4)
def dinner(c):
    ps(c,layer(inside));table(c,960,470,1.02,0)
    c.rectangle(1050,300,0,0)
def S_soup(c,t,u,d):
    """two plates; one chair pulls itself out"""
    q=ss(u,.35,.85);cam(c,1.03+.06*u,960,420);bgp(c,'inside',2);x=lerp(1090,1180,q);c.save();c.translate(x,90);c.rotate(0);rrect(c,-62,250,124,240,16);fill(c,'6a4028',1,7);[ (c.rectangle(-40+i*30,274,18,190),fill(c,'8a5a34',1,4)) for i in range(3)];c.restore();table(c,960,570,1.0,t);steam(c,820,520,1.2,t);steam(c,1100,520,1.2,t);vig(c,.5)
def stepbg(c):
    vg(c,0,0,W,H,[(0,'e8a050'),(.33,'c87c40'),(.331,'b8acb4'),(1,'8a8292')])
    for i in range(12):brush(c,[(960+(i-6)*110,350),(960+(i-6)*80,0)],4,INK,.5,1,1)
    c.rectangle(0,336,W,40);fill(c,'fffdf6',1,8);rrect(c,690,410,540,280,14);fill(c,'6a5a3c',1,7);[(c.rectangle(712,436+i*62,496,26),fill(c,'c8a85a')) for i in range(4)]
def S_step(c,t,u,d):
    k=VO['b1']+D['b1'][0]*.30;q=ss(u,0,.55);buzz=t>k;j=3*sin(t*75) if buzz and (t-k)%.9<.55 else 0;cam(c,1.03+.05*u,960,430,j,0);bgp(c,'stepbg');glow(c,960,120,520,'ffd070',.6)
    def boot(x,y):
        path(c,[(x-52,y+150),(x+56,y+150),(x+78,1200),(x-70,1200)]);fill(c,'2a3a5c',1,7);path(c,[(x+14,y+150),(x+56,y+150),(x+78,1200),(x+24,1200)]);fill(c,'1a2640');smooth(c,[(x-58,y+170),(x-66,y+40),(x-40,y-50),(x,y-72),(x+42,y-50),(x+68,y+40),(x+60,y+170),(x,y+190)]);fill(c,'3a2a26',1,7);smooth(c,[(x+16,y-62),(x+42,y-50),(x+68,y+40),(x+60,y+170),(x+20,y+180)]);fill(c,'20161a');[brush(c,[(x-30,y+40+i*34),(x+30,y+36+i*34)],7,'c8a878',1,1,1) for i in range(3)]
    el(c,1050,lerp(560,330,q)+60,80,120);fill(c,'2a1a1a',.35);boot(850,520);boot(1050,lerp(560,300,q))
    if buzz:
        w=(t-k)%.9
        for q_ in(-1,1):
            for i in range(3):brush(c,[(960+q_*(150+i*44),590-40),(960+q_*(172+i*44),590),(960+q_*(150+i*44),590+40)],10,'ffd24a',max(0,1-abs(w*3.4-i*.5)*.8),.6,.6)
        c.save();c.translate(960,590+j);c.rotate(.04*j);rrect(c,-62,-100,124,200,18);fill(c,'14161f',1,7);rrect(c,-50,-86,100,166,10);fill(c,'50ff90');c.save();c.rotate(-.7);rrect(c,-34,-12,68,24,12);fill(c,'14161f');c.restore();c.restore()
    vig(c,.4)
def S_phone(c,t,u,d):
    """her picture on the phone, and she herself behind it: mirrored"""
    j=2.5*sin(t*75)*((t*1.1)%1<.55);cam(c,1.02+.05*u,960,430);bgp(c,'porch',4);c.save();c.rectangle(985,0,400,1100);c.clip();ps(c,B('inside',3));wife(c,1148,330,.62,t,1,smile=1.7,wide=.4,bl=0);c.restore();brush(c,[(985,0),(985,1080)],22,'fffdf6',1,1,1);line(c,1)
    c.save();c.translate(846+j,420);c.rotate(-.03);rrect(c,-156,-330,312,660,40);fill(c,'14161f',1,8);rrect(c,-138,-310,276,620,26);c.save();c.clip();vg(c,-138,-310,276,620,[(0,'2a5a66'),(1,'12282e')])
    txt(c,'BEJÖVŐ HÍVÁS',0,-262,27,'c8e8ec');el(c,0,-90,122,122);c.save();c.clip();c.rectangle(-140,-230,280,280);fill(c,'9cc0c4');wife(c,0,-116,.44,1,0,smile=1,bl=0);c.restore();el(c,0,-90,122,122);line(c,8,'ffffff');txt(c,'Feleségem',0,98,46,'ffffff')
    for q,k in((-1,'e0402c'),(1,'40c870')):
        p=1+.08*sin(t*12)*(q>0);el(c,q*70,212,44*p,44*p);fill(c,k,1,5);c.save();c.translate(q*70,212);c.rotate(2.3 if q<0 else -.8);rrect(c,-24,-8,48,16,8);fill(c,'ffffff');c.restore()
    c.restore();c.restore();P={**POS,'cloth':('2f5fa6','1e3f74','dfe4ea')};grip(c,P,862+j,750,1.25,1);vig(c,.45)
def S_look(c,t,u,d):
    q=ss(u,.25,.5);cam(c,1.05+.09*u,960,430);bgp(c,'lane_',6);post(c,960,430,1.16,t,look=(0,lerp(1.1,-.1,q)),wide=1.1*q,brow=-1.0*q,mouth=.14*q,bl=0,lid=.25*(1-q));glow(c,960,1000,640,'ffd070',.35);v=u*40;path(c,[(1060,330+v),(1048,356+v,1052,370+v,1062,370+v),(1072,370+v,1074,354+v,1060,330+v)]);fill(c,'e4f6ff',.95,3);vig(c,.5)
def cell(c,x,y,r=.1):c.save();c.translate(x,y);c.rotate(r);rrect(c,-34,-104,68,200,14);fill(c,'14161f',1,6);c.restore()
def S_home(c,t,u,d):
    cam(c,1.03+.04*u,960,430);bgp(c,'kitchen',3);wife(c,960,410,1.05,t,0,mouth=tk('wb',t),brow=-1.0,wide=.35,look=(-.4*sin(u*1.4),0),tilt=.03);cell(c,1102,450,.12);grip(c,{**WIF},1120,500,.86,1);dim(c,'203048',.12);vig(c,.5)
def S_ear(c,t,u,d):
    k=VO['wb']+D['wb'][0]*.62;cam(c,1.06+.08*u,960,430);bgp(c,'lane_',6);glow(c,700,700,620,'ffd070',.5);q=ss(u,.35,.8);post(c,940,420,1.08,t,look=(lerp(.2,-1,q),0),turn=-.2*q,wide=1.1,brow=-1.1,mouth=.12,bl=0);cell(c,1090,470,.12);grip(c,{**POS,'cloth':('2f5fa6','1e3f74','dfe4ea')},1108,520,.92,1)
    # a hand comes into the picture, very gently
    z=ss(u,.7,d);palm(c,WIF,lerp(560,752,z),lerp(1000,760,z),1.0,.32,1,backside=1);vig(c,.55)
def S_end(c,t,u,d):
    q=ss(u,.0,.9);fl=.55 if int(t*15)%11==0 else 1;cam(c,1.03+.09*u,960,400)
    def fn(c):wife(c,960,350,1.0,t,1,smile=1.6+1.2*q,wide=.8*q,brow=.25,bl=0,tilt=.10*q)
    doorway(c,t,fn);dim(c,'1a0a20',.18 if fl==1 else .5);vig(c,.6);a=ss(u,.22,.38);c.save();c.identity_matrix();c.rectangle(0,1230,OW,390);fill(c,'0c0814',.82*a);p=1+.03*sin(u*9);txt(c,'BEMÉSZ',540,1346,118*p,'ffd24a',a=a);txt(c,'vagy',540,1414,54,'ffffff',a=a);txt(c,'ELFUTSZ?',540,1532,118*p,'ff5a3a',a=a);c.restore()
def E1(k):return VO[k]+D[k][0]
for k,v in list(globals().items()):
    if callable(v) and k not in('main','B','OW'):M.__dict__[k]=v
M.COL['wa']=(1,.72,.62);M.COL['wb']=(.66,.92,1)
def plan():
    """cut list: start of each line, then each shot's end written out"""
    t=0;SH=[]
    def shot(f,e):SH.append((f,e))
    V={};V['a1']=.05;e=V['a1']+D['a1'][0];shot(S_hook,2.35);shot(S_hill,e+.45)
    def say(k,at):V[k]=at;return at+D[k][0]
    s=e+.55;e=say('a2',s);w=D['a2'][0];shot(S_post,s+w*.29);shot(S_split,e+.55)
    s=e+.65;e=say('a3',s);w=D['a3'][0];shot(S_new,s+w*.58);shot(S_win,e+.75)
    s=e+.85;e=say('a4',s);shot(S_rule,e+.5)
    s=e+.95;e=say('a5',s);shot(S_letter,e+.25)
    s=e+.45;e=say('a6',s);shot(S_name,e+1.2)
    s=e+1.35;e=say('a7',s);shot(S_knock,e+1.0)
    s=e+1.7;e=say('a8',s);shot(S_open,e+.35)
    s=e+.5;e=say('a9',s);w=D['a9'][0];shot(S_robe,s+w*.52);shot(S_smile,e+.9)
    s=e+1.05;e=say('wa',s);shot(S_wa,e+.15);shot(S_soup,e+2.1)
    s=e+2.5;e=say('b1',s);shot(S_step,e+.4)
    s=e+.6;e=say('b2',s);shot(S_phone,e+.55);shot(S_look,e+2.3)
    s=e+2.5;e=say('wb',s);w=D['wb'][0];shot(S_home,s+w*.32);shot(S_ear,e+.15);shot(S_end,e+2.6)
    SHOTS=[(f,[],0) for f,_ in SH];M.SHOTS=SHOTS;M.SC.clear();VO.clear();M.EN.clear();a=0
    for i,(f,e) in enumerate(SH):e=round(e*F)/F;M.SC.append((i,a,e));a=e
    for k,s in V.items():VO[k]=s;M.EN[k]=s+D[k][0]
    M.DUR=a
plan()
if __name__=='__main__':
    if sys.argv[1]=='x':   # x SHOT:seconds ... : single frames
        o=[cv2.resize(M.frame(int(a),M.SC[int(a)][1]+float(b)),(360,640),interpolation=cv2.INTER_AREA) for a,b in(z.split(':') for z in sys.argv[3:])];cv2.imwrite(sys.argv[2],np.hstack(o)[:,:,::-1])
    else:
        if sys.argv[1]=='info':[print(i,M.SHOTS[i][0].__qualname__,round(a,2),round(b-a,2)) for i,a,b in M.SC]
        M.main()
