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

S_=lambda n,k=0:[(SC[q][1],SC[q][2]) for q,x in enumerate(SHOTS) if x[0].__qualname__==n][k]

# a world without sound: everything comes as if through water
P=[(0,1.1),(T['a2']-.1,.35),(T['ha'],.6),(T['a4'],1.),(T['ec'],1.2),(T['a5'],.8),(T['a5']+2.,1.5),(T['ed'],1.1),(T['a6'],1.),(T['a7']-.05,.3),(T['a8'],1.4),(T['a9']-.1,1.7),(T['a9']+.7,.15),(T['b1'],.3),(T['ee'],.5),(T['b2'],.9),(T['b3'],1.5),(T['b4']+1.1,1.),(T['b4']+1.4,.25),(T['b5'],.5),(T['b6'],1.2),(DUR,1.3)]
g=seg(P)
for c in(0,1):bed[c]+=lp(N(n),260)*.030*(.5+.5*np.minimum(1,g))+bp(N(n),60,150)*.02*g;bed[c]+=sum(a*np.sin(2*pi*f*(1+.0025*c)*t+1.6*np.sin(2*pi*q*t+c)) for f,a,q in((41.2,.12,.08),(61.7,.08,.06),(82.4,.05,.12),(87.3,.035,.05),(123.5,.022,.10),(130.8,.014,.16))).astype(np.float32)*g*.75
def pno(k,s,g,d=2.6):   # felt piano under water
    u=T_(d);f=st_(k);x=sum(a*np.exp(-u*(1.6+h*.9))*np.sin(2*pi*f*h*u*(1+.0004*h*h)) for h,a in((1,1),(2,.45),(3,.18),(4,.08)))*(1+.10*np.sin(2*pi*.9*u));put(fx,wet(lp(x*np.minimum(1,u*120),900),hall,.7),s,g)
def play(s,e,rt,ks,g,j=0):
    while s<e:
        k=ks[j%len(ks)]
        if k is not None:pno(k,s,g)
        s+=rt;j+=1
Am=[-17,-10,-5,-2,None,-5, -18,-10,-6,-2,None,-6]
play(.15,T['a2']-.1,.42,Am,.10);
warm=[-21,-9,-5,0,4,0, -16,-9,-4,0,3,0];play(T['a2'],E['a2']+.1,.30,warm,.12)
play(T['ha'],T['a5'],.46,Am,.10,3);play(T['ed'],T['a7']-.2,.40,Am,.11);play(T['a7'],E['a7'],.28,warm,.12)
play(T['b1']-.1,E['ee']+.2,.44,[-21,-12,-9,-5,0,-5,-22,-12,-10,-5,-2,-5],.13)
play(T['b2'],T['b3']-.2,.46,Am,.10);play(T['b6']+.2,DUR-.6,.42,Am,.12)
def dull(s,g,f=80,cut=420):u=T_(.5);put(fx,wet(lp(np.exp(-u*18)*np.sin(2*pi*f*u)+.8*np.exp(-u*45)*N(len(u)),cut),rm,.5),s,g)
def sh_(s,d,g):u=T_(d);put(fx,wet(lp(N(len(u)),700)*np.sin(pi*u/d)**2,rm,.4),s,g)   # hands moving in the air
s,e=S_('S_hook');boom(.02,.6);[dull(s+.12+i*.74,.9,70) for i in range(2)]
for nm in('S_ask','S_behind','S_what','S_stop','S_glass','S_emma','S_emma2'):
    s,e=S_(nm);x=s+.1
    while x<e-.35:sh_(x,.34,.11);x+=.40
k=T['eb']+D['eb'][0]*.6;[dull(k+.1+i*.74,.8,70) for i in range(2)]
hb(T['a4']+.1,.55);hb(T['a4']+1.0,.6);hb(T['hb']+.1,.5)
s,e=S_('S_stop');boom(e-.75,.8);clus(e-.75,.08,1.6,196)
s,e=S_('S_glass');q=T['a5']+D['a5'][0]*.30;boom(q,.6);clus(q,.10,2.0,220);[hb(q+.6+i*.62,.55) for i in range(int((e-q-.8)/.62))]
s,e=S_('S_come');[sh_(T['ed']+.1+i*.9,.6,.18) for i in range(3)]
s,e=S_('S_go');[dull(s+.15+i*.42,.8,62) for i in range(3)]
s,e=S_('S_dark');boom(s-.05,.45);hb(E['a8']-.05,.7)
s,e=S_('S_turn');rise(s+.62,min(1.2,s),.10);whoosh(s+.05,.6,.35);boom(s+.62,.7)
s,e=S_('S_open');put(fx,wet(lp(creak(.5,5),900),hall,.6),s,.30);dull(s+.10,.7,60);boom(E['b3']+.02,.9);clus(E['b3']-.1,.12,1.8,208);[dull(s+.40+i*.22,.3,95) for i in range(3)]
q=T['b4']+D['b4'][0]*.62;click(q,.8);dull(q,.9,50);boom(q+.05,.6)
s,e=S_('S_write');x=T['b5']+.5
while x<E['b6']:sh_(x,.22,.10);x+=.27
[hb(s+.3+i*.8,.5) for i in range(int((e-s-2.6)/.8))];boom(DUR-2.4,1.);clus(DUR-2.3,.13,2.2,185);rise(DUR-.05,1.2,.08)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.76
    if k in('ea','eb','ec','ed'):a=lp(a,3800);a/=abs(a).max();I,g,v=hall,.30,.74
    if k in('b5','b6'):I,g=rm,.14
    if 0:a=bp(a,330,3300);a=np.tanh(a/abs(a).max()*2.2)*.8;v=.62   # heard through the phone
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.62*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx;bed*=(1-.62*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
