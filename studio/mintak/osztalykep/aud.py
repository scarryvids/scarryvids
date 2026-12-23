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
g0=[(0,.35),(S0['C'],.5),(T['n4']+1.5,1.1),(S1['C'],1.1),(S0['D'],.35),(S0['E'],.5),(S0['F'],.8),(T['n6']+2,1.4),(S0['G'],.6),(S0['H'],.9),(S0['I'],1.3),(S1['J'],1.5),(S0['K'],.9),(S1['K'],1.3),(S0['L'],.9),(S0['N'],.7),(S1['N']-.1,1.8),(S0['O'],0),(S0['Q'],.0),(T['n16']+3,.6),(T['n17'],1.2),(S0['R'],.35),(S0['S'],.4),(E['b3'],.5),(E['b3']+.1,1.6),(S1['S'],1.2),(S0['Tt'],.8),(DUR,1.3)]
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.6*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.11),(65.4,.06,.07),(82.4,.05,.13),(130.8,.03,.05),(155.6,.025,.09)))
    bed[c]=d*seg(g0)+bp(N(n),150,600)*.03*seg([(0,.2),(S0['E'],1),(S1['N'],1),(S0['O'],.1),(DUR,.4)])
def box(f,g=1,d=1.8):
    u=T_(d);return g*np.exp(-u*3.2)*(np.sin(2*pi*f*u)+.35*np.exp(-u*5)*np.sin(2*pi*f*2.76*u)+.12*np.exp(-u*9)*np.sin(2*pi*f*5.4*u))
st=lambda k:440*2**(k/12)
mA=[0,3,7,8,7,3,2,-1,0,3,8,7];mB=[7,8,3,2,0,-1,0]
def tune(s0,rt,g,m,det=0,end=1e9,tr=12):
    for i,k in enumerate(m):
        if s0+i*rt<end:put(fx,wet(box(st(k+tr)*(1-det*i)),hall,.45),s0+i*rt,g)
tune(.2,.42,.07,mA+mB);tune(S0['C']+.3,.8,.05,mB,.004);tune(S0['E'],.7,.05,mA,.003,S1['F']);tune(S0['K']+.5,.9,.045,mA,.006,S1['K']);tune(S0['L'],.9,.04,mB,.01,S1['M'])
# morning: major version, then sours
mj=[0,4,7,12,11,7,9,5,4,7,2,4,0,4,7,12,11,7,9,5,4,2,0]
tune(S0['O']+.1,.36,.075,mj,0,S1['P'],12);tune(S0['Q'],.5,.06,mj[:14],.007,T['n17'],12);tune(S0['R'],.5,.05,mj,.004,E['b3']-.3,12);tune(S0['Tt']+.1,.62,.06,mB,.006,1e9,12)
u=T_(.05);pop=lambda f:np.exp(-u*70)*np.sin(2*pi*f*u)
s=S0['B']+.35;L=E['n2']-S0['B']+.15
for i in range(24):put(fx,pop(700+i*28),s+i*L/24.99+.01,.13)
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
for i in range(6):thud(.05+i*.27,.10,140)
paper(1.35,.10);paper(S0['B']+.05,.12);x=E['n2']+.35;boom(x,.5);clus(x,.17,1.6,311)
whoosh(S0['C']+.2,1.4,.07);clus(T['n4']+1.35,.14,2.2,277);paper(S0['D']+.1,.08)
paper(S0['E']+.2,.12);whoosh(T['n6']+1.5,.7,.13);boom(T['n6']+2.1,.7);clus(T['n6']+2.1,.20,2.0,349)
slide(S0['G']+.6,.65,.16);thud(S0['G']+1.25,.4);click(S0['G']+1.75,.35);click(S0['G']+2.1,.4)
tk=S0['H']
while tk<S0['H']+5.4:click(tk,.055);tk+=.5
for i in range(4):put(fx,wet(box(330,.3,2.2)+box(495,.12,2.2),hall,.6),S0['H']+.1+i*.42,.16)
q=T['n8']+.95;click(q,.8);thud(q,.18,200);q=T['n8']+2.3;slide(q,1.7,.13);put(fx,wet(creak(1.7,3),rm,.6),q,.2)
rise(S0['I']+.3,1.2,.12);clus(S0['I']+.5,.14,2.6,330)
s=S0['I']
while s<S1['N']-.6:
    if not S0['K']+1<s<T['b1']-.5:hb(s,.30)
    s+=.95-.25*min(1,max(0,(s-S0['L'])/9))
a_=T['n10']+.9;whoosh(a_-.1,.8,.10);boom(a_+.5,.75);clus(a_+.5,.24,2.0,415)
paper(S0['K']+.25,.18);rise(T['n11']+5.7,1.3,.07)
for i in range(46):  # pencil scratches
    u=T_(.07);put(fx,bp(N(len(u)),2500,7000)*np.hanning(len(u)),T['b1']+i*.088,.05*r.uniform(.5,1))
put(fx,wet(creak(.9,6),hall,.6),S0['L']+.5,.12);whoosh(T['n13']+1.7,.8,.10);boom(T['n13']+2.4,.5);clus(T['n13']+2.4,.13,1.6,294)
u=T_(1.);put(fx,wet(bp(N(len(u)),500,2500)*np.sin(pi*u)**2,hall,.5),S0['N']+.35,.09)
rise(S1['N'],2.2,.45);clus(S1['N']-.42,.35,.5,466);boom(S1['N']-.05,.8,44,1.4)
b=np.zeros(1)
for i in range(16):  # birds
    s=S0['O']+.2+r.uniform(0,10.6);f=r.uniform(2600,4200);u=T_(.11)
    for j in range(r.integers(2,5)):put(fx,np.sin(2*pi*(f*u+900*np.sin(2*pi*9*u)/57))*np.hanning(len(u)),s+j*.14,.018)
def plate_(s):u=T_(.5);put(fx,wet(np.exp(-u*14)*sum(np.sin(2*pi*f*u) for f in(2100,3370,4890))/3+.4*np.exp(-u*60)*np.sin(2*pi*300*u),rm,.3),s,.16)
plate_(T['n14']+1.7);plate_(T['n14']+3.5)
for i in range(5):thud(S0['P']+.05+i*.27,.11,140)
slide(S0['P']+1.35,.3,.07);clus(S0['P']+2.,.05,1.2,370)
muf=lambda x:lp(x,520)
for k,(s,g) in enumerate(((T['kx'],1.),(T['n16']+3.6,.45),(T['n17']+1.0,.35))):
    a,_=sf.read('v/kx.wav');put(fx,wet(muf(a),cab,.5),s,g*1.5)
s=T['n16']+2.4;i=0
while s<S1['Q']-.1:thud(s,.16+.16*min(1,(s-T['n16']-2.4)/5),85,cab);s+=.24;i+=1
s=S0['R']
while s<S1['R']:thud(s,.04,85,cab);s+=.24
plate_(S0['S']+.72);clus(E['b3']+.12,.32,1.2,440);boom(E['b3']+.12,.8);rise(E['b3']+.12,.9,.18)
u=T_(.12)
for s in(T['k2']-.75,T['k2']+.95):put(fx,np.sign(np.sin(2*pi*100*u))*np.exp(-u*18)*.4+.4*bp(N(len(u)),2000,8000)*np.exp(-u*30),s,.09)
s=S0['Tt']+.2
while s<DUR-.8:hb(s,.4);s+=.8
rise(DUR-.05,1.3,.3);boom(DUR-.35,.6,42,.4)
env=np.zeros(n)
for k,s in T.items():
    if k=='kx':continue
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max();I,g,v=rm,.12,.68
    if k in('b1','b2'):
        m=len(a);w=2048;o=np.zeros(m+w*2);win=np.hanning(w)
        for q in range(0,m-w,w//4):x=a[q:q+w];o[q:q+w]+=win*np.interp(np.arange(w)*.62,np.arange(w),x)
        br=bp(N(m),1500,6000)*np.sqrt(np.clip(lp(a*a,20),0,None));a=.85*a+.3*o[:m]/max(abs(o).max(),1e-6)+.35*br/max(abs(br).max(),1e-6);a/=abs(a).max();I,g,v=hall,.28,.66
    if k=='k2':I,g=hall,.22
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.42*env)+vo;m*=np.minimum(1,np.minimum(t/.3,(DUR-t)/.08))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
