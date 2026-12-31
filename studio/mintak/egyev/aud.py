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
g0=[(0,.7),(S1['A'],.4),(S0['Cb'],.5),(S0['D'],.2),(S0['E'],.9),(S1['Eb'],1.),(S0['Fb'],.7),(S0['Fc'],.5),(S1['Fc'],0),(S1['G'],0),(S0['H']+.1,.9),(S0['I'],1.),(S0['J'],1.4),(DUR,1.5)]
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


# a warm waltz in D: plucked bass, two soft chords, celesta tune; Dm when the rule comes
def acc(f,d):
    u=T_(d);v=1+.006*np.sin(2*pi*5.5*u);x=sum(np.sin(2*pi*f*q*u*v+.2*q)/q**1.1 for q in(1,2,3,4,5,6))+sum(np.sin(2*pi*f*1.006*q*u)/q**1.3 for q in(1,2,3));return x*np.minimum(1,u*35)*np.minimum(1,(d-u)*18)/3
CHD=[(-19,(-7,-3,2)),(-24,(-8,-5,0)),(-22,(-10,-7,-3)),(-26,(-7,-2,2))]
TUN=[[(0,9),(1,5),(2,9)],[(0,12),(2,10)],[(0,9),(1,7),(2,5)],[(0,2),(2,5)],[(0,9),(1,12),(2,17)],[(0,16),(2,12)],[(0,14),(1,12),(2,9)],[(0,10)]]
def waltz(a,b,g,bt,mel=1,inst='cel',mn=0,tr=0,s8=0):
    i=0
    while a+i*3*bt<b-.1:
        B,ch=CHD[i%4];s=a+i*3*bt
        def P(x,o,gg):
            if s+o<b-.12:put(fx,x,s+o,gg)
        P(wet(pl(st(B+tr),.9,.6),rm,.3),0,g*1.1)
        for q in(1,2):
            for k in ch:P(wet(pl(st(k+tr-mn*(k%12 in(9,4))),.45,.3),rm,.3),q*bt,g*.32)
        if mel:
            for o_,k in TUN[(i+s8)%8]:
                k=k+tr-mn*(k%12 in(9,4,2))
                if inst=='cel':P(wet(cel(st(k+12),1.6),hall,.5),o_*bt,g*.42*mel)
                else:P(wet(acc(st(k),bt*(1.7 if o_!=1 else .9)),rm,.3),o_*bt,g*.42*mel);P(wet(acc(st(k+4),bt*.9),rm,.3),o_*bt,g*.18*mel)
        i+=1
waltz(0,S1['Cb']-1.1,.16,.36,1);waltz(S0['D'],S1['Db'],.13,.44,1,tr=-2,s8=4)
def tick(s,g,f=2300):click(s,g);put(fx,wet(np.exp(-T_(.09)*70)*np.sin(2*pi*f*T_(.09)),rm,.4),s,g*.6)
def bong(s,g):
    u=T_(3.5);x=sum(a*np.exp(-u*d)*np.sin(2*pi*f*u) for f,a,d in((147,1,1.1),(294,.7,1.5),(349,.5,1.9),(440,.35,2.4),(588,.3,3),(790,.18,4)));put(fx,wet(x+.3*np.exp(-u*60)*bp(N(len(u)),400,3000),hall,.4),s,g)
def fire(s,g,pan=0):
    u=T_(.45);put(fx,bp(N(len(u)),1200,5000)*np.sin(pi*u/.45)*.4,s-.45,g*.4);u=T_(1.2);put(fx,wet(lp(np.exp(-u*7)*(1.3*np.sin(2*pi*62*u)+N(len(u))),1100),hall,.5),s,g)
    for i in range(14):click(s+.25+r.uniform(0,.7),g*.35*r.uniform(.3,1))
# hook: a huge hand sets a box down
boom(0,.55,46);rise(.95,.95,.05);thud(.95,.9,62,hall);boom(.95,.9,38);whoosh(1.35,1.1,.16);chime(2.02,(14,17,21,26),.12);clink(2.05,.12)
chime(S0['B']+.05,(17,21,26,29),.10,.06);chime(T['n3a']+.94,(14,21,26,33),.15,.05)
b=T['n3b']+.45;boom(b,.55,44);creak_=creak(.7,5);put(fx,wet(creak_,rm,.4),S0['Cb']+.02,.16)
for i in range(16):put(fx,bp(N(700),800,3500)*np.hanning(700),S0['Cb']+.5+i*.09,.05)
put(fx,wet(cel(st(5),2.4),hall,.8),b+.35,.10);put(fx,wet(cel(st(4),2.6),hall,.8),b+.85,.10)
paper(T['g1']-.05,.05)
boom(S0['E'],.8,40);clus(S0['E']+.02,.09,1.6,220);knock(S0['E']+.47,.7,140);knock(S0['E']+.60,.7,120)
clus(S0['Eb']+.3,.10,1.9,247);[thud(S0['Eb']+.35+i*.06,.16,200) for i in range(5)];boom(S0['Eb'],.4,38)
q=S0['F'];i=0
while q<S1['Fb']-.05:tick(q,.30 if i%2==0 else .24,(2300,1800)[i%2]);q+=.5 if q<S0['Fb'] else .4;i+=1
[hb(S0['Fb']+.05+i*.62,.34) for i in range(4)];pad([-19,-12,-7],S0['F'],3.,.03);pad([-20,-12,-6],S0['Fb'],2.4,.032)
x=S0['Fb'];[put(fx,wet(cel(st(26+k),1.2),hall,.7),x+.3+i*.16,.045) for i,k in enumerate((0,3,1,4,2,5,3,6,4))]
chime(x+1.92,(14,17,21,24,29),.09,.07);boom(x+2.6,.4,42);clus(x+2.6,.07,1.3,262)
for i in range(3):bong(S0["Fc"]+i*.95,.15)
for a in(.1,.65,1.2,1.7):fire(S0['Fc']+a+.05,.30)
rise(S0['Fc']+1.6,1.5,.05);pad([-7,-3,2,9],S0['Fc']+.8,2.2,.045);chime(S0['Fc']+1.6,(21,26,29,33),.13,.06)
# dance until the first knock
KN=[S0['H']+.2+D['n8'][0]+x for x in(.10,.42,.74,1.30,1.55,1.80)]
waltz(S0['G'],S0['H']+.12,.20,.24,1,'acc',tr=2)
for i in range(int(4.9/.72)):step(S0['G']+i*.72,.30);[knock(S0['G']+i*.72+q,.16,900) for q in(.24,.48)]
u=T_(.5);put(fx,wet(acc(st(-3),.5)*np.exp(-u*5)*1.0,rm,.3),S0['H']+.1,.10)
for i,x in enumerate(KN):thud(x,1.0,95);knock(x,1.2,150,hall)
clus(KN[3],.09,1.6,208)
put(fx,wet(creak(1.1,7),hall,.6),S0['I']+.0,.36);u=T_(5);w=bp(N(len(u)),250,1100)*(.6+.4*np.sin(2*pi*.35*u))*np.sin(pi*u/5)**.4;put(fx,wet(w,hall,.3),S0['I']+.1,.10);put(fx,wet(w[::-1],hall,.3),S0['Ib'],.10)
boom(S0['I']+.55,.8,36);clus(S0['I']+.6,.12,2.6,233);boom(S0['Ib'],.55,40);[clink(S0['Ib']+.3+i*.33,.05,1500) for i in range(5)]
boom(S0['J'],.7,38);rise(T['v1'],1.4,.06);x=E['v1']+.15;boom(x,1.,34);clus(x,.13,2.4,220)
for i,k in enumerate((9,5,9,12)):put(fx,wet(cel(st(k+12-(k==9)),2.4),hall,.7),x+.25+i*.42,.12)
env=np.zeros(n)
def voice(k):
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a=a/abs(a).max();a*=.21/np.sqrt((a[abs(a)>.02]**2).mean());return .95*np.tanh(a/.95)
for k,s in T.items():
    a=voice(k);I,g,v=rm,.10,.70
    if k[0]=='v':
        g,v=.16,.80
        for q,d,z in(('x2',.03,.26),('x3',.09,.22)):
            b_=lp(voice(q),2600);b_=resample_poly(b_,len(a)//100,len(b_)//100);put(vo,wet(b_,hall,.6),s+d,z)
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);q=(bed*.8+fx*.9);q=.42*np.tanh(q/.42);m=q*(1-.45*env)+vo*1.15;m*=np.minimum(1,np.minimum(t/.004,(DUR-t)/.3))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
