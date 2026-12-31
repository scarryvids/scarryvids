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
def fog_(c,t,y,a,n=6,seed=0):
    for i in range(n):x=(i*260+t*26*(1+.3*(i%3))+seed*90)%1600-260;glow(c,x,y+34*sin(i*2.1+t*.4),330,(1,1,1),a)
def dust(c,t,y0,y1,x0,x1,a,n=26,seed=1):
    q=random.Random(seed)
    for i in range(n):y=(q.uniform(0,y1-y0)+t*q.uniform(90,200))%(y1-y0);r=q.uniform(2,6);el(c,q.uniform(x0,x1)+8*sin(t+i),y0+y,r,r);col(c,(1,1,1),a*(1-y/(y1-y0)));c.fill()
Zt=lambda k,f:T[k]+D[k][0]*f
MA=ST('f3c19a','dd9b72','6b3d22','94603a','spiky','4f8a86','3a6b69','3a3f5c','5a3a2a')
LI=ST('f9d3b4','e8ab88','e0a640','f3c869','bob','8f6cc0','7050a0','f3efe6','b5382f',skirt=hx('7050a0'))
OL=ST('ecbd98','cc9570','e2ded8','ffffff','part','5b6b3c','44512c','2f3428','2a211c',collar=1)
MO=ST('f3c19a','dd9b72','7a4a28','a56c40','mom','b0547a','8d3f60')
RED,RED2,BR,BR2,BR3,GOL=hx('d8402f'),hx('a92c22'),hx('8a5a34'),hx('6a4226'),hx('b17a48'),hx('e2ab45')
PAPR=hx('f6ead0')
def mitten(c,x,y,s,rot=0,fl=1,k=RED,k2=RED2):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*fl,s)
    c.move_to(34,-10);c.curve_to(70,-40,92,-14,74,14);c.curve_to(62,34,44,44,30,44);c.close_path();fs(c,k2,7)
    c.move_to(-40,50);c.curve_to(-54,-10,-48,-92,0,-92);c.curve_to(48,-92,54,-10,40,50);c.close_path();fs(c,k,7);star_(c,0,-28,26,(1,1,1),0)
    rr(c,-50,42,100,40,14);fs(c,(1,.97,.9),7)
    for i in range(4):c.move_to(-30+i*20,50);c.line_to(-30+i*20,74);col(c,INK,.3);c.set_line_width(4);c.stroke()
    c.restore()
def ltag(c,x,y,s,a,b='',rot=0,fade=1,st=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if st:c.move_to(0,-4);c.curve_to(-14,-50,12,-80,0,-120);col(c,INK);c.set_line_width(11);c.stroke_preserve();col(c,hx('e9dcc0'));c.set_line_width(5);c.stroke()
    poly(c,[(-34,-26),(34,-26),(104,26),(104,176),(-104,176),(-104,26)]);fs(c,hx('ecd6a4'),7);el(c,0,2,13,13);fs(c,hx('6a4226'),5)
    col(c,INK,.25);c.set_line_width(3)
    for yy_ in(92,156):c.move_to(-86,yy_);c.line_to(86,yy_);c.stroke()
    if a:txt(c,a,0,82,46,(*hx('4a2a18'),),'Comic Relief')
    if b:txt(c,b,0,146,60 if len(b)<5 else 46,tuple(lerp(q,p,fade) for q,p in zip(hx('ecd6a4'),hx('b5281f'))),'Comic Relief')
    c.restore()
def item(c,i,x,y,s,q):
    c.save();c.translate(x,y);c.scale(s,s);k=[hx(z) for z in('b5553a','3f7f86','d09a3c','7a5a94','5d7c45','c9738a')][q.randrange(6)]
    if i==0:
        rr(c,-30,-122,60,30,10);col(c,INK);c.set_line_width(13);c.stroke();rr(c,-82,-104,164,104,14);fs(c,k,7)
        for d in(-46,46):c.rectangle(d-8,-104,16,104);fs(c,hx('e8cf9a'),5)
    elif i==1:
        c.save();c.rotate(.12);c.move_to(0,0);c.line_to(0,-150);col(c,INK);c.set_line_width(10);c.stroke();poly(c,[(0,-30),(-24,-140),(0,-160),(24,-140)]);fs(c,k,6);c.restore()
        c.save();c.translate(44,0);c.rotate(-.1);c.move_to(0,0);c.line_to(0,-150);col(c,INK);c.set_line_width(10);c.stroke();poly(c,[(0,-24),(-22,-134),(0,-156),(22,-134)]);fs(c,hx('3b4a6a'),6);c.restore()
    elif i==2:el(c,0,-10,74,14);fs(c,k,6);c.move_to(-44,-14);c.curve_to(-44,-92,44,-92,44,-14);c.close_path();fs(c,k,6);c.rectangle(-44,-34,88,16);fs(c,INK,0)
    elif i==3:
        b=hx('b98050');el(c,0,-38,42,40);fs(c,b,6)
        for d in(-1,1):el(c,d*32,-120,16,16);fs(c,b,6);el(c,d*34,-10,18,14);fs(c,b,6)
        el(c,0,-94,40,36);fs(c,b,6);el(c,0,-82,17,13);fs(c,hx('ecd0a0'),0)
        for d in(-1,1):el(c,d*14,-100,4.5,6);col(c,INK);c.fill()
    elif i==4:
        el(c,0,-52,50,50);fs(c,hx('f4ead2'),9);c.move_to(0,-86);c.line_to(0,-52);c.line_to(22,-40);col(c,INK);c.set_line_width(6);c.stroke();[ (el(c,d*30,-2,9,9),fs(c,INK,0)) for d in(-1,1)]
    elif i==5:
        for d in(-34,34):poly(c,[(d-22,-96),(d+16,-96),(d+16,-34),(d+36,-22),(d+36,0),(d-22,0)]);fs(c,k,6);c.rectangle(d-24,-104,42,18);fs(c,hx('e8cf9a'),5)
    elif i==6:
        for j in range(4):c.rectangle(-60+(j%2)*8,-26*(j+1),120,26);fs(c,[k,hx('e8cf9a'),hx('3f7f86'),hx('b5553a')][j],6)
    elif i==7:el(c,0,-44,44,44);fs(c,k,6);c.move_to(-44,-44);c.curve_to(-14,-64,14,-64,44,-44);c.move_to(0,-88);c.curve_to(-20,-60,-20,-28,0,0);col(c,(1,1,1),.8);c.set_line_width(7);c.stroke()
    elif i==8:bow(c,0,-96,.55);c.rectangle(-54,-92,108,92);fs(c,VIO,6);c.rectangle(-9,-92,18,92);fs(c,GO,4);bow(c,0,-94,.55)
    elif i==9:
        c.rectangle(-70,-110,140,110);fs(c,hx('a56a3c'),7);c.rectangle(-56,-96,112,82);fs(c,hx('8fae9b'),4)
        for a in range(3):
            for b in range(6):el(c,-44+b*18,-76+a*24,7,8);col(c,INK if (a,b)==(0,5) else hx('f3c19a'));c.fill()
    if i!=9 and i!=8 and q.random()<.5:c.move_to(20,-50);c.line_to(40,-28);col(c,(1,1,1),.8);c.set_line_width(3);c.stroke();c.rectangle(28,-30,28,36);fs(c,hx('ecd6a4'),4)
    c.restore()
SH=(420,650,880,1110)
def shelves(c,t,empty=0,holes=(),x0=-190,x1=1270):
    k=hx('4d3320')
    for r,y in enumerate(SH):
        c.rectangle(x0,y-196,x1-x0,196);g=C.LinearGradient(0,y-196,0,y);g.add_color_stop_rgb(0,*hx('181d12'));g.add_color_stop_rgb(1,*hx('323a24'));c.set_source(g);c.fill()
        q=random.Random(r*7+3);x=x0+95;n=0
        while x<x1-60:
            i=q.choice([0,0,1,2,3,4,5,6,7]);x_=x
            if (r,n)==(0,6):i=8
            if (r,n)==(1,2):i=9
            sc_=q.uniform(.92,1.12)
            if not empty and not any(rr_==r and a<x_<b for rr_,a,b in holes):item(c,i,x_,y,sc_,q)
            else:q.randrange(6);(q.random() if i not in(8,9) else 0)
            x+=170 if i in(0,2) else 146;n+=1
        c.rectangle(x0,y,x1-x0,24);fs(c,BR2,7)
    for x in(x0,230-0,850,x1):c.rectangle(x-13,180,26,1300);fs(c,k,7)
def lampc(c,t,x=540,y=250,a=1,sw=.03):
    c.save();c.translate(x,-120);c.rotate(sw*sin(t*1.3));c.move_to(0,0);c.line_to(0,y+60);col(c,INK);c.set_line_width(9);c.stroke();poly(c,[(-34,y+50),(34,y+50),(112,y+132),(-112,y+132)]);fs(c,hx('3f6b52'),9);el(c,0,y+136,40,22);fs(c,hx('fff0b8') if a else hx('6b7068'),6)
    if a:glow(c,0,y+150,260,(1,.88,.5),.7*a);poly(c,[(-105,y+140),(105,y+140),(620,y+1500),(-620,y+1500)]);g=C.LinearGradient(0,y+140,0,y+1400);g.add_color_stop_rgba(0,1,.85,.5,.26*a);g.add_color_stop_rgba(1,1,.85,.5,0);c.set_source(g);c.fill()
    c.restore()
def depot(c,t,lamp=1,empty=0,holes=(),sign=1):
    vgrad(c,-400,-400,1900,2700,[(0,hx('59663c')),(.5,hx('47522f')),(1,hx('343d24'))]);shelves(c,t,empty,holes)
    if sign:
        rr(c,150,60,780,130,14);fs(c,hx('2f4a35'),10);rr(c,166,76,748,98,8);col(c,GOL);c.set_line_width(5);c.stroke();txt(c,"TALÁLT TÁRGYAK",540,150,72,hx('f3d58a'),'Poppins')
    glow(c,540,700,900,(1,.8,.4),.20*lamp);lampc(c,t,a=lamp)
def bell(c,x,y,s,k=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);el(c,0,4,84,14);col(c,(0,0,0),.3);c.fill();rr(c,-76,-18,152,20,8);fs(c,hx('4a3a2c'),6);c.rotate(.05*k*sin(t*60));c.move_to(-64,-18);c.curve_to(-62,-100,62,-100,64,-18);c.close_path();fs(c,GOL,7);c.move_to(-40,-34);c.curve_to(-38,-62,-22,-72,-10,-74);col(c,(1,.96,.8));c.set_line_width(8);c.stroke();rr(c,-9,-98+8*k,18,24,5);fs(c,hx('c98f30'),5);c.restore()
    if k>.1:burst(c,x,y-70*s,92*s,k)
def counter(c,y=1180,t=0,bl=1,pl=1,k=0,bx=905):
    c.rectangle(-400,y+50,1900,1500);fs(c,BR,9)
    for i in range(8):rr(c,-330+i*250,y+110,210,700,10);fs(c,hx('7c4f2d'),6)
    c.rectangle(-400,y,1900,58);fs(c,BR3,9);c.move_to(-400,y+18);c.line_to(1500,y+18);col(c,(1,.9,.7),.35);c.set_line_width(6);c.stroke()
    if pl:rr(c,300,y+92,480,88,10);fs(c,hx('2f4a35'),7);txt(c,"Homályvár állomás",540,y+152,44,hx('f3d58a'),'Comic Relief')
    if bl:bell(c,bx,y+14,1,k,t)
def marci(c,x,y,s,t,hands=None,over=None,legs=0,walk=0,bk=0,scarf=1,**h):
    def ov(c):
        if scarf:rr(c,-72,-308,144,42,18);fs(c,hx('e8c04a'),7);bk or (rr(c,24,-280,38,110,10),fs(c,hx('e8c04a'),7))
        if over:over(c)
    person(c,x,y,s,MA,t,walk,hands,bk=bk,h={**dict(lid=blink(t)),**h},legs=legs,over=ov)
def lili(c,x,y,s,t,hands=None,over=None,legs=0,walk=0,tg=1,bk=0,**h):
    o=sin(h.get('ang',0))*30
    def ov(c):
        if not bk:
            star_(c,60+o,-446,22,hx('e8503f'),5)
            rr(c,-50,-294,100,26,12);fs(c,(1,1,1),6)
            if tg:ltag(c,0,-218,.62,'1 db','HÚG',.05*sin(t*2.2))
        if over:over(c)
    person(c,x,y,s,LI,t,walk,hands,bk=bk,h={**dict(lid=blink(t+1.1)),**h},legs=legs,over=ov)
def ocap(c,x=0,y=0,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-108,-52);c.curve_to(-150,-150,150,-150,108,-52);c.close_path();fs(c,hx('2f4a35'),8);c.rectangle(-108,-72,216,30);fs(c,hx('b5382f'),7);c.move_to(-98,-42);c.curve_to(-60,-4,60,-4,98,-42);c.close_path();fs(c,hx('1a1c1a'),7);el(c,0,-86,19,19);fs(c,GOL,6);c.restore()
def old(c,x,y,s,t,hands=None,cap=1,over=None,legs=0,tear=0,ptag=0,**h):
    o=sin(h.get('ang',0))*92;m=h.get('mouth',0)
    def ov(c):
        c.save();c.translate(o,-388)
        for q in(-1,1):
            c.move_to(0,38);c.curve_to(q*26,24,q*66,34,q*84,70-m*6);c.curve_to(q*50,72,q*18,60-m*6,0,50-m*4);c.close_path();fs(c,(.96,.95,.93),6)
            c.move_to(q*17,-46);c.curve_to(q*34,-62,q*52,-58,q*66,-44);col(c,INK);c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve();col(c,(.96,.95,.93));c.set_line_width(11);c.stroke()
            c.move_to(q*66,4);c.line_to(q*80,-3);c.move_to(q*66,12);c.line_to(q*82,14);col(c,OL['sd']);c.set_line_width(4);c.stroke()
        if tear>0:
            for q in(-1,1):el(c,q*46,30+44*tear,7,11);fs(c,(.75,.92,1),4)
        c.restore()
        if cap:c.save();c.translate(o*.25,-388-8);ocap(c);c.restore()
        rr(c,-84,-316,168,50,22);fs(c,RED,7);[star_(c,-50+i*50,-291,13,(1,1,1),0) for i in range(3)];rr(c,-70,-280,46,130,12);fs(c,RED,7);[star_(c,-47,-240+i*46,12,(1,1,1),0) for i in range(2)]
        if ptag:ltag(c,58,-196,.5,'1 db',ptag if ptag!=1 else '',.05*sin(t*2),1 if ptag!=1 else 0)
        if over:over(c)
    person(c,x,y,s,OL,t,0,hands,h={**dict(lid=max(.18,blink(t+.6))),**h},legs=legs,over=ov)
def arm(c,a,b,d,k,sk,w=54,r=34):limb(c,[a,b,d],w,k,ow=8);el(c,*d,r,r*1.04);fs(c,sk,8)
def sheet(c,x,y,s,rot=0,names=(),big=0,glowt=0,row=1):
    """names: list of (text, progress)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-248,-318,496,640,8);col(c,(0,0,0),.25);c.fill();rr(c,-260,-330,520,660,8);fs(c,PAPR,8);txt(c,"ÁTVÉTEL",0,-250,60,hx('4a2a18'),'Poppins')
    c.move_to(-200,-222);c.line_to(200,-222);col(c,hx('4a2a18'));c.set_line_width(6);c.stroke()
    if big>0:
        for i,l in enumerate(("Egy testvérért","egy testvér.")):txt(c,l,0,-130+i*76,66,tuple(lerp(p,q,big) for p,q in zip(PAPR,hx('b5281f'))),'Comic Relief')
    if big<1:
        q=random.Random(5);col(c,INK,.5*(1-big));c.set_line_width(5)
        for i in range(7):
            x=-200
            while x<190:w=q.uniform(12,46);c.move_to(x,-180+i*24);c.line_to(min(x+w,200),-180+i*24);c.stroke();x+=w+12
    n=max(1,row)
    for i in range(n):
        yy_=(120 if n==1 else 40)+i*100;c.move_to(-190,yy_+22);c.line_to(190,yy_+22);col(c,INK,.6);c.set_line_width(4);c.stroke()
        if i<len(names) and names[i][1]>0:c.save();c.rectangle(-200,yy_-80,400*names[i][1],130);c.clip();txt(c,names[i][0],0,yy_+4,74,hx('24408f'),'Comic Relief');c.restore()
    el(c,150,276,38,38);col(c,hx('b5281f'),.75);c.set_line_width(6);c.stroke();c.restore()
def pen(c,x,y,s=1):
    c.save();c.translate(x,y);c.rotate(.6);c.scale(s,s);poly(c,[(0,0),(-13,-34),(13,-34)]);fs(c,GOL,5);c.rectangle(-13,-210,26,176);fs(c,hx('24408f'),6);c.restore()
def station(c,t,dusk=0):
    vgrad(c,-400,-400,1900,2700,[(0,hx('c4a878')),(1,hx('9a7d54'))])
    for x in(250,830):
        def P():c.move_to(x-190,980);c.line_to(x-190,470);c.curve_to(x-190,220,x+190,220,x+190,470);c.line_to(x+190,980);c.close_path()
        P();fs(c,hx('c7d6cf') if not dusk else hx('3b4f63'),11);c.save();P();c.clip();fog_(c,t,820,.7 if not dusk else .25,5,1);snow(c,t,x-190,240,380,740,22,6);c.restore()
        c.move_to(x,290);c.line_to(x,980);c.move_to(x-190,640);c.line_to(x+190,640);col(c,hx('5a3d26'));c.set_line_width(15);c.stroke()
    c.rectangle(-400,980,1900,1300);fs(c,hx('6f7c4c'),9);el(c,540,370,84,84);fs(c,(.98,.96,.9),11);c.move_to(540,316);c.line_to(540,370);c.line_to(578,394);col(c,INK);c.set_line_width(9);c.stroke()
    rr(c,330,150,420,90,10);fs(c,hx('2f5a8a'),8);txt(c,"HOMÁLYVÁR",540,215,54,(1,1,1),'Poppins')
def grp(c,a,f):
    if a>.01:c.push_group();f(c);c.pop_group_to_source();c.paint_with_alpha(a)
def famphoto(c,x,y,s,m=1,l=1,o=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-270,-200,540,400,10);fs(c,GOL,9);c.rectangle(-240,-170,480,340);fs(c,hx('bcdce0'),6);c.save();c.rectangle(-237,-167,474,334);c.clip();c.rectangle(-240,90,480,100);col(c,hx('8fb070'));c.fill()
    def g(c):bust(c,158,-62,54,OL,dict(smile=1));[ (c.move_to(158,-42),c.curve_to(158+q*14,-50,158+q*36,-44,158+q*44,-24),c.curve_to(158+q*20,-24,158+q*8,-30,158,-34),c.close_path(),fs(c,(1,1,1),3)) for q in(-1,1)];rr(c,116,-22,84,24,8);fs(c,RED,4)
    grp(c,o,g);bust(c,10,-50,58,MO,dict(smile=1));grp(c,m,lambda c:bust(c,-140,30,52,MA,dict(smile=1,grin=.3)));grp(c,l,lambda c:bust(c,80,64,46,LI,dict(smile=1)))
    c.restore();poly(c,[(-120,-168),(-40,-168),(-160,168),(-238,168)]);col(c,(1,1,1),.15);c.fill();c.restore()
def coat(c,x,y,k,k2,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-30,0);c.curve_to(-100,40,-96,260,-100,330);c.line_to(100,330);c.curve_to(96,260,100,40,30,0);c.close_path();fs(c,k,8);c.move_to(0,10);c.line_to(0,326);col(c,INK);c.set_line_width(5);c.stroke();c.rectangle(50,60,40,260);col(c,k2,.6);c.fill();c.restore()
def home(c,t,m=1,l=1,o=0,hat=0,ph=1):
    vgrad(c,-400,-400,1900,2000,[(0,hx('f2b98c')),(1,hx('f9d9ae'))])
    for i in range(16):
        for j in range(10):X=-380+i*125+(j%2)*62;Y=-300+j*150;el(c,X,Y,9,17,.5);col(c,hx('d9805a'),.4);c.fill();el(c,X+13,Y+4,9,17,-.5);c.fill()
    c.rectangle(-400,1080,1900,1300);fs(c,hx('a8623c'),9)
    for i in range(1,6):c.move_to(-400,1080+i*i*22+30*i);c.line_to(1500,1080+i*i*22+30*i);col(c,INK,.25);c.set_line_width(5);c.stroke()
    c.rectangle(-400,1050,1900,36);fs(c,(1,.97,.9),7);c.rectangle(-40,520,560,40);fs(c,hx('7a4a2a'),8)
    for i,x in enumerate((50,180,310,440)):
        c.move_to(x,545);c.line_to(x,590);c.curve_to(x,612,x+26,612,x+26,592);col(c,INK);c.set_line_width(17);c.stroke_preserve();col(c,GOL);c.set_line_width(8);c.stroke()
    coat(c,60,600,hx('b0547a'),hx('8d3f60'),.8);coat(c,200,600,hx('4f8a86'),hx('3a6b69'),.55)
    if hat:coat(c,450,600,hx('5b6b3c'),hx('44512c'),.85);rr(c,402,596,96,34,14);fs(c,RED,6);rr(c,408,610,34,120,10);fs(c,RED,6)
    if ph:famphoto(c,790,420,.86,m,l,o,t)
def fogw(c,t,y,a):fog_(c,t,y,a,7,2)
LU=ST('f8d0ad','e6a884','4a2536','75405a','braid','7fd0b4','56a78e','f3efe6','b5382f',tie=hx('ffc24a'))
FUR,FU2,FU3,HON,HO2=hx('8a55c4'),hx('643a9a'),hx('b488e6'),hx('ffc24a'),hx('d99427')
ICE,IC2,IC3=hx('bfe6f2'),hx('86b9d2'),hx('eaf8ff')
WOOD,WO2,WO3=hx('b06a38'),hx('7f4826'),hx('d08d52')
def note(c,x,y,s,k,rot=0,two=0,a=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    def pth():
        for d in((0,46) if two else (0,)):
            c.move_to(d+13,-4);c.line_to(d+13,-78)
        if two:c.move_to(13,-78);c.line_to(59,-78)
        else:c.move_to(13,-78);c.curve_to(20,-54,46,-56,38,-26)
    for w,q in((21,INK),(9,k)):
        pth();c.set_line_cap(C.LINE_CAP_ROUND);col(c,q,a);c.set_line_width(w);c.stroke()
        for d in((0,46) if two else (0,)):el(c,d,0,16+(w-9)*.5,12+(w-9)*.5,-.35);col(c,q,a);c.fill()
    c.restore()
def notes(c,t,x0,y0,x1,y1,bad=0,n=6,a=1,sp=.28,s=1.):
    for i in range(n):
        p=(t*sp+i/n)%1;e=a*min(1,p*6,(1-p)*5);x,y=lerp(x0,x1,p),lerp(y0,y1,p)
        if bad:q=random.Random(i*7+1);x+=q.uniform(-90,90)*p+18*sin(t*5+i*2);y+=q.uniform(-110,70)*p;note(c,x,y,s*q.uniform(.7,1.5),[HON,hx('ff8a5c'),FU3][i%3],q.uniform(-.9,.9)+.25*sin(t*7+i),i%3==1,e)
        else:y+=34*sin(p*9);note(c,x,y,s,IC3,0,i%2,e)
def fpath(c,x,y,a,b,n,am,t=0,seed=0):
    q=random.Random(seed);m=2*n
    for i in range(m):
        r=1+(am*q.uniform(.6,1.4) if i%2 else 0);g=2*pi*i/m+(.03 if i%2 else 0)*sin(t*2+i);(c.move_to if i==0 else c.line_to)(x+a*r*sin(g),y-b*r*cos(g))
    c.close_path()
def farm(c,P,w,t=0,hand=1,open_=1,rot=None):
    """huge shaggy arm along a curve, three soft fingers"""
    A,B,E_1=P;L=[];n=22
    for i in range(n+1):
        u=i/n;x=(1-u)**2*A[0]+2*u*(1-u)*B[0]+u*u*E_1[0];y=(1-u)**2*A[1]+2*u*(1-u)*B[1]+u*u*E_1[1]
        dx=2*(1-u)*(B[0]-A[0])+2*u*(E_1[0]-B[0]);dy=2*(1-u)*(B[1]-A[1])+2*u*(E_1[1]-B[1]);m=math.hypot(dx,dy)+1e-6;L.append((x,y,-dy/m,dx/m,dx/m,dy/m))
    g=lambda i:w*(.5+(.16 if i%2 else 0)+.02*sin(t*3+i))
    pts=[(x+nx*g(i)+tx*(w*.13 if i%2 else 0),y+ny*g(i)+ty*(w*.13 if i%2 else 0)) for i,(x,y,nx,ny,tx,ty) in enumerate(L)]+[(x-nx*g(i)+tx*(w*.13 if i%2 else 0),y-ny*g(i)+ty*(w*.13 if i%2 else 0)) for i,(x,y,nx,ny,tx,ty) in reversed(list(enumerate(L)))]
    poly(c,pts);fs(c,FUR,8)
    for i in range(3,n-1,4):x,y,nx,ny,tx,ty=L[i];c.move_to(x+nx*w*.15,y+ny*w*.15);c.line_to(x+tx*w*.25,y+ty*w*.25);c.line_to(x-nx*w*.2,y-ny*w*.2);col(c,FU2);c.set_line_width(6);c.stroke()
    if hand:
        x,y,nx,ny,tx,ty=L[-1];a=math.atan2(ty,tx) if rot is None else rot;c.save();c.translate(x,y);c.rotate(a);k=w/100
        for q in(-1,0,1):
            c.save();c.rotate(q*(.55*open_+.1));rr(c,30*k,-21*k,82*k,42*k,20*k);fs(c,FUR,8);el(c,108*k,0,13*k,11*k);fs(c,hx('f4e3c0'),5);c.restore()
        fpath(c,6*k,0,58*k,60*k,11,.14,t,3);fs(c,FUR,8);el(c,16*k,0,30*k,34*k);fs(c,FU3,0);c.restore()
def monster(c,x,y,s,t,lid=0,look=(0,0),mouth=0,smile=1,brow=0,feet=1):
    c.save();c.translate(x,y);c.scale(s,s)
    fpath(c,0,-230,215,250,24,.10,t,1);fs(c,FUR,9);el(c,0,-130,125,130);col(c,FU3,.55);c.fill()
    for q in(-1,1):
        c.move_to(q*70,-455);c.curve_to(q*80,-520,q*120,-540,q*150,-530);c.curve_to(q*140,-490,q*130,-460,q*118,-430);c.close_path();fs(c,hx('f4e3c0'),8)
        el(c,q*72,-335,54,58);fs(c,HON,7)
        el(c,q*72+look[0]*20,-335+look[1]*20,27,31);col(c,INK);c.fill();el(c,q*72+look[0]*20-9,-346+look[1]*20,9,9);col(c,(1,1,1));c.fill()
        if lid>0:
            c.save();el(c,q*72,-335,58,62);c.clip();c.rectangle(q*72-70,-400,140,130*lid);col(c,FU2);c.fill();c.restore();c.move_to(q*72-52,-400+130*lid-(0 if lid<.9 else 34));c.curve_to(q*72-20,-372+110*(lid-.6),q*72+20,-372+110*(lid-.6),q*72+52,-400+130*lid-(0 if lid<.9 else 34));col(c,INK);c.set_line_width(7);c.stroke()
        c.move_to(q*30,-412+q*0-14*brow);c.line_to(q*112,-420+16*brow);col(c,FU2);c.set_line_width(17);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    el(c,0,-275,24,16);fs(c,FU2,6)
    if mouth>.08:el(c,0,-222,52,10+34*mouth);fs(c,(.25,.05,.2),7)
    else:c.move_to(-62,-236-8*smile);c.curve_to(-30,-222+20*smile,30,-222+20*smile,62,-236-8*smile);col(c,INK);c.set_line_width(8);c.stroke()
    for q in(-1,1):poly(c,[(q*42-10,-224),(q*42+10,-224),(q*42,-252)]);fs(c,(1,.98,.9),5)
    c.restore()
def eyes(c,x,y,s,t,look=(0,0),lid=0,sh=0,warm=0,a=1):
    x+=sh*5*sin(t*47);y+=sh*3*sin(t*61)
    for q in(-1,1):
        k=HON if warm else IC3;glow(c,x+q*56*s,y,110*s,k,.30*a);el(c,x+q*56*s,y,42*s,46*s*(1-.92*lid));col(c,k,a);c.fill()
        if lid<.8:r=(20 if warm else 12)*s;el(c,x+(q*56+look[0]*20)*s,y+look[1]*20*s,r,r*1.15*(1-lid));col(c,(.03,.03,.09),a);c.fill()
def teeth(c,x,y,s,t,ch=1,w=110):
    g=5*abs(sin(t*26))*ch;c.save();c.translate(x+2*sin(t*50)*ch,y);c.scale(s,s)
    for u in(-1,1):
        for i in range(6):rr(c,-w/2+i*w/6+1,(-19-g if u<0 else 1+g),w/6-2,18,4);col(c,(.85,.93,.97));c.fill()
    c.restore()
def chand(c,x,y,s,rot=0,curl=0,t=0,arm_=None,fl=1):
    """the cold one's hand: long pale fingers"""
    if arm_:limb(c,[arm_,((arm_[0]+x)/2,(arm_[1]+y)/2+30),(x,y)],40*s,IC2,ow=7)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*fl,s)
    for i in range(4):
        a=-.42+i*.27;L=[112,132,128,104][i]*(1-.35*curl)+4*sin(t*3+i);X,Y=(-27+i*18),-24
        k=(X+sin(a)*L*.55,Y-cos(a)*L*.55);e=(X+sin(a+1.7*curl)*L*(1-.2*curl),Y-cos(a+1.7*curl)*L*(1-.2*curl));limb(c,[(X,Y),k,e],17,ICE,ow=6);el(c,*e,5,8,a+1.7*curl);col(c,hx('5b7f9c'));c.fill()
    limb(c,[(26,8),(62,-6),(74,-44+20*curl)],18,ICE,ow=6);el(c,0,0,42,40);fs(c,ICE,7);el(c,0,0,38,36);col(c,ICE);c.fill();c.restore()
def crystal(c,x,y,r,a,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);col(c,(1,1,1),a);c.set_line_width(max(2,r*.12));c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(6):
        c.save();c.rotate(i*pi/3);c.move_to(0,0);c.line_to(0,-r);c.move_to(0,-r*.55);c.line_to(r*.25,-r*.8);c.move_to(0,-r*.55);c.line_to(-r*.25,-r*.8);c.stroke();c.restore()
    c.restore()
def slats(c,x,y,w,h,n,gl=0):
    rr(c,x,y,w,h,8);fs(c,WO2,7)
    for i in range(n):
        yy_=y+14+i*(h-20)/n;hh=(h-20)/n;c.rectangle(x+12,yy_,w-24,hh*.55);col(c,WOOD);c.fill();c.rectangle(x+12,yy_+hh*.55,w-24,hh*.33);col(c,(.04,.02,.09));c.fill()
        if gl:c.rectangle(x+12,yy_+hh*.55,w-24,hh*.33);col(c,HON,gl);c.fill()
def closet(c,t,k=0,op=0,gl=0,tuft=0,x=735,y=420,w=330,h=905,ins=None,ajar=0):
    c.save();c.translate(k*7*sin(t*70),0);c.rectangle(x-22,y-34,w+44,h+40);fs(c,WOOD,9);rr(c,x-40,y-66,w+80,44,10);fs(c,WO3,8);c.rectangle(x,y,w,h);fs(c,(.035,.02,.08),7)
    if ins:c.save();c.rectangle(x+3,y+3,w-6,h-6);c.clip();ins(c);c.restore()
    for q in(0,1):
        ww=w/2*(1-.82*op)*(1-(.28*ajar if q==0 else 0));X=x if q==0 else x+w-ww
        if q==0 and op==0 and ajar==0 or op==0 and ajar==0:X=x+q*w/2
        rr(c,X,y,ww,h,6);fs(c,WO3,8)
        if ww>50:slats(c,X+ww*.14,y+40,ww*.72,h*.46,9,gl);rr(c,X+ww*.14,y+h*.57,ww*.72,h*.37,8);fs(c,WOOD,6)
        kx=X+(ww-20 if q==0 else 20);el(c,kx,y+h*.535,11,11);fs(c,HON,5)
    if tuft:
        X=x+w/2;Y=y+h*.62;poly(c,[(X-4,Y-46),(X+30,Y-52),(X+18,Y-30),(X+52,Y-24),(X+24,Y-8),(X+48,Y+14),(X+12,Y+12),(X+20,Y+42),(X-4,Y+30)]);fs(c,FUR,6)
    c.restore()
def wall(c,t,warm=0):
    vgrad(c,-500,-500,2100,1850,[(0,hx('2b1c55')),(.6,hx('513a8c')),(1,hx('6d4fa8'))])
    for i in range(15):
        for j in range(11):
            X=-460+i*140+(j%2)*70;Y=-420+j*155
            if (i+j)%3:star_(c,X,Y,12,hx('8a6cc6'),0)
            else:el(c,X,Y,17,17);col(c,hx('8a6cc6'));c.fill();el(c,X+8,Y-4,15,15);col(c,hx('47327f'));c.fill()
    c.move_to(-60,150)
    P=[(-60+i*110,190+60*sin(pi*((i%4)/4))) for i in range(12)];c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];col(c,INK);c.set_line_width(6);c.stroke()
    for i,p in enumerate(P):b=.75+.25*sin(t*2+i*1.9);glow(c,p[0],p[1]+16,90+50*warm,HON,(.35+.35*warm)*b);el(c,p[0],p[1]+16,14,18);fs(c,HON,5)
    rr(c,85,330,270,330,12);fs(c,hx('10183f'),11);c.save();c.rectangle(90,335,260,320);c.clip();el(c,270,430,46,46);col(c,hx('fff0bf'));c.fill();glow(c,270,430,190,(1,.94,.7),.5);snow(c,t,90,335,260,320,20,4,.8);c.restore()
    c.move_to(220,330);c.line_to(220,660);c.move_to(85,495);c.line_to(355,495);col(c,hx('d9c5f0'));c.set_line_width(13);c.stroke();rr(c,62,650,316,26,6);fs(c,hx('d9c5f0'),7)
    rr(c,440,360,215,280,8);fs(c,hx('f4e6c0'),8);txt(c,"HOMÁLYVÁR",547,402,31,hx('6a3f90'),'Poppins');fogpic(c,547,528,.88)
    if warm:glow(c,400,700,1100,HON,.28*warm)
FL=1300
def floor(c,y=FL):
    c.rectangle(-500,y,2100,1200);fs(c,hx('5a3350'),9)
    for i in range(1,7):c.move_to(-500,y+i*i*14+30*i);c.line_to(1600,y+i*i*14+30*i);col(c,INK,.35);c.set_line_width(5);c.stroke()
QA,QB=hx('f2b23e'),hx('d08a26')
def quilt(c,lump=0,lift=0,frost=0,t=0,flat_=0,up=0):
    y=1000-up
    def P():
        c.move_to(95,1010);c.curve_to(130,y-55,260,y-75,330,y-62);c.curve_to(410,y-66,430,y-40-150*lump,530,y-20-205*lump-6*lump*sin(t*2));c.curve_to(650,y-10-190*lump,690,y+4-40*lump,712,1020)
        c.line_to(716,1170)
        for i in range(8):X=716-i*77;c.curve_to(X-16,1192,X-60,1192,X-77,1170)
        c.close_path()
    P();fs(c,QA,9);c.save();P();c.clip()
    for i in range(9):
        for j in range(8):
            if (i+j)%2:c.rectangle(90+i*78,700+j*62,78,62);col(c,QB,.55);c.fill()
            else:star_(c,129+i*78,731+j*62,13,hx('fff0c0'),0)
    c.rectangle(0,1130,900,80);col(c,INK,.13);c.fill()
    if frost>0:
        yy_=lerp(1230,y-90-200*lump*0,frost);g=C.LinearGradient(0,yy_-40,0,yy_+110);g.add_color_stop_rgba(0,.80,.94,1,0);g.add_color_stop_rgba(1,.80,.94,1,.9);c.set_source(g);c.rectangle(0,600,900,700);c.fill();q=random.Random(4)
        for i in range(46):
            X=q.uniform(100,710);Y=q.uniform(760,1190);b=cl((Y-yy_)/60)
            if b>0:crystal(c,X,Y,q.uniform(12,30)*b,.95*b,q.uniform(0,1))
    c.restore();P();col(c,INK);c.set_line_width(9);c.stroke()
def bedb(c,t,under=None):
    rr(c,-30,820,74,500,22);fs(c,WO3,9);el(c,8,815,44,44);fs(c,HON,8)
    c.rectangle(30,1130,690,FL-1130+14);col(c,(.025,.015,.07));c.fill()
    if under:c.save();c.rectangle(44,1130,664,FL-1130+14);c.clip();under(c);c.restore()
    for x in(700,):rr(c,x,960,46,360,14);fs(c,WO3,9)
    rr(c,20,1030,700,112,30);fs(c,hx('efe6ff'),9);rr(c,60,870,230,150,56);fs(c,(1,.98,.95),9)
def luca(c,x,y,s,t,hands=None,over=None,legs=0,bk=0,walk=0,**h):
    def ov(c):
        if not bk:el(c,-8,-196,30,30);fs(c,HON,5);el(c,5,-203,25,25);col(c,LU['top']);c.fill()
        if over:over(c)
    person(c,x,y,s,LU,t,walk,hands,bk=bk,h={**dict(lid=blink(t)),**h},legs=legs,over=ov)
def scn(c,t,lu=None,under=None,q={},cl_={},warm=0,bed=1,mid=None):
    wall(c,t,warm);closet(c,t,**cl_);floor(c);c.save();c.translate(0,0);el(c,430,1420,420,70);fs(c,hx('a5407c'),8);el(c,430,1420,340,50);fs(c,hx('f0a0b8'),5);c.restore()
    bedb(c,t,under)
    if mid:mid(c)
    if lu:luca(c,**{**dict(x=330,y=1190,s=1.0,t=t),**lu})
    quilt(c,t=t,**q)
def night(c,a=.35):dim(c,(.02,.02,.16),a)
ZI=ST('f4c7a2','dba07e','2b1d2e','5b3f63','bob','2fa59a','1f7c77','f6ead8','c8483c',skirt=hx('1f7c77'))
NG=ST('f0c7a6','d3a081','d9d6da','ffffff','part','9c3f63','7a2c4b','7a2c4b','4a2438')
COR,COR2=hx('ff6f59'),hx('d14a3c')
L0,L1,L2,L3=hx('1a1440'),hx('3a2d78'),hx('7a63c0'),hx('c9b3f2')
BXA,BXB,BXD=hx('6f52c2'),hx('523a9a'),hx('38305c')
SCF,SC2,GLD=hx('4b3a8f'),hx('362869'),hx('ffd35c')
CRE=hx('fff3d6')
def num(c,t,u,s,x=190,y=420,z=360,a=0,k=None):
    w=back(u,a,a+.22)
    if u>a:c.save();c.identity_matrix();c.translate(x,y);c.scale(w,w);c.rotate(-.06);txt(c,s,0,0,z,k or GLD,'Poppins',ow=30);c.restore()
def orb(c,x,y,r,t,a=1):
    """one year: four seasons turning, twelve beads around"""
    c.save();c.translate(x,y);glow(c,0,0,r*3.0,(1,.86,.45),.75*a);c.save();c.rotate(t*.9)
    for i,k in enumerate(('f7a6c4','ffd23c','e8772e','a9dcff')):
        c.move_to(0,0);c.arc(0,0,r,i*pi/2,(i+1)*pi/2);c.close_path();col(c,hx(k),a);c.fill()
    for i in range(4):
        c.save();c.rotate(i*pi/2+pi/4);c.translate(r*.55,0);c.rotate(-t*.9-i*pi/2-pi/4);q=r/100
        if i==0:
            for j in range(5):el(c,13*q*cos(j*1.257),13*q*sin(j*1.257),10*q,10*q);col(c,(1,1,1),a);c.fill()
            el(c,0,0,7*q,7*q);col(c,hx('ffd23c'));c.fill()
        if i==1:
            for j in range(8):c.move_to(0,0);c.line_to(27*q*cos(j*pi/4+t),27*q*sin(j*pi/4+t));
            col(c,(1,1,1),a);c.set_line_width(6*q);c.stroke();el(c,0,0,14*q,14*q);c.fill()
        if i==2:c.move_to(0,-26*q);c.curve_to(26*q,-8*q,16*q,20*q,0,24*q);c.curve_to(-16*q,20*q,-26*q,-8*q,0,-26*q);col(c,hx('8c2f1c'),a);c.fill()
        if i==3:crystal(c,0,0,26*q,a)
        c.restore()
    c.restore();el(c,0,0,r,r);col(c,INK,a);c.set_line_width(max(3,r*.07));c.stroke()
    el(c,-r*.36,-r*.45,r*.26,r*.15,-.6);col(c,(1,1,1),.75*a);c.fill()
    for i in range(12):b=i*pi/6-t*.6;el(c,r*1.3*cos(b),r*1.3*sin(b)*.96,r*.075,r*.075);col(c,(1,.95,.7),a);c.fill()
    c.restore()
def ybox(c,x,y,s,t,n=1,op=1,lit=1,name=None,rise=1,ph=0,emp=0):
    """x,y bottom centre; w 240 h 170; op lid opening; n orbs rising out"""
    c.save();c.translate(x,y);c.scale(s,s);A,B=(BXA,BXB) if lit>.5 else (BXD,hx('272142'))
    el(c,0,3,150,18);col(c,(0,0,0),.28);c.fill()
    if op>.02:
        h=95*op;poly(c,[(-120,-170),(120,-170),(104,-170-h),(-104,-170-h)]);fs(c,B,8);poly(c,[(-96,-178),(96,-178),(86,-162-h),(-86,-162-h)]);col(c,hx('ffe08a') if lit>.5 else hx('1b1630'));c.fill()
        el(c,0,-170,112,20*op+4);fs(c,hx('fff0b0') if lit>.5 else (.03,.02,.07),6)
        if lit>.01:
            c.save();poly(c,[(-108,-170),(108,-170),(230,-620),(-230,-620)]);g=C.LinearGradient(0,-170,0,-620);g.add_color_stop_rgba(0,1,.9,.5,.65*lit*op);g.add_color_stop_rgba(1,1,.9,.5,0);c.set_source(g);c.fill();c.restore()
        if emp:web(c,-104,-262,.42);web(c,104,-262,.36,-1,1)
        for i in range(n):
            X=0 if n==1 else (i-.5)*150*rise;orb(c,X+6*sin(t*1.7+i*3),-170-(120+70*(i%2 if n>1 else 0))*rise-10*sin(t*2.3+i*2),58,t+i*1.3,min(1,rise*1.5))
    c.rectangle(-120,-170,240,170);fs(c,A,8);c.rectangle(52,-166,64,162);col(c,B,.8);c.fill()
    for q in(-1,1):c.rectangle(q*104-13,-170,26,170);fs(c,GO if lit>.5 else hx('6d6450'),5)
    if op<=.02:
        rr(c,-130,-206,260,44,8);fs(c,A,8);c.rectangle(-130,-184,260,8);col(c,GO if lit>.5 else hx('6d6450'));c.fill()
        if lit>.5:glow(c,0,-172,230,(1,.85,.4),.55*lit)
    if name:rr(c,-78,-122,156,64,10);fs(c,CRE if lit>.5 else hx('8f88a0'),6);txt(c,name,0,-76,42,hx('3a2d78'),'Comic Relief')
    else:star_(c,0,-84,38,GLD if lit>.5 else hx('6d6450'),6)
    c.restore()
def jolly(c,x,y,R,s,m,rot=0):
    """really laughing child: arched eyes, wide open mouth (no teeth row)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(R/100,R/100)
    for q in(-1,1):
        el(c,q*39,4,33,40);col(c,s['sk']);c.fill();c.move_to(q*39-25,12);c.curve_to(q*39-14,-22,q*39+14,-22,q*39+25,12);col(c,INK);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();el(c,q*62,36,20,13);col(c,(.95,.4,.35),.45);c.fill()
    d=26+26*m
    def P():c.move_to(-44,36);c.curve_to(-20,42,20,42,44,36);c.curve_to(42,36+d*1.35,-42,36+d*1.35,-44,36);c.close_path()
    P();fs(c,(.38,.06,.1),7);c.save();P();c.clip();el(c,0,40+d*1.05,26,16);col(c,(.93,.42,.45));c.fill();c.restore();c.restore()
def scarf(c,o):
    c.save();c.translate(0,-388);i=o*.35
    c.move_to(-14,112);c.curve_to(-80,104,-128,60,-122,-20);c.curve_to(-122,-110,-74,-142,0,-142);c.curve_to(74,-142,122,-110,122,-20);c.curve_to(128,60,80,104,14,112)
    c.curve_to(70,84,96,50,93,-10);c.curve_to(84+i,-62,40+i,-86,i,-86);c.curve_to(-40+i,-86,-84+i,-62,-93,-10);c.curve_to(-96,50,-70,84,-14,112);c.close_path();fs(c,SCF,8)
    for x,y,r in((-104,-10,11),(-92,-72,13),(-48,-112,13),(4,-116,14),(54,-110,13),(95,-68,13),(106,-6,11),(-98,42,9),(98,42,9)):star_(c,x,y,r,GLD,0)
    for q in(-1,1):c.move_to(0,108);c.line_to(q*44,146);c.line_to(q*18,156);c.close_path();fs(c,SCF,6)
    el(c,0,110,15,13);fs(c,SC2,6);c.restore()
def nagyi(c,x,y,s,t,hands=None,over=None,skirt=0,sw=0,lean=0,young=0,jl=None,**h):
    o=sin(h.get('ang',0))*92
    if skirt:
        c.save();c.translate(x,y);c.rotate(lean);c.scale(s,s)
        for q in(-1,1):l=max(0,sin(t*2*pi*skirt+q))*30;el(c,q*46+sw*20,-12-l,36,18);fs(c,NG['shoe'],7)
        c.move_to(-70,-190);c.curve_to(-120+sw*30,-130,-170+sw*70,-80,-190+sw*90,-34);c.curve_to(-110+sw*80,-4,-60+sw*60,-44,0+sw*60,-16);c.curve_to(60+sw*60,-44,110+sw*80,-4,190+sw*90,-34);c.curve_to(170+sw*70,-80,120+sw*30,-130,70,-190);c.close_path();fs(c,NG['td'],9)
        c.move_to(-160+sw*80,-60);c.curve_to(-60+sw*60,-34,60+sw*60,-34,160+sw*80,-60);col(c,GLD);c.set_line_width(8);c.stroke();c.restore()
    def ov(c):
        rr(c,-52,-216,104,118,16);fs(c,CRE,6);star_(c,0,-158,20,COR,0)
        if jl is not None:jolly(c,0,-388,100,NG,jl,h.get('tilt',0))
        c.save();c.translate(o,-388)
        for q in(-1,1):
            el(c,q*39,4,33,35);col(c,(1,1,1),.14);c.fill_preserve();col(c,hx('d9a02c'));c.set_line_width(6);c.stroke()
            if not young:c.move_to(q*66,20);c.line_to(q*80,14);c.move_to(q*66,27);c.line_to(q*81,29);c.move_to(q*30,64);c.curve_to(q*36,56,q*36,50,q*32,44);col(c,NG['sd']);c.set_line_width(4);c.stroke()
            if young:el(c,q*62,40,20,13);col(c,(.98,.42,.38),.5);c.fill()
        c.move_to(-7,2);c.curve_to(-3,-5,3,-5,7,2);col(c,hx('d9a02c'));c.set_line_width(6);c.stroke();c.restore();scarf(c,o)
        if over:over(c)
    person(c,x,y,s,NG,0,0,hands,h={**dict(lid=blink(t+.4)),**h},legs=0,over=ov,lean=lean)
def zita(c,x,y,s,t,hands=None,over=None,legs=0,walk=0,bk=0,lean=0,hop=0,jl=None,**h):
    def ov(c):
        if jl is not None:jolly(c,0,-388,100,ZI,jl,h.get('tilt',0))
        c.save();c.translate(0,-388);c.rotate(h.get('tilt',0));bow(c,6,-122,.62*(1+.03*sin(t*3)),COR);c.restore()
        if not bk:
            for i in range(3):el(c,0,-252+i*42,7,7);fs(c,CRE,4)
        if over:over(c)
    person(c,x,y-hop,s,ZI,t,walk,hands,bk=bk,h={**dict(lid=blink(t)),**h},legs=legs,over=ov,lean=lean)
_bow=bow
def bow(c,x,y,s,k=GO,sq=1):
    global GO2
    o=GO2
    if k is COR:GO2=COR2
    _bow(c,x,y,s,k,sq);GO2=o
# ---- places
def lsky(c,t,y0=-600,h=1900,day=0):
    vgrad(c,-900,y0,2900,h,[(0,L0),(.5,L1),(1,L2)] if not day else [(0,hx('b7a6e8')),(1,hx('f3e4f2'))]);q=random.Random(8)
    if not day:
        for i in range(80):X,Y=q.uniform(-700,1800),q.uniform(-500,800);el(c,X,Y,3.6,3.6);col(c,(1,.96,.85),.45+.4*sin(t*2+i));c.fill()
def hz(c,x,y,s,k,t,lit=1,bx=1,no=None,rf='3a2b66'):
    """snowy house with door, step and its own box"""
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-150,-300,300,300);fs(c,hx(k),7);poly(c,[(-190,-290),(0,-470),(190,-290)]);fs(c,hx(rf),7)
    c.move_to(-200,-284);c.line_to(0,-486);c.line_to(200,-284);c.line_to(168,-276);c.line_to(0,-436);c.line_to(-168,-276);c.close_path();fs(c,(.95,.94,1),6)
    rr(c,-118,-235,96,96,6);fs(c,hx('ffd98a') if lit else hx('2a2350'),7);c.move_to(-70,-235);c.line_to(-70,-139);c.move_to(-118,-187);c.line_to(-22,-187);col(c,INK);c.set_line_width(6);c.stroke()
    rr(c,14,-210,104,210,8);fs(c,hx('6a3a34'),7);el(c,98,-100,7,7);fs(c,GLD,4)
    if no:rr(c,38,-256,56,36,6);fs(c,CRE,5);txt(c,no,66,-228,28,INK,'Poppins')
    c.rectangle(-4,-14,140,22);fs(c,(.93,.92,1),6)
    if bx:ybox(c,66,-10,.36,t,0,0,1)
    c.restore()
def ghand(c,x,y,s,t,rel=0):
    """huge night hand holding a box lid from above; y = finger tips"""
    k,k2,k3=hx('dccdfb'),hx('a893dd'),hx('6f5aa8');c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-62,-300),(62,-300),(84,-2200),(-84,-2200)]);fs(c,k2,8)
    poly(c,[(-96,-330),(96,-330),(150,-2200),(-150,-2200)]);fs(c,hx('2b1f66'),8);rr(c,-112,-366,224,58,22);fs(c,hx('ffd35c'),8)
    for i in range(7):star_(c,(-50,44,-10,62,-66,20,-30)[i],-430-i*105,(20,14,17,12,16,20,13)[i],hx('cdb8ff'),0)
    c.move_to(-60,-306);c.curve_to(-118,-262,-132,-210,-122,-140);c.line_to(122,-140);c.curve_to(132,-210,118,-262,60,-306);c.close_path();fs(c,k,8)
    for i in range(4):
        X=-92+i*61;sp=(i-1.5)*26*rel;L=(-14,8,4,-22)[i]+3*sin(t*3+i)
        limb(c,[(X,-150),(X+sp*.6+(i-1.5)*5,-70),(X+sp,L-14)],44,k,ow=8);el(c,X+sp,L-10,13,18);fs(c,k3,4);c.move_to(X-13,-92);c.line_to(X+13,-92);col(c,k2);c.set_line_width(5);c.stroke()
    c.rectangle(-112,-172,224,30);col(c,k);c.fill()
    limb(c,[(112,-220),(168+20*rel,-170),(150+40*rel,-70)],40,k,ow=8);c.restore()
def lane(c,t,near=1):
    lsky(c,t);c.move_to(-900,900);c.curve_to(-200,760,300,800,540,790);c.curve_to(900,780,1300,800,2000,900);c.line_to(2000,2400);c.line_to(-900,2400);c.close_path();fs(c,hx('a897dd'),8)
    K=['c98a5a','8fae9b','b8607a','d9b25f','7f8fc0','c0714e']
    for i in range(7):hz(c,-190+i*245,900+(i%2)*26,.62,K[i%6],t,i%3!=1)
    c.rectangle(-900,1000,2900,1500);col(c,hx('d9cff5'));c.fill()
    if near:
        for i,x in enumerate((-70,1150)):hz(c,x,1290,1.45,K[i+2],t,1,1,('41','42')[i])
WIN=(95,330,330,420)
def kit(c,t,day=0,sil=0,fire=0,clock=None,wx=1):
    k=('e7a93d','f2c463','f8d98a') if not day else ('f7cf6a','fbdd8e','fff0bd')
    vgrad(c,-600,-500,2300,1900,[(0,hx(k[0])),(.55,hx(k[1])),(1,hx(k[2]))])
    for i in range(20):
        for j in range(11):
            X=-560+i*118;Y=-420+j*150+(i%2)*75;c.save();c.translate(X,Y);[(el(c,0,-14,6,13,0),col(c,hx('d98f2a') if not day else hx('f2b54a'),.55),c.fill(),c.rotate(2*pi/3)) for _ in range(3)];c.restore()
    x,y,w,h=WIN;rr(c,x,y,w,h,14);fs(c,L1,12);c.save();c.rectangle(x+4,y+4,w-8,h-8);c.clip();lsky(c,t,y-100,h+150,day)
    if fire:
        for j,(fx,fy,k_,d) in enumerate(((.3,.3,'ff8fa8',0),(.72,.22,'ffe07a',.55),(.5,.42,'9fe0ff',1.1),(.25,.2,'c9ff9a',1.6))):
            v=t*1.0-fire-d
            if 0<v<1.1:
                q=1-(1-v/1.1)**2.2
                for i in range(14):a=i*pi/7;X=x+w*fx+130*q*cos(a);Y=y+h*fy+130*q*sin(a)+40*v*v;el(c,X,Y,7*(1.1-v)+2,7*(1.1-v)+2);col(c,hx(k_),1.1-v);c.fill()
                glow(c,x+w*fx,y+h*fy,260,hx(k_),.5*(1.1-v))
    el(c,x+w*.5,y+h+30,w,h*.26);fs(c,hx('d9cff5'),6)
    if sil>0:
        for i,(X,s) in enumerate(((.14,.8),(.86,.86),(.36,1.0),(.64,.98))):
            X=x+w*X;Y=y+h*(1.02-.42*sil)+10*sin(t*1.2+i)+i*6;el(c,X,Y,46*s,52*s);col(c,hx('140f30'),sil);c.fill();rr(c,X-72*s,Y+44*s,144*s,260,50);c.fill()
            for q in(-1,1):el(c,X+q*16*s,Y-2,6,8);col(c,(1,.97,.8),sil);c.fill()
    else:snow(c,t,x,y,w,h,22,4,.85)
    c.restore();c.move_to(x+w/2,y);c.line_to(x+w/2,y+h);c.move_to(x,y+h*.42);c.line_to(x+w,y+h*.42);col(c,INK);c.set_line_width(26);c.stroke_preserve();col(c,hx('fff6e2'));c.set_line_width(14);c.stroke();rr(c,x-26,y+h-8,w+52,30,6);fs(c,hx('fff6e2'),7)
    for q in(-1,1):
        X=x+w/2+q*(w/2+4);c.move_to(X-40,y-44);c.line_to(X+40,y-44);c.curve_to(X+30,y+120,X+q*40+20,y+240,X+q*46+16,y+h*.78);c.line_to(X+q*46-26,y+h*.78);c.curve_to(X-30,y+220,X-30,y+120,X-40,y-44);c.close_path();fs(c,COR,8)
        for j in range(4):el(c,X+q*8*j,y+30+j*75,9,9);col(c,CRE);c.fill()
    rr(c,x-60,y-62,w+120,22,10);fs(c,hx('8a4c2e'),6)
    # shelf with used-up years
    for r in range(3):
        Y=440+r*165;rr(c,600,Y,420,24,6);fs(c,hx('8a4c2e'),7)
        for i in range(5):ybox(c,646+i*82,Y-2,.29,t,0,0,0)
    # stove
    rr(c,930,880,330,430,16);fs(c,hx('3f8f8a'),9);rr(c,965,1010,200,130,12);fs(c,hx('2a1a18'),8);glow(c,1065,1090,190,(1,.5,.15),.7)
    for i in range(4):f=1+.25*sin(t*13+i*2);c.move_to(990+i*42,1132);c.curve_to(985+i*42,1090,1010+i*42,1085,1008+i*42,1132-66*f);c.curve_to(1030+i*42,1090,1034+i*42,1110,1028+i*42,1132);c.close_path();col(c,hx(('ff8a2a','ffc04a')[i%2]));c.fill()
    if not day:glow(c,540,900,1000,(1,.78,.35),.22)
    c.rectangle(-600,1290,2300,1300);fs(c,hx('a9633c') if not day else hx('c98250'),9)
    for i in range(1,7):c.move_to(-600,1290+i*i*14+30*i);c.line_to(1700,1290+i*i*14+30*i);col(c,INK,.28);c.set_line_width(5);c.stroke()
def tbl(c,y=1190):
    c.rectangle(-500,y+60,2100,1200);fs(c,hx('b8433f'),9);c.rectangle(-500,y,2100,66);fs(c,hx('d9584c'),9)
    for i in range(16):
        x=-460+i*130;el(c,x+20,y+33,11,11);col(c,CRE);c.fill();poly(c,[(x-45,y+66),(x+85,y+66),(x+20,y+128)]);fs(c,CRE,6)
        for j in range(5):el(c,x+20+(j%2)*65,y+190+j*100,13,13);col(c,CRE,.75);c.fill()
def clk(c,x,y,r,sec,mid=0,t=0):
    glow(c,x,y,r*2,(1,.9,.6),.35);el(c,x,y,r*1.14,r*1.14);fs(c,hx('8a4c2e'),11);el(c,x,y,r,r);fs(c,CRE,8)
    for i in range(12):
        a=i*pi/6;X,Y=x+r*.80*sin(a),y-r*.80*cos(a)
        if i%3==0:txt(c,str(i or 12),X,Y+r*.085,r*.24,L1,'Poppins')
        else:el(c,X,Y,r*.035,r*.035);col(c,L1);c.fill()
    m=1. if mid else (59+sec/60)/60;H_=(11+m)/12 if not mid else 1.
    for a,l,w,k in((H_,.48,.085,INK),(m,.70,.06,INK),(sec/60,.76,.025,COR)):
        c.move_to(x,y);c.line_to(x+r*l*sin(a*2*pi),y-r*l*cos(a*2*pi));col(c,k);c.set_line_width(r*w);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    el(c,x,y,r*.07,r*.07);fs(c,COR,5)
def lk(c,a=.35):dim(c,(.10,.04,.30),a)
def vig(c,x=540,y=850,a=.4,r=520):spot(c,x,y,r,1150,(.06,.02,.16),a)
# ---- the street at the door
FK=[('e9c4a4','c99a78','6b4a3a','8f6a55','part','6b7a9c','505d7c'),('f0cdb0','d0a283','b9b2b0','e2dcd8','mom','8a6a8f','6b4f70'),('d9a47c','b57f5a','2a2230','4a4050','curly','7c8a6a','5f6d50'),('eec2a0','cc9874','a5512a','c9733f','long','5f8a92','456a72'),('ecc9ae','c99c80','cfc9c6','f2eeec','part','8c6a50','6a4e3a'),('e2b08c','bd8560','4a2f22','7a5540','bob','9a6474','784a58')]
FS=[ST(*k) for k in FK]
def hat(c,i):
    c.save();c.translate(0,-388)
    if i%5==0:c.move_to(-110,-50);c.curve_to(-140,-150,140,-150,110,-50);c.close_path();fs(c,hx('3a5a9a'),7);c.move_to(-100,-44);c.curve_to(-50,-8,50,-8,100,-44);c.close_path();fs(c,hx('22304f'),6);el(c,0,-86,16,16);fs(c,GLD,5)
    if i%5==1:pass
    if i%5==2:c.move_to(-112,-34);c.curve_to(-122,-164,122,-164,112,-34);c.close_path();fs(c,hx('c0714e'),7);rr(c,-122,-58,244,40,18);fs(c,hx('e9dcc8'),6);el(c,0,-138,24,24);fs(c,hx('e9dcc8'),6)
    if i%5==4:rr(c,-150,-66,300,24,12);fs(c,hx('4a3a3a'),7);rr(c,-92,-150,184,92,24);fs(c,hx('5a4848'),7);c.rectangle(-90,-82,180,18);col(c,hx('b8433f'));c.fill()
    c.restore()
def folk(c,x,y,s,i,t,box=1,op=1,gr=.32,by=0,bs=.72,**h):
    def ov(c):
        if i%6 in(0,4):
            c.save();c.translate(0,-388)
            for q in(-1,1):c.move_to(0,38);c.curve_to(q*24,28,q*52,34,q*64,56);c.curve_to(q*40,58,q*16,56,0,50);c.close_path();fs(c,FS[i%6]['hr'],5)
            c.restore()
        hat(c,i)
        if box:ybox(c,0,-120+by,bs,t,0,op,0,emp=1)
    e=dict(wide=.45,look=(0,.15),smile=1.6,grin=gr,tilt=.05*sin(i*2.1),lid=1 if (t*.31+i*.21)%1<.03 else 0,brow=.35);e.update(h)
    person(c,x,y,s,FS[i%6],0,0,[(-92,-150+by),(92,-150+by)],h=e,legs=0,over=ov)
def outs(c,t):
    lsky(c,t,-600,1900,1);c.rectangle(-900,900,2900,1700);col(c,hx('ece4fa'));c.fill()
    for i in range(6):hz(c,-120+i*270,930,.72,['c98a5a','8fae9b','b8607a','d9b25f','7f8fc0','c0714e'][i],t,0,0)
    dim(c,(.86,.80,.97),.35)
def bank(c,y):c.move_to(-700,y+30);c.curve_to(-100,y-14,300,y+26,540,y);c.curve_to(900,y-20,1300,y+30,1900,y+10);c.line_to(1900,2600);c.line_to(-700,2600);c.close_path();fs(c,hx('ece4fa'),8,hx('9d8cc8'))
def crowd(c,t,z=0):
    for r,(yy_,s,n) in enumerate(((1010,.40,9),(1120,.56,7),(1300,.80,5),(1570,1.12,3))):
        for j in range(n):
            i=r*3+j*2+(r==3);folk(c,540+(j-(n-1)/2)*(112,152,226,330)[r],yy_+8*sin(t*1.1+i),s,i,t)
        if r<3:dim(c,(.80,.74,.95),(.22,.20,.13)[r])
# ---- scenes
def sA(c,t,u):
    land=.95;k=ss(u,-.25,land);cam(c,1.06+.07*ss(u,0,4),540,1000,*shk(u,land,.35,16));lane(c,t)
    y=lerp(1010,1330,k);op=0 if u<2.0 else back(u,2.0,2.35);up=ss(u,1.35,2.6);X=540
    if u>land:glow(c,X,1330,900*(.6+.4*ss(u,land,1.4)),(1,.85,.45),.55)
    ybox(c,X,y,2.05,t,1 if op>.05 else 0,op,1,rise=ss(u,2.1,2.9))
    if up<1:ghand(c,X+6*sin(t*3)*(u>land),y-260-lerp(0,1500,up),1.42,t,ss(u,1.0,1.4))
    if .95<u<1.35:burst(c,X,1330,330,1-(u-.95)/.4)
    snow(c,t,-100,-100,1300,2100,50,8,.9,5);vig(c,540,900,.35,640)
def sB(c,t,u):
    r=ss(u,-.3,.7);cam(c,1.08+.07*u,540,850);kit(c,t);glow(c,540,920,800,(1,.85,.45),.45)
    zita(c,540,1290,1.75,t,hands=[(-128,-190),(128,-190)],wide=.75,smile=1.4,mouth=.35,look=(.2*sin(t*2),.85));tbl(c,1190)
    ybox(c,540,1290,1.3,t,0,1,1,'ZITA');orb(c,540,lerp(1080,925,r)+8*sin(t*2.4),128,t*1.4);vig(c,540,900,.35)
def sC(c,t,u):
    b=.1+D['n3a'][0]*.55;p=back(u,b,b+.35) if u>b else 0;cam(c,1.32+.05*u,540,900);kit(c,t)
    zita(c,330,1300,1.22,t,hands=[(-70,-300-20*p),(84,-300-20*p)],wide=.4+.6*p,mouth=.25+.6*p,smile=1,look=(.8,.35),ang=.45,brow=0);nagyi(c,825,1300,1.18,t,ang=-.4,look=(-.8,.3),smile=1.4);tbl(c,1190)
    c.save();ybox(c,560,1300,1.15,t,0,1,1,'ZITA');Y=lambda q:1300-170*1.15-150*q
    orb(c,560-78*p,Y(1)-10*sin(t*2.2),74,t*1.3)
    if p>.02:orb(c,560+78*p,Y(p)-46*p+10*sin(t*2.2+1),74*min(1,p),t*1.3+2)
    c.restore();num(c,t,u,"2",200,470,360,b);vig(c)
def sCb(c,t,u):
    b=.15+D['n3b'][0]*.5;cam(c,1.42+.05*u,560,890);kit(c,t);q=ss(u,.9,1.5)
    nagyi(c,560,1270,1.42,t,hands=[(-118,-160),(118,-160)],look=(0,lerp(.95,.1,q)),smile=lerp(-.4,1.3,q),brow=.6*(1-q),lid=.15);tbl(c,1170)
    ybox(c,560,1285,1.2,t,0,1,0,'NAGYI',emp=1)
    v=u-.35
    if v>0:
        X,Y=600+150*v+30*sin(v*7),1010-190*v;f=abs(sin(t*22))
        for s_ in(-1,1):el(c,X+s_*16*f,Y-4,18*f+2,14,s_*.5);fs(c,hx('b8aeca'),4)
        el(c,X,Y,4,13);col(c,INK);c.fill()
    lk(c,.14);num(c,t,u,"0",200,470,360,b,(.80,.76,.95));vig(c,560,900,.5)
def sD(c,t,u):
    q=ss(u,.0,.5);cam(c,1.72+.06*u,520,820);kit(c,t)
    zita(c,370,1330,1.08,t,ang=.4,look=(.7,-.7),brow=1,smile=-.8,wide=.2,tilt=.04)
    nagyi(c,690,1290,1.18,t,hands=[(lerp(-150,-226,q)+6*sin(t*4),lerp(-240,-436,q)),(80,-190)],ang=-.4,look=(-.8,.35),mouth=talk('g1',t)*.45,smile=1.7,tilt=-.05);tbl(c,1270);vig(c,520,820,.4)
def sDb(c,t,u):
    p=ss(u,-.2,2.4);cam(c,2.25,lerp(690,850,p),lerp(700,470,p)*1.0+60);kit(c,t)
    for r in range(3):
        for i in range(5):txt(c,str(1951+r*24+i*5),646+i*82,440+r*165+18,19,hx('ffe9b0'),'Poppins')
    c.save();c.identity_matrix();c.translate(0,0);nagyi(c,250,1900,1.75,t,ang=.5,look=(.8,-.8),mouth=talk('g2',t)*.45,smile=1.5,tilt=.03);c.restore();vig(c,560,800,.4)
def sE(c,t,u):
    cam(c,1.0+.05*u,540,860,0,0);lane(c,t,0)
    for q in(-1,1):rr(c,540+q*330-24,300,48,1500,10);fs(c,hx('6a3a34'),9)
    c.save();c.translate(540,760);c.rotate(.012*sin(t*3));rr(c,-440,-400,880,800,28);fs(c,CRE,14);rr(c,-408,-368,816,736,18);col(c,COR2);c.set_line_width(16);c.stroke()
    txt(c,"ELCSERÉLNI",0,-190,122,COR2,'Poppins');c.save()
    for q in(-1,1):ybox(c,q*190,170,1.0,t,0,0,1)
    c.set_line_cap(C.LINE_CAP_ROUND)
    for q in(-1,1):
        y=-88 if q>0 else -128
        c.move_to(-q*90,y);c.line_to(q*90,y);c.move_to(q*66,y-18);c.line_to(q*92,y);c.line_to(q*66,y+18);col(c,L1);c.set_line_width(12);c.stroke()
    w=back(u,.45,.7)
    if u>.45:
        for q in(-1,1):c.move_to(-330*w,q*150*w+50);c.line_to(330*w,-q*150*w+50);col(c,INK);c.set_line_width(52);c.stroke_preserve();col(c,COR2);c.set_line_width(34);c.stroke()
    c.restore();txt(c,"TILOS",0,330,170,COR2,'Poppins');c.restore()
    c.move_to(80,372);c.curve_to(300,300,700,310,1000,372);c.line_to(1000,350);c.curve_to(800,270,280,270,80,350);c.close_path();fs(c,(.96,.95,1),6)
    c.save();c.translate(540,1262);c.rotate(-.03+.02*sin(t*2));rr(c,-250,-52,500,104,12);fs(c,hx('f0b63c'),8);txt(c,'NEVETNI TILOS 20:00 UTÁN',0,13,33,hx('a01e14'),'Poppins');c.restore()
    snow(c,t,-100,-100,1300,2100,46,8,.9,6);vig(c,540,800,.3,640)
def sEb(c,t,u):
    q=ss(u,.35,.8);cam(c,1.0+.06*u,540,900);c.rectangle(-300,-300,1700,2700);col(c,hx('5b4a9c'));c.fill()
    for j in range(24):c.move_to(-300,-300+j*110);c.line_to(1400,-300+j*110);col(c,INK,.14);c.set_line_width(5);c.stroke()
    for i in range(6):
        x,y=(90,590)[i%2],130+(i//2)*445;w,h=400,345;rr(c,x-18,y-18,w+36,h+36,12);fs(c,(.94,.92,1),9);c.rectangle(x,y,w,h);fs(c,hx('ffcf73'),7);c.save();c.rectangle(x,y,w,h);c.clip();glow(c,x+w/2,y+90,300,(1,1,.8),.6)
        hh=dict(ang=lerp((-1,1)[i%2]*1.2,0,q),look=(0,0),wide=.5*q,grin=0,smile=-.4,brow=-.5);folk(c,x+w/2,y+h+215,1.0,i,t,0,**hh)
        c.rectangle(x,y,w,h);col(c,hx('241a4a'),.22);c.fill();c.restore();c.move_to(x+w/2,y);c.line_to(x+w/2,y+20);c.rectangle(x-34,y+h+14,w+68,24);fs(c,(.96,.95,1),7)
    snow(c,t,-100,-100,1300,2100,40,8,.8,7);vig(c,540,850,.4,560)
def sF(c,t,u):
    cam(c,1.06+.05*u,540,900);kit(c,t);lk(c,.30);clk(c,540,610,300,int(48+u*3)+0.);q=ss(u,.9,1.3)
    nagyi(c,860,1420,1.0,t,lid=1,smile=.8,tilt=.22,look=(0,0));zita(c,330,1420,1.12,t,look=(lerp(.2,1,q),lerp(-1,.1,q)),wide=.5,brow=.7,ang=lerp(0,.4,q),smile=-.3);tbl(c,1300);vig(c,540,800,.5)
def sFb(c,t,u):
    a,b=.25,1.75;p=ss(u,a,b);done=ss(u,b+.15,b+.55);wide=u>2.35
    if not wide:cam(c,1.5+.07*u,540,960)
    else:cam(c,1.12+.05*(u-2.35),540,900)
    kit(c,t,sil=ss(u,2.5,3.1) if wide else 0);lk(c,.28)
    X=lerp(330,760,p);Y=lerp(1040,1085,p)-190*sin(pi*p)*.62
    zita(c,540,1290,1.3,t,hands=[((X-540)/1.3-34,(Y-1290)/1.3+42),((X-540)/1.3+34,(Y-1290)/1.3+42)] if u<b+.2 else [(-60,-250),(60,-250)],look=(lerp(-.7,.8,p),.6) if u<2.5 else (0,.4),wide=.5,brow=.6*(1-done),smile=lerp(-.2,1.6,done))
    tbl(c,1190);ybox(c,315,1310,1.05,t,0,1,1,'ZITA');orb(c,315,1055+8*sin(t*2),62,t*1.2);ybox(c,765,1310,1.05,t,0,1,done,'NAGYI')
    if u<b+.1:orb(c,X,Y,70,t*2);dust(c,t,Y,Y+260,X-60,X+60,.9,14)
    else:orb(c,765,1055+8*sin(t*2+1),62*(1+.35*sin(pi*done)),t*1.2+1)
    if 0<done<1:burst(c,765,1060,130,1-done)
    vig(c,540,980,.45)
def sFc(c,t,u):
    g=ss(u,.7,1.7);cam(c,1.0+.10*u,560,860,*shk(u,0,.3,10));kit(c,t,sil=1,fire=S0['Fc']+.1);lk(c,.22)
    clk(c,760,560,205,0,1);glow(c,540,1080,760,(1,.86,.45),.75*g)
    rr(c,300,800,480,640,90);fs(c,hx('3f8f8a'),10);rr(c,250,1080,110,330,44);fs(c,hx('357a76'),9);rr(c,720,1080,110,330,44);fs(c,hx('357a76'),9)
    nagyi(c,540,1420,1.15,t,hands=[(-84,-160),(84,-160)],lid=1-ss(u,1.5,1.8),wide=.5*g,smile=.6+1.4*g,mouth=.45*ss(u,1.6,1.9),tilt=.16*(1-g),young=g>.4,look=(0,.1));ybox(c,540,1420,.95,t,0,1,1,'NAGYI')
    if g<.98:orb(c,540,lerp(1170,1010,g),58*(1-.6*g),t*(2+2*g),1-g)
    for i in range(16):a=i*pi/8+t;r_=60+330*g;el(c,540+r_*cos(a),1000+r_*.95*sin(a),9*(1-g)+2,9*(1-g)+2);col(c,(1,.93,.6),g*(1.2-g));c.fill()
    vig(c,540,900,.35)
def sG(c,t,u):
    v=u-S0['G']*0;cut=2.35;bt=.36;ph=u/bt;sw=sin(ph*pi)
    if u<cut:
        cam(c,1.0+.05*u,540,900);kit(c,t,1);poly(c,[(110,760),(420,760),(900,2000),(300,2000)]);col(c,(1,1,.8),.25);c.fill()
        X=600+110*sin(ph*pi/2);nagyi(c,X,1470-26*abs(sw),1.28,t,skirt=1/bt/2,sw=sw,lean=.07*sw,hands=[(-150,-330-60*sw),(150,-330+60*sw)],jl=.45+.35*sw,young=1,tilt=.09*sw)
        zita(c,215,1480,.92,t,legs=1,hands=[(-34-22*abs(sw),-292),(34+22*abs(sw),-292)],jl=.4+.3*abs(sw),tilt=.05*sw,hop=24*abs(sw))
    else:
        w=u-cut;r=.10*sin(w*5);cam(c,1.42+.06*w,540,860,0,0,r*.5);c.save();c.translate(-130*w,0);kit(c,t,1);c.restore();glow(c,540,850,800,(1,.95,.7),.4)
        y=1300-26*abs(sw);zita(c,340,1330+20*abs(sw)-20,1.02,t,hands=[(-120,-200),(150,-330)],jl=.6+.3*sw,lean=-.06*sw,tilt=.08-.05*sw)
        nagyi(c,730,y,1.2,t,hands=[(-168,-300),(140,-390-30*sw)],jl=.6-.3*sw,young=1,lean=.06*sw,tilt=-.06+.08*sw)
    for i in range(18):q=(t*.35+i*.137)%1;star_(c,(i*173)%1080,1500-1400*q,13,(GLD,COR,L3)[i%3],0,t*2+i)
KN=[S0['H']+.2+D['n8'][0]+x for x in(.10,.42,.74,1.30,1.55,1.80)]
def kn_(t):return knk(t,KN,.12)
def door(c,t,k=0,feet=1):
    vgrad(c,-600,-500,2300,1900,[(0,hx('e7a93d')),(1,hx('f2c463'))]);c.rectangle(-600,1370,2300,1000);fs(c,hx('a9633c'),9)
    j=9*k*sin(t*90);c.save();c.translate(j,0);rr(c,215,230,650,1140,14);fs(c,hx('fff6e2'),10);rr(c,262,275,556,1095,8);fs(c,hx('6a3a34'),10)
    for y,h in((330,300),(690,240),(990,300)):rr(c,320,y,440,h,10);fs(c,hx('7d4840'),8)
    rr(c,400,390,280,180,8);fs(c,hx('d9cff5'),8)
    c.save();c.rectangle(404,394,272,172);c.clip()
    for i,x in enumerate((430,650,540)):el(c,x+5*sin(t+i),540-(i==2)*26,56,66);col(c,hx('5b4a86'),.85);c.fill()
    c.restore();c.move_to(540,390);c.line_to(540,570);col(c,INK);c.set_line_width(8);c.stroke();el(c,775,830,24,24);fs(c,GLD,7);c.restore()
    c.rectangle(262,1352,556,24);col(c,hx('fff2c8'));c.fill()
    if feet:
        for i in range(9):rr(c,276+i*60+4*sin(t*2+i),1352,36,24,3);col(c,hx('2a1f4a'));c.fill()
    poly(c,[(262,1376),(818,1376),(980,1760),(100,1760)]);col(c,(1,.95,.8),.28);c.fill()
    for i in range(6):x=300+i*90;poly(c,[(x,1376),(x+40,1376),(540+(x+40-540)*1.8,1760),(540+(x-540)*1.8,1760)]);col(c,hx('3a2b66'),.38);c.fill()
def sH(c,t,u):
    b=.2+D['n8'][0]+.95;k=kn_(t)
    if u<b:
        cam(c,1.5+.05*u,540,850,8*k*sin(t*80),0);kit(c,t,1);w=ss(u,.1,.3)
        zita(c,340,1320,1.06,t,hands=[(-100,-190),(130,-250)],wide=.3+.7*w,smile=lerp(1.6,-.5,w),brow=.7*w,ang=lerp(.4,.6,w),look=(.95,-.05),mouth=.1)
        nagyi(c,740,1300,1.2,t,hands=[(-150,-260),(110,-190)],wide=.3+.5*w,smile=lerp(1.8,-.4,w),brow=.6*w,ang=lerp(-.35,.6,w),look=(.95,0),young=1);lk(c,.10*w)
    else:
        cam(c,1.0+.12*(u-b),540,860,6*k*sin(t*80),0);door(c,t,k)
        if k>.25:burst(c,540,760,230,k)
        lk(c,.12)
    vig(c,540,850,.5)
def sI(c,t,u):
    o=ss(u,.0,1.0);cam(c,1.0+.10*u,540,900);vgrad(c,-600,-500,2300,1900,[(0,hx('c98f3a')),(1,hx('d9a850'))]);c.rectangle(-600,1370,2300,1000);fs(c,hx('8d5030'),9)
    rr(c,75,130,930,1250,14);fs(c,hx('fff6e2'),11);c.save();c.rectangle(125,180,830,1195);c.clip();c.save();c.translate(540,1310);c.scale(1.16,1.16);c.translate(-540,-1400);outs(c,t);crowd(c,t);fog_(c,t,1360,.35,6);c.restore();c.restore()
    c.rectangle(125,180,830,1195);col(c,INK);c.set_line_width(10);c.stroke()
    w=830*(1-o*.97);sk=130*sin(pi*min(1,o*1.0))*.8
    if o<.999:poly(c,[(125,180),(125+w,180-sk*.6),(125+w,1375+sk),(125,1375)]);fs(c,hx('6a3a34'),11);poly(c,[(125+w*.14,260),(125+w*.86,260-sk*.4),(125+w*.86,1290+sk*.7),(125+w*.14,1290)]);fs(c,hx('7d4840'),8)
    poly(c,[(125,1380),(955,1380),(1200,1960),(-120,1960)]);col(c,(.93,.88,1),.35*o);c.fill()
    vig(c,540,860,.35,600)
def sIb(c,t,u):
    p=ss(u,-.2,2.3);cam(c,1.0,lerp(300,900,p),900);c.save();outs(c,t);c.restore();dim(c,(.5,.42,.75),.35)
    for j in range(8):folk(c,-90+j*200,1180+20*(j%2),.8,j+3,t,0,gr=.35)
    dim(c,(.62,.54,.85),.25)
    for j in range(5):folk(c,30+j*335,1575+14*sin(t*1.6+j*1.3),1.42,j+1,t,1,by=-6,bs=.80,gr=.36,look=(0,-.1))
    bank(c,1425)
    fog_(c,t,1500,.25);vig(c,540,900,.45)
def sJ(c,t,u):
    m=talk('v1',t);e=EN['v1']-S0['J'];p=ss(u,0,1.9);cam(c,1.0+.09*p+.012*u,540,900);outs(c,t);tl=.13*ss(u,.15,.6)
    for i,(x,y,s,k) in enumerate(((200,1120,.95,0),(880,1120,.95,2),(60,1520,1.45,4),(1020,1520,1.45,3))):folk(c,x,y,s,k,t,0,tilt=tl*(1 if x<540 else -1),gr=.36+.3*m,look=(.5 if x<540 else -.5,.1))
    dim(c,(.70,.62,.92),.20)
    folk(c,540,1700,2.15,1,t,0,gr=.0 if m>.12 else .42,mouth=m*.95,tilt=tl,wide=.65,look=(.06*sin(t*3),.0),lid=0,brow=.7,smile=2)
    q=ss(u,.1,1.5)
    for x,s,i in((190,.95,4),(890,.95,3),(540,1.25,1)):ybox(c,x+4*sin(t*2+i),lerp(1560,1400 if x!=540 else 1450,q)+8*sin(t*1.7+i),s*(1+.10*p),t,0,1,0,emp=1)
    bank(c,1462);v=u-e-.15
    if v>0:
        for i,(s,z,y,k) in enumerate((("KINEK ADNÁL",112,270,(1,1,1)),("EGY ÉVET?",158,425,GLD))):
            w=back(v,i*.16,i*.16+.2)
            if v>i*.16:c.save();c.identity_matrix();c.translate(540,y);c.scale(w,w);txt(c,s,0,0,z,k,'Poppins',ow=28);c.restore()
    vig(c,540,900,.35,640)
def hud(c,t):pass
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"Ebben a városban|szilveszterkor mindenki/kap EGY DOBOZT.",'n2':"EGY ÉV/van benne.",'n3a':"Zita dobozában/KETTŐ volt.",'n3b':"Nagyiéban/EGY SE.",'g1':"– Semmi baj.",'g2':"– Nekem már/volt elég.",
'n5a':"Elcserélni TILOS.",'n5b':"Mindenki tudja.",'n6a':"Zita éjfél előtt/egy perccel",'n6b':"áttette/az egyiket.",'n7':"Nagyi reggel/TÁNCOLT|a konyhában.",'n8':"Aztán/KOPOGTAK.",'n9a':"Az egész utca/ott állt.",'n9b':"Üres dobozokkal.",'v1':"– Azt hallottuk,/TE ADSZ."}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        en=min([a+d+.4]+[x-.035 for x in T.values() if x>a+.01])
        if not a-.03<=t<en:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else en
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'g':(1,.83,.36),'v':(.84,.76,1)}.get(k[0],(1,1,1));z=72;m=max(map(len,p));c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(72);z=min(72,72*900/max(900,max(c.text_extents(l)[4] for l in p)))
                c.save();c.translate(540,1500);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.22+z*.35,z,kk,'Poppins',ow=20)
                c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.40*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)

def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in() else 1,(e-t)/.25 if n in() else 1,(e-t)/.12 if n in() else 1)
    if k<1:f=cv2.convertScaleAbs(f,alpha=max(0,k))
    b[:,:,:3]=f;b[:,:,3]=255;sfc.mark_dirty();c=C.Context(sfc);hud(c,t);caps(c,t);sfc.flush();return b[:,:,:3].copy()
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
