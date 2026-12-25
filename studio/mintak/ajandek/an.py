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
                    c.save();el(c,x0,yb,28.5*er,34.5*er);c.clip();c.rectangle(x0-40,yb-34*er,80,68*er*lid);col(c,sk);c.fill();c.restore();c.move_to(x0-23,yb-32*er+64*er*lid);c.line_to(x0+23,yb-32*er+64*er*lid);col(c,INK);c.set_line_width(5);c.stroke()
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
VI=ST('f3c19a','dd9b72','4a2c1c','74482d','curly','f1e6d0','d3c3a4')
NA=ST('f3cdb0','d9a585','cfcad6','f4f0f8','mom','46639a','344c7a')
GP=ST('eec09c','cf9873','bdb9b8','e6e3e0','part','55683f','40502e',collar=1)
IL=ST('f2cbb0','d8a284','a58aa0','cbb2c6','bob','c08a2e','99691d')
GOLD=hx('d9a441')
def fx_(kind):
    def f(c,o=0):
        c.save();c.translate(o,-388)
        if kind=='na':
            for q in(-1,1):el(c,q*39,4,33,35);col(c,(1,1,1),.12);c.fill_preserve();col(c,GOLD);c.set_line_width(6);c.stroke()
            c.move_to(-7,2);c.curve_to(-3,-5,3,-5,7,2);c.stroke()
        if kind=='gp':
            for q in(-1,1):c.move_to(0,40);c.curve_to(q*20,30,q*52,36,q*62,62);c.curve_to(q*40,62,q*14,60,0,50);c.close_path();fs(c,hx('d9d5d2'),5)
        c.restore()
        if kind=='il':
            for i in range(7):a=pi*(.15+.7*i/6);el(c,o*.3+52*cos(a),-296+30*sin(a),8,8);fs(c,(1,.97,.92),4)
        if kind=='na':
            poly(c,[(-66,-292),(0,-216),(66,-292),(86,-240),(0,-160),(-86,-240)]);fs(c,hx('b8455a'),6);el(c,0,-196,12,12);fs(c,GOLD,5)
    return f
def ad(c,x,y,s,kind,hands=None,over=None,**h):
    st={'na':NA,'gp':GP,'il':IL}[kind];o=sin(h.get('ang',0))*92
    def ov(c):
        fx_(kind)(c,o)
        if over:over(c)
    person(c,x,y,s,st,0,0,hands,h=h,legs=0,over=ov)
VC=dict(VI,top=hx('b5382f'),td=hx('8f2a24'))
def cap_(c):
    c.move_to(-112,-420);c.curve_to(-120,-540,120,-540,112,-420);c.close_path();fs(c,hx('2f8f8a'),7);rr(c,-122,-440,244,42,18);fs(c,hx('f1e6d0'),7);el(c,0,-520,28,26);fs(c,hx('f1e6d0'),7);rr(c,-74,-306,148,40,18);fs(c,hx('2f8f8a'),7)
def breath(c,x,y,t,d=1,a=.5):
    for i in range(3):
        q=(t*.55+i/3)%1
        if (t*.55+i/3)%3<2:glow(c,x+d*(20+95*q),y-45*q,34+60*q,(.92,.96,1),a*sin(pi*q))
def candle(c,x,y,s=1,on=1,lean=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,0,52,13);fs(c,GOLD if on else hx('6b6a60'),6);rr(c,-17,-150,34,150,8);fs(c,hx('f6ead0') if on else hx('8b929c'),6)
    c.move_to(-17,-138);c.curve_to(-22,-100,-8,-100,-8,-126);col(c,(1,1,1),.5);c.fill();c.move_to(0,-150);c.line_to(0,-164);col(c,INK);c.set_line_width(5);c.stroke()
    if on:
        f=1+.07*sin(t*17+x)+.05*sin(t*29);glow(c,lean*40,-200,330,(1,.72,.3),.42*on);c.translate(0,-160);c.rotate(lean*1.0+.04*sin(t*11+x))
        for w,h,k in((18,64,'ff9a2e'),(10,38,'fff0a8')):c.move_to(0,-h*f);c.curve_to(w*.5,-h*.6,w,-h*.3,w*.75,-4);c.curve_to(w*.4,8,-w*.4,8,-w*.75,-4);c.curve_to(-w,-h*.3,-w*.5,-h*.6,0,-h*f);col(c,hx(k));c.fill()
    c.restore()
def chair(c,x,y,s=1,live=1):
    c.save();c.translate(x,y);c.scale(s,s);k,k2=(hx('8a4c2e'),hx('6d3820')) if live else (hx('56505a'),hx('413c48'))
    for q in(-1,1):rr(c,q*125-19,-430,38,520,14);fs(c,k,8);el(c,q*125,-442,24,24);fs(c,k,7)
    for xx in(-58,0,58):rr(c,xx-13,-350,26,400,8);fs(c,k2,6)
    c.move_to(-128,-330);c.line_to(-128,-400);c.curve_to(-70,-420,-50,-490,0,-490);c.curve_to(50,-490,70,-420,128,-400);c.line_to(128,-330);c.close_path();fs(c,k,8)
    el(c,0,-405,25,31);fs(c,k2,5);el(c,0,-405,10,13);fs(c,GOLD if live else hx('77777a'),4);rr(c,-140,-120,280,70,12);fs(c,k,8);c.restore()
def web(c,x,y,s,qx=1,qy=1):
    c.save();c.translate(x,y);c.scale(s*qx,s*qy);col(c,(.8,.85,.95),.45);c.set_line_width(3)
    for i in range(5):a=pi/2*i/4;c.move_to(0,0);c.line_to(200*cos(a),200*sin(a));c.stroke()
    for r in(60,110,165):
        for i in range(4):a=pi/2*i/4;b=pi/2*(i+1)/4;c.move_to(r*cos(a),r*sin(a));m=(a+b)/2;c.curve_to(r*.84*cos(m),r*.84*sin(m),r*.84*cos(m),r*.84*sin(m),r*cos(b),r*sin(b));c.stroke()
    c.restore()
def tree(c,x,y,s,t,live=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-22,-60,44,90);fs(c,hx('5a3a25'),7);g=('2f7a4c','2a6b43','255e3b') if live else ('4a4a3c','424238','3a3a32')
    for i,(yy,w,h) in enumerate(((-50,190,230),(-190,150,210),(-320,108,190))):
        c.move_to(0,yy-h);c.line_to(w,yy);[c.line_to(w-(2*j+1)*w/5,yy+(26 if j%2==0 else 0)) for j in range(5)];c.line_to(-w,yy);c.close_path();fs(c,hx(g[i]),7)
    q=random.Random(5)
    for i in range(16):
        yy=q.uniform(-440,-70);w=(500+yy)*.33;xx=q.uniform(-w,w)
        if live:k=[(1,.8,.3),(1,.35,.3),(.5,.8,1),(1,.95,.8)][i%4];b=.6+.4*sin(t*3+i*1.7);glow(c,xx,yy,46,k,.6*b);el(c,xx,yy,11,11);fs(c,k,4)
        elif i%3==0:el(c,xx,yy,10,10);fs(c,hx('6a6a70'),4)
    if live:glow(c,0,-515,110,(1,.85,.4),.6)
    P=[((40 if i%2==0 else 17)*sin(i*pi/5),-515-(40 if i%2==0 else 17)*cos(i*pi/5)) for i in range(10)];poly(c,P);fs(c,hx('f7c93c') if live else hx('77735f'),6);c.restore()
def snow(c,t,x0,y0,w,h,n=40,r=5,a=.8,seed=3):
    q=random.Random(seed)
    for i in range(n):
        x=q.uniform(0,w);y=q.uniform(0,h);v=q.uniform(60,130);rr_=q.uniform(.5,1)*r;el(c,x0+(x+22*sin(t*1.1+i))%w,y0+(y+v*t)%h,rr_,rr_);col(c,(1,1,1),a);c.fill()
def room(c,t,live=1,win=1,tr=1,mini=0):
    a,b=('7d2430','561625') if live else ('3a4256','252b3d');vgrad(c,-700,-300,2500,1700,[(0,hx(b)),(.5,hx(a)),(1,hx(b))])
    for i in range(20):
        for j in range(10):
            x=-640+i*130;y=-200+j*150+(i%2)*75;col(c,(1,.8,.5) if live else (.7,.8,1),.10);c.move_to(x,y-34);c.curve_to(x+34,y-6,x+12,y+22,x,y+34);c.curve_to(x-12,y+22,x-34,y-6,x,y-34);c.fill()
    c.rectangle(-700,1010,2500,900);fs(c,hx('6a3a26') if live else hx('343140'),8);c.rectangle(-700,985,2500,34);fs(c,hx('8f5434') if live else hx('45414f'),7)
    if win:
        rr(c,55,300,270,400,10);fs(c,hx('142046'),10);c.save();c.rectangle(60,305,260,390);c.clip();snow(c,t,60,305,260,390,26,5);c.restore();c.move_to(190,300);c.line_to(190,700);c.move_to(55,500);c.line_to(325,500);col(c,hx('e8d9bd') if live else hx('76798a'));c.set_line_width(13);c.stroke();rr(c,30,692,320,28,6);fs(c,hx('e8d9bd') if live else hx('76798a'),7)
        for q in(-1,1):x=190+q*165;c.move_to(x-42,262);c.line_to(x+42,262);c.curve_to(x+20,450,x+46,600,x+34,790);c.line_to(x-34,790);c.curve_to(x-46,600,x-20,450,x-42,262);c.close_path();fs(c,hx('c89a3e') if live else hx('4a4c5c'),7)
    if tr:tree(c,915,1040,1.05,t,live)
    if mini:c.save();c.translate(mini,330);c.scale(.17,.17);rr(c,-60,-60,1120,820,10);fs(c,hx('a56a3c') if live else hx('4a4550'),34);photo(c,4,t);c.restore()
def cold(c,a=.42):dim(c,(.02,.05,.2),a)
def tabl(c,y,live=1):
    k,k2,r=(hx('f8f0e0'),hx('e6d8c0'),hx('c33b3f')) if live else (hx('8d95a6'),hx('747c8e'),hx('5a5f72'))
    c.rectangle(-700,y+66,2500,1500);fs(c,k2,9);c.rectangle(-700,y,2500,70);fs(c,k,9)
    for i in range(-5,14):
        x=i*130+40;c.move_to(x,y+70);c.curve_to(x+14,y+300,x-10,y+500,x+6,y+900);col(c,INK,.12);c.set_line_width(7);c.stroke()
        for d in(-1,1):poly(c,[(x+65,y+128),(x+65+d*26,y+150),(x+65,y+172)]);col(c,r,.9);c.fill()
        el(c,x+65,y+196,9,9);col(c,r,.9);c.fill()
    c.rectangle(-700,y+222,2500,8);col(c,r,.8);c.fill()
def dish(c,x,y,s=1,food=1,live=1):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,8,150,38);col(c,(0,0,0),.2);c.fill();el(c,0,0,145,36);fs(c,(.98,.97,.95) if live else hx('8f97a5'),7);el(c,0,-4,100,22);col(c,hx('dfd7d0') if live else hx('7c8494'));c.fill()
    el(c,0,0,128,30);col(c,hx('b8455a') if live else hx('6d7484'),.8);c.set_line_width(4);c.stroke()
    if food>0:
        for i,(dx,w) in enumerate(((52,26),(26,22),(60,18))):el(c,dx,-16-(i==2)*12,w*food**.5,15*food**.5);fs(c,hx('f6e7a8'),5)
        c.move_to(-88+60*(1-food),-10);c.curve_to(-70,-46,-20,-48,14,-14);c.curve_to(-10,2,-60,4,-88+60*(1-food),-10);c.close_path();fs(c,hx('d98b34'),6);c.move_to(-56,-26);c.line_to(-30,-14);col(c,hx('f3b862'));c.set_line_width(5);c.stroke()
    if not live:
        q=random.Random(int(x))
        for i in range(26):a=q.uniform(0,6.3);d=q.uniform(0,1);el(c,120*d*cos(a),26*d*sin(a),3,2);col(c,(.8,.83,.9),.6);c.fill()
    c.restore()
def cup(c,x,y,s=1,lv=.8,rot=0,live=1,rip=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot);P=lambda:(c.move_to(-38,-130),c.line_to(-30,0),c.line_to(30,0),c.line_to(38,-130),c.close_path())
    P();col(c,(.85,.93,1),.28);c.fill()
    if lv>.02:
        c.save();P();c.clip();h=118*lv;c.rectangle(-60,-h,120,h+5);col(c,hx('d8294a'),.92);c.fill();el(c,0,-h,34+4*lv,7+rip*3*sin(t*40));col(c,hx('f4637c'));c.fill();c.restore()
    P();col(c,INK if live else INK);c.set_line_width(6);c.stroke();el(c,0,-130,38,8);col(c,(.9,.96,1),.6);c.fill_preserve();col(c,INK);c.set_line_width(5);c.stroke();c.move_to(-24,-110);c.line_to(-19,-24);col(c,(1,1,1),.7);c.set_line_width(6);c.stroke();c.restore()
def fork(c,x,y,s=1,rot=0,bite=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot)
    for w,k in((26,INK),(13,hx('dfe5f0'))):
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);col(c,k);c.set_line_width(w);c.move_to(0,190);c.line_to(0,46);c.stroke();c.set_line_width(w*.62)
        for dx in(-21,-7,7,21):c.move_to(dx,0);c.line_to(dx,40);c.stroke()
        c.move_to(-21,36);c.curve_to(-21,60,21,60,21,36);c.stroke()
    if bite:el(c,0,-4,24,17);fs(c,hx('d98b34'),5)
    c.restore()
def bejgli(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot);el(c,0,0,62,46);fs(c,hx('b8692c'),7);el(c,0,0,51,36);col(c,hx('f4dca6'));c.fill()
    for i in range(90):
        a=i*.16;r=1-i/96
        (c.move_to if i==0 else c.line_to)(44*r*cos(a),30*r*sin(a))
    col(c,hx('2b2230'));c.set_line_width(8);c.stroke();c.restore()
def mirror(c,t,rev=0,live=1,inside=None):
    c.save();c.translate(540,520);el(c,0,0,250,320);fs(c,hx('a8742a') if live else hx('5f5a52'),10);el(c,0,0,232,302);fs(c,hx('e0ac4c') if live else hx('77716a'),6)
    for i in range(24):a=i*pi/12;el(c,241*cos(a),311*sin(a),9,9);fs(c,hx('f4cf78') if live else hx('88827a'),3)
    el(c,0,0,208,276);fs(c,hx('2a3350'),8);c.save();el(c,0,0,204,272);c.clip()
    if inside and rev>0:c.push_group();inside(c);c.pop_group_to_source();c.paint_with_alpha(rev)
    m=1-rev
    if m>0:
        vgrad(c,-210,-280,420,560,[(0,(.62,.68,.82,.75*m)),(1,(.42,.42,.58,.8*m))])
        for i in range(5):glow(c,-140+70*i+18*sin(t*.7+i),-60+70*sin(i*2.2),150,(.85,.88,1),.25*m)
    poly(c,[(-60,-290),(20,-290),(-130,290),(-240,290)]);col(c,(1,1,1),.09);c.fill();c.restore();c.restore()
def bite(u,per=1.5):
    q=(u%per)/per;return ss(q,.12,.42)-ss(q,.62,.9)
def vili(c,x,y,s,t,hands=None,over=None,**h):person(c,x,y,s,VI,0,0,hands,h={**dict(lid=blink(t)),**h},legs=0,over=over)
def emptyset(c,t,fk=None,food=.75,lv=.8,hop=0,y=1180,rip=0,rot=0,up=0):
    dish(c,540,y+30-hop,1.15,food);cup(c,775,y+34-hop-up,1.1,lv,rot,rip=rip,t=t)
    if fk:fork(c,*fk)
JA=ST('f8cfae','e6a985','c4562a','e5803f','pony','ec5f86','c9436b','ec5f86','fff1d6')
DAD=ST('eebb93','d2946c','5a3421','80503a','part','e3a02f','b97c1c','3b4a78','6a4030')
MUM=ST('f8cfae','e6a985','b04a26','d9713c','mom','3f8f8a','2d6d6b')
VIO,VI2,VI3,GO,GO2=hx('6a45b0'),hx('4f3190'),hx('8a63d0'),hx('f6c64a'),hx('d69a24')
WA,WB,CRM=hx('a9dcd6'),hx('d9f1ea'),hx('fff6e4')
def star_(c,x,y,r,k=GO,o=5,rot=0):
    poly(c,[(x+(r if i%2==0 else r*.45)*sin(i*pi/5+rot),y-(r if i%2==0 else r*.45)*cos(i*pi/5+rot)) for i in range(10)]);fs(c,k,o)
def pj(c):star_(c,-4,-196,34)
def janka(c,x,y,s,t,hands=None,over=None,back=None,bk=0,legs=1,lean=0,walk=0,**h):
    def ov(c):
        if not bk:
            pj(c)
        if over:over(c)
    person(c,x,y,s,JA,t,walk,hands,bk=bk,h={**dict(lid=blink(t),sw=0),**h},legs=legs,over=ov,lean=lean)
def glasses(c,o):
    for q in(-1,1):el(c,q*39+o,-384,33,35);col(c,(1,1,1),.12);c.fill_preserve();col(c,INK);c.set_line_width(6);c.stroke()
    c.move_to(-7+o,-386);c.curve_to(-3+o,-393,3+o,-393,7+o,-386);c.stroke()
def dad(c,x,y,s,t,hands=None,legs=1,over=None,**h):
    o=sin(h.get('ang',0))*92
    def ov(c):
        glasses(c,o)
        if over:over(c)
    person(c,x,y,s,DAD,t,0,hands,h={**dict(lid=blink(t+.7)),**h},legs=legs,over=ov)
def bow(c,x,y,s,k=GO,sq=1):
    c.save();c.translate(x,y);c.scale(s,s*sq)
    for q in(-1,1):
        poly(c,[(0,0),(q*30,78),(q*52,58),(q*78,70),(q*16,-4)]);fs(c,GO2,7)
        c.move_to(0,0);c.curve_to(q*34,-84,q*128,-88,q*118,-14);c.curve_to(q*112,40,q*40,30,0,0);c.close_path();fs(c,k,8);c.move_to(q*24,-8);c.curve_to(q*50,-40,q*80,-44,q*92,-22);col(c,GO2);c.set_line_width(7);c.stroke()
    el(c,0,-2,23,20);fs(c,k,7);c.restore()
def label(c,x,y,s,rot=0,p=0,string=1,flip=1):
    c.save();c.translate(x,y)
    c.rotate(rot);c.scale(s*flip,s)
    if string:c.move_to(0,-10);c.curve_to(-16,-60,10,-90,0,-130);col(c,GO2);c.set_line_width(7);c.stroke()
    c.move_to(-26,-34);c.line_to(26,-34);c.line_to(96,20);c.line_to(96,170);c.line_to(-96,170);c.line_to(-96,20);c.close_path();fs(c,CRM,7);el(c,0,-2,12,12);fs(c,VI2,5)
    if p>0:
        c.save();c.rectangle(-94,20,188*p,146);c.clip();txt(c,"Janka",0,118,58,VI2,'Comic Relief');c.restore()
    c.restore()
def gift(c,x,y,w,h,k,k2,rib=GO,lid=0,bw=1,tag=None,t=0,rot=0,wins=0,lt=0):
    """x,y = bottom centre"""
    c.save();c.translate(x,y);c.rotate(rot);el(c,0,2,w*.56,15);col(c,(0,0,0),.28);c.fill();c.rectangle(-w/2,-h,w,h);fs(c,k,8);c.rectangle(w*.22,-h+4,w*.28-4,h-8);col(c,k2,.8);c.fill()
    for i in range(4):
        for j in range(3):
            xx=-w*.42+i*w*.28;yy=-h*.86+j*h*.3
            if abs(xx)>w*.11:star_(c,xx,yy+h*.05*(i%2),w*.028,VI3 if k==VIO else (1,1,1),0)
    c.rectangle(-w*.075,-h,w*.15,h);fs(c,rib,6)
    if wins>0:
        for q in(-1,1):
            X=q*w*.29;Y=-h*.42;glow(c,X,Y,w*.42,(1,.75,.35),.8*wins);rr(c,X-w*.1,Y-h*.13,w*.2,h*.26,5);fs(c,tuple(lerp(a,b,wins) for a,b in zip(k2,hx('ffd77a'))),6)
            if wins>.3:el(c,X+4*sin(t*2+q+x),Y+h*.03,w*.034,h*.055);col(c,(.35,.16,.1),wins);c.fill();rr(c,X-w*.045+4*sin(t*2+q+x),Y+h*.07,w*.09,h*.055,4);c.fill()
            c.move_to(X,Y-h*.13);c.line_to(X,Y+h*.13);col(c,INK);c.set_line_width(5);c.stroke()
    if lt>0:c.save();poly(c,[(-w/2,-h),(w/2,-h),(w*.95,-h-w*1.3),(-w*.95,-h-w*1.3)]);g=C.LinearGradient(0,-h,0,-h-w*1.3);g.add_color_stop_rgba(0,1,.88,.5,.75*lt);g.add_color_stop_rgba(1,1,.88,.5,0);c.set_source(g);c.fill();c.restore()
    c.save();c.translate(0,-h-lid);c.rotate(.05*sin(t*40)*cl(lid/20));rr(c,-w*.54,-h*.22,w*1.08,h*.25,8);fs(c,k,8);c.rectangle(-w*.075,-h*.22,w*.15,h*.25);fs(c,rib,6)
    if bw:bow(c,0,-h*.24,w/270*bw,rib)
    c.restore()
    if tag is not None:label(c,w*.30,-h*.72,w/430,.12*sin(t*2.2)+.08,tag)
    c.restore()
def knk(u,ks,d=.11):return max([0]+[max(0,1-abs(u-a)/d) for a in ks])
def burst(c,x,y,r,k,kk=(1,.95,.7)):
    if k<.25:return
    for i in range(7):a=-pi*(.05+.9*i/6);c.move_to(x+r*cos(a),y+r*sin(a));c.line_to(x+r*1.32*cos(a),y+r*1.32*sin(a));col(c,INK,k);c.set_line_width(17);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve();col(c,kk,k);c.set_line_width(9);c.stroke()
CG,CG2=hx('59606f'),hx('434957')
def cat(c,x,y,s,t,look=(0,0),hiss=0,wide=0,flip=1):
    c.save();c.translate(x,y);c.scale(s*flip,s);el(c,10,2,96,13);col(c,(0,0,0),.28);c.fill();z=sin(t*2)*8+hiss*sin(t*30)*3
    if hiss<.5:limb(c,[(60,-24),(150,-10),(140+z,-100)],24,CG2)
    else:
        for w,k in((58,INK),(44,CG2)):c.move_to(58,-30);c.curve_to(130,-30,120,-120,132+z,-190);col(c,k);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w);c.stroke()
    def spk(X,Y,a,b,n,am):
        for i in range(2*n):r=1+(am if i%2 else 0);g=2*pi*i/(2*n);(c.move_to if i==0 else c.line_to)(X+a*r*sin(g),Y-b*r*cos(g))
        c.close_path()
    spk(0,-78,68,84,17,.03+.16*hiss);fs(c,CG);el(c,0,-58,34,50);fs(c,hx('e9e6e0'),0)
    for q in(-1,1):el(c,q*26,-8,22,14);fs(c,hx('e9e6e0'),6)
    c.translate(0,-178-6*hiss)
    for q in(-1,1):poly(c,[(q*20,-50),(q*(66+10*hiss),-92+26*hiss),(q*68,-14)]);fs(c,CG,7);poly(c,[(q*36,-48),(q*(58+8*hiss),-74+22*hiss),(q*60,-28)]);fs(c,hx('e79aa5'),0)
    spk(0,0,72,60,17,.02+.10*hiss);fs(c,CG);el(c,0,24,32,22);fs(c,hx('e9e6e0'),0)
    for q in(-1,1):
        w=1+.25*wide;bl=1 if blink(t+.4) and not hiss else 0;el(c,q*30,-8,19*w,3 if bl else 21*w);fs(c,hx('ffe36b'),5)
        if not bl:el(c,q*30+look[0]*8,-8+look[1]*10,7+4*wide,12+wide);col(c,INK);c.fill();el(c,q*30+look[0]*8-3,-13+look[1]*10,3,3);col(c,(1,1,1));c.fill()
    poly(c,[(-7,10),(7,10),(0,18)]);fs(c,hx('e2707f'),4)
    if hiss>.3:
        el(c,0,33,19,17*hiss);fs(c,(.4,.05,.1),5)
        for q in(-1,1):poly(c,[(q*13,20),(q*5,20),(q*9,35)]);fs(c,(1,1,1),2)
    else:
        for q in(-1,1):c.move_to(0,18);c.curve_to(0,28,q*14,30,q*17,22);col(c,INK);c.set_line_width(4);c.stroke()
    for q in(-1,1):
        for j in(-1,1):c.move_to(q*36,24+j*5);c.line_to(q*88,20+j*13-10*hiss);col(c,(1,1,1),.7);c.set_line_width(3);c.stroke()
    c.restore()
def fogpic(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-.04);rr(c,-90,-110,180,220,6);fs(c,hx('c98a4b'),8);c.rectangle(-72,-92,144,184);fs(c,hx('8fb0d0'),5);c.move_to(-34,92);c.curve_to(-44,-20,-40,-66,0,-66);c.curve_to(40,-66,44,-20,34,92);c.close_path();fs(c,(1,1,1),0)
    for q in(-1,1):el(c,q*12,-28,5,8);col(c,INK);c.fill()
    c.rectangle(40,50,22,42);fs(c,hx('3f8f5b'),0);el(c,51,42,12,12);fs(c,hx('f7d24a'),0);c.restore()
def deco(c,t,win=1):
    c.rectangle(-700,-600,2500,1660);c.save();c.clip();vgrad(c,-700,-600,2500,1660,[(0,WA),(1,WB)])
    for i in range(24):c.rectangle(-690+i*106,-600,44,1700);col(c,(1,1,1),.2);c.fill()
    c.restore();c.rectangle(-700,830,2500,230);fs(c,hx('f4fbf6'),7)
    for i in range(16):rr(c,-680+i*160,862,130,160,6);col(c,hx('8fbfb8'));c.set_line_width(5);c.stroke()
    c.rectangle(-700,1050,2500,1200);fs(c,hx('dca263'),8)
    for i,y in enumerate((1110,1190,1300,1440,1620)):
        c.move_to(-700,y);c.line_to(1800,y);col(c,hx('a86c35'),.6);c.set_line_width(5);c.stroke()
        for j in range(6):X=-600+j*430+(i%2)*200;c.move_to(X,y);c.line_to(X-14,y+[80,110,140,180,300][i]);c.stroke()
    if win:
        rr(c,70,300,280,390,10);fs(c,(.93,.96,.98),10);glow(c,210,480,330,(1,1,1),.6);c.move_to(210,300);c.line_to(210,690);c.move_to(70,480);c.line_to(350,480);col(c,hx('ffffff'));c.set_line_width(16);c.stroke_preserve();col(c,INK,.4);c.set_line_width(3);c.stroke()
        rr(c,46,682,328,28,6);fs(c,(1,1,1),7)
        for q in(-1,1):X=210+q*170;c.move_to(X-44,262);c.line_to(X+44,262);c.curve_to(X+16,430,X+40,560,X+30,770);c.line_to(X-30,770);c.curve_to(X-46,560,X-16,430,X-44,262);c.close_path();fs(c,hx('f39a4b'),7)
        candle(c,282,682,.55,1,0,t)
def rug(c,x,y,a,b):el(c,x,y,a,b);fs(c,hx('d9486f'),8);el(c,x,y,a*.82,b*.78);fs(c,hx('ffe3b0'),6);el(c,x,y,a*.62,b*.56);fs(c,hx('3f9a94'),6)
GF=[(600,96,110,hx('e8503f'),hx('b83629'),(1,1,1)),(980,104,90,hx('4fae5a'),hx('37823f'),hx('ffe9a8')),(708,88,130,hx('3f86d0'),hx('2c639c'),(1,1,1))]
def flat(c,t,box=1,lid=0,tag=0,bx=838,by=1180,rot=0,trx=800,small=1):
    deco(c,t);fogpic(c,470,480,.95);tree(c,trx,1100,1.35,t);rug(c,480,1380,560,130)
    if small:
        for i,(x,w,h,a,b,r) in enumerate(GF):gift(c,x+trx-800,1165-(i==2)*14,w*1.2,h*1.1,a,b,r,bw=.9)
    if box:gift(c,bx+trx-800,by,190,150,VIO,VI2,lid=lid,tag=tag,t=t,rot=rot)
# ---- the close hook shot
def pile(c,t,k=0,tag=0,night=0,w4=(0,0,0,0),lt=0,cr=0):
    deco(c,t,0)
    if night:dim(c,(.05,.05,.2),.62)
    c.save();c.translate(0,0);tree(c,560,1010,2.6,t);c.restore()
    if night:dim(c,(.04,.04,.2),.30)
    c.rectangle(-700,1050,2500,1200);fs(c,hx('dca263') if not night else hx('6e4a48'),8)
    for y in(1130,1260,1430,1650):c.move_to(-700,y);c.line_to(1800,y);col(c,INK,.22);c.set_line_width(5);c.stroke()
    gift(c,205,1150,250,215,*GF[0][3:],t=t,wins=w4[0]);gift(c,905,1140,260,190,*GF[1][3:],t=t,wins=w4[1]);gift(c,160,1330,235,170,*GF[2][3:],t=t+1,wins=w4[2])
    gift(c,560+6*sin(t*50)*k,1330-26*k,440,360,VIO,VI2,lid=34*k,tag=tag,t=t,rot=.03*sin(t*37)*k,wins=w4[3],lt=lt)
def sA(c,t,u):
    e=E_['n1'];ks=(.08,.34,e+.12,e+.4);k=knk(u,ks,.13);p=ss(u,0,3.6);cam(c,1.0+.16*p,560,lerp(960,1010,p),0,8*k);pile(c,t,k,0);cat(c,930,1420,1.0,t,(-.2,-1),0,.7);burst(c,560,985,250,k);spot(c,560,1000,520,1200,(.1,.02,.2),.55)
def fog_(c,t,y,a,n=6,seed=0):
    for i in range(n):x=(i*260+t*26*(1+.3*(i%3))+seed*90)%1600-260;glow(c,x,y+34*sin(i*2.1+t*.4),330,(1,1,1),a)
def hz(c,x,y,w,h,k,k2,rf=None,t=0,main=0,sh=0):
    c.rectangle(x-w/2,y-h,w,h);fs(c,k,9);c.rectangle(x+w*.24,y-h+4,w*.26-4,h-8);col(c,k2,.8);c.fill()
    if main:c.rectangle(x-w*.07,y-h,w*.14,h);fs(c,GO,7)
    for q in(-1,1):
        for j in(0,1):
            X=x+q*w*.29;Y=y-h*.72+j*h*.4;glow(c,X,Y,90,(1,.8,.4),.4);rr(c,X-w*.105,Y-h*.11,w*.21,h*.22,5);fs(c,hx('ffd77a'),7);c.move_to(X,Y-h*.11);c.line_to(X,Y+h*.11);col(c,INK);c.set_line_width(5);c.stroke();rr(c,X-w*.13,Y+h*.105,w*.26,12,5);fs(c,(1,1,1),5)
    if main:
        rr(c,x-w*.56,y-h-54,w*1.12,62,12);fs(c,k,9);c.rectangle(x-w*.07,y-h-54,w*.14,62);fs(c,GO,6);rr(c,x-w*.57-0,y-h-84,w*1.14,44,20);fs(c,(1,1,1),8);bow(c,x,y-h-90,1.15)
        rr(c,x-w*.09,y-h*.26,w*.18,h*.26,8);fs(c,hx('b8455a'),7)
    else:poly(c,[(x-w*.6,y-h),(x,y-h-w*.55),(x+w*.6,y-h)]);fs(c,rf,9);poly(c,[(x-w*.64,y-h+8),(x,y-h-w*.62),(x+w*.64,y-h+8),(x+w*.5,y-h-w*.04),(x,y-h-w*.42),(x-w*.5,y-h-w*.04)]);fs(c,(1,1,1),7)
def town(c,t,sh=0):
    vgrad(c,-300,-300,1700,2400,[(0,hx('fbfaf4')),(.5,hx('eef3f4')),(1,hx('d3e3ea'))])
    hz(c,40,1010,240,300,hx('9ec7c4'),hx('84aeac'),hx('8a7a94'));hz(c,1040,1010,250,340,hx('eeb0a0'),hx('d3917f'),hx('8a7a94'));fog_(c,t,900,.75,6,1)
    hz(c,215,1090,260,330,hx('f0c36a'),hx('d2a24a'),hx('b0584a'));hz(c,905,1090,270,300,hx('7fb58a'),hx('63966e'),hx('b0584a'));fog_(c,t,1010,.5,6,2)
    c.move_to(-300,1090);c.curve_to(200,1050,800,1050,1400,1100);c.line_to(1400,2300);c.line_to(-300,2300);c.close_path();fs(c,hx('eaf3f8'),8)
    c.save();c.translate(sh*sin(t*47)*9,-abs(sh*sin(t*31))*10);hz(c,560,1180,400,430,VIO,VI2,t=t,main=1);c.restore()
    poly(c,[(520,1190),(600,1190),(760,2000),(330,2000)]);fs(c,hx('cfdde8'),0)
    for x in list(range(-60,440,78))+list(range(720,1240,78)):rr(c,x,1240,44,170,8);fs(c,hx('b9805a'),7);el(c,x+22,1238,28,13);fs(c,(1,1,1),5)
    rr(c,170,1190,18,280,4);fs(c,hx('7a5540'),7);rr(c,60,1130,300,96,10);fs(c,hx('2f5a8a'),9);txt(c,"Homályvár",210,1196,52,(1,1,1),'Comic Relief');c.move_to(56,1134);c.curve_to(120,1100,300,1104,364,1134);c.close_path();fs(c,(1,1,1),6)
    snow(c,t,-60,-60,1200,1900,60,7,.95,8);fog_(c,t,1380,.45,6,4)
def sB(c,t,u):cam(c,1.0+.09*ss(u,0,2.6),550,900);town(c,t)
def bed(c,t,sh=0,sit=0,**h):
    vgrad(c,-300,-300,1700,2400,[(0,hx('f6b9b0')),(1,hx('ffe2c0'))])
    for i in range(14):
        for j in range(9):star_(c,-200+i*120+(j%2)*60,-120+j*130,13,(1,1,1),0)
    rr(c,640,300,300,400,10);fs(c,(.95,.97,.99),10);glow(c,790,500,380,(1,1,1),.6);c.move_to(790,300);c.line_to(790,700);c.move_to(640,480);c.line_to(940,480);col(c,(1,1,1));c.set_line_width(15);c.stroke();rr(c,616,690,348,28,6);fs(c,(1,1,1),7)
    a=sh*sin(t*21)*.28+.02*sin(t*2);c.save();c.translate(360,-40);c.rotate(a);c.move_to(0,0);c.line_to(0,330);col(c,INK);c.set_line_width(8);c.stroke();poly(c,[(-50,330),(50,330),(110,440),(-110,440)]);fs(c,hx('3f9a94'),9);el(c,0,446,34,26);fs(c,hx('fff2b0'),6);glow(c,0,470,300,(1,.9,.6),.4);c.restore()
    if sh>.05:
        for i in range(26):q=random.Random(i);y=(q.uniform(0,900)+t*420)%1100;el(c,q.uniform(60,1020),y,q.uniform(3,8),q.uniform(3,8));col(c,(1,1,1),.9*sh);c.fill()
    rr(c,150,720,780,640,60);fs(c,hx('8f5a3a'),10);rr(c,200,770,680,560,40);fs(c,hx('b4774c'),7);rr(c,270,880,540,230,80);fs(c,(1,1,1),9)
def quilt_(c,t,y=1240):
    c.move_to(90,2100);c.curve_to(80,1500,110,y+20,230,y);c.curve_to(420,y-46,660,y-46,850,y);c.curve_to(970,y+20,1000,1500,990,2100);c.close_path();fs(c,hx('3f86d0'),10)
    for i in range(6):
        for j in range(5):star_(c,190+i*140+(j%2)*60,y+90+j*140,24,hx('ffe39a'),0)
    c.move_to(170,y+30);c.curve_to(400,y-30,680,y-30,910,y+30);c.line_to(918,y+80);c.curve_to(690,y+20,390,y+20,162,y+80);c.close_path();fs(c,(1,1,1),8)
def sCa(c,t,u):
    a=T['n3']-S0['Ca']+D['n3'][0]*.55;sh=ss(u,a-.1,a+.1)*(1-ss(u,a+1.4,a+2.));q=ss(u,a,a+.35);cam(c,1.0+.05*u/4,540,900,sh*sin(t*53)*13,sh*sin(t*61)*13,sh*sin(t*43)*.006);bed(c,t,sh)
    y=lerp(1600,1520,q);janka(c,540+sh*sin(t*49)*5,y,1.45,t,[(-128,-150),(128,-150)],legs=0,lid=lerp(1,0,q) if q<1 else blink(t),wide=.7*q,look=(.5*sin(u*3)*q,-.6*q),brow=.6*q,tilt=.12*(1-q),mouth=.35*q);quilt_(c,t)
    if sh>.05:burst(c,540,820,330,sh*.0)
def sCb(c,t,u):
    m=talk('p1',t);cam(c,1.05,540,900);deco(c,t,0);rr(c,170,240,700,1300,8);fs(c,hx('fffdf6'),10);c.rectangle(230,300,580,1260);fs(c,hx('6f5a86'),8);glow(c,520,700,600,(1,.8,.5),.5);rug(c,520,1600,430,90)
    w=.5+.5*sin(t*2)
    def mug(c):
        c.save();c.translate(120,-232);rr(c,-34,-46,68,72,10);fs(c,hx('ec5f86'),7);c.restore()
    dad(c,520,1640,1.85,t,[(-98,-152),(120,-196)],over=mug,mouth=m,smile=.8,look=(.4*sin(u*1.5),.2),tilt=.05*sin(t*1.6),brow=.2)
    for i in range(3):q=(t*.5+i/3)%1;glow(c,745+20*sin(q*7+i),1130-120*q,46,(1,1,1),.5*sin(pi*q))
def sD(c,t,u):
    a=T['n4']-S0['D']+D['n4'][0]*.42;p=ss(u,a-.3,a+.6);cam(c,1.0+.12*p,lerp(540,600,p),lerp(900,950,p));flat(c,t,tag=0,by=1250,trx=720,bx=880)
    pt=ss(u,a-.2,a+.1);janka(c,250,1440,1.15,t,[(-98,-152),(lerp(98,150,pt),lerp(-152,-250,pt)+8*sin(u*9)*pt)],ang=.55,look=(.8,.5),wide=.3*p,mouth=.25*p,smile=.6*(1-p),brow=.3)
    for i,(x,y) in enumerate(((520,960),(628,985),(925,1000),(800,985))):
        b=a+.02+i*.36
        if u>b:
            v=back(u,b,b+.2);c.save();c.translate(x,y-70);c.scale(v,v);el(c,0,0,48,48);fs(c,hx('ec5f86') if i==3 else CRM,8);txt(c,str(i+1),0,24,66,(1,1,1) if i==3 else INK,'Poppins');c.restore()
    cat(c,480,1400,.72,t,(.3,-1),0,.4)
def sEe(c,t,u):
    p=ss(u,0,2);cam(c,1.0+.08*p,540,900);deco(c,t,0);c.rectangle(-300,1250,1700,900);fs(c,hx('dca263'),8);gift(c,430,1560,1000,860,VIO,VI2,t=t,bw=0);label(c,560,690,3.0,.07*sin(t*2),0);spot(c,560,900,480,1150,(.1,.02,.2),.5)
def boxin(c,w=250,k=0,tag=0,t=0,lid=0,y=-150):gift(c,0,y+k,w,w*.8,VIO,VI2,tag=tag,t=t,lid=lid,bw=.9)
def hands_(c,x,y,q,s=1):el(c,x,y,22*s,24*s);fs(c,JA['sk'],7);
def sFf(c,t,u):
    a=T['n6']-S0['Ff']+D['n6'][0]*.27;b=T['n6']-S0['Ff']+D['n6'][0]*.62;sh=ss(u,a,a+.15)*(1-ss(u,b-.2,b));z=ss(u,b,b+.15);x=sh*sin(t*27)*34;cam(c,1.0+.06*ss(u,0,4),540,900,0,0);flat(c,t,box=0,trx=860);yy=-16*abs(sin(t*27))*sh
    def ov(c):
        c.save();c.translate(x*.8,-6+yy);gift(c,0,0,210,130,VIO,VI2,tag=0,t=t,rot=.09*sin(t*27)*sh,lid=10*z*abs(sin(t*40)));c.restore()
        for q in(-1,1):limb(c,[(q*62,-262),(q*160,-170),(q*112+x*.8,-72+yy)],34,JA['td'] if q>0 else JA['top']);el(c,q*110+x*.8,-70+yy,23,23);fs(c,JA['sk'])
    janka(c,480,1700,1.85,t,[(-40,-170),(40,-170)],over=ov,legs=0,smile=.9*(1-z),wide=.9*z,mouth=.45*z,look=(0,lerp(.4,.95,z)),brow=.8*z,grin=.5*sh*(1-z))
    if z>0:
        v=back(u,b+.05,b+.3)*(1-ss(u,b+1.5,b+1.8));c.save();c.translate(790+5*sin(t*60),1070);c.scale(v+.001,v+.001);rr(c,-120,-62,240,110,44);fs(c,(1,1,1),8);poly(c,[(-90,36),(-40,44),(-130,96)]);fs(c,(1,1,1),0);txt(c,"Ííí!",0,20,74,hx('c9436b'),'Poppins');c.restore()
def dust(c,t,y0,y1,x0,x1,a,n=26,seed=1):
    q=random.Random(seed)
    for i in range(n):y=(q.uniform(0,y1-y0)+t*q.uniform(90,200))%(y1-y0);r=q.uniform(2,6);el(c,q.uniform(x0,x1)+8*sin(t+i),y0+y,r,r);col(c,(1,1,1),a*(1-y/(y1-y0)));c.fill()
def sG(c,t,u):
    d=D['n7'][0];n=T['n7']-S0['G'];h=ss(u,n+.1,n+.35);g=ss(u,n+d*.72,n+d*.72+.4);dy=lerp(0,-310,g);c.translate(0,-dy);cam(c,1.05,540,900)
    deco(c,t,0);tree(c,860,1090,1.6,t);rug(c,480,1400,560,130);c.rectangle(-300,-700,1700,520);fs(c,hx('f4f7f2'),9);c.rectangle(-300,-190,1700,46);fs(c,(1,1,1),8)
    c.move_to(540,-180);c.line_to(540,-40);col(c,INK);c.set_line_width(9);c.stroke();a=.1*sin(t*3)*g;c.save();c.translate(540,-60);c.rotate(a);poly(c,[(-60,0),(60,0),(130,110),(-130,110)]);fs(c,hx('f39a4b'),9);el(c,0,116,36,24);fs(c,hx('fff2b0'),6);c.restore()
    if g>0:
        c.move_to(300,10);c.line_to(335,-50);c.line_to(310,-110);c.line_to(350,-180)
        for i,(x,y) in enumerate(((360,-250),(330,-320),(400,-380),(380,-470),(450,-560))):
            if i<5*g:c.line_to(x,y)
        col(c,INK);c.set_line_width(8);c.stroke();dust(c,t,-160,500,250,560,g)
    gift(c,800,1380,260,205,VIO,VI2,tag=0,t=t);cat(c,400,1420,2.4,t,(lerp(.8,0,h),lerp(.2,-1,h)),h,.8*h);spot(c,540,900,560,1200,(.1,.02,.2),.4)
def sH(c,t,u):
    a=E_['n8']-S0['H'];k=knk(u,(a+.18,a+.52,a+.86));cam(c,1.05+.16*ss(u,0,a+1),560,1000,0,9*k);flat(c,t,box=0,trx=880,small=0);gift(c,700,1400-22*k,430,330,VIO,VI2,tag=0,t=t,lid=26*k,rot=.02*sin(t*40)*k);burst(c,700,1030,220,k)
    janka(c,250,1560,1.45,t,[(-98,-152),(110,-215)],ang=.75,look=(.95,.3),wide=.4+.5*k,mouth=.2+.4*k,brow=.6,legs=0,lean=.12,smile=0);spot(c,560,1050,520,1200,(.1,.02,.2),.6)
def sI(c,t,u):
    n=T['n9']-S0['I'];p=ss(u,n+.8,n+D['n9'][0]*.86);cam(c,1.02+.12*ss(u,0,3.6),560,950);deco(c,t,0);c.rectangle(-300,1250,1700,900);fs(c,hx('dca263'),8);gift(c,430,1560,1000,860,VIO,VI2,t=t,bw=0)
    glow(c,560,960,560,(1,.8,.4),.6*p);label(c,560,690,3.0,.03*sin(t*2),p)
    if 0<p<1:
        x=560+3*(-94+188*p);glow(c,x,1010,120,(1,.95,.6),.95)
        for i in range(8):q=random.Random(i+int(t*12));star_(c,x+q.uniform(-60,60),1010+q.uniform(-70,70),q.uniform(6,14),(1,.95,.6),0)
    spot(c,560,950,400,1100,(.1,.02,.2),.7)
def sJ(c,t,u):
    n=T['n10']-S0['J'];g=ss(u,n-.3,n+.25);r=ss(u,n+.35,n+1.1);cam(c,1.05+.1*g,540,lerp(880,960,g));flat(c,t,box=0,trx=880,small=0)
    janka(c,500,1610,1.7,t,[(-98,-170),(98,-170)],legs=0,mouth=talk('k1',t),brow=.5-.9*g*0,wide=.4,look=(0,lerp(0,.95,ss(u,n-.6,n-.2))),tilt=.03*sin(t*3))
    gift(c,500,1480,440,280,VIO,VI2,lid=60*r,t=t,bw=1-.999*ss(u,n+.3,n+.5),lt=r);b=ss(u,n-.2,n+.1)
    bx,by=500,1130;P=[(bx-330*r,by+60*r),(bx+330*r,by+60*r)]
    if r>0:
        for q in(-1,1):c.move_to(bx,by);c.curve_to(bx+q*90,by-120*r,bx+q*220*r,by-40,bx+q*330*r,by+50*r);col(c,INK);c.set_line_width(34);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve();col(c,GO);c.set_line_width(20);c.stroke()
    for q in(-1,1):X=lerp(500+q*230,500+q*lerp(70,330,r),b);Y=lerp(1290,lerp(1115,1180,r),b);limb(c,[(500+q*106,1170),(500+q*220,1240),(X,Y)],56,JA['td'] if q>0 else JA['top'],ow=8);el(c,X,Y,36,38);fs(c,JA['sk'],8)
    if r>0:dim(c,(1,.93,.7),.9*ss(u,n+1.0,S1['J']-S0['J']))
# ---- looking down into the box
OX,OY,OW,OH=90,330,900,1050
def inbox(c,t,girl=None,lidk=0,mini=1,par=1,catl=1,rim=1):
    c.rectangle(-500,-500,2100,3000);fs(c,hx('c98f52'),0)
    for i in range(12):c.move_to(-500+i*190,-500);c.line_to(-500+i*190,2600);col(c,hx('8a5628'),.7);c.set_line_width(7);c.stroke()
    rr(c,OX-34,OY-14,OW+90,OH+110,30);col(c,(0,0,0),.3);c.fill();rr(c,OX-46,OY-46,OW+92,OH+92,26);fs(c,VIO,12);rr(c,OX-16,OY-16,OW+32,OH+32,14);fs(c,VI3,8)
    for x in(OX-46,OX+OW+2):pass
    c.save();c.rectangle(OX,OY,OW,OH);c.clip();x0,x1,y0,y1=230,850,690,1240
    poly(c,[(OX,OY),(OX+OW,OY),(x1,y0),(x0,y0)]);c.save();c.clip();vgrad(c,OX,OY,OW,y0-OY,[(0,WA),(1,WB)])
    for i in range(13):a=i/12;poly(c,[(OX+OW*a,OY),(OX+OW*(a+.04),OY),(x0+(x1-x0)*(a+.04),y0),(x0+(x1-x0)*a,y0)]);col(c,(1,1,1),.25);c.fill()
    c.restore();poly(c,[(OX,OY),(OX+OW,OY),(x1,y0),(x0,y0)]);col(c,INK);c.set_line_width(8);c.stroke()
    poly(c,[(OX,OY),(x0,y0),(x0,y1),(OX,OY+OH)]);fs(c,hx('8cc7c1'),8);poly(c,[(OX+OW,OY),(x1,y0),(x1,y1),(OX+OW,OY+OH)]);fs(c,hx('7ab5b0'),8);poly(c,[(OX,OY+OH),(x0,y1),(x1,y1),(OX+OW,OY+OH)]);fs(c,hx('b9e2dc'),8)
    c.rectangle(x0,y0,x1-x0,y1-y0);fs(c,hx('dca263'),8)
    for i in range(1,7):c.move_to(x0+i*88,y0);c.line_to(x0+i*88,y1);col(c,hx('a86c35'),.6);c.set_line_width(4);c.stroke()
    poly(c,[(270,430),(430,430),(452,615),(312,615)]);fs(c,(.95,.97,1),8);c.move_to(350,430);c.line_to(382,615);c.move_to(290,518);c.line_to(441,518);col(c,(1,1,1));c.set_line_width(9);c.stroke()
    for q,(X,Y) in((-1,(262,415)),(1,(440,415))):poly(c,[(X-20,Y),(X+22,Y),(X+46-8*(q>0),Y+230),(X+6-8*(q>0),Y+230)]);fs(c,hx('f39a4b'),6)
    fogpic(c,545,520,.6);rug(c,540,1080,250,105);tree(c,740,880,.78,t)
    for i,(x,w,h,a,b,r) in enumerate(GF):gift(c,(640,815,720)[i],(905,915,925)[i],w*.72,h*.66,a,b,r,bw=.9)
    if par:
        mom(c,300,930,.42,((-60,-350),(60,-350)),look=(0,-1),wide=.7,mouth=.3) if 0 else person(c,302,945,.56,MUM,0,0,[(-34,-318),(34,-318)],h=dict(look=(.1,-1),wide=.8,mouth=.4,brow=.7));dad(c,425,925,.60,t,[(-98,-152),(98,-152)],look=(.1,-1),wide=.7,mouth=.25,brow=.7)
    if catl:cat(c,770,1130,.50,t,(0,-1),1,.8)
    if mini:
        gift(c,540,1205,165,105,VIO,VI2,lid=0,bw=0,lt=.9);c.rectangle(462,1086,156,22);fs(c,hx('ffe9a0'),6)
    if girl:girl(c)
    c.rectangle(OX,OY,OW,OH);g=C.LinearGradient(OX,OY,OX+OW,OY+OH);g.add_color_stop_rgba(0,1,1,.8,.22);g.add_color_stop_rgba(.5,0,0,.1,0);g.add_color_stop_rgba(1,.1,0,.25,.34);c.set_source(g);c.fill();c.restore()
    if lidk>0:
        c.save();c.translate((1-lidk)*1150,-(1-lidk)*260);c.rotate((1-lidk)*.25);rr(c,OX-66,OY-66,OW+132,OH+132,28);fs(c,VIO,13)
        for i in range(5):
            for j in range(6):star_(c,150+i*195,400+j*185,20,VI3,0)
        c.rectangle(475,OY-66,130,OH+132);fs(c,GO,9);c.rectangle(OX-66,790,OW+132,130);fs(c,GO,9);bow(c,540,850,2.3);c.restore()
def tiny(c,t,s=.98,y=1120,hold=1,**h):
    def ov(c):
        if hold:
            for w,k in((0,VIO),):rr(c,-120,-196,240,52,8);fs(c,VIO,8);c.rectangle(-17,-196,34,52);fs(c,GO,5)
            for q in(-1,1):el(c,q*112,-168,22,22);fs(c,JA['sk'])
    janka(c,540,y,s,t,[(-112,-168),(112,-168)] if hold else [(-112,-190),(112,-190)],over=ov,**h)
def light_(c,a):
    if a>0:dim(c,(1,.95,.75),a)
def sK(c,t,u):
    g=ss(u,T['n11']-S0['K']+D['n11'][0]*.80,T['n11']-S0['K']+D['n11'][0]*.88);cam(c,lerp(.98,1.12,ss(u,.2,5)),540,860);inbox(c,t,lambda c:tiny(c,t,look=(0,lerp(.95,-1,g)),wide=.7*g,mouth=.25*g,smile=.5*(1-g)));light_(c,.95*(1-ss(u,0,.75)))
def sKb(c,t,u):
    p=ss(u,0,2.6);cam(c,lerp(1.35,1.75,p),540,lerp(880,830,p));inbox(c,t,lambda c:tiny(c,t,look=(0,-1),wide=.8,mouth=.2,brow=.7));a=ss(u,D['n12'][0]*.0,.3)
def sL(c,t,u):
    j=5*sin(t*60);cam(c,2.0+.1*u,540,790,j,0);inbox(c,t,lambda c:tiny(c,t,look=(0,-1),lid=0,wide=1,mouth=.25+.75*talk('x1',t),brow=1,hold=1));spot(c,540,900,430,1000,(.15,0,.25),.6)
def sM(c,t,u):
    a=T['n13']-S0['M'];q=ss(u,a+1.9,a+2.4);cam(c,1.02+.05*ss(u,0,5),540,900);flat(c,t,box=0,trx=930,small=0);dim(c,(.1,.05,.25),.25)
    glow(c,470,1420,800,(1,.85,.45),.55);janka(c,450,1640,1.9,t,[(-110,-190),(170,-232)],legs=0,ang=.28*q,look=(lerp(0,.8,q),.9),wide=.55+.3*q,mouth=.25,brow=.8)
    gift(c,400,1700,620,330,VIO,VI2,bw=0,lt=.55);c.rectangle(66,1300,668,60);fs(c,hx('ffe9a0'),8);label(c,800,1150,1.45,.04*sin(t*2),1);el(c,798,1160,38,36);fs(c,JA['sk'],8)
    c.save();c.identity_matrix();spot(c,540,950,560,1200,(.1,.02,.2),.55);c.restore()
def sMb(c,t,u):
    p=ss(u,0,1.9);cam(c,lerp(1.2,1.34,p),540,900);inbox(c,t,lambda c:tiny(c,t,look=(0,-1),wide=.8,mouth=.2,brow=.9));a=ss(u,.05,.45);label(c,lerp(1300,752,a),500,1.5,-.12+.03*sin(t*2),1);spot(c,540,880,430,1050,(.15,0,.25),.5)
# ---- the ceiling opens. room seen from the front, wall top at y=WT
WT=800
def giant(c,t,x,y,R,**h):
    s=R/100;c.save();c.translate(x,y+388*s);c.scale(s,s);person(c,0,0,1,JA,0,0,[(-120,-150),(120,-150)],h={**dict(lid=blink(t+.2)),**h},legs=0,over=pj);c.restore()
def beyond(c,t,k=1,up=0):
    vgrad(c,-300,-500,1700,2600,[(0,hx('fff0c4')),(1,hx('ffcf8a'))])
    for i in range(20):c.rectangle(-300+i*150,-500,60,2600);col(c,(1,1,1),.25);c.fill()
    q=random.Random(4)
    for i in range(16):glow(c,q.uniform(-40,1120),q.uniform(-60,700),q.uniform(60,150),[(1,.5,.4),(.5,.9,.6),(1,.9,.5),(.6,.8,1)][i%4],.55+.25*sin(t*2+i))
    if up>0:vgrad(c,-300,-500,1700,1200,[(0,(1,1,1,.95*up)),(1,(1,1,.9,0))])
def slab(c,th,t,k=0):
    """ceiling = lid, hinged at the left"""
    c.save();c.translate(-60,WT);c.rotate(-th);c.rectangle(-300,-130,1560,130);fs(c,VIO,11);c.rectangle(-300,-34,1560,34);fs(c,hx('f4f7f2'),8)
    for i in range(9):star_(c,-60+i*140,-82,18,VI3,0)
    c.rectangle(610,-130,110,96);fs(c,GO,8);c.move_to(300,0);c.line_to(300,90);col(c,INK);c.set_line_width(8);c.stroke();c.translate(300,80);c.rotate(th*.9+.08*sin(t*5)*cl(th*8));poly(c,[(-44,0),(44,0),(94,80),(-94,80)]);fs(c,hx('f39a4b'),8);el(c,0,84,26,18);fs(c,hx('fff2b0'),5);c.restore()
def fingers(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for i in range(4):rr(c,-124+i*62,-58+[10,0,2,14][i],58,150-[10,0,2,24][i],29);fs(c,JA['sk'],9);rr(c,-111+i*62,46-[0,0,0,10][i],32,34,13);fs(c,hx('ffe3d0'),5)
    c.restore()
def wall(c,t,l=0):
    c.save();c.rectangle(-300,WT,1700,1500);c.clip();c.translate(0,130);deco(c,t);fogpic(c,470,820,.8) if 0 else None;tree(c,850,1080,.62,t) if 0 else None;rug(c,480,1400,560,120);c.restore();c.rectangle(-300,WT-14,1700,30);fs(c,(1,1,1),8)
def beam(c,a):
    if a>0:c.save();poly(c,[(-100,WT),(1180,WT),(1300,2000),(-250,2000)]);g=C.LinearGradient(0,WT,0,1800);g.add_color_stop_rgba(0,1,.92,.6,.75*a);g.add_color_stop_rgba(1,1,.92,.6,0);c.set_source(g);c.fill();c.restore()
def openroof(c,t,th,face=None,jan=None,l=0,up=0):
    o=cl(th/.42);beyond(c,t,1,up)
    if face:giant(c,t,600,lerp(980,590,o),285,**face)
    slab(c,th,t)
    if th>.03 and face:fingers(c,-60+1090*cos(th),WT-1090*sin(th)-66,1.05,-th)
    wall(c,t);dim(c,(.10,.06,.28),.30*(1-o));beam(c,o)
    if jan:jan(c)
def low(c,t,**h):gift(c,820,1520,250,150,VIO,VI2,bw=0,lt=.8*h.pop('lt',1));c.rectangle(691,1361,258,24);fs(c,hx('ffe9a0') if h.pop('op',1) else VIO,7);janka(c,430,1640,1.35,t,h.pop('hands',[(-112,-190),(112,-190)]),legs=0,**h)
def sNn(c,t,u):
    a=T['n15']-S0['Nn'];cr=ss(u,a+.7,a+1.2);b=E_['n15']-S0['Nn'];th=.05*cr+.42*ss(u,b+.05,b+1.7);j=(ss(u,a+.9,a+1.)*(1-ss(u,b+1.6,b+2)))*7;cam(c,1.03,540,900,j*sin(t*47),j*sin(t*59));l=ss(u,a+.5,a+.9)
    openroof(c,t,th,dict(look=(-.35,1),wide=.7,mouth=.25,brow=.3) if th>.02 else None,lambda c:low(c,t,look=(lerp(.7,.3,l),lerp(.8,-1,l)),lid=0,wide=.4+.6*l,mouth=.2+.4*l,brow=.8));dust(c,t,WT,1500,-20,1100,cr,60)
def sO(c,t,u):
    m=T['n16']-S0['O'];p=ss(u,m-.1,m+1.9);cam(c,1.05+.04*u/6,540,900);vgrad(c,-300,-300,1700,1700,[(0,hx('fff1c8')),(1,hx('d9f1ea'))]);deco(c,t,1);rug(c,480,1500,560,130);beam(c,.0);poly(c,[(100,-200),(1100,-200),(1300,2000),(-200,2000)]);col(c,(1,.93,.62),.38);c.fill()
    e=ss(u,E_['n16']-S0['O']-.75,E_['n16']-S0['O']-.4);janka(c,540,1610,1.75,t,[(-98,-170),(98,-170)],legs=0,mouth=talk('k2',t),look=(0,lerp(.95,-1,e)),wide=.2+.4*e,smile=.7*(1-e),brow=.8,tilt=.05*(1-e))
    gift(c,540,1560,480,250,VIO,VI2,bw=0,lt=.7*(1-p));y=lerp(1215,1312,p);c.rectangle(290,1290,500,24);fs(c,hx('ffe9a0'),7);rr(c,280,y-60,520,64,9);fs(c,VIO,9);c.rectangle(505,y-60,70,64);fs(c,GO,7)
    for q in(-1,1):X=540+q*262;limb(c,[(540+q*108,1150),(540+q*270,1180),(X,y-26)],58,JA['td'] if q>0 else JA['top'],ow=8);el(c,X,y-24,36,36);fs(c,JA['sk'],8)
def sP(c,t,u):
    a=T['n17']-S0['P']+D['n17'][0]*.58;q=ss(u,a,a+.55);w=ss(u,a+.5,a+1.7);cam(c,1.0+.05*ss(u,0,5),540,900,3*sin(t*50)*w*(1-ss(u,a+2,a+3)));beyond(c,t,1,w);giant(c,t,540,800,370,look=(0,lerp(1,-1,q)),wide=lerp(.3,1,q),mouth=lerp(0,.35,q),brow=lerp(.4,.9,q),smile=.3*(1-q),tilt=.05*sin(t*1.2)*(1-q))
    # her own ceiling opens too
    if w>0:
        c.save();poly(c,[(-200,-200),(1300,-200),(900,1700),(180,1700)]);col(c,(1,1,.85),.34*w);c.fill();c.restore();c.save();c.translate(-60,250);c.rotate(-.22*w);c.rectangle(-300,-420,1700,400);fs(c,VIO,12);c.rectangle(-300,-60,1700,44);fs(c,hx('f4f7f2'),8);c.restore();dust(c,t,100,1500,0,1080,w,60)
    c.rectangle(-300,1330,1700,900);fs(c,VIO,12);c.rectangle(-300,1330,1700,46);fs(c,hx('f4f7f2'),9)
    for i in range(9):star_(c,40+i*140,1460+60*(i%2),22,VI3,0)
    for q_ in(-1,1):fingers(c,540+q_*350,1345,1.15)
def sQ(c,t,u):
    a=T['n18']-S0['Q'];p=ss(u,a+.2,a+D['n18'][0]);th=.47*(1-p);d=ss(u,a+D['n18'][0]+.1,a+D['n18'][0]+.4);cam(c,1.03+.05*ss(u,0,3),540,900,*shk(u,a+D['n18'][0],.4,9));openroof(c,t,max(th,0),dict(look=(-.35,1),smile=1,wide=.1,mouth=0,brow=.3),lambda c:low(c,t,op=0,lt=0,look=(.3,-1+.8*d),wide=.7*(1-d),mouth=.15*(1-d),smile=.9*d,brow=.6,lid=max(blink(t),.0)))
    if u>a+D['n18'][0]:dust(c,t,WT,1300,0,1080,.8,40)
def sR(c,t,u):
    a=T['n19']-S0['R']+D['n19'][0]*.62;W4=[ss(u,a+i*.28,a+i*.28+.35) for i in range(4)];cam(c,1.16-.14*ss(u,0,5.5),555,980);pile(c,t,0,1,1,(W4[1],W4[2],W4[3],W4[0]));cat(c,930,1420,1.0,t,(-1,-.1),0,.3);spot(c,560,1050,560,1250,(.02,.02,.12),.5)
def sS(c,t,u):
    e=E_['k3']-S0['S'];q=ss(u,e+.9,e+3.);cam(c,1.1+.04*ss(u,0,4),540,870,0,70);inbox(c,t,lambda c:tiny(c,t,hold=0,s=1.12,y=1130,look=(0,-.55),wide=.45,mouth=talk('k3',t),smile=.4,brow=.7),lidk=.34*q,mini=0)
    if u>e+.1:
        c.save();c.identity_matrix();v=back(u,e+.1,e+.4);c.translate(520,300);c.scale(v,v);rr(c,-440,-105,880,205,30);fs(c,hx('d9486f'),9);txt(c,"Iratkozz fel,",0,-15,72,(1,.9,.45),'Poppins',ow=12);txt(c,"naponta három új történet!",0,65,54,(1,1,1),'Poppins',ow=12);c.restore()
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"Az eggyel több ajándékot/SOHA ne bontsd ki!",'n2':"Homályváron ezt/minden gyerek tudja.",'n3':"Janka karácsony reggel|arra ébredt,/hogy megremeg a ház.",
'p1':"– Semmi baj!|Csak a hó csúszott le/a tetőről.",'n4':"Hárman laktak ott.|A fa alatt mégis/NÉGY doboz állt.",'n5':"A negyediken/nem volt név.",'n6':"Janka fölemelte,/és jól megrázta.|Odabent valaki/felsikított.",
'n7':"A macska fújni kezdett.|De nem a dobozra.|A plafonra.",'n8':"Aztán kopogtak.|Belülről.|Háromszor.",'n9':"És a címkén lassan/megjelent egy név.|Janka.",'k1':"– Valaki bent maradt!|Ki kell engednem!",'n10':"És meghúzta a masnit.",
'n11':"A dobozban egy szoba volt.|Pici fa, pici macska,|pici kislány.",'n12':"Ugyanaz a copf.|Ugyanaz a pizsama.",'x1':"– Csukd vissza!|Kérlek, csukd vissza!",'n13':"Janka ekkor értette meg/a címkét.|Nem az állt rajta,/hogy kié a doboz.",'n14':"Hanem az,/hogy ki van benne.",
'n15':"És a feje fölött/megreccsent a plafon.",'k2':"– Ne félj!/Nem bántalak.",'n16':"Janka óvatosan visszatette/a kis fedelet.|És várt.",'n17':"Az óriás kislány/sokáig nézte.|Aztán ő is fölnézett.",'n18':"És a plafon/lassan visszacsukódott.",
'n19':"Az eggyel több ajándékot/soha ne bontsd ki!|Mert LAKNAK benne.",'k3':"– És te?|Te visszacsuknád?"}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        if not a-.03<=t<a+d+.4:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else a+d+.4
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'k':(1,.86,.3),'p':(.72,.93,1),'x':(1,.72,.82)}.get(k[0],(1,1,1));z=72;m=max(map(len,p));z=min(72,72*25/max(m,25))
                c.save();c.translate(540,1500);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.22+z*.35,z,kk,'Poppins',ow=20)
                c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.40*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)

def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in('Ca',) else 1,(e-t)/.25 if n in('Q','S') else 1,(e-t)/.12 if n in('B',) else 1)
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
