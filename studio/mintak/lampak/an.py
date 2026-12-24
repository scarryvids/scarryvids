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

GOLD=hx('d9a441');AMB=(1,.74,.34)
BA=ST('ecb98f','d0966c','1f1b26','3f3850','spiky','3f8f8a','2d6d6b')
ZO=ST('ecb98f','d0966c','1f1b26','3f3850','bob','f2b84a','cf9330')
YC=dict(top=hx('f3c32f'),td=hx('cc9a1c'),leg=hx('3a4a7a'),shoe=hx('c8443a'))
BAC=dict(BA,**YC);ZOC=dict(ZO,top=hx('e8603f'),td=hx('bf4527'),leg=hx('3a4a7a'),shoe=hx('3f8f8a'))
def breath(c,x,y,t,d=1,a=.5):
    for i in range(3):
        q=(t*.55+i/3)%1;glow(c,x+d*(20+95*q),y-45*q,34+60*q,(.92,.96,1),a*sin(pi*q))
def rain(c,t,x0=-60,y0=-60,w=1200,h=2040,n=110,a=.34,seed=2,sl=.16,ln=90,wd=4):
    q=random.Random(seed);col(c,(.72,.86,1),a);c.set_line_width(wd);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        v=q.uniform(1500,2300);L=q.uniform(.5,1)*ln;x=q.uniform(0,w+200);y=(q.uniform(0,h)+v*t)%(h+200)-100;xx=x0+x-sl*y;c.move_to(xx,y0+y);c.line_to(xx-sl*L,y0+y+L)
    c.stroke()
def splash(c,t,y0,y1,n=26,seed=4):
    q=random.Random(seed)
    for i in range(n):
        x=q.uniform(-40,1120);y=q.uniform(y0,y1);p=(t*1.7+q.random())%1;el(c,x,y,6+34*p,2+9*p);col(c,(.75,.9,1),.45*(1-p));c.set_line_width(3);c.stroke()
def bolt(c,x,y,s,a,seed=1):
    q=random.Random(seed);P=[(x,y)]
    for i in range(7):P.append((P[-1][0]+q.uniform(-70,80)*s,P[-1][1]+85*s))
    for w,k in((34,(.6,.8,1,.35)),(13,(1,1,1,1))):
        c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_source_rgba(*k[:3],k[3]*a);c.set_line_width(w*s);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
        c.move_to(*P[3]);c.line_to(P[3][0]+110*s,P[3][1]+100*s);c.line_to(P[3][0]+130*s,P[3][1]+190*s);c.set_line_width(w*s*.6);c.stroke()
# ---- the Tall One: pale oval face, big round lamp-like eyes, feathery feelers, cloak like folded moth wings
BLK=hx('15131f');CLK=hx('262338');CL2=hx('37324f');PAL=hx('d9d6cf');PSD=hx('a9a5ad')
def feeler(c,q,t,s=1,k=CL2):
    c.save();c.scale(q*s,s);sw=8*sin(t*2.1+q);P=[(26,-128),(52,-215),(118+sw,-262)]
    B=lambda u:tuple((1-u)**2*P[0][i]+2*u*(1-u)*P[1][i]+u*u*P[2][i] for i in(0,1))
    c.set_line_cap(C.LINE_CAP_ROUND)
    for w,kk in((15,INK),(6,k)):
        for i in range(2,11):
            u=i/10;x,y=B(u);L=34*(1-abs(u-.55)*1.3)
            for d in(-1,1):c.move_to(x,y);c.line_to(x+d*L*.75+10,y-L*.7+d*6)
        c.move_to(*B(0));[c.line_to(*B(i/10)) for i in range(1,11)];col(c,kk);c.set_line_width(w);c.stroke()
    c.restore()
def mface(c,x,y,R,t,look=(0,0),smile=0,lit=0,lk=AMB,wide=0,sq=0,tilt=0,cold=0):
    """lit = light from a lamp below, sq = eyes squeezed shut (0-1)"""
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(R/100,R/100)
    for q in(-1,1):feeler(c,q,t)
    c.move_to(-96,60);c.curve_to(-150,-60,-100,-168,0,-172);c.curve_to(100,-168,150,-60,96,60);c.curve_to(120,170,-120,170,-96,60);c.close_path();fs(c,CLK,7)
    def P():c.move_to(0,-128);c.curve_to(86,-128,98,-40,82,26);c.curve_to(70,92,34,132,0,132);c.curve_to(-34,132,-70,92,-82,26);c.curve_to(-98,-40,-86,-128,0,-128);c.close_path()
    P();fs(c,PAL,6);c.save();P();c.clip();el(c,-18,-16,92,142);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(-150,-190,300,400);col(c,PSD,.8);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    if lit:
        g=C.LinearGradient(0,140,0,-90);g.add_color_stop_rgba(0,*lk,.62*lit);g.add_color_stop_rgba(1,*lk,0);c.set_source(g);c.rectangle(-150,-190,300,400);c.fill()
    c.restore();er=1+.16*wide
    for q in(-1,1):
        ex=q*42;ey=-22
        el(c,ex,ey,36*er,36*er*(1-.94*sq));fs(c,BLK,5)
        if sq<.8:
            el(c,ex,ey,29*er,29*er*(1-.94*sq));col(c,(.95,.86,.55) if not cold else (.72,.88,1),.9);c.fill();p=16-5*wide+2*sin(t*3)
            el(c,ex+look[0]*11,ey+look[1]*11,p,p*(1-.8*sq));col(c,(.03,.02,.05));c.fill()
            el(c,ex+look[0]*11-5,ey+look[1]*11-6,5,5);col(c,(1,1,1));c.fill()
            if lit:glow(c,ex,ey,72,lk if not cold else (.6,.85,1),.35*lit)
    for q in(-1,1):el(c,q*8,34,3.5,6);col(c,INK,.7);c.fill()
    w=26+34*smile;d=4+34*smile;c.move_to(-w,70-12*smile);c.curve_to(-w*.5,70+d*.9,w*.5,70+d*.9,w,70-12*smile)
    if smile>.35:
        c.curve_to(w*.5,70+d*.25,-w*.5,70+d*.25,-w,70-12*smile);c.close_path();fs(c,(.10,.03,.08),5)
        for i in range(-4,5):xx=i*w/5.5;yy=70+d*.42*(1-(i/5.2)**2)-9*smile*(i/5)**2;c.move_to(xx,yy-1);c.line_to(xx,yy+9*smile);col(c,PAL,.9);c.set_line_width(4.5);c.stroke()
    else:col(c,INK);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.restore()
def mhand(c,x,y,s,rot=0,curl=(0,0,0,0),k=PAL,o=7):
    """long hand; the fingertips point up (rot=0)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for i,(dx,L) in enumerate(((-52,150),(-20,215),(14,225),(46,175))):
        b=curl[i];limb(c,[(dx*.75,0),(dx*1.12,-L*.55),(dx*1.02+6*b,-L*(1-.42*b))],21,k,ow=o)
        yy=-L*(1-.42*b);col(c,PSD);c.set_line_width(4);c.move_to(dx-7,yy*.55);c.line_to(dx+9,yy*.55);c.stroke();el(c,dx*1.02+6*b,yy-4,7,12);col(c,BLK);c.fill()
    limb(c,[(-46,40),(-100,10),(-118,-62)],22,k,ow=o);rr(c,-58,-20,112,104,42);fs(c,k,o);c.rectangle(-40,-14,78,40);col(c,k);c.fill();c.restore()
def magas(c,x,y,s,t,walk=0,ph=0,bend=0,look=(0,.4),smile=0,lit=0,arm=None,dirn=1,sq=0,cold=0):
    """whole figure, ~1500 units tall, (x,y) = ground"""
    c.save();c.translate(x,y);c.scale(s*dirn,s)
    a=sin(ph*2*pi)*walk
    for q in(-1,1):
        l=max(0,cos(ph*2*pi)*q)*walk;fx=q*36+q*a*190;fy=-90*l
        limb(c,[(q*30,-760),(q*34+q*a*120+40*l,-400-50*l),(fx,fy-14)],34,CLK,ow=6);el(c,fx+24,fy-6,54,17);fs(c,BLK,6)
    c.translate(0,-10*abs(a));c.save();c.translate(0,-720);c.rotate(bend*.5)
    def W_(q):c.move_to(q*20,-560);c.curve_to(q*120,-540,q*150,-250,q*(176+10*sin(t*1.7)),90);c.curve_to(q*120,40,q*90,140,q*52,60);c.curve_to(q*30,130,0,60,0,60);c.line_to(0,-560);c.close_path()
    for q in(1,-1):
        W_(q);fs(c,CLK if q<0 else BLK,7);c.save();W_(q);c.clip()
        for i in range(4):c.move_to(q*20,-520);c.curve_to(q*(40+i*26),-300,q*(50+i*34),-100,q*(40+i*44),120);col(c,CL2,.8);c.set_line_width(6);c.stroke()
        el(c,q*98,-80,30,38);col(c,CL2);c.fill();el(c,q*98,-80,15,20);col(c,(.75,.62,.36),.8);c.fill();c.restore()
    if arm:
        hxx,hyy,rot=arm;limb(c,[(60,-480),((60+hxx)/2+70,(-480+hyy)/2+90),(hxx,hyy)],30,CLK,ow=6);mhand(c,hxx,hyy,.62,rot,o=9)
    c.translate(0,-600);c.rotate(bend*.6);mface(c,0,-40,92,t,look,smile,lit,sq=sq,cold=cold);c.restore();c.restore()
# ---- street
HS=[(-330,300,520,'4b5f86','3a3047'),(-10,330,600,'7a5a72','2f3a55'),(350,350,560,'4f7a78','3c2f45'),(730,330,640,'86684c','33405c'),(1090,320,540,'5a5686','3a3047')]
def house(c,i,Y,l=1,t=0,who=0,sil=0):
    x,w,h,k,r=HS[i];y=Y-h;c.rectangle(x,y,w,h);fs(c,hx(k),9);c.rectangle(x+w*.72,y,w*.28,h);col(c,(0,0,.08),.28);c.fill()
    poly(c,[(x-34,y+14),(x+w/2,y-190),(x+w+34,y+14)]);fs(c,hx(r),9)
    for j in range(3):c.move_to(x-10+j*30,y-20-j*46);c.line_to(x+w+10-j*30,y-20-j*46);col(c,INK,.35);c.set_line_width(5);c.stroke()
    rr(c,x+w*.62,y-190,54,110,6);fs(c,hx('5a4350'),8)
    wx,wy,ww,wh=x+w*.24,y+96,w*.52,190
    if l>0:glow(c,wx+ww/2,wy+wh/2,330,AMB,.55*l)
    rr(c,wx,wy,ww,wh,8);fs(c,tuple(lerp(p,q,l) for p,q in zip(hx('10182f'),hx('ffcb62'))),10)
    if l>.3 and who:
        for dx,s in((-26,1),(30,.8)):el(c,wx+ww/2+dx,wy+wh-66*s,25*s,27*s);col(c,(.25,.1,.12),l);c.fill();rr(c,wx+ww/2+dx-30*s,wy+wh-40*s,60*s,40*s,14);c.fill()
    if l>.3 and not who:rr(c,wx+ww/2-9,wy+wh-60,18,60,5);col(c,(.5,.25,.15),l);c.fill();el(c,wx+ww/2,wy+wh-70,26,20);col(c,(1,.96,.8),l);c.fill()
    c.move_to(wx+ww/2,wy);c.line_to(wx+ww/2,wy+wh);col(c,INK);c.set_line_width(8);c.stroke();rr(c,wx-14,wy+wh,ww+28,18,6);fs(c,hx('d8d2c4') if l>.3 else hx('77798c'),6)
    rr(c,x+w*.34,Y-196,w*.32,196,10);fs(c,hx('2f5a6a' if i==2 else '5b3a34'),8);el(c,x+w*.60,Y-96,8,8);fs(c,GOLD,4)
def sky(c,t,fl=0,day=0):
    vgrad(c,-900,-900,2900,2500,[(0,hx('0b1226')),(.6,hx('16304a')),(1,hx('27506a'))] if not day else [(0,hx('6fb6dc')),(1,hx('f7dcb0'))])
    q=random.Random(7)
    for i in range(9):
        x=(q.uniform(-300,1400)+t*q.uniform(8,22))%1700-300;y=q.uniform(-150,360)
        for dx,rr_ in((-90,70),(0,100),(95,76)):el(c,x+dx,y,rr_*1.3,rr_*.5);col(c,(.10,.17,.29) if not day else (1,1,1),.55);c.fill()
    if fl:c.rectangle(-900,-900,2900,2500);col(c,(.72,.85,1),.75*fl);c.fill()
def ground(c,Y,t,lits=(),wet=1):
    c.rectangle(-900,Y,2900,1500);fs(c,hx('22324a'),9);c.rectangle(-900,Y,2900,46);fs(c,hx('4a5f78'),7)
    for x,l,k in lits:
        if l>0:
            for j in range(9):w=(95-j*5)*(1+.15*sin(t*5+j));c.rectangle(x-w+8*sin(t*3+j*1.3),Y+86+j*46,2*w,20);col(c,k,.32*l*(1-j/10));c.fill()
    if wet:splash(c,t,Y+90,Y+640)
def lights(ls):return [(HS[i][0]+HS[i][1]/2,l,AMB) for i,l in enumerate(ls)]
def street(c,t,ls,Y=1150,who=1,back=None,fl=0):
    sky(c,t,fl)
    if back:back(c)
    for i in range(5):house(c,i,Y,ls[i],t,who and i==2)
    ground(c,Y,t,lights(ls))
def lamp3(ls):return ls
# ---- the board: crooked, high above the roofs
def scr(c,s,x,y,z,k,seed=0,a=1):
    q=random.Random(seed);c.select_font_face("Comic Relief",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(z);tw=sum(c.text_extents(ch)[4]*1.02 for ch in s);x-=tw/2
    for ch in s:
        c.save();c.translate(x,y+q.uniform(-5,5));c.rotate(q.uniform(-.09,.09));c.scale(.92,1.28);c.move_to(0,0);c.text_path(ch);col(c,k,a);c.set_line_width(4);c.stroke_preserve();c.fill();c.restore();x+=c.text_extents(ch)[4]*1.02
def board(c,x,y,s=1,extra=0,pole=2400,nm=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-20,-60,40,pole,8);fs(c,hx('4a3b3a'),8);c.rotate(-.035);rr(c,-370,-250,740,500,16);fs(c,hx('7c5a3e'),11)
    for i in range(1,4):c.move_to(-364,-250+i*125);c.line_to(364,-250+i*125);col(c,INK,.45);c.set_line_width(6);c.stroke()
    for px in(-335,335):
        for py in(-215,215):el(c,px,py,10,10);fs(c,hx('b9b4aa'),5)
    k=(.96,.92,.80);scr(c,"ÉJJEL ÉGJEN LÁMPA",0,-120,64,k,3);scr(c,"AZ ABLAKODBAN.",0,-14,64,k,5)
    if extra>0:
        for sx,yy,sd,w0,p in(("ÉS SOHA",104,8,150,cl(extra/.38)),("NE KAPCSOLD LE.",206,9,320,cl((extra-.45)/.55))):
            if p>0:c.save();c.rectangle(-w0,yy-90,2*w0*p,125);c.clip();scr(c,sx,0,yy,62,(1,.62,.42),sd);c.restore()
    c.restore()
def nameplate(c,x,y):rr(c,x-190,y,380,130,10);fs(c,hx('2f5a8a'),8);txt(c,"Homályvár",x,y+58,50,(1,1,1),'Comic Relief');txt(c,"Lámpás utca",x,y+108,40,(1,1,1),'Comic Relief')
# ---- the attic room
def lantern(c,x,y,s,on=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if on:glow(c,0,-80,620,AMB,.55*on)
    c.new_path();c.arc(0,-165,48,pi,2*pi);col(c,INK);c.set_line_width(19);c.stroke_preserve();col(c,hx('b9c2cc'));c.set_line_width(8);c.stroke()
    rr(c,-50,-34,100,40,10);fs(c,hx('c8443a'),7);rr(c,-40,-132,80,100,14);fs(c,tuple(lerp(p,q,cl(on)) for p,q in zip(hx('5a6a7c'),hx('ffe9a0'))),7)
    if on:el(c,0,-82,17,30);col(c,(1,1,.92));c.fill()
    for q in(-1,0,1):c.move_to(q*24,-130);c.line_to(q*24,-34);col(c,INK,.5);c.set_line_width(4);c.stroke()
    poly(c,[(-52,-130),(52,-130),(34,-168),(-34,-168)]);fs(c,hx('c8443a'),7);el(c,0,-14,11,9);fs(c,hx('f4ecd8'),4);c.restore()
def tlamp(c,x,y,s,on=1):
    c.save();c.translate(x,y);c.scale(s,s)
    if on:glow(c,0,-130,640,AMB,.6*on)
    rr(c,-11,-110,22,104,6);fs(c,GOLD,6);el(c,0,-2,54,15);fs(c,GOLD,7);poly(c,[(-44,-210),(44,-210),(86,-96),(-86,-96)]);fs(c,tuple(lerp(p,q,cl(on)) for p,q in zip(hx('7a6a72'),hx('ffd77a'))),8);c.restore()
def moth(c,x,y,s,t):
    c.save();c.translate(x,y);c.rotate(.5*sin(t*2.3));c.scale(s,s);f=.35+.65*abs(sin(t*21))
    for q in(-1,1):
        c.move_to(0,-10);c.curve_to(q*50*f,-54,q*74*f,-14,q*52*f,10);c.curve_to(q*60*f,36,q*20*f,40,0,14);c.close_path();fs(c,hx('b9a88e'),6);el(c,q*36*f,-10,8*f,9);col(c,hx('4a3b45'));c.fill()
        c.move_to(0,-20);c.line_to(q*16,-42);col(c,INK);c.set_line_width(4);c.stroke()
    el(c,0,2,9,24);fs(c,hx('7a6a5c'),5);c.restore()
def mo(t,x,y,r=120):return x+r*cos(t*2.6)+22*sin(t*7.1),y+r*.55*sin(t*3.4)+16*sin(t*8.3)
WX,WY,WW,WH=250,250,580,680
def attic(c,t,out=None,lamp=1,fl=0,curt=1):
    """window in the middle; out(c) paints what is outside"""
    vgrad(c,-500,-400,2080,2500,[(0,hx('1d4a55')),(.6,hx('2f6e74')),(1,hx('265a62'))])
    q=random.Random(11)
    for i in range(60):
        x=-400+(i%10)*190+(i//10%2)*95;y=-250+i//10*230;P=[((15 if j%2==0 else 6)*sin(j*pi/5),-(15 if j%2==0 else 6)*cos(j*pi/5)) for j in range(10)];poly(c,[(x+a,y+b) for a,b in P]);col(c,(1,.95,.7),.16);c.fill()
    for q in(-1,1):poly(c,[(540+q*330,-400),(540+q*1000,-400),(540+q*1000,560),(540+q*470,180)]);fs(c,hx('1a3d49'),9)
    # drawings and shelf
    c.save();c.translate(112,640);c.rotate(-.05);rr(c,-84,-104,168,208,4);fs(c,hx('f4ecd8'),6);c.rectangle(-72,-92,144,184);col(c,hx('8fb0cf'));c.fill();c.move_to(-38,92);c.curve_to(-52,-20,-40,-66,0,-66);c.curve_to(40,-66,52,-20,38,92);c.close_path();col(c,(1,1,1),.95);c.fill();[(el(c,d*14,-26,6,8),col(c,INK),c.fill()) for d in(-1,1)];c.restore()
    c.save();c.translate(112,872);c.rotate(.06);rr(c,-80,-70,160,140,4);fs(c,hx('f4ecd8'),6);el(c,0,8,32,32);col(c,hx('f0b429'));c.fill();txt(c,"ZOÉ",0,-34,34,hx('c8443a'),'Comic Relief');c.restore()
    rr(c,900,760,280,24,6);fs(c,hx('6b4a4a'),7);[(c.rectangle(920+i*40,760-h,34,h),fs(c,hx(k),6)) for i,(h,k) in enumerate(((120,'d9483b'),(96,'f0b429'),(130,'8a5bb5'),(104,'3f6fb8')))]
    # window
    rr(c,WX-30,WY-30,WW+60,WH+60,14);fs(c,hx('d8c7a6'),10);c.save();c.rectangle(WX,WY,WW,WH);c.clip()
    vgrad(c,WX,WY,WW,WH,[(0,hx('0b1328')),(1,hx('1d3b55'))])
    if fl:c.rectangle(WX,WY,WW,WH);col(c,(.75,.87,1),.85*fl);c.fill()
    if out:out(c)
    rain(c,t,WX-40,WY,WW+100,WH,46,.38,5,.1,70,4)
    for i in range(16):qq=random.Random(i+40);x=qq.uniform(WX,WX+WW);y=WY+(qq.uniform(0,WH)+t*qq.uniform(20,90))%WH;el(c,x,y,5,8);col(c,(.8,.92,1),.45);c.fill()
    if lamp:poly(c,[(WX,WY+500),(WX,WY+380),(WX+330,WY),(WX+450,WY)]);col(c,(1,.9,.6),.07*lamp);c.fill()
    c.restore();c.rectangle(WX,WY,WW,WH);col(c,INK);c.set_line_width(8);c.stroke()
    return
def bars(c):
    for x0,y0,x1,y1 in((540,WY,540,WY+WH),(WX,WY+330,WX+WW,WY+330)):
        c.move_to(x0,y0);c.line_to(x1,y1);c.set_line_cap(C.LINE_CAP_BUTT);col(c,INK);c.set_line_width(30);c.stroke_preserve();col(c,hx('d8c7a6'));c.set_line_width(17);c.stroke()
def sill(c):rr(c,WX-70,WY+WH+18,WW+140,44,10);fs(c,hx('e8d9ba'),9)
def curtains(c):
    for q in(-1,1):x=540+q*350;c.move_to(x-60,190);c.line_to(x+60,190);c.curve_to(x+36,450,x+66,700,x+48,1060);c.line_to(x-48,1060);c.curve_to(x-66,700,x-36,450,x-60,190);c.close_path();fs(c,hx('c8643f'),8);[(c.move_to(x+d,210),c.line_to(x+d*.8,1050),col(c,INK,.25),c.set_line_width(5),c.stroke()) for d in(-22,18)]
    rr(c,130,168,820,30,14);fs(c,hx('6b4a4a'),8)
def quilt(c,y,t=0):
    ks=('8a4f7d','d98a4a','3f6f9a','e8d3a4','4f8a6a');c.move_to(-300,y+30);c.curve_to(100,y-26,300,y+30,540,y);c.curve_to(780,y-30,980,y+26,1380,y+10);c.line_to(1380,y+1300);c.line_to(-300,y+1300);c.close_path();c.save();c.clip_preserve();col(c,hx('8a4f7d'));c.fill()
    for i in range(-2,10):
        for j in range(8):c.rectangle(i*140-40,y-40+j*140,140,140);fs(c,hx(ks[(i*2+j*3)%5]),5,(.12,.08,.16));el(c,i*140+30,y+30+j*140,13,13);col(c,(1,1,1),.28);c.fill()
    c.restore();c.move_to(-300,y+30);c.curve_to(100,y-26,300,y+30,540,y);c.curve_to(780,y-30,980,y+26,1380,y+10);col(c,INK);c.set_line_width(10);c.stroke()
def kid(c,x,y,s,st,t,hands=None,over=None,**h):person(c,x,y,s,st,0,0,hands,h={**dict(lid=blink(t+(st is ZO)*1.1)),**h},legs=0,over=over)
def flash(u,*a):return max([0]+[max(0,1-(u-x)/.32)*(.55+.45*(sin((u-x)*46)>-.3)) for x in a if u>=x])
def night(c,a=.4):dim(c,(.01,.04,.13),a)
# ---- scenes
def sA(c,t,u):
    p=ss(u,0,2.8);cam(c,lerp(1.02,1.10,p),540,lerp(850,790,p));ls=[1,1,1,1,1]
    street(c,t,ls,back=lambda c:(glow(c,540,250,520,(.5,.75,.9),.35),magas(c,545+10*sin(t*.8),1150,.76,t,bend=.10*sin(t*.9),look=(0,.85),lit=.5,smile=.2+.2*p)))
    rain(c,t);spot(c,540,800,560,1250,(0,.02,.08),.55)
def sB(c,t,u):
    x=lerp(800,400,ss(u,-.3,3.0));fl=flash(u,1.15);cam(c,1.04+.03*u,540,760);attic(c,t,lambda c:magas(c,x,1760,.95,t,1,u*.8,look=(.6,.9),lit=.5,dirn=-1),1,fl);bars(c);sill(c);tlamp(c,540,WY+WH+22,1.35,1);curtains(c);night(c,.12);moth(c,*mo(t,540,760,150),.7,t)
    kid(c,540,1640,1.3,BA,t,ang=pi)
    c.save();c.restore();quilt(c,1330);spot(c,540,760,470,1150,(0,.02,.08),.6)
def sC(c,t,u):
    p=ss(u,.35,2.0);Y=1150;cy=lerp(880,-560,p);cam(c,lerp(1.0,1.12,p),540,cy);sky(c,t)
    c.save();c.rectangle(-900,-1700,2900,900);col(c,hx('0b1226'));c.fill();c.restore()
    board(c,540,-560,1.1,0,1900)
    for i in range(5):house(c,i,Y,1,t,i==2)
    ground(c,Y,t,lights([1]*5));rr(c,518,560,44,600,8);fs(c,hx('4a3b3a'),8);nameplate(c,540,900);rain(c,t,-60,-1300,1200,3200,190);glow(c,540,-560,600,(.6,.8,1),.10)
def sD(c,t,u):
    a=.9;l=ss(u,a,a+.12);cam(c,1.02+.012*u,540,900);attic(c,t,None,l);bars(c);sill(c);tlamp(c,540,WY+WH+22,1.3,l);curtains(c);night(c,.42*(1-l))
    m=T['n4']+D['n4'][0]*.45-S0['D'];f=ss(u,m,m+.4);h=ss(u,.3,a)-ss(u,a+.3,a+.8)
    if l:moth(c,*mo(t,540,760,150),.7,t)
    kid(c,350,1590,1.45,BA,t,[(-98,-152),(lerp(98,104,h),lerp(-152,-300,h))],ang=lerp(.6,.35,f),look=(.6,lerp(-.4,.1,f)),smile=.8)
    kid(c,770,1610,1.3,ZO,t,[(lerp(-98,-40,f),lerp(-152,-262,f)),(lerp(98,40,f),lerp(-152,-262,f))],ang=-.35,look=(lerp(-.5,-.2,f),lerp(-.4,-.7,f)),wide=.8*f,brow=-.9*f,smile=lerp(.6,-.7,f));quilt(c,1370);spot(c,540,900,520,1200,(0,.02,.08),.5)
def sE(c,t,u):
    a=T['n5']+D['n5'][0]*.62-S0['E'];fl=flash(u,.12,a-.12);ls=[cl(1-(u-a-o)/.07) if u>a+o else 1 for o in(0,.22,0.9,.44,.66)];ls[2]=1 if u<a+.86 else (.0 if u<a+1.15 else .92)
    j=shk(u,a-.12,.5,12);cam(c,1.05+.02*u,540,820,*j);street(c,t,ls,fl=fl)
    for x0,s in((.12,3),(a-.12,9)):
        if 0<=u-x0<.3:bolt(c,250 if s==3 else 830,-60,1.05,1-(u-x0)/.3,s)
    night(c,.22*(1-sum(ls)/5));rain(c,t);spot(c,540,800,560,1250,(0,.02,.08),.5)
def two(c,t,lx=540,ly=1190,on=1,**k):
    pass
def sF(c,t,u):
    k=talk('k1',t);q=ss(t,T['k1']-.2,T['k1']+.2);cam(c,1.06+.05*ss(u,0,5),540,960);attic(c,t,None,.6,flash(u,1.6));bars(c);sill(c);curtains(c);night(c,.46)
    glow(c,540,1150,760,AMB,.5);kid(c,320,1620,1.55,BA,t,ang=.35,look=(.7,lerp(.5,0,q)),smile=.5);kid(c,775,1630,1.4,ZO,t,ang=-.35,look=(-.7,lerp(.6,-.35,q)),mouth=k,wide=.4*q,brow=-.8,smile=-.2)
    quilt(c,1370);lantern(c,545,1420,1.35,1+.04*sin(t*13),t);moth(c,*mo(t,545,1190,120),.75,t);spot(c,540,1080,420,1080,(0,.02,.08),.72)
def sG(c,t,u):
    # huge thin legs stepping through puddles, seen from the ground
    cam(c,1.04,540,900,0,0);sky(c,t*.6,flash(u,.05))
    for i in range(5):
        c.save();c.translate(-100,-60);house(c,i,1010,0,t);c.restore()
    c.rectangle(-900,950,2900,1500);fs(c,hx('22324a'),9)
    for i in range(6):el(c,120+i*190,1130+(i%3)*110,150,26);col(c,hx('3f5f80'),.8);c.fill()
    per=1.5;n=int(u/per);f=(u%per)/per
    for q,off in((0,0),(1,.5)):
        s=(u/per+off);k=int(s);f=s-k;st=ss(f,.0,.42);x0=-560+(k-1)*520+q*260-off*0;x=lerp(x0,x0+520,st)-120;lift=sin(pi*st)*230 if st<1 else 0;Y=1330+q*70;L=(x*.55+260)
        limb(c,[(L,-300),(lerp(L,x,.55)+60,400-lift*.5),(x,Y-40-lift)],62,CLK,ow=9);el(c,x+52,Y-22-lift,128,40);fs(c,BLK,9);c.move_to(x-50,Y-40-lift);c.curve_to(x,Y-70-lift,x+60,Y-66-lift,x+110,Y-40-lift);col(c,CL2);c.set_line_width(7);c.stroke()
        if st>=1:
            pp=(f-.42)/.3
            if pp<1:
                el(c,x+40,Y,150+230*pp,24+36*pp);col(c,(.75,.9,1),.7*(1-pp));c.set_line_width(8);c.stroke()
                for i in range(7):an=pi*(.1+.8*i/6);el(c,x+40-cos(an)*(130+170*pp),Y-10-sin(an)*(190*pp-230*pp*pp),9,13);col(c,(.8,.93,1),1-pp);c.fill()
    c.move_to(-200,-300);c.curve_to(200,60,300,260,lerp(200,760,u/4.5)-120,330);c.curve_to(lerp(500,900,u/4.5),200,1000,0,1200,-300);c.close_path();fs(c,BLK,9)
    splash(c,t,1010,1900,34);rain(c,t,n=140);night(c,.12);spot(c,540,950,560,1250,(0,.02,.08),.5)
def sH(c,t,u):
    dur=S1['H']-S0['H'];x=lerp(-260,560,cl(u/dur));Y=1150;cam(c,1.06,lerp(190,520,ss(u/dur,0,1)),800);sky(c,t,flash(u,2.1))
    ls=[0,0,.92,0,0]
    for i in range(5):house(c,i,Y,ls[i],t,i==2)
    ground(c,Y,t,lights(ls));xx=lerp(-300,265,cl(u/dur));magas(c,xx,1235,.74,t,1,u*.62,bend=.06,look=(.95,.1),lit=.25*cl(u/dur));rain(c,t,-200,-60,1700);night(c,.10);spot(c,540,860,560,1250,(0,.02,.08),.5)
def sI(c,t,u):
    v=T['n9']-S0['I'];b=ss(u,v+.1,v+1.4);cam(c,1.06+.20*ss(u,0,2.4),lerp(520,500,b),lerp(800,770,b));street(c,t,[0,0,.95,0,0]);magas(c,lerp(265,300,ss(u,0,.5)),1235,.74,t,1-ss(u,0,.35),.2*(1-ss(u,0,.35)),bend=.09+.46*b,look=(.9,.5),lit=.3+.6*b,smile=.5*b);rain(c,t);night(c,.10);spot(c,540,800,430,1150,(0,.02,.08),.66)
def sJ(c,t,u):
    k=talk('b1',t);cam(c,1.0+.05*ss(u,0,2),540,900);attic(c,t,lambda c:(limb(c,[(330,200),(350,560),(330,1000)],70,BLK),limb(c,[(770,200),(740,560),(760,1000)],70,BLK),c.move_to(250,230),c.line_to(830,230),c.line_to(790,420),c.curve_to(620,520,460,500,290,430),c.close_path(),fs(c,CLK)),.5);bars(c);sill(c);curtains(c);night(c,.48);glow(c,540,1200,800,AMB,.5)
    kid(c,450,1720,2.1,BA,t,[(-98,-152),(112,-170)],ang=.30,look=(.25,-.75),wide=.9,brow=-.8,mouth=k,smile=-.6);kid(c,880,1690,1.45,ZO,t,ang=-.5,look=(-.5,-.7),wide=.8,brow=-.9,smile=-.8);quilt(c,1420);lantern(c,700,1440,1.35,1+.04*sin(t*13));moth(c,*mo(t,700,1220,110),.75,t);spot(c,540,1080,460,1100,(0,.02,.08),.66)
def tap(u,*a):return max([0]+[max(0,1-abs(u-x)/.11) for x in a])
TP=(.12,.5,.88)
def sK(c,t,u):
    e=T['n10']+D['n10'][0]*.45-S0['K'];k=tap(u,*[e+x for x in TP]);r=ss(u,0,.55);cam(c,1.25+.05*u,540,640,0,5*k)
    def out(c):
        c.save();c.rectangle(WX,WY,WW,WH);c.clip();limb(c,[(1000,1250),(820,1040),(690,lerp(1160,790,r))],70,CLK);mhand(c,690,lerp(1160,790,r),1.45,-.22,[cl(.42*(1-abs(k-1)) if i%2==0 else .42*k) for i in range(4)]);limb(c,[(80,1250),(260,1060),(390,lerp(1250,840,r))],70,CLK);mhand(c,390,lerp(1250,840,r),1.3,.2,(.05,.1,.05,.1));c.restore()
    attic(c,t,out,.6);bars(c);sill(c);curtains(c);night(c,.36);glow(c,540,1060,760,AMB,.55)
    if k>.2:
        for x,y in((640,470),(700,455)):el(c,x,y,30+60*(1-k),30+60*(1-k));col(c,(1,.95,.8),k*.8);c.set_line_width(7);c.stroke()
    lantern(c,540,WY+WH+26,1.0,1);moth(c,*mo(t,540,820,110),.6,t);spot(c,540,660,400,1000,(0,.02,.08),.66)
def sL(c,t,u):
    v=T['n11'];d=D['n11'][0];r=ss(t,v,v+d*.36);h=ss(t,v+d*.40,v+d*.68);sm=ss(t,v+d*.80,v+d*.97);cam(c,1.06+.22*h+.10*sm,540,lerp(860,700,h))
    def out(c):
        glow(c,540,560,520,(.5,.7,.9),.25);limb(c,[(250,900),(200,700),(300,300)],10,CLK) if 0 else None
        c.move_to(180,960);c.curve_to(220,lerp(520,640,h),860,lerp(520,640,h),900,960);c.close_path();fs(c,CLK,8);R=lerp(110,205,h);mface(c,540+26*sin(t*1.2)*(1-h)+lerp(-60,0,h),lerp(420,600,h),R,t,(lerp(.6,.1,h),lerp(.9,.55,h)),.12+.88*sm,lerp(.4,1,h),wide=.5*h,tilt=.10*sin(t*.9)+.12*h)
        glow(c,540,900,520,AMB,.35*r)
    attic(c,t,out,.8);bars(c) if h<.02 else None
    if h>=.02:
        c.push_group();bars(c);c.pop_group_to_source();c.paint_with_alpha(lerp(1,.28,h))
    sill(c);curtains(c);night(c,.30);y=lerp(1330,1080,r);glow(c,560,y-80,820,AMB,.45)
    person(c,540,1660,1.3,BA,0,0,[(-98,-152),(lerp(98,34,r),lerp(-190,-500,r))],bk=1,legs=0) if h<.999 or 1 else None
    lantern(c,lerp(670,585,r),y,1.05,1+.04*sin(t*13));quilt(c,1440);moth(c,*mo(t,590,y-140,115),.7,t);spot(c,540,760,470,1100,(0,.02,.08),.62)
def sM(c,t,u):
    k=talk('b2',t);m=T['b2']+D['b2'][0]*.42;w=ss(t,m-.1,m+.2);x,y=mo(t,790,900,90);cam(c,1.02+.08*ss(u,0,3.4),540,900);attic(c,t,None,.4);bars(c);sill(c);night(c,.62);glow(c,740,1220,900,AMB,.6)
    kid(c,440,2010,2.75,BA,t,ang=.42,look=(lerp(.7,.85,w),lerp(-.5,.1,w)),wide=.35+.55*w,brow=lerp(-.6,-.2,w),mouth=k,smile=-.3);limb(c,[(615,1300),(960,1420),(800,990)],88,BA['td'],ow=9);quilt(c,1560);lantern(c,800,1340,1.75,1+.04*sin(t*13));el(c,800,975,50,44);fs(c,BA['sk'],9);[(c.move_to(778+i*22,950),c.line_to(780+i*22,985),col(c,INK,.6),c.set_line_width(5),c.stroke()) for i in range(3)];moth(c,x,y+140,1.35,t);spot(c,560,1000,520,1150,(0,.02,.08),.66)
def sN(c,t,u):
    k=talk('k2',t);b=talk('b3',t);h=ss(t,T['b3']-.15,T['b3']+.45);cam(c,1.04+.08*ss(u,0,5),540,1010);attic(c,t,lambda c:mface(c,540,560,175,t,(0,.75),.9,.8,wide=.3),.5);bars(c);sill(c);curtains(c);night(c,.50);glow(c,540,1330,760,AMB,.5)
    kid(c,330,1660,1.65,BA,t,[(-98,-152),(lerp(98,130,h),lerp(-152,-205,h))],ang=.6,look=(.8,.15),mouth=b,brow=-.6,smile=.5*h)
    kid(c,770,1665,1.5,ZO,t,[(lerp(-46,-150,h),lerp(-268,-222,h)),(46,-250)],ang=-.55,look=(-.8,-.25),mouth=k,wide=.8-.5*h,brow=-1,smile=-.9+1.1*h)
    if h<.9:
        pass
    el(c,770-1.5*39-28,1665-1.5*388+48+18*sin(t*1.2),8,13);col(c,(.8,.93,1),.9);c.fill()
    quilt(c,1430);lantern(c,548,1452,.95,1+.04*sin(t*13));spot(c,540,1100,430,1080,(0,.02,.08),.68)
def sO(c,t,u):
    a=E_['n12']-S0['O']-.02;on=0 if u>a else 1;cam(c,1.0+.02*u,540,900);dim(c,hx('2b2740'),1);quilt(c,-40);night(c,.35 if on else .84)
    if on:glow(c,540,820,1000,AMB,.6)
    c.save();c.translate(540,1330);c.scale(3.6,3.6)
    lantern(c,0,0,1,on);c.restore()
    if not on:night(c,.62)
    p=ss(u,.1,a-.08)-ss(u,a+.2,a+.6);x=lerp(820,560,p);y=lerp(1560,1300,p);limb(c,[(1250,1900),(1050,1720),(x+70,y+80)],150,BA['td'] if on else hx('10202c'),ow=9);sk=BA['sk'] if on else hx('2b3040');limb(c,[(x+60,y+50),(x+20,y+10),(x,y-20)],44,sk,ow=8);el(c,x+80,y+75,70,62);fs(c,sk,9)
    if on:
        for i in range(8):an=i*pi/4+t*.2;c.move_to(540+300*cos(an),1010+300*sin(an));c.line_to(540+350*cos(an),1010+350*sin(an));col(c,(1,.9,.6),.35);c.set_line_width(10);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    spot(c,540,1000,460,1150,(0,.01,.05),.6)
def eyes(c,x,y,R,t,lk):
    for q in(-1,1):
        b=1 if blink(t+(x>540)*.8) else 0;el(c,x+q*R*.39,y,R*.25,R*.3*(1-.9*b));col(c,(.93,.97,1),.95);c.fill()
        if not b:el(c,x+q*R*.39+lk[0]*R*.1,y+lk[1]*R*.13,R*.11,R*.12);col(c,(.03,.03,.08));c.fill()
def sP(c,t,u):
    v=T['n13']-S0['P'];g=ss(u,v+.55,v+3.0);fl=flash(u,.02);x=lerp(540,1080,g);cam(c,1.04+.02*u,540,900)
    attic(c,t,lambda c:(magas(c,x,lerp(1950,1800,g),lerp(1.1,.95,g),t,ss(u,v+.6,v+1),u*.62,bend=.1*(1-g),look=(lerp(0,.9,g),.4),cold=1,lit=1,dirn=1)) ,0,fl*.6);bars(c);sill(c);curtains(c);night(c,.42)
    kid(c,350,1640,1.6,BA,t,[(-98,-152),(130,-200)],ang=.1,look=(0,-.5));kid(c,760,1650,1.45,ZO,t,[(-140,-210),(98,-152)],ang=-.1);quilt(c,1420);night(c,.42)
    lk=(lerp(0,.95,g),-.5);eyes(c,350+1.6*9,1640-1.6*386,160,t,lk);eyes(c,760-1.45*9,1650-1.45*386,145,t,lk);spot(c,540,900,520,1150,(0,.01,.05),.5)
def sQ(c,t,u):
    m=T['n14']+D['n14'][0]*.36-S0['Q'];p=ss(u,.9,m-.05);cam(c,lerp(1.0,1.2,p),540,lerp(960,-505,p));sky(c,t,0,1)
    c.save();vgrad(c,-900,-1900,2900,1060,[(0,hx('4f9fd0')),(1,hx('6fb6dc'))]);c.restore()
    for i in range(5):x=(i*330+t*16)%1700-300;[ (el(c,x+dx,-900+i*170,r*1.3,r*.6),col(c,(1,1,1),.75),c.fill()) for dx,r in((-80,60),(0,90),(85,64))]
    el(c,850,120,70,70);col(c,hx('fff2b0'));c.fill();glow(c,850,120,420,(1,.95,.6),.7);board(c,540,-560,1.1,1 if u>m-.15 else 1,1900)
    for i in range(5):house(c,i,1150,0,t)
    c.rectangle(-900,1150,2900,1500);fs(c,hx('8b9aa6'),9);c.rectangle(-900,1150,2900,46);fs(c,hx('b9c4c8'),7)
    for i in range(6):el(c,90+i*200,1330+(i%3)*120,130,24);col(c,hx('9fd0ea'),.9);c.fill()
    rr(c,518,560,44,640,8);fs(c,hx('4a3b3a'),8);nameplate(c,540,860)
    person(c,330,1640,1.15,BAC,0,0,[(-98,-152),(130,-190)],bk=1,h=dict(tilt=-.05));person(c,640,1650,1.0,ZOC,0,0,[(-150,-215),(98,-152)],bk=1,h=dict(tilt=.03*sin(t*2)))
def sR(c,t,u):
    # the reveal: only he can reach the board
    fl=flash(u,.0,.75,2.3);cam(c,1.0+.012*u,540,860);sky(c,t,.55*fl);c.rectangle(-900,-900,2900,1300);col(c,(.05,.09,.2),.25);c.fill()
    for i in range(5):
        c.save();c.translate(0,900);house(c,i,1150,0,t);c.restore()
    if u<.3:bolt(c,900,-80,1.1,1-u/.3,4)
    if .75<=u<1.05:bolt(c,170,-80,1.1,1-(u-.75)/.3,6)
    w=cl((u-.2)/2.2);e=ss(u,2.45,2.8);B=.86
    magas(c,870,2370,1.24,t,bend=-.05+.05*e,look=(lerp(-.95,0,e),lerp(.2,.1,e)),lit=.6*e,cold=1,smile=.2+.8*e)
    board(c,365,640,B,w,2000)
    if w<.38:p=w/.38;hx_=-150+300*p;hy=104
    elif w<.45:p=(w-.38)/.07;hx_=lerp(150,-320,p);hy=lerp(104,206,p)
    else:p=(w-.45)/.55;hx_=-320+640*p;hy=206
    xx=365+B*hx_;yy=640+B*(hy-30-.035*hx_)+7*sin(t*24)*(w<1)+420*e
    limb(c,[(830,1150),(lerp(700,900,w),1330),(xx+52,yy+170)],46,CLK,ow=8);mhand(c,xx+52,yy+148,.95,-.05,(0,.95*(1-e),1-e,.95*(1-e)))
    rain(c,t,n=130);night(c,.24*(1-fl));spot(c,540,800,520,1200,(0,.02,.08),.45)
def sS(c,t,u):
    # the viewer: his face lit cold by the phone
    a=T['n17']-S0['S'];e=E_['n17']-S0['S'];z=ss(u,0,a);k=tap(u,e+.45,e+.75);dim(c,(.02,.03,.07),1);cam(c,1.0+.16*z+.03*sin(t*.8),540,860,0,4*k);glow(c,540,1250,1050,(.35,.62,.85),.42)
    c.move_to(-200,2100);c.curve_to(-60,1250,240,1080,540,1080);c.curve_to(840,1080,1140,1250,1280,2100);c.close_path();fs(c,CLK,10);[(c.move_to(540+q*60,1120),c.curve_to(540+q*220,1300,540+q*330,1600,540+q*380,2050),col(c,CL2),c.set_line_width(9),c.stroke()) for q in(-1,1)]
    mface(c,540,800+10*sin(t*1.1),300,t,(.0,.45),.15+.75*ss(u,a-.4,a+.5),1,(.62,.86,1),wide=.4,sq=1 if 1.5<u<1.62 else 0,tilt=.07*sin(t*.7),cold=1)
    moth(c,*mo(t,540,1180,250),1.0,t)
    limb(c,[(1060,2050),(1080,1650),(955,1395)],84,CLK,ow=9);limb(c,[(20,2050),(0,1650),(125,1395)],84,CLK,ow=9);mhand(c,940,1300-24*k,1.0,-.2,(.12*k,.8,.85,.8));mhand(c,140,1300,1.0,.2,(.3,.2,.25,.4))
    if k>.1:el(c,862,1140,40+70*(1-k),40+70*(1-k));col(c,(.8,.95,1),k);c.set_line_width(8);c.stroke()
    spot(c,540,900,520,1200,(0,.01,.05),.6)
    if u>e+.2:
        c.save();c.identity_matrix();v=back(u,e+.2,e+.5);c.translate(540,300);c.scale(v,v);rr(c,-455,-105,910,205,30);fs(c,hx('1f6f78'),9);txt(c,"Iratkozz fel,",0,-15,72,(1,.88,.4),'Poppins',ow=12);txt(c,"naponta három új történet!",0,65,56,(1,1,1),'Poppins',ow=12);c.restore()
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"Éjjel MINDIG égjen lámpa/az ablakodban.",'n2':"Akkor a Magas/nem jön be hozzád.",'n3':"Ezt írja a régi tábla is,|fent, a háztetők fölött.",'n4':"Bálint minden este/lámpát gyújtott.|A húga, Zoé/rettegett a sötéttől.",
'n5':"Egy viharos éjjel|az egész utcában/elment az áram.",'n6':"Csak Bálint elemes/lámpája égett tovább.",'k1':"– Akkor hozzánk/nem jöhet be, ugye?",'n7':"Odakint lépések.|Lassú, nagyon hosszú/lépések.",'n8':"A Magas elment/az első sötét ház előtt.|Elment a második előtt is.",'n9':"Az övék előtt/megállt.",
'b1':"– De hát ég a lámpa!",'n10':"Hosszú ujjak/koppantak az üvegen.",'n11':"Bálint magasabbra/emelte a lámpát.|A Magas/közelebb hajolt.|És mosolygott.",'b2':"– Nem fél a fénytől.|A fényre jön,/mint a lepke!",'k2':"– Ne kapcsold le!/Félek!",'b3':"– Fogd a kezem.|Én itt vagyok.",'n12':"És Bálint/lekapcsolta.",
'n13':"Csend.|Aztán a lépések/lassan továbbmentek.",'n14':"Reggel új sor/állt a táblán.|„És soha/ne kapcsold le.”",'n15':"Mondd, ki más/érne fel odáig?",'n16':"Most nálad is/világít valami.|Ott, a kezedben.",'n17':"Te lekapcsolnád?"}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        if not a-.03<=t<a+d+.4:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else a+d+.4
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'b':(.55,1,.85),'k':(1,.86,.3),'m':(.75,.9,1),'a':(.93,.76,1)}.get(k[0],(1,1,1));z=72;m=max(map(len,p));z=min(72,72*25/max(m,25))
                c.save();c.translate(540,1500);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.22+z*.35,z,kk,'Poppins',ow=20)
                c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.40*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)

def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in('Q','S') else 1,(e-t)/.3 if n in('P','R') else 1)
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
