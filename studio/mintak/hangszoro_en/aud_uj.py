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

_bo=boom;boom=lambda s,g,*a:_bo(s,g*.5,*a)
_cl=clus;clus=lambda s,g,*a:_cl(s,g*.7,*a)
Q=[(SC[i][1],SC[i][2]) for i in range(len(SC))]
HK,KA,MA,GU,WE,CH,PH,SO,RA,BE,DV,NE,LO,CL,PU,BL,PE,HO,RE,VQ,DN,NM,SH_,ST,KQ,SM,GN,EN_,BK=Q
P=[(0,.55),(GU[0],.6),(GU[0]+.6,1.),(SO[0],1.),(DV[1],1.1),(LO[0],.5),(CL[1],1.3),(BL[0]+.4,.5),(HO[0],1.),(RE[1],.25),(VQ[1],.15),(DN[1],.9),(NM[1],.35),(SH_[1],.25),(KQ[1],1.4),(SM[0],1.5),(GN[1],1.2),(EN_[0],.9),(EN_[1]-.02,.9),(EN_[1]+.02,0),(DUR,0)]
g=seg(P)
for c in(0,1):bed[c]+=(sum(a*np.sin(2*pi*f*(1+.003*c)*t+1.4*np.sin(2*pi*q*t+c)) for f,a,q in((41.2,.11,.07),(61.7,.07,.06),(82.4,.05,.1),(123.5,.02,.05),(174.6,.012,.08),(185,.012,.11)))).astype(np.float32)*g*.8
# glass chime of the speaker: soft, round, one note for each person; the guest's note does not fit
def chime(k,s,g,d=1.9):
    u=T_(d);f=st_(k);x=np.exp(-u*2.6)*np.sin(2*pi*f*u)+.35*np.exp(-u*5)*np.sin(2*pi*f*2.0*u+.3)+.12*np.exp(-u*9)*np.sin(2*pi*f*5.4*u);put(fx,wet(x*np.minimum(1,u*120),hall,.5),s,g)
# slow lullaby in three, with a fourth voice that joins late
mel=[-5,2,7,-5,3,7,-7,0,8,-5,2,6]
def lull(s,e,rt,g,j=0,off=0,ghost=0):
    while s<e-.1:
        chime(mel[j%12]+off,s,g*(1.2 if j%3==0 else .8),1.6)
        if ghost and j%3==2:chime(mel[j%12]+off-13,s+rt*.5,g*ghost,1.4)
        s+=rt;j+=1
lull(.05,KA[0]-.2,.46,.055);[chime(k,T[q]+.02,.09) for k,q in((-5,'sp1'),(-1,'sp2'))];chime(-6,T['sp3']+.05,.12,2.6);chime(-18,T['sp3']+D['sp3'][0]*.4,.12,2.6);boom(T['sp3']+D['sp3'][0]*.45,.8)
lull(WE[0]+.1,SO[0],.46,.05,0,-5);lull(SO[0],LO[0]-.5,.46,.055,3,-5,.8)
rm2=lambda d,a,b:bp(N(int(d*R)),a,b)*np.hanning(int(d*R))
whoosh(PH[0],.25,.1);[click(T['a3']+D['a3'][0]*.3+i*.09,.25) for i in range(2)];boom(T['a4'],.5)
# the four saved commands
for q in(SO,RA,BE,DV):beep(740,.05,q[0]+.03,.05);beep(988,.07,q[0]+.10,.05)
click(SO[0]+.35,.4);put(fx,wet(creak(.8,3),rm,.4),SO[0]+1.1,.05)
gate=seg([(0,0),(RA[0]-.02,0),(RA[0]+.15,1),(RA[1]-.05,1),(RA[1]+.4,0),(DUR,0)]);bed+=(.05*bp(N(n),900,6500)*(.8+.2*np.sin(2*pi*.7*t))*gate+.03*bp(N(n),200,600)*gate).astype(np.float32);put(fx,wet(creak(1.1,7),rm,.4),RA[0]+.35,.12)
put(fx,wet(rm2(1.4,400,3000),cab,.2),BE[0]+.1,.05)
u=T_(DV[1]-DV[0]+.2);f=62-18*u/u[-1];m=sum(np.sin(2*pi*np.cumsum(f*h)/R)/h for h in range(1,7));put(fx,wet(lp(m,420)*np.exp(-u*.9)*np.minimum(1,u*8),hall,.3),DV[0],.14)
hb(NE[0]+.2,.5);hb(NE[0]+1.0,.6);rise(LO[0]+.05,1.2,.07);boom(T['he5']-.02,.9);chime(-18,T['he5'],.10)
# clack, clack, clack
w=(CL[1]-CL[0])/3
for i in range(3):s=CL[0]+i*w+.09;click(s,1.5);thud(s+.01,1.5,150-22*i,rm);thud(s+.07,.7,90-10*i,hall);put(fx,wet(np.exp(-T_(.5)*9)*np.sin(2*pi*(1900-260*i)*T_(.5)),hall,.5),s,.05)
[step(PU[0]+.02+i*.17,.55,0) for i in range(4)];k=T['a6']+D['a6'][0]*.42;[(thud(k+i*.16,.8,135,rm),click(k+i*.16+.03,.5)) for i in range(5)]
# doorbell: two tones
s=T['a7']+D['a7'][0]*.55
for f_,o in((659.3,0),(523.3,.42)):u=T_(1.8);put(fx,wet((np.exp(-u*2.6)*np.sin(2*pi*f_*u)+.4*np.exp(-u*4)*np.sin(2*pi*f_*2.76*u)+.2*np.exp(-u*9)*np.sin(2*pi*f_*5.4*u))*np.minimum(1,u*300),hall,.35),s+o,.10)
hb(BL[0]+.9,.5);boom(PE[0],.7);clus(PE[0]+.02,.05,2.,220);cello(-27,PE[0],HO[1]-PE[0],.05);cello(-21,HO[0],HO[1]-HO[0],.045)
k=T['a9']+D['a9'][0]*.5;chime(-6,k,.09,2.4);chime(-5,k+.06,.07,2.4);rise(k,.8,.06)
chime(-6,DN[0],.07);chime(-5,DN[0]+.05,.05);boom(NM[0],1.2,38);clus(NM[0]+.02,.10,1.8,247)
rise(T['sp6']+D['sp6'][0],1.2,.05);put(fx,wet(rm2(.12,2500,7000),rm,.4),SH_[0]+.9,.1);[hb(SH_[0]+.2+i*.75,.45) for i in range(3)]
click(T['a11']+.36,.8);boom(T['a11']+.38,.5);[(step(T['a11']+.62+i*.34,.55,0),put(fx,wet(creak(.25,11+i),hall,.4),T['a11']+.64+i*.34,.05)) for i in range(3)]
clus(KQ[0]+.05,.05,1.8,277);boom(SM[0],1.);cello(-26,SM[0],SM[1]-SM[0]+.6,.06);cello(-20,SM[0],SM[1]-SM[0]+.6,.055)
rise(GN[0]+.02,1.2,.09);boom(GN[0],1.,36);boom(E['ma3']+.02,1.1,34,2.4);chime(-6,EN_[0]+.02,.12,2.4);chime(-18,EN_[0]+.02,.12,2.4)
[hb(EN_[0]+.35+i*.6,.5) for i in range(2)]
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g,v=rm,.05,.78
    if k[:2]=='sp':
        u=np.arange(len(a))/R;q=np.interp(np.arange(len(a))-R*(.007+.0015*np.sin(2*pi*.9*u)),np.arange(len(a)),a);a=.55*a+.5*bp(a,350,5200)+.3*q;v=.84 if k in('sp4','sp5','sp6') else .78
    elif k=='he3':I,g,v=rm,.04,.95
    elif k[:2]=='he':I,g,v=hall,.16,.86
    elif k=='ma1':a=.35*a+bp(a,220,3400);I,g=cab,.25
    elif k=='ma2':I,g,v=hall,.34,.72
    elif k=='ma3':m=resample_poly(a,107,100)[:len(a)];a=a+.40*np.pad(m,(0,max(0,len(a)-len(m))))[:len(a)];I,g,v=cab,.25,.9
    else:a=a+.12*bp(a,90,210)
    a=a/abs(a).max();put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_b=(bed*.8+.9*fx)*(1-.68*env);print({k:round(10*np.log10(float((vo[0][int(s*R):int(E[k]*R)]**2).mean())/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
fx*=np.where(t<BK[0],1,np.maximum(0,1-(t-BK[0])/.4));bed=_b+vo;bed*=np.minimum(1,np.minimum(t/.01,(DUR-t)/.05)).astype(np.float32);bed=np.tanh(bed*1.2);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
