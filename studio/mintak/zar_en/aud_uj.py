import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
import uj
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

from film import D
W=lambda k:before(k)
st_=lambda k:440*2**(k/12)
def bell(k,s,g,d=1.8):u=T_(d);f=st_(k);x=np.exp(-u*3.2)*np.sin(2*pi*f*u)+.45*np.exp(-u*6)*np.sin(2*pi*f*3.01*u)+.2*np.exp(-u*14)*np.sin(2*pi*f*6.2*u);put(fx,wet(x*np.minimum(1,u*400),hall,.35),s,g)
def rbell(k,s,g,d=1.):u=T_(d);f=st_(k);x=(np.exp(-u*3.4)*(np.sin(2*pi*f*u)+.4*np.sin(2*pi*f*1.012*u)+.3*np.sin(2*pi*f*3.01*u)))[::-1]*np.minimum(1,(d-u)*60);put(fx,wet(x,hall,.6),max(0,s-d+.05),g)
def cello(k,s,d,g):u=T_(d);f=st_(k);x=sum(a*np.sin(2*pi*f*h*u+.25*np.sin(2*pi*4.6*u)) for h,a in((1,1),(2,.6),(3,.4),(4,.25),(5,.15)));put(fx,wet(x*np.minimum(1,np.minimum(u/.35,(d-u)/.4)),hall,.45),s,g)


A=T;tel=lambda x:bp(x,330,3300)
S_=lambda n,k=0:[(SC[q][1],SC[q][2]) for q,x in enumerate(SHOTS) if x[0].__qualname__.split('.')[0]==n][k]
def beep(f,d,s,g):u=T_(d);put(fx,np.sin(2*pi*f*u)*np.minimum(1,np.minimum(u*300,(d-u)*300)),s,g)
def step(s,g,snow=1):   # a footstep: dull heel, then crunch
    u=T_(.22);x=np.exp(-u*30)*np.sin(2*pi*(62*u+1.0*(1-np.exp(-u*40))))
    if snow:x=x+.35*bp(N(len(u)),900,5200)*np.exp(-((u-.06)/.045)**2)*(.5+.5*(r.random(len(u))>.5))
    put(fx,wet(x,cab,.15),s,g)
def vibe(k,s,g,d=2.2):   # soft electric piano with a slow tremble
    u=T_(d);f=st_(k);x=np.exp(-u*1.9)*(np.sin(2*pi*f*u+.9*np.exp(-u*5)*np.sin(2*pi*f*u))+.22*np.exp(-u*9)*np.sin(2*pi*f*4*u))*(1+.22*np.sin(2*pi*4.4*u))*np.minimum(1,u*220);put(fx,wet(x,hall,.4),s,g)
def boomer(s,g=1.):boom(s,g);clus(s+.02,.15*g,2.2,247)

_bo=boom;boom=lambda s,g,*a:_bo(s,g*.5,*a)
_cl=clus;clus=lambda s,g,*a:_cl(s,g*.7,*a)
Q=[(SC[i][1],SC[i][2]) for i in range(len(SC))]
HK,BA,RI,R1,R2,GO,LA,KN_,HA,ME,CH,GA,H2,R3,AL,LO,W1,W2,W3,OP,CL,EN_,BK=Q
P=[(0,.6),(RI[0],.7),(R1[0],.3),(R2[0],.6),(GO[0],1.),(LA[0],.25),(KN_[0]-.05,.15),(KN_[0]+.1,1.2),(HA[0],1.2),(ME[1],.6),(CH[0],.25),(GA[0],.6),(H2[0],.3),(R3[1],.4),(AL[0],1.1),(LO[1],.6),(W1[0],.2),(W2[1],.25),(W3[0],.9),(OP[0],.55),(CL[0],.55),(CL[1]-.7,.6),(CL[1],1.2),(EN_[0],.5),(EN_[1]-.02,.6),(EN_[1]+.02,0),(DUR,0)]
g=seg(P)
for c in(0,1):bed[c]+=(sum(a*np.sin(2*pi*f*(1+.003*c)*t+1.4*np.sin(2*pi*q*t+c)) for f,a,q in((43.7,.11,.07),(65.4,.07,.06),(87.3,.05,.1),(130.8,.02,.05),(185,.011,.08),(196,.010,.11)))).astype(np.float32)*g*.8
def harp(k,s,g,d=1.5):   # small harpsichord: bright, dry pluck
    u=T_(d);f=st_(k);x=sum(np.exp(-u*(3+1.1*h))*np.sin(2*pi*f*h*u*(1+.0004*h*h))/h**.8 for h in range(1,9))*np.minimum(1,u*900);put(fx,wet(x/2.2,hall,.30),s,g)
# a tune of eight steps that walks round and comes home, like the houses round the lake
F_m=[-28,-16,-9,-4,-1,-4,-9,-16];C_m=[-33,-21,-9,-5,-2,-5,-9,-21];D_m=[-32,-20,-13,-8,-4,-8,-13,-20]
def tune(s,e,rt,g,off=0,cut=1):
    j=0
    while s<e-.1:
        ch=(F_m,D_m,F_m,C_m)[(j//8)%4];harp(ch[j%8]+off,s,g*(1.25 if j%8==0 else .85));s+=rt;j+=1
tune(.04,RI[0]-.1,.21,.055);tune(R1[0]+.05,GO[0]-.1,.25,.040);tune(LA[0]+.05,LA[0]+(LA[1]-LA[0])*.5,.21,.045,12)
tune(CH[0]+.05,GA[0],.19,.060);tune(H2[0]+.05,AL[0]-.2,.25,.040);tune(LO[0]+.05,T['a10']+D['a10'][0]*.55,.21,.055,-1);tune(W1[0]+.2,W3[0]-.2,.34,.032,5)
# night by the water: crickets and slow waves
q=np.random.default_rng(7);out=seg([(0,0),(RI[0]-.05,0),(RI[0]+.1,1),(RI[1],1),(RI[1]+.1,0),(AL[0],0),(AL[0]+.2,1),(CL[1],1),(CL[1]+.3,.5),(EN_[1],.5),(EN_[1]+.05,0),(DUR,0)])
cr=np.sin(2*pi*4300*t)*np.clip(np.sin(2*pi*31*t),0,1)*np.clip(np.sin(2*pi*1.25*t)*3-1.2,0,1);bed+=((.0055*cr+.018*bp(N(n),200,1100)*(.5+.5*np.sin(2*pi*.22*t)))*out).astype(np.float32)
rain=seg([(0,0),(KN_[0]-.02,0),(KN_[0]+.05,1),(ME[1]-.05,1),(ME[1]+.1,0),(EN_[0]-.02,0),(EN_[0]+.1,1),(EN_[1]-.05,1),(EN_[1],0),(DUR,0)]);bed+=(.022*bp(N(n),700,6000)*rain).astype(np.float32)
def lock(s,g=1.):   # key turns: small scrape, then the bolt
    put(fx,wet(creak(.16,int(s*10)+3),rm,.3),s-.17,.10*g);click(s,1.4*g);thud(s+.012,1.1*g,165,rm);u=T_(.4);put(fx,wet(np.exp(-u*12)*np.sin(2*pi*1650*u)+.5*np.exp(-u*16)*np.sin(2*pi*2630*u),hall,.4),s,.035*g)
def knock(s,g):u=T_(.3);x=np.exp(-u*34)*np.sin(2*pi*(150*u+.8*(1-np.exp(-u*60))))+.5*np.exp(-u*60)*np.sin(2*pi*410*u)+.5*np.exp(-u*120)*bp(N(len(u)),500,3000);put(fx,wet(x,hall,.5),s,g)
lock(T['a1']+1.45,1.2);boom(T['a1']+1.47,.5)
[thud(BA[0]+.08+i*.285,.55,120,rm) for i in range(4)];[step(BA[0]+.1+i*.42,.35,0) for i in range(3)]
w=D['a2'][0]*.93
for i in range(40):s=T['a2']+.05+w*(i+.5)/40;click(s,.22+.10*(i%5==0));thud(s,.10,180+i*3,rm)
boom(T['a2']+w,.8);clus(T['a2']+w,.05,2.,220)
cello(-28,R2[0],R2[1]-R2[0]+.4,.05);boom(GO[0],.9);clus(GO[0]+.03,.10,2.2,233);put(fx,wet(creak(1.1,5),hall,.4),GO[0]+.4,.09)
rise(LA[1]+.05,.8,.05)
for i in range(3):u=T_(2.2);put(fx,wet(np.exp(-u*1.8)*(np.sin(2*pi*196*u)+.5*np.sin(2*pi*470*u)*np.exp(-u*2)+.3*np.sin(2*pi*588*u)),hall,.6),LA[0]+(LA[1]-LA[0])*.55+i*.55,.07)
for k in('kn1','he3'):[knock(T[k]-1.45+i*.36,1.5) for i in range(3)];boom(T[k]-1.45,.35)
clus(E['kn1']-.1,.05,1.8,247);[hb(HA[0]+i*.62,.5) for i in range(3)]
k=T['a5']+D['a5'][0]*.55;[(click(k+i*.165,.7),thud(k+i*.165,.6,140,rm)) for i in range(5)];boom(ME[0]+.9,.8);hb(ME[0]+1.2,.45)
w=D['a7'][0];s0=T['a7'];lock(CH[0]+.62,.9);lock(s0+w*.38+.62,.9);[click(s0+w*.70+i*(CH[1]-.15-s0-w*.70)/19,.30) for i in range(19)]
boom(GA[0]+.45,.6);[beep(620,.06,GA[0]+.3+i*.5,.03) for i in range(3)]
[step(AL[0]+.25+i*.62,.5,0) for i in range(5)];cello(-28,AL[0],AL[1]-AL[0],.06);cello(-22,AL[0]+1.4,AL[1]-AL[0]-1.4,.05);rise(AL[1],1.4,.06)
k=T['a10']+D['a10'][0]*.62+.26;lock(k,1.2)
boom(W2[0]+.25,.35);boom(W3[0],.9);clus(W3[0]+.03,.08,2.,247);rise(OP[0]+.05,1.2,.08);boom(OP[0]+.02,.8,36);put(fx,wet(creak(1.3,9),hall,.4),OP[0]+.5,.08);[hb(OP[0]+.3+i*.66,.3) for i in range(3)]
a=T['a13'];put(fx,wet(creak(.33,21),hall,.4),a+.06,.14);thud(a+.40,1.0,85,hall);thud(a+.43,.8,150,hall);k=a+D['a13'][0]*.50+.19;lock(k,1.5);boom(k+.02,.7,36,2.0);clus(k+.05,.05,2.4,233);whoosh(k+.3,.5,.08)
s=E['he3']+.12;boom(s,1.2,36,2.2);cello(-28,s,1.6,.07);cello(-22,s,1.6,.055);harp(-4,s+.05,.07);harp(-1,s+.30,.06);harp(-16,s+.60,.07)
put(fx,wet(creak(.5,31),rm,.4),s+.9,.10)
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g,v=rm,.05,.78
    if k=='he1':a=.5*a+bp(a,250,3200);I,g=cab,.25
    elif k in('kn1','he3'):a=.35*a+bp(a,200,2600);I,g,v=hall,.20,.9
    elif k in('ro4','ro5'):a=.7*a+.4*bp(a,250,3500);I,g=cab,.15
    elif k[:2]!='ro':a=a+.12*bp(a,90,260)
    a=a/abs(a).max();put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_b=(bed*.8+.9*fx)*(1-.62*env);print({k:round(10*np.log10(float((vo[0][int(s*R):int(E[k]*R)]**2).mean())/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
fx*=np.where(t<BK[0],1,np.maximum(0,1-(t-BK[0])/.3));bed=_b+vo;bed*=np.minimum(1,np.minimum(t/.01,(DUR-t)/.05)).astype(np.float32);bed=np.tanh(bed*1.2);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
