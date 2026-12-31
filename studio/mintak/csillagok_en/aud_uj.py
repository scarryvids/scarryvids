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
D_=lambda k:D[k][0]
def pizz(k,s,g):u=T_(1.1);f=st_(k);x=sum(np.exp(-u*(4.2+1.5*h))*np.sin(2*pi*f*h*u)/h**1.1 for h in range(1,7))*np.minimum(1,u*500);put(fx,wet(x,hall,.25),s,g)
def choir(ks,s,d,g):   # soft "ooh" chord
    u=T_(d);x=sum(np.sin(2*pi*st_(k)*(1+.003*v)*u+.35*np.sin(2*pi*(4.7+.3*v)*u+v)+v)+.35*np.sin(4*pi*st_(k)*u+v) for k in ks for v in(-1,0,1))/len(ks)/3;put(fx,wet(x*np.minimum(1,np.minimum(u/.5,(d-u)/.5)),hall,.6),s,g)


HO,MV,TP,ST,WO,TO,DP,N1,CA,WH,CU,TH,BL=Q
def cel(k,s,g,d=1.6):   # music box: small bright tine
    u=T_(d);f=st_(k);x=np.exp(-u*3.6)*np.sin(2*pi*f*u)+.30*np.exp(-u*9)*np.sin(2*pi*f*4.02*u)+.12*np.exp(-u*40)*np.sin(2*pi*f*9.7*u);put(fx,wet(x*np.minimum(1,u*900),hall,.45),s,g)
def shim(s,g,m=9,lo=12):   # stars: quick high tines
    q=np.random.default_rng(int(s*10));[cel(lo+[0,3,7,10,12,15,19,22][q.integers(8)],s+i*.085+q.uniform(0,.03),g*q.uniform(.5,1)) for i in range(m)]
def crash(s,g):
    q=np.random.default_rng(9);u=T_(.5);put(fx,wet(bp(N(len(u)),1800,11000)*np.exp(-u*16)+.8*np.exp(-u*30)*np.sin(2*pi*170*u),rm,.4),s,g)
    for i in range(16):
        f=q.uniform(2200,6800);u=T_(.35);put(fx,wet(np.sin(2*pi*f*u)*np.exp(-u*q.uniform(14,30)),rm,.4),s+q.exponential(.13),g*q.uniform(.12,.34))
bl_=T['a7']+.18
g=seg([(0,1.),(HO[1],1.),(MV[0]+.05,.35),(MV[1],.35),(TP[1],1.),(WO[1]-.05,.8),(TO[0],.35),(DP[0]+.4,.35),(DP[0]+.6,1.1),(CU[1],1.5),(TH[1],1.7),(bl_-.12,1.5),(bl_,.05),(bl_+.42,.05),(bl_+.55,1.9),(DUR,2.)])
for c in(0,1):bed[c]+=(sum(q*np.sin(2*np.pi*f*(1+.003*c)*t+1.4*np.sin(2*np.pi*w*t+c)) for f,q,w in((41.2,.12,.07),(61.7,.07,.06),(82.4,.05,.1),(123.5,.02,.05),(174.6,.010,.08)))).astype(np.float32)*g*.8
# little waltz in e minor on a music box; feet in step under it
mel=[7,None,10,14,None,10,8,None,11,14,None,13,7,None,10,17,None,14,15,14,11,8,None,6];bas=[-17,-5,-5,-20,-8,-8]
def waltz(s,e,rt,g,off=0,b=1,j=0):
    while s<e-.08:
        m=mel[j%24]
        if m is not None:cel(m-5+off,s,g*(1.2 if j%3==0 else .85))
        if b and j%3==0:pizz(bas[(j//3)%6]-0+off,s,g*1.3)
        elif b:pizz([-5,-2][j%2]+off,s,g*.45)
        s+=rt;j+=1
waltz(.02,HO[1],.20,.13)
[step(.05+i*.40,.28,0) for i in range(7)]
whoosh(1.02,.24,.30);thud(1.24,.75,150);[click(1.26+i*.05,.10) for i in range(3)]
waltz(MV[0],MV[1]-.1,.20,.10,3,1,12);thud(MV[0]+.05,.45,90)
w=TP[1]-TP[0];cello(-29,TP[0],w+.4,.07);whoosh(TP[0]+w*.14,w*.4,.28);rise(TP[0]+w*.52,.5,.03)
shim(ST[0]+.02,.13,16,7);choir((-17,-10,-5,-1,2),ST[0],WO[1]-ST[0],.10);shim(WO[0]+.05,.10,14,12)
waltz(TO[0]+.03,TO[1],.20,.09,0,1,6)
k=DP[0]+(DP[1]-DP[0])*uj.CK;whoosh(DP[0]+.02,k-DP[0],.12);crash(k,.85);boom(k,.8)
hb(N1[0]+.02,.8);clus(N1[0]+.05,.06,1.4,330)
w=CA[1]-CA[0];[paper(CA[0]+.02+i*.09,.10) for i in range(8)];thud(CA[0]+w*.5,1.1,85);click(CA[0]+w*.5,.5)
cello(-29,WH[0],WH[1]-WH[0]+.2,.06);cel(2,WH[1]-.35,.10);cel(1,WH[1]-.18,.10)
slide(CU[0]+.04,.46,.45);[click(CU[0]+.06+i*.06,.10) for i in range(8)];cello(-28,CU[0]+.4,CU[1]-CU[0],.07)
[hb(TH[0]+.05+i*.62,.7+.12*i) for i in range(4)];w=TH[1]-TH[0];shim(TH[0]+.9,.05,5,12);click(TH[0]+w*.74,.35);choir((-17,-16,-11),TH[0]+.5,w,.05)
rise(bl_-.03,1.3,.11);shim(BL[0]+.02,.07,7,12)
click(bl_,.9);thud(bl_,.7,60)   # silence, then they open
s=bl_+.42;boom(s,1.3,34,2.4);clus(s,.12,2.2,233);q=np.random.default_rng(2)
for i in range(22):   # wet little lids
    u=T_(.05);f=q.uniform(700,1900);put(fx,wet(np.sin(2*pi*(f*u+5200*u*u))*np.exp(-u*70),rm,.3),s-.05+q.uniform(0,.38),.10)
s=bl_+.88;boom(s,1.7,30,2.6);cello(-34,s,DUR-s,.12);cello(-28,s,DUR-s,.09);cello(-27,s,DUR-s,.07);clus(s+.02,.13,2.2,196);rise(DUR-.02,.9,.07)
s=bl_+1.55
if s<DUR-.3:u=T_(.1);put(fx,wet(np.sin(2*pi*(260*u+1500*u*u))*np.exp(-u*40),hall,.4),s+.08,.30)
env=np.zeros(n,np.float32)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,70);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.22;I,g_=(rm,.05) if True else (hall,.12)
    a=a+.12*bp(a,90,260);a=a/abs(a).max();put(vo,wet(a,I,g_),s,.82);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1).astype(np.float32)
_b=(bed*.8+.9*fx)*(1-.62*env);print({k:round(10*np.log10(float((vo[0][int(s*R):int(E[k]*R)]**2).mean())/float((_b[0][int(s*R):int(E[k]*R)]**2).mean())),1) for k,s in T.items()})
bed=_b+vo;bed*=np.minimum(1,np.minimum((t+.003)/.004,(DUR-t)/.10)).astype(np.float32);bed=np.tanh(bed*1.2);bed/=abs(bed).max()/.89;sf.write('a.wav',bed.T,R)
