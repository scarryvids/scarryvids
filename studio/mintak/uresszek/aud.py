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

FALL=T['n9']-.17
g0=[(0,.35),(S0['E'],.6),(S0['F'],.35),(S0['G'],.6),(E['n7'],1.1),(S0['H'],.6),(FALL-.1,1.3),(FALL,.25),(S0['J'],.6),(T['n11'],1.6),(S1['J'],1.4),(S0['K'],.9),(S0['L'],.7),(S0['M'],.35),(S0['Nn'],.3),(S0['O'],.1),(DUR,.12)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.2*np.sin(2*pi*q*t+c)) for f,a,q in((58.3,.10,.09),(73.4,.06,.07),(110,.045,.05),(174.6,.02,.08)))
    w=bp(N(n),250,900)*(.6+.4*np.sin(2*pi*.17*t+c))*.075*seg([(0,.05),(S0['J'],.1),(S0['J']+1,.5),(S0['K'],1),(S0['M'],.9),(S0['Nn'],.6),(S0['O'],1.1),(S1['O'],.7),(S0['P']+.2,.04),(DUR,.04)])
    bed[c]=d*seg(g0)+w
# waltz: plucked bass and chords, glassy celesta tune
def pl(f,d=1.1,b=.5):u=T_(d);return np.exp(-u*5)*(np.sin(2*pi*f*u)+b*np.exp(-u*6)*np.sin(4*pi*f*u)+.25*np.exp(-u*12)*np.sin(6*pi*f*u))*np.minimum(1,u*300)
def cel(f,d=2.):u=T_(d);return np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.25*np.exp(-u*4)*np.sin(2*pi*4*f*u)+.1*np.exp(-u*12)*np.sin(2*pi*6.7*f*u))
def pad(ch,s,d,g):
    u=T_(d);x=sum(np.sin(2*pi*st(k)*u*(1+q*.003)+.5*np.sin(2*pi*4.5*u)) for k in ch for q in(-1,1));put(fx,wet(x*np.sin(pi*u/d)**.6,hall,.4),s,g)
MIN=[[-7,-4,0],[-2,1,5],[-9,-5,-2],[-4,0,3],[-11,-7,-4],[-2,1,5],[-5,-1,2],[-5,-1,2]]
MM=[(12,0),(8,2),(13,0),(12,1.5),(10,2),(10,0),(7,2),(8,0),(5,2),(8,0),(13,1.5),(10,2),(8,0),(7,1),(5,2),(4,0),(7,1.5),(11,0)]
MB=[0,0,1,1,1,2,2,3,3,4,4,4,5,5,5,6,6,7]
MAJ=[[-4,0,3],[-9,-5,-2],[-7,-4,0],[-11,-7,-4],[-4,0,3],[-9,-5,-2],[-4,0,3],[-4,0,3]]
MJ=[(12,0),(15,2),(14,0),(10,1.5),(7,2),(12,0),(8,2),(5,0),(8,1),(13,2),(12,0),(8,1),(12,2),(10,0),(7,1),(10,2),(8,0),(8,1),(15,0)]
JB=[0,0,1,1,1,2,2,3,3,3,4,4,4,5,5,5,6,6,7]
def waltz(s0,end,bt,ch,ml,mb,g,det=0):
    b=0
    while s0+b*3*bt<end:
        q=s0+b*3*bt;c=ch[b%8];dt=1-det*b
        pad(c,q,min(3.4*bt,max(.3,end-q+.2)),g*.09)
        for j,(kk,gg) in enumerate((([c[0]-24],.95),(c,.3),(c,.3))):
            if q+j*bt<end:
                for z in kk:put(fx,wet(pl(st(z)*dt,1.3,.6),rm,.35),q+j*bt,g*gg)
        for (k,bb),m in zip(ml,mb):
            if m==b%8 and q+bb*bt<end:put(fx,wet(cel(st(k)*dt),hall,.4),q+bb*bt,g*.62)
        b+=1
waltz(.1,S0['F'],.50,MIN,MM,MB,.105);waltz(S0['F']+.1,S0['H']-.1,.56,MIN,MM,MB,.075,.004);waltz(S0['H'],FALL-.2,.50,MIN,MM,MB,.09,.006)
waltz(S0['M']+.5,S0['Nn'],.62,MIN[3:],MM,MB,.05);waltz(S0['O']+.2,S1['O']-.2,.56,MAJ,MJ,JB,.065);waltz(S0['P']+.05,DUR-.5,.50,MAJ,MJ,JB,.11)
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
# fire crackle and clock while the room is warm
q=r.uniform(0,FALL,170)
for s in list(q)+list(r.uniform(S0['P'],DUR,25)):u=T_(.02);put(fx,bp(N(len(u)),1200,7000)*np.exp(-u*260),s,.07*r.uniform(.3,1))
s=S0['F']
while s<FALL:knock(s,.045,900);s+=.5
clink(.02,.16);clink(1.15,.10,2400);clink(2.3,.08,2500);whoosh(.3,.9,.05);boom(S0['A2']+.1,.35);clus(E['n2']-.45,.10,1.6,311)
B0=T['n3']+D['n3'][0]*.36
clink(S0['B']+.25,.12);clink(S0['B']+1.85,.10);whoosh(B0-.15,.5,.14);clink(B0+.75,.24,2300,hall);clink(B0+2.35,.18,2300,hall)
def gulp(s,g,I):
    for i in range(3):u=T_(.12);put(fx,wet(np.sin(2*pi*(170*u+520*u*u))*np.hanning(len(u)),I,.4),s+i*.27,g)
gulp(T['n4']+.7,.22,rm);gulp(T['n4']+D['n4'][0]*.55+.15,.26,hall);clus(T['n4']+D['n4'][0]*.55,.08,2.,294);clink(S1['C']-.35,.12,1900,hall)
for a_ in(0,.38):knock(E['n5']+.12+a_,.55);knock(E['n6']+.12+a_,.62,120,hall);clink(E['n6']+.13+a_,.08,2100,hall);boom(E['n6']+.12+a_,.28,50,.8)
clus(E['n7']-.6,.15,1.9,277);boom(E['n7']-.55,.4)
whoosh(E['n8']-1.4,1.5,.12);rise(S1['H'],1.6,.08)
clink(FALL,.4,1700,hall);clink(FALL+.14,.22,1950,hall);clink(FALL+.24,.14,2100,hall)
rise(S0['J']+1.3,1.5,.16);clus(S0['J']+1.2,.14,2.4,330);boom(T['n11']-.1,.85);clus(T['n11']-.1,.24,2.4,349)
s=S0['J']+.8
while s<S0['K']+2:hb(s,.33);s+=.86
whoosh(S0['K'],.7,.18);boom(S0['K']+.1,.5);put(fx,wet(creak(1.5,3),hall,.6),T['n12']+2.7,.09)
put(fx,wet(creak(1.1,8),hall,.6),S0['L']+.2,.07);boom(T['n13']+.9,.35);[put(fx,wet(cel(st(k)),hall,.6),T['n13']+3.2+i*.7,.05) for i,k in enumerate((8,7,3,0))]
for i,k in enumerate((-4,3,8,12,15,20)):put(fx,wet(cel(st(k),3.),hall,.8),S0['M']+.1+i*.11,.05)
clink(S0['Nn']+1.1,.16,1300);u=T_(.6);put(fx,wet(bp(N(len(u)),400,3000)*np.exp(-u*7)*np.minimum(1,u*25),rm,.3),E['n14']+.12,.16);[put(fx,wet(cel(st(k),3.),hall,.8),E['n14']+.25+i*.09,.05) for i,k in enumerate((8,12,15,20))]
for i in range(4):u=T_(3.);put(fx,wet(np.exp(-u*1.6)*sum(a*np.sin(2*pi*233*q*u) for q,a in((.5,.5),(1,1),(1.19,.5),(1.5,.35),(2.,.4),(2.66,.2))),hall,.9),S0['O']+.3+i*1.45,.035)
clink(S0['P']+1.5,.2,1800);clink(S0['P']+.5,.08,2000);clus(T['n17']+D['n17'][0]*.45,.07,1.8,349);boom(T['n17']+D['n17'][0]*.45,.35)
clink(E['a3']+1.1,.2,2300,hall);boom(E['a3']+.2,.3)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.10,.68
    if k in('a2','a3'):I,g=hall,.20
    if k=='m1':a=lp(a,1500);a/=abs(a).max();I,g,v=hall,.6,.36
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.35))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
