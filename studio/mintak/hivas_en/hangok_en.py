import numpy as np,json,soundfile as sf,difflib,re,sherpa_onnx as S,sys,os
from scipy.signal import resample_poly,stft,istft,butter,sosfilt
N=(2,.9,1);C_=(18,.8,.93);EE=(2,.86,1)
L=[("n1a",N,"I answer emergency calls."),("n1b",N,"Tonight, one came from my own house."),
("ca1",C_,"There's somebody in the kitchen."),("n2",N,"I live alone."),("he1",N,"Sir, where are you?"),
("ca2",C_,"Up here. In the attic."),("he2",N,"What are you doing in that attic?"),
("ca3",C_,"I live here. Two years. She doesn't know."),("ca4",C_,"Please, she's a nice lady."),
("n3",N,"My hands went cold."),("he3",N,"Then who is in the kitchen?"),
("ca5",C_,"I don't know. It came in when she left for work."),
("ca6",C_,"It's wearing her coat."),("ca7",C_,"It's sitting at her table. It keeps saying the same thing."),
("he4",N,"Saying what?"),("n4",N,"He held out the phone. And I heard my own voice."),
("en1",EE,"Nine one one. What is your emergency?"),("en2",EE,"Nine one one. What is your emergency?"),
("ca8",C_,"It's getting better at it."),("he5",N,"Get out of there!"),
("ca9",C_,"I can't move. It's gone quiet."),("cb1",C_,"It's looking up."),
("n5",N,"The police searched the house. They found no one. Not even him."),
("n6",N,"At six, my shift ended. My phone lit up."),("n7",N,"Home."),
("en3",EE,"False alarm. It's just me. Come home.")]
SR=44100
def whisper(a,mix=.5):
    f,t,Z=stft(a,SR,nperseg=1024,noverlap=768);M=np.abs(Z);k=np.ones(9)/9;env=np.apply_along_axis(lambda x:np.convolve(x,k,'same'),0,M);r=np.random.default_rng(3);Y=env*np.exp(2j*np.pi*r.random(Z.shape))
    tilt=np.clip(f/900,.25,2.2)[:,None];_,w=istft(Y*tilt,SR,nperseg=1024,noverlap=768);w=w[:len(a)];w=np.pad(w,(0,len(a)-len(w)));w*=a.std()/w.std();return ((1-mix)*a+mix*1.2*w).astype(np.float32)
def warp(a,fn):
    n=len(a);r=fn(np.arange(n)/n);p=np.cumsum(r);p=p[p<n-1];return np.interp(p,np.arange(n),a).astype(np.float32)
if __name__=='__main__':
    k='kok/'
    T=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(kokoro=S.OfflineTtsKokoroModelConfig(model=k+'model.onnx',voices=k+'voices.bin',tokens=k+'tokens.txt',data_dir=k+'espeak-ng-data',lexicon=k+'lexicon-us-en.txt'),num_threads=2)))
    d='w/small-';r=S.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='en',num_threads=2)
    nz=lambda x:re.sub(r'[^a-z ]','',x.lower().replace('911','nine one one').replace('9-1-1','nine one one')).strip();D=json.load(open('v/d.json')) if os.path.exists('v/d.json') else {}
    for key,(v,sp,p),t in L:
        if len(sys.argv)>1 and key not in sys.argv[1:]:continue
        best=(-1,)
        for f in(1,.94,1.05,.9):
            a=T.generate(t,sid=v,speed=sp*f/p);sr=a.sample_rate;a=np.array(a.samples);i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-300):i[-1]+1500]
            a=resample_poly(a,44100,int(round(sr*p))) if p==1 else resample_poly(a,441,int(round(sr*p/100)))
            if key[0]=='c':a=whisper(a,.55)
            if key=='en1':
                b=warp(a,lambda x:.80+.10*np.sin(x*17)+.05*np.sin(x*61)-.10*x);u=np.arange(len(b))/SR;a=b*(.8+.2*np.sin(2*np.pi*31*u));a=.75*a+.35*warp(np.pad(a,(0,1)),lambda x:.985+0*x)[:len(a)] if 0 else a
            if key=='en2':a=warp(a,lambda x:.965+.022*np.sin(x*15))
            q=np.pad(resample_poly(a,160,441),(3000,24000)).astype('float32');x=r.create_stream();x.accept_waveform(16000,q);r.decode_stream(x);h=x.result.text;sc=difflib.SequenceMatcher(None,nz(t),nz(h)).ratio()
            if sc>best[0]:best=(sc,a,h)
            if sc>.95:break
        a=best[1];a=a/max(abs(a))*.8;sf.write(f'v/{key}.wav',a,44100);D[key]=[round(len(a)/44100,2),t,v];print(key,round(best[0],2),D[key][0],best[2],flush=True)
    json.dump(D,open('v/d.json','w'));print(sum(x[0] for x in D.values()))
