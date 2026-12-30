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



P=[(0,1.),(T['a2'],.5),(T['a3'],.9),(T['a4'],.7),(T['a5'],1.1),(E['a6'],1.3),(T['a7'],.9),(T['a8'],1.1),(T['a9'],.7),(E['wa'],1.),(T['b1'],1.3),(T['b2'],1.4),(T['wb'],1.2),(DUR,1.6)]
g=seg(P)
for c in(0,1):bed[c]+=lp(N(n),420)*.012*g*(1+.4*np.sin(2*pi*.13*t+c));bed[c]+=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.4*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.07),(82.4,.07,.06),(110,.045,.11),(130.8,.03,.05),(164.8,.02,.09),(233,.010,.13))).astype(np.float32)*g*.7
def pluck(k,s,g_,d=1.1):u=T_(d);f=st_(k);x=(np.sin(2*pi*f*u)+.5*np.exp(-u*9)*np.sin(2*pi*f*2.98*u)+.25*np.exp(-u*22)*np.sin(2*pi*f*5.9*u))*np.exp(-u*4.6)*np.minimum(1,u*500);put(fx,wet(x,hall,.30),s,g_)
# the tune is one note longer in every bar, like the town
TU=[0,3,7,8,7,3,2,-1,0,3,8,11,12,8,7,2]
def tune(s,e,step,g_,n0=2,tr=-9,det=0):
    m=n0
    while s<e:
        cello(TU[0]+tr-24,s,step*m+.35,g_*.5)
        for i in range(m):
            if s>=e:break
            pluck(TU[i%16]+tr+det*np.sin(i*1.7),s,g_);s+=step
        s+=step;m=min(m+1,12)
tune(T['a2']-.35,T['a5']-.7,.25,.085)
tune(T['a8']+.1,E['a9']+.2,.27,.075,3,-9)
tune(T['wa'],E['wa']+1.3,.31,.07,3,-9,.22)
def rumble(s,d,g_):u=T_(d);put(fx,lp(N(len(u)),120)*4*np.minimum(1,np.minimum(u/.02,(d-u)/.3))+.25*bp(N(len(u)),300,1800)*(N(len(u))>1.6),s,g_)
def step(s,g_):thud(s,g_,75);u=T_(.12);put(fx,bp(N(len(u)),900,4200)*np.exp(-u*32),s+.02,g_*.35)
def rip(s,d,g_):u=T_(d);put(fx,wet(bp(N(len(u)),1500,7500)*(.3+.7*(np.sin(2*pi*95*u)>0))*np.minimum(1,u*60),rm,.2),s,g_)
def ring(s,g_):   # telephone: marimba figure and the buzz of the case
    for i,k in enumerate((12,16,19,16,24)):
        u=T_(.3);f=st_(k-5);put(fx,wet((np.sin(2*pi*f*u)+.4*np.sin(2*pi*4*f*u)*np.exp(-u*30))*np.exp(-u*13),rm,.3),s+i*.11,g_)
    u=T_(.55);put(fx,wet(np.tanh(3*np.sin(2*pi*155*u))*np.minimum(1,np.minimum(u/.02,(.55-u)/.03)),rm,.2),s,g_*.4)
rumble(0,1.35,.55);boom(.0,.55,45);thud(1.15,1.2,60);boom(1.15,.7,38);bell(3,1.18,.16);bell(10,1.26,.12);click(1.25,.5)
[thud(.1+i*.17,.35,140+20*(i%3)) for i in range(6)]
s,e=S_('S_hill');whoosh(s,.35,.16);thud(s+.45,.7,120);bell(12,s+.48,.12)
s,e=S_('S_post');[step(s+.1+i*.45,.35) for i in range(3)]
s,e=S_('S_split');k=T['a2']+D['a2'][0]*.70;thud(k-.1,.6,100);bell(8,k-.05,.10)
s,e=S_('S_new');cello(-21,s,2.2,.05);cello(-15,s+.4,1.9,.035)
s,e=S_('S_win');k=T['a3']+D['a3'][0]*.62;[click(k+i*.07,.5) for i in range(4)];clus(k+.15,.055,1.8,262);[hb(k+.5+i*.7,.45) for i in range(2)]
s,e=S_('S_rule');k=T['a4']+D['a4'][0]*.62;[(rip(k+o,.15,.34),thud(k+o+.13,.5,130)) for o in(0,.2)]
s,e=S_('S_letter');rise(s+.1,.8,.10);rip(s,.16,.40);[paper(s+.08+i*.12,.30) for i in range(3)];boom(s+.3,.5)
s,e=S_('S_name');paper(s,.34);boom(E['a6']-.05,.8);clus(E['a6']+.05,.09,2.0,233);[hb(E['a6']+.1+i*.62,.5) for i in range(2)]
s,e=S_('S_knock');k=T['a7']+.05;[thud(k+.07+i/3.4,.6,165,hall) for i in range(3)];[hb(E['a7']+.25+i*.6,.4) for i in range(2)]
s,e=S_('S_open');put(fx,wet(creak(.9,4),hall,.6),s+.02,.30);whoosh(s+.1,.9,.08)
s,e=S_('S_robe');bell(7,s,.09);bell(12,s+.14,.07);put(fx,bp(N(int(.9*R)),3000,8000)*np.hanning(int(.9*R)),s,.012)
s,e=S_('S_smile');rbell(6,s+.05,.12);clus(s+.25,.06,2.0,277);cello(-27,s,e-s,.06)
s,e=S_('S_soup');put(fx,wet(creak(.6,9),rm,.5),s+.30,.34);thud(s+.9,.5,95);[hb(s+.2+i*.75,.45) for i in range(2)]
s,e=S_('S_step');step(s+.05,.4);k=T['b1']+D['b1'][0]*.30;ring(k,.17);ring(k+.9,.20)
s,e=S_('S_phone');ring(s+.05,.17);ring(s+.95,.17);boom(E['b2']+.05,.7);clus(E['b2']+.1,.08,2.2,247)
s,e=S_('S_look');[hb(s+.15+i*.52,.7) for i in range(4)];ring(s+.8,.10);click(e-.12,.8);cello(-28,s,e-s+.3,.06);cello(-27,s+.3,e-s,.045)
s,e=S_('S_ear');rise(E['wb']+.2,2.0,.10);[hb(s+.1+i*.48,.55) for i in range(5)];k=s+.7;u=T_(1.4);put(fx,bp(N(len(u)),500,2500)*np.hanning(len(u)),k,.05)
s,e=S_('S_end');boom(s,1.1,36);thud(s,1.0,60,hall);clus(s+.05,.13,2.4,196);pluck(-9,s+.5,.10);pluck(-6,s+.95,.10);pluck(-2,s+1.4,.10);pluck(-1,s+1.85,.12,1.5)
# voices
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,65);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;a=a+.15*bp(a,90,210);a/=abs(a).max();I,g,v=rm,.06,.76
    if k=='wb':a=bp(a,300,3600);a=np.tanh(a/abs(a).max()*1.8)*.85;I,g,v=cab,.25,.70
    if k=='wa':I,g=hall,.14
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_v={k:float((vo[0][int(s*R):int(E[k]*R)]**2).mean()) for k,s in T.items()};_b=(bed*.8+.9*fx*.8)*(1-.62*env);print({k:round(10*np.log10(_v[k]/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed*=.8;bed+=.9*fx;bed*=(1-.62*env);bed+=vo;bed*=np.minimum(1,np.minimum(t/.05,(DUR-t)/.25)).astype(np.float32);np.tanh(bed*1.2,out=bed);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
