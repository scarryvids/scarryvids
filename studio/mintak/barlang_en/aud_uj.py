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
hall,cab,rm=ir(2.4,3,3000),ir(.3,4,4500),ir(.5,5,4500)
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

dm=ir(3.2,9,2200)
def drip(s,g,f=1500):u=T_(.25);put(fx,wet(np.sin(2*pi*(f*u+900*u*u))*np.exp(-u*30)*np.minimum(1,u*900),dm,.7),s,g)
def pl(k,s,g,d=2.):   # dull wooden pluck
    u=T_(d);f=st_(k);x=(np.exp(-u*4.2)*np.sin(2*pi*f*u)+.35*np.exp(-u*11)*np.sin(2*pi*f*2.76*u)+.15*np.exp(-u*24)*np.sin(2*pi*f*5.4*u))*np.minimum(1,u*500);put(fx,wet(x,hall,.4),s,g)
def growl(s,d,g):u=T_(d);x=lp(N(len(u)),420)*(1+.9*np.sin(2*pi*23*u))*np.sin(pi*u/d);put(fx,wet(x/abs(x).max(),dm,.5),s,g)
def sx(s,g=1.):boom(s,g);clus(s+.03,.12*g,2.4,233);growl(s,1.2,.16*g)
def bird(s,g,f=3000):
    for i in range(4):u=T_(.09);put(fx,np.sin(2*pi*(f*u+(1500 if i%2 else -1200)*u*u*4))*np.hanning(len(u)),s+i*.12,g)
G0,G1=S_('S_grass')[0],S_('S_cheer')[1];F0=S_('S_five')[0]
out=seg([(0,0),(G0-.02,0),(G0+.05,1),(G1-.02,1),(G1+.02,0),(DUR,0)])
P=[(0,1),(A['x1']-1.1,1),(A['x1']-1.,.12),(A['x1']-.05,.05),(A['x1'],1.4),(A['b1'],.8),(A['on2']-.2,.5),(A['x2']-.2,.1),(A['x2'],1.5),(A['c1'],.7),(A['re1'],.9),(E['re2'],1.2),(A['d1'],.8),(E['d3'],1.4),(A['x3']-.1,.3),(A['x3']+.2,1.6),(A['e1']-.3,.5),(A['on4'],.4),(E['fi4'],.05),(E['e2'],.05),(E['e3'],.3),(E['e3']+.6,1.4),(A['f1'],.5),(G0-.05,.4),(G0,.0),(E['fo5'],.0),(A['x5'],.9),(E['g1']-.4,.2),(E['g1']+.5,1.3),(F0-.02,1.3),(F0,.5),(DUR,1.1)]
g=seg(P)
for c in(0,1):bed[c]+=(sum(a*np.sin(2*pi*f*(1+.003*c)*t+1.5*np.sin(2*pi*q*t+c)) for f,a,q in((36.7,.12,.09),(55,.08,.06),(73.4,.05,.12),(77.8,.035,.05),(146.8,.016,.08),(155.6,.012,.1)))).astype(np.float32)*g*.8+(.010*bp(N(n),200,900)*(1-out)).astype(np.float32)
q=np.random.default_rng(5);s=.6
while s<DUR-1:
    if not G0-.3<s<G1:drip(s,.05*q.uniform(.5,1.1),q.uniform(1100,1900))
    s+=q.uniform(.7,1.7)
# music: a figure of five notes; the sixth place is empty until something fills it
fig5=[-17,-14,-10,-9,-5]
def five(s,rt,g,off=0,six=0):
    for i,k in enumerate(fig5):pl(k+off,s+i*rt,g*(1.2 if i==0 else 1))
    if six:pl(-11+off,s+5*rt,g*1.3,3.)
s=.1
while s<A['on1']-1.:five(s,.26,.10);s+=1.56
s=A['c1']
while s<A['re2']-.8:five(s,.30,.07,-2);s+=1.8
five(A['re2']+.3,.42,.08,-5,1)
s=S_('S_climb')[0];j=0
while s<A['fo3']-.9:five(s,.25,.10,j%3,1);s+=1.5;j+=1
five(A['e1']-.2,.3,.08,7);five(A['e3']+.1,.24,.06,7)
s=A['f1']-.1
while s<G0-.8:five(s,.25,.10,7);s+=1.5
five(G0+.1,.28,.10,12);five(G0+1.6,.28,.08,12)
for p in'145':   # each number lands on its own note
    for i,k in enumerate(('on','tw','th','fo','fi')):
        if k+p in A:pl(fig5[i]+(12 if p=='5' else 0),A[k+p]-.02,.20);thud(A[k+p]-.03,.22,95) if p=='1' else None
for i,k in enumerate(('on','tw','th','fo','fi')):click(A[k+'2']-.05,.6);pl(fig5[i],A[k+'2'],.14)
[step(.02+i*.36,.30,0) for i in range(3)];boom(.02,.3)
rise(A['x1']-.02,1.1,.05);sx(A['x1']+.12,.75);click(A['x2']-.08,.7);sx(A['x2']+.1,.8)
[hb(A['b1']-.05+i*.7,.4) for i in range(2)]
put(fx,wet(creak(.5,3),dm,.5),A['re2']+1.2,.10);[slide(A['re2']+1.5+i*.28,.2,.10) for i in range(5)]
s,e=S_('S_climb');[step(s+.1+i*.31,.4) for i in range(int((e-s)/.31))]
s,e=S_('S_ear');rise(A['fo3']-.05,1.5,.07);[hb(s+i*.6,.5) for i in range(3)];growl(s+.2,1.6,.14);sx(A['x3']+.1,.8)
s,e=S_('S_shaft');whoosh(s,1.2,.12);clus(s+.3,.03,2.6,587)
s,e=S_('S_empty');drip(s+.35,.16,1300);drip(s+.95,.12,1500)
s,e=S_('S_relief');[click(E['e3']-.45+i*.13,.25) for i in range(4)];rise(E['e3']+.6,1.,.10);slide(E['e3']+.0,.5,.4);click(E['e3']+.62,.9);boomer(E['e3']+.62,1.1)
s,e=S_('S_up');put(fx,wet(creak(1.2,7),dm,.4),s+.1,.06);put(fx,wet(creak(.8,11),dm,.4),s+1.4,.06)
# outside
wind=bp(N(n),250,1400)*(1+.4*np.sin(2*pi*.3*t));bed+=(.016*wind*out*seg([(0,1),(E['g1']-.3,1),(E['g1']+.4,.15),(DUR,.1)])).astype(np.float32)
for i,(s,f) in enumerate(((.3,3000),(1.5,3600),(2.5,2800),(3.6,3300))):bird(G0+s,.035,f)
s,e=S_('S_hole');rise(A['x5']-.02,.9,.05);boomer(A['x5']+.3,.6)
# the shout from below: his own voice, far down
sh_,_=sf.read('v/sh.wav')
def shout(s,g,cut=1500,I=dm,w=.8):x=lp(hp(sh_,250),cut);x=x/abs(x).max();y=wet(x,I,w);put(fx,y/abs(y).max(),s,g)
shout(E['fo5']+.28,.30,1900);shout(A['g1']+1.55,.055,1200)
# cheering: many soft voices made from noise and vowels
s0=A['g1']+D['g1'][0]*.52;m=int((E['g1']+.55-s0)*R);u=np.arange(m)/R;ch=np.zeros(m)
for i in range(14):
    f=q.uniform(140,330)*(1+.12*np.sin(2*pi*q.uniform(.4,1.1)*u+i));ph=2*pi*np.cumsum(f)/R;v=sum(np.sin(h*ph)/h for h in range(1,12));ch+=(bp(v,650,1000)+.5*bp(v,1050,1500))*np.clip(np.sin(2*pi*q.uniform(.5,.9)*u+i),0,1)
ch=ch/abs(ch).max()+.0
for i in range(60):   # clapping
    k=int(q.uniform(0,m-3000));v=T_(.03);ch[k:k+len(v)]+=.35*bp(N(len(v)),900,3500)*np.exp(-v*120)
put(fx,ch*np.interp(u,[0,.25,m/R-.9,m/R],[0,1,1,.0]),s0,.13)
boom(F0+.02,.9);[hb(F0+.15+i*.9,.4) for i in range(3)]
shout(F0+.12,.34,3500);sx(E['h2']+.12,1.1);shout(E['h2']+.55,.40,2600);shout(E['h2']+1.35,.22,1500)
env=np.zeros(n,np.float32)
CAVE=lambda k:A[k]<G0-.1 or A[k]>F0
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g,v=rm,.05,.78
    if k[0]=='x':
        I,g,v=(dm,.55,.95) if k!='x5' else (rm,.08,.85)
        if k!='x5':a=a+.35*bp(a,2500,7000)
    elif k[:2] in('on','tw','th','fo','fi') and CAVE(k):I,g=hall,.22
    elif k[:2]=='re':I,g=hall,.14
    elif k[0]=='h':I,g=dm,.22
    else:a=a+.15*bp(a,90,210)
    a/=abs(a).max();put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.55*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx;bed*=(1-.55*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.03,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
