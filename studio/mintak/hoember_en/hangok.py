import numpy as np,json,soundfile as sf,difflib,re,sherpa_onnx as S,sys
from scipy.signal import resample_poly
# voice = (speaker id, speed, pitch)  Kokoro v1.0, Apache-2.0
N=(16,1.0,1);B=(18,.95,1.24);G=(3,.95,1.22);M=(9,1,1)
L=[("n1",N,"If your snowman ever faces your house, do not go outside."),
("n2",N,"You built him last night, looking at the street."),
("n3",N,"This morning, he is looking at your window."),
("g1",G,"Did you turn him around?"),("b1",B,"No. Did you?"),
("n4",N,"Then he lifts one stick arm, and waves."),
("n5",N,"Whatever you do, don't wave back."),
("n6",N,"Your sister already did."),
("n7",N,"That night, something is rolling snow in your yard. Slowly. Back and forth."),
("n8",N,"By morning, there are three more."),
("n9",N,"One is wearing Dad's glasses. One is wearing Mom's scarf."),
("n10",N,"And the little one has your sister's red hat."),
("n11",N,"All of that was inside the house."),
("b2",B,"Mom? Dad? Lily?"),
("n12",N,"Nobody answers."),
("n13",N,"Outside, he is already rolling one more."),
("n14",N,"It is exactly as tall as you."),
("n15",N,"You built him. Now, he's building you."),
("n16",N,"In spring, all the snow on your street melts. Except in one yard."),
("n17",N,"Five snowmen, looking at the street."),
("n18",N,"And this morning, one of them is facing the house next door."),
("c1",(10,.95,1.18),"Mom? Did you turn him around?")]
if __name__=='__main__':
    k='kok/'
    T=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(kokoro=S.OfflineTtsKokoroModelConfig(model=k+'model.onnx',voices=k+'voices.bin',tokens=k+'tokens.txt',data_dir=k+'espeak-ng-data',lexicon=k+'lexicon-us-en.txt'),num_threads=2)))
    d='w/small-';r=S.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='en',num_threads=2)
    nz=lambda x:re.sub(r'[^a-z ]','',x.lower()).strip();D={}
    for key,(v,sp,p),t in L:
        best=(-1,)
        for f in(1,.94,1.05,.9):
            a=T.generate(t.replace("Dad's",'Dads').replace("Mom's",'Moms').replace("sister's",'sisters'),sid=v,speed=sp*f/p);sr=a.sample_rate;a=np.array(a.samples);i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-300):i[-1]+1500]
            a=resample_poly(a,44100,int(round(sr*p))) if p==1 else resample_poly(a,441,int(round(sr*p/100)))
            q=np.pad(resample_poly(a,160,441),(3000,24000)).astype('float32');x=r.create_stream();x.accept_waveform(16000,q);r.decode_stream(x);h=x.result.text;sc=difflib.SequenceMatcher(None,nz(t),nz(h)).ratio()
            if sc>best[0]:best=(sc,a,h)
            if sc>.95:break
        a=best[1];a=a/max(abs(a))*.8;sf.write(f'v/{key}.wav',a,44100);D[key]=[round(len(a)/44100,2),t,v];print(key,round(best[0],2),D[key][0],best[2],flush=True)
    json.dump(D,open('v/d.json','w'));print(sum(x[0] for x in D.values()))
