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
P=[(0,1.),(T['a2']-.1,.25),(T['a3'],.3),(T['a4'],.6),(T['a5'],.95),(T['a7'],1.4),(T['gk'],.5),(T['a8'],1.1),(T['gm'],1.5),(T['b1'],.9),(T['b2'],1.2),(T['b3'],.4),(T['b4'],1.3),(E['b4'],.05),(T['b5'],.15),(T['b6'],.3),(T['b7'],1.0),(DUR,1.2)]
g=seg(P)
for c in(0,1):bed[c]+=bp(N(n),120,420)*.018*g;bed[c]+=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.4*np.sin(2*pi*q*t+c)) for f,a,q in((36.7,.11,.09),(55.,.08,.07),(73.4,.05,.13),(77.8,.035,.05),(116.5,.02,.11),(164.8,.012,.17))).astype(np.float32)*g*.75
def drop(s,g,f=900):   # one water drop: a short rising chirp
    u=T_(.16);put(fx,wet(np.exp(-u*26)*np.sin(2*pi*(f*u+f*2.2*u*u*3)),hall,.8),s,g)
def water(s,d,g,lo=300,hi=2400,seed=1):   # gurgling pipe
    q=np.random.default_rng(seed);m=int(d*R);u=np.arange(m)/R;x=bp(q.standard_normal(m),lo,hi)*(.6+.4*np.sin(2*pi*3.1*u+2*np.sin(2*pi*.7*u)))
    y=np.zeros(m)
    for _ in range(int(d*14)):
        a=int(q.uniform(0,max(1,m-6000)));v=np.arange(5000)/R;f=q.uniform(260,700);y[a:a+5000]+=(np.exp(-v*45)*np.sin(2*pi*(f*v+f*3*v*v)))[:len(y[a:a+5000])]
    put(fx,wet((.25*x+.5*y)*np.minimum(1,np.minimum(u/.12,(d-u)/.12)),rm,.35),s,g)
def pluck(k,s,g,d=1.6):   # low, damp kalimba
    u=T_(d);f=st_(k);put(fx,wet((np.exp(-u*4.2)*np.sin(2*pi*f*u)+.35*np.exp(-u*11)*np.sin(2*pi*f*2.76*u)+.15*np.exp(-u*24)*np.sin(2*pi*f*5.4*u))*np.minimum(1,u*500),hall,.45),s,g)
def cricket(s,e,g):
    m=int((e-s)*R);u=np.arange(m)/R;put(fx,np.sin(2*pi*4300*u)*(np.sin(2*pi*24*u)>.1)*(np.sin(2*pi*1.3*u)>-.2)*np.minimum(1,np.minimum(u/.2,(e-s-u)/.2)),s,g)
def tick(s,e,r0,r1,g):   # the wheel of the meter
    x=s
    while x<e:click(x,g);x+=1/(r0+(r1-r0)*(x-s)/(e-s))
# a crooked tune in five that walks downwards, like the counter
mel=[12,11,7,8,3, 11,8,7,2,3, 8,7,3,2,-1, 7,3,2,-1,0]
def tune(s,e,rt,g,off=-9,j=0):
    while s<e:
        pluck(mel[j%20]+off,s,g)
        if j%5==0:pluck(mel[j%20]+off-24,s,g*1.1,2.2)
        s+=rt;j+=1
tune(.15,T['a5']-.2,.30,.085);tune(T['a5']-.1,T['a7']-.1,.30,.075,-14,5);tune(T['a8'],T['gl']-.4,.24,.08,-9,10);tune(T['b1'],T['b4'],.27,.08,-14,0);tune(T['b7']+.1,DUR-.5,.30,.09)
s,e=S_('S_hook');water(s,e-s,.22,seed=2);tick(s+.05,e,11,14,.16);boom(.02,.5)
s,e=S_('S_nei');cricket(s,S_('S_drink')[1],.018);[clus(T['a2']+3.1+q,.03,.5,1320) for q in(0,)]
s,e=S_('S_drink')
for i in range(4):drop(s+.15+i*.33,.22,300+40*i);thud(s+.18+i*.33,.12,150,cab)
s=T['a4'];d=D['a4'][0]
for i in range(3):thud(s+d*.52+.08+i*.3125,.62,120,cab)
rise(s+d+.7,1.1,.09);boom(s+d+.1,.45);clus(s+d+.1,.06,1.5,311)
s,e=S_('S_shaft');put(fx,wet(creak(.8,3),hall,.5),s+.05,.10);[drop(s+.4+i*.7,.12,700+150*i) for i in range(5)];click(s+.95,.7)
s,e=S_('S_num');tick(s,e,4,4,.12);[drop(s+.3+i*.9,.10,800) for i in range(5)];paper(s,.14);boom(E['a6'],.5)
boom(E['a7']-.05,.8);clus(E['a7']-.1,.14,1.8,277)
s,e=S_('S_dis0');
for q in(0,1):u=T_(.12);put(fx,np.sin(2*pi*960*u)*np.hanning(len(u)),s-.0+q*.16,.05)
s,e=S_('S_back');tick(s,e,14,22,.17);water(s,e-s,.16,seed=3)
s,e=S_('S_dis1');rise(T['gm'],1.5,.12);hb(s+.05,.45);hb(s+1.,.5)
s,e=S_('S_come');boom(E['gm']-.1,1.0);water(s,e-s,.24,120,1500,4);whoosh(s+.2,e-s-.1,.24);clus(T['gm']+.35,.15,1.2,233)
s,e=S_('S_ear');water(s,e-s,.14,200,900,5);s,e=S_('S_bath');water(s,e-s,.30,250,3200,6);[drop(s+.2+i*.45,.16,600) for i in range(3)]
s,e=S_('S_town');water(s,e-s,.22,200,1800,7)
for i in range(9):thud(s+.15+i*.215,.16+.02*i,70+6*i);pluck(-21+i,s+.15+i*.215,.10,.6)
s,e=S_('S_kid');clus(s+.35,.035,1.0,1046)
s,e=S_('S_valve');q=T['b4']+D['b4'][0]*.55;water(s,q-s,.34,250,2600,8);put(fx,wet(creak(q-s,7),rm,.4),s,.26);thud(q,.6,90);drop(q+.7,.2,620);drop(q+1.4,.14,560)
# three knocks from inside the pipe... and then from somewhere softer
def kn(s,g,f,I,cut):u=T_(.5);x=np.exp(-u*20)*np.sin(2*pi*f*u)+.5*np.exp(-u*60)*bp(N(len(u)),200,1400);put(fx,wet(lp(x,cut),I,.4),s,g)
s,e=S_('S_listen');[kn(s+.08+i*.21,1.1,105,rm,900) for i in range(3)]
for k in uj.KN:kn(k,1.5,64,cab,380)
hb(S_('S_belly')[0]+.05,.5)
boom(E['b7']+.05,.9);clus(E['b7']+.1,.13,2.2,247);tick(E['b7']+.9,DUR-.1,5,13,.10);rise(DUR-.05,1.2,.10)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.76
    if k in('b1','b4','b5','b6','b7','a5','a6','a7'):I,g=rm,.10
    if k in('gk','gl','gm'):a=bp(a,330,3300);a=np.tanh(a/abs(a).max()*2.2)*.8;v=.62   # heard through the phone
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.62*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx;bed*=(1-.62*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
