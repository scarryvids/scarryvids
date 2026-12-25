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
g0=[(0,.8),(S1['B'],.5),(S1['D'],.6),(S0['E'],1.1),(S1['E'],1.2),(S0['F'],.6),(S1['F'],1.),(S0['G'],.35),(S1['H'],1.2),(S0['I'],.5),(S1['I'],1.),(S0['J'],.5),(S1['K'],.7),(S1['L'],1.6),(S0['M'],.4),(S1['N'],1.1),(S0['P'],.8),(S1['P'],1.3),(S0['Q'],.35),(S0['R'],.6),(E['d1'],1.),(E['d1']+.4,1.6),(DUR,1.3)]
rn_=[(0,.35),(S0['B']-.02,.35),(S0['B'],1.),(S1['B'],1.),(S0['C'],.35),(S0['E']-.02,.35),(S0['E'],1.6),(S1['E'],1.6),(S0['F'],.35),(S0['I'],.5),(S0['J'],.6),(S0['J']+.3,1.3),(S1['L'],1.3),(S0['M'],.5),(S1['O'],.45),(S0['P'],1.3),(S1['Q'],1.3),(S0['R'],.35),(DUR,.35)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.6*np.sin(2*pi*q*t+c)) for f,a,q in((49,.10,.09),(73.4,.06,.07),(98,.05,.13),(116.5,.035,.05),(174.6,.02,.09)))
    w=hp(lp(N(n),6500),700)*(.9+.1*np.sin(2*pi*.3*t+c))
    drp=np.zeros(n);ix=r.integers(0,n,int(DUR*45));drp[ix]=r.uniform(.3,1,len(ix));drp=bp(drp,900,4500)
    bed[c]=d*seg(g0)+(w*.028+drp*.5)*seg(rn_)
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
def pluck(f,d=2.2):
    m=int(d*R);p=int(R/f);y=np.zeros(m);y[:p]=lp(r.standard_normal(p*3),2600)[p:2*p];a=np.zeros(p+2);a[0]=1;a[p]=-.4975;a[p+1]=-.4975
    from scipy.signal import lfilter
    x=lfilter([1],a,y);return x/abs(x).max()*np.minimum(1,(d-T_(d))/.3)
def harp(s0,end,rt,g,pat,tr=-14):
    i=0;s=s0
    while s<end:
        k=pat[i%len(pat)]
        if k is not None:put(fx,wet(pluck(st(k+tr)),hall,.35),s,g*(1 if i%5==0 else .7))
        s+=rt;i+=1
P1=[0,7,12,15,14,0,7,12,10,7];P2=[-4,3,8,12,11,-4,3,8,7,3];P3=[0,None,13,12,None]
harp(.02,S1['B']-.1,.31,.15,P1);harp(S0['C'],S1['D']-.1,.31,.14,P2);harp(S0['E']+.1,S1['E']-.2,.31,.17,P1,-14);harp(S0['F'],S1['F']-.3,.62,.14,P3);harp(S0['J']+.4,S1['K'],.45,.13,P2);harp(S0['M'],T['n14']-.1,.62,.14,P3);harp(T['n15']+.1,S1['O'],.31,.13,P2);harp(S0['P'],S1['P']-.5,.31,.15,P1);harp(E['d1']+.5,DUR-.5,.31,.16,P1)
def thunder(s,g):u=T_(2.6);put(fx,wet(lp(N(len(u)),190)*np.exp(-u*1.5)*np.minimum(1,u*18)*(1+.5*np.sin(2*pi*7*u))*3,hall,.5),s,g)
def breath(s,d,g):u=T_(d);put(fx,wet(bp(N(len(u)),350,1500)*np.sin(pi*u/d)**2,cab,.2),s,g)
def scratch(s,g):
    for i in range(3):u=T_(.16);put(fx,wet(bp(N(len(u)),1300,5200)*np.sin(pi*u/.16)*(.35+.65*(np.sin(2*pi*(75+9*i)*u)>.2)),rm,.4),s+i*.2,g)
def growl(s,d,g):
    u=T_(d);f=62+8*np.sin(2*pi*1.7*u)+3*np.sin(2*pi*11*u);ph=np.cumsum(f)/R*2*pi;x=sum(np.sin(k*ph)/k**.6 for k in range(1,16))*(.6+.4*np.sin(2*pi*27*u))
    x=bp(x,120,1500)+.5*bp(N(len(u)),300,1800)*(.5+.5*np.sin(2*pi*27*u));put(fx,wet(x/abs(x).max()*np.sin(pi*np.minimum(1,u/d*1.05).clip(0,1))**.4,rm,.25),s,g)
def whine(s,g,f=900,d=.45):u=T_(d);put(fx,wet(np.sin(2*pi*(f*u+130*np.sin(pi*u/d)*d/pi))*np.sin(pi*u/d)**1.5,rm,.4),s,g)
boom(.0,.6);clus(.05,.10,1.8,311)
for q in(.7,2.0,8.6,9.7,22.6):breath(q,.9,.16)
paper(S0['B']+.05,.2);paper(S0['B']+.8,.1)
for q in(.15,1.25):click(S0['C']+q,.25);bell(S0['C']+q,.03,3)
clus(T['n4']+1.3,.10,1.3,330);thunder(S0['E']+.45,.55);thunder(S0['E']+2.6,.6);clus(S0['E']+1.5,.13,2.,370)
paper(S0['F'],.25);clus(T['n7']+D['n7'][0]*.45,.09,2.,294);rise(S1['F'],1.8,.12)
s=S0['G']
while s<T['n8']+1.3:hb(s,.35);s+=.8
x=T['n8']+.6;clus(x,.18,1.6,349);boom(x,.6);x=T['n8']+1.5;clus(x,.22,1.4,440);boom(x,.7);whoosh(x-.2,.4,.12)
scratch(S0['I']+.12,.5);thud(S0['I']+.5,.3);scratch(S0['I']+1.5,.45);scratch(S0['I']+2.1,.5);whine(S0['I']+2.7,.07);thunder(S0['I']+1.2,.4)
put(fx,wet(creak(.6,5),rm,.5),S0['J']+.02,.2);thud(S0['J']+.05,.35)
whine(T['n10']+.95,.08);whine(S0['J']+2.2,.06,820)
growl(S0['K']+1.6,S0['L']-S0['K']-1.4,.14);growl(T['n12']+.15,1.65,.34);boom(T['n12']+.2,.9);rise(T['n12']+.2,.9,.16)
paper(S0['M']+1.2,.25);paper(S0['M']+2.6,.18);x=T['n15']-.55;paper(x,.35);paper(x+.25,.35);boom(T['n15'],.9);clus(T['n15'],.24,2.2,330)
x=T['n16']+1.5;whoosh(x-.2,.5,.15);boom(x+.1,.6)
thunder(T['n17']+1.9,.75);rise(T['n17']+2.,1.4,.14);clus(T['n17']+2.0,.18,2.2,415)
s=S0['Q']
while s<S0['R']:hb(s,.4);s+=.7
put(fx,wet(creak(.3,8),rm,.4),S0['R']+.4,.12);breath(S0['R']+.45,.5,.2)
x=E['d1']+.2;boom(x,1.);clus(x,.28,2.4,440);thunder(x,.6);growl(x+.6,1.7,.13)
rise(DUR-.05,1.2,.18)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=(hall,.22,.8) if k=='d1' else (rm,.12,.68)
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.08))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
