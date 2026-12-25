"""Álló Short: A letakart tükrök (2026-12-25 20:00). python3 uj.py info | t 0 9 .6 t.jpg | full"""
import os;os.environ['ALLO']='1'
import film as M,cast
from film import *
_h=cast.hair
def hair(c,p,front=1,sway=0,rim=None):
    if p['hair']!='slick':return _h(c,p,front,sway,rim)
    if not front:return
    k,hl,hs=p['hk'],p['hl'],p['hs']
    P=[(-122,22),(-138,-30),(-142,-96),(-128,-160),(-92,-214),(-30,-246),(44,-244),(104,-212),(136,-156),(144,-90),(138,-30),(122,22),(114,-20),(112,-70),(98,-112),(66,-136),(20,-146),(-34,-142),(-66,-128),(-92,-104),(-108,-66),(-112,-20)]
    smooth(c,P,k=.8);fill(c,k,1,4.5);c.save();smooth(c,P,k=.8);c.clip();smooth(c,[(50,-260),(84,-170),(104,-90),(110,40),(200,40),(200,-260)]);fill(c,hs,.9)
    for i in range(6):brush(c,[(-62+i*26,-132-(i%3)*3),(-70+i*32,-186),(-20+i*22,-240)],7 if i%2 else 3,hl if i%2 else INK,.75,.1,.1)
    brush(c,[(-70,-126),(-84,-176),(-62,-226)],5,INK,.9)
    for q in(-1,1):
        for j in range(4):brush(c,[(q*(116+j*5),14-j*6),(q*(118+j*6),-30-j*6),(q*(112+j*6),-84-j*8)],5,'b8b4b8',.85 if q<0 else .5,.1,.1)
    c.restore();X=p.get('_t',0)*29
    P=[(X,101),(X-16,99),(X-36,107),(X-47,121),(X-49,133),(X-38,128),(X-16,119),(X,116),(X+16,119),(X+38,128),(X+49,133),(X+47,121),(X+36,107),(X+16,99)];smooth(c,P,k=.9);fill(c,k,1,2.4);brush(c,[(X-8,106),(X-28,112),(X-42,124)],2.6,hl,.8)
cast.hair=hair
SELF=dict(skin=('ccb8a4','8a8480','5c5a5c'),iris='6a6a5a',hair='slick',hk='22282a',hl='56666a',hs='12181a',cloth=('b4c6b8','748c84','d8e6d8'),coat=('4a3a48','2e2432'),jaw=1.0,neck=1.08,tired=1,age=.35)
DAD=dict(skin=('e4b08a','b27a62','85524a'),iris='6a4326',hair='slick',hk='2e211e',hl='6a4c40',hs='1a1212',cloth=('f0e4cc','bca68e','fff8e8'),coat=('9a3034','661e28'),jaw=1.0,neck=1.08,age=.35)
KIDP=dict(skin=('f2c6a2','cc9478','9a5e52'),iris='5a7a3a',hk='7a3c22',hl='b8683c',hs='4c2418',cloth=('4a86a8','2e5a7a','7ab0cc'),bow=('f2c02e','b8861a'))
KIDM={**KIDP,'skin':('d8c6b2','9a948c','6a6866'),'iris':'6a8a5a','hk':'54463a','hl':'86806a','hs':'302a26','cloth':('4e8078','305850','78a89c'),'bow':('d8d048','8e9030')}
NIGHT={'cloth':('f0dcd8','c0a0a4','fff4f0')}
def man(c,p,x,y,s,t,flip=0,**k):
    c.save()
    if flip:c.translate(2*x,0);c.scale(-1,1)
    act(c,{**p,'_t':k.get('turn',0)},x,y,s,t,**k);c.restore()
def kid(c,p,x,y,s,t,look=(0,0),mouth=0,brow=0,wide=0,smile=0,tilt=0,flip=0,lid=0,o=1.4,bl=1,body=1):
    sk,sd,sd2=p['skin'];c.save();c.translate(x,y+1.6*sin(t*1.9+o));c.scale(-s if flip else s,s)
    if flip:look=(-look[0],look[1])
    if body:c.save();c.translate(0,-62);torso(c,{**p,'neck':.62,'sw':.62},sin(t*1.8+o));c.restore()
    c.save();c.translate(0,140);c.rotate(tilt+.013*sin(t*1.1+o));c.translate(0,-140)
    for q in(-1,1):   # braids
        sw=3*sin(t*1.5+q)
        for j in range(4):smooth(c,[(q*(116+j*5)-23+sw*j*.4,60+j*48),(q*(118+j*5)+sw*j*.4,46+j*48),(q*(116+j*5)+24+sw*j*.4,62+j*48),(q*(120+j*5)+16+sw*j*.4,106+j*48),(q*(120+j*5)-14+sw*j*.4,106+j*48)]);fill(c,p['hk'] if q<0 else p['hs'],1,4);brush(c,[(q*(116+j*5)-14,66+j*48),(q*(118+j*5),84+j*48),(q*(118+j*5)+4,100+j*48)],3,p['hl'],.7)
        path(c,[(q*134-10+sw*1.6,246),(q*134+12+sw*1.6,246),(q*138+20+sw*2,290),(q*138-18+sw*2,290)]);fill(c,p['hk'] if q<0 else p['hs'],1,4)
        if q<0:
            c.save();c.translate(q*132+sw*1.5,246);a,b=p['bow']
            for r in(-1,1):path(c,[(0,0),(r*22,-34,r*58,-34,r*56,-2),(r*58,30,r*22,28,0,0)]);fill(c,a if r<0 else b,1,4)
            el(c,0,0,12,12);fill(c,a,1,4);c.restore()
    for q in(-1,1):smooth(c,[(q*116,10),(q*136,4),(q*140,34),(q*124,58),(q*112,54)]);fill(c,sk if q<0 else sd,1,3.5)
    J=lambda:smooth(c,[(-118,-50),(-122,20),(-112,76),(-80,120),(-34,146),(0,150),(34,146),(80,120),(112,76),(122,20),(118,-50),(94,-150),(0,-190),(-94,-150)],k=1)
    J();fill(c,sk,1,4);c.save();J();c.clip();smooth(c,[(70,-210),(84,-60),(92,20),(74,74),(50,120),(20,160),(190,190),(190,-210)],k=1);fill(c,sd);smooth(c,[(-130,-200),(-128,-66),(-60,-48),(0,-36),(70,-52),(130,-60),(130,-210)],k=1);fill(c,sd)
    for q in(-1,1):glow(c,q*74,66,44,'e0604a',.35)
    c.restore();L=max(lid,blink(t,o) if bl else 0)
    for q in(-1,1):
        ex=q*54;w=33;h=(21+6*wide)*(1-L);ey=10;up=[(ex-q*w,ey+7),(ex-q*w*.6,ey-h*.72),(ex,ey-h),(ex+q*w*.65,ey-h*.66),(ex+q*w*1.06,ey+3)];lo=[(ex+q*w*1.06,ey+3),(ex+q*w*.5,ey+16),(ex-q*w*.2,ey+18),(ex-q*w,ey+7)]
        if L<.85:
            smooth(c,up+lo[1:-1],k=1);fill(c,'f4eeec' if q<0 else 'd4ccd0');c.save();smooth(c,up+lo[1:-1],k=1);c.clip();r=18.5-2*wide;ix,iy=ex+look[0]*13,ey-1+look[1]*8;el(c,ix,iy,r,r*1.06);fill(c,p['iris'],1,2.6);el(c,ix,iy,r*.5,r*.55);fill(c,'0c0810');el(c,ix-6,iy-7,5,5.4);fill(c,'ffffff',.95);el(c,ix+6,iy+7,2.6,2.6);fill(c,'ffffff',.6);path(c,[(ex-60,ey-h-24),(ex+60,ey-h-24),(ex+60,ey-h+7),(ex-60,ey-h+7)]);fill(c,sd2,.5);c.restore()
        else:up=[(ex-q*w,ey+7),(ex-q*w*.4,ey+13),(ex+q*w*.4,ey+13),(ex+q*w*1.05,ey+5)]
        brush(c,up,7.5,INK,1,.35,.35);brush(c,[(ex+q*w*.9,ey-2),(ex+q*w*1.3,ey-11)],4.5);brush(c,lo,2.4,sd2,1,.2,.2)
        by=-36-9*wide;brush(c,[(ex-q*30,by+2+brow*11),(ex-q*4,by-7+brow*3),(ex+q*34,by+3-brow*5)],7,p['hk'],1,.5,.1)
    brush(c,[(-4,64),(4,70),(14,64)],4,sd2,1);my=101
    if mouth>.05:
        m=mouth*30;P=[(-24,my),(-8,my-5),(8,my-5),(24,my),(14,my+m),(-14,my+m)];smooth(c,P,k=1);fill(c,'3a0e18',1,3);c.save();smooth(c,P,k=1);c.clip();c.rectangle(-20,my-7,40,9);fill(c,'f4ece8');c.restore()
    else:brush(c,[(-26,my-7*smile),(-10,my+3*smile),(10,my+3*smile),(26,my-7*smile)],4.6,INK,1,.2,.2);brush(c,[(-10,my+15),(8,my+15)],3,sd2,.7)
    P=[(-126,44),(-142,-30),(-138,-120),(-96,-190),(0,-218),(96,-190),(138,-120),(142,-30),(126,44),(114,-6),(106,-50),(84,-38),(62,-60),(38,-36),(14,-60),(-12,-36),(-38,-60),(-62,-34),(-86,-54),(-106,-40),(-114,-4)];path(c,P);fill(c,p['hk'],1,4.5);c.save();path(c,P);c.clip();smooth(c,[(40,-230),(74,-130),(70,-60),(110,-30),(120,60),(200,60),(200,-230)]);fill(c,p['hs'],.9)
    for a,b,e in(((-10,-210),(-60,-140),(-72,-60)),((-14,-206),(-20,-130),(-22,-56)),((-40,-200),(-100,-140),(-118,-40)),((10,-208),(30,-140),(30,-60))):brush(c,[a,b,e],7,p['hl'],.75,.05,.05)
    brush(c,[(0,-216),(-2,-160),(0,-70)],3.4,INK,.6);c.restore();c.restore();c.restore()
def back(c,p,x,y,s,t=0,child=0):
    c.save();c.translate(x,y+1.5*sin(t*1.7));c.scale(s,s);sk,sd,_=p['skin']
    if child:c.save();c.translate(0,-62);torso(c,{**p,'neck':.62,'sw':.62});c.restore()
    else:torso(c,{**p,'coat':None})
    a=p['cloth'];n=.62 if child else 1;path(c,[(-104*n,236-62*child),(-30*n,256-62*child,30*n,256-62*child,104*n,236-62*child),(150*n,300-62*child),(110*n,372-62*child),(-110*n,372-62*child),(-150*n,300-62*child)]);fill(c,a[0]);path(c,[(-72*n,90),(-72*n,246-62*child),(0,262-62*child),(72*n,246-62*child),(72*n,90)]);fill(c,sd,1,4)
    if not child:path(c,[(-104,214),(-60,232,60,232,104,214),(112,262),(50,284,-50,284,-112,262)]);fill(c,p['coat'][0],1,4)
    for q in(-1,1):smooth(c,[(q*118,-18),(q*142,-24),(q*146,20),(q*126,54),(q*112,50)]);fill(c,sd,1,4)
    P=[(-122,60),(-142,-40),(-132,-150),(-80,-224),(0,-244),(80,-224),(132,-150),(142,-40),(122,60),(70,112),(0,124),(-70,112)];smooth(c,P);fill(c,p['hk'],1,5);c.save();smooth(c,P);c.clip();smooth(c,[(40,-260),(80,-100),(40,140),(200,140),(200,-260)]);fill(c,p['hs'],.9)
    for i in range(7):brush(c,[(-20+i*8,-234),(-96+i*32,-90),(-70+i*24,110)],5 if i%2 else 3,p['hl'] if i%2 else INK,.6,.1,.1)
    c.restore()
    if child:
        brush(c,[(0,-240),(4,-80),(0,120)],7,sd,1,1,1)
        for q in(-1,1):
            for j in range(4):smooth(c,[(q*(116+j*5)-23,60+j*48),(q*(118+j*5),46+j*48),(q*(116+j*5)+24,62+j*48),(q*(120+j*5)+16,106+j*48),(q*(120+j*5)-14,106+j*48)]);fill(c,p['hk'] if q<0 else p['hs'],1,4)
            if q>0:bow(c,q*132,246,1,p['bow'])
    c.restore()
def bow(c,x,y,s,k):
    c.save();c.translate(x,y);c.scale(s,s)
    for r in(-1,1):path(c,[(0,8),(r*10,40),(r*34,70),(r*44,52),(r*18,6)]);fill(c,k[1],1,4)
    for r in(-1,1):path(c,[(0,0),(r*22,-34,r*58,-34,r*56,-2),(r*58,30,r*22,28,0,0)]);fill(c,k[0] if r<0 else k[1],1,4)
    el(c,0,0,12,12);fill(c,k[0],1,4);c.restore()
def palm(c,p,x,y,s,r=0,flip=1,sleeve=1,backside=0):
    """open hand, wrist at the origin, fingers up"""
    sk,sd,sd2=p['skin'];c.save();c.translate(x,y);c.rotate(r);c.scale(s*flip,s)
    if sleeve:path(c,[(-44,-6),(44,-6),(74,420),(-74,420)]);fill(c,p['cloth'][0],1,5);path(c,[(12,-6),(44,-6),(74,420),(20,420)]);fill(c,p['cloth'][1]);path(c,[(-52,-8),(52,-8),(56,40),(-56,40)]);fill(c,p['cloth'][2],1,5)
    path(c,[(-34,0),(-40,-40),(34,-40),(32,0)]);fill(c,sk,1,5)
    def cap(x0,y0,x1,y1,w):
        c.set_line_cap(C.LINE_CAP_ROUND)
        for ww,k in((w+9,INK),(w,sk)):c.new_path();c.move_to(x0,y0);c.line_to(x1,y1);c.set_line_width(ww);col(c,k);c.stroke()
    for a,b,e,d,w in((-46,-120,-62,-216,25),(-17,-130,-22,-250,27),(13,-130,17,-246,27),(42,-118,55,-206,24)):cap(a,b,e,d,w)
    cap(40,-50,96,-118,28)
    P=[(-40,-24),(-62,-80),(-60,-134),(-20,-146),(24,-146),(56,-128),(58,-80),(60,-52),(36,-18),(0,-10)];smooth(c,P);fill(c,sk,1,5);smooth(c,[(-52,-90),(-48,-140),(0,-140),(48,-128),(50,-76),(0,-60)]);fill(c,sk)
    for a,b,e,d,w in((-46,-120,-62,-216,25),(-17,-130,-22,-250,27),(13,-130,17,-246,27),(42,-118,55,-206,24)):
        c.new_path();c.move_to(a,b);c.line_to(e,d);c.set_line_width(w);col(c,sk);c.stroke()
    c.new_path();c.move_to(36,-54);c.line_to(96,-118);c.set_line_width(28);col(c,sk);c.stroke()
    if backside:
        for a,b,e,d,w in((-46,-120,-62,-216,25),(-17,-130,-22,-250,27),(13,-130,17,-246,27),(42,-118,55,-206,24)):el(c,e,d-2,8,10);fill(c,'f0dcc8',.8,2.5);brush(c,[(a-8,b+4),(a,b-2),(a+8,b+4)],3,sd2,.8)
    else:
        smooth(c,[(20,-24),(18,-80),(50,-110),(60,-60),(38,-22)]);fill(c,sd,.8);brush(c,[(-46,-96),(-10,-88),(30,-104)],4,sd2,.9);brush(c,[(-44,-70),(-8,-66),(14,-28)],4,sd2,.9)
        for a,b,e,d in((-46,-120,-62,-216),(-17,-130,-22,-250),(13,-130,17,-246),(42,-118,55,-206)):q=.5;X,Y=lerp(a,e,q),lerp(b,d,q);brush(c,[(X-9,Y),(X+9,Y-1)],3,sd2,.8)
    c.restore()
def grip(c,p,x,y,s,flip=1,down=0):
    """fist holding the edge of the cloth, arm goes down (or up)"""
    sk,sd,sd2=p['skin'];c.save();c.translate(x,y);c.scale(s*flip,-s if down else s);path(c,[(-40,60),(46,54),(150,1400),(-20,1400)]);fill(c,p['cloth'][0],1,5);path(c,[(18,56),(46,54),(150,1400),(60,1400)]);fill(c,p['cloth'][1]);path(c,[(-48,50),(52,44),(60,92),(-44,100)]);fill(c,p['cloth'][2],1,5)
    smooth(c,[(-50,-6),(-46,44),(-30,64),(36,60),(54,30),(52,-14),(0,-26)]);fill(c,sk,1,5)
    for i in range(4):rrect(c,-58+i*28,-44+abs(i-1.3)*4,27,60,13);fill(c,sk if i<3 else sd,1,4.5)
    brush(c,[(-20,34),(4,44),(30,32)],3.5,sd2,.8);c.restore()
# ---------- the shop: one drawing in two palettes; the mirror world is the flipped one
WARM=dict(w=('d8a868','a8683e'),p='8a3a30',p2='6a2826',tr='f0d8a0',lamp='ffd890',ink='3a1c18',fl=('ead8b8','8a3a34'))
COLD=dict(w=('3a5c54','203c3c'),p='234640',p2='183430',tr='7a9a84',lamp='a8e0b8',ink='16282a',fl=('6a8a7e','1e3836'))
def pole(c,x,y,h):
    c.rectangle(x-20,y,40,h);fill(c,'f0ece4',1,5);c.save();c.rectangle(x-20,y,40,h);c.clip()
    for i in range(-2,int(h/40)+2):path(c,[(x-20,y+i*56+30),(x+20,y+i*56),(x+20,y+i*56+20),(x-20,y+i*56+50)]);fill(c,'c03034' if i%2 else '2a5a9a')
    c.rectangle(x+6,y,14,h);fill(c,INK,.25);c.restore()
    for yy in(y,y+h):el(c,x,yy,26,13);fill(c,'c8a050',1,5)
def cal(c,x,y,day,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-104,0,216,200);fill(c,INK,.35);c.rectangle(-110,-8,216,200);fill(c,'f6eed8',1,6);c.rectangle(-110,-8,216,62);fill(c,'c03034',1,5);txt(c,day,-2,36,37,'ffffff');txt(c,'27' if day=='VASÁRNAP' else '28',-2,166,112,'2a1a1c');el(c,-60,-8,8,8);fill(c,'d8d4c8',1,4);el(c,56,-8,8,8);fill(c,'d8d4c8',1,4);c.restore()
def room_(c,K,day):
    vg(c,0,0,W,H,[(0,K['w'][0]),(1,K['w'][1])])
    for x in range(0,W,64):c.rectangle(x,0,26,700);fill(c,K['p'],.16)
    c.rectangle(0,700,W,400);fill(c,K['p'],1,7);c.rectangle(0,700,W,22);fill(c,K['tr'],1,5)
    for x in range(20,W,190):c.rectangle(x,760,150,260);fill(c,K['p2'],1,5)
    c.rectangle(700,44,520,112);fill(c,'1c3a34',1,8);c.rectangle(712,56,496,88);fill(c,'f2e2b4',1,4);txt(c,'BORBÉLY',960,126,78,'8a2428')
    cal(c,752,214,day);pole(c,1216,220,250);glow(c,1000,40,760,K['lamp'],.5)
    c.rectangle(646,470,190,16);fill(c,K['tr'],1,5)
    for i,(k,h) in enumerate((('4a8a8a',84),('c88a30',66),('8a3a5a',92),('d8d0b8',58))):x=656+i*46;rrect(c,x,470-h,34,h,8);fill(c,k,1,4);c.rectangle(x+10,470-h-16,14,18);fill(c,'e8dcc0',1,4);c.rectangle(x+4,470-h*.6,26,h*.3);fill(c,'f4ecd8')
    c.rectangle(1110,520,150,120);fill(c,'c89a4a',1,6);c.rectangle(1122,532,126,96);fill(c,'8ab4c8');c.rectangle(1152,566,66,50);fill(c,'8a5aa8',1,4);c.rectangle(1181,566,9,50);fill(c,'f0c040');path(c,[(1185,566),(1160,548),(1172,566),(1200,566),(1212,548)]);fill(c,'f0c040',1,3)
def warmV(c):room_(c,WARM,'VASÁRNAP')
def warmH(c):room_(c,WARM,'HÉTFŐ')
def coldV(c):c.save();c.translate(W,0);c.scale(-1,1);room_(c,COLD,'VASÁRNAP');c.rectangle(0,0,W,H);fill(c,'0a2a2a',.28);c.restore()
def coldH(c):c.save();c.translate(W,0);c.scale(-1,1);room_(c,COLD,'HÉTFŐ');c.rectangle(0,0,W,H);fill(c,'0a2a2a',.28);c.restore()
AX,AY,AW,AH=706,96,508,760
def arch(c,x=AX,y=AY,w=AW,h=AH,g=0):x-=g;y-=g;w+=2*g;h+=2*g;path(c,[(x,y+h),(x,y+w*.42),(x,y+w*.12,x+w*.2,y,x+w/2,y),(x+w*.8,y,x+w,y+w*.12,x+w,y+w*.42),(x+w,y+h)])
def mframe(c,**k):
    c.set_line_join(C.LINE_JOIN_ROUND)
    for w,q in((62,INK),(52,'7a5024'),(34,'c8923e'),(12,'f0cc78')):arch(c,g=22,**k);c.set_line_width(w);col(c,q);c.stroke()
    x,y,w=k.get('x',AX),k.get('y',AY),k.get('w',AW);el(c,x+w/2,y-26,44,36);fill(c,'c8923e',1,6);el(c,x+w/2,y-26,22,18);fill(c,'9a3034',1,4)
def glass(c,a=.10,**k):
    c.save();arch(c,**k);c.clip();x,y,w,h=k.get('x',AX),k.get('y',AY),k.get('w',AW),k.get('h',AH);path(c,[(x+w*.1,y),(x+w*.36,y),(x+w*.02,y+h*.6),(x-w*.2,y+h*.6)]);fill(c,'ffffff',a);path(c,[(x+w*.44,y),(x+w*.5,y),(x+w*.12,y+h*.7),(x+w*.06,y+h*.7)]);fill(c,'ffffff',a);c.restore()
def cloth(c,x,y0,w,y1,t,k=('e8e4d4','b4b8ac','fffcf0'),n=7,lift=0,a=1):
    """sheet from y0 to y1, wavy lower edge; lift raises the right lower corner"""
    if y1<=y0+4:return
    B=[(x+w*i/n,y1+(12 if i%2 else -8)+5*sin(t*2+i)-lift*(max(0,i/n-.25)/.75)**1.5) for i in range(n+1)];g=lambda:(smooth(c,B,close=False),c.line_to(x+w+8,y0),c.line_to(x-8,y0),c.close_path());g();fill(c,k[0],a,6);c.save();g();c.clip()
    for i in range(n):
        xx=x+w*(i+.5)/n;path(c,[(xx,y0),(xx+16*sin(i*2.1),(y0+y1)/2,xx-8,y1-60,xx+w/n*.35,y1+30),(xx+w/n*.62,y1+30),(xx+w/n*.4,(y0+y1)/2,xx+w/n*.3,y0+90,xx+w/n*.2,y0)]);fill(c,k[1],.75*a);brush(c,[(xx-w/n*.25,y0+10),(xx-w/n*.3+6*sin(i),(y0+y1)/2),(xx-w/n*.15,y1)],7,k[2],.7*a,.1,.1)
    c.restore()
def inside(c,bg,fn):c.save();arch(c);c.clip();bgp(c,bg,3);fn();c.restore();glass(c)
def wave(t):return .26*sin(t*7.5)
# ---------- shots
def S_hook(c,t,u,d):
    cam(c,1.02+.02*u,960,520);bgp(c,'coldV')
    k=ss(u,.75,.95);fin=lambda:man(c,DAD,960,430,1.08,t,look=(0,lerp(1.1,0,k)),lid=lerp(.45,0,k),wide=.55*k,brow=-.2,bl=0);inside(c,'warmV',fin)
    y=lerp(150,900,ss(u,.55,d+.1)**1.15);mframe(c);c.save();arch(c,g=54);c.clip();cloth(c,AX-54,30,AW+108,y,t);c.restore()
    c.save();c.rectangle(0,0,W,H);c.restore();grip(c,SELF,AX+60,y+6,1.0);grip(c,SELF,AX+AW-60,y+6,1.0,-1);vig(c,.5)
def row(c):
    room_(c,COLD,'');c.rectangle(600,0,720,1080);fill(c,'2c4c46');
    for x in range(600,1320,60):c.rectangle(x,0,24,760);fill(c,'1e3a38',.7)
    c.rectangle(600,760,720,30);fill(c,'7a9a84',1,5)
    vg(c,600,790,720,290,[(0,'5a7a70'),(1,'24403e')])
    for i in range(6):
        for j in range(9):
            if (i+j)%2:
                f=lambda a,b:(960+(a-4.5)*(70+b*34),790+b*b*9+b*16);path(c,[f(j,i),f(j+1,i),f(j+1,i+1),f(j,i+1)]);fill(c,'1a3432',.8)
    c.save();c.translate(W,0);c.scale(-1,1);c.rectangle(700,34,400,96);fill(c,'16302c',1,7);txt(c,'BORBÉLY',900,106,72,'d8d8a0');cal(c,1180,60,'VASÁRNAP',.68);c.restore()
def chair(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-14,0,28,90);fill(c,'a8b4b0',1,5);el(c,0,96,90,20);fill(c,'74827e',1,6);rrect(c,-96,-40,192,56,20);fill(c,'7a2a34',1,6);rrect(c,-80,-230,160,190,26);fill(c,'8e343c',1,6);rrect(c,10,-226,66,182,22);fill(c,'5e2028',.8);rrect(c,-46,-290,92,62,22);fill(c,'8e343c',1,6)
    for q in(-1,1):rrect(c,q*104-18,-110,36,30,12);fill(c,'c8d0cc',1,5);c.rectangle(q*104-6,-80,12,60);fill(c,'8a9692',1,4)
    c.restore()
def S_row(c,t,u,d):
    cam(c,1.0+.05*u,960,430);bgp(c,'row')
    for i,(x,w,h) in enumerate(((694,132,390),(894,132,390),(1094,132,390))):
        k=dict(x=x,y=230,w=w,h=h);c.save();c.translate(0,0);mframe_s(c,x,230,w,h)
        c.save();c.rectangle(x-30,190,w+60,520);c.clip();cloth(c,x-20,252,w+40,650,t+i,n=4);q=ss(u,.5+i*.45,.8+i*.45)
        # something looks out through the cloth: faint glowing eyes
        for e in(-1,1):glow(c,x+w/2+e*24,350,30,'ffd070',.95*q);el(c,x+w/2+e*24,350,6,6*(1-blink(t,i))+.1);fill(c,'5a3a10',q)
        c.restore();c.restore()
    chair(c,960,860,.9);vig(c,.6)
def mframe_s(c,x,y,w,h):
    for a,q in((40,INK),(32,'7a5024'),(18,'c8923e')):arch(c,x,y,w,h,8);c.set_line_width(a);col(c,q);c.stroke()
def S_ribbon(c,t,u,d):
    cam(c,1.03+.02*u,960,500);bgp(c,'coldV',2);q=ss(u,d*.62,d*.78);man(c,SELF,960,400,1.12,t,flip=1,look=(-lerp(.7,.6,q),lerp(1.1,.9,q)),lid=.2,brow=-.75,tilt=-.04,smile=.5*q)
    r=.05*sin(t*1.6);c.save();c.translate(960,800);c.rotate(r);c.restore();glow(c,1130,650,230,'ffe070',.4);bow(c,1130,640+2*sin(t*2),1.15,KIDP['bow']);grip(c,SELF,1134,700,.95);vig(c,.55)
def S_alone(c,t,u,d):
    cam(c,1.0+.05*u,960,470);bgp(c,'coldV');inside(c,'warmV',lambda:glow(c,960,500,500,'ffe0a0',.5));mframe(c);back(c,SELF,960,880,1.0,t);vig(c,.5)
def S_girl(c,t,u,d):
    cam(c,1.1+.02*u,960,500);bgp(c,'coldV');q=ss(u,0,.35)
    def f():man(c,DAD,1070,290,.86,t,look=(-.5,1.1),lid=.4,smile=.3,o=2);kid(c,KIDP,880,560,.82,t,smile=1.3,look=(0,0),brow=.1);palm(c,KIDP,1050,lerp(1100,800,ss(u,.15,.45)),.62,wave(t+.2))
    inside(c,'warmV',f);mframe(c);palm(c,SELF,1130,lerp(1300,960,ss(u,d*.45,d*.6)),1.0,wave(t),-1,backside=1);vig(c,.45)
def S_father(c,t,u,d):
    k=ss(u,.45,.8);cam(c,1.12+.05*u,960,440);bgp(c,'coldV');inside(c,'warmV',lambda:man(c,DAD,960,420,1.16,t,look=(lerp(-.6,0,k),lerp(1,0,k)),wide=1.1*k,brow=-.95*k,mouth=.28*ss(u,1.2,1.4),bl=0));mframe(c);a=1-ss(u,1.1,1.6);palm(c,SELF,1150,930,.95,.26*sin(t*7.5)*a,-1,backside=1);vig(c,.5)
def S_kidcry(c,t,u,d):
    cam(c,1.04+.03*u,960,480);bgp(c,'warmV',3);q=ss(u,.55,.8);kid(c,KIDP,950,430,1.2,t,look=(lerp(.95,0,q),lerp(-.8,0,q)),wide=.8,brow=.9,mouth=tk('ga',t));vig(c,.4)
def S_reveal(c,t,u,d):
    q=ss(u,.55,1.7);cam(c,lerp(2.1,1.0,q),960,lerp(430,540,q));bgp(c,'warmV')
    def f():man(c,SELF,960,430,1.0,t,look=(0,0),smile=1.0*ss(u,1.2,1.8),brow=-.15,flip=1,bl=0);palm(c,SELF,1130,850,.72,.16*sin(t*5),-1)
    inside(c,'coldV',f);mframe(c);txt_(c,q);back(c,DAD,1120,980,.74,t);back(c,KIDP,800,1010,.56,t,1);vig(c,.4)
def txt_(c,q):cal(c,742,34,'VASÁRNAP',.55);c.rectangle(1024,24,232,66);fill(c,'f2e2b4',1,6);txt(c,'BORBÉLY',1140,72,42,'8a2428')
def cup(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);path(c,[(-46,-46),(46,-46),(38,46),(-38,46)]);fill(c,'e8e0d0',1,5);path(c,[(10,-46),(46,-46),(38,46),(10,46)]);fill(c,'b0a494');c.restore()
def comb(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);[(c.rectangle(-88+i*13,8,7,34),fill(c,'2a2024')) for i in range(14)];rrect(c,-96,-14,192,28,8);fill(c,'5a3a2a',1,4);c.restore()
def S_six(c,t,u,d):
    b=ss(t,VO['a9']-.05,VO['a9']+.35);tt=t-VO['a8']
    for side in(0,1):
        c.save();c.rectangle(*((600,0,360,H) if not side else (960,0,360,H)));c.clip();bgp(c,'warmV' if not side else 'coldV',4);p=DAD if not side else SELF;x=806 if not side else 1114;f=0 if not side else 1
        free=b*side;ph=0 if tt<1. else 1;a=1-free
        lk=(lerp(.3,0,free),lerp(.75,0,free));tl=(.09*sin(tt*5) if ph==0 else -.10+.03*sin(tt*7))*a
        man(c,p,x,430,.80,1. if not side else 1.,flip=f,look=lk,lid=.3*a,tilt=tl,bl=0,smile=1.4*free,brow=-.1)
        s=-1 if not side else 1;hy=0 if a>.5 else 700*(1-a)
        if ph==0:cup(c,x-s*52,650+12*sin(tt*5)+hy,.8);grip(c,p,x-s*50,700+12*sin(tt*5)+hy,.62,-s)
        else:
            dy=10*sin(tt*9)+700*free;comb(c,x+s*52,212+dy*1.5,.72,s*.35);palm(c,p,x+s*108,330+dy,.55,-s*.35,s)
        c.restore()
    c.rectangle(944,0,32,H);fill(c,'c8923e',1,7);c.rectangle(953,0,7,H);fill(c,'f0cc78');vig(c,.45)
def S_cover(c,t,u,d):
    cam(c,1.06,960,480,4*sin(t*40)*ss(u,.2,.4)*(1-ss(u,1.2,1.4)));bgp(c,'warmV',2);man(c,DAD,970,420,1.14,t,look=(0,0),wide=1.1,brow=-1,mouth=.35,bl=0,tilt=.03*sin(t*9));y=lerp(-60,1130,ss(u,.45,1.5));kid(c,KIDP,760,850,.6,t,look=(.4,-.4),wide=.5,brow=.9)
    dim(c,'04100e',.75*ss(u,.5,1.6));(grip(c,DAD,770,y,1.1,1,1),grip(c,DAD,1150,y,1.1,-1,1)) if u>.35 else None;cloth(c,600,-60,720,y,t*2,k=('8a9488','4e5e56','b0b8a8'))
    if u>.35:c.save();c.rectangle(0,y-26,W,400);c.clip();grip(c,DAD,770,y,1.1,1,1);grip(c,DAD,1150,y,1.1,-1,1);c.restore()
    dim(c,'020a0a',.45*ss(u,1.2,1.7));vig(c,.7)
def S_lift(c,t,u,d):
    cam(c,1.05+.08*u,960,560);q=ss(u,.55,1.5);c.rectangle(0,0,W,H);fill(c,'081614');c.save();arch(c);c.clip();bgp(c,'warmV',6);dim_=c.rectangle(0,0,W,H);fill(c,'2a1410',.35);glow(c,1130,760,520,'ffc860',.7*q);kid(c,{**KIDP,**NIGHT},1085,650,.62,t,look=(-.5,-.3),wide=.3,brow=.5)
    cloth(c,AX-10,40,AW+30,850,t,k=('3c4c46','22302c','50625a'),lift=lerp(0,560,q));palm(c,{**KIDP,**NIGHT},1190,lerp(1000,440,q),.42,-.3) if q>.05 else None;c.restore();mframe(c);c.rectangle(0,0,W,H);fill(c,'04100e',.35*(1-q));vig(c,.75)
def S_kid2(c,t,u,d):
    cam(c,1.04+.03*u,960,480);bgp(c,'warmV',5);c.rectangle(0,0,W,H);fill(c,'2a0c18',.45);glow(c,900,760,620,'ffc060',.55);kid(c,{**KIDP,**NIGHT},960,430,1.24,t,look=(0,-.25),wide=.25,brow=.45,mouth=tk('gb',t),tilt=.04);vig(c,.55)
def handbg(c):
    vg(c,0,0,W,H,[(0,'16302e'),(1,'0c1e1e')]);glow(c,1240,420,700,'ffb850',.8);glow(c,700,700,500,'3a8a78',.4)
def S_hand(c,t,u,d):
    cam(c,1.0+.06*u,960,470);bgp(c,'handbg');q=ss(u,0,.75);g=ss(u,1.15,1.6)
    for i in range(4):
        a=((u-.7)*.9-i*.22)
        if 0<a<1.2:el(c,960,430,90+330*a,90+330*a);line(c,10*(1.2-a),'d8fff0',.7*(1.2-a)/1.2)
    glow(c,960,430,320,'e8fff0',.65*q);palm(c,{**KIDP,**NIGHT},lerp(1330,1075,q)-60*g,lerp(700,575,q)+15*g,.95,-.42-.2*g,-1);palm(c,SELF,lerp(520,830,q)+8*g,lerp(980,690,q),1.2,.30-.06*g,1,backside=1)
    vig(c,.55)
def S_monday(c,t,u,d):
    s=VO['b4']+D['b4'][0]*.56;q=ss(t,s-.25,s+.55);cam(c,lerp(1.42,1.0,q),960,lerp(420,540,q));bgp(c,'warmH')
    def f():man(c,SELF,1060,330,.82,t,look=(-.1,0),smile=1.2,brow=-.1,flip=0);kid(c,KIDM,860,560,.74,t,smile=1.3,flip=1);palm(c,KIDM,752,790,.52,wave(t))
    inside(c,'coldH',f);mframe(c);cal(c,742,34,'HÉTFŐ',.55);c.rectangle(1024,24,232,66);fill(c,'f2e2b4',1,6);txt(c,'BORBÉLY',1140,72,42,'8a2428')
    if 1:back(c,DAD,1080,lerp(1240,990,q),.8,t)
    bow(c,800,868,1.0,KIDP['bow']);vig(c,.4)
def S_sad(c,t,u,d):
    cam(c,1.06+.03*u,960,470);bgp(c,'warmH',3);man(c,DAD,960,410,1.12,t,look=(-.45,.9),brow=-1.1,lid=.12,wide=.2,mouth=.08,bl=0)
    X=960-54*1.12;y=lerp(440,600,((u*.45)%1));path(c,[(X-14,y-26),(X-28,y+2,X,y+4,X-6,y),(X-4,y-8,X-10,y-18,X-14,y-26)]);fill(c,'d8f0ff',.95,3);palm(c,DAD,1165,840,.95,.06,-1)
    back(c,KIDM,800,930,.72,t,1);dim(c,'0a2a24',.10);vig(c,.5)
def S_end(c,t,u,d):
    k='b6';on=ss(t,EN[k]+.1,EN[k]+.35);cam(c,1.03+.03*u,960,470);bgp(c,'coldH',2);man(c,SELF,1040,330,.96,t,look=(0,0),smile=1.1*on,brow=-.1,mouth=tk(k,t)*.8,bl=0,flip=1);kid(c,KIDM,846,560,.86,t,look=(0,0),smile=1.2,flip=1,wide=.25*on,bl=0);vig(c,.6)
    y=lerp(-80,1130,ss(u,d-.55,d-.08));cloth(c,600,-80,720,y,t);a=ss(t,EN[k]+.3,EN[k]+.55)*(1-ss(u,d-.45,d-.25))
    c.save();c.identity_matrix();c.rectangle(0,1290,OW,300);fill(c,'06120f',.6*a);txt(c,'TE VISSZAADNÁD',540,1390,88,'ffffff',a=a);txt(c,'A KISLÁNYT?',540,1484,88,'ffd23a',a=a);txt(c,'Iratkozz fel, naponta három új történet!',540,1558,45,'ffffff',a=a);c.restore()
for k,v in list(globals().items()):
    if callable(v) and k not in M.__dict__:M.__dict__[k]=v
M.COL['ga']=M.COL['gb']=(1,.85,.35)
M.build([(S_hook,[(.12,'a1')],.12),(S_row,[(.05,'a2')],.15),(S_ribbon,[(.08,'a3')],.12),(S_alone,[(.05,'a4')],.2),(S_girl,[(.1,'a5')],.2),(S_father,[(.1,'a6')],.35),(S_kidcry,[(.05,'ga')],.3),(S_reveal,[(.25,'a7')],.45),(S_six,[(.1,'a8'),(.15,'a9')],.45),
(S_cover,[(.05,'b1')],.25),(S_lift,[(.3,'b2')],.25),(S_kid2,[(.15,'gb')],.35),(S_hand,[(.15,'b3')],.7),(S_monday,[(.15,'b4')],.35),(S_sad,[(.1,'b5')],.4),(S_end,[(.1,'b6')],3.2)])
if __name__=='__main__':M.main()
