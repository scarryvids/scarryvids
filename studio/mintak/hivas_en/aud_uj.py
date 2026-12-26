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
def beep(f,d,s,g):u=T_(d);put(fx,np.sin(2*pi*f*u)*np.minimum(1,np.minimum(u*300,(d-u)*300)),s,g)
def ring(s,g,d=.9):u=T_(d);put(fx,wet((np.sin(2*pi*480*u)+np.sin(2*pi*620*u))*.5*(.5+.5*np.sign(np.sin(2*pi*18*u)))*np.minimum(1,np.minimum(u*80,(d-u)*80)),rm,.15),s,g)
def vib(s,g,d=.5):u=T_(d);put(fx,np.sin(2*pi*155*u)*(1+.5*np.sign(np.sin(2*pi*155*u)))*np.minimum(1,np.minimum(u*60,(d-u)*60)),s,g);
def glass_(k,s,d,g):u=T_(d);f=st_(k);put(fx,wet(sum(a*np.sin(2*pi*f*h*u+.6*np.sin(2*pi*5.1*u)) for h,a in((1,1),(2.01,.25),(3.02,.1)))*np.minimum(1,np.minimum(u/.8,(d-u)/.8)),hall,.7),s,g)
def pulse(s,e,g,rt=1.):
    while s<e:u=T_(.5);put(fx,np.exp(-u*9)*np.sin(2*pi*(49*u+1.2*(1-np.exp(-u*30)))),s,g);s+=rt
# drone, thinner for the calls, silent before the look and for the last line
P=[(0,.8),(A['ca1'],.6),(A['ca5'],1.),(A['ca6'],1.3),(A['en1'],1.5),(E['en2'],1.4),(A['ca9'],1.1),(E['ca9'],.9),(E['ca9']+.25,.05),(A['cb1']+.6,.05),(A['cb1']+.95,1.6),(sh(22)[0]-.05,1.6),(sh(22)[0],.0),(sh(23)[0],.2),(A['n5'],1.),(A['n6'],.9),(A['n7'],.8),(A['en3']-.1,.12),(E['en3'],.12),(E['en3']+.25,1.5),(DUR,1.2)]
g=seg(P)
for c in(0,1):bed[c]+=(sum(a*np.sin(2*pi*f*(1+.003*c)*t+1.7*np.sin(2*pi*q*t+c)) for f,a,q in((36.7,.11,.09),(55,.08,.06),(73.4,.05,.12),(77.8,.035,.05),(146.8,.018,.08),(155.6,.014,.1)))).astype(np.float32)*g*.8
# rooms: computer hum in the call centre, fridge hum in the kitchen, low wind in the attic
cc=np.zeros(n);kt=np.zeros(n);at_=np.zeros(n)
for i,x in enumerate(SHOTS):
    q=x[0].__qualname__.split('.')[0];a,b=[int(v*R) for v in SC[i][1:]]
    (kt if q=='kit' else at_ if q in('him','S_attic','S_stash') else cc if q not in('S_ended','S_police') else np.zeros(n))[a:b]=1
sm=lambda x:np.clip(lp(x,8),0,1)
bed+=.012*bp(N(n),200,900)*sm(cc)+(.05*np.sin(2*pi*100*t)+.02*np.sin(2*pi*200*t)+.006*bp(N(n),2000,6000))*sm(kt)*.7+.05*bp(N(n),120,420)*(1+.5*np.sin(2*pi*.31*t))*sm(at_)
bed=bed.astype(np.float32)
# cues
ring(0,.16,.55);beep(1320,.09,sh(1)[0],.12);[click(sh(1)[0]+.05+i*.035,.07) for i in range(13)];boom(sh(1)[0]+.9,.55);clus(sh(1)[0]+1.0,.07,2.,196)
[beep(980,.04,sh(1)[0]+.35+i*.77,.035) for i in range(2)]
click(sh(2)[0],.2);glass_(-7,A['n2']-.1,3.2,.02);glass_(-6,A['he2'],4.,.02)
put(fx,wet(creak(.5,8),rm,.5),sh(4)[0]+.05,.07);whoosh(sh(6)[0]+.8,.7,.05)
s,e=W('n3');boom(s+.05,.75);[hb(s+.25+i*.8,.4) for i in range(3)];glass_(5,s,2.8,.022)
pulse(A['ca5'],A['n4'],.20,.9)
s,e=W('ca6');boom(s,.5);whoosh(s,.8,.08)
s=sh(12)[0];clus(s,.17,2.,311);boom(s,.85)
s=sh(14)[0];glass_(6,s,2.,.022)
s,e=W('n4');whoosh(s,.8,.10);rise(A['en1'],1.4,.06)
pulse(A['en1'],E['ca9']+.1,.26,.6)
s=E['ca9'];put(fx,wet(creak(.65,3),hall,.5),s+.2,.24)
s=sh(21)[0]+.75;put(fx,wet(creak(.45,11),rm,.4),s-.1,.13);clus(s+.12,.30,2.4,277);clus(s+.15,.16,2.,523);boom(s+.12,1.1);rise(sh(22)[0],.9,.22)
s=sh(22)[0];[beep(480,.22,s+.1+i*.36,.055) for i in range(3)]
s,e=sh(23);u=T_(e-s);put(fx,wet(lp(np.sin(2*pi*np.cumsum(560+150*np.sin(2*pi*.42*u))/R),900)*np.sin(pi*u/(e-s))**.6,hall,1.),s,.035);click(E['n5']-.22,.5);boom(E['n5']-.18,.65)
s=A['n6']+1.55;vib(s,.10);vib(sh(25)[0]+.02,.15,.45);ring(sh(25)[0]+.5,.05,.4)
[glass_(k,A['n6']-.1+i*.0,2.6,.014) for i,k in enumerate((-19,-12,-9))]
s=E['en3'];boom(s+.1,1.15);clus(s+.12,.13,2.2,262);glass_(-7,s+.1,1.9,.03);glass_(-6,s+.1,1.9,.03)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22
    if k[0]=='c':a=.72*np.tanh(2*tel(a)/abs(a).max())+.30*a/abs(a).max();I,g,v=rm,.10,.74
    elif k in('en1','en2'):x=np.tanh(2.2*tel(a)/abs(a).max());a=x+.15*a/abs(a).max();I,g,v=hall,.16 if k=='en1' else .07,.74
    elif k=='en3':a=bp(a,180,5200)+.15*a;I,g,v=rm,.03,.80
    else:a=a+.15*bp(a,90,210);I,g,v=rm,.05,.76
    a/=abs(a).max();put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
bed*=.8;bed+=.9*fx;bed*=(1-.48*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.03,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
