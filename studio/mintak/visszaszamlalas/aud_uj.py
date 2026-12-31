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




def Sf(f,k=0):return S_(f,k)
Z0=T['ke']-.15;Z1=T['kg']-.2          # between these two time runs backwards
P=[(0,.8),(T['ka'],1.),(T['a2'],.5),(Z0,.5),(Z0+.3,1.5),(T['a4'],1.2),(T['a5'],1.3),(T['a6'],1.7),(T['la'],.9),(T['lb'],.8),(Z1,1.),(DUR-.3,1.1),(DUR,.8)]
g=seg(P)
for c in(0,1):bed[c]+=lp(N(n),380)*.011*g*(1+.4*np.sin(2*pi*.13*t+c));bed[c]+=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.4*np.sin(2*pi*q*t+c)) for f,a,q in((49,.10,.07),(73.4,.07,.06),(98,.045,.11),(116.5,.03,.05),(146.8,.02,.09),(207.6,.010,.13))).astype(np.float32)*g*.7
# murmur of a thousand people; it stops dead at minus one
mg=seg([(0,1),(T['kd']+.4,1.5),(T['a2'],.45),(Z0-.05,.45),(Z0+.05,0),(DUR,0)]);W_=sum(bp(N(n),f,f*1.5)*(.5+.5*np.sin(2*pi*q*t+q*9))**2 for f,q in((320,1.7),(480,2.3),(700,2.9),(1100,3.7)))
for c in(0,1):bed[c]+=(W_*.011*mg).astype(np.float32)
def pluck(k,s,g_,d=1.2,rev=0):
    u=T_(d);f=st_(k);x=(np.sin(2*pi*f*u)+.5*np.exp(-u*9)*np.sin(2*pi*f*2.98*u)+.25*np.exp(-u*22)*np.sin(2*pi*f*5.9*u))*np.exp(-u*4.2)*np.minimum(1,u*500)
    if rev:x=x[::-1]*np.minimum(1,(d-u)*80);s=max(0,s-d+.05)
    put(fx,wet(x,hall,.32),s,g_)
# a little waltz; after minus one the same tune comes from its end to its beginning
WZ=[(0,7),(3,None),(7,None),(8,5),(7,None),(3,None),(2,8),(5,None),(8,None),(7,3),(5,None),(2,None),(0,7),(3,None),(12,None),(11,2),(8,None),(5,None),(7,3),(3,None),(2,None),(0,0),(None,None),(None,None)]
def waltz(s,e,step,g_,rev=0,det=0,tr=-2):
    A=WZ[::-1] if rev else WZ;i=0
    while s<e:
        a,b=A[i%len(A)]
        if a is not None:pluck(a+tr+det*np.sin(i*1.9),s,g_,rev=rev)
        if i%3==0:cello((b or 0)+tr-24,s,step*3+.3,g_*.45)
        elif not rev:pluck(tr-12+3*(i%3),s,g_*.35,.5)
        s+=step;i+=1
waltz(.0,T['ka']-.1,.27,.085);waltz(T['a2']-.25,Z0-.2,.27,.08)
waltz(T['a4']-.1,T['na']-.1,.30,.10,1,.25);waltz(T['a7']-.4,T['kg']-.8,.36,.075,1,.12,-5)
def fire(s,g_,rev=0,pan=0):
    u=T_(1.5);x=np.exp(-u*6)*(1.3*np.sin(2*pi*58*u)+.8*lp(N(len(u)),1100));m=np.zeros(len(u))
    for i in range(16):j=int(r.uniform(.2,1.2)*R);y=bp(N(1500),1800,8000)*np.exp(-np.arange(1500)/160);m[j:j+1500]+=y[:max(0,len(m)-j)]*r.uniform(.2,.8)
    x=x+m*.7
    if rev:x=x[::-1]*np.minimum(1,(1.5-u)*90);s=max(0,s-1.45)
    y=wet(x,hall,.4);y[0]*=1-pan*.5;y[1]*=1+pan*.5;put(fx,y,s,g_)
def whis(s,d,g_,down=0):u=T_(d);f=(np.linspace(700,1900,len(u)) if not down else np.linspace(1700,260,len(u)));put(fx,wet(np.sin(2*pi*np.cumsum(f)/R+.6*np.sin(2*pi*21*u))*np.sin(pi*u/d)**.7,hall,.4),s,g_)
def tock(s,g_,k=0):u=T_(.12);put(fx,wet(np.exp(-u*55)*(np.sin(2*pi*(1500-420*k)*u)+.5*np.sin(2*pi*(610-90*k)*u))+.4*np.exp(-u*150)*bp(N(len(u)),900,6000),hall,.25),s,g_)
def snap(s,g_):u=T_(.1);put(fx,wet(np.exp(-u*70)*bp(N(len(u)),700,3500),rm,.4),s,g_)
# hook
boom(0,.9,44);fire(.02,.8);[snap(x,.7) for x in(.45,.95)];bell(10,.0,.14);bell(17,.05,.09);fire(1.35,.45,0,.6)
s,e=Sf('S_wide');fire(s+.25,.5,0,-.6);[tock(s+i*.5,.35,i%2) for i in range(3)]
for i,k in enumerate(('ka','kb','kc','kd')):thud(T[k],.75,82-6*i,hall);bell((3,2,0,-9)[i],T[k],.10);[tock(T[k]+q*.51,.35,q) for q in(0,1)]
rise(T['kd'],1.1,.10);boom(T['kd'],1.,38);[fire(T['kd']+o,.9-o*.5,0,p) for o,p in((.02,0),(.22,.7),(.42,-.7),(.7,.4))];[bell(k,T['kd']+i*.09,.12,2.4) for i,k in enumerate((3,7,10,15,19))]
s,e=Sf('S_eye');[hb(s+.2+i*.6,.3) for i in range(2)];fire(s+.3,.35,0,.4)
s,e=Sf('S_fire')
for o,p in((.35,-.6),(.75,.7),(1.25,-.1),(1.6,.6),(1.9,-.7)):whis(s+max(0,o-.5),.45,.05);fire(s+o,.6,0,p)
# minus one
boom(T['ke']-.05,1.1,34);clus(T['ke']+.45,.09,2.2,233);thud(T['ke'],.9,60,hall);[hb(E['ke']+.4+i*.55,.5) for i in range(2)]
s,e=Sf('S_m2');boom(T['kf'],1.,32);thud(T['kf'],.9,56,hall);clus(T['kf']+.2,.06,1.6,220);rbell(0,s+.05,.12)
s,e=Sf('S_fall');[(fire(s+o,.75,1,p),whis(s+o,.8,.045,1)) for o,p in((.75,-.6),(1.05,.7),(.5,0),(1.35,.6),(1.55,-.6))]
s,e=Sf('S_clk');x=s+.02;i=0
while x<e:tock(x,.6,i%2);x+=max(.07,.20-.035*i*.6);i+=1
rise(e,e-s,.10);slide(s,e-s,.05)
s,e=Sf('S_shake');[(slide(s+.15+i*.37,.2,.16)) for i in range(5)];thud(s+.02,.35,95)
# eyes open
q=T['a5']+.18;snap(q,1.1);snap(q+.03,.8);boom(q,.7,40);bell(23,q+.02,.07)
s,e=Sf('S_all');[(snap(s+.16+.11*j,.75+.08*j),snap(s+.18+.11*j,.6),thud(s+.16+.11*j,.35,150-10*j)) for j in range(7)];boom(s+.9,1.,34);clus(s+.95,.11,2.8,207)
s,e=Sf('S_ring');[hb(s+.15+i*.55,.6) for i in range(4)];cello(-29,s,e-s,.07);cello(-23,s+.3,e-s,.05)
s,e=Sf('S_la');put(fx,bp(N(int(2.4*R)),250,700)*np.hanning(int(2.4*R)),s,.03)
s,e=Sf('S_scarf');[thud(s+.4+i*.105,.16+.004*i,170+30*(i%2)) for i in range(int((e-s-.8)/.105))];slide(s+.35,e-s-.7,.09);thud(e-.38,.6,70)
s,e=Sf('S_tie');slide(s+.15,.8,.30);thud(s+.97,.7,120);bell(-2,s+.97,.10)
s,e=Sf('S_beg');cello(-26,s,2.6,.05);cello(-19,s+.5,2.2,.04)
s,e=Sf('S_dan3');[(snap(s+.25+.12*j,.6),snap(s+.28+.12*j,.4)) for j in range(4)];[hb(s+.35+i*.5,.55) for i in range(3)];rise(e+.05,1.2,.08)
for i,k in enumerate(('kg','kh','ki')):thud(T[k],.75,82-6*i,hall);bell((3,2,0)[i],T[k],.10);[tock(T[k]+q*.51,.4,q) for q in(0,1)]
s=E['ki'];[(tock(s+.55+i*.5,.45,i%2)) for i in range(3)];[hb(s+.35+i*.5,.65) for i in range(3)];rbell(10,DUR-.03,.15,1.1);rise(DUR-.02,1.3,.11);slide(DUR-.5,.45,.10)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    if k in('ka','kb','kc','kd','ke','kf','kg','kh','ki'):
        a,_=sf.read(f'v/{k}_st.wav');a=hp(a.T,90);y=np.stack([np.pad(a[c],(0,hall.shape[1]-1))+.22*fftconvolve(a[c],hall[c]) for c in(0,1)]);y/=abs(y).max();put(vo,y,s,.92);i=int(s*R);env[i:i+a.shape[1]]=1;continue
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.78
    if k in('la','lb'):I,g=hall,.10
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.55*fx*.8)*(1-.78*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.55*fx;bed*=(1-.78*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
