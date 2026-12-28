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
Q=[(SC[i][1],SC[i][2]) for i in range(len(SC))]
S_=lambda n:Q[[x[0].nm for x in SHOTS].index(n)] if 0 else None
HOOK,NOF,MON,LET,LAU,AG1,ADR,AG2,OWN,AG3,HUN,GAS,HEA,DRK,WIF,CAT,CAR,WAT,WA2,LA2,RIN,AG4,REL,ICO,PIN,DAS,END,BLK=Q
# ---- drone: quiet evening, thick night, hole of silence at the relief
P=[(0,.8),(AG3[0],.5),(HUN[1],1.),(CAR[0],1.1),(WA2[1],1.2),(LA2[0]+.3,.5),(RIN[0],.2),(AG4[0],.9),(REL[0],.15),(REL[1],.15),(ICO[1],1.3),(END[0],1.6),(END[1]-.02,1.6),(END[1]+.03,0),(DUR,0)]
g=seg(P)
for c in(0,1):bed[c]+=(sum(a*np.sin(2*pi*f*(1+.003*c)*t+1.4*np.sin(2*pi*q*t+c)) for f,a,q in((46.2,.11,.08),(69.3,.07,.06),(92.5,.05,.11),(98.,.03,.05),(185,.014,.08),(196,.010,.1)))).astype(np.float32)*g*.8
def tick(s,g,k=0):
    u=T_(.09);f=2350 if k==0 else 1750;put(fx,wet(np.exp(-u*95)*(np.sin(2*pi*f*u)+.6*np.sin(2*pi*f*1.51*u))+.5*np.exp(-u*240)*bp(N(len(u)),1500,8000)+.5*np.exp(-u*60)*np.sin(2*pi*310*u),rm,.35),s,g)
# one clock through the whole film: a tick each second, twice as fast from 11:38
s=.02;i=0
while s<END[1]-.05:
    tick(s,.13 if s<GAS[0] else .17 if s<RIN[0] else .22,i%2);s+=1. if s<RIN[0] else .5;i+=1
# marimba, D minor, seven eighths: always trips
def mar(k,s,g):
    u=T_(.9);f=st_(k);put(fx,wet((np.exp(-u*7)*np.sin(2*pi*f*u)+.35*np.exp(-u*16)*np.sin(2*pi*f*3.93*u)+.1*np.exp(-u*40)*np.sin(2*pi*f*9.2*u))*np.minimum(1,u*500),hall,.25),s,g)
mel=[-7,0,3,-4,0,5,2, -7,0,3,-5,1,3,4]
def tune(s,e,rt,g,off=0,j=0):
    while s<e-.08:
        mar(mel[j%14]+off,s,g*(1.25 if j%7==0 else 1));
        if j%7==0:mar(mel[j%14]+off-12,s,g*1.2)
        s+=rt;j+=1
tune(.05,NOF[0],.25,.045);tune(MON[0],LET[0]+.1,.25,.09,0,7);tune(LAU[0],AG1[0],.25,.09,0);tune(AG1[0],AG2[0],.25,.055,0,3)
tune(GAS[0],DRK[0],.25,.09,-5);tune(DRK[0],CAT[1],.25,.09,-5,4);tune(CAR[0],WA2[0],.5,.09,-5);tune(LA2[0],RIN[0]-.1,.25,.07,7,2)
rm2=lambda d,a,b:bp(N(int(d*R)),a,b)*np.hanning(int(d*R))
boom(.0,.28);paper(.0,.12);paper(NOF[0]+.05,.2);boom(E['a2']+.02,.6);clus(E['a2']+.05,.05,1.5,294)
whoosh(MON[0],.35,.2);paper(MON[0]+.28,.4);thud(MON[0]+.32,.4,150);paper(T['a3']+D['a3'][0]*.6,.35)
boom(T['le2']-.05,.8);rise(T['le2'],1.,.06)
# line sounds of the two calls
[beep(f,.35,T['a4']+D['a4'][0]+.02,.03) for f in(440,480)]
rbell(2,AG2[0]+.05,.06,.8);cello(-31,AG2[0],OWN[1]-AG2[0],.05)
hb(AG3[0]+.15,.6);hb(AG3[0]+.85,.6);click(HUN[0]+.02,.7);[beep(425,.22,HUN[0]+.75+.42*i,.035) for i in range(2)];boom(HUN[0]+.05,.5)
# 11:00
k=GAS[0]+D['b1'][0]*.62;u=T_(k-GAS[0]+.4);put(fx,bp(N(len(u)),400,3000)*np.minimum(1,(len(u)/R-u)*4),GAS[0],.05);click(k+.32,.9);boom(GAS[0],.6)
[click(HEA[0]+.2+i*.12,.35) for i in range(4)];put(fx,wet(creak(.5,4),rm,.4),HEA[0]+.15,.14)
[(click(DRK[0]+.14+i*(D['b3'][0]*.95/5),.9),thud(DRK[0]+.14+i*(D['b3'][0]*.95/5),.4,90-6*i)) for i in range(5)]
put(fx,wet(rm2(.6,500,3500),cab,.2),WIF[0]+D['b4'][0]*.45,.2);put(fx,wet(rm2(.4,600,4000),cab,.2),CAT[0]+.1,.15)
# offended cat
u=T_(.62);f=520+330*np.sin(pi*u/.62)-90*u;ph_=2*pi*np.cumsum(f)/R;m=sum(np.sin(h*ph_)/h for h in range(1,9));put(fx,wet((bp(m,700,1500)+.4*bp(m,1900,3000))*np.sin(pi*u/.62)**.6,rm,.3),E['b5']+.02,.16)
# street at night: wind, car door, crickets
gate=seg([(0,0),(CAR[0]-.05,0),(CAR[0]+.1,1),(RIN[0]-.3,1),(RIN[0],.4),(END[1],.4),(END[1]+.02,0),(DUR,0)]);bed+=(.012*bp(N(n),200,1100)*(1+.4*np.sin(2*pi*.27*t))*gate+.004*np.sin(2*pi*4300*t)*(np.sin(2*pi*17*t)>0)*(np.sin(2*pi*.9*t)>.1)*gate).astype(np.float32)
thud(CAR[0]+.05,.9,80,cab);thud(CAR[0]+.32,.8,85,cab);boom(WA2[0]+.05,.7);rise(WA2[1],1.6,.07);[hb(WA2[0]+.3+i*.8,.4) for i in range(2)]
# ring
for i in range(2):
    for q in range(8):u=T_(.055);put(fx,wet(np.sin(2*pi*(880 if q%2 else 1175)*u)*np.minimum(1,np.minimum(u*200,(.055-u)*200)),rm,.3),RIN[0]+.03+i*(.45+D['c1'][0])+q*.05,.07 if i==0 else .05)
boom(RIN[0],.7);boom(AG4[0],.4)
cello(-22,REL[0]+.05,2.,.05);cello(-18,REL[0]+.05,2.,.04);cello(-15,REL[0]+.05,2.,.035)      # one warm chord, the only one
rise(E['ag6'],1.3,.10);boom(E['ag6']-.0,1.3,36,2.6);clus(E['ag6']+.02,.12,2.4,233)
s=PIN[0]+.17;[(click(s+d,1.2),thud(s+d,1.2,120,cab)) for d in(0,.045,.09)];[thud(PIN[0]+.44+i*.12,.7,170,cab) for i in range(3)]
click(DAS[0]+.42,1.);boom(DAS[0]+.42,1.2,42,2.);clus(DAS[0]+.44,.10,2.2,277)
[hb(END[0]+.1+i*.45,.7+.08*i) for i in range(4)];rise(END[1],1.9,.17)
[tick(BLK[0]+.06+i*.36,.55,i%2) for i in range(3)]          # black: three ticks, then nothing
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g,v=rm,.05,.78
    if k in('ag4','ag5','ag6'):a=.35*a+1.*bp(a,300,3600);a/=abs(a).max();v=.84 if k!='ag6' else .9
    elif k[:2]=='ag':a=.7*a+.5*bp(a,300,3600)
    elif k[:2]=='le':g=.16;I=hall
    else:a=a+.15*bp(a,90,210)
    a/=abs(a).max();put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.55*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx*np.where(t<BLK[0],1,np.where(t<DUR,1,1));cut=int(BLK[0]*R);tail=np.zeros_like(bed)
# hard cut to black: only the ticks survive
import copy
bed[:,cut:]=0;fx[:]=0;[tick(BLK[0]+.06+i*.36,.6,i%2) for i in range(3)];bed+=fx
bed*=(1-.55*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.01,(DUR-t)/.05)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
