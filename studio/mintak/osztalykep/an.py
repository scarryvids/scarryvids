from lib import *
T,E_=VO,EN
def ST(sk,sd,hr,hl,style,top,td,leg='2c3566',shoe='7a3b2a',**k):return dict(sk=hx(sk),sd=hx(sd),hr=hx(hr),hl=hx(hl),style=style,top=hx(top),td=hx(td),leg=hx(leg),shoe=hx(shoe),**k)
DO=ST('f6c9a4','e2a27f','7a3f22','a3602f','braid','f0b429','cc8f1c','f3efe6','b5382f',skirt=hx('3f5fae'),tie=hx('e0483d'))
BE=ST('b9c4c6','8d9aa3','1b1a24','34323f','part','3a4050','272b38','20232e','15161d',collar=1)
BH=ST('f0d2bb','d2a890','1b1a24','34323f','part','4b5a78','37435c','20232e','15161d',collar=1)
MO=ST('f6c9a4','e2a27f','8a3b22','b0532f','mom','8a5bb5','7b4fa3')
rn=random.Random(12)
SKS=[('f6c9a4','e2a27f'),('f9d7b8','e6b190'),('d99e73','b97c52'),('a86f49','87542f'),('f3c19a','dd9b72')];HRS=[('3b2416','5a3a25'),('d9a441','f0c465'),('1f1b22','3a3440'),('a5512a','c9733f'),('6b4326','8e5f3a')]
TOP=[('d9483b','b5382f'),('3f8f5b','2f6f45'),('3f6fb8','2f5590'),('e07fa8','bd5f88'),('8a5bb5','6e4494'),('e8e2d2','c8bfa8'),('ef8a3a','c96c23'),('2f9aa0','20747a')]
CM=[]
for i in range(24):
    a=rn.choice(SKS);b=rn.choice(HRS);CM.append(ST(*a,*b,rn.choice(['spiky','bob','curly','part','pony','braid','spiky','long']),*TOP[(i*5+i//8)%8]))
    if CM[-1]['style']=='braid':CM[-1]['tie']=hx('3f8f5b')
def hairback(c,s,ang):
    k=s['style'];hr,hl=s['hr'],s['hl']
    if k in('bob','long'):rr(c,-114,-60,228,150 if k=='bob' else 230,60);fs(c,hr)
    if k=='pony':
        c.move_to(70,-80);c.curve_to(190,-110,190,30,130,90);c.curve_to(120,30,110,0,80,-20);c.close_path();fs(c,hr)
    if k=='mom':el(c,0,-108,46,42);fs(c,hr);c.move_to(-104,10);c.curve_to(-125,-140,125,-140,104,10);c.curve_to(110,60,-110,60,-104,10);fs(c,hr)
def braids(c,s,ang,sw=0):
    for q in(-1,1):
        x=q*106*max(.45,abs(cos(ang)))
        for j in range(4):el(c,x+q*(6+j*4)+sw*j,40+j*32,23-j*2,21,q*.3);fs(c,s['hr'],6)
        el(c,x+q*22+sw*4,164,13,18);fs(c,s['hr'],5);rr(c,x+q*20-16+sw*3.6,140,32,15,6);fs(c,s['tie'],5)
def hd(c,x,y,R,s,ang=0,look=(0,0),lid=0,wide=0,brow=0,mouth=0,smile=0,evil=0,grin=0,tilt=0,sw=0,dark=0):
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(R/100,R/100);sk,sd,hr,hl=s['sk'],s['sd'],s['hr'],s['hl'];k=s['style'];fx=sin(ang)*92;vis=cos(ang)
    hairback(c,s,ang)
    if k=='braid' and vis>0:braids(c,s,ang,sw)
    for q in(-1,1):el(c,q*98*abs(cos(ang)),8,20,25);fs(c,sk if vis>-.2 else sd)
    el(c,0,0,100,96);fs(c,sk);c.save();el(c,0,0,96.5,92.5);c.clip();el(c,-26,-22,112,108);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(-150,-150,300,300);col(c,sd,.55);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    if vis>-.25:
        c.save();c.translate(fx,0);c.scale(max(.12,cl(vis+.2)),1);er=1+.22*wide
        for q in(-1,1):
            x0=q*39;yb=2
            if evil:
                el(c,x0,yb,25*er,31*er);col(c,(.015,.01,.02));c.fill();el(c,x0+look[0]*12,yb+look[1]*12,4.4,4.4);col(c,(1,.95,.9));c.fill()
                c.move_to(x0-20,yb+34);c.curve_to(x0-6,yb+45,x0+8,yb+45,x0+20,yb+32);col(c,sd);c.set_line_width(5);c.stroke()
            else:
                el(c,x0,yb,24*er,30*er);fs(c,(1,1,1),5);p=11.5-3.5*wide;el(c,x0+look[0]*11,yb+look[1]*13,p,p*1.12);col(c,(.1,.07,.1));c.fill();el(c,x0+look[0]*11-3,yb+look[1]*13-4,3.6,3.6);col(c,(1,1,1));c.fill()
                if lid>0:
                    c.save();el(c,x0,yb,26*er,32*er);c.clip();c.rectangle(x0-40,yb-34*er,80,68*er*lid);col(c,sk);c.fill();c.restore();c.move_to(x0-23,yb-32*er+64*er*lid);c.line_to(x0+23,yb-32*er+64*er*lid);col(c,INK);c.set_line_width(5);c.stroke()
                c.move_to(x0-22,-40-10*wide+q*brow*-9);c.line_to(x0+22,-40-10*wide+q*brow*9);col(c,hr);c.set_line_width(8);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        if not evil:
            c.move_to(-5,30);c.curve_to(2,38,8,34,8,28);col(c,INK,.75);c.set_line_width(5);c.stroke()
            for q in(-1,1):el(c,q*58,38,14,8);col(c,(.95,.45,.4),.28 if s is not BE else 0);c.fill()
        if grin>.02:
            w=34+34*grin;yb=52-6*grin;dp=8+26*grin+16*mouth
            def mp():c.move_to(-w,yb-10*grin);c.curve_to(-w*.5,yb+dp*1.25,w*.5,yb+dp*1.25,w,yb-10*grin);c.curve_to(w*.5,yb+dp*.32-mouth*9,-w*.5,yb+dp*.32-mouth*9,-w,yb-10*grin);c.close_path()
            mp();col(c,(.06,.0,.02));c.fill_preserve();c.save();c.clip()
            for i in range(-6,7):
                xx=i*w/6.2;h=w/12.4
                if evil:
                    poly(c,[(xx-h,yb-30),(xx+h,yb-30),(xx,yb+dp*.62-abs(i)*1.2)]);col(c,(.93,.9,.8));c.fill();poly(c,[(xx,yb+dp*1.5),(xx+2*h,yb+dp*1.5),(xx+h,yb+dp*.72-abs(i)*2.6)]);c.fill()
                else:c.rectangle(xx-h+1,yb-30,2*h-2,40+dp*.5);col(c,(.97,.96,.92));c.fill()
            c.restore();mp();col(c,INK);c.set_line_width(5);c.stroke()
        elif mouth>.06:
            el(c,0,58,15+9*mouth,5+19*mouth);fs(c,(.35,.06,.1),5);c.save();el(c,0,58,15+9*mouth,5+19*mouth);c.clip();el(c,0,58+19*mouth,15,9);col(c,(.9,.4,.42));c.fill();c.restore()
        else:c.move_to(-17,57-smile*4);c.curve_to(-7,57+smile*10,7,57+smile*10,17,57-smile*4);col(c,INK);c.set_line_width(6);c.stroke()
        c.restore()
    c.restore();o=fx*.35
    if vis>-.25:
        c.move_to(-104,14);c.curve_to(-124,-66,-84,-126,0,-122)
        if k=='spiky':c.line_to(8,-146);c.line_to(26,-118);c.line_to(58,-126);c.line_to(62,-104);c.curve_to(110,-80,112,-30,103,6);[c.line_to(*p) for p in((88,-30),(64+o,-46),(50+o,-26),(26+o,-54),(4+o,-24),(-22+o,-54),(-48+o,-26),(-66+o,-48),(-90,-26))]
        else:
            c.curve_to(84,-126,124,-66,104,14)
            if k in('braid','long'):c.curve_to(92,-34,50+o,-58,o,-84);c.curve_to(-50+o,-58,-92,-34,-104,14)
            elif k=='bob':c.line_to(92,-34);c.curve_to(40+o,-46,-40+o,-46,-92,-34)
            elif k=='mom':c.curve_to(96,-40,60,-62,20,-66);c.curve_to(-20,-40,-70,-40,-104,14)
            else:c.curve_to(98,-30,70,-54,-48+o,-78);c.curve_to(-60,-50,-90,-40,-104,14)
        c.close_path();fs(c,hr)
        if k=='curly':
            for i in range(9):a=pi+pi*i/8;el(c,cos(a)*96,sin(a)*92-14,30,28);fs(c,hr,6)
            el(c,0,-70,80,34);col(c,hr);c.fill()
        c.move_to(-66,-86);c.curve_to(-46,-106,-20,-110,4,-108);col(c,hl);c.set_line_width(9);c.stroke()
    if vis<=0:
        c.move_to(-105,14);c.curve_to(-126,-66,-84,-126,0,-124);c.curve_to(84,-126,126,-66,105,14);c.curve_to(100,108,-100,108,-105,14);fs(c,hr)
        if k=='braid':c.move_to(0,-122);c.line_to(0,70);col(c,INK,.6);c.set_line_width(5);c.stroke();braids(c,s,ang,sw)
        else:c.move_to(8,-90);c.curve_to(30,-60,20,-30,4,-20);col(c,hl);c.set_line_width(7);c.stroke()
    c.restore()
def body(c,s,bk=0):
    P=lambda:(c.move_to(-60,-292),c.curve_to(-90,-240,-96,-170,-90,-112),c.curve_to(-40,-98,40,-98,90,-112),c.curve_to(96,-170,90,-240,60,-292),c.close_path())
    if s.get('skirt'):poly(c,[(-78,-170),(78,-170),(112,-78),(-112,-78)]);fs(c,s['skirt']);[(c.move_to(x*.7,-160),c.line_to(x,-82),col(c,INK,.4),c.set_line_width(5),c.stroke()) for x in(-56,0,56)]
    P();fs(c,s['top']);c.save();P();c.clip();c.rectangle(42,-300,80,220);col(c,s['td'],.8);c.fill();c.restore()
    if s.get('collar') and not bk:
        c.move_to(0,-250);c.line_to(0,-104);col(c,INK);c.set_line_width(5);c.stroke()
        for q in(-1,1):poly(c,[(0,-300),(q*62,-296),(q*46,-244),(q*4,-262)]);fs(c,(.93,.92,.88),6)
        for q in(-1,1):poly(c,[(0,-256),(q*26,-270),(q*26,-240)]);fs(c,hx('7a1f2a'),5)
    elif not bk:c.move_to(-34,-296);c.curve_to(-20,-268,20,-268,34,-296);col(c,s['td']);c.set_line_width(12);c.stroke()
def person(c,x,y,s,st,t=0,walk=0,hands=None,bk=0,bob=0,h={},lean=0,legs=1,over=None):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(lean);ph=t*2*pi;by=-abs(sin(ph))*14*walk+bob
    if legs:
        el(c,0,2,110,16);col(c,(0,0,0),.33);c.fill()
        for q in(-1,1):
            l=max(0,sin(ph+(q>0)*pi))*walk;fx,fy=q*34,-14-46*l;limb(c,[(q*30,-120+by),(q*34,-66-30*l),(fx,fy-14)],32,st['leg']);el(c,fx+q*4,fy,31,17);fs(c,st['shoe'])
    c.translate(0,by)
    if hands is None:a=sin(ph)*walk;hands=[(-98,-152-34*a),(98,-152+34*a)]
    def A(q,hh):limb(c,[(q*62,-264),(q*104 if abs(hh[0])>60 else q*122,(-262+hh[1])/2+26),hh],34,st['td'] if q>0 else st['top']);el(c,hh[0],hh[1],21,21);fs(c,st['sk'])
    up=[hh[1]<-240 for hh in hands]
    for i,q in enumerate((-1,1)):
        if not up[i] and abs(hands[i][0])>60:A(q,hands[i])
    body(c,st,bk);hd(c,0,-388,100,st,**{**dict(ang=pi if bk else 0),**h})
    if over:over(c)
    for i,q in enumerate((-1,1)):
        if up[i] or abs(hands[i][0])<=60:A(q,hands[i])
    c.restore()
def mom(c,x,y,s,hands=((-52,-350),(110,-300)),t=0,**h):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,0,140,18);col(c,(0,0,0),.3);c.fill();v=MO['td']
    for q in(-1,1):limb(c,[(q*34,-180),(q*34,-90),(q*36,-24)],34,MO['sk']);el(c,q*42,-10,38,17);fs(c,hx('e98fb0'))
    c.move_to(-74,-520);c.curve_to(-112,-400,-120,-250,-128,-130);c.curve_to(-50,-110,50,-110,128,-130);c.curve_to(120,-250,112,-400,74,-520);c.close_path();fs(c,MO['top'])
    poly(c,[(-34,-524),(0,-440),(34,-524)]);fs(c,MO['sk'],6);c.move_to(0,-440);c.line_to(0,-120);col(c,INK);c.set_line_width(5);c.stroke();rr(c,-106,-346,212,30,12);fs(c,hx('6a3f90'),6)
    hd(c,0,-616,104,MO,**h)
    for q,hh in zip((-1,1),hands):limb(c,[(q*76,-482),(q*150,(-480+hh[1])/2+20),hh],42,v);el(c,*hh,22,22);fs(c,MO['sk'])
    c.restore()
def blink(t):return 1 if (t*.37)%1<.045 else 0
# ---- class photo: local coords 1000x700
POS=[(68+i*108,205) for i in range(8)]+[(122+i*108,345) for i in range(8)]+[(122+i*108,490) for i in range(8)];DI=11;EDGE=(932,205)
def bust(c,x,y,R,s,h):
    c.save();c.translate(x,y+388*R/100);c.scale(R/100,R/100);
    for q in(-1,1):limb(c,[(q*62,-264),(q*104,-200),(q*96,-150)],34,s['td'] if q>0 else s['top'])
    body(c,s);c.restore();hd(c,x,y,R,s,**h)
def photo(c,st,t,bl=(0,0),bg=.2,dl=(0,0),scream=0,pound=0,eh=None):
    """st 0 edge,1 behind,2 hand on shoulder,3 gone,4 swapped"""
    rr(c,-34,-34,1068,768,10);fs(c,hx('f4ecd8'),6);c.save();c.rectangle(0,0,1000,700);c.clip()
    vgrad(c,0,0,1000,700,[(0,hx('8fae9b')),(1,hx('5f7d74'))]);rr(c,120,30,760,190,8);fs(c,hx('2f5a48'),6);txt(c,"5. B",500,105,64,(.88,.93,.88),'Comic Relief');c.rectangle(0,520,1000,200);fs(c,hx('8a6246'),6)
    B=lambda x,y,**k:bust(c,x,y,41,BE,{**dict(evil=1,look=bl,grin=bg),**k})
    if st in(0,2.5):B(*EDGE)
    if st==3:el(c,EDGE[0]-486,250,44,60);col(c,(.05,.05,.12),.0);c.fill()
    for i,(x,y) in enumerate(POS):
        if i==8 and st in(1,2):B(446,232)
        if i==8 and st==3:
            c.save();el(c,446,250,40,56);col(c,(.03,.03,.07),.55);c.fill();c.restore()
        if i==8 and st==4:
            X0,Y0=x,y;x,y=EDGE;j=sin(t*31)*2.2*scream;h=dict(wide=1,brow=1,mouth=scream,look=dl,sw=j*2);h.update(eh or {});bust(c,x+j,y,43,DO,h)
            if pound>0:
                for q in(-1,1):
                    b=.5+.5*sin(t*13+q*1.6);r=11+3*b;el(c,x+q*46,y+44-8*b,r,r*1.15);fs(c,DO['sk'],2.6)
                    for f in range(4):el(c,x+q*46+(f-1.5)*6,y+31-8*b-2*b,3.4,7);fs(c,DO['sk'],2.2)
            x,y=X0,Y0
        if i==DI:
            if st==4:bust(c,x,y,43,BH,dict(smile=1,grin=.35))
            else:
                bust(c,x,y,43,DO,dict(smile=1,look=dl))
                if st==2:
                    for j in range(4):limb(c,[(x+18+j*7,375+j*1.5),(x+17+j*9.5,382+j),(x+12+j*11,396+[0,5,4,-2][j])],4.6,BE['sk'],ow=1.9)
        else:
            k=CM[i];bust(c,x,y,41+(i%3),k,dict(smile=1,mouth=.35 if i%5==2 else 0,lid=1 if (t*.3+i*.137)%1<.02 else 0,tilt=.05*sin(i*2.1)))
    c.rectangle(0,0,1000,700);col(c,hx('d9a860'),.13);c.fill();poly(c,[(620,0),(760,0),(420,700),(280,700)]);col(c,(1,1,1),.06);c.fill();c.restore()
def cam(c,z,cx=540,cy=900,dx=0,dy=0,r=0):c.translate(540+dx,900+dy);c.rotate(r);c.scale(z,z);c.translate(-cx,-cy)
def shk(t,a,d=.5,m=22):
    x=t-a;return (0,0) if not 0<=x<d else (m*sin(x*83)*(1-x/d)**2,m*cos(x*71)*(1-x/d)**2)
def pv(c,st,t,px,py,z,r=0,sy=820,dx=0,dy=0,**k):
    c.translate(540+dx,sy+dy);c.rotate(r);c.scale(z,z);c.translate(-px,-py);photo(c,st,t,**k)
def dim(c,k,a):c.save();c.identity_matrix();c.rectangle(0,0,W,H);col(c,k,a);c.fill();c.restore()
def spot(c,x,y,r0,r1,k,a):
    c.save();c.identity_matrix();g=C.RadialGradient(x,y,r0,x,y,r1);g.add_color_stop_rgba(0,*k,0);g.add_color_stop_rgba(1,*k,a);c.set_source(g);c.rectangle(0,0,W,H);c.fill();c.restore()
# ---- places
def bedroom(c,t,lamp=1,night=1):
    vgrad(c,-100,-100,1280,2100,[(0,hx('2c2f5e')),(1,hx('454079'))])
    for i in range(9):c.rectangle(-60+i*140,-100,46,1500);col(c,(1,1,1),.028);c.fill()
    rr(c,90,250,330,430,12);fs(c,hx('11163a'),9)
    for i in range(14):q=random.Random(i);el(c,q.uniform(110,400),q.uniform(270,660),3,3);col(c,(1,1,.9),.4+.4*sin(t*2+i));c.fill()
    el(c,320,360,40,40);col(c,hx('fbf0c4'));c.fill();glow(c,320,360,170,(.95,.9,.7),.4);c.move_to(255,250);c.line_to(255,680);c.move_to(90,465);c.line_to(420,465);col(c,hx('8c84b5'));c.set_line_width(12);c.stroke()
    for q,x in((-1,60),(1,400)):c.move_to(x,225);c.curve_to(x+50,400,x-10,560,x+36,760);c.line_to(x+36-70*(q<0)+0,760) if 0 else c.line_to(x+36+(-70 if q<0 else 50),760);c.line_to(x+(-36 if q<0 else 86),225);c.close_path();fs(c,hx('8a4a78'),8)
    rr(c,660,420,340,26,6);fs(c,hx('6b4a4a'),7)
    for i,(w,h,k) in enumerate(((34,120,'d9483b'),(42,140,'3f8f5b'),(30,108,'f0b429'),(40,130,'3f6fb8'))):c.rectangle(690+sum((34,42,30,40)[:i])+i*3,420-h,w,h);fs(c,hx(k),6)
    el(c,920,376,40,42);fs(c,hx('b98050'),6);[ (el(c,920+q*30,340,15,15),fs(c,hx('b98050'),6),el(c,920+q*14,370,5,6),col(c,INK),c.fill()) for q in(-1,1)]
    c.rectangle(560,560,430,560);fs(c,hx('3c2a48'),8);c.rectangle(590,590,370,500);col(c,(.05,.03,.1));c.fill()
    if lamp:glow(c,900,980,900,(1,.75,.35),.35*lamp)
def desk(c,lamp=1):
    if lamp is not None:
        c.move_to(930,1160);c.line_to(930,960);c.line_to(860,880);col(c,INK);c.set_line_width(22);c.stroke_preserve();col(c,hx('d9483b'));c.set_line_width(11);c.stroke();poly(c,[(820,850),(880,815),(925,905),(785,960)]);fs(c,hx('d9483b'),8)
        if lamp:poly(c,[(790,958),(922,906),(1010,1180),(560,1180)]);col(c,(1,.85,.45),.2*lamp);c.fill();glow(c,850,945,200,(1,.9,.6),.6*lamp)
    c.rectangle(-100,1165,1280,60);fs(c,hx('a9623c'),9);c.rectangle(-100,1225,1280,900);fs(c,hx('8a4c2e'),9)
    rr(c,300,1290,480,260,14);fs(c,hx('9a5733'),8);el(c,540,1420,22,22);fs(c,hx('f0c24f'),7)
def kitchen(c,t,day=1):
    vgrad(c,-100,-100,1280,2100,[(0,hx('f3d9a4' if day else 'c99a6a')),(1,hx('e9b873' if day else 'a87450'))])
    for i in range(12):
        for j in range(9):el(c,-20+i*100+(j%2)*50,60+j*130,7,7);col(c,(1,1,1),.2);c.fill()
    rr(c,90,300,360,400,10);fs(c,hx('9fd8ef' if day else '1c2350'),9)
    if day:el(c,370,390,40,40);col(c,hx('fff2b0'));c.fill();glow(c,370,390,420,(1,.95,.6),.6)
    c.move_to(270,300);c.line_to(270,700);c.move_to(90,500);c.line_to(450,500);col(c,(1,1,1));c.set_line_width(14);c.stroke()
    c.move_to(70,280);c.curve_to(200,420,340,420,470,280);c.close_path();fs(c,hx('d9483b'),8)
    c.rectangle(-60,960,1200,300);fs(c,hx('6fa39a'),9);c.rectangle(-60,930,1200,36);fs(c,hx('f1e6d0'),8)
    for i in range(4):rr(c,-30+i*280,1000,250,230,10);fs(c,hx('7fb5ab'),6);el(c,190+i*280,1110,10,10);fs(c,hx('f0c24f'),5)
    c.rectangle(-100,1260,1280,800);fs(c,hx('b9805a'),9)
    for i in range(1,5):c.move_to(-100,1260+i*110+i*i*8);c.line_to(1180,1260+i*110+i*i*8);col(c,INK,.25);c.set_line_width(5);c.stroke()
def ktable(c,y=1200):
    c.rectangle(-60,y,1200,54);fs(c,hx('c9774a'),9);poly(c,[(-60,y+54),(1140,y+54),(1140,y+210),(1080,y+160),(960,y+210),(840,y+160),(720,y+210),(600,y+160),(480,y+210),(360,y+160),(240,y+210),(120,y+160),(0,y+210),(-60,y+160)]);fs(c,hx('f4ecd8'),8);c.rectangle(-60,y-4,1200,60);fs(c,hx('fbf5e6'),8)
    for i in range(12):c.rectangle(-40+i*100,y,50,52);col(c,hx('d9483b'),.35);c.fill()
def plate(c,x,y,s=1,egg=1):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,0,120,30);fs(c,(.97,.97,1),7);el(c,0,-3,82,18);col(c,(.86,.88,.94));c.fill()
    if egg:el(c,-10,-9,52,15);fs(c,(1,1,1),5);el(c,-6,-14,19,11);fs(c,hx('ffc02e'),5)
    c.restore()
def frame_(c,x,y,s,st,t,**k):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-590,-440,1180,880,16);fs(c,hx('7a4a2a'),14);rr(c,-556,-406,1112,812,8);fs(c,hx('a56a3c'),8);c.translate(-500,-350);photo(c,st,t,**k);c.restore()
def thumbs(c,y,s=1):
    for q in(-1,1):
        limb(c,[(540+q*620,y+620),(540+q*590,y+330),(540+q*500,y+90)],150,DO['top'] if q<0 else DO['td'],ow=9);el(c,540+q*478,y+30,74,82);fs(c,DO['sk'],9);el(c,540+q*425,y-26,30,58,q*-.9);fs(c,DO['sk'],8)
# ---- scenes (t global, u local)
def sA(c,t,u):
    cam(c,1+.03*u);kitchen(c,t,0);dim(c,(.1,.05,.25),.18)
    x=lerp(1250,540,ss(u,0,1.3));w=1 if u<1.3 else 0;r=ss(u,1.3,1.75)
    def ov(c):
        if r>0:
            c.save();c.translate(0,lerp(-130,-190,r));c.scale(.27,.27);c.translate(-500,-350);rr(c,-34,-34,1068,768,10);fs(c,hx('f4ecd8'),20);txt(c,"5. B",500,420,200,hx('b9a88a'),'Comic Relief');c.restore()
    person(c,x,1560,1.45,DO,u*1.8,w,None if w else [(-125,-190),(125,-190)],h=dict(ang=-.5*w,look=(-.6*w,.75*r),smile=1,lid=blink(t+1),sw=6*sin(u*11)*w),over=ov)
def sB(c,t,u):
    c.save();bedbg(c,t);k=cl((u-.35)/(E_['n2']-S0['B']+.15));n=int(k*24.99)+1 if u>.35 else 0;fin=u>E_['n2']-S0['B']+.35
    z=.90+.012*u;c.save();pv(c,0,t,500,350,z,.012*sin(t*1.3),sy=930)
    P=POS+[EDGE];od=[i for i in range(8)]+list(range(8,24))+[24]
    for i in range(n if not fin else 25):
        if i==24 and not fin:continue
        x,y=P[od[i]];a=1 if i!=n-1 else back(k*24.99%1,0,.5)
        if i<24:el(c,x+32,y-34,12*a,12*a);fs(c,hx('5fd07a'),3);c.move_to(x+27,y-34);c.line_to(x+31,y-29);c.line_to(x+38,y-40);col(c,(1,1,1));c.set_line_width(3.4);c.stroke()
    if fin:q=u-(E_['n2']-S0['B']+.35);el(c,EDGE[0],EDGE[1]+8,62+5*sin(t*9),70+5*sin(t*9));col(c,(1,.1,.1));c.set_line_width(8*back(q,0,.3));c.stroke()
    c.restore();thumbs(c,1290);m=min(n,24) if not fin else 25;kk=(1,.2,.2) if fin else (1,1,1);p=back(k*24.99%1,0,.6) if not fin else 1.35*back(u-(E_['n2']-S0['B']+.35),0,.3)
    if m:c.save();c.translate(540,430);c.scale(.8+.2*p,.8+.2*p);txt(c,str(m),0,60,190,kk,'Poppins',ow=30);c.restore()
    c.restore()
def bedbg(c,t):vgrad(c,0,0,W,H,[(0,hx('3a2a3c')),(1,hx('1c1526'))]);glow(c,540,900,1000,(1,.75,.45),.22)
def sC(c,t,u):
    bedbg(c,t);a=T['n4']-S0['C'];q=ss(u,a-.2,a+.3);p=ss(u,a+1.35,a+2.1);look=(-1*ss(u,a+1.1,a+1.5),.9*ss(u,a+1.1,a+1.5));px=lerp(932,lerp(700,500,p),q*.0+p);py=lerp(222,lerp(250,350,1),p*.6);z=lerp(lerp(1.1,4.3,ss(u,0,1.6)),1.6,p)
    if u<a-.1:px,py=lerp(500,905,ss(u,0,1.6)),lerp(350,225,ss(u,0,1.6))
    else:px,py=lerp(905,694,p),lerp(225,290,p)
    pv(c,0,t,px,py,z,0,sy=800,bl=look,bg=.1+.35*ss(u,a+1.4,a+2.4),dl=(0,0));spot(c,540,800,420,1150,(.03,.0,.08),.55)
def sD(c,t,u):
    cam(c,1+.02*u,540,900);kitchen(c,t,0);dim(c,(.1,.05,.25),.15);k=talk('k1',t);a=talk('a1',t);r=t>T['a1']-.2;s=ss(t,T['a1'],T['a1']+.3)
    mom(c,745,1690,1.28,((-60,-350),(lerp(110,175,s),lerp(-300,-430,s))),look=(-.75,.75-.4*s),smile=.6,mouth=a,tilt=-.05-.06*s,brow=.5*s,lid=blink(t+.4))
    person(c,300,1690,1.22,DO,0,0,[(-98,-152),(150,-330)],h=dict(ang=.45,look=(.7,-.75),mouth=k,brow=.4,lid=blink(t),smile=-.6*s,sw=2*sin(t*3)));c.save();c.translate(300+1.22*165,1690-1.22*380);c.rotate(.1);c.scale(.23,.23);c.translate(-500,-350);photo(c,0,t);c.restore();el(c,300+1.22*150,1690-1.22*330,25,25);fs(c,DO['sk'])
def seat(c,t,u,h,hands=None,over=None,lamp=1,y=1590,s=1.75,behind=None):
    bedroom(c,t,lamp)
    if not lamp:dim(c,(.02,.02,.12),.5)
    if behind:behind(c)
    person(c,540,y,s,DO,0,0,hands,h=h,legs=0,over=over);desk(c,None if behind else lamp)
def held(st=None,rot=0,yy=-150):
    def f(c):
        c.save();c.translate(0,yy);c.rotate(rot);c.scale(.25,.25);c.translate(-500,-350);rr(c,-34,-34,1068,768,10);fs(c,hx('f4ecd8'),20);txt(c,"5. B",500,420,200,hx('b9a88a'),'Comic Relief');c.restore()
    return f
def sE(c,t,u):
    cam(c,1.02+.05*u,540,900);r=ss(u,.1,.7);seat(c,t,u,dict(look=(0,.8),lid=blink(t+.5),brow=.4,smile=-.3),[(-118,lerp(-120,-239,r)),(118,lerp(-120,-239,r))],held(yy=lerp(-90,-262,r)))
    dim(c,(.05,.03,.2),.15)
def sF(c,t,u):
    bedbg(c,t);dim(c,(.02,.02,.1),.35);a=T['n6']+1.55-S0['F'];p=ss(u,a,a+.55);q=ss(u,a+.9,S1['F']-S0['F'])
    px=lerp(925,446,p);py=lerp(220,275,p);z=lerp(3.6,3.7,p)+1.1*q;j=shk(t,T['n6']+2.1,.5,14);pv(c,1,t,px,py,z,.02*sin(t),sy=820,dx=j[0],dy=j[1],bl=(-.0,0),bg=.35,dl=(0,0));spot(c,540,820,330,1050,(.03,0,.09),.75)
def drawer(c,t,o,key,dark,st,kr=0):
    vgrad(c,0,0,W,H,[(0,hx('3a2f55')),(1,hx('241c38'))]);c.rectangle(60,560,960,1500);fs(c,hx('8a4c2e'),11);c.rectangle(20,500,1040,80);fs(c,hx('a9623c'),11)
    # clock
    el(c,540,300,150,150);fs(c,hx('f0b429'),10);el(c,540,300,122,122);fs(c,(.97,.95,.88),7)
    for i in range(12):a=i*pi/6;el(c,540+100*sin(a),300-100*cos(a),6,6);col(c,INK);c.fill()
    m=0 if dark else 5.1;hh=0 if dark else (8.7)*pi/6
    for a,l,w in((hh,58,13),(m,88,9)):c.move_to(540,300);c.line_to(540+l*sin(a),300-l*cos(a));col(c,INK);c.set_line_width(w);c.stroke()
    for q in(-1,1):el(c,540+q*95,165,46,34,q*.5);fs(c,hx('d9483b'),8);c.move_to(540+q*100,430);c.line_to(540+q*130,500);col(c,INK);c.set_line_width(18);c.stroke()
    y0=700;d=300*o;s=1+.09*o
    c.rectangle(140,y0-20,800,330);fs(c,(.05,.025,.05),9)
    if o>.01:
        poly(c,[(165,y0),(915,y0),(540+400*s,y0+d+20),(540-400*s,y0+d+20)]);fs(c,hx('5a3020'),8)
        c.save();poly(c,[(165,y0),(915,y0),(540+400*s,y0+d),(540-400*s,y0+d)]);c.clip()
        if dark:glow(c,540,y0+d*.55,480,(.35,.8,.9),.55*o)
        c.translate(540,y0+d-150+20);c.scale(.62,.36);c.rotate(.04);c.translate(-500,-350);photo(c,st,t,bg=.4);c.restore()
    c.save();c.translate(540,y0+d+155);c.scale(s,s);rr(c,-400,-155,800,310,16);fs(c,hx('b06a40'),11);rr(c,-350,-108,700,216,12);fs(c,hx('9a5733'),7);el(c,0,30,42,30);fs(c,hx('f0c24f'),8)
    el(c,0,-62,15,15);col(c,INK);c.fill();c.rectangle(-6,-60,12,34);c.fill()
    if key:c.save();c.translate(0,-62);c.rotate(kr);c.rectangle(-6,-4,12,58);fs(c,hx('d8dce8'),6);el(c,0,72,27,24);fs(c,hx('d8dce8'),7);el(c,0,72,11,9);col(c,hx('9a5733'));c.fill();c.restore()
    c.restore()
def sG(c,t,u):
    a=1.;o=1-ss(u,.6,1.25);kr=pi/2*ss(u,1.75,2.15);cam(c,1.0+.12*ss(u,1.2,3),540,900);drawer(c,t,o,u>1.45,0,1,kr)
    if u<1.3 or 1.35<u<2.4:
        y=700+300*o+150 if u<1.3 else 700+95+78;x=690 if u<1.3 else 560+22*sin(kr);limb(c,[(1150,1900),(1000,y+420),(x+20,y+45)],120,DO['td'],ow=9);el(c,x,y,58,52);fs(c,DO['sk'],8)
def sH(c,t,u):
    k=T['n8']+.95-S0['H'];q=T['n8']+2.3-S0['H'];kr=pi/2*(1-ss(u,k,k+.12));o=ss(u,q,q+1.7);j=shk(t,S0['H']+k,.3,9);z=1.12+.25*ss(u,0,k)-.25*ss(u,q,q+1.4);cam(c,z,540,lerp(860,900,ss(u,q,q+1)),*j);drawer(c,t,o,1,1,2,kr);dim(c,(.01,.02,.13),.56)
    c.save();c.identity_matrix();glow(c,540,900+140*o,620,(.35,.8,.95),.38*o);c.restore()
def sI(c,t,u):
    bedbg(c,t);dim(c,(.0,.02,.1),.45);p=ss(u,.1,2.);pv(c,2,t,lerp(446,466,p),lerp(290,352,p),lerp(3.,6.3,p),-.03+.03*p,sy=820,bg=.75,bl=(0,.5),dl=(.9*ss(u,1.9,2.3),.0));spot(c,540,820,300,1000,(.0,0,.07),.8)
def ghosthand(c,x,y,s,r):
    c.save();c.translate(x,y);c.scale(s,s);c.translate(0,-70*(1-r))
    limb(c,[(20,-70),(10,-50),(6,-24)],74,BE['sd'],ow=6)
    for j in range(4):
        l=[.86,1.04,1.0,.78][j]*r;x0=-34+j*25;x1=-62+j*40;limb(c,[(x0,-34),(lerp(x0,x1,.5)-2,-34+66*l),(x1,-20+128*l)],15,BE['sk'],ow=5.5);el(c,lerp(x0,x1,.42),-34+58*l,9.5,8);col(c,BE['sd']);c.fill();el(c,x1,-14+128*l,6,10);col(c,(.22,.2,.26));c.fill()
    c.restore()
def sJ(c,t,u):
    a=T['n10']+.9-S0['J'];r=ss(u,a,a+.7);g=ss(u,a+.5,a+.8);cam(c,1.05+.28*ss(u,a,a+1.6),540,870,3*g*sin(t*45),0)
    def ov(c):
        if r>0:ghosthand(c,78,-296,.62,r)
    seat(c,t,u,dict(look=(lerp(0,.95,g),lerp(.6,.55,g)),wide=g,brow=g,mouth=.3*g,sw=1.5*sin(t*40)*g,smile=-.6),[(-98,-152),(98,-152)],None,0)
    # hand reaches in from the dark behind
    c.save();c.translate(540,1590);c.scale(1.75,1.75);ov(c);c.restore();desk(c,None);dim(c,(.02,.02,.14),.30);spot(c,540,850,330,1000,(.0,0,.06),.85)
NM=["Ádám","Anna","Bálint","Blanka","Csenge","Dani","Dóri","Eszter","Flóra","Gergő","Hanna","Kristóf","Lili","Luca","Máté","Milán","Nóri","Olivér","Panni","Petra","Réka","Soma","Vince","Zoé"]
def sK(c,t,u):
    bedbg(c,t);dim(c,(.0,.02,.1),.3);f=ss(u,.2,1.);a=T['n11']-S0['K'];b=T['b1']-S0['K'];p=ss(u,a+3.2,a+5.2);c.save();c.translate(540,900);c.scale(max(.02,abs(cos(pi*(1-f)))) if f<1 else 1,1)
    if f<.5:c.scale(.9,.9);c.translate(-500,-350);photo(c,2,t);c.restore();return
    z=lerp(1.,1.16,p);c.scale(z,z);c.translate(0,-lerp(0,690,p));rr(c,-500,-640,1000,1760,16);fs(c,hx('efe3c6'),9)
    for x,y,r in((-300,-300,160),(280,420,210),(-200,820,150)):glow(c,x,y,r,(.6,.4,.2),.18)
    txt(c,"5. B osztály",0,-520,84,hx('2b3a78'),'Comic Relief')
    for i,n in enumerate(NM):x=(-400,60)[i//12];txt(c,f"{i+1}. {n}",x,-420+(i%12)*76,50,hx('2b3a78'),'Comic Relief',an=0)
    g=ss(u,a+4.6,a+5.8);txt(c,"25. Bence",0,560,64,(.45,.42,.45),'Comic Relief') if 0 else None
    c.push_group();txt(c,"25. Bence",0,545,66,(.35,.33,.4),'Comic Relief');c.pop_group_to_source();c.paint_with_alpha(.12+.6*g)
    M=["Engem is elfelejtettek.","Aki észrevesz,","helyet cserél velem."];N=sum(map(len,M));k=int(cl((t-T['b1'])/(D['b1'][0]*.97))*N)
    for i,l in enumerate(M):txt(c,l[:max(0,k)],-310,690+i*84,54,hx('b3202a'),'Comic Relief',an=0);k-=len(l)
    c.restore();spot(c,540,850,430,1150,(.0,0,.07),.65)
def sL(c,t,u):
    a=.45;g=ss(u,a,a+.6);b=ss(u,2.7,3.3);an=pi*.92*(g-b);cam(c,1.1+.03*u,540,880);seat(c,t,u,dict(ang=an,wide=.7,brow=1,look=(0,.0),smile=-.7,sw=5*sin(u*8)*(g*(1-g)*4)),[(-98,-152),(98,-152)],None,0);dim(c,(.02,.02,.14),.24);spot(c,540,850,360,1050,(0,0,.06),.75)
def sM(c,t,u):
    bedbg(c,t);dim(c,(0,.02,.1),.4);a=T['n13']+1.7-S0['M'];p=ss(u,a,a+.8);st=3;pv(c,st,t,446,lerp(330,250,p),lerp(1.9,4.4,p),.02*sin(t),sy=820,dl=(0,0));spot(c,540,820,320,1050,(0,0,.07),.8)
def sN(c,t,u):
    g=ss(u,.35,1.3);e=T['b2']-S0['N'];w=ss(u,e+.2,e+.6);q=max(0,(t-S1['N']+.42)/.42);cam(c,1.12+.14*ss(u,0,3)+2.4*q**2,lerp(650,850,min(1,q)),lerp(860,850,q),4*w*sin(t*47)+20*q*sin(t*83),0)
    def bh(c):
        if g>0:c.push_group();person(c,lerp(1120,868,g),lerp(1590,1545,g),1.7,BE,0,0,h=dict(evil=1,ang=-.42*(1-ss(u,e+1.35,e+1.7)),grin=.35+.65*ss(u,e+.9,e+1.7),mouth=talk('b2',t),tilt=-.2*g,look=(-.5,.1)),legs=0);c.pop_group_to_source();c.paint_with_alpha(g)
    seat(c,t,u,dict(look=(lerp(0,.95,w),.1),wide=.4+.6*w,brow=1,mouth=.12+.3*w,sw=2*sin(t*50)*w,tilt=-.05*w),[(-98,-152),(98,-152)],None,0,behind=bh);dim(c,(.02,.03,.14),.16);spot(c,560,850,420,1100,(0,0,.05),.75)
def sO(c,t,u):
    cam(c,1+.012*u);kitchen(c,t);p1=ss(t,T['n14']+1.0,T['n14']+1.7);p2=ss(t,T['n14']+2.95,T['n14']+3.5);c2=t>T['a2']-.1
    rr(c,680,820,220,420,24);fs(c,hx('8a4c2e'),9)
    h1=(lerp(-60,-200,p1*(1-ss(t,T['n14']+2.,T['n14']+2.5))),-330);h2=(lerp(60,215,p2*(1-ss(t,T['a2'],T['a2']+.4))),-330)
    mom(c,430,1590,1.22,(h1,h2),look=(-.6*p1+1.3*p2 if not c2 else .9,.6 if not c2 else -.1),smile=1,mouth=talk('a2',t),ang=.5*c2,lid=blink(t),tilt=.04*sin(t*2));ktable(c)
    plate(c,lerp(360,190,p1),1185 if p1>.0 else 1185) if p1>0 else None;plate(c,lerp(510,790,p2),1185) if p2>0 else None
    c.save();c.identity_matrix();poly(c,[(90,300),(450,300),(1000,1920),(300,1920)]);col(c,(1,.95,.7),.10);c.fill();c.restore()
def sP(c,t,u):
    cam(c,1.05+.16*ss(u,1.2,3),lerp(540,680,ss(u,1.,3)),900);kitchen(c,t);rr(c,680,820,220,420,24);fs(c,hx('8a4c2e'),9);x=lerp(1330,790,ss(u,0,1.3));w=u<1.3;d=ss(u,1.35,1.7)
    mom(c,260,1590,1.22,((-60,-330),(60,-330)),look=(.9,.2),smile=1,ang=.4,lid=blink(t));person(c,x,1440+30*d,1.35,BH,u*1.8,1 if w else 0,h=dict(ang=-.4*w,look=(-.5*w,0),smile=1,grin=.12+.45*ss(u,1.6,2.4),lid=blink(t+.3)));ktable(c);plate(c,190,1185);plate(c,790,1185)
def sQ(c,t,u):
    vgrad(c,0,0,W,H,[(0,hx('f3d9a4')),(1,hx('d9a05f'))]);a=T['n16']+2.-S0['Q'];p=ss(u,a,a+2.4);sc_=ss(t,T['n17']-.3,T['n17']+.2);q=ss(t,T['n17']+1.,T['n17']+1.5);z=lerp(.86,3.0,p)+2.2*q;px=lerp(500,840,p)+80*q;py=lerp(350,250,p)-30*q
    c.save();c.translate(540,820);c.scale(z,z);c.translate(-px,-py);frame_(c,500,350,1,4,t,scream=.35+.65*sc_*abs(sin(t*6)) if t>T['n16'] else .3,pound=1,dl=(0,.0));c.restore();dim(c,(.1,.05,.2),.12*p);spot(c,540,820,420,1150,(.1,.02,.1),.6*p)
def sR(c,t,u):
    cam(c,1.02+.03*u);kitchen(c,t);c.rectangle(470,240,620,560);col(c,hx('f0cf95'),0);c.fill();frame_(c,760,500,.44,4,t,scream=abs(sin(t*6)),pound=1);mom(c,300,1700,1.32,((-110,-300),(lerp(60,150,ss(u,.3,.7)),lerp(-330,-640,ss(u,.3,.7)))),ang=.55,look=(.8,-.6),mouth=talk('a3',t),brow=.7,lid=blink(t));ktable(c,1290);b=.5+.5*sin(t*4) if t<T['a3'] else 0
    person(c,800,1650,1.45,BH,0,0,[(-98,-152),(60,-300-40*b)],h=dict(look=(0,.8) if t<E_['a3'] else (-.3,-.5),smile=.3),legs=0);c.save();c.rectangle(500,1290,640,700);c.clip();ktable(c,1290);c.restore();plate(c,800,1280)
def sS(c,t,u):
    e=ss(t,E_['b3']+.12,E_['b3']+.2);z=1+.05*u;cam(c,z,540,850,3*e*sin(t*50),0);kitchen(c,t)
    if e:dim(c,(.03,.0,.1),.72)
    r=ss(u,.2,.75);k=ss(u,.75,1.);person(c,540,2010,2.7,BE if e else BH,0,0,[(-98,-152),(lerp(40,98,r),lerp(-296,-152,r))],h=dict(look=(0,lerp(.8,0,k)),evil=1 if e else 0,mouth=talk('b3',t),grin=.18+.1*r+.72*e,tilt=.12*k+.1*e,lid=0),legs=0)
    if r<.98:
        x,y=540+2.7*lerp(40,98,r),2010+2.7*lerp(-296,-152,r);limb(c,[(x+60,y+20),(x,y),(x-70,y-70)],12,hx('d8dce8'),ow=5);el(c,x-86,y-88,34,24,.8);fs(c,hx('d8dce8'),6)
    ktable(c,1560);plate(c,540,1560,1.8)
def sTt(c,t,u):
    a=T['k2']-S0['Tt'];p=ss(u,0,a);z=lerp(4.,8.2,p)+.25*u;k=ss(u,a-.65,a-.25);f=1 if not(a-.75<u<a-.68 or a+.95<u<a+1.) else .15
    pv(c,4,t,932,lerp(225,212,p),z,.03*sin(t*.7),sy=830,scream=0,pound=0,eh=dict(mouth=talk('k2',t),look=(lerp(-1,0,k),lerp(.5,0,k)),wide=1,brow=.8,sw=0));dim(c,(.02,.01,.1),.32 if f==1 else .9);spot(c,540,830,330,1000,(0,0,.05),.85)
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"Dóri hazavitte/az új osztályképet.",'n2':"Huszonnégyen járnak/az osztályba.|A képen/huszonöten voltak.",'n3':"A hátsó sorban, a szélen|egy sápadt fiú állt.",'n4':"Mindenki a kamerába nézett.|Ő Dórira.",'k1':"– Anya, ki ez a fiú?",'a1':"– Milyen fiú, kicsim?",'n5':"Este Dóri újra/elővette a képet.",'n6':"A fiú már nem/a szélen állt,|hanem pont mögötte.",'n7':"Dóri a fiókba/zárta a fotót.",'n8':"Éjfélkor kattant a zár,|és a fiók magától/kinyílt.",'n9':"A képen a fiú keze/már Dóri vállán volt.",'n10':"És Dóri a saját vállán/is érezte.",
'n11':"Megfordította a képet.|A hátulján ott állt/az osztály névsora.|A legalján/egy halvány név:|Bence.",'b1':"– Engem is/elfelejtettek.|Aki észrevesz,/helyet cserél velem.",'n12':"Dóri hátranézett.|A szoba üres volt.",'n13':"Amikor újra a képre/pillantott,|a fiú már nem volt rajta.",'b2':"– Köszönöm,/hogy megláttál.",'n14':"Reggel anya két tányért/tett az asztalra.|Egyet magának,|egyet a fiának.",'a2':"– Bence, kész a reggeli!",'n15':"Bence mosolyogva/leült Dóri helyére.",'n16':"A falon ott lógott/az osztálykép.|A hátsó sorban, a szélen|egy kislány állt.",'n17':"Mindenki mosolygott.|Ő kiabált.",'kx':"– Anya! Anya!",'a3':"– Bence…/ki ez a kislány?",'b3':"– Milyen kislány, anya?",'k2':"– Te is/észrevetted?"}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        if not a-.03<=t<a+d+.4:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else a+d+.4
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'b':(1,.36,.33),'k':(1,.86,.3),'a':(.93,.76,1)}.get(k[0],(1,1,1));z=72;m=max(map(len,p));z=min(72,72*25/max(m,25))
                c.save();c.translate(540,1535);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.22+z*.35,z,kk,'Poppins',ow=20)
                c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.40*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)
FI='AHOT';FO='DGNS'
def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in('A','E','H','O','Tt') else 1,(e-t)/.25 if n in('D','G','S') else 1,(e-t)/.12 if n in('N','Tt') else 1)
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
