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
P=[(0,.9),(T['a3'],.6),(T['a5'],.35),(T['a6'],1.3),(T['a7'],1.3),(T['a8'],.7),(T['b1'],1.4),(T['b2'],1.0),(T['gb'],.7),(T['b3'],1.2),(T['b4'],.7),(T['b6'],1.2),(DUR,1.1)]
g=seg(P)
for c in(0,1):bed[c]+=bp(N(n),160,480)*.02;bed[c]+=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.5*np.sin(2*pi*q*t+c)) for f,a,q in((43.7,.10,.11),(65.4,.07,.07),(87.3,.04,.13),(103.8,.03,.05),(155.6,.02,.09))).astype(np.float32)*g*.75
# lullaby in three: forwards in the real world, backwards in the mirror
mel=[0,3,7,8,7,3,2,5,8,7,5,2,0,3,7,12,11,8,7,5,3,2,-1,0];bs=[-24,-26,-28,-29,-24,-28,-29,-24]
def tune(s,e,rt,g,fn,off=-4,j=0):
    while s<e:
        fn(mel[j%24]+off,s,g)
        if j%3==0:cello(bs[(j//3)%8]+off+12,s,rt*2.8,.028)
        s+=rt;j+=1
tune(.25,T['a5']-.5,.44,.085,rbell);tune(T['a5']-.1,T['a6']-.05,.33,.10,bell,8)
tune(T['a8'],T['b1']-.2,.36,.075,bell);tune(T['b2']+.6,T['b3']+.2,.52,.07,bell,8,6)
tune(T['b4'],T['b5']-.1,.40,.085,rbell);tune(T['b5'],T['b6']-.1,.50,.07,bell,-4,12);tune(E['b6']+.5,DUR-.6,.42,.085,rbell)
# shop clock
s=.3
while s<DUR-.6:
    if not(T['a6']<s<T['a8']-.3 or T['b1']<s<T['b2'] or T['b3']<s<T['b4']):click(s,.10 if int(s*2)%2 else .15)
    s+=.5
s,e=W('a1');slide(s+.5,e-s-.4,.16);whoosh(s+.6,.9,.10)
s,e=W('a2')
for i in range(3):clus(s+.5+i*.45,.05,1.,392*2**(i/12))
boom(s,.35);paper(T['a3']+.1,.07);boom(T['a4'],.3)
s,e=W('a6');clus(s+.45,.17,2.,311);boom(s+.45,.7);[hb(s+.9+i*.62,.5) for i in range(3)]
s,e=W('ga');rise(T['a7']-.1,1.6,.20)
boom(T['a7']-.05,.95);clus(T['a7'],.18,2.4,262);whoosh(W('a7')[0]+.5,1.2,.10)
s=T['a8'];[thud(s+.35+i*.62,.10,420) for i in range(2)];[paper(T['a8']+1.05+i*.35,.06) for i in range(3)]
clus(T['a9']+.1,.06,1.6,330)
s,e=W('b1');[hb(s+i*.42,.55) for i in range(5)];slide(s+.4,1.1,.30);whoosh(s+.45,1.1,.22);boom(s+1.5,.6)
s,e=W('b2');slide(s+.5,1.,.13);put(fx,wet(creak(.7,5),hall,.6),s+.55,.10)
s,e=W('b3');whoosh(s,.8,.10);u=T_(2.4);put(fx,wet(np.exp(-u*1.6)*sum(np.sin(2*pi*f*u*(1+.004*np.sin(2*pi*3*u))) for f in(523,784,1046,1571,2093))/4,hall,.7),s+.7,.20);boom(s+.7,.6);rise(e,.9,.14)
boom(T['b4']+D['b4'][0]*.56,.6);cello(-21,T['b5']-.1,2.6,.06);cello(-9,T['b5']-.1,2.6,.04)
import film as _f
s,e=W('b6');boom(E['b6']+.15,.8);clus(E['b6']+.2,.14,2.2,294);slide(e-.6,.55,.22)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.76
    if k=='gb':I,g,v=hall,.10,.72
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
bed*=.8;bed+=.9*fx;bed*=(1-.48*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
