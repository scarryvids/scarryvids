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
g0=[(0,.9),(S0['C'],.5),(S0['Ee'],1.2),(S0['F'],1.),(S0['G'],.2),(S0['H'],.2),(S0['I'],1.),(S0['J'],.05),(S0['K'],.2),(Z('m2',0),1.1),(S0['L'],1.1),(S0['Nn'],1.3),(S0['O'],.3),(S0['Q'],.8),(S0['R'],.5),(S0['S'],.05),(S0['U'],.15),(S0['V'],.02),(S0['W'],1.),(DUR,1.3)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.2*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.09),(82.4,.06,.07),(110,.04,.05),(164.8,.018,.08)))
    w=bp(N(n),250,900)*(.6+.4*np.sin(2*pi*.17*t+c))*.05*seg([(0,.2),(S0['L']-.05,.2),(S0['L'],1.2),(S1['L'],1.1),(S0['M'],.25),(S0['W'],.8),(DUR,.9)])
    bed[c]=d*seg(g0)+w
# music box over pizzicato (4/4), F sharp minor / A major
def pl(f,d=1.1,b=.5):u=T_(d);return np.exp(-u*5)*(np.sin(2*pi*f*u)+b*np.exp(-u*6)*np.sin(4*pi*f*u)+.25*np.exp(-u*12)*np.sin(6*pi*f*u))*np.minimum(1,u*300)
def cel(f,d=2.):u=T_(d);return np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.25*np.exp(-u*4)*np.sin(2*pi*4*f*u)+.1*np.exp(-u*12)*np.sin(2*pi*6.7*f*u))
def pad(ch,s,d,g):
    u=T_(d);x=sum(np.sin(2*pi*st(k)*u*(1+q*.003)+.5*np.sin(2*pi*4.5*u)) for k in ch for q in(-1,1));put(fx,wet(x*np.sin(pi*u/d)**.6,hall,.4),s,g)

def reed(f,d,g=1):
    u=T_(d);v=1+.12*np.sin(2*pi*5.2*u);x=sum(np.sin(2*pi*f*h*q*u)/h**1.25 for h in(1,2,3,4,5) for q in(.9985,1.0015));return g*lp(x*v,2600)*np.minimum(1,u/.09)*np.minimum(1,(d-u)/.12)
# old station waltz: soft accordion melody over pizzicato
def waltz(s0,end,bt,ch,ml,g,det=0,lead=1):
    b=0
    while s0+b*3*bt<end-.15:
        q=s0+b*3*bt;c=ch[b%len(ch)];dt=1-det*b
        for j,kk in enumerate(([c[0]-24],[c[1]-12,c[2]-12],[c[1]-12,c[2]-12])):
            if q+j*bt<end:
                for z in kk:put(fx,wet(pl(st(z)*dt,.8,.35),rm,.3),q+j*bt,g*(1. if j==0 else .38))
        for o,dd,z in ml[b%len(ml)]:
            if lead and q+o*bt<end-.1:put(fx,wet(reed(st(z)*dt,min(dd*bt*.98,end-q-o*bt)),hall,.35),q+o*bt,g*.16*lead)
        b+=1
AM=[[0,3,7],[0,3,7],[5,8,12],[-5,-1,2]];MAM=[[(0,2,12),(2,1,10)],[(0,1,8),(1,2,7)],[(0,2,8),(2,1,5)],[(0,3,7)]]
CM_=[[3,7,10],[-2,2,5],[0,3,7],[-4,0,3]];MCM=[[(0,1,15),(1,1,14),(2,1,15)],[(0,2,17),(2,1,14)],[(0,2,12),(2,1,10)],[(0,3,12)]]
waltz(.02,Z('n1',.58),.33,AM,MAM,.10);waltz(S0['B'],S1['B'],.40,AM,MAM,.075,.0,.6);waltz(S0['F']+.1,S1['F'],.44,AM,MAM,.05,.004,.7)
waltz(S0['G']+.9,S1['H']-1.6,.34,CM_,MCM,.10);waltz(S0['I'],S1['I'],.36,AM,MAM,.06,.0,0);waltz(S0['J'],Z('n7',.5),.40,CM_,MCM,.095)
waltz(S0['Kb']+.2,S1['L'],.52,AM,MAM,.05,.006,.7);waltz(T['n10'],S1['P'],.38,AM,MAM,.07);waltz(Z('n12',.45),S1['S'],.42,CM_,MCM,.075);waltz(Z('n14',.0),Z('n14',.6),.36,CM_,MCM,.075);waltz(T['m3']+.75,S1['V']-.1,.42,CM_,MCM,.13);waltz(S0['W'],DUR-.3,.5,AM,MAM,.055,.006,.8)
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
boom(0,.45);ding(.03,.09);clus(Z('n1',.58),.13,1.8,311);boom(Z('n1',.60),.5)
q=S0['B']
while q<S1['F']:click(q,.05);q+=1.
thud(Z('n2',.30),.42,130);thud(Z('n2',.66),.36,170);clus(Z('n2',.68),.06,1.6,392)
boom(S0['Ee']+.05,.4);clus(E['o2']-.15,.20,2.2,233);boom(E['o2']-.1,.75,36);put(fx,wet(creak(1.0,3),hall,.6),S0['F']-.3,.13)
for i in range(6):step(S0['F']+.2+i*.42,.14+.03*i)
chime(T['l1']-.1,(12,16,19),.035);rise(Z('n4',.42),1.0,.06);chime(Z('n4',.42),(12,15,19,24,27),.06);whoosh(Z('n4',.60)-.15,.4,.08);chime(Z('n4',.86),(15,19,22,27),.06)
paper(T['o3']-.05,.3);slide(T['o3'],.5,.12);boom(Z('o3',.6),.45);clus(Z('o3',.6),.08,1.8,277);scrib(T['n5'],D['n5'][0],.16);clus(E['n5']-.1,.09,1.5,330)
chime(S0['J']+.1,(15,19,22,27),.04);boom(Z('m2',.9),.7);clus(Z('m2',.9),.17,2.4,294);rise(S0['Kb']+1.1,1.,.07)
for i in range(3):hb(S0['Kb']+.1+i*.62,.4)
paper(S0['L']+.05,.2);rise(Z('n8',.36),1.0,.07);clus(Z('n8',.38),.15,2.4,262);boom(Z('n8',.38),.7,36)
put(fx,wet(creak(1.2,8),hall,.6),T['n9']+.3,.18);thud(E['n9']+.45,.5,70,hall);boom(E['n9']+.45,.7,34)
ding(S0['O']+.10,.26);ding(S0['O']+.48,.24);whoosh(Z('n10',.6),.4,.07);chime(Z('n10',.68),(12,19),.035)
slide(T['n11']+.1,.8,.18);paper(T['n11']+.1,.2);clus(T['l3']-.2,.05,1.4,392);boom(E['l3']+.05,.45)
scrib(S0['R'],.7,.10);boom(Z('n12',.25),.5);chime(Z('n12',.75),(15,22),.04)
scrib(T['n13'],D['n13'][0]+.3,.16);chime(E['n13']+.15,(15,19,22,27,31),.05,.07);boom(E['n13']+.15,.4)
for x in(.0,.18,.36):knock(S0['U']+x*.8-.1,.0,170)
click(S0['U']+.3,.4);put(fx,wet(creak(.8,5),rm,.4),S0['U']+.35,.13)
x=Z('n14',.80)+.62;clink(x,.30,1900);clink(x+.05,.22,2900);clink(x+.13,.16,3700);thud(x,.4,150);clus(x,.05,1.6,440)
chime(S0['V']+.3,(15,19,22,27,31,34),.05,.1)
put(fx,wet(creak(1.4,3),hall,.8),S0['W']+.2,.10);boom(S0['W'],.5)
ding(S0['X']+.12,.24);ding(S0['X']+.62,.22);a_=Z('n16',.62);put(fx,wet(creak(1.3,8),hall,.7),a_,.20);rise(a_+.9,1.,.08);clus(a_+.9,.20,2.6,247);boom(a_+.9,.8,34,2.6);thud(a_+1.3,.35,170)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.10,.68
    if False:I,g,v=cab,.25,.62
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.35))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
