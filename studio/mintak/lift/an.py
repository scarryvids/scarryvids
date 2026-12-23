import cairocffi as C,numpy as np,cv2,math,random,json,subprocess,sys,os
from multiprocessing import Pool
W,H,F=1080,1920,30;cv2.setNumThreads(1);pi=math.pi;sin,cos=math.sin,math.cos
D=json.load(open('v/d.json'));DUR=61.4
VO=dict(n1=.6,n2=2.7,n3=6.9,n4=12.3,n5=14.7,n6=19.3,n7=22.3,m1=27.1,d1=29.95,d2=32.0,n8=33.9,n9=39.6,n10=43.7,a1=48.5,d3=55.2,n11=58.4)
SC=[('A',0,6.4),('B',6.4,19.),('C',19.,29.8),('K',29.8,33.8),('P',33.8,35.6),('R',35.6,39.3),('D',39.3,43.4),('E',43.4,52.),('G',52.,57.6),('Z',57.6,DUR)]
INK=(.05,.045,.09)
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def ss(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def back(t,a,b):x=cl((t-a)/(b-a))-1;return 1+2.7*x**3+1.7*x*x
def lerp(a,b,x):return a+(b-a)*x
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
import soundfile as sf
ENV={}
for k in VO:
    a,_=sf.read(f'v/{k}.wav');n=1470;e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]);ENV[k]=np.convolve(e/e.max(),[.25,.5,.25],'same')
def talk(k,t):
    i=int((t-VO[k])*30);return float(cl(ENV[k][i]*1.35)) if 0<=i<len(ENV[k]) else 0.
def col(c,k,a=1):c.set_source_rgba(*k,a)
def fs(c,k,w=7,o=INK):
    col(c,k)
    if w:c.fill_preserve();col(c,o);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    else:c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for a,b,s in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(a,b,r,math.radians(s),math.radians(s+90))
    c.close_path()
def el(c,x,y,a,b,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(max(a,.01),max(b,.01));c.new_sub_path();c.arc(0,0,1,0,2*pi);c.close_path();c.restore()
def poly(c,P):
    c.move_to(*P[0])
    for p in P[1:]:c.line_to(*p)
    c.close_path()
def limb(c,P,w,k,o=INK,ow=7):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,q in((w+2*ow,o),(w,k)):
        c.move_to(*P[0]);c.curve_to(*P[1],*P[1],*P[2]);col(c,q);c.set_line_width(ww);c.stroke()
def glow(c,x,y,r,k,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*k,a);g.add_color_stop_rgba(.4,*k,a*.35);g.add_color_stop_rgba(1,*k,0);c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def vgrad(c,x,y,w,h,st):
    g=C.LinearGradient(0,y,0,y+h)
    for o,k in st:g.add_color_stop_rgba(o,*k,*(() if len(k)==4 else (1,)))
    c.set_source(g);c.rectangle(x,y,w,h);c.fill()
FONT=None
def txt(c,s,x,y,z,k,font="Liberation Sans",an=.5,ow=0,b=True):
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL);c.set_font_size(z);e=c.text_extents(s);c.move_to(x-e[4]*an,y);c.text_path(s)
    if ow:col(c,INK);c.set_line_width(ow);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    col(c,k);c.fill()
SKN,SKD=hx('f6c9a4'),hx('e2a27f');EVS,EVD=hx('b9c4c6'),hx('8d9aa3')
def head(c,x,y,R,ang=0,look=(0,0),lid=0,wide=0,brow=0,mouth=0,smile=0,evil=0,grin=0,tilt=0,mk='kid'):
    """ang 0 = faces us, pi = back of the head"""
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(R/100,R/100)
    sk,sd=(EVS,EVD) if evil else (SKN,SKD);hr=hx('5a2f1e') if not evil else hx('2c1c1f');hl=hx('7d452b') if not evil else hx('3d2a2e')
    if mk=='mom':hr,hl=hx('8a3b22'),hx('b0532f')
    fx=sin(ang)*92;vis=cos(ang)
    if mk=='mom':
        el(c,0,-108,46,42);fs(c,hr);c.move_to(-104,10);c.curve_to(-125,-140,125,-140,104,10);c.curve_to(110,60,-110,60,-104,10);fs(c,hr)
    for s in(-1,1):
        ex=s*98*abs(cos(ang))+0;el(c,ex-sin(ang)*20*0,8,20,25);fs(c,sk if vis>-.2 else sd)
    el(c,0,0,100,96);fs(c,sk)
    c.save();el(c,0,0,96.5,92.5);c.clip()
    el(c,-26,-22,112,108);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(-150,-150,300,300);col(c,sd,.55);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    if vis>-.25:
        q=max(.12,cl(vis+.2));c.save();c.translate(fx,0);c.scale(q,1)
        er=1+.22*wide
        for s in(-1,1):
            x0=s*39;yb=2
            if evil:
                el(c,x0,yb,25*er,31*er);col(c,(.015,.01,.02));c.fill()
                el(c,x0+look[0]*6,yb+look[1]*6,4.2,4.2);col(c,(1,.95,.9));c.fill()
                c.move_to(x0-20,yb+34);c.curve_to(x0-6,yb+45,x0+8,yb+45,x0+20,yb+32);col(c,EVD);c.set_line_width(5);c.stroke()
            else:
                el(c,x0,yb,24*er,30*er);fs(c,(1,1,1),5);p=11.5-3.5*wide
                el(c,x0+look[0]*11,yb+look[1]*13,p,p*1.12);col(c,(.1,.07,.1));c.fill();el(c,x0+look[0]*11-3,yb+look[1]*13-4,3.6,3.6);col(c,(1,1,1));c.fill()
                if lid>0:
                    c.save();el(c,x0,yb,26*er,32*er);c.clip();c.rectangle(x0-40,yb-34*er,80,68*er*lid);col(c,sk);c.fill();c.restore()
                    c.move_to(x0-23,yb-32*er+64*er*lid);c.line_to(x0+23,yb-32*er+64*er*lid);col(c,INK);c.set_line_width(5);c.stroke()
                    if mk=='mom':pass
            if not evil:
                c.move_to(x0-22,-38-10*wide+s*brow*-9);c.line_to(x0+22,-38-10*wide+s*brow*9);col(c,hr if mk=='kid' else hx('6b2a16'));c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        if not evil:
            c.move_to(-5,30);c.curve_to(2,38,8,34,8,28);col(c,INK,.75);c.set_line_width(5);c.stroke()
            for s in(-1,1):el(c,s*58,38,14,8);col(c,(.95,.45,.4),.28);c.fill()
        if evil:
            w=34+34*grin;yb=52-6*grin;dp=8+26*grin+16*mouth
            c.move_to(-w,yb-10*grin);c.curve_to(-w*.5,yb+dp*1.25,w*.5,yb+dp*1.25,w,yb-10*grin);c.curve_to(w*.5,yb+dp*.32-mouth*9,-w*.5,yb+dp*.32-mouth*9,-w,yb-10*grin);c.close_path()
            if grin<.12 and mouth<.05:col(c,INK);c.set_line_width(5);c.stroke()
            else:
                col(c,(.06,.0,.02));c.fill_preserve();c.save();c.clip()
                for i in range(-6,7):
                    xx=i*w/6.2;poly(c,[(xx-w/12.4,yb-30),(xx+w/12.4,yb-30),(xx,yb+dp*.62-abs(i)*1.2)]);col(c,(.93,.9,.8));c.fill()
                    poly(c,[(xx-w/12.4+w/12.4,yb+dp*1.5),(xx+w/12.4+w/12.4,yb+dp*1.5),(xx+w/12.4,yb+dp*.72-abs(i)*2.6)]);c.fill()
                c.restore();c.move_to(-w,yb-10*grin);c.curve_to(-w*.5,yb+dp*1.25,w*.5,yb+dp*1.25,w,yb-10*grin);c.curve_to(w*.5,yb+dp*.32-mouth*9,-w*.5,yb+dp*.32-mouth*9,-w,yb-10*grin);c.close_path();col(c,INK);c.set_line_width(5);c.stroke()
        elif mouth>.06:
            el(c,0,58,15+7*mouth-6*wide*0,5+17*mouth);fs(c,(.35,.06,.1),5);c.save();el(c,0,58,15+7*mouth,5+17*mouth);c.clip();el(c,0,58+17*mouth,13,9);col(c,(.9,.4,.42));c.fill();c.restore()
        else:
            c.move_to(-17,57-smile*4);c.curve_to(-7,57+smile*10,7,57+smile*10,17,57-smile*4);col(c,INK);c.set_line_width(6);c.stroke()
        c.restore()
    c.restore()
    if mk=='kid':
        if vis>-.25:
            o=fx*.35;c.move_to(-103,6);c.curve_to(-122,-60,-90,-128,-10,-122);c.line_to(8,-146);c.line_to(26,-118);c.line_to(58,-126);c.line_to(62,-104);c.curve_to(110,-80,112,-30,103,6);c.line_to(88,-30)
            c.line_to(64+o,-46);c.line_to(50+o,-26);c.line_to(26+o,-54);c.line_to(4+o,-24);c.line_to(-22+o,-54);c.line_to(-48+o,-26);c.line_to(-66+o,-48);c.line_to(-90,-26);c.close_path();fs(c,hr)
            c.move_to(-70,-80);c.curve_to(-50,-104,-20,-108,0,-104);col(c,hl);c.set_line_width(9);c.stroke()
        if vis<=.0:
            a=cl(-vis*1.6);c.save();c.translate(-sin(ang)*25,0)
            c.move_to(-105,10);c.curve_to(-125,-60,-90,-128,-10,-122);c.line_to(8,-146);c.line_to(26,-118);c.line_to(58,-126);c.line_to(62,-104);c.curve_to(118,-80,112,-10,105,10)
            for i in range(7):c.line_to(105-i*30-8,66+(i%2)*18);c.line_to(105-(i+1)*30+10,60)
            c.close_path()
            if a>=.99 or True:fs(c,hr)
            c.move_to(8,-90);c.curve_to(30,-60,20,-30,4,-20);col(c,hl);c.set_line_width(7);c.stroke();c.restore()
    else:
        if vis>-.25:
            c.move_to(-104,14);c.curve_to(-122,-70,-70,-122,0,-120);c.curve_to(70,-122,122,-70,104,14);c.curve_to(96,-40,60,-62,20,-66);c.curve_to(-20,-40,-70,-40,-104,14);c.close_path();fs(c,hr);c.move_to(-60,-88);c.curve_to(-30,-106,10,-108,40,-98);col(c,hl);c.set_line_width(9);c.stroke()
    c.restore()
def kid(c,x,y,s,t=0,walk=0,hands=None,bk=0,evil=0,bob=0,h={},lean=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(lean)
    ct,cd=(hx('1f8f95'),hx('14666f')) if not evil else (hx('2d5a60'),hx('1d3f46'));sc=hx('f08a24') if not evil else hx('8d4f22')
    ph=t*2*pi;by=-abs(sin(ph))*14*walk+bob
    el(c,0,2,120,18);col(c,(0,0,0),.33);c.fill()
    for q in(-1,1):
        l=max(0,sin(ph+(q>0)*pi))*walk;fx,fy=q*36,-14-46*l
        limb(c,[(q*32,-120+by),(q*36,-66-30*l),(fx,fy-14)],36,hx('2c3566') if not evil else hx('1c2140'));el(c,fx+q*4,fy,33,18);fs(c,hx('7a3b2a') if not evil else hx('3b2220'))
    c.translate(0,by)
    if hands is None:
        a=sin(ph)*walk;hands=[(-104,-150-34*a),(104,-150+34*a)]
    A=lambda q,hh:(limb(c,[(q*66,-262),(q*104 if abs(hh[0])>60 or hh[1]>-240 else q*118,(-262+hh[1])/2+22),hh],38,ct),el(c,hh[0],hh[1],23,23),fs(c,EVS if evil else SKN))
    back_=[(q,hh) for q,hh in zip((-1,1),hands) if hh[1]>-240]
    for q,hh in back_:A(q,hh)
    c.move_to(-66,-290);c.curve_to(-96,-230,-104,-160,-98,-104);c.curve_to(-40,-88,40,-88,98,-104);c.curve_to(104,-160,96,-230,66,-290);c.close_path();fs(c,ct)
    c.save();c.move_to(-66,-290);c.curve_to(-96,-230,-104,-160,-98,-104);c.curve_to(-40,-88,40,-88,98,-104);c.curve_to(104,-160,96,-230,66,-290);c.close_path();c.clip();c.rectangle(44,-300,80,220);col(c,cd,.75);c.fill()
    if not bk:
        c.move_to(0,-290);c.line_to(0,-90);col(c,INK);c.set_line_width(5);c.stroke()
        for q in(-1,1):c.move_to(q*36-20*0,-160);c.line_to(q*74,-170);c.stroke()
    c.restore()
    if bk:
        rr(c,-68,-282,136,158,34);fs(c,hx('d9483b') if not evil else hx('6e2b2a'));rr(c,-46,-206,92,64,18);fs(c,hx('b5382f') if not evil else hx('552122'),5)
    rr(c,-72,-312,144,44,22);fs(c,sc)
    if not bk:c.move_to(24,-276);c.line_to(58,-276);c.line_to(64,-196);c.line_to(32,-192);c.close_path();fs(c,sc)
    head(c,0,-392,100,**{**dict(evil=evil,ang=pi if bk else 0),**h})
    for q,hh in zip((-1,1),hands):
        if (q,hh) not in back_:A(q,hh)
    c.restore()
def blink(t):x=(t*.37)%1;return 1 if x<.045 else 0
# ------- places
def panel_house(c,t):
    vgrad(c,0,0,W,H,[(0,hx('0b1033')),(.55,hx('2b2a5e')),(.8,hx('4a3a6b')),(1,hx('1a1836'))])
    rn=random.Random(4)
    for i in range(70):
        a=.4+.4*sin(t*2+i);el(c,rn.uniform(0,W),rn.uniform(0,800),2.4,2.4);col(c,(1,1,.9),a);c.fill()
    glow(c,870,300,380,(.95,.9,.7),.5);el(c,870,300,86,86);col(c,hx('fbf0c4'));c.fill();el(c,836,280,78,80);col(c,hx('1a1f4a'),.0);c.fill();el(c,890,280,17,15);col(c,hx('dfd09b'));c.fill();el(c,845,330,11,10);c.fill()
    for i,(x,w,h) in enumerate(((-60,260,560),(870,300,640))):
        c.rectangle(x,1330-h,w,h+100);col(c,hx('1d1c45'));c.fill()
        for a in range(4):
            for b in range(int(h/90)):
                if rn.random()<.25:c.rectangle(x+30+a*60,1330-h+34+b*90,28,40);col(c,hx('d99b4a'),.55);c.fill()
    x0,x1,y0=190,850,440;c.rectangle(x0,y0,x1-x0,920);fs(c,hx('59608f'),9);c.rectangle(x1-120,y0,120,920);col(c,hx('434a78'),.6);c.fill();c.rectangle(x0-16,y0-26,x1-x0+32,34);fs(c,hx('3b3f6b'),8)
    rn=random.Random(11);off={(r,q):rn.uniform(1.2,5.6) for r in range(6) for q in range(4)}
    for r in range(6):
        y=y0+36+r*122
        c.rectangle(x0+4,y+102,x1-x0-8,7);col(c,hx('3b3f6b'));c.fill()
        for q in range(4):
            x=x0+42+q*152;lit=t<off[r,q] or (r==2 and q==1);c.rectangle(x,y,92,76);fs(c,hx('ffcf6b') if lit else hx('252a55'),6)
            if lit:c.rectangle(x+4,y+4,26,68);col(c,hx('f3a94a'));c.fill()
            c.move_to(x+46,y);c.line_to(x+46,y+76);col(c,INK);c.set_line_width(5);c.stroke()
    glow(c,520,1250,330,(1,.8,.4),.35);c.rectangle(430,1180,180,180);fs(c,hx('2a2347'),8);c.rectangle(446,1196,148,164);col(c,hx('ffcc70'));c.fill();c.move_to(520,1196);c.line_to(520,1360);col(c,INK);c.set_line_width(7);c.stroke();c.rectangle(400,1150,240,32);fs(c,hx('8a4553'),7)
    vgrad(c,0,1360,W,560,[(0,hx('3a3763')),(1,hx('14132c'))]);c.move_to(0,1360);c.line_to(W,1360);col(c,INK);c.set_line_width(8);c.stroke()
    poly(c,[(440,1364),(600,1364),(700,1600),(340,1600)]);col(c,(1,.8,.45),.16);c.fill()
    c.rectangle(94,860,16,520);fs(c,hx('26264d'),6);rr(c,60,830,130,34,14);fs(c,hx('26264d'),6);glow(c,150,880,280,(1,.88,.5),.55);poly(c,[(110,866),(180,866),(330,1440),(-30,1440)]);col(c,(1,.9,.55),.13);c.fill()
def rain(c,t):
    rn=random.Random(1);c.set_line_width(3);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(130):
        x=rn.uniform(-50,W+200);v=rn.uniform(1500,2100);y=(rn.uniform(0,H)+v*t)%(H+100)-60;xx=x-y*.09;c.move_to(xx,y);c.line_to(xx-5,y+52);col(c,(.75,.82,1),.28);c.stroke()
def disp(c,x,y,s,n,red=0,up=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-105,-62,210,124,18);fs(c,hx('17131f'),8)
    k=(1,.12,.12) if red else (1,.62,.15);glow(c,12,0,120,k,.5);txt(c,n,24,40,112,k)
    d=1 if up else -1;poly(c,[(-68,-20*d+0),(-88,16*d),(-48,16*d)]);col(c,k);c.fill();c.restore()
def btns(c,x,y,on):
    rr(c,x-70,y,140,440,22);fs(c,hx('8c93a6'),7)
    for i in range(8):
        n=('7' if 0 else '654321F')[i-1] if i else None
        if n is None:continue
        bx=x+(-30 if i%2 else 30);by=y+50+((i-1)//2)*98;L=n==on;el(c,bx,by,25,25);fs(c,hx('ffd45e') if L else hx('dfe3ec'),5);txt(c,n,bx,by+12,34,INK)
        if L:glow(c,bx,by,80,(1,.8,.3),.7)
    return x+30,y+50
def lift(c,t,n,red,up,on,lamp=1):
    vgrad(c,0,0,W,H,[(0,hx('20243f')),(1,hx('20243f'))])
    c.rectangle(150,330,780,1090);fs(c,hx('6d7691'),9)
    for i in range(3):rr(c,180+i*245,400,230,930,16);fs(c,hx('7f89a6') if i!=1 else hx('8791ae'),5)
    poly(c,[(0,150),(150,330),(150,1420),(0,1640)]);fs(c,hx('525a76'),9);poly(c,[(W,150),(930,330),(930,1420),(W,1640)]);fs(c,hx('475069'),9)
    poly(c,[(0,0),(W,0),(W,150),(930,330),(150,330),(0,150)]);fs(c,hx('383f59'),9);poly(c,[(0,1640),(150,1420),(930,1420),(W,1640),(W,H),(0,H)]);fs(c,hx('3b3350'),9)
    for i in range(1,6):c.move_to(150+i*130,1420);c.line_to(150+i*130+(i-3)*150,H);col(c,INK,.35);c.set_line_width(5);c.stroke()
    poly(c,[(330,170),(750,170),(700,270),(380,270)]);fs(c,(1,.97,.8) if lamp>.5 else hx('5a5a66'),8)
    if lamp>.2:glow(c,540,260,900,(1,.93,.65),.36*lamp)
    rr(c,186,960,708,28,14);fs(c,hx('b9c0d2'),6);disp(c,540,440,1.15,n,red,up);btns(c,832,560,on)
def corr(c,t,dark,far=1):
    vp=(540,800);vgrad(c,0,0,W,H,[(0,hx('17142b')),(1,hx('17142b'))]);f=.2
    P=[(-160,-100),(1240,-100),(1240,1900),(-160,1900)];q=[(lerp(vp[0],x,f),lerp(vp[1],y,f)) for x,y in P]
    for i,k in enumerate(('252043','3a3560','3d2c40','342f58')):poly(c,[P[i],P[(i+1)%4],q[(i+1)%4],q[i]]);fs(c,hx(k),6)
    poly(c,q);fs(c,hx('1d1935'),6)
    for i in range(1,7):
        g=f+(1-f)*(i/7)**1.8
        for s in(0,1):
            g2=g+.075*g*2;X=(-160,1240)[s];xa,xb=lerp(vp[0],X,g),lerp(vp[0],X,g2)
            y=lambda gg,yy:lerp(vp[1],yy,gg)
            if i%2:poly(c,[(xa,y(g,350)),(xb,y(g2,350)),(xb,y(g2,1900)),(xa,y(g,1900))]);fs(c,hx('6b3a3c'),5);el(c,lerp(xa,xb,.2),y(g*1.03,1200),8*g+2,8*g+2);fs(c,hx('d8a945'),3)
        if i<6:
            on=i>dark;xc=540;yy=lerp(vp[1],-100,g);poly(c,[(xc-90*g,yy),(xc+90*g,yy),(xc+105*g,yy-22*g),(xc-105*g,yy-22*g)]);fs(c,(.8,1,.8) if on else hx('2a2740'),4)
            if on:glow(c,xc,yy+30,520*g,(.6,.95,.7),.3)
    for i in range(1,8):
        g=f+(1-f)*(i/8)**1.8;c.move_to(lerp(540,-160,g),lerp(800,1900,g));c.line_to(lerp(540,1240,g),lerp(800,1900,g));col(c,INK,.4);c.set_line_width(4);c.stroke()
def doors(c,o,shake=0):
    """lift doors seen from inside. o=opening 0..1"""
    for s in(-1,1):
        x=540+s*o*430+shake;a,b=(x-460,x) if s<0 else (x,x+460)
        c.rectangle(a,330,460,1190);fs(c,hx('8791ae'),9);c.rectangle(a+(40 if s<0 else 36),400,380,1040);fs(c,hx('7a84a1'),5);c.rectangle(x+(-16 if s<0 else 4),330,12,1190);col(c,hx('5d6683'));c.fill()
    # frame
    for r in((-10,-10,W+20,345),(-10,1510,W+20,430),(-10,-10,130,H+20),(960,-10,130,H+20)):c.rectangle(*r);col(c,hx('4b5470'));c.fill()
    c.rectangle(120,335,840,1175);col(c,INK);c.set_line_width(10);c.stroke();poly(c,[(0,1640),(120,1512),(960,1512),(W,1640),(W,H),(0,H)]);fs(c,hx('332c46'),8)
def home(c,t,o):
    vgrad(c,0,0,W,H,[(0,hx('4a4470')),(.7,hx('5a4e78')),(1,hx('3b3358'))]);c.rectangle(0,1440,W,480);fs(c,hx('3a2f4c'),8);c.rectangle(0,1400,W,40);fs(c,hx('6f5f86'),7)
    x0,x1,y0=270,810,400;c.rectangle(x0-40,y0-40,x1-x0+80,1084);fs(c,hx('8a5a48'),9);c.rectangle(x0,y0,x1-x0,1044);col(c,hx('ffd58a'));c.fill()
    txt(c,"4/2",960,760,54,hx('f4e2b0'),ow=9)
def room(c,t,l=1):
    vgrad(c,270,400,540,1044,[(0,hx('f2b765')),(1,hx('d98f4e'))]);c.rectangle(270,1200,540,250);fs(c,hx('8c5136'),7)
    rr(c,330,520,170,190,8);fs(c,hx('24305e'),8);c.move_to(415,520);c.line_to(415,710);c.move_to(330,615);c.line_to(500,615);col(c,hx('fff0d0'));c.set_line_width(8);c.stroke()
    c.move_to(600,400);c.line_to(600,560);col(c,INK);c.set_line_width(6);c.stroke();poly(c,[(565,560),(635,560),(680,630),(520,630)]);fs(c,hx('c9463c'),7);glow(c,600,650,420,(1,.95,.6),.55*l)
def table(c):
    for x in(420,770):c.rectangle(x,1070,20,190);fs(c,hx('6d3d27'),5)
    rr(c,390,1040,430,36,10);fs(c,hx('a9623c'),7);el(c,560,1032,46,12);fs(c,(.95,.95,1),5);rr(c,650,985,44,52,8);fs(c,hx('5b8fd0'),5)
def mom(c,x,y,s,t,**h):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,0,140,18);col(c,(0,0,0),.3);c.fill()
    for q in(-1,1):limb(c,[(q*34,-180),(q*34,-90),(q*36,-24)],34,SKN);el(c,q*42,-10,38,17);fs(c,hx('e98fb0'))
    limb(c,[(-78,-480),(-150,-400),(-52,-350)] if not h.get('gasp') else [(-78,-480),(-150,-400),(-30,-560)],44,hx('7b4fa3'))
    c.move_to(-74,-520);c.curve_to(-112,-400,-120,-250,-128,-130);c.curve_to(-50,-110,50,-110,128,-130);c.curve_to(120,-250,112,-400,74,-520);c.close_path();fs(c,hx('8a5bb5'))
    c.move_to(-34,-524);c.line_to(0,-440);c.line_to(34,-524);c.close_path();fs(c,SKN,6);c.move_to(0,-440);c.line_to(0,-120);col(c,INK);c.set_line_width(5);c.stroke();rr(c,-106,-346,212,30,12);fs(c,hx('6a3f90'),6)
    limb(c,[(78,-480),(150,-410),(110,-300)],44,hx('7b4fa3'));el(c,110,-296,23,23);fs(c,SKN)
    g=h.pop('gasp',0)
    if g:el(c,-34,-566+10,24,24);
    if g:fs(c,SKN)
    head(c,0,-616,104,mk='mom',**h);c.restore()
# ------- shots
def cam(c,z,cx=540,cy=900,dx=0,dy=0,r=0):c.translate(cx+dx,cy+dy);c.rotate(r);c.scale(z,z);c.translate(-cx,-cy)
def shk(t,a,d=.5,m=22):
    x=t-a;return (0,0) if not 0<=x<d else (m*sin(x*83)*(1-x/d)**2,m*cos(x*71)*(1-x/d)**2)
def floor_(t):
    for a,n in((17.,'7'),(13.4,'6'),(12.4,'5'),(11.6,'4'),(10.8,'3'),(10.,'2'),(9.2,'1')):
        if t>=a:return n
    return 'F'
def dA(c,t):
    cam(c,1.0+.035*t,520,1200);panel_house(c,t);u=cl((t-.0)/4.3);x=lerp(-140,520,u);wk=1 if u<1 else 0;g=ss(t,4.4,5.4)
    if t<5.5:
        c.save()
        kid(c,x,1500-150*g,.62-.16*g,t*1.9,1 if t<5.4 else 0,bk=t>4.4,h=dict(look=(.8,.1),ang=pi if t>4.4 else .55,lid=blink(t)));c.restore()
    rain(c,t)
def dB(c,t):
    jx,jy=shk(t,17.,.7,26);z=1+.02*(t-6.4)+1.15*ss(t,15.6,17.2);cam(c,z,540,lerp(900,440,ss(t,15.6,17.)),jx+3*sin(t*37)*(t>9),jy+3*cos(t*41)*(t>9))
    n=floor_(t);lamp=1 if not(12.05<t<12.15 or 13.7<t<13.78 or 13.9<t<14. or 17.<t<17.12) else .1
    lift(c,t,n,n=='7',1,'4' if t>8.4 else None,lamp);w=ss(t,12.,12.8)
    r=ss(t,7.6,8.3)*(1-ss(t,8.8,9.3));hy=(lerp(118,196,r),lerp(-150,-428,r))
    kid(c,470,1500,1.22,0,0,[(-104,-150),(hy)],bob=2.5*sin(t*2.4),h=dict(ang=.35*r,look=(.75*r+.05,-.1*r-.95*ss(t,9.,9.5)*(1-r)),lid=blink(t),wide=w*.75+.25*ss(t,16.9,17.2),brow=-w,mouth=.3*ss(t,13.6,14)+.5*ss(t,17,17.2),smile=1-w*1.8))
def dC(c,t):
    if t<19.8:o=0
    else:o=.12*ss(t,19.8,20.1)+.88*ss(t,20.5,22.2)
    c.save();cam(c,1+.022*max(0,t-20),540,860);dk=0 if t<28.3 else 1;corr(c,t,1 if not(23.4<t<23.5 or 25.1<t<25.17) else 5)
    a=pi*(1-ss(t,28.35,29.6));kid(c,540,1085,.40,0,0,None,bk=1,evil=1,h=dict(ang=a,look=(0,0),grin=ss(t,29.3,29.8)*.5,tilt=.22*ss(t,28.3,28.6)))
    c.rectangle(-300,-300,1700,2500);g=C.RadialGradient(540,900,150,540,900,900);g.add_color_stop_rgba(0,.02,.03,.08,.35);g.add_color_stop_rgba(1,.02,.0,.06,.8);c.set_source(g);c.fill();c.restore()
    doors(c,o,2*sin(t*60) if 19.8<t<20.6 else 0);disp(c,540,190,1.05,'7',1)
    if t>22.0:kid(c,215,1990,1.35,0,0,bk=1,bob=2.5*sin(t*2.6)+6*talk('m1',t),h=dict(tilt=.03*sin(t*1.7)))
def dK(c,t):
    z=1+.05*(t-29.8);cam(c,z,540,850,2*sin(t*31),2*cos(t*27))
    vgrad(c,-200,-200,1500,2400,[(0,hx('0d0c1f')),(.5,hx('1f2b3a')),(1,hx('08070f'))]);glow(c,540,700,900,(.3,.65,.55),.35)
    k=.5+.5*ss(t,31.3,32.);d=('d1' if t<31.6 else 'd2');fl=1
    kid(c,540,2350,3.25,0,0,evil=1,h=dict(grin=k,mouth=talk(d,t),tilt=.10*sin((t-29.8)*.9)+.14*ss(t,31.4,31.9),wide=.25*ss(t,31.4,32)))
def dP(c,t):
    cam(c,1.35+.12*(t-33.8),620,900,5*sin(t*47),5*cos(t*53),.03*sin(t*9));lift(c,t,'7',1,1,'F' if int(t*9)%2 else None,1 if int(t*7.3)%4 else .3)
    p=abs(sin(t*17));kid(c,520,1520,1.25,0,0,[(-150,-330-16*p),(lerp(150,205,p),-560)],bob=5*sin(t*34),h=dict(ang=-.15,look=(-.9 if int(t*2.2)%2 else .8,.1),wide=1,brow=-1,mouth=.75+.2*sin(t*30),tilt=.04*sin(t*22)))
def dR(c,t):
    u=cl((t-35.6)/2.7);o=1-.97*cl((t-36.5)/1.95)**1.25 if t<38.45 else 0;sx,sy=shk(t,38.45,.8,42);s2=shk(t,38.75,.3,16);cam(c,1,540,900,sx+s2[0]+4*sin(t*51),sy+s2[1])
    corr(c,t,1+int(u*5.2));p=u**2.1;s=lerp(.42,1.75,p);y=lerp(1090,1900,p)
    if t<38.6:kid(c,540+30*sin(t*9)*p,y,s,t*3.1,1,[(-170,-420-30*sin(t*38)),(170,-420+30*sin(t*38))],evil=1,h=dict(grin=1,mouth=.5+.4*sin(t*25),tilt=.16*sin(t*19),wide=.3))
    c.rectangle(-300,-300,1700,2500);g=C.RadialGradient(540,900,200,540,900,950);g.add_color_stop_rgba(0,.02,.03,.08,.12);g.add_color_stop_rgba(1,.03,0,.05,.75);c.set_source(g);c.fill()
    doors(c,o,0)
    if 37.75<t<38.5:
        for i in range(4):
            x=540-o*430;limb(c,[(x-10,800+i*46),(x+14,796+i*46),(x-52-8*i%3,806+i*47)],24,EVS,ow=6)
    disp(c,540,190,1.05,'7',1)
def dD(c,t):
    n='7' if t<40.2 else '6' if t<41.2 else '5' if t<42.3 else '4';cam(c,1.12-.02*(t-39.3),540,900,2*sin(t*37),2*cos(t*41));lift(c,t,n,n=='7',0,'4')
    b=sin((t-39.3)*7.5);kid(c,500,1500,1.22,0,0,[(-112,-150+4*b),(112,-150+4*b)],bob=7*b,h=dict(look=(.05,-.9 if t>41.4 else 0),wide=.8-.5*ss(t,41,42.6),brow=-1,mouth=.35+.22*b,lid=blink(t)))
    for i in range(2):
        q=(t*.7+i*.5)%1;el(c,500+(-1)**i*88,985+q*70,8,12);col(c,(.7,.9,1),1-q);c.fill()
def door_leaf(c,o):
    w=540*(1-.86*o);x=270;poly(c,[(x,400),(x+w,400+46*o*-1),(x+w,1444+60*o),(x,1444)]);fs(c,hx('a4513d'),9)
    if o<.4:
        for y,h in((470,380),(930,420)):rr(c,x+60*(1-o),y,w-120*(1-o),h,14);fs(c,hx('8d4232'),6)
    el(c,x+w-46*(1-o),930,17,17);fs(c,hx('f0c24f'),6)
def dE(c,t):
    o=ss(t,47.4,48.1);z=1+.24*ss(t,48.1,51.8);cam(c,z,540,850);home(c,t,o)
    if o>0:
        c.save();c.rectangle(270,400,540,1044);c.clip();room(c,t);kid(c,655,1235,.36,0,0,None,bk=1,evil=0);table(c)
        tk=talk('a1',t);g=ss(t,48.3,48.7);mom(c,500,1475,1.18,t,look=(-.25,.75),wide=.15+.85*g,brow=g,mouth=tk,lid=blink(t+.8),ang=.0);c.restore()
    door_leaf(c,o);c.rectangle(230,360,620,1084);col(c,INK);c.set_line_width(9);c.stroke() if 0 else c.new_path()
    if o>0:poly(c,[(270,1444),(810,1444),(1000,1920),(80,1920)]);col(c,(1,.82,.45),.28*o);c.fill()
    u=ss(t,43.4,45.1);x=lerp(-200,330,u);wk=u<1;k=0
    for q in(46.45,46.75,47.05):
        if 0<=t-q<.24:k=sin((t-q)/.24*pi)
    kid(c,x,1790,1.18,t*2.9,1 if wk else 0,None if wk or t>47.5 else [(-104,-150),(lerp(90,150,k),-470)],bk=1,bob=2*sin(t*3),lean=.05*wk)
def dG(c,t):
    z=lerp(1.9,3.1,ss(t,52.,56.6));a=pi*(1-ss(t,53.4,54.6));l=1 if not(54.75<t<54.85 or 55.<t<55.05 or 57.<t<57.1 or 57.25<t<57.35) else .1;q=max(0,(t-57.15)/.45)
    cam(c,z+5*q**2,655,1000,2*sin(t*29)+14*q*sin(t*80),2*cos(t*31)-210*ss(t,52.,55.));home(c,t,1);c.save();c.rectangle(270,400,540,1044);c.clip();room(c,t,l)
    e=ss(t,53.9,54.6);wv=ss(t,54.8,55.2);kid(c,655,1235,.5,0,0,[(-104,-150),(lerp(104,150,wv)+18*sin(t*11)*wv,lerp(-150,-420,wv))],bk=t<54.,evil=1 if t>53.4 else 0,h=dict(ang=a,grin=.35*e+.65*ss(t,55.9,57.2),mouth=talk('d3',t),tilt=.2*ss(t,55,56),look=(0,0)))
    if l<.5 or t>53.4:
        k=.30*ss(t,53.4,55) if l>.5 else .72;c.rectangle(270,400,540,1044);col(c,(.05,.02,.12),k);c.fill()
        if t>54:glow(c,655,1010,150,(.5,.9,.8),.16)
    table(c) if 0 else None;c.restore()
    x=lerp(420,250,ss(t,52.,55.6));mom(c,x-60,1475,1.18,t,look=(-.2,.8),wide=1,brow=1,mouth=.25)
def dZ(c,t):
    col(c,(.02,.015,.04));c.paint();u=ss(t,57.9,58.4)
    if u:
        disp(c,540,640,2.1*back(t,57.9,58.4),'7',1);glow(c,540,640,700,(1,.1,.1),.18*(1+.3*sin(t*9)))
CHK=[('n1',["Marci késő este","ért haza."]),('n2',["A panelházban csend volt.","Csak a lift zümmögött."]),('n3',["Megnyomta","a négyes gombot."]),('n4',["De a lift nem állt meg","a negyediken."]),
('n5',["A ház hatemeletes.","A kijelzőn mégis","megjelent a hetes."]),('n6',["Az ajtó lassan kinyílt."]),('n7',["A folyosó végén","egy fiú állt.","Pont olyan kabátban,","mint az övé."]),('m1',["– Hahó? Ki vagy?"]),('d1',["– Végre megjöttél."]),('d2',["– Most te","maradsz itt."]),
('n8',["És a fiú futni","kezdett felé!"]),('n9',["Az ajtó az utolsó","pillanatban becsukódott."]),('n10',["Marci a negyediken","hazarohant,","és bekopogott."]),('a1',["– Marci? De hát,","te már egy órája","itthon vagy!"]),('d3',["– Szia, Marci."]),('n11',["Te beszállnál","a liftbe?"])]
CF=os.environ.get('CF','Poppins')
def caps(c,t):
    for k,T in CHK:
        a=VO[k];d=D[k][0]
        if a-.05<=t<a+d+.45:
            tot=sum(map(len,T));p=0;pages=[T[i:i+2] for i in range(0,len(T),2)] if len(T)>2 else [T]
            if len(T)==3:pages=[T[:1],T[1:]] if k=='n5' else [T[:2],T[2:]] if k=='n10' else [T[:1],T[1:]]
            for i,P in enumerate(pages):
                n=sum(map(len,P));s=a+d*p/tot-(0 if i else .05);p+=n;e=a+d*p/tot if i<len(pages)-1 else a+d+.45
                if s<=t<e:
                    v=back(t,s,s+.2);kk={'d':(1,.36,.33),'m':(1,.88,.35),'a':(.93,.76,1)}.get(k[0],(1,1,1));z=74 if k!='n11' else 100;yy=1560 if k!='n11' else 1010
                    c.save();c.translate(540,yy);c.scale(.86+.14*v,.86+.14*v)
                    for j,l in enumerate(P):txt(c,l,0,(j-(len(P)-1)/2)*z*1.22+z*.35,z,kk,CF,ow=20)
                    c.restore()
S=dict(A=dA,B=dB,C=dC,K=dK,P=dP,R=dR,D=dD,E=dE,G=dG,Z=dZ)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.42*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3)
sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)
def frame(t):
    n,s,e=next(x for x in SC if x[1]<=t<x[2]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();S[n](c,t);c.restore();sfc.flush()
    a=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.cvtColor(a,cv2.COLOR_BGRA2BGR);f=cv2.multiply(f,VG,scale=1/255)
    k=min(1,(t-s)/.25 if n in'AEZ' else 1,(e-t)/.2 if n in'ADZ' else 1)
    if k<1:f=cv2.convertScaleAbs(f,alpha=max(0,k))
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);b[:,:,:3]=f;b[:,:,3]=255;sfc.mark_dirty();c=C.Context(sfc);caps(c,t);sfc.flush();return b[:,:,:3].copy()
def rend(s):
    n,a,b=s;tmp=f'tmp_{n}.mp4';p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 17 -preset veryfast -threads 1 -pix_fmt yuv420p {tmp}'.split(),stdin=subprocess.PIPE)
    for i in range(round(a*F),round(b*F)):p.stdin.write(frame(i/F+1e-4).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,f's_{n}.mp4')
if __name__=='__main__':
    if sys.argv[1]=='t':
        import time;o=[];q=time.time()
        for t in map(float,sys.argv[3:]):o.append(cv2.resize(frame(t),(432,768),interpolation=cv2.INTER_AREA))
        print((time.time()-q)/len(o));r=len(o)//2;cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[:r]),np.hstack(o[r:2*r])]))
    else:
        w=sys.argv[2:] or [x[0] for x in SC]
        with Pool(2) as p:p.map(rend,[x for x in SC if x[0] in w],1)
        open('l.txt','w').write(''.join(f"file 's_{x[0]}.mp4'\n" for x in SC))
