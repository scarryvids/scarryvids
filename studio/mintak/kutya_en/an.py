from chars import *
EM=ST('d99e73','b97c52','5a2f1e','84492f','long','3b8f8c','2a6c6b','3a3f63','f3efe6')
RA=ST('d99e73','b97c52','5a2f1e','84492f','long','f5bd2c','cf9319','3a3f63','d9483b',skirt=hx('f5bd2c'),hood=1)
TAN,TAD,BRN,BRD,WHT,WHD=map(hx,('d58e4b','b06d33','6b3d22','4a2715','fbf3e4','dccbb0'))
HF='Comic Relief'
def dim(c,k,a):c.save();c.identity_matrix();c.rectangle(0,0,W,H);col(c,k,a);c.fill();c.restore()
def cam(c,z,x=540,y=900,dx=0,dy=0,r=0):c.translate(540+dx,900+dy);c.rotate(r);c.scale(z,z);c.translate(-x,-y)
def spot(c,x,y,r0,r1,k,a):
    c.save();c.identity_matrix();g=C.RadialGradient(x,y,r0,x,y,r1);g.add_color_stop_rgba(0,*k,0);g.add_color_stop_rgba(1,*k,a);c.set_source(g);c.rectangle(0,0,W,H);c.fill();c.restore()
def rain(c,t,n=130,a=.45,seed=4,x0=0,y0=0,w=W,h=H,L=70):
    r=random.Random(seed);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        x,y,v=r.random(),r.random(),r.uniform(1500,2300);xx=x0+(x*w-t*v*.16)%w;yy=y0+(y*h+t*v)%(h+L)-L;c.move_to(xx,yy);c.line_to(xx-L*.16,yy+L);col(c,(.8,.9,1),a*r.uniform(.4,1));c.set_line_width(r.uniform(2.5,5));c.stroke()
def leaves(c,t,n=16,seed=2,fall=1):
    r=random.Random(seed)
    for i in range(n):
        x,y,v=r.uniform(0,W),r.uniform(0,H),r.uniform(120,260)*fall;el(c,(x-t*v*.7+40*sin(t*2+i))%(W+80)-40,(y+t*v)%(H+80)-40,17,9,t*2+i);fs(c,hx(r.choice(['e07a2c','c9482b','e9b03a'])),4)
# ---------------- the dog
def patch(c,P,k,a=1):
    for x,y,p,q in P:el(c,x,y,p,q,.3);col(c,k,a);c.fill()
MUD=hx('4b3423')
def dhead(c,x,y,R,lid=0,look=(0,0),grr=0,human=0,mud=0,tilt=0,mouth=0,ears=0,t=0,lid2=None):
    """front view dog head"""
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(R/100,R/100)
    el(c,0,0,100,90);fs(c,TAN);c.save();el(c,0,0,96,86);c.clip();el(c,62,30,60,90);col(c,TAD,.55);c.fill()
    c.move_to(-20,-100);c.curve_to(-10,-40,-34,0,-40,40);c.line_to(40,40);c.curve_to(34,0,10,-40,20,-100);c.close_path();col(c,WHT);c.fill()
    if mud:patch(c,[(-60,-50,34,20),(66,34,26,30),(-14,-74,20,12)],MUD,.8)
    c.restore()
    # ears: left whole, right torn
    for q in(-1,1):
        c.save();c.translate(q*78,-58);c.rotate(q*(-.1-.35*ears));c.scale(q,1);c.move_to(-22,-14)
        c.curve_to(40,-34,72,20,62,96)
        if q>0:c.line_to(47,74);c.line_to(42,108);c.line_to(26,84)
        c.curve_to(30,118,8,118,2,84);c.curve_to(2,40,-6,22,-22,-14);c.close_path();fs(c,BRN if q<0 else BRD);c.restore()
    for q in(-1,1):
        l=lid if q<0 or lid2 is None else lid2;ex,ey=q*42,-12
        if l>.9:
            c.move_to(ex-22,ey);c.curve_to(ex-10,ey+14,ex+10,ey+14,ex+22,ey);col(c,INK);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        else:
            c.save();c.translate(ex,ey);c.scale(1,1-l);w=1+.12*human
            el(c,0,0,23*w,25*w);fs(c,(1,.99,.95) if human else hx('3a1d10'),6)
            if human:
                el(c,look[0]*10,look[1]*10,7.5,7.5);col(c,(.05,.02,.02));c.fill();el(c,look[0]*10-2.5,look[1]*10-3,2,2);col(c,(1,1,1));c.fill()
                for a in(-2.7,-.4,.5,2.6):c.move_to(22*cos(a),23*sin(a));c.line_to(13*cos(a+.15),14*sin(a+.15));col(c,(.8,.25,.2),.7);c.set_line_width(2);c.stroke()
            else:el(c,look[0]*8-6,look[1]*8-8,7.5,8);col(c,(1,1,1));c.fill();el(c,look[0]*8+7,look[1]*8+8,3.5,3.5);c.fill()
            c.restore()
        c.move_to(ex-18,ey-36+q*-13*grr*-1*(-1));c.line_to(ex+18,ey-36+q*-13*grr);col(c,BRD);c.set_line_width(8);c.set_line_cap(C.LINE_CAP_ROUND)
        c.new_path();c.move_to(ex-20,ey-37-q*13*grr);c.line_to(ex+20,ey-37+q*-13*grr*-1);c.new_path();c.move_to(ex-q*20,ey-34+15*grr-6*(1-grr)*0);c.line_to(ex+q*20,ey-34-13*grr);c.stroke()
    el(c,0,44,58,42);fs(c,WHT)
    if mud:c.save();el(c,0,44,55,39);c.clip();patch(c,[(30,66,30,18)],MUD,.55);c.restore()
    if grr>.05:
        s=4*sin(t*47)*grr;P=lambda:(c.move_to(-50,56+s),c.curve_to(-30,34,30,34,50,56+s),c.curve_to(40,56+42*grr,-40,56+42*grr,-50,56+s),c.close_path())
        P();col(c,(.22,.03,.05));c.fill_preserve();c.save();c.clip()
        for i in range(-4,5):poly(c,[(i*11-6,34),(i*11+6,34),(i*11,60 if abs(i)!=3 else 72)]);col(c,(1,.98,.9));c.fill();poly(c,[(i*11,98),(i*11+11,98),(i*11+5,76)]);c.fill()
        c.restore();P();col(c,INK);c.set_line_width(6);c.stroke()
        for q in(-1,1):
            for j in(0,1):c.move_to(q*(26+j*10),18+j*3);c.line_to(q*(40+j*9),8+j*6);col(c,INK,.6);c.set_line_width(4);c.stroke()
    elif mouth>.04:el(c,0,62,22+12*human*mouth,4+20*mouth);fs(c,(.25,.03,.06),6)
    else:
        w=24+16*human
        c.move_to(0,34);c.line_to(0,54);c.move_to(-w,52-6*human);c.curve_to(-w*.6,68+4*human,-6,68,0,54);c.curve_to(6,68,w*.6,68+4*human,w,52-6*human);col(c,INK);c.set_line_width(6);c.stroke()
    c.move_to(-21,16);c.curve_to(-20,4,20,4,21,16);c.curve_to(18,32,6,38,0,38);c.curve_to(-6,38,-18,32,-21,16);c.close_path();fs(c,hx('2a1a1c'),5);el(c,-7,15,6,3.5);col(c,(1,1,1),.6);c.fill()
    c.restore()
def collar(c,x,y,w):
    c.move_to(x-w,y-16);c.curve_to(x-w*.5,y+20,x+w*.5,y+20,x+w,y-16);c.line_to(x+w*.98,y+18);c.curve_to(x+w*.5,y+54,x-w*.5,y+54,x-w*.98,y+18);c.close_path();fs(c,hx('e0342e'),7);el(c,x,y+54,21,21);fs(c,hx('f3c33c'),6);txt(c,"B",x,y+65,28,INK,'Poppins')
def dlie(c,x,y,s,t,lid=1,mud=0,lift=0,**k):
    "lying dog, seen from the front/side, head at the left"
    c.save();c.translate(x,y);c.scale(s,s);b=5*sin(t*2.2)
    el(c,30,62,300,26);col(c,(0,0,0),.3);c.fill()
    limb(c,[(250,20),(340,20),(330,-50+8*sin(t*3)*(lid<.5))],26,TAN)
    c.move_to(-160,56);c.curve_to(-190,-60,-60,-130-b,80,-128-b);c.curve_to(230,-126-b,300,-40,276,56);c.close_path();fs(c,TAN)
    c.save();c.move_to(-160,56);c.curve_to(-190,-60,-60,-130-b,80,-128-b);c.curve_to(230,-126-b,300,-40,276,56);c.close_path();c.clip();el(c,110,-120,110,70);col(c,BRN);c.fill();el(c,60,80,280,50);col(c,TAD,.6);c.fill();c.restore()
    el(c,205,10,84,56);fs(c,TAN);rr(c,120,34,120,36,18);fs(c,TAN)
    rr(c,-262,30,150,40,20);fs(c,WHT);rr(c,-120,34,130,38,19);fs(c,TAN)
    for i in(0,1):c.move_to(-244+i*18,44);c.line_to(-246+i*18,62);col(c,INK,.7);c.set_line_width(5);c.stroke()
    dhead(c,-140,-22-60*lift,88,lid=lid,mud=mud,t=t,**k);c.restore()
def dsit(c,x,y,s,t,col_=1,mud=0,shiv=0,**k):
    "sitting dog, front"
    c.save();c.translate(x+shiv*4*sin(t*52),y);c.scale(s,s)
    el(c,0,0,170,20);col(c,(0,0,0),.35);c.fill()
    limb(c,[(110,-30),(210,-20),(220,-100+20*sin(t*6)*(1-shiv))],24,TAN)
    for q in(-1,1):el(c,q*88,-58,62,58);fs(c,TAN);el(c,q*108,-12,46,18);fs(c,TAN)
    c.move_to(-80,-20);c.curve_to(-104,-160,-84,-250,-50,-290);c.line_to(50,-290);c.curve_to(84,-250,104,-160,80,-20);c.close_path();fs(c,TAN);c.save();c.move_to(-76,-20);c.curve_to(-100,-160,-80,-250,-46,-290);c.line_to(46,-290);c.curve_to(80,-250,100,-160,76,-20);c.close_path();c.clip();el(c,0,-200,44,110);col(c,WHT);c.fill();el(c,74,-140,40,150);col(c,TAD,.55);c.fill()
    if mud:patch(c,[(-50,-80,50,40),(40,-150,30,26),(-60,-200,26,18)],MUD,.85)
    c.restore()
    for q in(-1,1):rr(c,q*40-24,-130,48,122,22);fs(c,WHT if q<0 else TAN);el(c,q*42,-12,36,20);fs(c,WHT if q<0 else TAN)
    if mud:
        for q in(-1,1):rr(c,q*40-20,-60,40,40,12);col(c,MUD,.9);c.fill();el(c,q*42,-12,32,16);c.fill()
    if col_:collar(c,0,-276,72)
    dhead(c,0,-370,112,mud=mud,t=t,**k)
    if mud:
        for i,xx in enumerate((-70,-20,50,84)):
            q=(t*1.6+i*.31)%1;el(c,xx,-230+q*210,6,10);fs(c,hx('a9cbe0'),3)
    c.restore()
# ---------------- raincoat girl
def hood(c):
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD);el(c,0,-398,138,136);el(c,0,-380,92,90,0);col(c,RA['top']);c.fill_preserve();c.set_fill_rule(C.FILL_RULE_WINDING);col(c,INK);c.set_line_width(7);c.stroke()
    c.new_sub_path();c.arc(0,-392,116,.3,1.4);col(c,RA['td']);c.set_line_width(14);c.stroke()
    for y in(-236,-190,-144):el(c,0,y,8,8);fs(c,hx('6b4a12'),4)
def coat(c,x,y,s,t,hands=None,mud=1,walk=0,**h):
    def ov(c):
        hood(c)
        if mud:patch(c,[(-48,-150,26,16),(50,-210,16,22),(-20,-360,12,8),(40,-334,14,9)],MUD,.75)
    person(c,x,y,s,RA,t if walk else 0,walk,hands,h={**dict(lid=blink(t)),**h},over=ov)
# ---------------- poster: local 1000 x 780, fold on x=0
def photo_(c,t=0):
    c.save();c.rectangle(-450,-235,900,380);c.clip();vgrad(c,-450,-235,900,240,[(0,hx('86c8e8')),(1,hx('d9f0ee'))]);c.rectangle(-450,20,900,200);fs(c,hx('7fbf62'),6)
    for x in(-380,-60,330):el(c,x,0,70,54);fs(c,hx('e08a3a'),6)
    coat(c,215,270,.92,1,[(-300,-215),(98,-152)],mud=0,ang=-.1,smile=1,grin=.45,lid=0)
    dsit(c,-235,215,.78,1.2);limb(c,[(20,72),(-60,80),(-128,64)],30,RA['top']);el(c,-140,62,20,20);fs(c,RA['sk'],6)
    c.restore();c.rectangle(-450,-235,900,380);col(c,INK);c.set_line_width(7);c.stroke()
def half(c,q,small=1):
    x=-500 if q<0 else 0;c.save();c.rectangle(x,-390,500,780);c.clip();c.rectangle(x,-390,500,780);col(c,hx('fdf6df'));c.fill()
    photo_(c)
    if q<0:
        txt(c,"LOST",-250,-262,128,hx('cf2f28'),HF);txt(c,"MY DOG",-250,228,78,INK,HF)
        for i,l in enumerate(("If something that looks like him","is already inside, do NOT","let it sleep near you.")):txt(c,l,-250,276+i*36,28,(.2,.15,.2),HF)
    else:
        txt(c,"since the storm",240,-275,52,hx('cf2f28'),HF);txt(c,"AND ME",250,228,78,INK,HF)
        for i,l in enumerate(("Mom, if she is already inside,","do NOT hug her.")):txt(c,l,250,282+i*38,29,(.2,.15,.2),HF)
    c.restore();c.rectangle(x,-390,500,780);col(c,INK);c.set_line_width(8);c.stroke()
def poster(c,x,y,s,f=0,rot=0,edge=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if f<.03:
        if edge:c.rectangle(-486,-380,500,782);fs(c,hx('d8cba6'),8)
        half(c,-1)
    else:
        half(c,-1);c.save();c.scale(max(.02,f),1);half(c,1);c.rectangle(0,-390,500,780);col(c,(.1,.05,.1),.55*(1-f));c.fill();c.restore();c.move_to(0,-390);c.line_to(0,390);col(c,INK,.35);c.set_line_width(5);c.stroke()
    c.restore()
def tape(c,x,y,r):c.save();c.translate(x,y);c.rotate(r);c.rectangle(-60,-18,120,36);col(c,hx('d9e2c8'),.85);c.fill_preserve();col(c,INK,.6);c.set_line_width(4);c.stroke();c.restore()
# ---------------- places
def paws(c,P,k=MUD,a=.75,s=1):
    for x,y,r in P:
        c.save();c.translate(x,y);c.scale(s,s*.6);c.rotate(r);el(c,0,8,16,13);col(c,k,a);c.fill()
        for i in(-1,0,1):el(c,i*14,-10-5*(i==0),6,8);c.fill()
        c.restore()
def shoes(c,P,k=MUD,a=.7,s=1):
    for x,y,r in P:c.save();c.translate(x,y);c.scale(s,s*.6);c.rotate(r);rr(c,-14,-36,28,44,13);col(c,k,a);c.fill();rr(c,-12,14,24,18,8);c.fill();c.restore()
def wall(c):
    vgrad(c,-400,-400,1900,1500,[(0,hx('4c5a34')),(1,hx('7c8347'))])
    for i in range(-3,14):
        for j in range(-3,10):
            x,y=i*120+(j%2)*60,j*130
            c.move_to(x,y+22);c.curve_to(x-26,y,x-10,y-26,x,y-30);c.curve_to(x+10,y-26,x+26,y,x,y+22);col(c,(1,.9,.5),.10);c.fill()
def floor(c,y=1080):
    vgrad(c,-400,y,1900,1300,[(0,hx('9a5a30')),(1,hx('5f3319'))]);c.rectangle(-400,y-46,1900,46);fs(c,hx('e9dcc0'),7)
    for i in range(1,7):yy=y+i*i*22;c.move_to(-400,yy);c.line_to(1500,yy);col(c,INK,.35);c.set_line_width(5);c.stroke()
def lamp(c,x,y):
    c.rectangle(x-8,y-420,16,420);fs(c,hx('3b2a20'),6);el(c,x,y,70,16);fs(c,hx('3b2a20'),6);poly(c,[(x-60,y-560),(x+60,y-560),(x+110,y-400),(x-110,y-400)]);fs(c,hx('ffcf73'),7);glow(c,x,y-450,620,(1,.75,.35),.5)
def win(c,x,y,w,h,t,fl=0):
    c.save();c.rectangle(x,y,w,h);c.clip();vgrad(c,x,y,w,h,[(0,hx('1d3a4a')),(1,hx('3f7076'))])
    for i in range(4):el(c,x+w*(.1+.3*i),y+h*.95,w*.2,h*.3);col(c,hx('14252c'));c.fill()
    rain(c,t,34,.6,3,x,y,w,h,46)
    if fl:c.rectangle(x,y,w,h);col(c,(.9,.95,1),fl);c.fill()
    c.restore()
    c.rectangle(x,y,w,h);col(c,INK);c.set_line_width(30);c.stroke_preserve();col(c,hx('e9dcc0'));c.set_line_width(17);c.stroke();c.move_to(x+w/2,y);c.line_to(x+w/2,y+h);c.move_to(x,y+h*.45);c.line_to(x+w,y+h*.45);col(c,INK);c.set_line_width(20);c.stroke_preserve();col(c,hx('e9dcc0'));c.set_line_width(9);c.stroke()
def room(c,t,fl=0):
    wall(c);win(c,90,230,300,420,t,fl);floor(c);lamp(c,930,1090)
    el(c,540,1380,560,190);fs(c,hx('a63f2c'),8);el(c,540,1380,480,155);col(c,hx('e2a13d'));c.set_line_width(14);c.stroke()
def armchair(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);k,kd=hx('c9702c'),hx('9c4f1b')
    rr(c,-230,-640,460,560,110);fs(c,k,9);rr(c,-180,-590,360,380,80);col(c,kd,.35);c.fill()
    for q in(-1,1):
        for j in(0,1):el(c,q*80,-500+j*120,10,10);fs(c,kd,4)
    rr(c,-190,-270,380,130,40);fs(c,hx('dd8a41'),8)
    for q in(-1,1):rr(c,q*235-65,-370,130,350,60);fs(c,k,9);rr(c,q*235-40,-20,50,40,8);fs(c,hx('3b2a20'),6)
    rr(c,-200,-150,400,130,20);fs(c,kd,8);c.restore()
def sitgirl(c,x,y,s,t,hands=None,dog=1,**h):
    "x,y = floor at chair; girl in chair, dog over the feet"
    armchair(c,x,y,s)
    c.save();c.translate(x,y);c.scale(s,s);person(c,0,-96,1.08,EM,0,0,hands or [(-98,-152),(98,-152)],legs=0,h={**dict(lid=blink(t)),**h})
    for q in(-1,1):limb(c,[(q*42,-206),(q*78,-190),(q*66,20)],50,EM['leg']);el(c,q*70,44,44,26);fs(c,hx('f3efe6'))
    c.restore()
def outside(c,t,fl=0,y=900,gate=1):
    vgrad(c,-600,-400,2300,1400,[(0,hx('142c3c')),(.75,hx('3a6a70')),(1,hx('c98a52'))])
    if fl:c.rectangle(-600,-400,2300,1500);col(c,(.88,.95,1),fl);c.fill()
    r=random.Random(9)
    for i in range(9):
        x=-160+i*175;h=r.uniform(420,640);rr(c,x-15,y-h*.6,30,h*.6,6);fs(c,hx('2c1d1c'),6)
        for a,b,q in((-50,0,70),(46,-20,66),(0,-80,78)):el(c,x+a,y-h*.6+b,q,q*.82);fs(c,hx(['8f4a26','a65a28','7a3323'][i%3]),7)
    c.rectangle(-600,y,2300,1400);g=C.LinearGradient(0,y,0,1900);g.add_color_stop_rgb(0,*hx('55673c'));g.add_color_stop_rgb(1,*hx('313f28'));c.set_source(g);c.fill_preserve();col(c,INK);c.set_line_width(7);c.stroke()
    if gate:
        poly(c,[(430,y),(650,y),(980,1950),(100,1950)]);fs(c,hx('8c8577'),7)
        for i in range(5):yy=y+30+i*i*48;c.move_to(430-(yy-y)*.32,yy);c.line_to(650+(yy-y)*.32,yy);col(c,INK,.4);c.set_line_width(5);c.stroke()
        for i in range(-5,16):
            x=i*92+20
            if not 380<x+17<700:rr(c,x,y-90,36,150,8);fs(c,hx('d8cbb0'),6)
        for a,b in((-600,400),(690,1700)):c.rectangle(a,y-46,b-a,20);fs(c,hx('c4b697'),6)
    for i in range(26):
        x,yy=r.uniform(-300,1400),r.uniform(y+80,1850);el(c,x,yy,19,9,r.uniform(0,3));fs(c,hx(r.choice(['e07a2c','c9482b','e9b03a'])),4)
def doorface(c,x,y,w,h,k='b23a2e',kd='86281f',glass=1,t=0):
    rr(c,x,y,w,h,14);fs(c,hx(k),9)
    for a in(0,.5):rr(c,x+w*(.1+a*.86),y+h*.56,w*.37,h*.34,10);fs(c,hx(kd),7)
    el(c,x+w*.9,y+h*.5,20,20);fs(c,hx('f0c24f'),6)
def inhall(c,t,shadow=1,sx=0,shake=0,fl=0):
    vgrad(c,-400,-400,1900,1700,[(0,hx('54402f')),(1,hx('97673c'))])
    for i in range(-4,14):c.rectangle(i*130,-400,64,1700);col(c,(1,.9,.6),.07);c.fill()
    floor(c,1230);dx=sx
    c.rectangle(235,230,610,1000);fs(c,hx('e9dcc0'),9);c.save();c.translate(dx,0);doorface(c,275,270,530,960,'2f7d78','1f5a57')
    c.save();rr(c,345,330,390,430,30);c.clip();vgrad(c,345,330,390,430,[(0,hx('244a58')),(1,hx('6a9a98'))]);rain(c,t,26,.5,6,345,330,390,430,46)
    if fl:c.rectangle(345,330,390,430);col(c,(.95,.98,1),fl);c.fill()
    if shadow:
        yy=700+60*(1-shadow);p=sin(t*17)*(shake>0)
        el(c,540,yy+130,120,130);fs(c,TAN);dhead(c,540,yy-50,96,mud=1,t=t)
        for q in(-1,1):rr(c,540+q*128-24,yy-90-40*p*q,48,200,24);fs(c,TAN)
        c.rectangle(345,330,390,430);col(c,(.02,.07,.10),.80);c.fill()
    c.restore();rr(c,345,330,390,430,30);col(c,INK);c.set_line_width(10);c.stroke();c.restore()
    el(c,540,1330,330,56);fs(c,hx('6b7a3d'),7)
    shoes(c,k=hx('24140b'),a=.9,P=[(430,1420,.2),(520,1500,.1),(420,1600,.2),(520,1710,.1)],s=1.25);paws(c,k=hx('24140b'),a=.9,P=[(640,1400,0),(700,1480,.1),(640,1570,0),(710,1680,.1)],s=1.4)
    # hooks
    rr(c,30,560,170,26,8);fs(c,hx('6e4526'),6)
    for x in(70,150):el(c,x,590,10,14);fs(c,hx('f0c24f'),5)
# ---------------- scenes
def flash(t,a,d=.5):return .9*max(0,1-abs(t-a-.05)/d) if t>a else 0
def sA(c,t,u):
    p=ss(u,.2,3);cam(c,1.0+.06*p,540,960);vgrad(c,-400,-400,1900,2700,[(0,hx('8b4f2a')),(1,hx('5f3319'))])
    for i in range(-2,14):c.move_to(i*110-60,-400);c.line_to(i*110-60,2300);col(c,INK,.3);c.set_line_width(5);c.stroke()
    el(c,540,1250,640,560);fs(c,hx('a63f2c'),9);el(c,540,1250,560,480);col(c,hx('e2a13d'));c.set_line_width(16);c.stroke()
    for q in(-1,1):limb(c,[(540+q*170,2100),(540+q*150,1600),(540+q*92,1190)],120,EM['leg']);el(c,540+q*90,1120,62,86);fs(c,hx('f3efe6'))
    dlie(c,570,1180,1.42,t,lid=1)
    for i in range(3):
        q=(u*.6+i*.33)%1;txt(c,"z",250-60*q,1000-150*q,40+36*q,(1,1,1),HF,ow=12) if u<9 else None
    w=.012*sin(t*1.6);poster(c,700,520,.86,0,rot=w)
    for q,x in((-1,250),(1,738)):
        limb(c,[(540+q*640,1500),(540+q*600,1000),(x,850)],100,EM['top']);el(c,x,838,56,46);fs(c,EM['sk']);rr(c,x-22,770,40,72,20);fs(c,EM['sk'])
    glow(c,980,200,800,(1,.75,.35),.3);spot(c,540,900,560,1250,(.1,.02,.02),.5)
def sB(c,t,u):
    p=ss(u,0,2.2);cam(c,1.0+.22*p,540,lerp(950,800,p));vgrad(c,-400,-400,1900,2400,[(0,hx('c8b27e')),(1,hx('a08651'))])
    for i in range(-3,16):yy=i*100;c.move_to(-400,yy);c.line_to(1500,yy);col(c,INK,.25);c.set_line_width(5);c.stroke()
    c.rectangle(190,170,700,1230);fs(c,hx('f3ead2'),9);doorface(c,240,220,600,1180,'2f7d78','1f5a57')
    c.rectangle(-400,1400,1900,900);fs(c,hx('77614c'),8);el(c,540,1450,330,52);fs(c,hx('6b7a3d'),7)
    for x in(80,1000):rr(c,x-46,420,92,130,16);fs(c,hx('ffd98a'),8);glow(c,x,480,420,(1,.8,.4),.55)
    for x,k in((60,1),(1010,.9)):
        el(c,x,1430,120*k,92*k);fs(c,hx('e2772b'),8);[(el(c,x+i*40*k,1430,34*k,88*k),col(c,INK,.3),c.set_line_width(5),c.stroke()) for i in(-1,0,1)];rr(c,x-10,1320,22,34,6);fs(c,hx('55672f'),6)
    poster(c,640,660,.72,0,rot=.015*sin(t*3));tape(c,300,395,-.7);tape(c,640,395,.6)
    leaves(c,t,12);rain(c,t,60,.35);spot(c,540,760,460,1200,(.05,.03,.08),.6)
def sC(c,t,u):
    b=T['n3']-S0['C']+D['n3'][0]*.5;k=ss(u,b-.1,b+.12)
    for i in(0,1):
        c.save();c.rectangle(0,960*i,1080,960 if i==0 else 1000);c.clip()
        if i==0:
            vgrad(c,0,0,1080,960,[(0,hx('fdf6df')),(1,hx('ecdfb9'))]);c.rectangle(60,70,960,780);fs(c,hx('a9d9e6'),9);c.save();c.rectangle(64,74,952,772);c.clip();c.rectangle(0,620,1080,400);fs(c,hx('7fbf62'),7);dsit(c,540,lerp(1420,860,k),lerp(2.3,1.55,k),1.2);c.restore();txt(c,"POSTER",540,58,50,hx('cf2f28'),HF)
        else:
            c.rectangle(0,960,1080,1000);col(c,hx('a63f2c'));c.fill();c.save();c.translate(lerp(790,820,k),lerp(1270,1230,k));dlie(c,0,0,lerp(2.1,1.7,k),t,lid=1);c.restore()
        c.restore()
    c.rectangle(-20,948,1120,20);fs(c,hx('fdf6df'),7)
    e1=ss(u,.15,.4)*(1-k);e2=k
    c.set_dash([])
    for a,P in((e1,((770,650,96,130),(686,1240,96,128))),(e2,((470,820,84,56),(500,1322,150,62)))):
        for x,y,p,q in P:
            c.save();c.translate(x,y);c.scale(p,q);c.new_sub_path();c.arc(0,0,1,-1.6,-1.6+6.6*a);c.restore()
            if a>.01:col(c,INK);c.set_line_width(24);c.stroke_preserve();col(c,(1,.86,.2));c.set_line_width(12);c.stroke()
            else:c.new_path()
def sD(c,t,u):
    p=ss(u,0,1.8);cam(c,1.05+.2*p,lerp(540,470,p),1120);room(c,t);sitgirl(c,540,1290,.95,t,[(-52,-215),(52,-215)],ang=0,look=(0,.8),brow=.4);dlie(c,560,1370,1.12,t,lid=1)
    a=.5+.5*sin(u*7);q=ss(u,.35,.7);c.save();c.set_dash([18,14]);c.move_to(318,1384);c.curve_to(350,1462,462,1462,502,1392);col(c,(1,.2,.15),q*(.5+.5*a));c.set_line_width(20);c.stroke();c.set_dash([]);c.restore();spot(c,540,900,430,1150,(.06,.02,.02),.6)
def sE(c,t,u):
    f=flash(u,.45)+flash(u,2.6,.6);cam(c,1.02+.05*u/3,540,950);vgrad(c,-400,-400,1900,1700,[(0,hx('0c1c2a')),(1,hx('1f4450'))])
    if f:c.rectangle(-400,-400,1900,1900);col(c,(.85,.95,1),min(.85,f));c.fill()
    r=random.Random(21)
    for L,(k,n) in enumerate((('1b3a44',9),('12272f',7),('0a161c',5))):
        for i in range(n):
            x=(i+.5)*1300/n-110+r.uniform(-40,40);w=30+26*L;poly(c,[(x-w*.6,-300),(x+w*.6,-300),(x+w,1240+60*L),(x-w,1240+60*L)]);fs(c,hx(k),6)
            for j in range(3):yy=r.uniform(60,700);q=r.choice((-1,1));limb(c,[(x,yy),(x+q*70,yy-60),(x+q*150,yy-150)],14,hx(k),ow=4)
    c.rectangle(-400,1240,1900,1100);fs(c,hx('1d2f22'),8)
    for i in range(6):el(c,200+i*150,1330+(i%3)*70,80,14);col(c,hx('4c7f8a'),.5);c.fill()
    e=ss(u,1.3,1.8)*(1 if (t*.9)%1>.07 else 0)
    for X,Y,s in((800,760,1.25),(905,1090,1.)):
        el(c,X,Y,60*s,56*s);col(c,(.01,.03,.05),.95*min(1,e*2));c.fill()
        for q in(-1,1):el(c,X+q*24*s,Y,13*s,15*s*max(.05,e));col(c,(.98,.98,.86),e);c.fill();el(c,X+q*24*s-4,Y,4,5*max(.05,e));col(c,(0,0,0),e);c.fill()
    x=lerp(560,300,u/6);coat(c,x,1330,1.25,t*1.5,walk=1,mud=0,ang=-.7,look=(-.5,.2),brow=.8,wide=.3)
    c.save();c.translate(x+215,1340);c.scale(-1,1);b=abs(sin(t*9))*10
    for i in range(4):limb(c,[(-80+i*52,-90-b),(-80+i*52,-50),(-80+i*52+26*sin(t*9+i*2),-10)],24,WHT if i==0 else TAN)
    limb(c,[(100,-130-b),(160,-150),(180,-200)],20,TAN);el(c,10,-120-b,122,56);fs(c,TAN);el(c,50,-146-b,56,26);col(c,BRN);c.fill();c.restore();dhead(c,x+115,1140-b,72,look=(-.6,0),t=t);c.restore() if 0 else None
    rain(c,t,220,.6);dim(c,(.02,.06,.12),.25*(1-min(1,f)));spot(c,480,1000,460,1200,(0,.01,.05),.7)
def hold(c,t,s=1):
    pass
def sF(c,t,u):
    a=T['n7']-S0['F'];p=ss(u,.1,a);c.save();cam(c,1.05,540,900);room(c,t);c.restore();dim(c,(.05,.02,.03),.55)
    c.save();z=lerp(1.15,2.06,p);cam(c,z,lerp(540,551,p),lerp(780,1130,p));poster(c,800,820,1.0,0,rot=-.01)
    for i,(yy,x0,w) in enumerate(((1098,330,440),(1134,360,380),(1170,390,320))):
        d=D['n7'][0]/3;q=cl((u-a-i*d)/d)
        if q>0:c.rectangle(x0-0,yy+6,w*q,5);col(c,(.85,.15,.12));c.fill()
    c.restore();spot(c,540,850,480,1150,(.05,.0,.02),.6)
def sG(c,t,u):
    m=talk('g1',t);cam(c,1.32+.05*u,540,1010);room(c,t);sitgirl(c,540,1290,1.05,t,[(-52,-215),(52,-215)],ang=.0,look=(-.15,1),brow=.8,wide=.35,mouth=m,smile=-.5,tilt=-.07);dlie(c,560,1390,1.18,t,lid=1);spot(c,540,900,430,1150,(.06,.02,.02),.65)
def sH(c,t,u):
    b=T['n8']-S0['H'];l=1-ss(u,b+.55,b+.8);l2=1-ss(u,b+1.45,b+1.6);p=ss(u,b+1.4,b+1.8);cam(c,1.0+.16*p+.03*u,540,900)
    c.rectangle(-400,-400,1900,2700);col(c,hx('a63f2c'));c.fill();el(c,540,900,900,900);col(c,hx('e2a13d'));c.set_line_width(30);c.stroke()
    c.save();c.translate(850,1150);dlie(c,0,0,0.01,t);c.restore();el(c,960,980,640,430);fs(c,TAN,10);el(c,1100,760,330,190);col(c,BRN);c.fill()
    for x,k in((180,WHT),(760,TAN)):rr(c,x-190,1160,440,130,65);fs(c,k,10)
    dhead(c,540,860,390,lid=l,lid2=l2,human=1,look=(0,-.1),t=t);dim(c,(.1,.02,.02),.18+.2*p);spot(c,540,850,440,1100,(.05,0,.02),.8)
def sI(c,t,u):
    a=.15;k=1 if (u>a and u<a+.75) or (u>1.5 and u<2.6) else 0;cam(c,1.02+.13*ss(u,0,2.6),540,900);inhall(c,t,shadow=ss(u,-.2,.2),sx=6*sin(t*60)*k,shake=k,fl=flash(u,1.2,.35));dim(c,(.03,.02,.06),.28);spot(c,540,800,400,1100,(.02,.01,.04),.75)
def sJ(c,t,u):
    b=T['n10']-S0['J'];o=ss(u,.05,.45);cam(c,1.05+.22*ss(u,b,b+1.9),540,lerp(960,1080,ss(u,b,b+1.9)));outside(c,t,flash(u,.35,.4));rain(c,t,150,.5)
    c.rectangle(-400,1500,1900,800);fs(c,hx('77614c'),8);el(c,540,1500,250,34);col(c,hx('4a3a2c'),.8);c.fill()
    dsit(c,540,1500,1.55,t,mud=1,shiv=1,look=(0,-.5),ears=-.3)
    for a_ in(-1,1):c.rectangle(540+a_*600-150,-400,300,2700);fs(c,hx('e9dcc0'),9)
    if o<1:c.save();c.translate(-520*0,0);w=780*(1-o);doorface(c,150,-60,max(4,w),1600,'2f7d78','1f5a57');c.restore()
    spot(c,540,950,480,1200,(.02,.02,.06),.6)
def sK(c,t,u):
    cam(c,1.0+.05*u,540,930);inh=1;vgrad(c,-400,-400,1900,1700,[(0,hx('54402f')),(1,hx('97673c'))])
    for i in range(-4,14):c.rectangle(i*130,-400,64,1700);col(c,(1,.9,.6),.07);c.fill()
    floor(c,1080);lamp(c,960,1100)
    dlie(c,890,1160,.66,t,lid=0,human=1,look=(-.5,.1),lift=.6)
    person(c,560,1330,1.35,EM,0,0,[(-98,-152),(98,-152)],h=dict(ang=-.15,look=(.1,.9),brow=.7,wide=.4,lid=blink(t)))
    # muddy Biscuit from behind, close
    c.save();c.translate(215+4*sin(t*50),1840);k=1.2;c.scale(k,k)
    el(c,0,-150,190,230);fs(c,TAN,9);patch(c,[(-70,-160,70,60),(80,-250,50,40)],MUD,.8);el(c,0,-430,132,112);fs(c,TAN,9);el(c,0,-470,90,60);col(c,BRN);c.fill()
    for q in(-1,1):el(c,q*118,-410,38,84,q*-.25);fs(c,BRN if q>0 else BRD,8)
    rr(c,-112,-342,224,40,20);fs(c,hx('e0342e'),8);c.restore()
    rain(c,t,40,.25);spot(c,540,900,460,1150,(.03,.01,.03),.6)
def sL(c,t,u):
    b=T['n12']-S0['L'];g=ss(u,b+.1,b+.45);cam(c,1.0+.25*g,540,900,dx=5*sin(t*55)*g,dy=4*sin(t*49)*g);outside(c,t,flash(u,b+.5,.4),y=640)
    c.save();c.translate(540,2230);dsit(c,0,0,3.35,t,mud=1,grr=g,look=(0,-.6),ears=.25*g);c.restore();rain(c,t,150,.5);dim(c,(.12,.0,.02),.12*g);spot(c,540,900,430,1100,(.05,0,.02),.8)
def handp(c,x,y,q,k=EM):limb(c,[(540+q*700,1900),(540+q*620,1400),(x,y+30)],110,k['top']);el(c,x,y,64,52);fs(c,k['sk']);rr(c,x-q*60-22,y-44,64,44,20);fs(c,k['sk'])
def sM(c,t,u):
    b=T['n13']-S0['M']+1.25;p=ss(u,b-.1,b+.5);cam(c,1.0+.5*p,lerp(540,700,p),lerp(900,840,p));c.save();inhall(c,t,0);c.restore();dim(c,(.05,.02,.03),.55);w=p*(10+8*sin(u*9))
    c.save();c.translate(790,820);c.rotate(-.01);c.move_to(0,-390);c.line_to(26+w*2.4,-376);c.line_to(26+w*2.4,404);c.line_to(0,390);c.close_path();fs(c,hx('cdbf98'),8);c.restore()
    poster(c,790,820,1.0,0,rot=-.01,edge=0);handp(c,300,1120,-1);handp(c,850,1140,1);spot(c,540,850,460,1150,(.05,.0,.02),.6)
def sN(c,t,u):
    b=T['n15']-S0['N'];f=back(u,b-.55,b+.05) if u>b-.55 else 0;f=max(0,f);p=ss(u,b-.55,b);s=lerp(1.0,.98,p);cam(c,1.0+.1*ss(u,b,b+1.6),540,800);inhall(c,t,0);dim(c,(.05,.02,.03),.55)
    poster(c,lerp(790,540,p),820,s,min(f,1.03),rot=-.01*(1-p));handp(c,lerp(300,110,p),1140,-1);handp(c,lerp(850,975,p),1140,1);spot(c,540,850,520,1200,(.05,.0,.02),.55)
def sO(c,t,u):
    b=T['n16']-S0['O']+1.55;p=ss(u,b-.15,b+.25)
    c.rectangle(0,0,W,H);col(c,hx('54402f'));c.fill();c.save();cam(c,2.0,755,905);poster(c,540,820,.98,1);c.restore()
    if p>0:
        c.save();c.rectangle(0,lerp(1920,880,p),1080,1920);c.clip();c.translate(0,lerp(1040,0,p));c.rectangle(0,880,1080,1100);col(c,hx('54402f'));c.fill();glow(c,900,900,700,(1,.7,.3),.4)
        person(c,540,1990,2.0,EM,0,0,h=dict(look=(0,-.3),brow=.9,wide=1,smile=-.7,mouth=.0,lid=0),legs=0);c.rectangle(-20,872,1120,18);fs(c,hx('fdf6df'),7);c.restore()
    spot(c,540,900,520,1200,(.05,.0,.02),.5)
def sP(c,t,u):
    b=T['n17']-S0['P'];p=ss(u,b+1.0,b+2.3);f=flash(u,b+1.9,.6);cam(c,1.0+.42*p,lerp(540,560,p),lerp(950,860,p));outside(c,t,f,y=880)
    coat(c,640,1190,1.12,t,mud=1,look=(0,.0),brow=.8,wide=.2,smile=-.5);dsit(c,350,1530,.98,t,mud=1,shiv=.6,look=(.2,-.5))
    rain(c,t,230,.6);dim(c,(.02,.05,.1),.22*(1-min(1,f)));spot(c,540,850,360,1050,(0,.01,.04),.75)
def sQ(c,t,u):
    m=talk('g2',t);q=ss(t,T['g2']+D['g2'][0]*.38,T['g2']+D['g2'][0]*.5);cam(c,1.04+.05*u,540,900);outside(c,t,0,y=1000,gate=0);point=[(-98,-152),(98,-152)]
    coat(c,540,1950,2.5,t,point,mud=1,ang=.35*(1-q)*1,look=(.5*(1-q),-.1),brow=1,wide=.5,mouth=m,smile=-.6)
    rain(c,t,200,.55);spot(c,540,850,420,1100,(0,.01,.04),.65)
def sR(c,t,u):
    a=T['d1']-S0['R'];m=talk('d1',t);l=ss(u,.35,.7);g=ss(t,E_['d1']+.15,E_['d1']+.7);p=ss(t,E_['d1']+.1,E_['d1']+.9);cam(c,lerp(1.35,1.27,p)+.03*u,540,lerp(1080,1040,p));room(c,t,flash(u,a+.0,.4)*0+flash(t,E_['d1']+.15,.5))
    sitgirl(c,540,1240,1.02,t,[(-52,-215),(52,-215)],ang=0,look=(0,.7*(1-g)),evil=1 if g>.35 else 0,grin=.75*g,brow=.3,lid=0,smile=.2)
    dlie(c,560,1330,1.18,t,lid=1-l,human=1,lift=.75*l,look=(0,-.1),mouth=m)
    dim(c,(.12,.0,.03),.12+.05*g);spot(c,540,900,430,1100,(.05,0,.02),.75)
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"This LOST dog|is asleep/on YOUR feet|right now.",'n2':"The poster was taped/to your front door.",'n3':"Same torn ear.|Same white paw.",'n4':"Only the red collar/is missing.",'n5':"Biscuit lost it/in the storm last week,|the night you BOTH/came home/from the woods.",'n6':"Then you read/the small print.",'n7':"If something that/looks like him|is already inside,|DON'T let it/sleep near you.",'g1':"Biscuit?",'n8':"He is not asleep.|He never was.",'n9':"Then, something scratches|at the front door.",'n10':"Muddy.|Shivering.|Red collar.",'n11':"But he doesn't growl/at the other dog.",'n12':"He growls at YOU.",'n13':"That's when you notice.|The poster is/folded in half.",'n14':"LOST: my dog.",'n15':"AND ME.",'n16':"It's your handwriting.|But you never/wrote it.",'n17':"And behind Biscuit,/in the rain,|stands the girl/who did.",'g2':"Mom?|That is NOT me.",'d1':"They found us."}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        if not a-.03<=t<a+d+.3:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else a+d+.3
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'g':(1,.88,.35),'d':(1,.42,.36)}.get(k[0],(1,1,1));z=76;m=max(map(len,p));z=min(76,76*22/max(m,22))
                c.save();c.translate(540,1450);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.2+z*.35,z,kk,'Poppins',ow=22)
                c.restore()
    e=E_['d1']+.5
    if t>e:
        v=back(t,e,e+.25);c.save();c.translate(540,1370);c.scale(.8+.2*v,.8+.2*v);txt(c,"Would your dog",0,0,84,(1,1,1),'Poppins',ow=24);txt(c,"growl at YOU?",0,98,92,(1,.86,.3),'Poppins',ow=24);txt(c,"Subscribe, if you are still you.",0,176,46,(1,1,1),'Poppins',ow=16);c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.32*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)
def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in 'EIP' else 1,(e-t)/.25 if n in 'DE' else 1,(e-t)/.12 if n=='L' else 1)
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
