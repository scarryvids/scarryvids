import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from film import VO as T,EN as E,DUR,SC,SHOTS
R=44100;n=int(DUR*R);t=np.arange(n)/R;r=np.random.default_rng(1);pi=np.pi
def flt(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=R,output='sos'),x)
bp=lambda x,a,b:flt(x,'band',[a,b]);lp=lambda x,f:flt(x,'low',f);hp=lambda x,f:flt(x,'high',f);N=lambda m:r.standard_normal(m);T_=lambda d:np.arange(int(d*R))/R
def ir(d,s,cut):
    q=np.random.default_rng(s);m=int(d*1.6*R);x=np.stack([lp(q.standard_normal(m),cut) for _ in(0,1)])*np.exp(-np.arange(m)/R*6.9/d);return x/np.sqrt((x**2).sum(1,keepdims=True))
def wet(x,I,g):return np.stack([np.pad(x,(0,I.shape[1]-1))+g*fftconvolve(x,I[c]) for c in(0,1)])
bed=np.zeros((2,n),np.float32);fx=np.zeros((2,n),np.float32);vo=np.zeros((2,n),np.float32)
def put(b,x,s,g=1.):
    if x.ndim==1:x=np.stack([x,x])
    i=int(s*R);x=x[:,:max(0,n-i)];b[:,i:i+x.shape[1]]+=g*x
hall,cab,rm=ir(1.6,3,3500),ir(.3,4,4500),ir(.5,5,4500)
G=lambda p:np.interp(t,*zip(*p))

def boom(s,g,f=40,d=2.):u=T_(d);put(fx,wet(np.exp(-u*2.4)*np.sin(2*pi*(f*u+2*(1-np.exp(-u*10))))+.35*np.exp(-u*14)*bp(N(len(u)),100,1500),hall,.35),s,g)
def clus(s,g,d,b=440):
    u=T_(d);x=sum(np.sin(2*pi*b*2**(k/12)*u+.8*np.sin(2*pi*(5+k%3)*u)) for k in(0,1,6,7,13,14,18))/7;put(fx,wet(x*np.exp(-u*3/d)*np.minimum(1,u*60),hall,.5),s,g)
def rise(e,d,g):
    u=T_(d);x=sum(np.sin(2*pi*b*(u+.03*u*u)) for b in(330,349,466,494,660,698))/6;put(fx,(x+.4*bp(N(len(u)),600,5000))*(u/d)**3,e-d,g)
def creak(d,seed):
    q=np.random.default_rng(seed);m=int(d*R);x=np.zeros(m);p=0
    while p<m:x[p]=q.uniform(.4,1);p+=int(R/(50+70*np.sin(pi*p/m)**2+q.uniform(0,14)))
    y=sum(g*bp(x,f*.95,f*1.05) for f,g in((430,1),(890,.9),(1370,.6),(2250,.35)));return y/abs(y).max()*np.hanning(m)**.5
def slide(s,d,g):u=T_(d);put(fx,wet(bp(N(len(u)),180,1300)*np.sin(pi*u/d)**.5*(1+.3*np.sin(2*pi*31*u)),cab,.3),s,g)
def thud(s,g,f=110,I=rm):u=T_(.4);put(fx,wet(np.exp(-u*28)*np.sin(2*pi*f*u)+.6*np.exp(-u*80)*bp(N(len(u)),350,2600),I,.4),s,g)
def click(s,g):u=T_(.06);put(fx,wet(np.exp(-u*110)*bp(N(len(u)),1500,7000)+.5*np.exp(-u*60)*np.sin(2*pi*900*u),rm,.5),s,g)
def hb(s,g):u=T_(.35);x=np.exp(-u*17)*np.sin(2*pi*(48*u+.35*(1-np.exp(-u*30))));put(fx,x,s,g);put(fx,x,s+.2,g*.65)
def whoosh(s,d,g):u=T_(d);put(fx,bp(N(len(u)),300,3000)*np.sin(pi*u/d)**2,s,g)
def paper(s,g):u=T_(.3);put(fx,wet(bp(N(len(u)),1800,8000)*np.sin(pi*u/.3)*(.4+.6*(np.sin(2*pi*37*u)>0)),cab,.2),s,g)

import gc
D_=lambda k:E[k]-T[k]
seg=lambda p:np.interp(t,*zip(*p)).astype(np.float32)
def at(name,k=0):return [SC[i][1:] for i,x in enumerate(SHOTS) if x[0].__qualname__.split('.')[0]==name or x[0].__name__==name][k]
def sh(i):return SC[i][1:]
def before(k):return next(x[1:] for x in SC if x[1]<=T[k]<x[2])
tl=[s for (i,s,e) in SC if SHOTS[i][0].__qualname__.startswith('title')]+[SC[-1][1]]
A0,B0,C0,Z0=tl
# ambience: outside wind level per shot kind
lv=[(0,0)]
KIND={'X_ext':.17,'X_window':.13,'X_cabin':.17,'X_block':.13,'S_mont':.15,'S_main':.12,'title':.10,'X_petdoor':.18,'X_lowfire':.12,'X_tracks':.10,'X_end':.10}
for i,s,e in SC:
    k=KIND.get(SHOTS[i][0].__qualname__.split('.')[0],.022);lv+=[(s+.06,k),(e-.06,k)]
g=seg(lv)*(.65+.35*np.sin(2*pi*.13*t))
for c in(0,1):bed[c]+=bp(N(n),160,700)*g
hum=(np.sin(2*pi*100*t)+.5*np.sin(2*pi*200*t)+.3*np.sin(2*pi*400*t)).astype(np.float32);lv=[(0,0)]
for i,s,e in SC:
    q=SHOTS[i][0].__qualname__.split('.')[0];k=.016 if q in('X_clerk','X_bell','X_drv','X_drvdoor','X_tilt','X_clerkphone','X_duo','X_corr','X_clock') and not B0<s<C0 else 0;lv+=[(s+.05,k),(e-.05,k)]
bed+=hum*seg(lv);del hum;gc.collect()
# drone: tension curve
P=[(0,.7),(A0,.4),(T['a4'],.6),(T['a6'],.8),(T['ad1'],1.),(T['a9'],.6),(T['ad2'],1.2),(E['a11'],1.4),(T['a12'],.8),(T['a13'],1.),(T['a14'],1.4),(T['a16'],.35),(T['a17'],.8),(T['a19'],1.4),(at('X_shush')[0],1.8),(at('X_shush')[1],1.2),(T['a20'],.6),(T['aw'],.5),(T['a21'],.3),(E['a22'],.9),(B0,.5),(T['b2'],.35),(T['b4'],.6),(T['b6'],1.),(T['b7'],.8),(T['b9'],1.2),(T['b10'],1.1),(T['bp2'],1.6),(T['b12'],1.4),(T['b13'],.4),(T['bp4'],1.1),(T['b14'],1.2),(T['b17'],1.3),(C0-.8,1.9),(C0,.5),(T['c4'],.5),(T['c6'],.8),(T['c8'],1.1),(T['c9'],.5),(T['c11'],1.2),(T['c12'],.7),(T['cw1'],.9),(T['c13'],1.4),(T['c15'],1.3),(T['c16'],.4),(T['c18'],.8),(T['c20'],1.),(T['cw2'],1.2),(T['o1'],.6),(T['o2'],1.1),(DUR,.5)]
g=seg(P)
for c in(0,1):bed[c]+=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.6*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.11),(65.4,.06,.07),(82.4,.05,.13),(130.8,.03,.05),(155.6,.025,.09))).astype(np.float32)*g*.75
del g;gc.collect()
st_=lambda k:440*2**(k/12)
def pno(f,g=1):u=T_(2.6);return g*np.exp(-u*1.7)*(np.sin(2*pi*f*u)+.45*np.exp(-u*1.5)*np.sin(4*pi*f*u)+.2*np.exp(-u*3)*np.sin(6*pi*f*u)+.08*np.exp(-u*5)*np.sin(8*pi*f*u))
def tune(s,rt,g,m,end,tr=0):
    i=0
    while s<end:
        k=m[i%len(m)]
        if k is not None:put(fx,wet(pno(st_(k+tr)),hall,.55),s,g)
        s+=rt;i+=1
mA=[-12,None,-9,None,-5,-4,None,None,-12,None,-9,-10,None,None,None,None];mB=[-14,-7,None,-2,None,-3,None,None,-14,-7,None,-6,None,None];mC=[-9,-5,-2,0,-2,-5,None,-10,-5,-3,-2,-3,-5,None,None,None]
tune(.4,.62,.10,mA,A0-1);tune(A0+.3,.95,.07,mA,T['a6']);tune(T['a7'],1.3,.05,mA,T['a13']);tune(T['a16'],.8,.07,mA,T['a17']);tune(T['a20'],1.0,.07,mA,B0-1)
tune(B0+.3,.8,.07,mB,T['b4']);tune(T['b6'],1.4,.05,mB,T['b10']);tune(T['b13'],1.0,.06,mB,T['bp4']);tune(T['b15'],1.5,.05,mB,T['b17']+2)
tune(C0+.3,.6,.07,mC,T['c5'],3);tune(T['c7'],1.0,.05,mC,T['c10'],3);tune(T['c12']-1.8,.72,.075,mC,T['c13'],3);tune(T['c14'],1.05,.05,mC,T['c15'],2);tune(T['c16'],.9,.06,mC,T['c19'],3);tune(T['cw2']-.7,.72,.085,mC,T['o1']-.2,3);tune(Z0,.6,.09,mA,DUR-1.5)
def hb(s,g):u=T_(.35);x=np.exp(-u*17)*np.sin(2*pi*(48*u+.35*(1-np.exp(-u*30))));put(fx,x,s,g);put(fx,x,s+.2,g*.65)
def beats(a,b,p0=1.05,p1=.7,g=.33):
    s=a
    while s<b:hb(s,g);s+=lerp_(p0,p1,(s-a)/(b-a))
lerp_=lambda a,b,x:a+(b-a)*x
for s in tl:boom(s+.1,.6);clus(s+.1,.07,2.2,220)
def bellr(s,g=.2):
    u=T_(1.3)
    for d,f in((0,2093),(.16,2637),(.42,2093)):put(fx,wet(np.exp(-u*4.5)*(np.sin(2*pi*f*u)+.4*np.sin(2*pi*f*2.41*u)),cab,.4),s+d,g)
def ticks(a,b,g=.16):
    s=a
    while s<b-.1:click(s,g);s+=.5
def carin(s,e,rev=0):
    u=T_(e-s);f=np.interp(u,[0,min(1.6,e-s),e-s],[80,72,36] if not rev else [38,60,95]);x=np.sin(2*pi*np.cumsum(f)/R);x=lp(np.sign(x)*.5+x,420);a=np.interp(u,[0,.6,2.6,e-s-.4,e-s],[0,.05,.13,.05,0] if not rev else [.06,.1,.13,.02,0]);put(fx,x*a,s);put(fx,bp(N(len(u)),300,1800)*a*.35,s)
s0,e0=at('X_bell');bellr(s0+.25);put(fx,bp(N(int(1.6*R)),200,900)*np.hanning(int(1.6*R)),s0+.2,.25)
for i,(s,e) in ((i,x) for i,x in enumerate([SC[j][1:] for j,x in enumerate(SHOTS) if x[0].__qualname__.startswith('X_clock')])):
    ticks(s,e,.22)
for k in('a6','a10'):s,e=before(k);carin(s,e)
s,e=before('a9');carin(s,e,1);bellr(before('a7')[0]+.05,.14);bellr(E['a12']-.7,.12)
beats(T['ad2']-.4,E['a12']);clus(E['ad2']+.2,.13,1.6,262);rise(before('a12')[0],2.0,.12)
beats(T['a13'],T['a16']-.6,1.,.75);clus(T['a14']+.2,.10,2.5,247);s=[SC[j][1:] for j,x in enumerate(SHOTS) if x[0].__qualname__.startswith('X_window')][1];boom(s[0],.7);clus(s[0],.18,1.8,311)
for s,e in [SC[j][1:] for j,x in enumerate(SHOTS) if x[0].__qualname__.startswith('X_cctv')]:put(fx,bp(N(int((e-s)*R)),900,7000)*.035,s);click(s,.5)
beats(T['a18'],at('X_shush')[1],1.,.6);s,e=at('X_shush');rise(s,1.6,.24);boom(s,.8);clus(s,.24,2.8,349)
u=T_(1.2);put(fx,wet(bp(N(len(u)),2500,8000)*np.sin(pi*u/1.2)**1.5,rm,.4),s+1.3,.13)
paper=lambda s,g:put(fx,wet(bp(N(int(.3*R)),1800,8000)*np.hanning(int(.3*R)),cab,.2),s,g)
paper(before('aw')[0],.25)
def fireb(a,b,g=.05):
    x=bp(N(int((b-a)*R)),200,1800)*g*.5;put(fx,x,a);s=a
    while s<b-.1:u=T_(.04);put(fx,np.exp(-u*140)*bp(N(len(u)),900,6000),s,r.uniform(.05,.22));s+=r.exponential(.16)
fireb(before('b2')[0],before('b3')[1]);fireb(before('b5')[0],before('b9')[1],.04)
for d in(0,.32,.64):thud(E['b5']+.35+d,.75,120)
put(fx,wet(creak(1.1,4),rm,.5),before('b6')[0]+.05,.16);boom(before('b6')[0]+.1,.4);clus(T['bp1']+.2,.12,2.2,233)
clus(T['b8']+D_('b8')*.6,.10,2.6,247);beats(T['b9'],E['b9']+1.5,1.1,.85);clus(E['b9']-.6,.15,2.2,277)
s,e=[SC[j][1:] for j,x in enumerate(SHOTS) if x[0].__qualname__.startswith('X_bedwide')][0];boom(s,.7);clus(s,.20,2.4,330);beats(s,T['b12'],.95,.62,.4);put(fx,wet(creak(.8,7),rm,.5),T['b10']+1.2,.10)
s,e=[SC[j][1:] for j,x in enumerate(SHOTS) if x[0].__qualname__.startswith('X_bedwide')][1];boom(s+(e-s)*.62,.5)
def buzz(s,k):
    for i in range(k):u=T_(.42);put(fx,lp(np.sign(np.sin(2*pi*156*u))*np.minimum(1,np.minimum(u,.42-u)*60),900),s+i*.72,.11)
s,e=before('b13');buzz(s+.05,int((e-s)/.72))
clus(E['bp4']+.1,.16,1.8,294);boom(E['bp4']+.1,.5);clus(T['b17']+.2,.10,2.4,262)
s,e=before('b18');put(fx,wet(creak(1.0,9),hall,.5),T['b18']+1.4,.42);beats(E['b18'],e-.6,.8,.5,.45);put(fx,wet(creak(2.2,11),hall,.6),E['b18']+.6,.34);rise(e-.65,2.6,.34);clus(e-.7,.3,.5,440);boom(e-.72,.9,44,.7)
# story 3
def steps(a,b,p,g,f=140):
    s=a
    while s<b:thud(s,g*r.uniform(.8,1.2),f);s+=p
s,e=before('c1');steps(s+.1,e,.46,.10,170)
def ding(s,g=.16):
    for d,f in((0,880),(.14,1318)):u=T_(.9);put(fx,wet(np.exp(-u*5)*np.sin(2*pi*f*u),cab,.3),s+d,g)
for k in('c2','c7','c19'):ding(before(k)[0]+.1)
def dbell(s):
    u=T_(1.4)
    for d,f in((0,659),(.5,523)):put(fx,wet(np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.3*np.sin(4*pi*f*u)),hall,.35),s+d,.14)
s,e=before('c4');dbell(s+2.6);dbell(s+3.7);steps(s+4.5,e,.5,.10,150);dbell(before('c5')[0]+.1)
s,e=before('c6')
for i in range(10):q=s+.4+i*.42+r.uniform(-.1,.1);u=T_(.35);put(fx,wet(np.exp(-u*18)*sum(np.sin(2*pi*f*u) for f in(2350,3810,5230))/3,hall,1.2),q,.055)
clus(T['c8']+.2,.13,2.0,247);boom(T['c11']+1.,.7);clus(T['c11']+1.,.2,2.2,311);s=T['c12']-2.2;put(fx,wet(creak(1.8,5),hall,.6),s+.1,.26)
clus(T['cw1']-.2,.07,2.4,220);boom(T['c13']+.6,.6);clus(T['c13']+.6,.18,2.2,330);beats(T['c13'],T['c16']-.8,.8,.45,.36);s,e=before('c15');steps(s,e,.21,.26,120)
s,e=SC[[i for i,x in enumerate(SC) if x[1]<=T['c15']<x[2]][0]-1][1:];rise(e,1.5,.2)
clus(T['c18']+1.2,.10,2.4,262);boom(T['cw2']-.6,.4);s=T['cw2']+1.5
for i in range(4):u=T_(.35);put(fx,wet(np.exp(-u*18)*sum(np.sin(2*pi*f*u) for f in(2350,3810,5230))/3,rm,.8),s+i*.4,.03)
s,e=before('o2');beats(s,e,.8,.6,.4);clus(s+1.3,.16,2.2,294);rise(e,1.6,.2)
for i,s in enumerate((0.,0.,0.)):pass
# voices, streamed in place
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.74
    if k[:2]=='bp':I,g,v=(hall,.22,.68)
    if k in('bp3','bp4'):a=bp(a,420,3000);a/=abs(a).max();I,g,v=cab,.10,.6
    if k in('cw1','cm1','cw2'):I,g,v=hall,.20,.68
    if k=='aw':I,g,v=hall,.25,.6
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32);gc.collect()
bed*=.8;bed+=.9*fx;del fx;bed*=(1-.45*env);bed+=vo;del vo;gc.collect();bed*=np.minimum(1,np.minimum(t/.5,(DUR-t)/1.2)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
