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
KO=[E['n8']+x for x in(.18,.52,.86)]
OP=E['n15']+.05;LID=Z('n18',1)
g0=[(0,.5),(S0['B'],.12),(S0['Ca'],.12),(Z('n3',.5),1.2),(S1['Ca'],.4),(S0['Cb'],.08),(S0['D'],.12),(S0['Ee'],.4),(S0['G'],.6),(S0['I'],.8),(S0['J'],.6),(S0['K'],.3),(S0['L'],.9),(S0['M'],.8),(S0['Nn'],1.2),(S1['Nn'],1.7),(S0['O'],.7),(S0['P'],.6),(Z('n17',.6),1.5),(S1['P'],1.),(LID,.2),(DUR,.2)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.2*np.sin(2*pi*q*t+c)) for f,a,q in((49,.10,.09),(73.4,.06,.07),(98,.045,.05),(155.6,.02,.08)))
    w=bp(N(n),250,900)*(.6+.4*np.sin(2*pi*.17*t+c))*.06*seg([(0,.1),(S0['B'],1),(S1['B'],.8),(S0['Ca'],.1),(OP,.1),(OP+1.5,.9),(S0['Q'],.8),(LID,.05),(DUR,.05)])
    bed[c]=d*seg(g0)+w
# music box over pizzicato (4/4), F sharp minor / A major
def pl(f,d=1.1,b=.5):u=T_(d);return np.exp(-u*5)*(np.sin(2*pi*f*u)+b*np.exp(-u*6)*np.sin(4*pi*f*u)+.25*np.exp(-u*12)*np.sin(6*pi*f*u))*np.minimum(1,u*300)
def cel(f,d=2.):u=T_(d);return np.exp(-u*2.6)*(np.sin(2*pi*f*u)+.25*np.exp(-u*4)*np.sin(2*pi*4*f*u)+.1*np.exp(-u*12)*np.sin(2*pi*6.7*f*u))
def pad(ch,s,d,g):
    u=T_(d);x=sum(np.sin(2*pi*st(k)*u*(1+q*.003)+.5*np.sin(2*pi*4.5*u)) for k in ch for q in(-1,1));put(fx,wet(x*np.sin(pi*u/d)**.6,hall,.4),s,g)

def tune(s0,end,bt,ch,ml,g,det=0,dens=1):
    b=0
    while s0+b*4*bt<end:
        q=s0+b*4*bt;c=ch[b%len(ch)];dt=1-det*b
        for j,kk in enumerate(([c[0]-24],[c[1],c[2]],[c[2]-24],[c[1],c[2]])):
            if q+j*bt<end:
                for z in kk:put(fx,wet(pl(st(z-0)*dt,.7,.3),rm,.3),q+j*bt,g*(.9 if j%2==0 else .33))
        for x in ml[b%len(ml)]:
            if q+x[0]*bt<end:put(fx,wet(cel(st(x[1]+12)*dt,1.6),hall,.35),q+x[0]*bt,g*.5*dens)
        b+=1
MA=[[0,4,7],[-3,0,4],[5,9,12],[7,11,14]];MLA=[[(0,16),(.5,14),(1,12),(2,19),(3,16)],[(0,12),(1,16),(2,14),(2.5,12),(3,11)],[(0,9),(1,12),(1.5,14),(2,17),(3,16)],[(0,14),(1,11),(2,14),(3,19)]]
MI=[[-3,0,4],[-4,0,3],[2,5,9],[-5,-1,2]];MLI=[[(0,16),(1.5,15),(2,16),(3,12)],[(0,15),(1.5,14),(2,15),(3,11)],[(0,14),(1,12),(2,9),(3,14)],[(0,11),(1.5,14),(2,8)]]
tune(.05,S0['B'],.46,MI,MLI,.065);tune(S0['B']+.05,Z('n3',.5),.40,MA,MLA,.09);tune(S0['Cb'],S0['Ee'],.38,MA,MLA,.075)
tune(S0['Ee']+.1,Z('n6',.6),.46,MI,MLI,.075);tune(S0['H'],S0['I'],.6,MI,MLI,.05,.005);tune(S0['I'],E['n10'],.46,MI,MLI,.075)
tune(S0['K']+.5,S0['L'],.42,MA,MLA,.07,.012);tune(S0['M'],S0['Nn'],.56,MI,MLI,.06,.01);tune(S0['O'],S0['P'],.66,MA,MLA,.05);tune(LID+.35,S0['S'],.44,MA,MLA,.09);tune(S0['S'],DUR-.3,.46,MI,MLI,.085)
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
for x in(.08,.34,E['n1']+.12,E['n1']+.4):knock(x,.55,150);boom(x,.25,55,.6)
whoosh(S0['B']-.1,.6,.12);chime(S0['B']+.2,(12,16,19,24),.05)
x=Z('n3',.5);rumble(x,1.9,.55);boom(x,.7);[clink(x+.2+i*.23,.07,1900+170*i) for i in range(6)]
whoosh(S0['Cb'],.35,.08)
for i in range(4):b=Z('n4',.42)+.02+i*.36;put(fx,wet(pl(st([0,4,7,1][i]+12),.6,.8),rm,.4),b,.22)
clus(E['n5']-.3,.12,1.8,311);rattle(Z('n6',.27),1.65,.26);squeak(Z('n6',.62),.16);squeak(Z('n6',.62)+.32,.10,1800,.3)
hiss(T['n7']+.12,1.1,.22);hiss(Z('n7',.36),1.,.12);boom(Z('n7',.74),.55,36);put(fx,wet(creak(1.4,3),hall,.6),Z('n7',.74),.16);clus(Z('n7',.74),.10,2.,277)
for x in KO:knock(x,.95,140);boom(x,.42,52,.7)
s=S0['H']
while s<KO[0]:hb(s,.3);s+=.8
chime(T['n9']+.9,(9,12,15,18,21,24,27),.045,.22);clus(Z('n9',.8),.13,2.2,330)
paper(Z('n10',.1),.2);whoosh(T['n10']+.3,.9,.2);rise(S1['J'],1.2,.10);chime(S0['K'],(4,7,12,16,19,24),.07,.06);squeak(S0['L']-.12,.05,1900,.25);rise(S0['L']+.05,1.0,.08);clus(S0['L'],.14,1.8,349)
whoosh(S0['Mb'],.4,.14);boom(T['n14']+.1,.5);clus(E['n14']-.35,.2,2.2,294)
put(fx,wet(creak(1.5,3),hall,.6),T['n15']+.6,.24);rumble(T['n15']+.7,3.6,.45);boom(OP,.9,34,3);rise(OP+1.7,1.9,.20);put(fx,wet(creak(1.9,8),hall,.7),OP,.22);clus(OP+1.65,.28,2.6,262);boom(OP+1.65,.8,38,2.6)
s=OP
while s<T['n16']:hb(s,.32);s+=.78
thud(E['n16']-.75,.5,140);knock(E['n16']-.72,.25,220)
b=Z('n17',.58);u=T_(3.2);put(fx,wet((np.sin(2*pi*62*u)+.5*np.sin(2*pi*93*u))*np.sin(pi*u/3.2)**2,hall,.7),T['n17'],.12);rise(b+.7,1.2,.12);put(fx,wet(creak(1.6,5),hall,.9),b+.5,.2);boom(b+.65,.85,32,3);clus(b+.65,.2,2.6,233)
put(fx,wet(creak(1.8,3),hall,.6),T['n18']+.2,.14);rumble(T['n18']+.2,2.2,.25);boom(LID,.8,50,1.4);thud(LID,.8,80,hall);chime(LID+.35,(12,16,19,24,28),.05,.1)
b=Z('n19',.62);[chime(b+i*.28,(12+[0,4,7,12][i],19+[0,4,7,12][i]),.07,.05) for i in range(4)];[knock(b+.1+i*.28,.18,300+60*i) for i in range(4)]
clus(S0['S'],.10,2.,311);whoosh(E['k3']+.9,2.2,.10);boom(E['k3']+.15,.35)
env=np.zeros(n)
for k,s in T.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.10,.68
    if k=='x1':I,g,v=cab,.25,.62
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.35))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
