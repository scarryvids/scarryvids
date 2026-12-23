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
g0=[(0,.7),(S1['A'],1),(S0['B'],.25),(S1['B'],.3),(S0['C'],.6),(T['n3']+1.3,1.1),(S0['D'],.5),(S0['E'],.7),(S1['E'],1.),(S0['G'],.6),(S0['G']+1.7,1.3),(S0['H'],1.1),(S1['H'],1.3),(S0['I'],.7),(S1['I'],1.2),(S1['K'],1.2),(S0['L'],.9),(S1['M'],1.1),(S0['N'],1.),(S0['P'],1.1),(S1['P']-.05,1.9),(S0['Q'],.05),(T['n16']+2.4,.3),(S0['R'],.6),(S0['S'],.8),(T['n18']+2,1.3),(S0['Z'],.5),(DUR,1.3)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.6*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.11),(65.4,.06,.07),(82.4,.05,.13),(130.8,.03,.05),(155.6,.025,.09)))
    w=bp(N(n),260,900)*(.6+.4*np.sin(2*pi*.17*t+c))*(.7+.3*np.sin(2*pi*.41*t))
    bed[c]=d*seg(g0)+w*.07*seg([(0,1),(S1['P']-.1,1.1),(S0['Q'],.12),(DUR,.25)])
def box(f,g=1,d=1.8):
    u=T_(d);return g*np.exp(-u*3.2)*(np.sin(2*pi*f*u)+.35*np.exp(-u*5)*np.sin(2*pi*f*2.76*u)+.12*np.exp(-u*9)*np.sin(2*pi*f*5.4*u))
st=lambda k:440*2**(k/12)
mA=[0,3,7,8,7,3,2,-1,0,3,8,7];mB=[7,8,3,2,0,-1,0]
def tune(s0,rt,g,m,det=0,end=1e9,tr=12):
    for i,k in enumerate(m):
        if s0+i*rt<end:put(fx,wet(box(st(k+tr)*(1-det*i)),hall,.45),s0+i*rt,g)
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
def crunch(s,g,d=.22):
    u=T_(d);x=bp(N(len(u)),500,4500)*(r.random(len(u))>.55)*np.sin(pi*u/d)**.7;put(fx,wet(x,cab,.2),s,g)
def rollsnow(s,d,g):
    u=T_(d);x=bp(N(len(u)),150,1400)*np.sin(pi*u/d)**.6*(.55+.45*np.sin(2*pi*3.1*u)**2);put(fx,wet(lp(x,1500),cab,.3),s,g)
def bell(s,g,k):
    u=T_(1.6);f=st(k+24);put(fx,wet(np.exp(-u*4)*(np.sin(2*pi*f*u)+.4*np.sin(2*pi*f*2.41*u)*np.exp(-u*5)),hall,.5),s,g)
# wintry music box in minor, warm in the evening, major in spring
tune(.1,.40,.075,mA,0,S1['A'],12);mj=[0,4,7,12,11,7,9,5,4,7,2,4,0,4,7]
tune(S0['B']+.05,.30,.075,mj,0,S1['B']-.1);tune(S0['C']+.2,.6,.055,mB,.004,S1['C']);tune(S0['D']+.1,.55,.045,mA,.004,S1['D'])
tune(S0['F']+.1,.7,.05,mB,.006,S1['G']-.8);tune(S0['H']+.3,.95,.045,mA,.008,S1['H']);tune(S0['J']+.1,.66,.05,mA,.004,S1['K']);tune(S0['L']+.1,.8,.045,mB,.008,S1['M']);tune(S0['N']+.1,.62,.05,mA,.006,S1['O'])
tune(S0['Q']+.1,.34,.075,mj,0,T['n16']+2.5);tune(S0['R'],.5,.055,mj[:8],.008,S1['S'],12);tune(S0['Z']+.1,.45,.07,mA[:9],.002)
u=T_(.8);put(fx,wet(creak(.7,2),rm,.5),.05,.14);boom(.75,.55);clus(.75,.13,1.8,311)
whoosh(T['n1']+1.6,1.6,.06);boom(T['n1']+2.2,.5)
for i in range(5):crunch(S0['B']+.1+i*.52,.13)
for i in range(4):bell(S0['B']+.2+i*.5,.03,[0,7,4,12][i])
x=S0['C']+1.3;whoosh(x-.3,.7,.12);boom(x+.2,.7);clus(x+.2,.2,1.6,349)
put(fx,wet(creak(.9,5),rm,.5),S0['E']+.35,.20)
for i in range(3):put(fx,wet(creak(.28,8+i),rm,.4),S0['E']+1.55+i*.4,.10)
clus(S0['E']+1.6,.13,1.8,330);rise(S1['F'],1.5,.10)
x=S0['G']+1.55;whoosh(x-.05,.4,.12);clus(x+.2,.2,1.4,392);boom(x+.2,.55)
q=S0['H']+.1
while q<S1['H']-.6:rollsnow(q,1.5,.30);q+=1.75
s=S0['H']+.2
while s<S1['H']-.4:hb(s,.28);s+=.95
for i in range(3):
    q=S0['I']+.95+i*.28;thud(q,.45,95);crunch(q,.25);clus(q,.10,.9,330+40*i)
whoosh(T['n9']+1.75,.4,.12);boom(S0['J']+.05,.4);boom(T['n9']+1.95,.4);boom(S0['K']+.1,.45);clus(T['n10']+1.2,.14,1.6,415)
def drip(s,g):u=T_(.12);put(fx,wet(np.sin(2*pi*(900*u+2600*u*u))*np.exp(-u*32),hall,.6),s,g)
for i in range(6):drip(S0['L']+.25+i*.43,.10)
clus(T['n11']+.9,.12,1.6,294)
s=S0['M']+.2
while s<S1['O']-.3:hb(s,.36);s+=.85
drip(S0['M']+1.9,.12);drip(S0['M']+3.,.12)
rollsnow(S0['N']+.05,1.4,.22);rollsnow(S0['N']+1.45,1.4,.22)
thud(S0['O']+.38,.6,80);crunch(S0['O']+.36,.35);u=T_(.5);slide(S0['O']+.9,.5,.10);clus(S0['O']+1.35,.14,1.2,349)
x=T['n15']+1.15;rise(x+.2,1.4,.16);whoosh(x,.45,.2);boom(x+.35,.9);clus(x+.35,.26,1.8,440);put(fx,wet(creak(.6,9),rm,.5),x+.4,.2);rise(S1['P'],1.0,.32);boom(S1['P']-.04,.8,44,1.2)
for i in range(18):
    s=S0['Q']+.1+r.uniform(0,S1['S']-S0['Q']);f=r.uniform(2600,4200);u=T_(.11)
    for j in range(r.integers(2,5)):put(fx,np.sin(2*pi*(f*u+900*np.sin(2*pi*9*u)/57))*np.hanning(len(u)),s+j*.14,.018 if s<S0['S'] else .008)
clus(T['n16']+2.7,.09,1.6,330)
x=S0['S']+T['n18']-S0['S']+1.2;put(fx,wet(creak(1.,12),rm,.6),x,.22);boom(x+.9,.7);clus(x+.9,.18,1.8,370)
s=E['c1']
while s<DUR-.5:hb(s,.4);s+=.75
rise(DUR-.03,1.5,.28)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.12,.68
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.08))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
