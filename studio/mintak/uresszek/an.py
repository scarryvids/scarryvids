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
def sA(c,t,u):
    p=ss(u,0,2.6);cam(c,1.07-.05*p,540,lerp(960,930,p));room(c,t,tr=1);mirror(c,t);chair(c,540,1290,1.12)
    ad(c,178,1425,1.17,'na',ang=-.42,look=(-.9,.35),lid=blink(t+1),smile=.3);ad(c,902,1425,1.17,'gp',ang=.42,look=(.9,.35),lid=blink(t+.3))
    tabl(c,1180);candle(c,330,1215,1,1,.12*sin(t*2),t);b=bite(u+.75,1.7);dish(c,130,1240,.85,1);dish(c,950,1240,.85,1);emptyset(c,t,(600-20*b,lerp(1150,880,b),1.0,lerp(2.7,2.9,b)*1+.1*sin(t*6),b>.12),.8);spot(c,540,900,560,1250,(.08,0,.02),.5)
def sA2(c,t,u):
    p=ss(u,.0,2.2);j=.0;cam(c,1.02+.06*p,540,930);room(c,t);mirror(c,t);chair(c,540,1290,1.12);q=ss(u,.15,.5)
    ad(c,178,1425,1.17,'na',[(-98,-152),(lerp(98,18,q),lerp(-152,-318,q))],ang=-.1,look=(lerp(-.9,.0,q),.0),brow=.7*q,wide=.3*q);ad(c,902,1425,1.17,'gp',ang=.42,look=(1,.3),lid=.35)
    tabl(c,1180);candle(c,330,1215,1,1,.35*q,t);dish(c,130,1240,.85,1);dish(c,950,1240,.85,1);emptyset(c,t,(560,1000+10*sin(t*3),1.0,2.9+.08*sin(t*5),1),.75);spot(c,540,880,460,1150,(.08,0,.02),.62)
def split(c,t,top,bot,k=1):
    o=900*(1-k);c.save();poly(c,[(0,0),(W,0),(W,800+o),(0,880+o)]);c.clip();top(c);c.restore();c.save();c.translate(0,900*(1-k));poly(c,[(0,880),(W,800),(W,H),(0,H)]);c.clip();bot(c);c.restore();c.move_to(-20,881+900*(1-k));c.line_to(W+20,799+900*(1-k));col(c,INK);c.set_line_width(34);c.stroke_preserve();col(c,GOLD);c.set_line_width(16);c.stroke()
def sB(c,t,u):
    a=T['n3']+D['n3'][0]*.36-S0['B'];k=ss(u,a-.1,a+.25);b=bite(u,1.6)
    def top(c):
        c.translate(0,-520*k+(1-k)*20);room(c,t,mini=700);vili(c,540,1530,1.75,t,[(-98,-152),(lerp(110,30,b),lerp(-190,-318,b))],mouth=.8*ss(b,.6,.95),look=(.3*(1-b),.5),smile=.7,ang=.05,over=lambda c:fork(c,lerp(80,14,b),lerp(-250,-340,b),.6,-.5,b<.96 and b>.1));tabl(c,1290);dish(c,500,1315,1.1,.7);cup(c,250,1330,1.1,.8);candle(c,900,1320,.9,1,0,t);breath(c,715,970,t)
    def bot(c):c.translate(0,190);room(c,t,win=0,tr=0);mirror(c,t);chair(c,540,1240,1.1);tabl(c,1130);candle(c,250,1165,1,1,.2*sin(t*2),t);emptyset(c,t,(620-50*b,lerp(1090,800,b),1.1,lerp(2.6,2.95,b),b>.12),.7,y=1130)
    split(c,t,top,bot,k)
def sC(c,t,u):
    v=T['n4']-S0['C'];q=ss(u,v+.1,v+.6)-ss(u,v+1.5,v+1.9);lv=.85-.45*ss(u,v+.6,v+1.5);m=v+D['n4'][0]*.55;lv2=.85-.45*ss(u,m,m+1.3);up=ss(u,m-.2,m+.1)-ss(u,m+1.3,m+1.6)
    def top(c):
        c.translate(0,-520);room(c,t,mini=700);vili(c,540,1530,1.75,t,[(lerp(-150,-34,q),lerp(-160,-296,q)),(98,-152)],look=(.75 if u>m else 0,.4),mouth=0,smile=.4,wide=.45*ss(u,m+.3,m+.7),over=lambda c:cup(c,lerp(-155,-22,q),lerp(-120,-282,q),.62,lv,.55*q));tabl(c,1290);dish(c,500,1315,1.1,.6);candle(c,900,1320,.9,1,0,t);breath(c,715,970,t,1,.5*(1-q))
    def bot(c):c.translate(0,190);room(c,t,win=0,tr=0);mirror(c,t);chair(c,540,1240,1.1);tabl(c,1130);candle(c,250,1165,1,1,.2*sin(t*2),t);dish(c,480,1160,1.15,.6);fork(c,320,1150,.8,1.4);cup(c,740,1166-120*up,1.5,lv2,-.42*up,rip=up,t=t)
    split(c,t,top,bot)
KN=lambda u,a:max(0,1-abs(u-a)/.09)+max(0,1-abs(u-a-.38)/.09)
def sD(c,t,u):
    a=E_['n5']-S0['D']+.12;k=KN(u,a);z=1.12+.05*u;cam(c,z,540,900,0,5*k);room(c,t,mini=720);r=ss(u,.1,.6);vili(c,540,1530,1.75,t,[(-98,-152),(lerp(98,120,r),lerp(-152,-228+76*k-20*(1-k)*0,r))],look=(.9*ss(u,a-.6,a-.3),.25),brow=.6,ang=.25*ss(u,a-.6,a-.2));tabl(c,1290);dish(c,430,1320-7*k,1.1,.5);candle(c,150,1320,.95,1,.1,t);breath(c,725,970,t)
    if k>.3:
        for i in range(5):an=-pi*(.15+.7*i/4);x,y=750,1235;c.move_to(x+70*cos(an),y+60*sin(an));c.line_to(x+110*cos(an),y+95*sin(an));col(c,(1,.95,.7),k);c.set_line_width(9);c.stroke()
def sE(c,t,u):
    a=E_['n6']-S0['E']+.12;k=KN(u,a);z=1.35+.05*u;cam(c,z,540,1050,0,14*k);room(c,t,win=0,tr=0);mirror(c,t);chair(c,540,1290,1.12);tabl(c,1180);candle(c,290,1215,1,1,.3*k+.1*sin(t*2),t);emptyset(c,t,(370,1215-18*k,.9,1.45),.6,.4,24*k,rip=1 if u>a-.05 else 0);spot(c,540,950,430,1100,(.08,0,.02),.65)
    if k>.3:
        for i in range(5):an=-pi*(.1+.8*i/4);x,y=540,1130;c.move_to(x+190*cos(an),y+80*sin(an));c.line_to(x+250*cos(an),y+120*sin(an));col(c,(1,.95,.7),k);c.set_line_width(9);c.stroke()
def sF(c,t,u):
    cam(c,1.04+.02*u,540,900);room(c,t,tr=0,mini=760);s=ss(t,T['a1']-.1,T['a1']+.3);k=talk('k1',t);a=talk('a1',t);sad=ss(t,T['a1']+D['a1'][0]*.5,T['a1']+D['a1'][0]*.65)
    ad(c,330,1560,1.65,'na',[(-98,-152),(lerp(98,150,s),lerp(-152,-250,s))],ang=.35,look=(.8,.2+.3*sad),mouth=a,brow=.5*s*(1-2*sad),smile=.3,lid=max(blink(t),.3*sad));vili(c,790,1560,1.4,t,[(-98,-152),(98,-152)],ang=-.4,look=(-.8,-.4),mouth=k,brow=-.5,wide=.3)
    tabl(c,1300);dish(c,300,1330,1.1,1);dish(c,800,1330,1,.5);candle(c,560,1340,.9,1,.25*s,t);breath(c,632,1105,t,-1)
def sG(c,t,u):
    a=E_['n7']-S0['G'];g=ss(u,a-.75,a-.45);cam(c,1.02+.12*ss(u,a-.5,a+.9),540,880);room(c,t,win=1,tr=1)
    for i,(k,x,y) in enumerate((('gp',190,1500),('il',540,1460),('na',890,1500))):ad(c,x,y,1.4,k,ang=[.25,0,-.25][i]*g,look=((0,.0) if g>.5 else (0,.9)),smile=.2+.8*g,lid=0 if g>.5 else .35,wide=.25*g)
    tabl(c,1270);[dish(c,x,1310,1,1) for x in(190,540,890)];candle(c,365,1300,.9,1,.1,t);candle(c,715,1300,.9,1,-.1,t);spot(c,540,850,500,1150,(.08,0,.02),.35+.25*g)
def sH(c,t,u):
    a=E_['n8']-S0['H'];g=ss(u,a-1.3,a-.2);r=ss(u,1.3,2.);cam(c,1.05+.22*ss(u,a-1.8,a),540,880);room(c,t,mini=720);vili(c,540,1530,1.75,t,[(-98,-152),(lerp(98,130*(1-.1*g),r),lerp(-152,-262,r))],ang=1.0*g,look=(lerp(-.2,.6,g),lerp(.5*r,.1,g)),smile=lerp(-.7,.4,r),brow=-.6);tabl(c,1290);dish(c,430,1320,1.1,.45)
    if r>.05:bejgli(c,540+1.75*lerp(98,117,r)+6,1530+1.75*lerp(-152,-262,r)-46,1.15,-.1)
    candle(c,150,1320,.95,1,.75*g,t);candle(c,960,1320,.95,1,.75*g,t);breath(c,725+10*g,985,t);spot(c,540,850,480,1150,(.05,0,.05),.5*g)
def sI(c,t,u):
    e=T['n9']-S0['I'];p=ss(u,.05,.7);cam(c,1.12+.03*u,540,1015);room(c,t);mirror(c,t);chair(c,540,1290,1.12);tabl(c,1180);f=cl((u-e+.45)/.28);candle(c,290,1215,1,1,.6*(1-ss(u,e-.4,e))+.05*sin(t*3),t)
    emptyset(c,t,None,.35,.4);fork(c,lerp(600,650,f),lerp(960,1225,f*f),1.0,lerp(2.9,1.7,f));x,y=lerp(900,640,p),lerp(1900,1375,p)+4*sin(t*4)
    limb(c,[(1150,2050),(960,y+330),(x+30,y+60)],130,VI['td'],ow=9);el(c,x+6,y+22,58,52);fs(c,VI['sk'],9);bejgli(c,x-10,y-46,1.7,-.12);spot(c,540,880,450,1150,(.05,0,.05),.6)
def refl(t,w):
    def f(c):
        c.translate(-540,-520);c.save();c.translate(540,560);c.scale(.62,.62);c.translate(-540,-900);room(c,t,0,win=0,tr=0);dim_=0
        chair(c,110,1290,.95,0);chair(c,970,1290,.95,0);chair(c,540,1330,1.25,0);vili(c,540,1500,1.45,t,[(-98,-152),(112,-250)],look=(0,.05),wide=.8*w,brow=-.8,smile=-.6);bejgli(c,540+1.45*118,1500-1.45*285,1.1);tabl(c,1290,0);dish(c,400,1322,1,.45);candle(c,180,1320,.9,0);breath(c,395,1025,t,-1);c.rectangle(-200,-200,1500,2500);col(c,(.04,.09,.3),.30);c.fill();c.restore()
    return f
def sJ(c,t,u):
    p=ss(u,.0,1.5);v=ss(u,.7,2.0);w=ss(t,T['n11']-.3,T['n11']+.1);q=ss(t,T['n11']+.4,S1['J']);cam(c,lerp(1.2,2.15,p)+.22*q,540,lerp(930,530,p)+20*q);room(c,t);mirror(c,t,v,1,refl(t,w));chair(c,540,1290,1.12);tabl(c,1180);spot(c,540,870,430,1100,(.02,0,.08),.75)
def sK(c,t,u):
    a=ss(u,.1,.55);cam(c,1.16-.12*ss(u,0,2.5),540,900);o=lerp(1,0,a)
    room(c,t,0,mini=0);web(c,-10,60,1.5);web(c,1090,40,1.5,-1)
    for x in(200,540,880):chair(c,x,1210,.95,0)
    tabl(c,1120,0);[dish(c,x,1158,.95,0,0) for x in(200,540,880)];candle(c,370,1160,.9,0);candle(c,710,1160,.9,0);web(c,625,1112,.5,1,-1);cold(c,.30)
    c.save();c.identity_matrix();poly(c,[(60,240),(340,240),(1000,1700),(420,1700)]);col(c,(.6,.75,1),.13);c.fill();snow(c,t*.12,0,300,1080,1100,30,3.2,.4);c.restore()
    person(c,540,1900,1.45,VI,0,0,[(-98,-152),(98,-152)],bk=1 if a>.2 else 0,legs=0,h=dict(sw=0,tilt=.04*sin(t*1.5)));breath(c,700,1330,t,1,.6);spot(c,540,950,480,1200,(0,0,.07),.6)
def sL(c,t,u):
    p=ss(u,.0,4.5);vgrad(c,0,0,W,H,[(0,hx('343c52')),(1,hx('1d2233'))]);c.save();cam(c,1.0+.13*p,540,860)
    for i in range(12):
        for j in range(16):x=-60+i*110;y=-60+j*140+(i%2)*70;col(c,(.7,.8,1),.05);el(c,x,y,20,32);c.fill()
    rr(c,90,420,900,860,18);fs(c,hx('6b4a30'),14);rr(c,130,460,820,780,8);fs(c,hx('8f6a45'),7);c.save();c.rectangle(165,495,750,710);c.clip();vgrad(c,165,495,750,710,[(0,hx('cdb893')),(1,hx('94805f'))])
    for k,x,y in(('gp',345,1210),('il',735,1210),('na',540,1290)):ad(c,x,y,1.3,k,look=(0,0),smile=1)
    c.rectangle(165,495,750,710);col(c,hx('b58a4a'),.32);c.fill();poly(c,[(500,495),(640,495),(330,1205),(190,1205)]);col(c,(1,1,1),.10);c.fill();c.restore()
    poly(c,[(690,425),(850,425),(985,560),(985,720)]);fs(c,(.07,.06,.09),8)
    for q in(-1,1):c.move_to(860,560);c.curve_to(860+q*110,470,860+q*130,600,860,560);fs(c,(.10,.09,.13),7);poly(c,[(860,560),(860+q*30-16,690),(860+q*30+20,680)]);fs(c,(.10,.09,.13),6)
    el(c,860,562,19,19);fs(c,(.16,.15,.2),6);web(c,92,422,1.1);c.restore();cold(c,.22);snow(c,t*.1,0,250,1080,1200,24,3.2,.4);spot(c,540,860,460,1100,(0,0,.06),.7)
def sM(c,t,u):
    g=ss(u,.1,.9)*(1-ss(t,T['m1']-.1,T['m1']+.5));k=ss(t,T['m1'],T['m1']+.3);cam(c,1.08+.025*u,540,880);room(c,t,0,tr=0);chair(c,560,1530,1.5,0);c.rectangle(-300,-300,1800,2500);col(c,(.02,.05,.2),.36);c.fill()
    if g>.01:
        c.push_group();glow(c,330,850,620,(1,.75,.4),.6);ad(c,330,1450,1.75,'na',[(-98,-152),(152,-222)],ang=.3,look=(.7,.6),mouth=talk('a2',t),smile=1,lid=max(blink(t),.25));c.pop_group_to_source();c.paint_with_alpha(.86*g)
    vili(c,690,1660,1.55,t,[(-98,-152),(98,-152)],ang=-.35*g+.5*k,look=(-.7*g+.8*k,-.6*g-.1*k),smile=.9,brow=-.9)
    el(c,650+(-30*g),1660-1.55*388+50+14*sin(t*1.4),7,11);col(c,(.75,.9,1),.9*(1-k));c.fill()
    if g>.01:c.push_group();limb(c,[(330+1.75*62,1450-1.75*264),(500,1080),(585,1215)],58,NA['td'],ow=8);el(c,598,1222,36,32);fs(c,NA['sk'],7);c.pop_group_to_source();c.paint_with_alpha(.86*g)
    tabl(c,1380,0);c.rectangle(-300,1376,1800,900);col(c,(.02,.05,.2),.36);c.fill();breath(c,850,1150,t);spot(c,540,860,480,1150,(0,0,.06),.55)
def sNn(c,t,u):
    a=E_['n14']-S0['Nn'];p=ss(u,.1,1.1);q=ss(u,1.5,2.1);l=ss(u,a+.1,a+.35);cam(c,1.05+.05*u,540,900);room(c,t,0,win=0,tr=0);chair(c,540,1130,1.35,0);tabl(c,960,0);c.save();c.translate(540,1130);c.scale(2.3,2.3);dish(c,0,0,1,0,0);c.restore();cold(c,.34*(1-.8*l))
    candle(c,200,1040,1.35,l if l>.02 else 0,0,t);y=lerp(620,1090,p);x=lerp(900,560,p);bejgli(c,x,y,1.9,-.1*(1-p))
    if q<1:xx=x+75+560*q;yy=y+10-60*q;limb(c,[(xx+720,yy+330),(xx+330,yy+250),(xx+50,yy+25)],125,VI['td'],ow=9);el(c,xx,yy,60,50);fs(c,VI['sk'],9)
    spot(c,540,960,470,1150,(0,0,.06),.6-.25*l)
def sO(c,t,u):
    a=T['n15']-S0['O'];z=1.0+.015*u;cam(c,z,540,860);vgrad(c,-200,-200,1500,1700,[(0,hx('0d1533')),(1,hx('2c3f78'))]);el(c,850,230,70,70);col(c,hx('f4ecc8'));c.fill();glow(c,850,230,330,(.9,.9,.75),.4)
    for i in range(24):q=random.Random(i);el(c,q.uniform(0,1080),q.uniform(-40,480),3,3);col(c,(1,1,1),.6);c.fill()
    c.move_to(-200,1080);c.curve_to(300,1000,800,1010,1300,1090);c.line_to(1300,2200);c.line_to(-200,2200);c.close_path();fs(c,hx('c8d6f2'),8)
    c.rectangle(200,620,700,440);fs(c,hx('6f6a86'),10);poly(c,[(140,640),(550,330),(960,640)]);fs(c,hx('3e2f45'),10);poly(c,[(120,628),(550,296),(980,628),(960,664),(550,360),(140,664)]);fs(c,(.95,.97,1),8);c.rectangle(730,370,70,120);fs(c,hx('5a4350'),8);rr(c,718,352,94,28,10);fs(c,(.95,.97,1),7)
    rr(c,690,780,140,280,10);fs(c,hx('4a3242'),9);el(c,800,930,9,9);fs(c,GOLD,4);l=ss(u,.2,.9)
    glow(c,430,840,520,(1,.7,.3),.75*l);rr(c,265,720,330,230,8);fs(c,tuple(lerp(p,q,l) for p,q in zip(hx('1a2140'),hx('ffc65c'))),11);w=sin(t*5)
    if l>0:
        for i,x in enumerate((345,430,515)):
            k=(.35,.14,.08);el(c,x,835+6*(i%2),29,33);col(c,k,l);c.fill();rr(c,x-36,868,72,90,26);c.fill()
            if i==2:el(c,x,800,16,14);c.fill()
            c.move_to(x+26,900);c.line_to(x+44+6*w,836);c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        c.rectangle(255,946,350,60);col(c,hx('6f6a86'));c.fill()
    if l>0:candle(c,565,948,.62,l,0,t)
    c.move_to(430,720);c.line_to(430,950);col(c,INK);c.set_line_width(9);c.stroke();rr(c,250,944,360,22,8);fs(c,(.95,.97,1),7)
    poly(c,[(150,2000),(420,1080),(700,1080),(960,2000)]);col(c,(1,.85,.55),.16*l);c.fill()
    for x in list(range(-90,340,72))+list(range(800,1240,72)):rr(c,x,1120,42,230,8);fs(c,hx('7a5540'),7);el(c,x+21,1118,27,13);fs(c,(.97,.98,1),5)
    for x0,x1 in((-120,330),(790,1240)):rr(c,x0,1190,x1-x0,26,6);fs(c,hx('6a4634'),6)
    rr(c,28,1212,320,108,10);fs(c,hx('2f5a8a'),8);txt(c,"Homályvár",188,1258,42,(1,1,1),'Comic Relief');txt(c,"Malom utca 3.",188,1302,34,(1,1,1),'Comic Relief')
    v=ss(u,a+D['n15'][0]*.55,a+D['n15'][0]*.7);person(c,590,1700,1.4,VC,0,0,[(-98,-152),(lerp(98,140+14*w,v),lerp(-152,-420,v))],bk=1,h=dict(tilt=.03*sin(t*2)),over=cap_);snow(c,t,-60,-60,1200,1900,90,7,.9,8);spot(c,540,850,560,1250,(0,0,.06),.45)
def table3(c,t,g,mouths=(0,0,0),y=0,lk=(0,.9)):
    for i,(k,x,yy) in enumerate((('gp',212,1455),('il',868,1455),('na',540,1425))):ad(c,x,yy,1.3,k,[(-98,-152),(98,-152)],ang=[.3,-.3,0][i]*(1-g),look=(lk[0]*(1-g),lk[1]*(1-g)),smile=.4+.6*g,mouth=mouths[i],lid=max(blink(t),.4*(1-g)))
def sP(c,t,u):
    v=T['n17']-S0['P'];g=ss(u,v+D['n17'][0]*.45,v+D['n17'][0]*.45+.35);cam(c,1.02+.004*u+.05*g,540,900);room(c,t);table3(c,t,g);tabl(c,1190);[dish(c,x,1225,.85,1) for x in(150,930)];candle(c,330,1222,1,1,.05*sin(t*3)+.0,t);candle(c,750,1222,1,1,-.05*sin(t*3),t)
    p=ss(u,.5,1.5);dish(c,540,lerp(1225,1325,p),lerp(.8,1.6,p),0)
    if u<2.6:q=ss(u,1.6,2.4);limb(c,[(470,1185),(430,1230),(lerp(400,440,q),lerp(lerp(1225,1320,p),1200,q))],56,NA['top'],ow=8);el(c,lerp(400,440,q),lerp(lerp(1225,1320,p),1200,q),32,28);fs(c,NA['sk'],7)
    spot(c,540,900,520,1200,(.08,0,.02),.45)
def sQ(c,t,u):
    e=E_['a3']-S0['Q'];cam(c,1.2+.05*ss(u,0,4),540,900,0,60);room(c,t,tr=1);ad(c,540,1490,1.75,'na',[(-150,-230),(150,-230)],look=(0,0),smile=1,mouth=talk('a3',t),lid=blink(t+.6),tilt=.05*sin(t*1.3));tabl(c,1250);candle(c,240,1290,1,1,0,t);candle(c,840,1290,1,1,0,t);f=ss(u,e+.3,e+1.1);dish(c,540,1330,1.5,0);fork(c,690,lerp(1290,1130,f),1,lerp(1.6,2.9,f)+.05*sin(t*5)*f);spot(c,540,850,480,1200,(.08,0,.02),.55)
    if u>e+.15:
        c.save();c.identity_matrix();v=back(u,e+.15,e+.45);c.translate(540,330);c.scale(v,v);rr(c,-455,-105,910,205,30);fs(c,hx('b3202f'),9);txt(c,"Iratkozz fel,",0,-15,72,(1,.88,.4),'Poppins',ow=12);txt(c,"naponta három új történet!",0,65,56,(1,1,1),'Poppins',ow=12);c.restore()
CH=lambda s:[x.split('/') for x in s.split('|')]
CAPS={'n1':"Szenteste eggyel több/tányért teszünk az asztalra.",'n2':"De az üres székre/ránézni TILOS.",'n3':"Vili bekapott egy falatot.|A túloldalon is/megcsörrent egy villa.",'n4':"Vili ivott egy kortyot.|A másik pohárban is/fogyott a szörp.",'n5':"Aztán kettőt koppantott/az asztalra.",'n6':"A szék felől is/kettő koppant.",'k1':"– Nagyi, ki ül ott?",'a1':"– Ne nézz oda, kicsim!|Valaki, aki/nagyon egyedül van.",
'n7':"Vili körülnézett.|A többiek/egy falatot sem ettek.",'n8':"Megsajnálta a vendéget.|Fogott egy szelet bejglit,|és mégis odafordult.",'k2':"– Tessék!/Boldog karácsonyt!",'n9':"A szék üres volt.",'n10':"De a tükörben/ült rajta valaki.",'n11':"Vili volt az.|Egyedül.",'n12':"Megfordult.|Sötét volt, és hideg.|Három üres szék,|három poros tányér.",
'n13':"A falon fekete szalag.|Nagyi, nagyapa/és Ilka néni.|A ház három éve/üresen állt.",'a2':"– Most menj haza, kicsim.|Anyád már keres.",'m1':"– Vili! Vili!",'n14':"Vili nagyi tányérjára/tette a bejglit.",'n15':"A kapuból még visszanézett.|Az ablakban/égett a gyertya.",'n16':"Szenteste eggyel több/tányért teszünk az asztalra.",'n17':"Annak az egynek,|aki még él.",'a3':"– És te?|Te kinek terítenél?"}
def caps(c,t):
    for k,s in CAPS.items():
        a,d=T[k],D[k][0]
        if not a-.03<=t<a+d+.4:continue
        P=CH(s);n=[sum(map(len,p))+3 for p in P];tot=sum(n);q=0
        for i,p in enumerate(P):
            s0=a+d*q/tot;q+=n[i];s1=a+d*q/tot if i<len(P)-1 else a+d+.4
            if s0-.03*(i==0)<=t<s1:
                v=back(t,s0,s0+.18);kk={'b':(1,.36,.33),'k':(1,.86,.3),'m':(.75,.9,1),'a':(.93,.76,1)}.get(k[0],(1,1,1));z=72;m=max(map(len,p));z=min(72,72*25/max(m,25))
                c.save();c.translate(540,1500);c.scale(.88+.12*v,.88+.12*v)
                for j,l in enumerate(p):txt(c,l,0,(j-(len(p)-1)/2)*z*1.22+z*.35,z,kk,'Poppins',ow=20)
                c.restore()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(255*(1-.40*np.clip(((xx-540)/800)**2+((yy-900)/1150)**2,0,1.4)**1.4)).astype(np.uint8);VG=cv2.merge([VG]*3);sfc=C.ImageSurface(C.FORMAT_ARGB32,W,H)

def frame(t):
    n,s,e=next((x for x in SC if x[1]<=t<x[2]),SC[-1]);c=C.Context(sfc);c.set_antialias(C.ANTIALIAS_GOOD);c.save();col(c,(0,0,0));c.paint();globals()['s'+n](c,t,t-s);c.restore();sfc.flush()
    b=np.frombuffer(sfc.get_data(),np.uint8).reshape(H,W,4);f=cv2.multiply(cv2.cvtColor(b,cv2.COLOR_BGRA2BGR),VG,scale=1/255);k=min(1,(t-s)/.3 if n in('K','O','P') else 1,(e-t)/.25 if n in('L','M','O') else 1,(e-t)/.12 if n in('J',) else 1)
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
