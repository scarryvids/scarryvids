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
Q=E['n9']-.32
g0=[(0,1.),(E['n2']-.3,1.),(S0['D'],.35),(S0['E'],.35),(S0['E']+.3,1.2),(S0['F'],.5),(S0['G'],.4),(S0['G']+.3,1.2),(S1['G'],.9),(S0['H'],.9),(S1['H'],1.4),(S0['I']+.1,.5),(Q-.1,.4),(Q+.05,0),(S0['K'],0),(S0['K']+.3,.25),(E['n10']+.2,.3),(S0['L'],.2),(S0['M'],1.4),(DUR,1.4)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.2*np.sin(2*pi*q*t+c)) for f,a,q in((49,.10,.09),(73.4,.06,.07),(98,.04,.05),(116.5,.018,.08)))
    bed[c]=d*seg(g0)+bp(N(n),250,900)*(.6+.4*np.sin(2*pi*.17*t+c))*.016*np.clip(seg(g0)*3,0,1)
# music box over pizzicato (4/4), F sharp minor / A major
def pl(f,d=1.1,b=.5):u=T_(d);return np.exp(-u*5)*(np.sin(2*pi*f*u)+b*np.exp(-u*6)*np.sin(4*pi*f*u)+.25*np.exp(-u*12)*np.sin(6*pi*f*u))*np.minimum(1,u*300)
def cel(f,d=2.):u=T_(d);return np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.25*np.exp(-u*4)*np.sin(2*pi*4*f*u)+.1*np.exp(-u*12)*np.sin(2*pi*6.7*f*u))
def pad(ch,s,d,g):
    u=T_(d);x=sum(np.sin(2*pi*st(k)*u*(1+q*.003)+.5*np.sin(2*pi*4.5*u)) for k in ch for q in(-1,1));put(fx,wet(x*np.sin(pi*u/d)**.6,hall,.4),s,g)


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

# tiptoe tune: plucked bass and a crooked little celesta, G minor
BT=.268
BAS=[-14,-7,-11,-7,-14,-7,-10,-6];MEL=[(0,5),(1,8),(2,10),(3.5,9),(5,8),(6,5),(8,4),(9,5),(10,-2),(13,1),(14,4)]
def tip(s0,e0,g,cb=1,tr=0,bt=BT):
    i=0
    while s0+i*bt<e0-.1:
        if i%2==0:put(fx,wet(pl(st(BAS[(i//2)%8]+tr-12),.7,.6),rm,.3),s0+i*bt,g)
        else:put(fx,wet(pl(st(BAS[(i//2)%8]+tr+3),.4,.3),rm,.3),s0+i*bt,g*.35)
        i+=1
    if cb:
        b=0
        while s0+b*bt<e0:
            for o,k in MEL:
                if s0+(b+o)*bt<e0-.15:put(fx,wet(cel(st(k+tr+12),1.4),hall,.5),s0+(b+o)*bt,g*.42*cb)
            b+=16
tip(0,E['n2']-.25,.17);tip(S0['Ca'],S1['Cc']-.2,.16,.6,0);tip(S0['D'],S1['Db']-.1,.15,1,5);tip(S0['F'],S1['Fb']-.05,.15,1,5,.25);tip(S0['H'],S1['H'],.16,0,1,.2)
pad([-2,2,5,10],S0['K']+.15,2.2,.026)
def lf(k,j=0,p=1.,drive=0,cut=None):
    a,_=sf.read(f'nev/{k}{j}.wav');a=a/abs(a).max()
    if p!=1:a=resample_poly(a,1000,int(1000*p))
    if cut:a=lp(a,cut)
    if drive:a=np.tanh(a*drive)
    return a/abs(a).max()
def beast(s,g,I,big=1,cut=3000):
    """the one who laughs back: three throats, one breath late"""
    for j,(k,p,d,q) in enumerate((('hill',1.,0,1.),('hill',.72,.05,.8),('gate',.62,.10,.5))):put(fx,wet(lf(k,j%2,p*(1 if big else 1.35),1.6,cut),I,.75 if I is hall else .4),s+d,g*q)
# opening: a dry rattle of teeth, a boom under the rule
boom(0,.8,44);clus(0,.10,1.6,233);chat(.1,S1['A']-.3,.10);boom(Z('n1',.68),.6);beast(E['n2']-.02,.42,hall)
boom(E['n2']-.05,.7,38);whoosh(E['n2']-.45,.6,.12)
for k,f in(('Ca',46),('Cb',42),('Cc',38)):boom(S0[k],.62,f);knock(S0[k],.35,150)
clus(S0['Cc']+.3,.09,1.8,262);chat(S0['Cc']+.2,1.6,.10)
b=E['n4a']+.12;u=T_(b-S0['D']-.25);put(fx,wet(np.sin(2*pi*(260*u+70*u*u)+3*np.sin(2*pi*11*u))*(u/u[-1])**1.2,rm,.2),S0['D']+.2,.05);knock(b,.55,620,rm);click(b,.4)
slide(S0['D']+.5,1.7,.10)
put(fx,wet(lf('soma',0),rm,.25),T['n4b']+.36,.0);x=E['n4b']+.02;put(vo,wet(lf('soma',0),rm,.15),x,.60);put(vo,wet(lf('soma',1),rm,.15),x+.62,.5)
boom(S0['E']+.25,.95,38);clus(S0['E']+.3,.13,2.4,247);rumble(S0['E']+.8,1.4,.12);beast(E['n5']+.02,.62,hall,1,2200)
thud(S0['F']+.2,.4,140);squeak(T['n6b']+.3,.09,900,.5);squeak(T['n6b']+.85,.08,1100,.4)
x=E['n6b'];put(vo,wet(lf('panna',0),rm,.15),x,.6);put(vo,wet(lf('panna',1),rm,.15),x+.62,.5)
boom(S0['G']+.25,1.0,36);clus(S0['G']+.3,.13,2.2,233);put(fx,wet(creak(1.5,3),hall,.7),S0['G']+1.0,.30);thud(E['n7']+.5,.5,90,hall);beast(E['n7']+.62,.60,rm,0,3400)
put(vo,wet(lf('inh',0,.75),rm,.2),S0['H']+.25,.35);put(vo,wet(lf('inh',1,.8),rm,.2),E['n8']-.05,.5);rise(S1['H'],2.6,.09);[hb(S0['H']+.3+i*.42,.22+.03*i) for i in range(6)]
thud(S0['I']+.02,.35,80)
put(vo,wet(lf('sigh',0,.8),rm,.2),E['n10']+.02,.35);slide(E['n10']+.15,.85,.20)
boom(S0['L'],.4,40);hb(S0['L']+.4,.3);hb(S0['L']+1.1,.35);x=S0['L']+.15+D['n11'][0]*.42;boom(x,.5,36);chat(x,1.2,.08)
for j,o in enumerate((0,.62)):put(vo,wet(lf('bed',j%2,.9,1.3,3200),cab,.5),E['n11']+.08+o,.55-.05*j);put(fx,wet(lf('gate',j%2,.8,1.4,2200),cab,.5),E['n11']+.12+o,.30)
boom(S0['M'],1.,34);clus(S0['M']+.05,.15,3.2,220);x=E['m2']+.12;boom(x,.6,40)
for i,k in enumerate((5,8,10,9)):put(fx,wet(cel(st(k+12),2.2),hall,.6),x+i*BT,.10)
put(fx,wet(cel(st(4+12),2.2),hall,.6),x+1.35,.10);chat(x+.3,1.9,.10)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.10,.68
    if k[0]=='m':a=lp(a,3600);b_=resample_poly(a,1000,800)[:len(a)];a=a+.55*np.pad(b_,(0,len(a)-len(b_)))+.0;a=a/abs(a).max();I,g,v=cab,.5,.80
    if k[0]=='h':a=.8*a+.28*bp(N(len(a)),1800,7000)*np.sqrt(np.clip(lp(a*a,18),0,None));a=a/abs(a).max();I,g,v=hall,.28,.72
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.52*env)+vo;m*=1-.97*np.clip(np.minimum((t-Q-.03)/.05,(S0['K']+.05-t)/.08),0,1)*(t>E['n9']);m*=np.minimum(1,np.minimum(t/.01,(DUR-t)/.3))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
