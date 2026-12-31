from cast import *
import json,subprocess,os,soundfile as sf
from multiprocessing import Pool
cv2.setNumThreads(1);F=30;VERT=bool(os.environ.get('ALLO'));OW,OH=(1080,1920) if VERT else (W,H)   # ALLO=1: vertical Short, crops each landscape shot around its focus x
D=json.load(open('v/d.json'));VO={};EN={}
def env(k):
    a,_=sf.read(f'v/{k}.wav');n=1470;e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]);return np.convolve(e/e.max(),[.25,.5,.25],'same')
_E={}
def tk(k,t):
    if k not in _E:_E[k]=env(k)
    i=int((t-VO[k])*30);return float(cl(_E[k][i]*1.25)) if 0<=i<len(_E[k]) else 0
def cam(c,z,x=960,y=540,dx=0,dy=0):
    z=max(z,1.0)*(1.008 if dx or dy else 1);x=cl(x,960/z,W-960/z);y=cl(y,540/z,H-540/z);c.translate(960+dx,540+dy);c.scale(z,z);c.translate(-x,-y)
def dim(c,k,a):c.save();c.identity_matrix();c.rectangle(0,0,OW,OH);fill(c,k,a);c.restore()
def vig(c,a,k=(.02,0,.05),r0=330,x=960,y=520):c.save();c.identity_matrix();x,y,r0,r1=(540,y*1.62,r0*1.25,1500) if VERT else (x,y,r0,1180);g=C.RadialGradient(x,y,r0,x,y,r1);g.add_color_stop_rgba(0,*k,0);g.add_color_stop_rgba(1,*k,a);c.set_source(g);c.paint();c.restore()
_L={}
def B(name,bl=0,**k):
    key=(name,bl)
    if key not in _L:
        s=tex(layer(globals()[name]));_L[key]=blur(s,bl) if bl else s
        while len(_L)>5:_L.pop(next(iter(_L)))
    return _L[key]
def bgp(c,name,bl=0):ps(c,B(name,bl))
# --- shots: f(c,t,u,d)
def S_mont(c,t,u,d):
    n=min(2,int(u/d*3));q=u-n*d/3;cam(c,1.04+.02*q,1000,560);bgp(c,('ext','cabin','block')[n]);snow(c,t,200);dim(c,'000008',.18)
    if n==1:smoke(c,t)
def S_main(c,t,u,d):
    cam(c,1.1+.02*u);bgp(c,'cabin',9);snow(c,t,240);dim(c,'05030c',.55);a=ss(u,.2,.8);txt(c,'3 FÉLELMETES',960,470,150,'ffffff',a=a);txt(c,'TÉLI TÖRTÉNET',960,640,150,'e8402c',a=ss(u,.7,1.3))
def title(n,name,bg):
    def f(c,t,u,d):
        cam(c,1.06+.015*u);bgp(c,bg,10);snow(c,t,200);dim(c,'05030c',.6);txt(c,n,960,430,170,'e8402c',a=ss(u,.1,.5));txt(c,name,960,620,120,'ffffff',a=ss(u,.4,.9))
    return f
def X_ext(z0=1.02,dz=.01,car_=None,man=0,cx=1000,cy=590,bg='ext'):
    def f(c,t,u,d):
        cam(c,z0+dz*u,cx,cy);bgp(c,bg)
        if car_=='in':x=lerp(2300,560,1-(1-cl((u-.2)/2.8))**2.4);car(c,x,870-(x-560)*.03,1,t)
        if car_=='out':x=560-1500*max(0,(u-.6)/2.6)**2;car(c,x,870-(x-560)*.03,1,t)
        if car_=='stay':car(c,560,870,1,t)
        if man:fig(c,905,935,250,'4a4238','2c2830',hat='3c4450')
        snow(c,t,220 if bg=='ext' else 60)
    return f
def X_clerk(look=((0,.1),(0,.1)),t0=.5,wide=0,brow=.2,say=None,shake=0,z=1.0,turn=(0,0),night_=1,down=0):
    def f(c,t,u,d):
        g=ss(u,t0,t0+.45);c.save();cam(c,z*(1.03+.008*u),960,500);c.save();bgp(c,'shop',5);c.save();c.rectangle(612,202,696,536);c.clip();snow(c,t,80,2,.7);c.restore();c.restore();sh=shake*sin((u-t0)*8)*ss(u,t0,t0+.1)*(1-ss(u,t0+1.1,t0+1.4)) if shake else 0
        lk=(lerp(look[0][0],look[1][0],g)+sh*.3,lerp(look[0][1],look[1][1],g));act(c,MAN,960,470,1.12,t,look=lk,wide=wide*g,brow=lerp(.2,brow,g),turn=lerp(*turn,g)+sh*.7,mouth=tk(say,t)*.8 if say else 0);ps(c,layer_('counter'));c.restore();vig(c,.35)
    return f
def layer_(n):
    if ('l',n) not in _L:_L[('l',n)]=layer(globals()[n])
    return _L[('l',n)]
def X_bell(c,t,u,d):
    cam(c,1.0+.02*u,960,lerp(420,520,ss(u,1.,2.5)));bgp(c,'shopdoor');c.save();c.rectangle(655,165,610,730);c.clip();snow(c,t,160,4,1.2,wind=140);c.restore();bell(c,u,.25);[snow(c,t*1.6,1,i,.5) for i in range(0)]
def X_clock(h,m,bg='wall',sp=0):
    def f(c,t,u,d):cam(c,1.02+.03*u,960,530);(bgp(c,'wall') if bg=='wall' else logs(c,0,0,W,H));clock(c,h,m+sp*ss(u,.3,d-.3),t);vig(c,.6)
    return f
def X_drvdoor(c,t,u,d):
    cam(c,1.05+.02*u,960,520);bgp(c,'shopdoor',3);act(c,DRV,960,500,.98,t,look=(.1,.05),smile=1.2*ss(u,.5,1),brow=-.2,lid=.1);vig(c,.35)
def X_drv(k,smile=0,down=0,z=1.4,bg='shopdoor'):
    def f(c,t,u,d):
        q=ss(t,EN[k]+.15,EN[k]+.6) if down else 0;cam(c,1.0+.02*u,960,500);bgp(c,bg,7);act(c,DRV,1000,490,z,t,look=(lerp(-.2,-.35,q),lerp(0,1.25,q)),mouth=tk(k,t),turn=-.3,brow=-.2 if smile else .55,smile=smile*(1-tk(k,t)),lid=.18*q,o=1,wide=.25 if down else 0);vig(c,.5 if down else .3)
    return f
def X_tilt(c,t,u,d):
    q=ss(u,.2,d*.75);cam(c,lerp(1.05,1.9,q),960,lerp(500,1010,q));bgp(c,'shop',5);act(c,MAN,960,470,1.12,t,look=(-.2,.1),wide=.3,brow=-.3);ps(c,layer_('counter'));vig(c,.5+.3*q)
def X_window(man=1,z=1.):
    def f(c,t,u,d):
        cam(c,z*(1.+.05*u),960,560);bgp(c,'outside')
        if man:fig(c,1190,880,350,'4a4238','2c2830',hat='3c4450',skin='c9b09c');glow(c,960,600,60,'000000',.0)
        snow(c,t,240,6,1.3);c.save();c.identity_matrix();c.translate(0,0);c.rectangle(0,0,W,70);fill(c,'20242c',1,7);c.rectangle(0,1010,W,70);fill(c,'20242c',1,7);c.rectangle(940,0,34,H);fill(c,'20242c',1,7);path(c,[(120,70),(420,70),(140,1010),(-160,1010)]);fill(c,'ffffff',.05);c.restore();vig(c,.55)
    return f
def outside(c):
    vg(c,0,0,W,H,[(0,'070c1e'),(.6,'243056'),(.62,'5a689a'),(1,'8a98c4')]);firs(c,640,'121a34',seed=7,h=(240,460));firs(c,690,'0a1022',seed=2,h=(260,420),edge='4a5a8c');vg(c,0,670,W,410,[(0,'6a78a8'),(1,'9aa8d0')]);glow(c,960,820,620,'ff8a5a',.30,.5)
def X_clerkphone(c,t,u,d):
    q=ss(t,VO['a15']+D['a15'][0]*.62,VO['a15']+D['a15'][0]*.72);cam(c,1.1+.01*u,960,480);bgp(c,'shop',6);glow(c,960,860,420,'80b0ff',.5*(1-q));act(c,MAN,960,470,1.12,t,look=(lerp(.1,-.5,q),lerp(1.1,0,q)),lid=.3*(1-q),wide=.9*q,brow=lerp(.3,-.8,q),turn=-.3*q,mouth=.25*q);ps(c,layer_('counter'));vig(c,.5)
def X_duo(face='smile',up=0):
    def f(c,t,u,d):
        cam(c,1.03+.012*u,960,500);bgp(c,'office',4);w=1 if face=='shock' else 0;g=ss(u,.2,.6);act(c,KAT,1290,560,1.0,t,look=(-.35,.55-w*.2),turn=-.4,smile=1 if not w else 0,wide=w*g,brow=-.9*w,mouth=.4*w*g,o=1.3);act(c,MAN,700,500,1.1,t,look=(.35,.6-w*.2),turn=.4,smile=.7 if not w else 0,wide=w*g,brow=-.8*w*g,mouth=.3*w*g);dim(c,'3a70c0',.13+.02*sin(t*17));vig(c,.6,y=640)
    return f
def cctvscene(c,t,man=1,wx=1330,wy=800,up=0,wo=1):
    ps(c,B('camback'))
    if wo:
        c.save();c.rectangle(1060,650,560,380);c.clip();act(c,WOM,wx,wy,.62,t,look=(0,lerp(.95,-.4,up)),lid=.45*(1-up),wide=up,brow=-.9,bl=0);c.restore()
    if man:
        c.save();c.translate(700,300);c.scale(1.12,1.12);torso(c,{**MAN,'tag':''},sin(t*1.7));path(c,[(-100,236),(-30,262,30,262,100,236),(150,276),(214,298),(198,420,214,600,220,780),(-220,780),(-214,600,-198,420,-214,298),(-150,276)]);fill(c,'9a3228',1,4);c.rectangle(-206,520,414,34);fill(c,'d8dcd8');path(c,[(-104,240),(-84,204),(-30,226,30,226,84,204),(104,240),(30,270,-30,270,-104,240)]);fill(c,'3a4356',1,4)
        smooth(c,[(-120,-40),(-96,-160),(0,-206),(96,-160),(120,-40),(104,80),(60,140),(-60,140),(-104,80)]);fill(c,MAN['skin'][1],1,4);path(c,[(-128,0),(-142,-40),(-146,-120),(-122,-180),(-60,-236),(40,-246),(110,-196),(146,-110),(134,-20),(120,60),(88,96),(70,84),(40,120),(10,96),(-30,122),(-60,92),(-96,96),(-120,50)]);fill(c,MAN['hk'],1,4);c.restore()
def camback(c):
    vg(c,0,0,W,H,[(0,'8a9490'),(.5,'6c7674'),(1,'3c4244')]);c.rectangle(260,70,1400,440);fill(c,'0e1630',1,8);glow(c,620,330,420,'ff6a48',.6);glow(c,1250,280,300,'ffe0a0',.6)
    for x in(720,1190):c.rectangle(x,70,14,440);fill(c,'9aa2a2',1,3)
    c.rectangle(0,560,W,44);fill(c,'b98a5c',1,5);c.rectangle(0,604,W,480);fill(c,'5c4436',1,4)
    for x in(60,1060):c.rectangle(x,650,560 if x>1000 else 380,380);fill(c,'120d14',1,6)
    r=random.Random(2)
    for i in range(5):c.rectangle(80+i*66,860-i%2*30,58,170+i%2*30);fill(c,r.choice(['8a7050','6a5646','5a6a64']),1,4)
def X_cctv(clk,man=1,enter=0,up=0,zoom=0):
    def f(c,t,u,d):
        z=1+zoom*ss(u,.8,d)**1.5;cam(c,z,lerp(960,1330,min(1,zoom*2) and ss(u,.8,d)),lerp(540,800,min(1,zoom*2) and ss(u,.8,d)))
        if enter:
            q=ss(u,1.9,3.6);e=ss(u,4.6,6.6)
            cctvscene(c,t,0,lerp(1800,1330,e),lerp(900,800,e),0,e>0)
            if q<1 or e<=0:x=lerp(2050,1660,q);c.save();c.rectangle(260,70,1700,492);c.clip();fig(c,x,820,560,'6a7a74','3a3a4a',hr='4a2a22',lh='4a2a22',t=u*1.6,walk=1 if q<1 else 0,flip=-1);c.restore()
        else:cctvscene(c,t,man,up=ss(u,up,up+.3) if up else 0)
    f.cctv=clk;return f
def X_shush(c,t,u,d):
    a=ss(u,.1,.5);cam(c,1.02+.04*u,960,500);bgp(c,'under');j=1.2*sin(t*37);act(c,WOM,960+j,470,1.4,t,look=(0,-.2),wide=1,brow=-.9,bl=0);c.save();c.translate(960+j,470+1.6*sin(t*1.7));c.scale(1.4,1.4);c.translate(0,(1-a)*420);shush(c,WOM);c.restore();vig(c,.85)
def X_under(eyes=0):
    def f(c,t,u,d):
        cam(c,1.05+.03*u,960,560);bgp(c,'under')
        if not eyes:c.save();c.translate(960,960);c.rotate(.08);c.rectangle(-150,-46,300,92);fill(c,'efe6d0',1,5);[brush(c,[(-120,y),(0,y-3),(118,y)],3,'243058',.8) for y in(-18,2,22)];c.restore()
        else:
            q=ss(u,1.2,1.9);b=1-blink(t,.8)
            for x in(905,1015):el(c,x,560,17,12*b*q);fill(c,'e8ecf4',q);el(c,x,560,6,9*b*q);fill(c,'0a0810',q)
        vig(c,.9 if not eyes else .97,r0=200)
    return f
def X_paper(k,lines,z=96):
    def f(c,t,u,d):cam(c,1.02+.02*u,960,530);bgp(c,'paper');handtxt(c,lines,z,(t-VO[k]+.4)/(D[k][0]+.3));vig(c,.6)
    return f
# ---- story 2
def X_cabin(z0=1.02,cx=960,cy=580,dz=.012,dawn_=0):
    def f(c,t,u,d):
        cam(c,z0+dz*u,cx,cy);bgp(c,'cabin');smoke(c,t)
        if dawn_:dim(c,'ffb890',.32)
        snow(c,t,230 if not dawn_ else 40)
    return f
def X_trio(c,t,u,d):
    cam(c,1.03+.01*u,1000,560);bgp(c,'cabinin',3);fire(c,t);c.save();c.rectangle(1190,180,410,340);c.clip();snow(c,t,60,4,.6);c.restore();act(c,ZSO,1500,560,.86,t,look=(-.6,0),turn=-.5,smile=1,o=.7);act(c,PET,1110,610,.80,t,look=(-.3 if int(u/2)%2 else .5,.0),turn=.1,smile=1,o=2);act(c,GER,730,600,.9,t,look=(.6,0),turn=.5,smile=.8);vig(c,.45)
def X_lowfire(c,t,u,d):
    if u<d*.45:cam(c,1.7+.03*u,430,740);bgp(c,'cabinin');fire(c,t,s=.55);vig(c,.6)
    else:
        q=u-d*.45;cam(c,1.05+.01*q,960,540);bgp(c,'cabindoor');c.save();c.rectangle(640,100,640,890);c.clip();w=cl(q/3.8);fig(c,960+30*w,lerp(985,770,w),lerp(620,150,w),'5a6a94','2c3048',hr='c49a5a',hat='8a3048',t=q*1.5,walk=1,lh='c49a5a');snow(c,t,150,4,1);c.restore();vig(c,.45)
def X_face(p,bg,bl=6,x=960,y=490,z=1.4,look=(0,0),look2=None,sw=.8,say=None,wide=0,brow=0,turn=0,rim=None,snowy=0,smile=0,tint=None,vg_=.5,mouth=0,lid=0,fx=None,snowf=0,bl_=1,zoom=.012,tilt=0):
    def f(c,t,u,d):
        g=ss(u,sw,sw+.4) if look2 else 0;l=tuple(lerp(a,b,g) for a,b in zip(look,look2 or look));cam(c,1.02+zoom*u,960,500);bgp(c,bg,bl)
        if fx:fx(c,t,u,d)
        m=tk(say,t) if say else mouth;act(c,p,x,y,z,t,look=l,wide=wide*(g if look2 else 1),brow=brow,turn=turn,rim=rim,snowy=snowy,smile=smile*(1-min(1,m*3)),mouth=m,lid=lid,bl=bl_,tilt=tilt)
        if snowf:snow(c,t,snowf,3,1.6)
        if tint:dim(c,*tint)
        vig(c,vg_)
    return f
def firefx(c,t,u,d):glow(c,300,900,900,'ff8a30',.42+.08*sin(t*9)+.05*sin(t*23))
def X_petdoor(c,t,u,d):
    cam(c,1.05+.025*u,960,520);bgp(c,'cabindoor',2);c.save();c.rectangle(640,100,640,890);c.clip();snow(c,t,170,4,1.3,wind=160);act(c,PEG,960,520,.98,t,look=(0,.05),snowy=1,lid=.12,bl=0);c.restore();vig(c,.6)
def X_petfire(c,t,u,d):
    cam(c,1.08+.015*u,800,560);bgp(c,'cabinin',2);fire(c,t);act(c,PEG,880,590,.95,t,look=(-.9,.35),turn=-.6,snowy=1,lid=.2,rim='ff9a50',bl=0);act(c,ZSO,1490,600,.86,t,look=(-.8,.05),turn=-.6,brow=-.3,o=1);vig(c,.5)
def X_joke(c,t,u,d):
    h=d*.42
    if u<h:X_face(ZSO,'cabinin',6,look=(-.6,0),turn=-.4,smile=1.2,fx=firefx,mouth=.45*abs(sin(u*9)))(c,t,u,h)
    else:
        q=u-h;s=ss(q,1.,1.25)-ss(q,2.2,2.45)*2+ss(q,3.3,3.55);cam(c,1.0+.05*q,960,500);bgp(c,'cabinin',9);firefx(c,t,u,d);act(c,PEG,960,520,1.9,t,look=(s,0),snowy=1,lid=.05,bl=0,rim='ff9a50');vig(c,.6)
def X_lie(wide=0,open_=1):
    def f(c,t,u,d):
        cam(c,1.02+.012*u);bgp(c,'bedroom',6);c.save();rrect(c,120,560,1700,620,90);fill(c,'6a78a8',1,7);rrect(c,300,470,1150,330,130);fill(c,'9aa8d0',1,7);c.translate(930,560);c.rotate(-1.28);c.scale(1.35,1.35);g=ss(u,.5,.8) if open_ else 1;c.save();c.rectangle(-400,-400,800,700);c.clip();act(c,GER,0,0,1,t,look=(.55,-.75*g),lid=(1-g),wide=wide,brow=-.7,body=0,bl=0);c.restore();c.restore();path(c,[(1130,480),(1300,420,1700,460,1960,480),(1960,1100),(700,1100),(900,900,1060,760,1130,480)]);fill(c,'5c4a78',1,7);dim(c,'0a1030',.42);vig(c,.7)
    return f
def X_bedwide(mode):
    def f(c,t,u,d):
        cam(c,1.02+.012*u,960,560);bgp(c,'bedroom');bed(c,1480,860,1.0,1 if mode=='empty' else 0) if mode!='empty' else None
        if mode=='empty':bed(c,1250,800,1.35,1);dim(c,'ffd0b0',.12)
        else:
            on=1 if mode=='stand' else (u<d*.62)
            if on:c.save();fig(c,980,905,640,'26304e','121626',skin='6a7a9c',hr='4a4a5a',hat='2a1a2c',lh='5a5668');c.restore();[(el(c,980+q*13,313,3.6,3.6),fill(c,'cfe0ff',.9)) for q in(-1,1)]
            bed(c,620,880,1.15)
            if mode=='gone' and d*.62<u<d*.62+.12:dim(c,'000000',1)
        vig(c,.7)
    return f
def X_phone(app,rows,z0=1.,y=540,dz=.02,shake=0):
    def f(c,t,u,d):cam(c,z0+dz*u,960,y);phone(c,app,rows(t,u) if callable(rows) else rows,t,shake if int(t*1.4)%2 else 0);vig(c,.45)
    return f
def X_tracks(pan=0):
    def f(c,t,u,d):
        if pan:q=ss(u,0,d*.9);cam(c,lerp(2.6,1.05,q),lerp(1030,960,q),lerp(600,560,q));bgp(c,'tracks');snow(c,t,40,3,.8)
        else:cam(c,1.02+.01*u);bgp(c,'tracks',1);ps(c,layer_('frost'))
        vig(c,.35)
    return f
def X_duo2(c,t,u,d):
    g=ss(u,1.2,1.9);cam(c,1.04+.015*u,960,500);bgp(c,'cabinin',7);act(c,ZSO,1300,530,1.08,t,look=(-.3*(1-g),-1.3*g),turn=-.3,wide=.6*g,brow=-.6*g,tilt=-.04*g,o=1);act(c,GER,650,520,1.08,t,look=(.3*(1-g),-1.3*g),turn=.3,wide=.9*g,brow=-.9*g,mouth=.2*g,tilt=.04*g);dim(c,'8098d0',.12);vig(c,.6)
def X_attic(c,t,u,d):
    q=ss(u,VO['b18']+D['b18'][0]+.5-(t-u),d-.7);sh=3*math.exp(-((t-VO['b18']-1.8)*3)**2);cam(c,1.05+.03*u+.12*q,960,480,sh*sin(t*60));bgp(c,'attic');hatch(c,q,t);vig(c,.75);dim(c,'0a1030',.2)
# ---- story 3
def X_block(run=0,walk=1,z=1.03,cx=960,cy=600):
    def f(c,t,u,d):
        cam(c,z+.012*u,cx,cy);bgp(c,'block')
        if run:x=955+run*215*u;fig(c,x,965,260,'d85a28','2c3048',hat='e0622c',t=u*2.4,walk=1.25,bagk=None)
        elif walk:x=lerp(330,900,cl(u/d));fig(c,x,980,270,'d85a28','2c3048',hat='e0622c',t=u*1.1,walk=.8,bagk='e0622c')
        snow(c,t,240)
    return f
def ORD(n,note):return [('Új rendelés',36,'1a1a22'),('ma, 20:00',26,'6a7080'),('-',0,0),('IX. emelet, 34. ajtó',32,'1a1a22'),(f'{n} adag húsleves',30,'1a1a22'),('-',0,0),('Megjegyzés:',26,'6a7080')]+[(s,32,'c03a2c') for s in note]
STD=["„Csengess kettőt,","tedd le,","és ne nézz be.”"]
def X_corr(o0=0,o1=0,bags=1,name='',man=1,z=1.03,cy=560,t0=.6,ring=None,dz=.012,leave=99):
    def f(c,t,u,d):
        fl=.55 if int(t*13)%29==0 else 1;cam(c,z+dz*u,960,cy);bgp(c,'corr34');door34(c,lerp(o0,o1,ss(u,t0,t0+1.4)),name)
        if bags:bag(c,960,1010,bags)
        if man:q=max(0,u-leave);fig(c,520-q*300,1040,640,'d85a28','2c3048',hat='e0622c',t=q*1.5,walk=1 if q>0 else 0,flip=-1 if q>0 else 1,bagk='e0622c')
        dim(c,'08100c',.12 if fl==1 else .45);vig(c,.5)
    return f
def X_plate(c,t,u,d):
    k='c11';q=ss(t,VO[k]+1.0,VO[k]+1.9);cam(c,1.0+.05*u,960,510);bgp(c,'plate');txt(c,'VARGA',960,490,120,INK,a=q);txt(c,'LEVENTE',960,625,120,INK,a=ss(t,VO[k]+1.5,VO[k]+2.4));vig(c,.6)
def X_dine(mode='warm',z=1.02,cy=540):
    def f(c,t,u,d):
        cam(c,z+.014*u,960,cy);bgp(c,'dining',2)
        if mode!='empty':
            lk=(.0,0) if mode=='you' else (.0,.0);act(c,OWO,600,520,.92,t,look=(lk[0]+.15,lk[1]),smile=1.3,turn=.15,o=1);act(c,OMA,1330,510,.95,t,look=(-.15,0),smile=1.1,turn=-.15,o=2.2)
        dtable(c,t) if mode!='empty' else (c.rectangle(-20,850,W+40,240),fill(c,'8a8478',1,6))
        if mode=='empty':dim(c,'0a1428',.46)
        vig(c,.5 if mode!='empty' else .8)
    return f
def X_frames(c,t,u,d):
    q=ss(u,.3,d-.2);cam(c,lerp(1.5,1.02,ss(u,d-1.6,d)),lerp(420,1500,q)*(1-ss(u,d-1.6,d))+960*ss(u,d-1.6,d),lerp(480,540,ss(u,d-1.6,d)))
    frames(c,LEV,t,lambda i,x,y:act(c,LEVN,x,y+20,.92,t*0+1,smile=1.3,look=(0,0),bl=0,o=i));vig(c,.5)
def X_photo(c,t,u,d):cam(c,1.7+.06*u,960,410);frames(c,LEV,t,lambda i,x,y:act(c,LEV if i==1 else LEVN,x,y+20,.92,1,smile=1.3,bl=0));dim(c,'0a1428',.35);vig(c,.7)
def X_end(c,t,u,d):
    cam(c,1.08+.01*u);bgp(c,'block',10);snow(c,t,200);dim(c,'05030c',.62);txt(c,'IRATKOZZ FEL!',960,500,150,'e8402c',a=ss(u,.1,.6));txt(c,'Hamarosan új történetek a Scaryvidsen',960,640,60,'ffffff',a=ss(u,.5,1))
SHOTS=[(S_mont,[(.6,'i1')],.3),(S_main,[(.7,'i2')],1.4),
(title('1.','A BENZINKÚT','ext'),[(.6,'a0')],.9),(X_ext(),[(.6,'a1'),(.7,'a2')],.5),(X_clerk(((0,.9),(-.5,.0)),1.2),[(.5,'a3')],.9),(X_bell,[(.9,'a4')],.6),(X_clerk(((-.6,0),(.6,0)),1.,.3,-.2,turn=(-.4,.4)),[(.5,'a5')],.9),
(X_clock(2,0),[],1.7),(X_ext(car_='in'),[(1.2,'a6')],.8),(X_drvdoor,[(.5,'a7')],.7),(X_drv('ad1',1),[(.4,'ad1')],.9),(X_clerk(((-.3,0),(-.2,0)),.6,0,.1,shake=1,turn=(-.2,-.2)),[(.4,'a8')],.5),(X_ext(car_='out'),[(.5,'a9')],1.3),
(X_clock(3,0),[],1.6),(X_ext(1.12,.012,'in',cx=900,cy=640),[(1.,'a10')],.7),(X_drv('ad2',0,1),[(.7,'ad2')],1.6),(X_tilt,[(.3,'a11')],1.),(X_clerk(((-.4,0),(-.6,.1)),.5,.5,-.6,turn=(-.3,-.5)),[(.4,'a12')],.9),
(X_clock(4,0),[],1.6),(X_ext(1.25,.02,'stay',1,cx=860,cy=680),[(.8,'a13')],.7),(X_window(),[(.5,'a14')],1.4),(X_clerkphone,[(.4,'a15')],.5),(X_window(0),[],2.0),
(X_ext(bg='dawn'),[(.5,'a16')],.4),(X_duo(),[],1.8),(X_cctv('01:15',enter=1),[(.7,'a17')],1.),(X_cctv('02:03',zoom=.35),[(.5,'a18')],.6),(X_cctv('03:07',up=1.6,zoom=.9),[(.4,'a19')],.6),(X_shush,[],3.),
(X_duo('shock'),[(.4,'a20')],.4),(X_under(),[],1.8),(X_paper('aw',['Köszönöm,','hogy nemet','mondott.']),[(.5,'aw')],1.6),(X_ext(bg='dawn',z0=1.1),[(.5,'a21')],.8),(X_clerk(((-.2,0),(.1,1.2)),4.2,.2,-.3,z=1.12),[(.5,'a22')],1.6),
(title('2.','A FAHÁZ','cabin'),[(.7,'b0')],.9),(X_cabin(),[(.6,'b1')],.6),(X_trio,[(.4,'b2')],1.),(X_lowfire,[(.5,'b3')],1.),(X_clock(9,2,'logs',18),[(.5,'b4')],1.),(X_face(GER,'cabinin',look=(.3,.3),look2=(-.7,0),sw=3.0,wide=.6,brow=-.4,fx=firefx),[(.4,'b5')],2.0),
(X_petdoor,[(1.0,'b6')],1.),(X_face(ZSO,'cabinin',look=(-.4,0),turn=-.4,say='bz1',brow=.3,fx=firefx),[(.4,'bz1')],.6),(X_face(PEG,'cabindoor',7,look=(0,0),say='bp1',snowy=1,snowf=40,bl_=0,z=1.6),[(1.1,'bp1')],1.5),(X_petfire,[(.5,'b7')],1.2),(X_joke,[(.4,'b8')],1.3),
(X_face(PEG,'cabinin',9,look=(-.9,.3),look2=(.0,0),sw=5.2,turn=-.2,snowy=1,z=1.7,rim='ff9a50',fx=firefx,bl_=0,vg_=.6,zoom=.03),[(.5,'b9')],1.8),(X_lie(.5),[(.9,'b10')],.5),(X_bedwide('stand'),[],2.2),(X_face(PEG,'bedroom',8,look=(0,.7),say='bp2',snowy=1,z=1.75,bl_=0,tint=('0a1030',.38),vg_=.8,tilt=.1),[(.9,'bp2')],1.3),(X_lie(1.2,0),[(.4,'b11')],1.),(X_bedwide('gone'),[(.5,'b12')],1.2),
(X_phone('HÍVÁS',[('Bejövő hívás',34,'6a7080'),('Petra',80,'1a1a22'),('-',0,0),('06:12',40,'6a7080')],shake=1),[(.8,'b13')],.5),(X_face(GER,'bedroom',7,look=(.5,.1),turn=.3,wide=.2,brow=-.4,tint=('ffd0b0',.10)),[(.4,'bp3')],.4),(X_face(GER,'bedroom',7,look=(.5,.1),look2=(1.1,.2),sw=1.4,z=1.75,turn=.3,wide=1.1,brow=-.9,tint=('ffd0b0',.10),mouth=.15),[(.3,'bp4')],1.2),
(X_bedwide('empty'),[(.7,'b14')],1.4),(X_tracks(),[(.5,'b15')],.8),(X_tracks(1),[(.4,'b16')],1.2),(X_duo2,[(.4,'b17')],1.4),(X_attic,[(.6,'b18')],3.8),
(title('3.','A FUTÁR','block'),[(.7,'c0')],.9),(X_block(),[(.6,'c1')],.7),(X_phone('ÉTELFUTÁR',ORD(1,STD)),[(.5,'c2')],.5),(X_phone('ÉTELFUTÁR',ORD(1,STD),1.45,690,.03),[(.4,'c3')],.8),(X_corr(leave=4.4),[(.6,'c4')],.7),(X_corr(.17,.17,2,cy=580,z=1.08),[(.6,'c5')],.7),
(X_face(LEV,'corr34',7,look=(-.1,.1),look2=(1.05,0),sw=1.,turn=.3,wide=.4,brow=-.3,fx=lambda c,t,u,d:glow(c,1700,560,700,'ffd080',.55)),[(.5,'c6')],1.2),(X_phone('ÉTELFUTÁR',lambda t,u:ORD(3,["„Ma te is velünk","eszel.”"] if t>EN['c7']-.6 else ['...'])),[(.5,'c7')],.6),(X_phone('ÉTELFUTÁR',ORD(3,["„Ma te is velünk","eszel.”"]),1.5,680,.04),[(.4,'c8')],1.2),
(X_face(LEV,'block',8,look=(.2,.3),smile=1,snowf=50,brow=-.2),[(.4,'c9')],.7),(X_corr(0,0,3,name=' ',cy=520,z=1.05,dz=.05),[(.6,'c10')],.5),(X_plate,[(.5,'c11')],1.4),(X_corr(0,1,0,man=0,t0=.2),[],1.8),(X_dine(),[(.4,'c12')],1.),(X_face(OWO,'dining',7,look=(0,0),say='cw1',smile=1.4,brow=-.4),[(.5,'cw1')],1.),(X_face(OMA,'dining',7,look=(0,.1),say='cm1',smile=1),[(.4,'cm1')],.9),
(X_face(LEV,'corr34',7,look=(0,.1),look2=(-1.,-.4),sw=.7,wide=1.1,brow=-.9,mouth=.15,fx=lambda c,t,u,d:glow(c,300,560,800,'ffd080',.5)),[(.4,'c13')],.5),(X_frames,[(.4,'c14')],1.2),(X_dine('you',1.3,520),[],1.6),(X_block(run=1),[(.4,'c15')],1.),(X_face(LEV,'manager',5,look=(-.3,.1),turn=-.2,brow=-.5),[(.5,'c16')],.4),(X_face(MGR,'manager',5,look=(.2,0),turn=.2,say='ck1',brow=-.3),[(.4,'ck1')],.9),(X_dine('empty'),[(.5,'c17')],.8),(X_photo,[(.4,'c18')],1.8),
(X_phone('ÉTELFUTÁR',ORD(1,['...'])),[(.6,'c19')],.4),(X_phone('ÉTELFUTÁR',lambda t,u:ORD(1,['„Megvárunk.”'] if t>EN['c20']-.2 else ['...']),1.5,680,.04),[(.4,'c20')],.3),(X_dine('you',1.12),[(.7,'cw2')],3.0),
(X_block(walk=0,z=1.2,cy=700),[(.6,'o1')],.5),(X_under(1),[(.6,'o2')],1.8),(X_end,[],5.0)]
SC=[];DUR=0
def build(shots):
    """timing from the recorded lines; a shot is (function, [(pause, line key)...], pause after[, focus x for vertical])"""
    global SHOTS,DUR;SHOTS=shots;SC.clear();VO.clear();EN.clear();t=0
    for i,x in enumerate(shots):
        f,ls,post=x[:3];s=t
        for g,k in ls:t+=g;VO[k]=t;t+=D.get(k,[2])[0];EN[k]=t
        t=round((t+post)*F)/F;SC.append((i,round(s*F)/F,t))
    DUR=t
build(SHOTS)
COL={'ad':(1,.8,.45),'aw':(.75,.95,.8),'bz':(.65,.95,.7),'bp':(.75,.85,1),'cw':(1,.75,.9),'cm':(1,.85,.6),'ck':(.7,.95,1)}
def wrap(c,T,mx=1500):
    w=T.split();X=lambda a:c.text_extents(' '.join(a))[4]
    if X(w)<=mx:return [T]
    b=min(range(1,len(w)),key=lambda i:max(X(w[:i]),X(w[i:])));return [' '.join(w[:b]),' '.join(w[b:])]
def wrap3(c,T,mx=900):
    w=T.split();X=lambda a:c.text_extents(' '.join(a))[4]
    for n in(1,2,3,4):   # fewest lines, then the most even ones; no single short word left alone
        best=None
        for cut in __import__('itertools').combinations(range(1,len(w)),n-1):
            q=[0,*cut,len(w)];L=[w[q[i]:q[i+1]] for i in range(n)];m=max(map(X,L))+sum(90 for l in L[:-1] if l[-1].lower() in('a','az','egy','és'))
            if max(map(X,L))<=mx and (best is None or m<best[0]):best=(m,[' '.join(l) for l in L])
        if best:return best[1]
    return [T]
def pages(T):
    P=[];cur=''
    for s in __import__('re').findall(r'[^.!?]+[.!?]+|[^.!?]+$',T):
        s=s.strip()
        if cur and len(cur)+len(s)>30:P.append(cur);cur=s
        else:cur=(cur+' '+s).strip()
    return P+[cur]
def caps(c,t):
    F_(c);z=60 if VERT else 52;c.set_font_size(z)
    for k,s0 in VO.items():
        d=D[k][0];tail=min([.35]+[v-.04-s0-d for v in VO.values() if v>s0+.01])
        if s0-.03<=t<s0+d+tail:
            P=pages(D[k][1]);LN=lambda p:len(p.replace('412','x'*18).replace('380','x'*18));tot=sum(map(LN,P));q=0
            for i,p in enumerate(P):
                a=s0+d*q/tot;q+=LN(p);b=s0+d*q/tot if i<len(P)-1 else s0+d+tail
                if a-.03*(i==0)<=t<b:
                    dl=k[:2] in COL and not k[1].isdigit();L=wrap3(c,('– ' if dl else '')+p) if VERT else wrap(c,('– ' if dl else '')+p);lh=76 if VERT else 64;y=(1500 if VERT else 1012)-(len(L)-1)*lh
                    for l in L:
                        e=c.text_extents(l);c.new_path();c.move_to(OW/2-e[4]/2,y);c.text_path(l);c.set_source_rgba(0,0,0,.92);c.set_line_width(13);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*(COL[k[:2]] if dl else (1,1,1)));c.fill();y+=lh
FADEIN={0,2}
def frame(i,t):
    f_,s,e=SHOTS[i][0],SC[i][1],SC[i][2];f=C.ImageSurface(C.FORMAT_ARGB32,OW,OH);c=C.Context(f);c.save();q=OH/H
    if VERT:fx=SHOTS[i][3] if len(SHOTS[i])>3 else 960;c.translate(540-fx*q,0);c.scale(q,q)
    f_(c,t,t-s,e-s);c.restore();f.flush();clk=getattr(f_,'cctv',None);buf=np.frombuffer(f.get_data(),np.uint8).reshape(OH,OW,4)
    if clk:
        g=cv2.cvtColor(buf,cv2.COLOR_BGRA2GRAY);g=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(960,540),interpolation=cv2.INTER_AREA),(0,0),.8),(OW,OH));r=np.random.default_rng(int(t*30));nz=cv2.resize(r.integers(0,34,(270,480),dtype=np.uint8),(OW,OH),interpolation=cv2.INTER_NEAREST);g=cv2.add(cv2.convertScaleAbs(g,alpha=1.0),nz);g[::4]=cv2.convertScaleAbs(g[::4],alpha=.72);y=int((t*260)%OH);g[y:y+36]=cv2.add(g[y:y+36],18);buf[:,:,0]=cv2.convertScaleAbs(g,alpha=.92);buf[:,:,1]=g;buf[:,:,2]=cv2.convertScaleAbs(g,alpha=.84);f.mark_dirty();c=C.Context(f);txt(c,'KAM 2',70,96 if not VERT else 170,46,'ffffff',0);txt(c,f'{clk}:{int(12+(t-s)):02d}',OW-480 if not VERT else 700,96 if not VERT else 170,46,'ffffff',0)
        if int(t*2)%2:el(c,262,80 if not VERT else 154,14,14);fill(c,'ff3030')
    k=1
    if (s==0 and not VERT) or f_.__qualname__.startswith('title') or f_ is X_end:k=min(k,(t-s)/.6)
    if i+1<len(SHOTS) and (SHOTS[i+1][0].__qualname__.startswith('title') or SHOTS[i+1][0] is X_end):k=min(k,(e-t)/.7)
    if i==len(SHOTS)-1 and not VERT:k=min(k,(e-t)/(.15 if VERT else 1.))
    if k<1:c=C.Context(f);c.rectangle(0,0,OW,OH);c.set_source_rgba(0,0,0,1-cl(k));c.fill()
    c=C.Context(f);caps(c,t);f.flush();return cv2.cvtColor(np.frombuffer(f.get_data(),np.uint8).reshape(OH,OW,4),cv2.COLOR_BGRA2RGB)
def rend(i):
    _,s,e=SC[i];p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {OW}x{OH} -r {F} -i - -c:v libx264 -crf 19 -preset veryfast -threads 1 -pix_fmt yuv420p tmp_{i:03d}.mp4'.split(),stdin=subprocess.PIPE)
    for j in range(round(s*F),round(e*F)):p.stdin.write(frame(i,j/F+1e-4).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{i:03d}.mp4',f's_{i:03d}.mp4');print(i,end=' ',flush=True)
def main():
    import sys
    if sys.argv[1]=='info':print(round(DUR,1),len(SC),[ (i,round(a,1)) for i,a,b in SC if SHOTS[i][0].__qualname__.startswith('title')])
    elif sys.argv[1]=='t':
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=[]
        for i in range(a,b):_,s,e=SC[i];o.append(cv2.resize(frame(i,s+(e-s)*float(sys.argv[4])),(270,480) if VERT else (480,270),interpolation=cv2.INTER_AREA))
        while len(o)%5:o.append(o[0]*0)
        cv2.imwrite(sys.argv[5],np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)])[:,:,::-1])
    else:
        ids=[int(x) for x in sys.argv[2:]] or [i for i in range(len(SC)) if not os.path.exists(f's_{i:03d}.mp4')]
        with Pool(2) as p:p.map(rend,ids,1)
        open('l.txt','w').write(''.join(f"file 's_{i:03d}.mp4'\n" for i in range(len(SC))))
if __name__=='__main__':main()
