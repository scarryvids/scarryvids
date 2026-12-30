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
# ---------------- scenes
SO=ST('eab487','cd8f62','33202c','5a3a48','curly','cf4a30','a5371f')
PA=ST('eab487','cd8f62','33202c','5a3a48','tots','9fd06a','7bab4b',tie=hx('e8503f'))
G0,G1,G2,G3=hx('071912'),hx('0f3226'),hx('1b5240'),hx('2f7a5c')
HN,HN2,HN3=hx('f0b63c'),hx('d8952a'),hx('ffd977')
TEE=(.97,.95,.80);DK=hx('04100b')
LG=[(k,EN[k]+g,d) for k,g,d in(('n4b',.05,1.1),('n6b',.0,1.2))]
def ja(t,a,d):return cl((t-a)*8)*cl((a+d-t)*6)*(.55+.45*sin((t-a)*2*pi*4.6)) if a<t<a+d else 0.
HL=[(EN['n2']-.02,1.7),(EN['n5']+.05,1.8),(EN['n7']+.75,1.1),(EN['n11']+.1,1.3)]
def vis_(t):return max(ja(t,a,d) for a,d in HL)
def grinm(c,x,y,w,t,op=1,a=1,ey=1,look=(0,0),lid=0,head=None,happy=0,rot=0):
    """the one who laughs back: a mouth far too wide, many square teeth"""
    c.save();c.translate(x,y+ (6*sin(t*31)*happy));c.rotate(rot)
    if head:el(c,0,-w*.28,w*1.16*head,w*1.12*head);fs(c,DK,8,hx('2c6a50'))
    glow(c,0,w*.05,w*1.5,(.75,1,.6),.22*a)
    dp=.16+.40*op
    def P():c.move_to(-w,-.38*w);c.curve_to(-.62*w,dp*w,.62*w,dp*w,w,-.38*w);c.curve_to(.56*w,.12*w,-.56*w,.12*w,-w,-.38*w);c.close_path()
    P();col(c,TEE,a);c.fill_preserve();c.save();c.clip();c.set_line_width(max(3,w*.014));col(c,hx('26382a'),a)
    n=11
    for i in range(-n+1,n):X=w*sin(i/n*pi/2)*1.0;c.move_to(X*.98,-w);c.line_to(X*1.0,w);c.stroke()
    m=(dp+.12)/2;c.move_to(-w,-.38*w);c.curve_to(-.6*w,m*w,.6*w,m*w,w,-.38*w);c.set_line_width(max(4,w*(.018+.05*happy)));c.stroke();c.restore()
    P();col(c,INK,a);c.set_line_width(max(4,w*.022));c.stroke()
    for q in(-1,1):c.move_to(q*w*.99,-.38*w);c.curve_to(q*w*1.03,-.44*w,q*w*1.02,-.50*w,q*w*.95,-.53*w);col(c,TEE,a);c.set_line_width(max(3,w*.02));c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    if ey:
        for q in(-1,1):
            ex,eyy=q*w*.44,-w*.72;r=w*.15
            if happy>.02:c.move_to(ex-r,eyy+r*.5);c.curve_to(ex-r*.6,eyy-r*.9,ex+r*.6,eyy-r*.9,ex+r,eyy+r*.5);col(c,TEE,a*ey);c.set_line_width(w*.05);c.stroke()
            else:
                el(c,ex,eyy,r,r*(1.08-lid));col(c,TEE,a*ey);c.fill()
                if lid<.8:el(c,ex+look[0]*r*.6,eyy+look[1]*r*.6,r*.26,r*.26);col(c,DK,a);c.fill()
    c.restore()
def dh(c,x,y,s,rot=0,curl=0,t=0,arm_=None,fl=1):
    global ICE,IC2
    o=ICE,IC2;ICE,IC2=hx('3d6b57'),hx('1f4435');chand(c,x,y,s,rot,curl,t,arm_,fl);ICE,IC2=o
def ha(c,x,y,s,t,n=4,k=TEE,seed=0,dx=60,dy=-190):
    q=random.Random(seed)
    for i in range(n):
        p=(t*.8+i/n)%1;X=x+dx*(i-(n-1)/2)*(1+p)+q.uniform(-20,20);Y=y+dy*p+q.uniform(-30,30)
        c.save();c.translate(X,Y);c.rotate(q.uniform(-.35,.35)+.1*sin(t*9+i));txt(c,"HA",0,0,s*(.7+.6*p),(*k,),'Poppins',ow=12);c.restore()
def num(c,t,u,s,x=190,y=420,z=360,a=0):
    w=back(u,a,a+.22)
    if u>a:c.save();c.identity_matrix();c.translate(x,y);c.scale(w,w);c.rotate(-.06);txt(c,s,0,0,z,HN3,'Poppins',ow=30);c.restore()
def hs(c,x,y,s,k,lit=1,rf='3b2a35',t=0,sil=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-70,-110,140,110);fs(c,hx(k),7);poly(c,[(-90,-106),(0,-190),(90,-106)]);fs(c,hx(rf),7);c.rectangle(34,-176,22,46);fs(c,hx(rf),5)
    if lit:glow(c,-22,-62,90,HN,.5)
    rr(c,-50,-88,54,50,4);fs(c,HN3 if lit else hx('16281f'),6)
    if sil:
        c.save();c.rectangle(-48,-86,50,46);c.clip();j=3*abs(sin(t*14));el(c,-23,-60-j,10,11);col(c,DK);c.fill();el(c,-23,-36-j,17,14);c.fill();el(c,-23,-57-j,4,3+2*abs(sin(t*14)));col(c,HN3);c.fill();c.restore()
    c.rectangle(18,-60,32,60);fs(c,hx('2a1c24'),6);c.restore()
def nsky(c,t,y0=-500,h=1700):
    vgrad(c,-900,y0,2900,h,[(0,G0),(.55,G1),(1,G2)]);q=random.Random(8)
    for i in range(70):X,Y=q.uniform(-700,1800),q.uniform(-400,760);el(c,X,Y,3.4,3.4);col(c,(.9,1,.85),.35+.35*sin(t*2+i));c.fill()
def town(c,t,up=1,op=.6,happy=0,look=(0,0),lid=0,sil=0,w=330):
    nsky(c,t);Y=lerp(1250,690,up);el(c,540,Y-90,w*1.22,w*1.18);fs(c,DK,10,hx('2c6a50'));grinm(c,540,Y,w,t,op,1,1,look,lid,None,happy,.02*sin(t*3))
    c.move_to(-900,1060);c.curve_to(-300,960,60,840,540,838);c.curve_to(1020,840,1400,960,2000,1060);c.line_to(2000,2400);c.line_to(-900,2400);c.close_path();fs(c,hx('174a37'),10)
    for i in range(11):
        X=-120+i*132;Yy=862+((X-540)/540)**2*92;poly(c,[(X-26,Yy+34),(X,Yy-46),(X+26,Yy+34)]);fs(c,hx('0d3024'),6)
    if up>.3:
        for q in(-1,1):dh(c,540+q*w*1.0,868,.95,q*.12,1.0,t+q,None,q)
    c.move_to(-900,1210);c.curve_to(0,1080,1000,1100,2000,1210);c.line_to(2000,2500);c.line_to(-900,2500);c.close_path();fs(c,hx('0f3528'),9)
    q=random.Random(3);K=['b8693f','a88a4a','7a8f6a','9a5a52','6f8a92']
    for r,(yy_,s,n) in enumerate(((1120,.62,9),(1265,.9,7),(1470,1.25,5))):
        for i in range(n):hs(c,540+(i-(n-1)/2)*(168,232,330)[r]+(r%2)*30,yy_+q.uniform(-14,14),s,K[(i*2+r)%5],q.random()<.75,['3b2a35','4a2f28','2c3a3a'][(i+r)%3])
    c.rectangle(-900,1470,2900,900);fs(c,hx('0a2219'),8)
    if sil:hs(c,250,1300,1.7,'c07a44',1,'4a2f28',t,1)
def street(c,t,op=0,up=1,gop=.6,happy=0,look=(0,0),lid=0,fg=1):
    nsky(c,t)
    for i,(x,k) in enumerate(((60,'8a5a48'),(1010,'5f7a72'))):hs(c,x,1010,2.5,k,i==0,'33262f')
    c.rectangle(-500,1000,2100,1300);fs(c,hx('14382b'),8);poly(c,[(430,1000),(650,1000),(900,2200),(180,2200)]);fs(c,hx('3b5a4b'),8)
    if up>0:
        Y=lerp(1250,700,up);c.move_to(300,1500);c.curve_to(280,900,360,Y+60,540,Y+40);c.curve_to(720,Y+60,800,900,780,1500);c.close_path();fs(c,DK,8,hx('2c6a50'))
        el(c,540,Y-70,270,275);fs(c,DK,8,hx('2c6a50'));grinm(c,540,Y+10,222,t,gop,1,1,look,lid,None,happy,.05*sin(t*2))
    F=hx('c9b98a');F2=hx('93865f')
    def pick(x,k=F):poly(c,[(x-34,1330),(x-34,930),(x,880),(x+34,930),(x+34,1330)]);fs(c,k,8)
    for x0,x1 in((-200,330),(760,1400)):
        for y in(1000,1220):c.rectangle(x0,y,x1-x0,34);fs(c,F2,7)
        x=x0+20
        while x<x1:pick(x);x+=84
    for x in(330,756):rr(c,x-30,830,60,520,8);fs(c,F2,9);el(c,x,822,40,34);fs(c,F2,8)
    c.save();c.translate(360,0);c.transform(C.Matrix(1-.74*op,.16*op,0,1,0,0))
    for y in(990,1210):c.rectangle(0,y,366,34);fs(c,F2,7)
    c.move_to(20,1230);c.line_to(346,1005);col(c,INK);c.set_line_width(34);c.stroke_preserve();col(c,F2);c.set_line_width(20);c.stroke()
    for i in range(4):pick(48+i*90)
    el(c,336,1100,14,14);fs(c,HN,6);c.restore()
    if up>.5 and fg:
        for x,q in((250,1),(830,-1)):dh(c,x,880,1.0,0,.95,t+q,None,q)
    c.rectangle(-500,1345,2100,900);fs(c,hx('0c271d'),8)
def bunny(c,x,y,s,rot=0,t=0,lift=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);k,k2=hx('f3e4e8'),hx('e59ab0')
    for q in(-1,1):
        c.save();c.translate(q*22,-150);c.rotate(q*(.22 if not(lift and q<0) else .05));el(c,0,-70,21,78);fs(c,k,7);el(c,0,-64,9,54);col(c,k2);c.fill();c.restore()
    el(c,0,-34,52,56);fs(c,k,8)
    for q in(-1,1):el(c,q*58,-52,15,30,q*-.7);fs(c,k,7);el(c,q*32,10,26,16);fs(c,k,7)
    el(c,0,-120,58,52);fs(c,k,8)
    for q in(-1,1):el(c,q*22,-126,8,8);col(c,INK);c.fill()
    c.move_to(-8,-108);c.line_to(8,-108);c.line_to(0,-99);c.close_path();col(c,k2);c.fill();c.move_to(0,-99);c.line_to(0,-88);col(c,INK);c.set_line_width(4);c.stroke();rr(c,-34,-82,68,18,8);fs(c,hx('e8503f'),5);c.restore()
def jolly(c,x,y,R,s,m,rot=0):
    """really laughing child: arched eyes, wide open mouth (no teeth row)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(R/100,R/100)
    for q in(-1,1):
        el(c,q*39,4,33,40);col(c,s['sk']);c.fill();c.move_to(q*39-25,12);c.curve_to(q*39-14,-22,q*39+14,-22,q*39+25,12);col(c,INK);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();el(c,q*62,36,20,13);col(c,(.95,.4,.35),.45);c.fill()
    d=26+26*m
    def P():c.move_to(-44,36);c.curve_to(-20,42,20,42,44,36);c.curve_to(42,36+d*1.35,-42,36+d*1.35,-44,36);c.close_path()
    P();fs(c,(.38,.06,.1),7);c.save();P();c.clip();el(c,0,40+d*1.05,26,16);col(c,(.93,.42,.45));c.fill();c.restore();c.restore()
def soma(c,x,y,s,t,hands=None,over=None,legs=0,bk=0,jl=None,funny=0,**h):
    def ov(c):
        if not bk:
            for i in range(3):el(c,0,-250+i*42,7,7);fs(c,HN3,4)
        if jl is not None:jolly(c,0,-388,100,SO,jl)
        if funny:
            c.save();c.translate(0,-388)
            for q in(-1,1):el(c,q*66,44,40*funny,36*funny);fs(c,SO['sk'],6);el(c,q*72,46,20,15);col(c,(.95,.35,.3),.6);c.fill();el(c,q*39,2,29,35);fs(c,(1,1,1),6);el(c,q*39-q*17,8,11,12);col(c,INK);c.fill()
            c.restore()
        if over:over(c)
    person(c,x,y,s,SO,t,0,hands,bk=bk,h={**dict(lid=blink(t)),**h},legs=legs,over=ov)
def panna(c,x,y,s,t,hands=((-60,-170),(60,-170)),bk=0,jl=None,bub=0,tear=0,puff=0,sw=0,dy=0,over=None,**h):
    c.save();c.translate(x,y);c.scale(s,s);c.translate(0,dy);tl=h.get('tilt',0)
    c.save();c.translate(0,-388);c.rotate(tl)
    for q in(-1,1):
        a=q*(.55+.06*sin(t*3+q)+sw*.18*sin(t*28));c.save();c.translate(q*84,-74);c.rotate(a);el(c,0,-58,36,62);fs(c,PA['hr'],7);el(c,q*-8,-66,9,30);col(c,PA['hl']);c.fill();rr(c,-24,-12,48,24,10);fs(c,PA['tie'],6);c.restore()
    c.restore();c.save();c.translate(0,-62);c.scale(.8,.8);body(c,PA,bk)
    if not bk:el(c,0,-186,32,26);fs(c,HN3,5);el(c,20,-206,17,16);fs(c,HN3,5);poly(c,[(34,-208),(52,-202),(34,-196)]);fs(c,hx('ef8a3a'),4);el(c,23,-209,3,3);col(c,INK);c.fill()
    for q,hh in zip((-1,1),hands):limb(c,[(q*62,-264),(q*108,(-262+hh[1])/2+20),hh],34,PA['td'] if q>0 else PA['top']);el(c,hh[0],hh[1],22,22);fs(c,PA['sk'])
    c.restore();hd(c,0,-388,100,PA,**{**dict(ang=pi if bk else 0,lid=blink(t+1.3)),**h})
    c.save();c.translate(0,-388);c.rotate(tl)
    if puff:
        for q in(-1,1):el(c,q*68,46,38*puff,34*puff);fs(c,PA['sk'],6);el(c,q*74,48,18,13);col(c,(.95,.35,.3),.5);c.fill()
        el(c,0,60,13+4*puff,14+5*puff);fs(c,(.35,.06,.1),6)
    if tear:
        for q in(-1,1):p=(tear*1.1+(.3 if q>0 else 0))%1;el(c,q*48,34+60*p,8,12);fs(c,(.72,.92,1),4);el(c,q*39,28,20,6);col(c,(.8,.95,1),.9);c.fill()
    if bub>0:r=74*bub;el(c,14+r*.55,40+r*.8,r,r);col(c,(.70,.95,.9),.42);c.fill_preserve();col(c,INK);c.set_line_width(6);c.stroke();el(c,14+r*.25,40+r*.4,r*.2,r*.28,.6);col(c,(1,1,1),.9);c.fill()
    c.restore()
    if jl is not None:jolly(c,0,-388,100,PA,jl,tl)
    if over:over(c)
    c.restore()
def win_(c,t,x,y,w,h,g=0,gx=0,happy=0,far=1):
    rr(c,x,y,w,h,12);fs(c,G1,12);c.save();c.rectangle(x+4,y+4,w-8,h-8);c.clip();nsky(c,t,y-50,h+100)
    if far:el(c,x+w*.5,y+h*1.05,w*.95,h*.42);fs(c,hx('174a37'),7)
    if g:el(c,x+w*.5+gx,y+h*.46,w*.52,w*.55);fs(c,DK,6,hx('2c6a50'));grinm(c,x+w*.5+gx,y+h*.58,w*.38,t,.6,1,1,(.6,.1),0,None,happy)
    c.restore();c.move_to(x+w/2,y);c.line_to(x+w/2,y+h);c.move_to(x,y+h*.5);c.line_to(x+w,y+h*.5);col(c,hx('fff1cf'));c.set_line_width(13);c.stroke();rr(c,x-24,y+h-8,w+48,28,6);fs(c,hx('fff1cf'),7)
    for q in(-1,1):
        X=x+w/2+q*(w/2+14);c.move_to(X-44,y-36);c.line_to(X+44,y-36);c.curve_to(X+16,y+h*.4,X+42,y+h*.7,X+32,y+h+90);c.line_to(X-34,y+h+90);c.curve_to(X-46,y+h*.7,X-18,y+h*.4,X-44,y-36);c.close_path();fs(c,hx('3f8f5b'),8)
def groom(c,t,kids=None,under=None,g=0,gx=0,happy=0,bun=None,lamp=1,flat_=0,mid=None):
    vgrad(c,-600,-500,2300,1850,[(0,hx('b8791f')),(.55,hx('e3a433')),(1,hx('f0bb52'))])
    for i in range(18):
        for j in range(12):X=-560+i*130+(j%2)*65;Y=-440+j*140;el(c,X-9,Y,7,19,.6);col(c,hx('fbe0a0'),.55);c.fill();el(c,X+9,Y,7,19,-.6);c.fill()
    win_(c,t,85,330,290,380,g,gx,happy)
    rr(c,560,560,440,28,6);fs(c,hx('7a4a2a'),7)
    for i,(w,h,k) in enumerate(((36,116,'3f8f5b'),(44,136,'cf4a30'),(32,104,'fff1cf'),(40,126,'2f7f86'))):c.rectangle(584+(0,39,86,121)[i],560-h,w,h);fs(c,hx(k),6)
    el(c,830,512,46,46);fs(c,hx('cf4a30'),7);c.move_to(786,505);c.curve_to(810,480,850,480,874,505);col(c,(1,1,1),.8);c.set_line_width(9);c.stroke();poly(c,[(905,558),(905,500),(935,470),(965,500),(965,558)]);fs(c,hx('2f7f86'),6)
    rr(c,640,250,230,190,8);fs(c,hx('fff6de'),8);c.save();c.translate(755,425);c.scale(.27,.27);monster(c,0,0,1,0,smile=1);c.restore()
    if lamp:glow(c,520,820,900,(1,.9,.5),.35)
    c.rectangle(-600,1255,2300,1300);fs(c,hx('6b4630'),9)
    for i in range(1,7):c.move_to(-600,1255+i*i*14+30*i);c.line_to(1700,1255+i*i*14+30*i);col(c,INK,.3);c.set_line_width(5);c.stroke()
    # bed
    W1=hx('2f7f86');W2=hx('235f66')
    rr(c,1010,700,80,640,26);fs(c,W1,9);rr(c,190,900,66,440,24);fs(c,W1,9);el(c,223,890,36,36);fs(c,W2,8)
    c.rectangle(250,1140,770,190);col(c,(.02,.05,.035));c.fill()
    if under:c.save();c.rectangle(256,1140,756,186);c.clip();under(c);c.restore()
    rr(c,240,1000,790,110,26);fs(c,hx('fff6de'),8);rr(c,850,900,190,130,50);fs(c,(1,.99,.95),9)
    if kids:kids(c)
    if flat_:c.move_to(250,1010);c.curve_to(450,985,650,985,840,1000);c.line_to(850,1150)
    else:c.move_to(250,1035);c.curve_to(330,1000,460,985,560,1010);c.curve_to(660,985,760,1000,850,1035);c.line_to(860,1150)
    for i in range(8):X=860-i*76.5;c.curve_to(X-16,1174,X-60,1174,X-76.5,1150)
    c.close_path();quil(c)
    if mid:mid(c)
    if bun:bunny(c,*bun,t=t)
def quil(c):
    p=c.copy_path();c.new_path();c.append_path(p);fs(c,hx('3f8f5b'),9);c.save();c.append_path(p);c.clip()
    for i in range(11):
        for j in range(4):
            if (i+j)%2:c.rectangle(240+i*62,970+j*58,62,58);col(c,hx('2f7048'),.8);c.fill()
            else:el(c,271+i*62,999+j*58,9,9);col(c,HN3);c.fill()
    c.restore();c.append_path(p);col(c,INK);c.set_line_width(9);c.stroke()
def dk(c,a=.25):dim(c,(.0,.06,.04),a)
def vig(c,x=540,y=850,a=.5,r=460):spot(c,x,y,r,1100,(.0,.04,.02),a)
KP=dict(x=415,y=1140,s=1.0);PP=dict(x=690,y=1152,s=.84)
def hud(c,t):
    if S0['K']<=t<S1['K']:return
    if t<S0['D'] or t>EN['m2']+.1:return
    on=[t-VO['n5'],t-VO['n7'],-1]
    for i in range(3):
        x,y=100+i*112,235;w=back(on[i],0,.25) if on[i]>0 else 1;big=1+(1.2*max(0,1-on[i]/.5) if on[i]>0 else 0)
        c.save();c.translate(x,y);c.scale(big,big);el(c,0,0,46,46);fs(c,HN if on[i]>0 else hx('12241c'),8);txt(c,str(i+1),0,19,54,DK if on[i]>0 else hx('6d8f7e'),'Poppins');c.restore()
# ---------------- scenes
def sA(c,t,u):
    p=ss(u,0,2.9);cam(c,1.0+.09*p,540,900,3*sin(t*37),0);vgrad(c,-500,-500,2100,2800,[(0,G0),(.5,G1),(1,G0)]);glow(c,540,1130,900,(.4,1,.5),.22)
    c.move_to(40,2300);c.curve_to(-60,900,120,70,540,70);c.curve_to(960,70,1140,900,1040,2300);c.close_path();fs(c,DK,9,hx('2c6a50'))
    lk=(.7*sin(t*2.2),.55);bl=1 if 1.5<u<1.6 else 0
    for q in(-1,1):
        el(c,540+q*150,205,58,62*(1-.9*bl));col(c,TEE);c.fill()
        if not bl:el(c,540+q*150+lk[0]*26,205+lk[1]*24,17,17);col(c,DK);c.fill()
    grinm(c,540,1130,lerp(395,455,p),t,.45+.35*abs(sin(t*5)),1,0,happy=.5+.5*sin(t*11))
    c.save();c.translate(540,600);c.rotate(.018*sin(t*4));rr(c,-430,-330,860,640,34);fs(c,HN,14);rr(c,-400,-300,800,580,22);col(c,hx('a01e14'));c.set_line_width(16);c.stroke()
    txt(c,"NEVETNI",0,-110,150,hx('a01e14'),'Poppins');txt(c,"TILOS",0,72,190,hx('a01e14'),'Poppins');txt(c,"20:00 UTÁN",0,190,104,DK,'Poppins');txt(c,"HOMÁLYVÁR",0,254,44,hx('7a4a14'),'Poppins');c.restore()
    for q in(-1,1):dh(c,540+q*(500+14*sin(t*2.6+q)),800+14*sin(t*4+q),1.2,q*-1.35,.22+.12*sin(t*4+q),t,(540+q*640,1120),q)
    vig(c,540,860,.4,620)
def sB(c,t,u):
    b=EN['n2']-S0['B']-.55;z=ss(u,b-.15,b+.25);h=vis_(t);cam(c,lerp(1.75,1.12,z)+.04*max(0,u-b),lerp(290,540,z),lerp(1190,900,z));town(c,t,lerp(.15,1,z),.45+.5*h,h,sil=1)
    if u>b+.3:ha(c,540,520,92,t,4,seed=1,dx=190,dy=-170)
    vig(c,540,860,.35,560)
def sCa(c,t,u):cam(c,1.25+.05*u,540,770);town(c,t,1,.45+.3*abs(sin(t*8)),0,(.6*sin(u*3),.5));num(c,t,u,"1",160,400,300);vig(c)
def sCb(c,t,u):cam(c,1.16+.05*u,540,890);street(c,t,.0,lerp(.55,1,ss(u,0,.5)),.5+.3*abs(sin(t*8)),0,(.7*sin(u*3),.3));num(c,t,u,"2",180,470);vig(c)
def sCc(c,t,u):
    cam(c,1.25+.25*ss(u,.1,1.6),620,lerp(1000,1080,ss(u,.1,1.6)));groom(c,t,None,lambda c:(glow(c,630,1240,420,(.5,1,.5),.35),grinm(c,630,1238,232,t,.35+.12*abs(sin(t*8)),1,0)),flat_=1);num(c,t,u,"3",180,470);dk(c,.22);vig(c,600,1050,.55)
def sD(c,t,u):
    b=EN['n4a']-S0['D']+.12;k=ss(u,.2,b)*(1+.03*sin(t*9)) if u<b else 0;pl_=ss(u,.5,2.4)
    cam(c,1.42,600,1045);groom(c,t,lambda c:(soma(c,**KP,t=t,look=(1,.2),ang=.4,wide=.4*k,smile=.5),panna(c,**PP,t=t,bub=1.25*k,look=(.2,.9),wide=.3,smile=1,sw=1 if u>b else 0,mouth=.5 if u>b else 0)),lambda c:grinm(c,330,1262,70,t,.3,.55,0),bun=(lerp(560,520,pl_),1360,.8,-.28*pl_,))
    x=lerp(560,520,pl_);dh(c,x-105,1235+8*sin(t*6),.62,.9,.7,t,(330,1230))
    if u>b:burst(c,730,860,95,1-ss(u,b,b+.3),(.8,1,.95))
    vig(c,600,900,.3)
def sDb(c,t,u):
    a=.05+D['n4b'][0]*.25;m=.5+.5*sin(t*29);q=ss(u,a,a+.2);cam(c,1.75+.05*u,420,800,0,10*m*q)
    groom(c,t,lambda c:(panna(c,**PP,t=t,look=(-.9,-.1),smile=1,ang=-.3,mouth=.2),soma(c,**KP,t=t,hands=[(-60,-215),(60,-215)],tilt=0,jl=m if u>a else None,smile=1)))
    if q>.5:ha(c,420,560,60,t,3,HN3,2,150,-130)
def sE(c,t,u):
    b=EN['n5']-S0['E']-.25;h=vis_(t)
    if u<b:
        cam(c,1.05+.03*u,540,900,*shk(u,.3,.4,14));vgrad(c,-600,-500,2300,2900,[(0,hx('b8791f')),(1,hx('e3a433'))])
        rr(c,150,240,780,860,16);fs(c,G1,16);c.save();c.rectangle(160,250,760,840);c.clip();c.translate(540,690);c.scale(.82,.82);c.translate(-540,-800);town(c,t,ss(u,.75,1.5),.5,0,(0,.5));c.restore()
        c.move_to(540,240);c.line_to(540,1100);c.move_to(150,620);c.line_to(930,620);col(c,INK);c.set_line_width(34);c.stroke_preserve();col(c,hx('fff1cf'));c.set_line_width(20);c.stroke();rr(c,100,1085,880,50,8);fs(c,hx('fff1cf'),9)
        for q in(-1,1):X=540+q*440;rr(c,X-75,160,150,1100,50);fs(c,hx('3f8f5b'),10);c.move_to(X-20,190);c.line_to(X-26,1230);col(c,hx('2f7048'));c.set_line_width(16);c.stroke()
        soma(c,375,1640,1.25,t,bk=1);panna(c,735,1600,1.02,t,bk=1);dk(c,.16)
    else:cam(c,1.32+.07*(u-b),540,800,10*sin(t*43)*h,0);town(c,t,1,.45+.55*h,h);ha(c,720,400,96,t,3,seed=4,dx=150,dy=-110)
    if u<b:num(c,t,u,"1",540,640,520,.28) if u<1.0 else None
    vig(c,540,860,.4,520)
def sF(c,t,u):
    q=back(u,.15,.4);cam(c,1.85+.06*u,420,790,2*sin(t*40),0);groom(c,t,lambda c:(panna(c,**PP,t=t,look=(-.9,-.1),smile=1,ang=-.3),soma(c,**KP,t=t,wide=1,brow=.9,look=(.9*sin(u*5),0),hands=[(lerp(-90,-26,q),lerp(-200,-326,q)),(lerp(90,28,q),lerp(-200,-322,q))])));dk(c,.12);vig(c,540,850,.4)
def sFb(c,t,u):
    b=.05+D['n6b'][0]*.52;m=.5+.5*sin(t*33)
    if u<b:cam(c,2.0+.1*u,415,770,5*sin(t*30),0);groom(c,t,lambda c:soma(c,**KP,t=t,funny=1+.12*sin(t*12),tilt=0,hands=[(-24,-328),(26,-324)]));vig(c,540,850,.3)
    else:cam(c,2.0+.06*u,690,800,0,9*m);groom(c,t,lambda c:panna(c,**PP,t=t,jl=m,sw=1,hands=((-70,-330),(70,-330)) if 0 else ((-50,-200),(50,-200))));ha(c,690,560,56,t,3,HN3,5,150,-110)
def sG(c,t,u):
    b=EN['n7']-S0['G']+.55;o=ss(u,1.0,b);h=vis_(t)
    if u<b:cam(c,1.05+.05*u,540,930,*shk(u,.3,.4,14));street(c,t,o,ss(o,.35,1)*.55,.4,0,(0,.3),.0,0)
    else:v=u-b;cam(c,1.35+.1*v,540,800,9*sin(t*43)*h,0);street(c,t,1,lerp(.6,1,ss(v,0,.35)),.4+.6*h,h);ha(c,720,430,84,t,3,seed=7,dx=150,dy=-110)
    if u<1.0:num(c,t,u,"2",540,700,520,.28)
    vig(c,540,860,.45,480)
def sH(c,t,u):
    p=ss(u,.2,2.9);cam(c,1.38+.1*p,500,860)
    groom(c,t,lambda c:panna(c,640,1172,.95,t,puff=.25+.95*p,wide=.4+.5*p,brow=-.3,look=(0,-.3*p),dy=-26*p,tilt=-.05*p,sw=.4*p,hands=((-80,-190-40*p),(80,-190-40*p))),g=1,gx=lerp(300,10,ss(u,.5,1.5)),happy=0);dk(c,.14);vig(c,540,860,.4)
def sI(c,t,u):
    cam(c,1.9+.05*u,430,790);groom(c,t,lambda c:soma(c,**KP,t=t,mouth=talk('k1',t)*.8,look=(1,.1),brow=.95,ang=.35,wide=.5,hands=[(-70,-200),(84,-318)]),g=1);dk(c,.18);vig(c,540,850,.5)
def sJ(c,t,u):
    q=ss(u,.3,.9);cam(c,2.0+.07*u,690,800);groom(c,t,lambda c:panna(c,**PP,t=t,brow=1*q,smile=lerp(.6,-1.6,q)+.25*sin(t*22)*q,look=(-.2,.5*q),lid=.25*q,tear=max(.01,u-.8)*.6 if u>.8 else 0,tilt=.06*q));dk(c,.24);vig(c,540,850,.5)
def sK(c,t,u):
    b=EN['n10']-S0['K']+.0;z=ss(u,b,b+.8);cam(c,lerp(1.4,1.75,z),lerp(520,500,z),lerp(860,1130,z))
    e=ss(u,b+.05,b+.75);x=lerp(500,430,e)
    groom(c,t,lambda c:(panna(c,**PP,t=t,brow=.9,smile=-1,look=(-.5,.4)),soma(c,**KP,t=t,lid=1 if u<b+.3 else 0,smile=1.2,mouth=.35*(u<b),hands=[(-60,-200),(20,-210)])),lambda c:(bunny(c,x,1330,.62,-.9-.3*e),dh(c,x-120,1262,.6,1.2,.8,t,(270,1300))) if e<.98 else None);dk(c,.24);vig(c,540,860,.55)
def sL(c,t,u):
    b=.15+D['n11'][0]*.42;h=vis_(t)
    if u<b:
        cam(c,1.5+.05*u,540,830);w=ss(u,.35,.6);groom(c,t,lambda c:(panna(c,**PP,t=t,brow=.8,wide=.9*w,look=(-.2,1*w),smile=0),soma(c,**KP,t=t,wide=1*w,brow=.9,look=(.3,1*w),mouth=.15*w,smile=1-w)),lambda c:grinm(c,560,1262,150,t,.3,.9*w,0));dk(c,.28);vig(c,540,850,.55)
    else:
        v=u-b;cam(c,1.55+.12*v,620,1170);groom(c,t,None,lambda c:(glow(c,620,1240,460,(.5,1,.5),.35),grinm(c,620,1238,lerp(70,240,ss(v,.0,1.5)),t,lerp(.1,.40,ss(v,0,1.4))+.08*h,1,0,happy=h)),mid=lambda c:[dh(c,620+q*245,lerp(1290,1345,ss(v,.9,1.5)),.62*ss(v,.9,1.3)+.01,pi-q*.25,.25+.25*sin(t*5+q),t,None,q) for q in(-1,1)] if v>.9 else None);dk(c,.2);vig(c,540,860,.6,430)
def sM(c,t,u):
    m=max(talk('m1',t),talk('m2',t));e=EN['m2']-S0['M'];cam(c,1.0+.05*u,540,900,2.5*sin(t*27),0);c.rectangle(-300,-300,1700,2600);col(c,hx('030b08'));c.fill();glow(c,540,1000,900,(.3,.9,.45),.20)
    c.rectangle(-300,-300,1700,440);fs(c,hx('235f66'),8)
    for i in range(6):c.rectangle(-200+i*240,-300,60,440);fs(c,hx('2f7f86'),6)
    el(c,540,985,520,500);fs(c,DK,9,hx('2c6a50'));grinm(c,540,1130,430,t,.42+.55*m,1,1,(.5*sin(t*1.1),-.1),1 if (u%2.3)<.09 else 0)
    j=26*m*sin(t*19);X,Y=880,1010+j;bunny(c,X,Y+150,1.05,.10*sin(t*7),t,1);dh(c,X,Y+185,1.1,.0,1.1,t,(1120,1560))
    dh(c,150,1290,1.4,.35,.35+.2*sin(t*3),t,(-60,1650))
    v=u-e-.12
    if v>0:
        for i,(s,z,y,k) in enumerate((("NEVETSZ,",128,330,HN3),("vagy",70,425,(1,1,1)),("CSENDBEN MARADSZ?",82,530,(.70,1,.72)))):
            w=back(v,i*.16,i*.16+.2)
            if v>i*.16:c.save();c.identity_matrix();c.translate(540,y);c.scale(w,w);txt(c,s,0,0,z,k,'Poppins',ow=26);c.restore()
    vig(c,540,860,.3,640)
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"Ebben a városban/este nyolc után|TILOS NEVETNI.",'n2':"Mert valaki/VISSZANEVET.",'n3a':"Elsőre a domb mögül.",'n3b':"Másodszorra/az utcádból.",'n3c':"Harmadszorra/A SZOBÁDBÓL.",
'n4a':"Panna ma este/orral fújt buborékot.",'n4b':"Soma/elnevette magát.",'n5':"EGY.|A domb mögül/visszanevettek.",'n6a':"Soma befogta/a száját.",'n6b':"Olyan képet vágott,|hogy Panna/kacagott föl.",
'n7':"KETTŐ.|Odakint nyikordult/a kapu.",'n8':"Panna már vette/a levegőt|a harmadikhoz.",'k1':"– Panna!|Elveszett a nyuszid.",'n9':"Panna szája/legörbült.|Csend.",'n10':"Soma/megkönnyebbült.",
'n11':"Az ágy alól ekkor|kuncogni kezdett/valaki.",'m1':"– Ez jó volt.",'m2':"– Még egyet!"}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        en=min([a+d+.4]+[x-.035 for x in T.values() if x>a+.01])
        if not a-.03<=t<en:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else en
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'k':(1,.80,.25),'m':(.62,1,.62)}.get(k[0],(1,1,1));z=72;m=max(map(len,p));c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(72);z=min(72,72*900/max(900,max(c.text_extents(l)[4] for l in p)))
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
