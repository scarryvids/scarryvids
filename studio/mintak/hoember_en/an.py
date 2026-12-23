from chars import *
import hashlib
YO=ST('f6c9a4','e2a27f','6b4326','8e5f3a','spiky','2f7fb8','235f8c','34406e','c9d2e8')
LI=ST('f6c9a4','e2a27f','d9a441','f0c465','pony','e07fa8','bd5f88','6f5aa8','f3efe6')
NE=ST('a86f49','87542f','1f1b22','3a3440','curly','f0b429','cc8f1c','3f5a48','f3efe6')
def dim(c,k,a):c.save();c.identity_matrix();c.rectangle(0,0,W,H);col(c,k,a);c.fill();c.restore()
def cam(c,z,x=540,y=900,dx=0,dy=0):c.translate(540+dx,900+dy);c.scale(z,z);c.translate(-x,-y)
def spot(c,x,y,r0,r1,k,a):
    c.save();c.identity_matrix();g=C.RadialGradient(x,y,r0,x,y,r1);g.add_color_stop_rgba(0,*k,0);g.add_color_stop_rgba(1,*k,a);c.set_source(g);c.rectangle(0,0,W,H);c.fill();c.restore()
def snow(c,t,n=90,a=.9,sp=1,z=1):
    r=random.Random(5)
    for i in range(n):
        x,y,v,q=r.random(),r.random(),r.uniform(90,240)*sp,r.uniform(3,9)*z;el(c,(x*W+30*sin(t*1.3+i)+t*18)%(W+40)-20,(y*H+t*v)%(H+40)-20,q,q);col(c,(1,1,1),a*(.45+.05*q));c.fill()
SKY=dict(night=('0b1034','2c3a78'),eve=('3a3270','f08f6a'),morn=('8fb4e6','ffe0c8'),spring=('6fc0f0','e2f6ff'))
SNW=dict(night=('8ea4dc','5f74b4'),eve=('dcd6f4','a59acb'),morn=('f3f8ff','bccdec'),spring=('f3f8ff','bccdec'))
GR=('86cf62','4f9c46')
def sky(c,m,t):
    vgrad(c,-600,-300,W+2400,1200,[(0,hx(SKY[m][0])),(1,hx(SKY[m][1]))])
    if m=='night':
        r=random.Random(3)
        for i in range(60):el(c,r.uniform(-100,1180),r.uniform(-100,620),2.6,2.6);col(c,(1,1,1),.35+.5*abs(sin(t*1.5+i)));c.fill()
        glow(c,800,250,360,(.8,.88,1),.5);el(c,800,250,74,74);fs(c,hx('f4f1da'),7);el(c,776,236,14,12);col(c,hx('d8d3b4'));c.fill();el(c,820,274,19,16);c.fill()
    elif m!='eve':
        glow(c,230,250,460,(1,.95,.7),.7)
        if m=='spring':
            el(c,230,250,80,80);fs(c,hx('ffd84a'),8)
        for x,y in((760,230),(330,470),(1010,480)):
            x+=8*t%60
            for a,b,q in((-70,10,48),(0,-14,66),(70,12,46)):el(c,x+a,y+b,q,q*.72);col(c,(1,1,1),.85);c.fill()
def tree(c,x,y,s,m):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-14,-40,28,60,4);fs(c,hx('5a3a2a'),7)
    for i,(w,yy) in enumerate(((110,-30),(88,-110),(62,-185))):
        poly(c,[(-w,yy),(w,yy),(0,yy-130)]);fs(c,hx('2f6f55' if m!='night' else '1f4458'),7)
        if m!='spring':poly(c,[(-w*.42,yy-76),(w*.42,yy-76),(0,yy-130)]);col(c,hx(SNW[m][0]));c.fill()
    c.restore()
def house(c,x,y,s,wall,roof,m,lit=1,door='7a3b2a',num=None,extra=None):
    # y = ground line, width 560
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-280,-400,560,400);fs(c,hx(wall),9);c.save();c.rectangle(-280,-400,560,400);c.clip()
    for i in range(1,8):c.move_to(-280,-400+i*52);c.line_to(280,-400+i*52);col(c,INK,.13);c.set_line_width(5);c.stroke()
    c.restore();c.rectangle(150,-690,70,170);fs(c,hx('8a5145'),9);poly(c,[(-330,-392),(330,-392),(190,-640),(-190,-640)]);fs(c,hx(roof),9)
    if m!='spring' or lit=='snow':
        c.move_to(-336,-392);[c.curve_to(-336+i*96,-350,-300+i*96,-350,-240+i*96,-398) for i in range(7)];c.line_to(196,-650);c.curve_to(80,-672,-80,-672,-196,-650);c.close_path();fs(c,hx(SNW[m][0]),8)
    yl=hx('ffd977') if lit==1 else hx('27304e')
    for wx in(-180,180):
        for wy in(-330,):
            rr(c,wx-66,wy,132,140,8);fs(c,yl,9);c.move_to(wx,wy);c.line_to(wx,wy+140);c.move_to(wx-66,wy+70);c.line_to(wx+66,wy+70);col(c,INK);c.set_line_width(7);c.stroke()
            if lit==1:glow(c,wx,wy+70,170,(1,.8,.4),.35)
    rr(c,-56,-230,112,230,10);fs(c,hx(door),9);el(c,34,-112,8,8);fs(c,hx('f0c24f'),4)
    if num:rr(c,-36,-292,72,46,8);fs(c,(.97,.95,.88),6);txt(c,num,0,-256,36,INK,'Poppins')
    if extra:extra(c)
    c.restore()
def ground(c,m,y=760,col2=None):
    a,b=col2 or SNW[m];c.move_to(-300,y+20);c.curve_to(100,y-30,400,y+26,700,y-6);c.curve_to(900,y-26,1200,y+16,1400,y);c.line_to(2700,y);c.line_to(2700,2300);c.line_to(-300,2300);c.close_path();g=C.LinearGradient(0,y,0,1900);g.add_color_stop_rgb(0,*hx(a));g.add_color_stop_rgb(1,*hx(b));c.set_source(g);c.fill_preserve();col(c,INK,.8);c.set_line_width(7);c.stroke()
def yard(c,m,t):
    "view from inside the house to the street"
    sky(c,m,t);lt=1 if m in('night','eve') else 0
    house(c,150,770,.62,'c9705a','4a4f74',m,lt);house(c,585,765,.56,'e0b25a','5a3f58',m,lt);house(c,980,770,.62,'5f9a90','3f4468',m,lt);tree(c,365,790,.8,m);tree(c,790,790,.66,m)
    ground(c,m)
    for i in range(9):  # fence
        x=-60+i*150;rr(c,x,800,34,120,8);fs(c,hx('b58a63'),6);rr(c,x-4,790,42,22,9);fs(c,hx(SNW[m][0]),5)
    c.rectangle(-300,846,1700,20);fs(c,hx('a87d58'),6)
def twig(c,P,w=15):
    limb(c,P,w,hx('6b4430'),ow=5);(x0,y0),(x1,y1)=P[1],P[2];a=math.atan2(y1-y0,x1-x0)
    for d in(-.75,0,.7):limb(c,[(x1,y1),(x1+16*cos(a+d),y1+16*sin(a+d)),(x1+44*cos(a+d),y1+44*sin(a+d))],8,hx('6b4430'),ow=4)
def ball(c,x,y,r,sh=1):
    if sh:el(c,x,y+r*.92,r*1.1,r*.2);col(c,(.1,.12,.35),.25);c.fill()
    el(c,x,y,r,r*.95);fs(c,hx('f6faff'),8);c.save();el(c,x,y,r-4,r*.95-4);c.clip();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);el(c,x-r*.25,y-r*.25,r*1.08,r*1.05);c.rectangle(x-2*r,y-2*r,4*r,4*r);col(c,hx('aebfe6'),.85);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING);c.restore()
def beanie(c,k,kd):
    "head units: centre (0,0), radius 100"
    c.move_to(-106,-44);c.curve_to(-112,-168,112,-168,106,-44);c.close_path();fs(c,hx(k),7)
    for i in(-60,-20,20,60):c.move_to(i,-56);c.curve_to(i*.9,-100,i*.7,-120,i*.45,-134);col(c,hx(kd));c.set_line_width(7);c.stroke()
    rr(c,-116,-68,232,44,18);fs(c,hx(kd),7);el(c,0,-146,32,30);fs(c,(.98,.97,.93),7)
def man(c,x,y,s,t=0,ang=0,look=(0,0),armL=(-215,-300),armR=(215,-300),hat='top',glasses=0,scarf=None,grin=.35,parts=3,head=1,face=1,tilt=0,glint=0,buttons=1,front=None):
    c.save();c.translate(x,y);c.scale(s,s);vis=cos(ang);fx=sin(ang)
    el(c,0,-4,165,26);col(c,(.1,.12,.35),.28);c.fill();ball(c,0,-112,132,0)
    if parts>1:
        for q,h in((-1,armL),(1,armR)):
            if h and not(front==q):twig(c,[(q*70,-300),((q*70+h[0])/2,(-300+h[1])/2+16),h])
        ball(c,0,-292,100,0)
        if buttons and vis>-.1:
            for yy in(-335,-292,-248):el(c,fx*88,yy,11*max(.3,vis),12);fs(c,(.12,.11,.17),4)
    if scarf:
        k,kd=scarf
        for q in(1,):poly(c,[(26,-376),(74,-380),(92,-236),(40,-228)]);fs(c,hx(kd),7);[(c.move_to(44+i*14,-230),c.line_to(47+i*14,-210),col(c,INK),c.set_line_width(5),c.stroke()) for i in range(4)]
        rr(c,-92,-404,184,48,24);fs(c,hx(k),7)
        for i in(-50,0,50):c.move_to(i,-402);c.line_to(i-8,-360);col(c,hx(kd));c.set_line_width(12);c.stroke()
    if parts>2 and head:
        c.translate(0,-452);c.rotate(tilt);ball(c,0,0,84,0)
        if face and vis>-.2:
            c.save();c.translate(fx*66,0);v=max(.2,vis);c.scale(v,1)
            for q in(-1,1):
                el(c,q*31,-16,13+3*glint,15+4*glint);fs(c,(.07,.06,.11),4)
                if glint:el(c,q*31+look[0]*7,-16+look[1]*8,4,4);col(c,(1,.95,.8));c.fill()
                else:el(c,q*31-4+look[0]*4,-21+look[1]*4,3.4,3.4);col(c,(1,1,1),.9);c.fill()
            m=9 if grin>.5 else 7;w=34+20*grin
            for i in range(m):
                a=(i/(m-1)-.5)*2;el(c,a*w,48-(12+20*grin)*a*a,6.3+1.5*grin,6.3+1.5*grin);fs(c,(.07,.06,.11),3)
            c.restore();nx=fx*78;tip=(nx+(14+80*fx),16+4*vis);poly(c,[(nx-5-3*vis,-6),(nx+3+9*vis,12),(tip[0]+22*vis,tip[1]+8),(nx-9,16)]);fs(c,hx('ff8a2a'),6)
        if glasses:
            for q in(-1,1):rr(c,q*34+fx*50-28,-40,56,46,14);col(c,(.75,.9,1),.28);c.fill_preserve();col(c,hx('27304e'));c.set_line_width(9);c.stroke()
            c.move_to(fx*50-7,-22);c.line_to(fx*50+7,-22);col(c,hx('27304e'));c.set_line_width(9);c.stroke()
        if hat=='top':el(c,0,-62,92,18);fs(c,hx('2a2740'),7);poly(c,[(-56,-66),(56,-66),(62,-168),(-62,-168)]);fs(c,hx('2a2740'),7);poly(c,[(-57,-72),(57,-72),(59,-98),(-59,-98)]);fs(c,hx('d9483b'),6);el(c,0,-168,62,12);fs(c,hx('3d3958'),6)
        elif hat:c.save();c.scale(.84,.84);beanie(c,*hat);c.restore()
    c.restore()
    if front:
        c.save();c.translate(x,y);c.scale(s,s);h=armR if front==1 else armL;twig(c,[(front*70,-300),((front*70+h[0])/2,(-300+h[1])/2+16),h]);c.restore()
RED=('d9483b','a92f2a');GRN=('3fae6a','2a7d4b');SCF=('8a5bb5','6a3f90')
WX,WY,WW,WH=120,250,840,960
def window(c,m,t,out,front=None,wall=('4a5f8f','2f3d66'),cur='c94f5a',dk=0,frost=1):
    c.save();c.rectangle(WX,WY,WW,WH);c.clip();yard(c,m,t);out(c)
    if m!='spring':snow(c,t,60,.8,.7)
    if m=='night':c.rectangle(-300,-300,2000,2600);col(c,(.04,.05,.25),.18);c.fill()
    if frost:
        for x,y,r in((WX,WY+WH,240),(WX+WW,WY+WH,260),(WX,WY,170),(WX+WW,WY,170)):glow(c,x,y,r,(.93,.97,1),.75)
    c.restore();c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
    c.rectangle(-300,-300,1700,2600);c.rectangle(WX,WY,WW,WH);g=C.LinearGradient(0,0,0,1900);g.add_color_stop_rgb(0,*hx(wall[0]));g.add_color_stop_rgb(1,*hx(wall[1]));c.set_source(g);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    for i in range(-2,10):
        for j in range(-2,14):
            x,y=i*140+(j%2)*70,j*150
            if not(WX-60<x<WX+WW+60 and WY-60<y<WY+WH+60):el(c,x,y,9,9);col(c,(1,1,1),.13);c.fill()
    for a,b,w,h in((WX-34,WY-34,WW+68,34),(WX-34,WY,34,WH),(WX+WW,WY,34,WH),(WX+WW*.13-10,WY,20,WH),(WX+WW*.87-10,WY,20,WH),(WX,WY+WH*.12,WW,20)):c.rectangle(a,b,w,h);fs(c,(.96,.94,.9),7)
    rr(c,WX-80,WY+WH,WW+160,56,10);fs(c,(.98,.96,.92),8);rr(c,-60,WY-120,1200,24,12);fs(c,hx('7a4a2a'),7)
    for q in(-1,1):
        x0=540+q*600;x1=540+q*(385+6*sin(t*1.1));c.move_to(x0,WY-108);c.line_to(x1-q*10,WY-108);c.curve_to(x1-q*30,WY+400,x1+q*70,WY+760,x1+q*70,WY+WH+170);c.line_to(x0,WY+WH+190);c.close_path();fs(c,hx(cur),8)
        for i in(.3,.6,.85):c.move_to(lerp(x0,x1,i),WY-100);c.curve_to(lerp(x0,x1,i)-q*10,WY+500,lerp(x0,x1+q*70,i),WY+800,lerp(x0,x1+q*70,i),WY+WH+160);col(c,INK,.28);c.set_line_width(7);c.stroke()
def hatp(st):return (lambda c:(c.save(),c.translate(0,-388),beanie(c,*st),c.restore()))
def street(c,m,t,lit=1,x=540):
    "view from the street to our house; neighbour house on the right (x+1000)"
    sky(c,m,t);tree(c,x-470,850,1.25,m);tree(c,x+480,840,1.1,m)
def front(c,m,t,lit=1,snowyard=0,kid=None):
    sky(c,m,t);c.save();ground(c,m,830,GR if snowyard else None);c.restore()
    if snowyard:
        c.move_to(-60,870);c.curve_to(200,800,860,800,1120,870);c.curve_to(1180,1100,1240,1300,1180,1480);c.curve_to(860,1560,240,1560,-120,1480);c.curve_to(-160,1300,-120,1100,-60,870);fs(c,hx('f3f8ff'),8);c.move_to(-90,1440);c.curve_to(240,1530,860,1530,1170,1440);col(c,hx('bccdec'));c.set_line_width(24);c.stroke()
        r=random.Random(8)
        for i in range(70):
            x,y=r.uniform(-300,2400),r.uniform(1560,1880)
            if i>34:x,y=r.uniform(1260,2400),r.uniform(880,1560)
            for q in range(5):el(c,x+11*cos(q*1.257),y+11*sin(q*1.257),8,8);col(c,hx(['ff8fb0','ffd84a','ffffff'][i%3]));c.fill()
            el(c,x,y,6,6);col(c,hx('e0902a'));c.fill()
    tree(c,20,900,1.15,m if not snowyard else 'morn');house(c,540,930,1.22,'d98a5a','4a4f74',m if not snowyard else 'morn',lit if not snowyard else 0,num='14');tree(c,1090,910,1.05,m)
def fence(c,x0,n,y,m):
    for i in range(n):rr(c,x0+i*92,y,40,130,8);fs(c,(.97,.95,.9),6)
    c.rectangle(x0-10,y+40,n*92,22);fs(c,(.93,.9,.84),6)
# ---- scenes
def sA(c,t,u):
    g=ss(u,.0,.75);p=ss(u,1.3,3.9);cam(c,1.0+.42*p,540,lerp(900,800,p))
    window(c,'night',t,lambda c:man(c,540,1190,1.42,t,ang=.95*(1-g),glint=1,look=(0,.1),grin=.35+.4*ss(u,2.2,3.4),tilt=.06*sin(t)))
    spot(c,540,800,450,1200,(.02,.0,.1),.55)
def sB(c,t,u):
    cam(c,1.02+.05*u,540,950);front(c,'eve',t);b=abs(sin(u*6))*26
    k=ss(u,.2,.7);man(c,560,1470,1.15,t,armR=(205,-345),armL=(-205,-345),grin=.3)
    person(c,235,1500,1.12,YO,0,0,[(-98,-152),(lerp(110,205,k),lerp(-250,-420,k))],h=dict(ang=.5,look=(.6,-.1),smile=1,grin=.3,lid=blink(t)),over=hatp(GRN))
    person(c,885,1500-b,.92,LI,0,0,[(-110,-420),(110,-420)],h=dict(ang=-.4,look=(-.5,-.4),smile=1,grin=.6,sw=0),over=hatp(RED));snow(c,t,70)
def sC(c,t,u):
    a=1.3;p=ss(u,a-.2,a+.7);cam(c,1.05+1.0*p,540,lerp(880,650,p));window(c,'morn',t,lambda c:man(c,540,1190,1.42,t,ang=0,glint=ss(u,a,a+.3),look=(0,.2),grin=.35));spot(c,540,880,450,1200,(.05,.02,.2),.4*p)
def sD(c,t,u):
    cam(c,1.02+.02*u,540,950);window(c,'morn',t,lambda c:man(c,540,1130,1.05,t,ang=0,grin=.35));g=talk('g1',t);b=talk('b1',t);w=t>T['b1']-.1
    person(c,250,1660,1.35,LI,0,0,[(-98,-152),(lerp(98,150,ss(u,.1,.4)),lerp(-152,-330,ss(u,.1,.4)))],h=dict(ang=.5,look=(.8,-.2),mouth=g,brow=.5,lid=blink(t)),legs=0)
    person(c,835,1690,1.52,YO,0,0,h=dict(ang=-.5+.15*sin(t*9)*(t<T['b1']+.45 and w),look=(-.8,.2),mouth=b,brow=.6,wide=.3*w,lid=blink(t+.6)),legs=0)
def sE(c,t,u):
    r=ss(u,.35,1.25);wv=ss(u,1.5,1.7);x=215+45*sin((u-1.5)*8)*wv;cam(c,1.12+.12*ss(u,0,3),560,800)
    window(c,'morn',t,lambda c:man(c,520,1190,1.42,t,ang=0,armR=(lerp(215,x*.93,r),lerp(-300,-505,r)),look=(0,.1),glint=.6,grin=.35+.4*wv,tilt=.07*wv*sin(u*4)));spot(c,540,850,450,1200,(.05,.02,.2),.4)
def bedbg(c,t):
    vgrad(c,-300,-300,1700,2600,[(0,hx('3c4a78')),(1,hx('232c52'))])
    for i in range(-2,10):
        for j in range(-2,14):el(c,i*140+(j%2)*70,j*150,9,9);col(c,(1,1,1),.10);c.fill()
def sF(c,t,u):
    cam(c,1.05+.12*ss(u,0,2.2),540,850);bedbg(c,t);glow(c,140,800,800,(.8,.9,1),.45);j=ss(u,.5,.9);tr=3*sin(t*40)*j
    person(c,540+tr,1790,2.25,YO,0,0,[(-52,-215),(40,-190)],h=dict(ang=-.15,look=(-.7,0),wide=.8,brow=1,mouth=.12,smile=-.6),legs=0);spot(c,540,850,420,1100,(.0,0,.1),.65)
def sG(c,t,u):
    q=ss(u,1.5,1.85);wv=1-q;cam(c,1.05+.15*q,540,900);window(c,'morn',t,lambda c:man(c,740,1130,1.05,t,armR=(200+30*sin(u*8),-500),grin=.75,glint=1,look=(-.4,.3)))
    person(c,390,1690,1.65,LI,0,0,[(-98,-152),(150+38*sin(u*9)*wv,-430)],bk=0,h=dict(ang=lerp(pi*.93,.1,q),look=(0,0),smile=1,grin=.7*q,lid=0),legs=0);spot(c,540,900,480,1200,(.03,.0,.12),.4+.3*q)
def roll(c,t,x,y,r,full=0,s=1.2):
    "snowman bends and pushes a ball"
    d=cos(t*1.6);ball(c,x,y-r,r);
    c.save();c.translate(x,y-r);c.rotate(x/r)
    for a in(0,2.1,4.2):el(c,r*.5*cos(a),r*.5*sin(a),r*.16,r*.1,a);col(c,hx('aebfe6'));c.fill()
    c.restore()
def sH(c,t,u):
    cam(c,1.08+.1*ss(u,0,5),540,860)
    def out(c):
        x=430+190*sin(u*1.35-.6);r=62+16*u;c.move_to(200,1130);c.curve_to(400,1100,700,1150,900,1120);col(c,hx('5f74b4'),.7);c.set_line_width(60);c.stroke()
        mx=x+230;man(c,mx,1130,1.0,t,ang=-.75,armL=(-150,-190),armR=(-120,-215),front=1,grin=.6,glint=1,look=(-.3,.4),tilt=-.12);roll(c,t,x,1160,min(r,125))
    window(c,'night',t,out);dim(c,(.02,.02,.14),.18);spot(c,540,860,420,1150,(0,0,.08),.75)
FAM=[dict(hat=None,glasses=1),dict(hat=None,scarf=SCF),dict(hat=RED)]
def group(c,t,k=(1,1,1),you=0,ang=(0,0,0,0,0),g=0,y=1170):
    P=[(300,1.02,0),(790,.95,1),(910,.62,2)]
    for i,(x,s,f) in enumerate(P):
        if k[i]>0:man(c,x,y-20+(10 if f==2 else 0)+ (30 if f==2 else 0),s*max(.01,k[i]),t,ang=ang[i],glint=g,armL=(-160,-250),armR=(160,-250),**FAM[f])
    man(c,540,y+20,1.22,t,ang=ang[3],glint=g,grin=.6,armL=(-190,-280),armR=(190,-280))
def sI(c,t,u):
    a=.95;K=[back(u,a+i*.28,a+.3+i*.28) if u>a+i*.28 else 0 for i in range(3)];cam(c,1.02+.1*ss(u,1,2.4),540,880);window(c,'morn',t,lambda c:group(c,t,K,g=.8));spot(c,540,900,480,1200,(.03,.0,.12),.35)
def close(c,t,m='morn'):yard(c,m,t)
def sJ(c,t,u):
    a=1.92;p=ss(u,a-.12,a+.2);c.translate(-1080*p,0)
    for i,(kw) in enumerate((dict(hat=None,glasses=1),dict(hat=None,scarf=SCF))):
        c.save();c.rectangle(1080*i,0,1080,1920);c.clip();c.translate(1080*i,0);cam(c,1.+.05*u,540,900);yard(c,'morn',t);man(c,540,1650,2.35,t,glint=.8,look=(0,.2),grin=.4,tilt=.05*sin(t*1.5),armL=(-190,-280),armR=(190,-280),**kw);c.restore()
    snow(c,t,50);c.save();c.identity_matrix();spot(c,540,800,450,1200,(.03,.0,.15),.5);c.restore()
def sK(c,t,u):
    cam(c,1.+.22*ss(u,.3,2.4),540,860);yard(c,'morn',t);man(c,1010,1560,2.5,t,hat=None,scarf=SCF,face=0);man(c,470,1520,1.75,t,hat=RED,glint=.8,look=(0,0),grin=.45,tilt=.08*sin(t*2),armL=(-170,-270),armR=(170,-270));snow(c,t,50);spot(c,500,820,400,1150,(.03,.0,.15),.55)
def pegs(c,t,youhat=1):
    vgrad(c,-300,-300,1700,2600,[(0,hx('5a4a6e')),(1,hx('33294a'))])
    for i in range(-3,12):c.rectangle(i*120,-300,60,2600);col(c,(1,1,1),.035);c.fill()
    rr(c,60,520,960,130,18);fs(c,hx('a9713f'),10)
    for i,n in enumerate(('DAD','MOM','LILY','YOU')):
        x=180+i*240;txt(c,n,x,500,58,(.98,.94,.85),'Poppins',ow=14);el(c,x,592,24,24);fs(c,hx('6e4526'),8);el(c,x,586,13,13);fs(c,hx('f0c24f'),5)
        if i<3 or not youhat:
            c.set_dash([16,14]);el(c,x,720,72,86);col(c,(1,1,1),.38);c.set_line_width(6);c.stroke();c.set_dash([])
        else:c.save();c.translate(x,775);c.rotate(.05*sin(t*2));c.scale(.78,.78);beanie(c,*GRN);c.restore()
    c.rectangle(-300,1180,1700,40);fs(c,hx('8a5a34'),8);c.rectangle(-300,1220,1700,1000);fs(c,hx('6f4a30'),8)
    for x,a,b in((180,90,26),(420,110,30),(660,70,22)):el(c,x,1290,a,b);fs(c,hx('9cc4ea'),6);el(c,x-20,1284,a*.4,b*.3);col(c,(1,1,1),.8);c.fill()
def drops(c,t):
    for i,x in enumerate((180,420,660)):
        q=(t*1.3+i*.37)%1;el(c,x,820+q*460,8,13);fs(c,hx('9cc4ea'),4)
def sL(c,t,u):
    p=ss(u,.1,2.);cam(c,1.0+.1*p,540,lerp(900,850,p));pegs(c,t);drops(c,t);spot(c,540,850,420,1150,(0,0,.08),.6)
def sM(c,t,u):
    cam(c,1.02+.06*u,540,900);vgrad(c,-300,-300,1700,2600,[(0,hx('2c2a4e')),(1,hx('17142c'))])
    poly(c,[(-300,2200),(1400,2200),(760,980),(320,980)]);fs(c,hx('4a3548'),8);c.rectangle(320,330,440,650);fs(c,hx('1d1a36'),9)
    rr(c,430,470,220,300,8);fs(c,hx('8fa8e0'),9);c.move_to(540,470);c.line_to(540,770);c.move_to(430,620);c.line_to(650,620);col(c,INK);c.set_line_width(9);c.stroke();glow(c,540,620,300,(.6,.72,1),.4)
    for q in(-1,1):
        for z0,z1 in((.12,.42),(.56,.98)):
            f=lambda z:(540+q*lerp(230,640,z),lerp(480,200,z),lerp(990,1660,z));a,b=f(z0),f(z1);poly(c,[(a[0],a[1]),(b[0],b[1]),(b[0],b[2]),(a[0],a[2])]);fs(c,(.03,.025,.07),9)
            d=lerp(z0,z1,.35);e=f(d);poly(c,[(a[0],a[1]),(e[0]-q*40,e[1]+20),(e[0]-q*40,e[2]+30),(a[0],a[2])]);fs(c,hx('7a4a3a'),8)
    for i in range(6):el(c,540+(-1)**i*40*(1+i*.12),1040+i*62,24+i*4,13+i*2);col(c,hx('bcd8f4'),.8);c.fill()
    b=talk('b2',t);lk=.8*sin((u-.3)*3.2);glow(c,540,1000,560,(1,.85,.55),.34);n=t>T['n12']-.1
    person(c,540,1600,1.42,YO,0,0,[(-98,-152),(98,-152)],h=dict(ang=.5*lk*(not n),look=(lk*(not n),0),mouth=b,brow=1,wide=.4+.4*n,smile=-.7),bob=0);spot(c,540,950,330,1050,(0,0,.06),.85)
def sN(c,t,u):
    cam(c,1.04+.06*u,540,900)
    def out(c):
        man(c,235,1040,.72,t,ang=.5,**FAM[0]);man(c,850,1035,.68,t,ang=-.5,**FAM[1]);man(c,935,1060,.46,t,ang=-.6,**FAM[2])
        x=470+110*sin(u*2.2);man(c,x+315,1150,.98,t,ang=-.75,armL=(-150,-190),armR=(-120,-215),front=1,grin=.6,glint=1,look=(-.3,.4),tilt=-.12);roll(c,t,x+100,1170,100)
    window(c,'morn',t,out);person(c,205,1860,1.4,YO,0,0,h=dict(ang=pi*.95),bk=1,legs=0);spot(c,560,850,450,1150,(.02,0,.12),.55)
def sO(c,t,u):
    k=back(u,.35,.75) if u>.35 else 0;cam(c,1.02+.04*u,540,920);yard(c,'morn',t);y=1500
    man(c,800,y,1.5,t,ang=-.5,glint=1,grin=.75,look=(-.4,.5),armL=(-215,-120),armR=(170,-280));h=1.1
    man(c,390,y+10,h,t,hat=None,face=0,armL=None,armR=None,buttons=0,tilt=0) if k else None
    # height mark with your hat floating in the maker's hand
    top_=y-h*536;q=ss(u,.9,1.4);c.set_dash([26,18]);c.move_to(90,top_);c.line_to(90+560*q,top_);col(c,(1,.25,.25));c.set_line_width(11);c.stroke();c.set_dash([])
    if q>0:
        for yy in(top_,y+10):c.move_to(90,yy);c.line_to(150,yy);col(c,(1,.25,.25));c.set_line_width(11);c.stroke()
        c.move_to(120,top_);c.line_to(120,lerp(top_,y+10,q));c.set_line_width(9);c.stroke();txt(c,"YOU",190,top_-28,88,(1,.3,.3),'Poppins',ow=18)
    snow(c,t,50);spot(c,540,900,480,1200,(.03,0,.15),.5)
def sP(c,t,u):
    a=T['n15']-S0['P']+1.15;p=ss(u,a,a+.35);r=ss(u,a+.35,a+.9);q=ss(t,S1['P']-.5,S1['P']-.05);j=6*sin(t*50)*p;cam(c,1.05+.25*p+.9*q,540+j,lerp(850,740,p))
    def out(c):
        man(c,540,lerp(1250,2020,p),lerp(1.35,3.0,p),t,glint=1,look=(0,.25*(1-p)),grin=lerp(.4,1.1,p),armL=(-210,-280),armR=(210,-280),tilt=.05*sin(t*2)-.08*p)
    window(c,'night' if 0 else 'eve',t,out)
    if r>0:
        limb(c,[(1010,1700),(930,1400),(lerp(1000,800,r),lerp(1500,1240,r))],38,hx('6b4430'),ow=8);x,y=lerp(1000,800,r),lerp(1500,1240,r)
        for d in(-2.6,-2.0,-1.3):limb(c,[(x,y),(x+50*cos(d),y+50*sin(d)),(x+120*cos(d),y+120*sin(d))],20,hx('6b4430'),ow=7)
        c.save();c.translate(x-60,y-95);c.rotate(-.5);poly(c,[(-150,0),(30,-34),(40,30)]);fs(c,hx('ff8a2a'),8);c.restore()
    dim(c,(.03,.0,.12),.22+.1*p);spot(c,540,830,420,1100,(.0,0,.06),.75)
def five(c,t,y=1390,turn=0,g=0,only=None):
    S=[(180,.92,dict(hat=None,glasses=1)),(905,.88,dict(hat=None,scarf=SCF)),(355,.62,dict(hat=RED)),(560,1.12,{}),(745,.76,dict(hat=GRN))]
    for i,(x,s,kw) in enumerate(S):man(c,x,y+(30 if i in(2,4) else 0),s,t,ang=turn if i==4 else 0,glint=g if i==4 else 0,armL=(-150,-250),armR=(150,-250),**kw)
def bfly(c,x,y,t,k):
    f=abs(sin(t*9))
    for q in(-1,1):el(c,x+q*13*f,y-6,14*f+2,18,q*.4);fs(c,hx(k),5)
    el(c,x,y,4,14);col(c,INK);c.fill()
def spring(c,t,turn=0,g=0):
    front(c,'spring',t,snowyard=1);house(c,1620,930,1.22,'7fb0c9','8a4a4a','spring',1,num='16');tree(c,2050,920,1.1,'spring');five(c,t,turn=turn,g=g)
def sQ(c,t,u):
    a=T['n16']-S0['Q']+2.4;p=ss(u,a-.3,a+.7);cam(c,lerp(1.05,1.0,p),lerp(1560,560,p),950);spring(c,t);bfly(c,1500+60*sin(t*2)-90*u,1150+40*sin(t*3),t,'ffb13a');bfly(c,1250-60*u,1350+30*sin(t*4),t+1,'e07fa8')
def sR(c,t,u):cam(c,1.02+.2*ss(u,0,2.3),560,lerp(950,1080,ss(u,0,2.3)));spring(c,t);dim(c,(.1,.05,.3),.12)
def sS(c,t,u):
    a=T['n18']-S0['S']+1.5;g=ss(u,a-.3,a+.7);p=ss(u,.1,.9);q=ss(u,a+.9,a+1.5);cam(c,lerp(1.15,2.1,p)-.75*q,lerp(lerp(560,745,p),960,q),lerp(1080,1010,p));spring(c,t,turn=1.05*g,g=g);dim(c,(.1,.05,.3),.14+.1*g);spot(c,540,850,450,1150,(.05,0,.15),.6)
def sZ(c,t,u):
    e=E_['c1']-S0['Z'];p=ss(u,e+.1,e+1.7);cam(c,1.0+.36*p,540,lerp(900,800,p))
    def out(c):
        c.rectangle(-300,760,1700,1600);col(c,hx('86cf62'));c.fill();man(c,540,1190,1.36,t,hat=GRN,glint=1,look=(0,.1),grin=.45+.4*p,tilt=.05*sin(t))
    window(c,'spring',t,out,wall=('7a6a9a','4f4470'),cur='4f9aa0',frost=0);x=lerp(0,-520,ss(u,e+.05,e+.7))
    if x>-515:person(c,300+x,1800,1.5,NE,0,0,h=dict(ang=lerp(pi*.9,.55,ss(u,0,.35)),look=(.6,-.2),mouth=talk('c1',t),brow=.6,wide=.3,lid=0),legs=0)
    dim(c,(.05,.02,.2),.25*p);spot(c,540,800,450,1200,(.02,.0,.1),.3+.3*p)
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"If your snowman ever/faces your house,|do NOT go outside.",'n2':"You built him last night,|looking at the street.",'n3':"This morning,|he is looking/at your window.",'g1':"Did you turn/him around?",'b1':"No. Did you?",'n4':"Then he lifts/one stick arm,|and waves.",'n5':"Whatever you do,|DON'T wave back.",'n6':"Your sister/already did.",'n7':"That night, something/is rolling snow/in your yard.|Slowly.|Back and forth.",'n8':"By morning,|there are three more.",'n9':"One is wearing/Dad's glasses.|One is wearing/Mom's scarf.",'n10':"And the little one|has your sister's/red hat.",'n11':"All of that was/INSIDE the house.",'b2':"Mom? Dad? Lily?",'n12':"Nobody answers.",'n13':"Outside, he is already/rolling one more.",'n14':"It is exactly/as tall as you.",'n15':"You built him.|Now, he's/building YOU.",'n16':"In spring, all the snow/on your street melts.|Except in one yard.",'n17':"Five snowmen,|looking at the street.",'n18':"And this morning,|one of them is facing|the house next door.",'c1':"Mom? Did you/turn him around?"}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        if not a-.03<=t<a+d+.3:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else a+d+.3
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'b':(.45,.85,1),'g':(1,.65,.82),'c':(1,.86,.3)}.get(k[0],(1,1,1));z=76;m=max(map(len,p));z=min(76,76*22/max(m,22))
                c.save();c.translate(540,1450);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.2+z*.35,z,kk,'Poppins',ow=22)
                c.restore()
    e=E_['c1']+.45
    if t>e:
        v=back(t,e,e+.25);c.save();c.translate(540,1400);c.scale(.8+.2*v,.8+.2*v);txt(c,"Which way is",0,0,82,(1,1,1),'Poppins',ow=24);txt(c,"YOURS facing?",0,96,92,(1,.86,.3),'Poppins',ow=24);txt(c,"Subscribe. New story soon.",0,176,46,(1,1,1),'Poppins',ow=16);c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.32*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)
def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in 'HIQM' else 1,(e-t)/.25 if n in 'GHM' else 1,(e-t)/.12 if n=='P' else 1)
    if k<1:f=cv2.convertScaleAbs(f,alpha=max(0,k))
    b[:,:,:3]=f;b[:,:,3]=255;sfc.mark_dirty();c=C.Context(sfc);caps(c,t);sfc.flush();return b[:,:,:3].copy()
def rend(s):
    n,a,b=s;tmp=f'tmp_{n}.mp4';p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 17 -preset veryfast -threads 1 -pix_fmt yuv420p {tmp}'.split(),stdin=subprocess.PIPE)
    for i in range(round(a*F),round(b*F)):p.stdin.write(frame(i/F+1e-4).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,f's_{n}.mp4');print(n,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='t':
        import time;o=[];q=time.time()
        for a in sys.argv[3:]:
            n,u=a.split(':');o.append(cv2.resize(frame(S0[n]+float(u)),(360,640),interpolation=cv2.INTER_AREA))
        print((time.time()-q)/len(o));r=8
        while len(o)%r:o.append(o[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+r]) for i in range(0,len(o),r)]))
    else:
        w=sys.argv[2:] or [x[0] for x in SC]
        with Pool(2) as p:p.map(rend,[x for x in SC if x[0] in w],1)
        open('l.txt','w').write(''.join(f"file 's_{x[0]}.mp4'\n" for x in SC))
