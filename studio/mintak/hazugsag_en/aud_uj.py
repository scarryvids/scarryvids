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
HO,TW,RO,MO,DR,KN,D1,C1,D2,C2,GO,LI,FE,M1,M2,EN_=Q
D_=lambda k:D[k][0]
def pizz(k,s,g):u=T_(1.1);f=st_(k);x=sum(np.exp(-u*(4.2+1.5*h))*np.sin(2*pi*f*h*u)/h**1.1 for h in range(1,7))*np.minimum(1,u*500);put(fx,wet(x,hall,.25),s,g)
def choir(ks,s,d,g):   # soft "ooh" chord
    u=T_(d);x=sum(np.sin(2*pi*st_(k)*(1+.003*v)*u+.35*np.sin(2*pi*(4.7+.3*v)*u+v)+v)+.35*np.sin(4*pi*st_(k)*u+v) for k in ks for v in(-1,0,1))/len(ks)/3;put(fx,wet(x*np.minimum(1,np.minimum(u/.5,(d-u)/.5)),hall,.6),s,g)

def mari(k,s,g):   # wooden bar, short and round
    u=T_(.7);f=st_(k);x=np.exp(-u*9)*np.sin(2*pi*f*u)+.35*np.exp(-u*22)*np.sin(2*pi*f*3.93*u)+.10*np.exp(-u*60)*np.sin(2*pi*f*9.2*u);put(fx,wet(x*np.minimum(1,u*700),rm,.3),s,g)
def zipm(s,g):   # the mouth goes: fast upward zip, then a soft pop
    u=T_(.24);x=bp(N(len(u)),1200,7000)*(np.sin(2*pi*(60*u+190*u*u))>.2)*(.3+u/.24);put(fx,wet(x,rm,.25),s-.02,.34*g)
    u=T_(.22);x=np.sin(2*pi*(620*u-1150*u*u))*np.exp(-u*17);put(fx,wet(x,hall,.35),s+.20,.55*g)
def stamp(s,g=1.):thud(s,.9*g,95);click(s,.5*g)
g=seg([(0,.12),(DR[1]-.05,.15),(KN[0]+.05,1.),(C1[1],1.),(C2[1],1.35),(GO[0]+.25,.3),(LI[1],1.),(FE[1],1.4),(M1[0]+.1,.55),(M2[1],1.1),(EN_[0]+.3,1.5),(DUR,1.7)])
for c in(0,1):bed[c]+=(sum(q*np.sin(2*np.pi*f*(1+.003*c)*t+1.4*np.sin(2*np.pi*w*t+c)) for f,q,w in((46.2,.12,.07),(69.3,.07,.06),(92.5,.05,.1),(138.6,.02,.05),(196,.011,.08)))).astype(np.float32)*g*.8
rg=seg([(0,.35),(TW[0]-.02,.4),(TW[0],1.),(RO[1]-.02,1.),(RO[1],.35),(DR[1]-.02,.3),(KN[0],.8),(D1[0],.45),(C1[0]-.02,.45),(C1[0],1.1),(C1[1],1.1),(D2[0],.45),(C2[0],1.),(LI[1],1.),(FE[0],.9),(M1[0],.4),(EN_[1],.35)])
for c in(0,1):bed[c]+=((.030*bp(N(n),900,7000)+.018*bp(N(n),200,700))*rg).astype(np.float32)
# breakfast tune: cheeky, marimba over plucked bass, one wrong note; at night the same tune slow and low
mel=[2,None,5,2,9,None,8,5,2,None,5,9,8,None,3,None];bass=[-22,-15,-22,-15,-23,-16,-22,-15]
def tune(s,e,rt,g,off=0,j=0,b=1):
    while s<e-.08:
        m=mel[j%16]
        if m is not None:mari(m-12+off,s,g*(1.15 if j%4==0 else .85))
        if b and j%2==0:pizz(bass[(j//2)%8]+off,s,g*1.0)
        s+=rt;j+=1
k=VO_=None
tune(.02,TW[0]+(TW[1]-TW[0])*.5,.165,.12);tune(RO[0]+.02,DR[1]-.25,.165,.10,0,0)
b=.14
i=0
while (.42+i-b)/1.55<HO[1]-.05:s=max(0,(.42+i-b)/1.55);put(fx,wet(np.exp(-T_(.12)*45)*np.sin(2*pi*1900*T_(.12))+.8*np.exp(-T_(.12)*70)*np.sin(2*pi*420*T_(.12)),rm,.25),s,.30);i+=1
w=TW[1]-TW[0];stamp(TW[0]+.05,.5);stamp(TW[0]+w*.24+.05,.8);zipm(TW[0]+w*.50,1.);clus(TW[0]+w*.5+.2,.05,1.2,330)
whoosh(DR[0],.24,.14);w=DR[1]-DR[0];stamp(DR[0]+w*.62+.05,.55)
boom(KN[0],.7);[thud(KN[0]+x,1.25,120) for x in(.0,.26,.52)];put(fx,wet(lp(N(int(2.2*R)),160)*np.exp(-T_(2.2)*1.5),hall,.5),KN[0]+.95,1.3)
choir((-22,-19,-15),KN[0]+.6,3.2,.05);tune(D1[0],C2[0],.30,.07,-12,0,0)
cello(-27,C1[0],C1[1]-C1[0]+.3,.05);boom(C1[0],.5);cello(-26,C2[0],C2[1]-C2[0],.06);rise(GO[0]+.05,1.0,.05);hb(C2[0]+.1,.5)
k=T['a7']+.04;zipm(k,1.5);boom(k+.2,1.4);clus(k+.22,.12,2.0,233)
stamp(LI[0]+.06,1.1);stamp(LI[0]+.32,1.3)
w=FE[1]-FE[0]
for i in range(7):   # wet bare steps, coming closer
    s=FE[0]+.03+i*w*.72/7;u=T_(.2);x=bp(N(len(u)),500,3800)*np.exp(-u*26)*.7+np.exp(-u*30)*np.sin(2*pi*78*u);put(fx,wet(x,rm,.3),s,.16+.075*i)
cello(-28,FE[0],w+.3,.07);boom(FE[1]-.3,.8);tune(M1[0]+.05,M1[1],.24,.05,-5,0,0)
[hb(M2[0]+.1+i*.72,.5+.12*i) for i in range(3)];choir((-16,-15,-9),M2[0]+.6,M2[1]-M2[0],.05);rise(T['a10']+.30,1.1,.06)
k=T['a10']+.30;zipm(k,1.5);boom(k+.2,1.1);e=E['a10'];clus(e+.05,.13,2.5,247);boom(e+.08,1.5,36,2.2);cello(-28,e,2.0,.09);cello(-22,e,2.0,.07)
s=e+.12;u=T_(1.7);br=bp(N(len(u)),260,1500)*(np.sin(pi*np.clip(u/.75,0,1))**1.5+.9*np.sin(pi*np.clip((u-.85)/.8,0,1))**1.5);put(fx,wet(br,rm,.35),s,.30);rise(DUR-.02,1.2,.08)
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,70);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g_=(rm,.05) if k[:2]!='hc' else (hall,.12)
    a=a+.12*bp(a,90,260);a=a/abs(a).max();put(vo,wet(a,I,g_),s,.82);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_b=(bed*.8+.9*fx)*(1-.62*env);print({k:round(10*np.log10(float((vo[0][int(s*R):int(E[k]*R)]**2).mean())/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed=_b+vo;bed*=np.minimum(1,np.minimum((t+.003)/.004,(DUR-t)/.10)).astype(np.float32);bed=np.tanh(bed*1.2);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
