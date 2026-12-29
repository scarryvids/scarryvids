import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from seq import VO as T,EN as E,DUR,S0,S1,D
R=44100;n=int(DUR*R);t=np.arange(n)/R;r=np.random.default_rng(1);pi=np.pi
def flt(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=R,output='sos'),x)
bp=lambda x,a,b:flt(x,'band',[a,b]);lp=lambda x,f:flt(x,'low',f);hp=lambda x,f:flt(x,'high',f);N=lambda m:r.standard_normal(m);T_=lambda d:np.arange(int(d*R))/R
def ir(d,s,cut):
    q=np.random.default_rng(s);m=int(d*1.6*R);x=np.stack([lp(q.standard_normal(m),cut) for _ in(0,1)])*np.exp(-np.arange(m)/R*6.9/d);return x/np.sqrt((x**2).sum(1,keepdims=True))
def wet(x,I,g):return np.stack([np.pad(x,(0,I.shape[1]-1))+g*fftconvolve(x,I[c]) for c in(0,1)])
bed=np.zeros((2,n));fx=np.zeros((2,n));vo=np.zeros((2,n))
def put(b,x,s,g=1.):
    if x.ndim==1:x=np.stack([x,x])
    i=int(s*R);x=x[:,:max(0,n-i)];b[:,i:i+x.shape[1]]+=g*x
hall,cab,rm=ir(1.6,3,3500),ir(.3,4,4500),ir(.5,5,4500)
G=lambda p:np.interp(t,*zip(*p))

def seg(pts):return np.interp(t,*zip(*pts))
def box(f,g=1,d=1.8):
    u=T_(d);return g*np.exp(-u*3.2)*(np.sin(2*pi*f*u)+.35*np.exp(-u*5)*np.sin(2*pi*f*2.76*u)+.12*np.exp(-u*9)*np.sin(2*pi*f*5.4*u))
st=lambda k:440*2**(k/12)
st=lambda k:440*2**(k/12)

Z=lambda k,f:T[k]+D[k][0]*f
qpull=Z('n10',.36)
g0=[(0,.8),(S0['B'],.8),(S0['B']+.2,.15),(Z('n2',.6),.15),(Z('n2',.64),1.1),(S0['E'],.7),(S0['G'],1.2),(S0['K'],1.),(S1['Ll'],1.2),(S0['M']+.3,.25),(S1['N'],.25),(S0['P'],.7),(S1['P'],1.2),(S0['Q']+.2,.1),(qpull-.05,.1),(qpull+.1,1.3),(S0['S']+.1,.25),(S0['U'],.5),(S0['V'],.12),(Z('n14',.4),.12),(Z('n14',.45),1.2),(DUR,1.2)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.2*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.09),(82.4,.06,.07),(110,.04,.05),(130.8,.018,.08)))
    bed[c]=d*seg(g0)+bp(N(n),250,900)*(.6+.4*np.sin(2*pi*.17*t+c))*.022
# music box over pizzicato (4/4), F sharp minor / A major
def pl(f,d=1.1,b=.5):u=T_(d);return np.exp(-u*5)*(np.sin(2*pi*f*u)+b*np.exp(-u*6)*np.sin(4*pi*f*u)+.25*np.exp(-u*12)*np.sin(6*pi*f*u))*np.minimum(1,u*300)
def cel(f,d=2.):u=T_(d);return np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.25*np.exp(-u*4)*np.sin(2*pi*4*f*u)+.1*np.exp(-u*12)*np.sin(2*pi*6.7*f*u))
def pad(ch,s,d,g):
    u=T_(d);x=sum(np.sin(2*pi*st(k)*u*(1+q*.003)+.5*np.sin(2*pi*4.5*u)) for k in ch for q in(-1,1));put(fx,wet(x*np.sin(pi*u/d)**.6,hall,.4),s,g)


# the lullaby (own tune), hummed. bad=1: the shaggy one, always out of tune
ML=[[(0,2,3),(2,1,5)],[(0,2.8,7)],[(0,2,8),(2,1,7)],[(0,2.8,3)],[(0,2,5),(2,1,3)],[(0,2,2),(2,1,0)],[(0,2.8,-2)],[(0,2.8,0)]]
def hum(f0_,f1_,d,g,br=0):
    u=T_(d);f=f0_+(f1_-f0_)*np.minimum(1,u/.12);f=f*(1+.007*np.sin(2*pi*5.1*u)*np.minimum(1,u/.5));ph=2*pi*np.cumsum(f)/R
    x=sum(np.sin(ph*h)/h**1.7 for h in range(1,8))+br*bp(N(len(u)),500,2500)*.25;return g*x*np.minimum(1,u/.07)*np.minimum(1,(d-u)/.10)
def song(s0,end,bt,g,bad=0,octv=0,I=hall,cut=2600,start=0,am=.35):
    q0=np.random.default_rng(11);b=0;pf=None
    while s0+b*3*bt<end-.2:
        for o,dd,k in ML[(b+start)%8]:
            p=s0+(b*3+o)*bt;dl=min(dd*bt*.97,end-p)
            if bad:k=k+q0.choice([-1.3,-.6,.7,1.4,.5]);p+=q0.uniform(-.05,.09)
            if dl<.15:continue
            f=st(k+octv);x=lp(hum(pf or f,f,dl,1,.25 if bad else .5),cut);pf=f
            if bad:x=np.tanh(1.7*x)*.7
            put(fx,wet(x,I,am),p,g)
            if not bad:put(fx,wet(cel(st(k+octv+12),2.),hall,.5),p,g*.22)
        b+=1
B2=S0['B']
song(.0,.0,.4,.0)
song(B2+.05,Z('n2',.60),.36,.13,1,-24,rm,1500)
song(Z('n7',.12),S1['M']-.05,.37,.12,0,0)
song(Z('n8',.35),S1['N']-.02,.36,.20,1,-24,cab,1300)
song(S0['V']+.05,S1['V']+Z('n14',1)-S0['X']-.0,.40,.12,0,0)
song(E['n14']+1.75,DUR-.25,.42,.16,1,-24,cab,900)
pad([0,3,7,12],S0['Q'],2.0,.030);pad([-4,0,3,8],S0['Q']+.1,2.,.02)
for i,k in enumerate((3,7,12,15,19)):put(fx,wet(cel(st(k),2.4),hall,.7),S0['Q']+.1+i*.22,.06)
pad([0,3,7],S0['V'],4.2,.018)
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

def clink(s,g,f=2700,I=rm):u=T_(.7);put(fx,wet(np.exp(-u*11)*sum(np.sin(2*pi*f*q*u)/(i+1) for i,q in enumerate((1,1.51,2.33,3.1)))+.5*np.exp(-u*90)*hp(N(len(u)),3000),I,.35),s,g)
def knock(s,g,f=190,I=rm):u=T_(.3);put(fx,wet(np.exp(-u*34)*(np.sin(2*pi*f*u)+.6*np.sin(2*pi*f*1.62*u))+.7*np.exp(-u*120)*bp(N(len(u)),500,3500),I,.5),s,g)

def chime(s,ks,g,dt=.08):
    for i,k in enumerate(ks):put(fx,wet(cel(st(k),2.4),hall,.7),s+i*dt,g)
def squeak(s,g,f=1500,d=.45):u=T_(d);put(fx,wet(np.sin(2*pi*(f*u+500*u*u*(1-u))+3*np.sin(2*pi*13*u))*np.sin(pi*u/d)**.5,rm,.4),s,g)
def rumble(s,d,g):u=T_(d);x=lp(N(len(u)),90)*3+.35*bp(N(len(u)),100,600)*(np.sin(2*pi*9*u)>0);put(fx,wet(x*np.sin(pi*u/d)**.5,rm,.3),s,g)
def rattle(s,d,g):
    q=0
    while q<d:knock(s+q,g*r.uniform(.5,1),r.uniform(240,420));q+=.115
def hiss(s,d,g):u=T_(d);put(fx,wet(bp(N(len(u)),2500,9000)*np.minimum(1,u*14)*np.exp(-u*1.7)+.3*np.sin(2*pi*(420*u-60*u*u)+4*np.sin(2*pi*31*u))*np.exp(-u*2),rm,.25),s,g)
def ding(s,g,f=2093):
    u=T_(3.);put(fx,wet(np.exp(-u*2.0)*(np.sin(2*pi*f*u)+.5*np.sin(2*pi*f*2.01*u)*np.exp(-u*2)+.35*np.sin(2*pi*f*2.76*u)*np.exp(-u*4))+.4*np.exp(-u*90)*hp(N(len(u)),3000),hall,.45),s,g)
def scrib(s,d,g):
    q=0
    while q<d:paper(s+q,g*r.uniform(.5,1));q+=r.uniform(.12,.2)
def step(s,g):thud(s,g,85);knock(s,g*.25,240)
def chat(s,d,g):
    q=0
    while q<d:
        if (q%.9)<.55:click(s+q,g*r.uniform(.6,1));knock(s+q,g*.35,1500,cab)
        q+=.075
def frost(s,d,g):
    for i in range(int(d*16)):put(fx,wet(cel(r.uniform(2600,6200),.35),hall,.5),s+r.uniform(0,d),g*r.uniform(.3,1)*(.4+.6*i/(d*16)))
    u=T_(d);put(fx,bp(N(len(u)),3000,8000)*(u/d)**1.5*np.minimum(1,(d-u)/.2)*(r.random(len(u))>.6),s,g*.5)
chat(0,S1['A'],.16);boom(0,.4);clus(Z('n1',.55),.12,1.8,311);boom(Z('n1',.56),.45)
x=Z('n2',.62);boom(x,.55);clus(x,.10,1.8,294);chat(x,S1['B']-x,.24)
chat(S0['Dd'],.5,.1);clus(S0['Dd'],.08,2.4,262);put(fx,wet(creak(.8,3),rm,.5),S0['Dd']+.2,.05);whoosh(Z('h1',.5),.5,.07)
whoosh(S0['E']+.8,1.0,.10);paper(S0['E']+1.,.12)
slide(S0['Ff']+.05,1.0,.16);frost(Z('n4',.5),1.2,.05);boom(Z('n4',.52),.6);clus(Z('n4',.52),.16,2.,330)
rise(E['n5']+.12,1.6,.05)
for i in range(3):knock(E['n5']+.18+i*.36,.75,150,hall);thud(E['n5']+.18+i*.36,.40,90,hall)
boom(S0['Hh'],.4);[knock(S0['I']+x,.14,210) for x in(.5,.62,1.1,1.2)]
clus(S0['J'],.12,2.,247);boom(S0['J']+.1,.5,36);frost(S0['J']+.1,1.4,.02)
frost(S0['K']+.2,S1['K']-S0['K']-.2,.06);rise(S1['K'],2.2,.05);[hb(S0['K']+.4+i*(.8-.05*i),.28+.03*i) for i in range(6)]
boom(Z('k2',.68),.5)
rattle(S0['N']+.6,.5,.10)
chime(T['k3']-.05,(12,15,19,24),.05);thud(S1['O']-.1,.3)
for i in range(3):step(S0['P']+.05+i*.2,.12)
put(fx,wet(creak(.9,8),hall,.6),S0['P']+.5,.22);x=Z('n9',.42);rise(x+.2,1.2,.08);boom(x+.1,.7);clus(x+.1,.17,2.2,262);whoosh(x,1.,.14)
x=qpull;boom(x+.05,.7);whoosh(x,.5,.18);rumble(x+.5,S1['Q']-x-.5,.16);frost(x+.4,1.2,.05);u=T_(1.3);put(fx,wet(np.sin(2*pi*(900*u-260*u*u)+5*np.sin(2*pi*9*u))*np.sin(pi*u/1.3)*.5+bp(N(len(u)),900,4000)*np.sin(pi*u/1.3)*.5,hall,.6),x+.6,.07)
thud(S0['S']+.06,1.0,70,hall);knock(S0['S']+.06,.9,120,hall);boom(S0['S']+.06,.9,34)
for i in range(5):click(S0['S']+1.6+i*.62,.06)
put(fx,wet(creak(1.1,5),hall,.7),S0['U']+.1,.16);slide(Z('n12',.42)-.3,1.6,.15);frost(Z('n12',.42)-.2,1.6,.035);thud(E['n12']+.1,.22,95)
x=Z('n14',.42)+.25;boom(x,.8,36);clus(x,.20,2.6,247)
e=E['n14']+.25
for i,q in enumerate((.35,.8,1.25)):knock(e+q,.42-.07*i,150,hall);thud(e+q,.16,90,hall)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.10,.68
    if k[0]=='m':a=lp(a,2300);a=a/abs(a).max();I,g,v=cab,.45,.74
    if k[0]=='h':a=.8*a+.28*bp(N(len(a)),1800,7000)*np.sqrt(np.clip(lp(a*a,18),0,None));a=a/abs(a).max();I,g,v=hall,.28,.72
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.52*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.35))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
