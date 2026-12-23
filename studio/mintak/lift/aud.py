import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from an import VO,DUR
R=44100;n=int(DUR*R);t=np.arange(n)/R;r=np.random.default_rng(1);pi=np.pi
def flt(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=R,output='sos'),x)
bp=lambda x,a,b:flt(x,'band',[a,b]);lp=lambda x,f:flt(x,'low',f);hp=lambda x,f:flt(x,'high',f);N=lambda m:r.standard_normal(m);T=lambda d:np.arange(int(d*R))/R
def ir(d,s,cut):
    q=np.random.default_rng(s);m=int(d*1.6*R);x=np.stack([lp(q.standard_normal(m),cut) for _ in(0,1)])*np.exp(-np.arange(m)/R*6.9/d);return x/np.sqrt((x**2).sum(1,keepdims=True))
def wet(x,I,g):return np.stack([np.pad(x,(0,I.shape[1]-1))+g*fftconvolve(x,I[c]) for c in(0,1)])
bed=np.zeros((2,n));fx=np.zeros((2,n));vo=np.zeros((2,n))
def put(b,x,s,g=1.):
    if x.ndim==1:x=np.stack([x,x])
    i=int(s*R);x=x[:,:max(0,n-i)];b[:,i:i+x.shape[1]]+=g*x
hall,cab,rm=ir(1.6,3,3500),ir(.3,4,4500),ir(.5,5,4500)
G=lambda p:np.interp(t,*zip(*p))
rain=np.stack([bp(N(n),700,6500) for _ in(0,1)])*G([(0,1),(5.9,1),(6.5,0),(DUR,0)])*.05
hum=(np.sin(2*pi*50*t)+.6*np.sin(2*pi*100*t+.4)+.35*np.sin(2*pi*200*t)+.2*np.sin(2*pi*301*t))*(1+.12*np.sin(2*pi*3.1*t))+bp(N(n),120,500)*.8
hum*=G([(0,.0),(6.3,0),(6.5,.35),(8.4,.35),(9,1),(17,1.3),(17.3,.15),(19,.1),(33.8,.1),(39.2,.1),(39.4,1),(43,1),(43.3,0),(DUR,0)])*.05
for c in(0,1):
    d=sum(a*np.sin(2*pi*f*(1+.002*c)*t+1.6*np.sin(2*pi*q*t+c)) for f,a,q in((55,.10,.11),(65.4,.06,.07),(82.4,.05,.13),(130.8,.03,.05),(155.6,.025,.09)))
    bed[c]=d*G([(0,.6),(12,.7),(17,1.2),(27,1.1),(30,1.5),(38.4,1.6),(39.5,.5),(47,.35),(52,.6),(57,1.7),(57.6,.5),(DUR,.4)])
bed+=rain+hum
# music box motif (own melody, A minor)
def box(f,g=1):
    u=T(1.8);return g*np.exp(-u*3.2)*(np.sin(2*pi*f*u)+.35*np.exp(-u*5)*np.sin(2*pi*f*2.76*u)+.12*np.exp(-u*9)*np.sin(2*pi*f*5.4*u))
A=440;st=lambda k:A*2**(k/12)
mel=[12,15,14,11,12,7,8,11];mel2=[12,11,8,7,5,8,7,-1]
for s0,rt,g,mm in((.3,.72,.085,mel),(21.0,.95,.07,mel2),(44.2,.7,.05,mel),(52.3,.62,.08,mel2),(57.9,.42,.09,mel)):
    for i,k in enumerate(mm):put(fx,wet(box(st(k)*(1-.006*i if s0>20 else 1)),hall,.5),s0+i*rt,g)
def step(s,g,b=140):u=T(.12);put(fx,wet(np.exp(-u*45)*np.sin(2*pi*b*u)+.6*np.exp(-u*80)*bp(N(len(u)),500,3000),rm,.3),s,g)
for i in range(16):step(.12+i*.263,.10)
u=T(.05);put(fx,np.exp(-u*90)*bp(N(len(u)),1200,5000),8.35,.35)
def ding(s,f,g):u=T(1.5);put(fx,wet(np.exp(-u*4)*(np.sin(2*pi*f*u)+.4*np.sin(2*pi*f*2.01*u)),cab,.4),s,g)
for s in(9.2,10.,10.8,11.6,12.4,13.4,40.2,41.2):put(fx,np.exp(-u*60)*np.sin(2*pi*1250*u),s,.13)
ding(42.3,1046,.13)
def boom(s,g,f=40,d=2.):u=T(d);put(fx,wet(np.exp(-u*2.4)*np.sin(2*pi*(f*u+2*(1-np.exp(-u*10))))+.35*np.exp(-u*14)*bp(N(len(u)),100,1500),hall,.35),s,g)
def clus(s,g,d,b=440):
    u=T(d);x=sum(np.sin(2*pi*b*2**(k/12)*u+.8*np.sin(2*pi*(5+k%3)*u)) for k in(0,1,6,7,13,14,18))/7;put(fx,wet(x*np.exp(-u*3/d)*np.minimum(1,u*60),hall,.5),s,g)
def rise(e,d,g):
    u=T(d);x=sum(np.sin(2*pi*b*(u+.03*u*u)) for b in(330,349,466,494,660,698))/6;put(fx,(x+.4*bp(N(len(u)),600,5000))*(u/d)**3,e-d,g)
boom(17.,.55);ding(17.05,622,.18);clus(17.,.14,2.2,220)
def slide(s,d,g):u=T(d);put(fx,wet(bp(N(len(u)),150,1100)*np.sin(pi*u/d)**.5*(1+.3*np.sin(2*pi*23*u)),cab,.3),s,g)
def creak(d,seed):
    q=np.random.default_rng(seed);m=int(d*R);x=np.zeros(m);p=0
    while p<m:x[p]=q.uniform(.4,1);p+=int(R/(50+70*np.sin(pi*p/m)**2+q.uniform(0,14)))
    y=sum(g*bp(x,f*.95,f*1.05) for f,g in((430,1),(890,.9),(1370,.6),(2250,.35)));return y/abs(y).max()*np.hanning(m)**.5
slide(19.8,.35,.10);slide(20.5,1.7,.11);put(fx,wet(creak(1.5,3),hall,.6),20.5,.10)
put(fx,wet(creak(1.2,5),hall,.6),28.35,.17);rise(29.8,1.5,.12);clus(29.8,.25,3.2,392);boom(29.8,.6);clus(32.,.14,1.8,466)
def hb(s,g):u=T(.35);x=np.exp(-u*17)*np.sin(2*pi*(48*u+.35*(1-np.exp(-u*30))));put(fx,x,s,g);put(fx,x,s+.2,g*.65)
s=22.5
while s<38.3:hb(s,.32);s+=max(.42,1.05-.045*(s-22.5))
for s in np.arange(33.85,35.55,.111):put(fx,np.exp(-T(.05)*90)*bp(N(len(T(.05))),900,4500),s,.16)
i=0;s=35.6
while s<38.4:step(s,.12+.38*((s-35.6)/2.8)**1.5,100);s+=.165;i+=1
rise(38.45,3.2,.30);slide(36.5,1.95,.10);boom(38.45,.95,46,1.6);u=T(.4);bang=np.exp(-u*22)*(np.sin(2*pi*90*u)+.7*bp(N(len(u)),300,2500));put(fx,wet(bang,cab,.5),38.45,.6);put(fx,wet(bang,cab,.5),38.75,.5)
for i in range(4):  # panting
    u=T(.38);put(fx,bp(N(len(u)),700,2600)*np.sin(pi*u/.38)**2,42.0+i*.42*0+ i*.41 -.0,.05)
for i in range(9):step(43.45+i*.18,.13)
for s in(46.45,46.75,47.05):u=T(.4);put(fx,wet(np.exp(-u*32)*np.sin(2*pi*125*u)+.5*np.exp(-u*100)*bp(N(len(u)),400,3000),rm,.5),s,.55)
put(fx,wet(creak(.6,9),rm,.5),47.4,.10)
put(fx,wet(creak(1.0,6),rm,.6),53.5,.15);clus(54.6,.16,2.4,370)
for s in(54.75,55.,57.,57.25):u=T(.12);put(fx,np.sign(np.sin(2*pi*100*u))*np.exp(-u*18)*.4+.4*bp(N(len(u)),2000,8000)*np.exp(-u*30),s,.09)
rise(57.55,2.4,.38);boom(57.6,.95,38,2.6);clus(57.55,.25,.5,466)
env=np.zeros(n)
for k,s in VO.items():
    a,_=sf.read(f'v/{k}.wav');a=hp(a,80);e=np.sqrt(np.clip(lp(a*a,12),1e-6,None));a=a/np.maximum(e,.05)**.3;a/=abs(a).max()
    I,g,v=rm,.14,.66
    if k[0]=='d':  # double: an octave-down ghost and a long tail
        m=len(a);lo=np.interp(np.arange(m*1.0)*1.0,np.arange(m),a);w=2048;h=w//4;o=np.zeros(m+w*2);win=np.hanning(w)
        for q in range(0,m-w,h):seg=a[q:q+w];o[q:q+w]+=win*np.interp(np.arange(w)*.62,np.arange(w),seg)
        a=.8*a+.5*o[:m]/max(abs(o).max(),1e-6);a/=abs(a).max();I,g,v=hall,.42,.62
    if k=='m1':I,g=hall,.4
    put(vo,wet(a,I,g),s,v);i=int(s*R);env[i:i+len(a)]=1
env=np.clip(lp(env,3),0,1);m=(bed*.8+fx*.9)*(1-.38*env)+vo;m*=np.minimum(1,np.minimum(t/.4,(DUR-t)/1.))
m=np.tanh(m*1.25);m/=abs(m).max()/.89;sf.write('a.wav',m.T,R)
sf.write('vo.wav',resample_poly(m.mean(0),160,441),16000)
