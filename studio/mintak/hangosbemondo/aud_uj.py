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

W=lambda k:before(k)
# wind and fog outside, room tone inside
lv=[(0,.10)]
for i,s,e in SC:
    q=SHOTS[i][0].__qualname__;k=.13 if q in('S_hook','S_wins','S_horn','S_go','S_hall','S_eyes','S_free') else .06 if q=='S_mwin' else .02;lv+=[(s+.05,k),(e-.05,k)]
g=seg(lv)*(.7+.3*np.sin(2*pi*.17*t))
for c in(0,1):bed[c]+=bp(N(n),180,620)*g
# drone
P=[(0,.9),(T['gs'],1.1),(T['a3'],.6),(T['a5'],.9),(T['a6'],1.3),(T['a7'],1.),(T['ga'],1.2),(E['gb'],1.7),(T['a8'],.7),(E['a8'],.25),(T['a9'],.5),(E['a9'],.35),(T['b1'],.8),(T['b2'],1.),(T['b3'],1.4),(DUR,1.2)]
g=seg(P)
for c in(0,1):bed[c]+=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.5*np.sin(2*pi*q*t+c)) for f,a,q in((49,.10,.11),(73.4,.06,.07),(98,.04,.13),(116.5,.035,.05),(174.6,.02,.09))).astype(np.float32)*g*.75
st_=lambda k:440*2**(k/12)
def reed(k,s,d,g):  # soft harmonium note
    u=T_(d);f=st_(k);x=sum(a*np.sin(2*pi*f*h*u+.15*np.sin(2*pi*5*u)) for h,a in((1,1),(2,.5),(3,.28),(4,.12)));put(fx,wet(x*np.minimum(1,np.minimum(u/.12,(d-u)/.25)),hall,.5),s,g)
def tune(s,end,rt,g,m):
    i=0
    while s<end:
        k=m[i%len(m)]
        if k is not None:reed(k,s,rt*1.7,g)
        s+=rt;i+=1
mA=[-14,-11,-7,-14,-10,-7,-16,-11,-7,-15,-11,-8];mW=[-2,-7,-4,-2,3,-2,1,-4,-7,-4,-2,-7]
tune(.2,T['gs']-.4,.42,.030,mA);tune(T['a3'],T['a7'],.42,.026,mA);tune(T['a7'],E['gb'],.84,.028,mA)
tune(E['a8']-.9,W('b1')[0],.42,.036,mW);tune(T['b1'],E['b3'],.63,.030,mA)
# loudspeaker chime, crackle
def chime(s,g=.10):
    for d,f in((0,523),(.26,659),(.52,415)):u=T_(1.1);put(fx,wet(np.exp(-u*3.6)*bp(np.sign(np.sin(2*pi*f*u))*.3+np.sin(2*pi*f*u),380,2600),hall,.5),s+d,g)
def crack(s,d,g):
    u=T_(d);x=bp(N(len(u)),700,4500)*.35;j=r.integers(0,len(u),int(d*40));x[j]+=r.uniform(-9,9,len(j));put(fx,bp(x,500,5000)*np.minimum(1,np.minimum(u,d-u)*30),s,g)
chime(.0,.10);crack(0,E['a1'],.035);s,e=W('gs');crack(s,e-s,.06);click(s,.6);chime(s-.55,.07)
def match(s,g):u=T_(.5);put(fx,wet(hp(N(len(u)),2500)*np.exp(-u*7)*np.minimum(1,u*50),rm,.3),s,g)
s,e=W('a2')
for i in range(5):match(s+.15+i*.5,.07)
clus(T['a3']+.05,.10,1.6,262);boom(T['a3'],.4)
def hb(s,g):u=T_(.35);x=np.exp(-u*17)*np.sin(2*pi*(48*u+.35*(1-np.exp(-u*30))));put(fx,x,s,g);put(fx,x,s+.2,g*.65)
s,e=W('a4');[put(fx,np.sin(2*pi*990*T_(.12))*np.hanning(len(T_(.12))),s+.2+i*.9,.035) for i in range(3)]
s=W('a5')[0]
while s<W('a6')[0]:thud(s,.22,130);s+=.46
clus(T['a6']+.2,.14,2.2,247);boom(E['a6']-.45,.55)
put(fx,wet(creak(.9,5),hall,.6),W('a7')[0]-.1,.18)
s=T['a7']
while s<E['ga']:hb(s,.30);s+=.95
s,e=W('gb');boom(e,.95);clus(e,.24,2.0,330);rise(e,1.2,.2)
s=e
while s<T['a8']+.2:hb(s,.5);s+=.5
paper(T['a8']+.05,.28);paper(T['a8']+.4,.15)
i=[i for i,x in enumerate(SHOTS) if x[0].__qualname__=='S_free'][0];s,e=sh(i);thud(s+.55,.35,95);put(fx,wet(creak(.6,8),rm,.5),s+.35,.09)
u=T_(.35);put(fx,bp(N(len(u)),500,2500)*np.sin(pi*u/.35)**2,e-.85,.10)
boom(W('b1')[0],.45);click(T['b2'],.4)
s,e=W('b2')
while s<E['b3']+.2:click(s,.26);s+=.5
boom(T['b3']-.1,.4);k=E['b3']+.35;click(k,1.1);crack(k,DUR-k,.055);boom(k,.9);clus(k+.05,.20,2.2,294);chime(DUR-.95,.09)
put(fx,wet(np.exp(-T_(3)*1.3)*sum(a*np.sin(2*pi*f*T_(3)) for f,a in((220,1),(440,.6),(523,.45),(660,.35),(925,.2))),hall,.5),k+.55,.10)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.76
    if k=='gs':a=np.tanh(bp(a,420,3200)*2.2);a/=abs(a).max();I,g,v=hall,.24,.6
    if k in('ga','gb'):I,g,v=hall,.16,.74
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
bed*=.8;bed+=.9*fx;bed*=(1-.48*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
