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


at=lambda k,f=0:T[k]+D[k][0]*f
KL=E['n12']-.02
g0=[(0,.5),(S0['D'],.3),(S0['E'],.6),(S0['F'],.35),(S0['G'],.7),(S0['I'],1.),(S0['J'],.7),(S0['K'],.9),(S0['L'],.9),(S1['L'],1.5),(S0['M'],.8),(S0['N'],.4),(KL-.05,.7),(KL+.02,.05),(S1['P'],.05),(S0['Q'],.05),(S0['R'],1.),(S1['R'],1.3),(S0['S'],.7),(DUR,.6)]
OUT={'A':1,'B':.35,'C':1,'D':.3,'E':1,'F':.3,'G':1.1,'H':1,'I':.9,'J':.3,'K':.4,'L':.35,'M':.25,'N':.25,'O':.2,'P':.42,'Q':0,'R':1.1,'S':.12}
P=[]
for k in S0:P+=[(S0[k]+.06,OUT[k]),(S1[k]-.02,OUT[k])]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.3*np.sin(2*pi*q*t+c)) for f,a,q in((49,.11,.09),(73.4,.06,.07),(98,.045,.05),(155.6,.018,.11)))
    x=N(n);o=seg(P);w=(bp(x,900,7000)*.045*o**1.5+bp(x,200,900)*.075*o)*(1+.18*np.sin(2*pi*.13*t+c))
    bed[c]=d*seg(g0)+w
# waltz: plucked bass and chords, glassy celesta tune
def pl(f,d=1.1,b=.5):u=T_(d);return np.exp(-u*5)*(np.sin(2*pi*f*u)+b*np.exp(-u*6)*np.sin(4*pi*f*u)+.25*np.exp(-u*12)*np.sin(6*pi*f*u))*np.minimum(1,u*300)
def cel(f,d=2.):u=T_(d);return np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.25*np.exp(-u*4)*np.sin(2*pi*4*f*u)+.1*np.exp(-u*12)*np.sin(2*pi*6.7*f*u))
def pad(ch,s,d,g):
    u=T_(d);x=sum(np.sin(2*pi*st(k)*u*(1+q*.003)+.5*np.sin(2*pi*4.5*u)) for k in ch for q in(-1,1));put(fx,wet(x*np.sin(pi*u/d)**.6,hall,.4),s,g)

def arp(s0,end,bt,seq,g,tr=0,f=cel):
    i=0
    while s0+i*bt<end:
        k=seq[i%len(seq)]
        if k is not None:put(fx,wet(f(st(k+tr),1.6),hall,.45),s0+i*bt,g*(1 if i%4==0 else .72))
        i+=1
Q1=[-9,-2,3,-2,-6,-2,3,-2,-9,-1,3,-1,-6,-1,2,-1]
def low(s0,end,bt,seq,g):
    i=0
    while s0+i*bt<end:
        put(fx,wet(pl(st(seq[i%len(seq)]-24),1.5,.9),rm,.3),s0+i*bt,g);i+=1
ba=.30
arp(.1,S0['E'],ba,Q1,.042);low(.1,S0['E'],ba*8,[3,3,2,-1],.16)
for i,ch in enumerate(([-9,-2,3],[-9,-1,3],[-9,-2,3],[-10,-1,2],[-9,-2,3])):
    q=.1+i*ba*16
    if q<S0['E']:pad(ch,q,min(ba*17,S0['E']-q+.3),.012)
arp(S0['F']+.1,S1['F'],ba,Q1,.03);arp(S0['H'],S0['I']+.4,ba*.9,Q1,.036,1);low(S0['H'],S0['I']+.4,ba*3.6,[3,3,4,4],.17)
arp(S0['L'],at('n11',.75),ba*.8,Q1,.036,2);arp(S0['M']+.1,S0['N'],ba*.8,Q1,.03,2)
# lullaby while they hold hands
for i,(k,l) in enumerate(((3,.5),(7,.5),(10,1.),(8,.5),(7,.5),(3,1.2))):put(fx,wet(cel(st(k),2.6),hall,.7),T['b3']-.1+sum((.5,.5,1.,.5,.5,1.2)[:i])*.8,.075)
pad([-9,-5,-2],T['b3']-.2,S1['N']-T['b3']+.3,.020)
# morning
for i,k in enumerate((3,10,7,15,12,10,7,10)):
    if S0['Q']+.1+i*.36<at('n14',.4):put(fx,wet(cel(st(k),2.2),hall,.5),S0['Q']+.1+i*.36,.055)
pad([-9,-5,-2,3],S0['Q'],at('n14',.42)-S0['Q'],.014)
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

def thunder(s,g,near=1):
    u=T_(3.6);x=lp(N(len(u)),170)*np.exp(-u*1.1)*(1+.7*np.sin(2*pi*2.3*u+1)*np.exp(-u*.5))*3+near*bp(N(len(u)),300,5000)*np.exp(-u*11)*.9;put(fx,wet(x*np.minimum(1,u*200),hall,.4),s,g)
def step(s,g):
    boom(s,g,44,1.1);u=T_(.5);put(fx,wet(bp(N(len(u)),500,5200)*np.exp(-u*13)*np.minimum(1,u*60),rm,.4),s+.02,g*.42)
def buzz(s,d,g):u=T_(d);put(fx,bp(np.sign(np.sin(2*pi*43*u+2*np.sin(2*pi*3*u)))*(.5+.5*np.sin(2*pi*1.7*u)),250,2400)*np.sin(pi*u/d)**.5,s,g)
thunder(.0,.20,.5);boom(.05,.5);clus(T['n2']+.5,.07,1.8,311)
step(S0['B']+.5,.30);step(S0['B']+1.5,.26);thunder(S0['B']+1.15,.16,.2)
whoosh(S0['C']+.3,1.9,.10);put(fx,wet(creak(1.3,3),hall,.6),S0['C']+1.9,.06)
click(S0['D']+.9,.4);buzz(S0['D']+1.2,2.,.018);buzz(S0['F']+.3,2.6,.02);buzz(S0['M']+.2,2.8,.032)
a_=at('n5',.62);thunder(S0['E']+.1,.26);thunder(a_-.12,.42)
for o in(0,.22,.44,.66,.88):click(a_+o,.4);boom(a_+o,.22,60,.5)
click(a_+1.15,.25);thunder(S0['F']+1.6,.10,0)
for i in range(6):
    s=S0['G']+.42*1.5+(i*.75)
    if s<S1['G']-.1:step(s-(0 if i%2 else .0),.62)
q=S0['H']+.3
while q<S0['I']+.3:step(q,.36);q+=.806
step(S0['I']+.45,.6);rise(S1['I'],1.4,.10);put(fx,wet(creak(1.5,8),hall,.6),T['n9']+.4,.09)
s=S0['I']+1
while s<S1['L']:hb(s,.26);s+=.82
e_=at('n10',.45)
for x in(.12,.5,.88):knock(e_+x,.6,420);clink(e_+x,.14,2900,rm)
thunder(S0['K']+.05,.12,0);slide(S0['L']+.2,1.1,.05);rise(at('n11',.8),1.6,.16);clus(at('n11',.8),.24,2.6,349);boom(at('n11',.8),.8)
clus(S0['N']+.05,.07,1.5,294);put(fx,wet(bp(N(int(.4*R)),700,5000)*np.exp(-T_(.4)*6),rm,.3),T['b3']+.05,.05)
click(KL,.95);boom(KL+.03,.5,50,.8)
step(at('n13',0)+1.2,.40);step(at('n13',0)+2.05,.27);step(at('n13',0)+2.95,.17);step(at('n13',0)+3.8,.09);thunder(S0['P'],.09,0)
r2=np.random.default_rng(6)
for i in range(14):
    s=S0['Q']+r2.uniform(0,S1['Q']-S0['Q']-.4);f=r2.uniform(2500,4200);u=T_(.09)
    for j in range(3):put(fx,wet(np.sin(2*pi*(f*u+4000*u*u*(-1)**j))*np.hanning(len(u)),hall,.3),s+j*.11,.018)
clus(at('n14',.40),.16,2.4,330);boom(at('n14',.40),.6)
thunder(S0['R'],.42);thunder(S0['R']+.75,.30);thunder(S0['R']+2.3,.22);clus(S0['R']+.05,.16,2.6,277)
def scrt(s,d,g):u=T_(d);put(fx,wet(bp(N(len(u)),1700,5200)*np.sin(pi*u/d)*(.55+.45*np.sin(2*pi*47*u)),rm,.3),s,g)
i=0;s=S0['R']+.35
while s<S0['R']+2.9 and s<S1['R']-.2:scrt(s,.17,.11);s+=.235
s=S0['S']+.4
while s<T['n17']:hb(s,.24);s+=.95
rise(T['n17']-.02,1.5,.12);buzz(S0['S']+.2,3.,.016)
for x in(.45,.75):knock(E['n17']+x,.75,420);clink(E['n17']+x,.16,2900,rm)
clus(E['n17']+.45,.12,2.,349);boom(E['n17']+.75,.5);arp(E['n17']+1.0,DUR-.2,ba,Q1,.045)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.10,.68
    if k in('n16','n17','n15'):I,g=hall,.16
    if k[0] in 'bk':v=.72
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.35))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
