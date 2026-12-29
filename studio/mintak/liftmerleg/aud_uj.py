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


P=[(0,1.),(T['a2']-.1,.5),(T['a3'],.9),(T['ha'],.5),(T['a4'],.7),(T['wc'],1.),(T['a5'],1.2),(T['hc'],1.3),(T['wd']-.4,.25),(T['a6'],.15),(E['a6'],.8),(T['a7'],1.4),(T['a8'],1.),(T['a9'],1.2),(T['b1'],1.),(T['b2'],1.3),(T['b4'],1.5),(E['b4']+.4,.25),(T['x1'],.5),(DUR,1.2)]
g=seg(P)
for c in(0,1):bed[c]+=bp(N(n),90,300)*.018*g;bed[c]+=.012*np.sin(2*pi*100*t)*(1+.4*np.sin(2*pi*200*t));bed[c]+=sum(a*np.sin(2*pi*f*(1+.0022*c)*t+1.5*np.sin(2*pi*q*t+c)) for f,a,q in((38.9,.12,.08),(58.3,.08,.06),(77.8,.05,.12),(82.4,.035,.05),(116.5,.02,.10),(155.6,.012,.16))).astype(np.float32)*g*.75
def breath(s,g,f=700,d=1.3):   # in and out, close to the ear
    u=T_(d);e=np.sin(pi*np.clip(u/(d*.42),0,1))**1.5*.6+np.sin(pi*np.clip((u-d*.45)/(d*.55),0,1))**1.2;x=bp(N(len(u)),f*.6,f*2.2)+.5*bp(N(len(u)),f*.9,f*1.15);put(fx,wet(x*e,cab,.3),s,g)
B3=((560,.0),(760,.31),(430,.62))
def breaths(s,e,g,n_=3):
    for f,o in B3[:n_]:
        x=s+o
        while x<e-.7:breath(x,g,f);x+=1.55
def organ(k,s,d,g,wob=0):   # cheap lift music through a small speaker
    u=T_(d);f=st_(k);v=1+wob*np.sin(2*pi*.8*u+s);x=sum(a*np.sin(2*pi*np.cumsum(f*h*v)/R) for h,a in((1,1),(2,.5),(3,.28),(4,.12)))*np.minimum(1,np.minimum(u/.02,(d-u)/.05))*(1+.2*np.sin(2*pi*6*u))*np.exp(-u*1.2);put(fx,wet(bp(np.tanh(x),380,2600),cab,.35),s,g)
mel=[7,None,11,14,None,12,11,7, 5,None,9,12,None,11,9,5, 4,None,7,11,None,9,7,4, 6,None,9,12,None,11,9,6];bas=[-17,-10,-17,-10, -19,-12,-19,-12, -20,-13,-20,-13, -18,-11,-18,-11]
def muzak(s,e,rt,g,wob=0,j=0,tr=0,slow=1.):
    while s<e:
        m=mel[j%32]
        if m is not None:organ(m-7+tr,s,rt*1.5,g,wob)
        if j%2==0:organ(bas[(j//2)%16]+tr+7,s,rt*.9,g*.8,wob)
        if j%2:u=T_(.05);put(fx,hp(N(len(u))*np.exp(-u*90),5000),s,g*.5)
        s+=rt;rt*=slow;j+=1
    return j
s0=T['a2']-.05
j=muzak(.1,s0,.21,.06);j=muzak(s0,T['a4'],.21,.07,0,j);j=muzak(T['a4'],T['wc'],.215,.06,.003,j,0,1.006);j=muzak(T['wc'],E['a5']-.4,.25,.055,.012,j,-1,1.025)
muzak(T['wd']-.4,E['a6']-1.1,.20,.075,0,0,2)
muzak(T['a8'],T['a9'],.33,.05,.02,0,-5,1.03)
def ding(s,g):bell(12,s,g,2.2);bell(8,s+.28,g*.9,2.4)
def motor(s,d,g):u=T_(d);f=58+14*np.minimum(1,u/.8);ph=2*pi*np.cumsum(f)/R;put(fx,wet((np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3.01*ph)+.25*bp(N(len(u)),200,900))*np.minimum(1,np.minimum(u/.3,(d-u)/.15)),hall,.3),s,g)
def door(s,d,g):slide(s,d,g);thud(s+d,g*1.4,80,hall)
def beep(s,g,f=1250):u=T_(.09);put(fx,wet(np.sign(np.sin(2*pi*f*u))*.4*np.hanning(len(u)),rm,.3),s,g)
s,e=S_('S_hook');boom(.02,.5);clus(.05,.05,1.4,233);click(.02,.6)
s,e=S_('S_booth');[beep(s+i*.4,.10,900) for i in range(3)]
s,e=S_('S_wa');creak_=creak(.7,4);put(fx,wet(creak_,hall,.6),s,.14);click(s+.02,.6)
s,e=S_('S_led1');boom(s,.6);[hb(s+.3+i*.75,.5) for i in range(3)]
hb(S_('S_hb')[0]+.1,.5);hb(S_('S_hb')[0]+.85,.5)
k=T['a4']+D['a4'][0]*.56;[thud(k+.22+i*.45*2,.30,200,cab) for i in range(2)]
s,e=S_('S_hot');breaths(T['wc']+D['wc'][0]*.3,e+.3,.20);put(fx,wet(creak(.8,8),hall,.6),s+.2,.12)
s,e=S_('S_mirror');q=T['a5'];w=D['a5'][0]
for x,(f,o) in zip((.52,.62,.72),B3):breath(q+w*x-.1,.30,f,1.5);bell(-14+int(x*20)%3,q+w*x,.08)
rise(e,1.2,.12);[hb(s+.2+i*.62,.6) for i in range(6)]
s,e=S_('S_push');thud(T['hc']+.22,1.1,90);beep(T['hc']+.28,.22,1500);beep(T['hc']+.40,.22,1900)
s,e=S_('S_exit');ding(max(0,s-.05),.12);door(s,.35,.35)
cello(-21,T['wd'],2.6,.05);cello(-14,T['wd'],2.6,.04);cello(-5,T['wd'],2.6,.03)
s,e=S_('S_relief');breath(s+.02,.18,900,1.3);hb(E['a6']-.4,.6)
s,e=S_('S_led2');boom(T['a7']-.12,.5);clus(E['a7']-.1,.12,1.9,277);breaths(s+.3,e+.2,.14)
s,e=S_('S_house');click(s,.7);motor(s+.05,S_('S_lobby')[1]-s-.65,.20);[thud(s+.45+i*.72,.22,70) for i in range(4)]
s,e=S_('S_lobby');ding(E['a9']+.10,.20);thud(E['a9']+.05,.5,60,hall);[hb(s+.2+i*.55,.6) for i in range(3)]
s,e=S_('S_open');door(s,1.0,.32);breaths(s+1.0,e+.2,.18);cello(-28,s,2.6,.07);cello(-27,s,2.6,.05)
for i,k in enumerate(('b2','b3','b4')):
    s,e=S_('S_'+k);q=T[k]-.1;thud(q-.12,.7,62-6*i,rm);put(fx,wet(creak(.35,20+i),rm,.4),q,.22);beep(q,.12,1300-200*i);clus(q,.05+.03*i,1.1,208+20*i);breath(q+.35,.20,B3[2-i][0],.9)
boom(E['b4'],.8)
s,e=S_('S_end');[(breath(s+a-.1,.42,f,1.5),hb(s+a,.7)) for a,(f,o) in zip((.25,.85,1.4),B3)]
breaths(E['x1']+.1,DUR-.1,.30);boom(E['x1']+.05,1.);clus(E['x1']+.1,.14,2.0,196);rise(DUR-.05,1.1,.10)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.76
    if k in('wa','wb','wc'):a=bp(a,300,3600);a=np.tanh(a/abs(a).max()*1.8)*.85;I,g,v=cab,.25,.70
    if k=='wd':I,g=hall,.18
    if k=='x1':   # three of them, almost whispering
        z=lp(a,3200);m=len(a)+6000;e3=np.sqrt(np.clip(lp(a*a,25),0,None));wh=bp(N(len(a)),900,5200)*e3;b=np.zeros(m);y=resample_poly(z,112,100);b[:len(a)]+=.75*z+1.4*wh;b[700:700+len(y)][:]+=.45*y[:max(0,m-700)];y=resample_poly(z,90,100);b[1500:1500+len(y)]+=.35*y;a=b/abs(b).max();I,g,v=cab,.22,.80
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.62*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx;bed*=(1-.62*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
