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
HO,KE,CO,TW,PR,B1,B2,B3,ST,HE,LO,IN,CL,RG,EN_=Q
D_=lambda k:D[k][0]
def church(s,g,d=4.5,f=196.):   # big bronze bell
    u=T_(d);x=sum(a*np.exp(-u*q)*np.sin(2*pi*f*m*u+i) for i,(m,a,q) in enumerate(((.5,.55,.7),(1,.8,1.1),(1.19,.6,1.5),(1.5,.35,2.),(2.0,.75,2.4),(2.51,.3,3.4),(3.01,.28,4.4),(4.17,.16,7.),(5.4,.1,11.))))
    x+=.5*np.exp(-u*90)*bp(N(len(u)),700,6000);put(fx,wet(x*np.minimum(1,u*900)/2.2,hall,.30),s,g)
def tick(s,g=.5):click(s,g);thud(s+.01,.25*g,300,rm)
def snore(s,g,d=1.5,stop=0):
    """in: rattle that rises; out: soft whistle"""
    u=T_(d*.5);e=np.sin(pi*u/(d*.5))**.8;rat=np.clip(np.sin(2*pi*(27*u+5*u*u)),0,1)**2;x=(1.6*bp(N(len(u)),90,520)+.45*bp(N(len(u)),500,1500))*rat*e;put(fx,wet(x,hall,.45),s,g)
    if not stop:u=T_(d*.42);e=np.sin(pi*u/(d*.42));x=.35*bp(N(len(u)),500,1900)*e+.07*np.sin(2*pi*(560*u-90*u*u))*e;put(fx,wet(x,hall,.5),s+d*.54,g*.8)
def pizz(k,s,g):u=T_(1.1);f=st_(k);x=sum(np.exp(-u*(4.2+1.5*h))*np.sin(2*pi*f*h*u)/h**1.1 for h in range(1,7))*np.minimum(1,u*500);put(fx,wet(x,hall,.25),s,g)
def choir(ks,s,d,g):   # soft "ooh" chord
    u=T_(d);x=sum(np.sin(2*pi*st_(k)*(1+.003*v)*u+.35*np.sin(2*pi*(4.7+.3*v)*u+v)+v)+.35*np.sin(4*pi*st_(k)*u+v) for k in ks for v in(-1,0,1))/len(ks)/3;put(fx,wet(x*np.minimum(1,np.minimum(u/.5,(d-u)/.5)),hall,.6),s,g)
qt=IN[1]-.25   # the moment the snoring stops
g=seg([(0,.5),(TW[0],.55),(TW[1],1.),(PR[0],.8),(ST[0],.8),(HE[0],1.),(LO[1],1.1),(CL[0]-.05,.25),(CL[1],.15),(RG[0],.6),(EN_[0],1.2),(DUR,1.2)])
for c in(0,1):bed[c]+=(sum(a*np.sin(2*np.pi*f*(1+.003*c)*t+1.4*np.sin(2*np.pi*q*t+c)) for f,a,q in((49,.12,.07),(73.4,.07,.06),(98,.05,.1),(146.8,.02,.05),(207.6,.011,.08)))).astype(np.float32)*g*.8
wd=seg([(0,1),(PR[1],1.3),(B1[0]-.03,1),(B1[0],.15),(B3[1],.2),(ST[0],.7),(CL[0]-.05,.8),(CL[0],.25),(RG[0],.8),(DUR,.8)])
for c in(0,1):bed[c]+=(.034*bp(N(n),220,900)*(.55+.45*np.sin(2*np.pi*(.19+.02*c)*t+c))*wd).astype(np.float32)
# music: slow lullaby on plucked bass and voices
def lull(s,e,g,rt=.36,off=0):
    m=[-26,-19,-14,-11,-14,-19];m2=[-30,-18,-14,-11,-14,-18];j=0
    while s<e-.1:pizz((m,m,m2,m2)[(j//6)%4][j%6]+off,s,g*(1.2 if j%6==0 else .8));s+=rt;j+=1
lull(.05,TW[0]+D_('a3')*.5-.1,.085);lull(PR[0]+.05,B3[0]-.05,.085,.30);lull(ST[0]+.05,HE[0]+.1,.08,.30,1)
choir((-14,-11,-7),HO[1]*.55,3.6,.045);choir((-14,-10,-5),PR[0],3.4,.045);choir((-13,-10,-6),ST[0],3.2,.04)
for i,h in enumerate((0.,.62,1.24)):church(h,(.55,.42,.42)[i],3.5);tick(h+.03,.6)
church(CO[0]+.28,.40,3.);tick(CO[0]+.31,.7)
k=TW[0]+.05+0;church(k,.34,2.5);k=T['a3']+D_('a3')*.50;church(k,.75,4.2,185.);tick(k+.05,1.);boom(k,1.3);clus(k+.05,.10,2.4,233);[hb(k+1.0+i*.6,.5) for i in range(2)]
w=PR[1]-PR[0]
for i in range(7):s=PR[0]+.05+i*w*.62/7;u=T_(.24);put(fx,wet(bp(N(len(u)),700,4200)*np.exp(-((u-.08)/.05)**2)*(.4+.6*(r.random(len(u))>.5)),cab,.15),s,.20)
for s in(B1[0],B2[0],B3[0]):whoosh(s-.10,.28,.12)
snore(B1[0]+.15,.05,1.2);snore(B2[0]+.1,.05,1.0);boom(B3[0]+.05,.6)
[step(ST[0]+.05+i*.36,.55,0) for i in range(6)]
s=HE[0]-.10
while s<qt-.9:snore(s,.42 if s<IN[0]-.3 else .60);s+=1.5
snore(IN[1]-1.0,.55,1.5,1)
boom(LO[0],.7);cello(-29,LO[0],LO[1]-LO[0]+.3,.06);boom(IN[0],1.2);clus(IN[0]+.03,.13,2.2,220);choir((-15,-14,-8),IN[0],IN[1]-IN[0],.05)
[hb(CL[0]+.25+i*.8,.55) for i in range(3)];rise(RG[0]+.05,1.0,.05)
k=T['a9']+D_('a9')*.62;church(k,.85,3.2,185.);tick(k+.05,1.1);boom(k,.8)
o=T['a9b']+.30;clus(o,.10,2.5,247);put(fx,wet(creak(.8,5),hall,.4),o+.30,.20);e=E['a9b'];boom(e+.05,1.5,36,2.2);cello(-28,e,1.8,.08);cello(-22,e,1.8,.06);church(e+.05,.5,3.,98.);rise(DUR-.02,1.3,.08)
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,70);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g_=(rm,.06) if k not in('a7','a7b','a8') else (rm,.10)
    a=a+.12*bp(a,90,260);a=a/abs(a).max();put(vo,wet(a,I,g_),s,.82);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_b=(bed*.8+.9*fx)*(1-.60*env);print({k:round(10*np.log10(float((vo[0][int(s*R):int(E[k]*R)]**2).mean())/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed=_b+vo;bed*=np.minimum(1,np.minimum((t+.003)/.004,(DUR-t)/.10)).astype(np.float32);bed=np.tanh(bed*1.2);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
