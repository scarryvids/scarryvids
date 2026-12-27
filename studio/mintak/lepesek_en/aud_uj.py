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
P=[(0,1.),(A['a2']-.05,.35),(A['a3'],.9),(A['a5'],.7),(S_('nightcam')[0],1.3),(A['he1']-.3,.25),(E['he1'],.4),(E['he1']+.3,1.2),(A['b1'],.7),(A['wo1']-.2,.4),(A['bo1']-.25,.1),(E['bo1'],.2),(A['b4'],1.),(E['b5'],1.3),(A['wo3'],.7),(E['wo4'],.5),(S_('S_stun')[0]+.1,1.5),(A['c2'],.8),(A['c3'],.7),(E['c3'],.2),(E['c3']+.3,.0),(A['c4']-.3,.0),(A['c4'],.7),(A['c6'],.8),(A['he2']-.3,.15),(E['he2'],.15),(E['he2']+.2,1.5),(DUR,1.2)]
g=seg(P)
for c in(0,1):bed[c]+=(sum(a*np.sin(2*pi*f*(1+.003*c)*t+1.5*np.sin(2*pi*q*t+c)) for f,a,q in((41.2,.11,.09),(61.7,.07,.06),(82.4,.05,.12),(87.3,.03,.05),(164.8,.016,.08),(174.6,.011,.1)))).astype(np.float32)*g*.8
# music: slow four-note walk in E minor, always two steps short of home
mel=[7,14,10,12, 7,14,10,13, 5,12,8,10, 6,13,9,12]
def tune(s,e,rt,g,off=-17,j=0):
    while s<e-.1:
        vibe(mel[j%16]+off,s,g)
        if j%4==0:vibe(mel[j%16]+off-19,s,g*1.1,3.)
        s+=rt;j+=1
tune(.1,A['a2']-.1,.42,.075);tune(A['a3'],S_('nightcam')[0]-.1,.42,.075,-17,4);tune(A['b1']-.1,A['wo1']-.1,.42,.075,-17,0);tune(A['b3']-.1,A['bo1']-.5,.42,.07,-12,8);tune(A['wo3'],E['wo4'],.63,.06,-17,8);tune(S_('S_coffee')[0],S_('S_close')[0],.36,.07,-17,2);tune(A['c4']-.35,A['he2']-.5,.46,.075,-12,0)
# the hook: steps run up on the counter, while real steps are heard
[click(.05+i*.055,.10) for i in range(30)];[step(.1+i*.42,.55) for i in range(8)];boom(.02,.5)
s,e=S_('S_asleep');boom(s+.0,.38);[thud(s+.3+i*.33,.0+.05,300) for i in range(3)];clus(s+.05,.03,1.4,330)
s,e=S_('S_week');[thud(s+.05+i*.10,.32,110+14*i) for i in range(7)]
s,e=S_('S_map');[beep(1318,.05,s+.15+i*.33,.03) for i in range(6)];[step(s+.1+i*.42,.4) for i in range(5)];q=s+.05+D['a4'][0]*.72;vibe(7,q,.12);vibe(14,q+.05,.10)
s,e=S_('S_setcam');click(s+.35,.4);beep(1760,.07,s+.7,.06);beep(1760,.07,s+.9,.06)
s0,e=S_('nightcam');bz=np.zeros(n);bz[int(s0*R):int(S_('S_lens')[1]*R)]=1;bz=np.clip(lp(bz,8),0,1)
bed+=(bz*(.012*bp(N(n),2500,8000)+.02*np.sin(2*pi*50*t)+.012*np.sin(2*pi*150*t))).astype(np.float32)
put(fx,wet(creak(.6,5),rm,.35),A['a6']+.65,.20);boomer(A['a6']+1.38,.6)
s,e=S_('nightcam',1);put(fx,wet(bp(N(int(.7*R)),900,5000)*np.hanning(int(.7*R)),cab,.2),s+.1,.12);put(fx,wet(bp(N(int(.4*R)),1500,7000)*np.hanning(int(.4*R)),cab,.2),s+.9,.12)
s,e=S_('S_lens');[step(s+.15+i*.4,.6,0) for i in range(3)];rise(A['he1']-.1,1.7,.10);[hb(A['he1']-.05+i*.8,.45) for i in range(2)];boom(E['he1']+.05,.8)
s,e=S_('S_follow');[step(s+.05+i*.42,.6) for i in range(5)]
s,e=S_('S_yellow');q=A['b2']+D['b2'][0]*.55;put(fx,wet(creak(.7,9),hall,.4),q,.16);thud(A['b2']+.8,.45,150,cab);thud(A['b2']+1.0,.45,150,cab)
s,e=S_('S_boy');clus(A['bo1']-.05,.06,1.6,523);boom(E['bo1']+.05,.8)
s,e=S_('S_photos');[click(s+.05,.1)];rise(E['b5'],1.6,.09);boomer(E['b5']-.05,.6)
s,e=S_('S_stun');boomer(s,1.0);[hb(s+.1+i*.4,.5) for i in range(2)]
s,e=S_('S_run');[step(s+.03+i*.215,.75) for i in range(int((e-s)/.215))]
s,e=S_('S_locks')
for i in range(4):click(s+.10+i*.3,.9);thud(s+.12+i*.3,.75,170-12*i,cab)
s,e=S_('S_coffee');[(click(s+.15+i*.12,.35),beep(1900+90*(i%4),.03,s+.15+i*.12,.03)) for i in range(9)];[click(s+1.4+i*.5,.12) for i in range(3)]
s,e=S_('S_close');[hb(s+.1+i*.95,.45-.1*i) for i in range(3)];put(fx,wet(lp(N(int(1.2*R)),500)*np.hanning(int(1.2*R)),hall,.4),s+1.1,.30)
s,e=S_('S_zero');rbell(7,s+.45,.09,.7)
for i in range(6):u=T_(.12);f=2600+500*(i%3);put(fx,wet(np.sin(2*pi*(f*u+1800*u*u))*np.hanning(len(u)),hall,.4),s+.5+i*.37+.1*(i%2),.022)
boom(E['c4']-.4,.6);s,e=S_('S_march');boomer(E['c5']-.02,.8)
s,e=S_('S_note');paper(s+1.2,.16);rise(A['he2']-.05,1.2,.07);boomer(E['he2']+.12,1.1);[step(E['he2']+.75+i*.42,.7-.12*i) for i in range(4)]
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22
    I,g,v=rm,.05,.78
    if k[:2]=='he':g=.12;v=.80
    elif k[:2]=='bo':g=.14
    elif k[:2]!='wo':a=a+.15*bp(a,90,210)
    a/=abs(a).max();put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.55*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx;bed*=(1-.55*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.03,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
