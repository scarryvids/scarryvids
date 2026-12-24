import cairocffi as C,numpy as np,cv2,math,random,sys
W,H=1920,1080;pi=math.pi;sin,cos=math.sin,math.cos
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
INK=hx('1a1220')
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def ss(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def lerp(a,b,x):return a+(b-a)*x
def col(c,k,a=1):c.set_source_rgba(*(hx(k) if isinstance(k,str) else k),a)
def path(c,P,close=True):
    """P: start point, then 2-tuples (line) or 6-tuples (bezier)"""
    c.new_path();c.move_to(*P[0])
    for p in P[1:]:c.line_to(*p) if len(p)==2 else c.curve_to(*p)
    if close:c.close_path()
def smooth(c,P,close=True,k=.5,new=True):
    """Catmull-Rom through points"""
    n=len(P);g=(lambda i:P[i%n]) if close else (lambda i:P[max(0,min(n-1,i))])
    if new:c.new_path()
    c.move_to(*P[0])
    for i in range(n if close else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])*k/3,b[1]+(d[1]-a[1])*k/3,d[0]-(e[0]-b[0])*k/3,d[1]-(e[1]-b[1])*k/3,*d)
    if close:c.close_path()
def fill(c,k,a=1,w=0,lk=INK):
    col(c,k,a)
    if w:c.fill_preserve();line(c,w,lk)
    else:c.fill()
def line(c,w,k=INK,a=1):col(c,k,a);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def brush(c,P,w,k=INK,a=1,t0=.1,t1=.1):
    """tapered ink stroke through points"""
    Q=[]
    n=len(P)
    for i in range(n-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(n-1,i+2)]
        for j in range(8):
            t=j/8;Q.append(tuple(.5*((2*p1[d])+(-p0[d]+p2[d])*t+(2*p0[d]-5*p1[d]+4*p2[d]-p3[d])*t*t+(-p0[d]+3*p1[d]-3*p2[d]+p3[d])*t**3) for d in(0,1)))
    Q.append(P[-1]);m=len(Q);L,Rr=[],[]
    for i,(x,y) in enumerate(Q):
        qa=Q[max(0,i-1)];qb=Q[min(m-1,i+1)];dx,dy=qb[0]-qa[0],qb[1]-qa[1];l=math.hypot(dx,dy) or 1;u=i/(m-1);ww=w/2*(t0+(1-t0)*min(1,u*3.2))*(t1+(1-t1)*min(1,(1-u)*3.2));L.append((x-dy/l*ww,y+dx/l*ww));Rr.append((x+dy/l*ww,y-dx/l*ww))
    path(c,L+Rr[::-1]);fill(c,k,a)
def el(c,x,y,a,b,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(max(a,.01),max(b,.01));c.new_path();c.arc(0,0,1,0,2*pi);c.close_path();c.restore()
def glow(c,x,y,r,k,a,sy=1):
    k=hx(k) if isinstance(k,str) else k;c.save();c.translate(x,y);c.scale(1,sy);g=C.RadialGradient(0,0,0,0,0,r)
    for o,v in((0,a),(.25,a*.5),(.55,a*.15),(1,0)):g.add_color_stop_rgba(o,*k,v)
    c.set_source(g);c.rectangle(-r,-r,2*r,2*r);c.fill();c.restore()
def vg(c,x,y,w,h,st,horiz=0):
    g=C.LinearGradient(x,y,x+(w if horiz else 0),y+(0 if horiz else h))
    for o,k,*a in st:g.add_color_stop_rgba(o,*hx(k),a[0] if a else 1)
    c.set_source(g);c.rectangle(x,y,w,h);c.fill()
def layer(fn,w=W,h=H):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(s);fn(c);s.flush();return s
def blur(s,r):
    w,h=s.get_width(),s.get_height();a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4);a[:]=cv2.GaussianBlur(a,(0,0),r);s.mark_dirty();return s
def tex(s,amt=7,seed=1):
    """painted-paper variation"""
    w,h=s.get_width(),s.get_height();a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4);r=np.random.default_rng(seed);n=np.zeros((h,w),np.float32)
    for k,v in((6,1),(24,.7),(90,.45)):n+=v*cv2.resize(r.normal(0,1,(k*h//w+2,k)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    n=cv2.GaussianBlur(n,(0,0),1);a[:,:,:3]=np.clip(a[:,:,:3]*(1+n[...,None]*amt/255*1.6),0,255).astype(np.uint8);s.mark_dirty();return s
def ps(c,s,x=0,y=0,a=1):c.set_source_surface(s,x,y);c.paint_with_alpha(a)
# ---------------- people: realistic proportions, cel shading. origin = between the eyes, face about 380 high
def face(c,p,look=(0,0),lid=0,mouth=0,brow=0,wide=0,turn=0,rim=None,sh=1):
    """turn: -1..1 slides the features for a slight three-quarter view; light from the left, shadow on the right"""
    sk,sd,sd2=p['skin'];j=p.get('jaw',1);cw=p.get('cw',1);d=turn*22;age=p.get('age',0);fem=p.get('fem',0)
    X=lambda x,k=1:x*cw+d*k
    # ears
    for q in(-1,1):
        if p['hair'] in('long',):break
        ex=q*122*cw-d*.7;smooth(c,[(ex,-18),(ex+q*20,-26),(ex+q*25,6),(ex+q*15,44),(ex,56)]);fill(c,sk if q<0 else sd,1,3.2);brush(c,[(ex+q*17,-12),(ex+q*9,8),(ex+q*12,30)],3,sd2)
    jw=lambda:smooth(c,[(X(-120,0),-62),(X(-119,0),20),(X(-110*j,.2),86),(X(-84*j,.5),142),(X(-42*j,.9),178),(X(0,1),186),(X(44*j,.9),178),(X(86*j,.5),142),(X(111*j,.2),86),(X(119,0),20),(X(120,0),-62),(X(96,0),-150),(X(0,0),-196),(X(-96,0),-150)],k=1)
    jw();fill(c,sk,1,4)
    c.save();jw();c.clip()
    # core shadow
    smooth(c,[(X(66),-210),(X(84),-90),(X(78),-34),(X(92),14),(X(60),54),(X(66),100),(X(34),150),(X(8),200),(X(190),220),(X(190),-210)],k=1);fill(c,sd,sh)
    smooth(c,[(X(-130,0),-200),(X(-128,0),-96),(X(-60),-78),(X(0),-62),(X(70),-84),(X(130,0),-90),(X(130,0),-210)],k=1);fill(c,sd,sh)     # hair shadow
    # eye sockets
    for q in(-1,1):smooth(c,[(X(q*26),-14),(X(q*52),-26),(X(q*84),-10),(X(q*78),12),(X(q*30),10)]);fill(c,sd,.55 if q<0 else .9)
    # nose
    path(c,[(X(4,1.2),-20),(X(9,1.6),30,X(22,1.8),58,X(27,1.8),76),(X(22,1.7),90,X(6,1.5),90,X(-6,1.5),92),(X(6,1.5),80,X(9,1.6),70,X(5,1.4),50)]);fill(c,sd2,.75)
    smooth(c,[(X(-20,1.5),94),(X(0,1.5),92),(X(22,1.5),94),(X(14,1.4),108),(X(-12,1.4),108)]);fill(c,sd,.9)
    # cheek hollow for the gaunt
    if age:
        for q in(-1,1):smooth(c,[(X(q*98),50),(X(q*70),84),(X(q*62),128),(X(q*92),110)]);fill(c,sd2,.35*age)
    if p.get('stub'):smooth(c,[(X(-104,.2),70),(X(-54),92),(X(0),104),(X(54),92),(X(104,.2),70),(X(80,.4),160),(X(0,1),205),(X(-80,.4),160)]);fill(c,p['stub'],.20)
    if rim:jw();c.set_line_width(17);col(c,rim,.85);c.save();c.rectangle(X(40),-220,260,460);c.clip();c.stroke();c.restore()
    c.restore()
    # eyes
    for q in(-1,1):
        ex=X(q*54);w=29*(1.08 if fem else 1);h0=(12.5+5*wide)*(1.18 if fem else 1);h=h0*(1-lid);ey=0
        up=[(ex-q*w*1.0,ey+5),(ex-q*w*.55,ey-h*.75),(ex+q*2,ey-h),(ex+q*w*.62,ey-h*.62),(ex+q*w*1.05,ey+1)]
        lo=[(ex+q*w*1.05,ey+1),(ex+q*w*.5,ey+9),(ex-q*w*.2,ey+11),(ex-q*w*1.0,ey+5)]
        if lid<.85:
            smooth(c,up+lo[1:-1],k=1);fill(c,hx('e9e4e6') if q<0 else hx('c4bccb'));c.save();smooth(c,up+lo[1:-1],k=1);c.clip()
            r=12.5-1.5*wide;ix,iy=ex+look[0]*11,ey-1+look[1]*6;el(c,ix,iy,r,r*1.06);fill(c,p['iris'],1,2.2);el(c,ix,iy,r*.46,r*.5);fill(c,'0c0810');el(c,ix-4,iy-4.5,3,3.2);fill(c,'ffffff',.95)
            path(c,[(ex-60,ey-h-20),(ex+60,ey-h-20),(ex+60,ey-h+6),(ex-60,ey-h+6)]);fill(c,sd2,.6);c.restore()
        else:up=[(ex-q*w,ey+5),(ex-q*w*.4,ey+9),(ex+q*w*.4,ey+9),(ex+q*w*1.05,ey+3)]
        brush(c,up,7 if fem else 5.8,INK,1,.35,.35)
        if fem:brush(c,[(ex+q*w*.9,ey),(ex+q*w*1.25,ey-6)],4)
        brush(c,lo,2.4,sd2,1,.2,.2);brush(c,[(ex-q*w*.8,ey-h-5),(ex,ey-h-10),(ex+q*w*.9,ey-h-4)],2.4,sd2,.9)
        if age or p.get('tired'):brush(c,[(ex-q*w*.9,ey+17),(ex,ey+24),(ex+q*w*.7,ey+18)],2.8,sd2,.8)
        by=-34-7*wide;brush(c,[(ex-q*32,by+4-q*0+brow*10),(ex-q*6,by-7+brow*3),(ex+q*26,by-6-brow*4),(ex+q*42,by+5-brow*4)],9 if not fem else 6,p['hk'],1,.6,.1)
    brush(c,[(X(-16,1.6),86),(X(-8,1.6),92),(X(2,1.6),90)],3,INK,.8);brush(c,[(X(9,1.6),91),(X(17,1.7),92),(X(24,1.8),84)],3.4,INK,.9)
    my=126;lipc=p.get('lip',sd2)
    if mouth>.05:
        m=mouth*20;smooth(c,[(X(-27,1.3),my),(X(-8,1.3),my-5),(X(8,1.3),my-5),(X(27,1.3),my),(X(14,1.3),my+m),(X(-14,1.3),my+m)],k=1);fill(c,'2a0c14',1,2.6);c.save();smooth(c,[(X(-27,1.3),my),(X(-8,1.3),my-5),(X(8,1.3),my-5),(X(27,1.3),my),(X(14,1.3),my+m),(X(-14,1.3),my+m)],k=1);c.clip();c.rectangle(X(-22,1.3),my-6,44,8);fill(c,'d9d2d0');c.restore();ly=my+m+6
    else:brush(c,[(X(-31,1.3),my+1),(X(-12,1.3),my-2),(X(0,1.3),my+1),(X(12,1.3),my-2),(X(31,1.3),my+1)],4,INK,1,.2,.2);ly=my+13
    if fem:smooth(c,[(X(-20,1.3),ly-9),(X(0,1.3),ly-6),(X(20,1.3),ly-9),(X(0,1.3),ly+5)]);fill(c,lipc,.75)
    brush(c,[(X(-14,1.3),ly+3),(X(0,1.3),ly+6),(X(15,1.3),ly+3)],3,sd2,.8)
    if age:
        for q in(-1,1):brush(c,[(X(q*27,1.4),74),(X(q*42,1.2),98),(X(q*45,1.2),124)],3,sd2,.9)
        for y in(-92,-76):brush(c,[(X(-48),y+3),(X(0),y-2),(X(50),y+3)],2.4,sd2,.7)
def clump(c,P,k,w=3.2):path(c,P);fill(c,k,1,w)
def hair(c,p,front=1,sway=0,rim=None):
    k,hl,hs=p['hk'],p['hl'],p['hs'];h=p['hair']
    if h=='short' and front:
        P=[(-122,4),(-134,-30),(-142,-34),(-134,-60),(-150,-86),(-136,-104),(-146,-140),(-122,-152),(-122,-186),(-92,-188),(-84,-224),(-52,-214),(-30,-246),(-2,-226),(34,-250),(46,-222),(86,-226),(88,-196),(122,-184),(118,-150),(142,-130),(132,-98),(146,-70),(132,-44),(134,-20),(122,4),(114,-26),(108,-60),(98,-84),(84,-58),(66,-98),(56,-52),(26,-98),(10,-40),(-14,-92),(-34,-48),(-50,-96),(-72,-56),(-84,-88),(-104,-50),(-112,-24)]
        clump(c,P,k,4);c.save();path(c,P);c.clip();smooth(c,[(40,-250),(70,-170),(62,-100),(90,-60),(180,0),(180,-260)]);fill(c,hs,.9)
        for a,b,e in(((-70,-196),(-84,-150),(-88,-96)),((-34,-216),(-44,-160),(-46,-100)),((4,-218),(2,-160),(0,-96)),((-52,-206),(-64,-156),(-68,-110))):brush(c,[a,b,e],8,hl,.9,.05,.05)
        for a,b,e in(((40,-214),(46,-160),(44,-100)),((76,-196),(88,-140),(92,-94)),((20,-224),(26,-160),(24,-108)),((-16,-222),(-24,-160),(-24,-104))):brush(c,[a,b,e],3,INK,.6)
        if rim:path(c,P);c.save();c.new_path();c.restore();c.rectangle(50,-260,200,300);c.clip();path(c,P);line(c,14,rim,.8)
        c.restore()
    if h=='cap':
        if front:
            path(c,[(-126,10),(-138,-50),(-128,-74),(128,-74),(138,-50),(124,10),(114,-20),(108,-62),(-108,-62),(-114,-20)]);fill(c,k,1,3)
            P=[(-140,-62),(-150,-150,-104,-236,0,-240),(104,-236,150,-150,140,-62),(70,-92,-70,-92,-140,-62)];path(c,P);fill(c,p['cap'][0],1,4);c.save();path(c,P);c.clip();smooth(c,[(30,-250),(70,-160),(66,-60),(190,-40),(190,-260)]);fill(c,p['cap'][1])
            for x in range(-130,140,17):brush(c,[(x*1.0,-60),(x*.93,-140),(x*.55,-236)],2.6,p['cap'][2],.8)
            c.restore();P=[(-146,-48),(-148,-96),(-70,-124,70,-124,148,-96),(146,-48),(70,-80,-70,-80,-146,-48)];path(c,P);fill(c,p['cap'][0],1,4);c.save();path(c,P);c.clip();smooth(c,[(66,-130),(60,-60),(190,-40),(190,-130)]);fill(c,p['cap'][1])
            for x in range(-140,150,13):brush(c,[(x,-44),(x*1.01,-120)],2.4,p['cap'][2],.8)
            c.restore()
    if h=='long':
        if not front:
            P=[(-126,-90),(-160,20,-166,170,-176+sway,330),(-150,380,-110,372,-84,420),(-60,370,-20,372,0,372),(40,372,70,380,96,424),(120,376,160,378,182+sway,330),(168,170,160,20,126,-90)];path(c,P);fill(c,hs,1,4)
        else:
            L=[(0,-200),(-60,-226,-126,-190,-138,-100),(-156,0,-146,130,-178+sway,268),(-170+sway,310,-150+sway,330,-132+sway,372),(-128,320,-112,270,-110,200),(-104,130,-124,80,-116,20),(-112,-40,-88,-84,-62,-104),(-40,-124,-20,-138,-10,-156)]
            Rr=[(0,-200),(66,-230,132,-190,140,-100),(158,0,150,130,182+sway,268),(172+sway,310,150+sway,336,134+sway,380),(128,320,114,270,110,200),(104,130,124,80,118,20),(112,-50,84,-96,52,-116),(30,-128,6,-140,-10,-156)]
            clump(c,L,k,4);clump(c,Rr,hs,4)
            for i in range(5):x=-126-i*4;brush(c,[(-20-i*14,-190),(-96-i*7,-130),(x+6,0),(x-4+i*3,150),(x-12+sway,280)],4.5 if i%2 else 2.6,hl if i%2 else INK,.75,.05,.05)
            for i in range(4):x=126+i*5;brush(c,[(20+i*18,-196),(100+i*6,-130),(x-4,0),(x+2,150),(x+16+sway,280)],2.8,INK,.6,.05,.05)
            if rim:brush(c,[(110,-170),(146,-90),(158,20),(162,150),(184+sway,290)],8,rim,.85)
def torso(c,p,br=0,rim=None):
    sk,sd,sd2=p['skin'];n=p.get('neck',1)
    path(c,[(-62*n,110),(-60*n,220),(-74*n,268),(0,330),(76*n,268),(62*n,220),(64*n,110)]);fill(c,sk,1,4)
    c.save();path(c,[(-62*n,110),(-60*n,220),(-74*n,268),(0,330),(76*n,268),(62*n,220),(64*n,110)]);c.clip();smooth(c,[(-80,120),(-40,196),(10,216),(20,340),(120,340),(120,100)]);fill(c,sd2 if 0 else sd);c.restore()
    a,b,k3=p['cloth'];y=br*4
    P=[(-64*n,232),(-110,268,-210,292,-300,318),(-372,342,-404,420,-424,560),(-440,760),(440,760),(426,560),(406,420,374,342,302,318),(212,292,112,268,66*n,232),(50,300,22,330,0,338),(-22,330,-50,300,-64*n,232)]
    c.save();c.translate(0,y);c.scale(p.get('sw',1),1);path(c,P);fill(c,a,1,5);c.save();path(c,P);c.clip()
    smooth(c,[(40,320),(96,420),(70,560),(110,780),(480,780),(480,280),(200,260)]);fill(c,b);
    for Q in([(-300,420),(-262,520),(-270,640),(-250,760)],[(300,420),(268,520),(284,640),(262,760)],[(-210,330),(-180,380),(-190,430)]):brush(c,Q,4,INK,.75)
    for Q in([(-330,400),(-300,480),(-306,560)],[(180,360),(210,440),(196,520)]):brush(c,Q,16,k3,.35,.05,.05)
    if p.get('vest'):
        v,v2=p['vest']
        for q in(-1,1):
            path(c,[(q*66,240),(q*150,280),(q*214,300),(q*196,420,q*214,600,q*220,780),(q*8,780),(q*8,400),(q*30,330)]);fill(c,v if q<0 else v2,1,4)
        c.rectangle(-214,520,206,34);fill(c,'d8dcd8');c.rectangle(8,520,212,34);fill(c,'98a0a8');brush(c,[(0,350),(0,780)],4,INK,.9,1,1)
        c.new_path();c.rectangle(-168,410,96,46);fill(c,'f0ece0',1,3);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(27);c.move_to(-157,443);c.show_text(p['tag']);c.fill()
    if p.get('coat'):
        for q in(-1,1):
            P2=[(q*60,214),(q*112,190),(q*164,276),(q*120,420),(q*34,520),(q*4,360)];path(c,P2);fill(c,p['coat'][0] if q<0 else p['coat'][1],1,4.5)
            brush(c,[(q*112,200),(q*126,280),(q*84,400)],3,INK,.6)
        brush(c,[(6,520),(10,640),(4,780)],4,INK,.9,1,1)
    if rim:path(c,P);c.rectangle(-500,0,0,0);line(c,1,rim,0);brush(c,[(110,262),(210,290),(304,316),(376,350),(408,430),(428,570)],12,rim,.8)
    c.restore();c.restore()
    if not p.get('coat'):path(c,[(-68*n,228),(-88,250),(-64,322),(-4,362),(-2,336),(-48,296)]);fill(c,a,1,4);path(c,[(70*n,228),(90,250),(66,322),(4,362),(2,336),(50,296)]);fill(c,b,1,4)
def shush(c,p,sh=0):
    """hand with raised finger at the lips"""
    sk,sd,sd2=p['skin'];c.save();c.translate(8+sh,150)
    path(c,[(-52,60),(-74,130,-80,210,-110,420),(70,420),(64,250,62,170,54,84)]);fill(c,p['cloth'][0],1,4)
    smooth(c,[(-50,30),(-58,80),(-40,128),(10,140),(50,118),(58,66),(40,30)],k=1);fill(c,sk,1,4);
    P=[(-15,46),(-17,-6),(-14,-46),(-2,-60),(11,-46),(13,-4),(13,46)];smooth(c,P,k=1);fill(c,sk,1,4);c.save();smooth(c,P,k=1);c.clip();c.rectangle(3,-70,30,130);fill(c,sd);c.restore();smooth(c,[(-9,-42),(-2,-56),(7,-42),(5,-32),(-7,-32)],k=1);fill(c,'e6c8c0',.8)
    for i,(x,y) in enumerate(((26,28),(36,54),(34,80))):smooth(c,[(x-24,y-13),(x+14,y-15),(x+26,y),(x+14,y+13),(x-24,y+12)],k=1);fill(c,sk if i<1 else sd,1,3.6)
    smooth(c,[(-46,58),(-20,50),(16,62),(22,78),(-6,84),(-44,92)],k=1);fill(c,sk,1,3.6);c.restore()
MAN=dict(skin=('e3b48e','b27a64','8a5650'),iris='5a3a22',hair='short',hk='2b1d1c',hl='5c4038',hs='1a1116',cloth=('3a4356','252b3c','5a6784'),vest=('b8402c','7d2828'),tag='ÁDÁM',tired=1,jaw=1.0,neck=1.1,stub='3a3038')
DRV=dict(skin=('c9b09c','8d7a7a','5e5058'),iris='77858c',hair='cap',hk='77706c',hl='99938e',hs='5a5456',cap=('3c4450','262b36','181b24'),cloth=('4a4238','2c2728','6a6054'),coat=('5a4e40','352e2e'),age=1,jaw=.93,cw=.97,stub='b0a8a4')
WOM=dict(skin=('e6c3ae','a97f80','7c5766'),iris='3f5a52',hair='long',hk='4a2a22',hl='7d4c38',hs='2c181a',cloth=('6a7a74','414d50','8a9c94'),fem=1,jaw=.88,cw=.94,neck=.8,sw=.78,lip='b05a5c')
def snow(c,t,n=170,seed=1,sp=1,a=.8,wind=60):
    r=random.Random(seed)
    for i in range(n):
        z=r.random()**1.6;v=(70+190*z)*sp;x=(r.uniform(0,W)+wind*z*t+20*sin(t*1.1+i))%W;y=(r.uniform(0,H)+v*t)%H;q=1.3+4.6*z*sp;el(c,x,y,q,q);col(c,(.93,.96,1),a*(.35+.6*z));c.fill()
