import numpy as np,json,soundfile as sf,difflib,re,sherpa_onnx as S,sys
from scipy.signal import resample_poly
# voice = (speaker id, speed, pitch)  Kokoro v1.0, Apache-2.0
N=(16,.98,1);G=(2,.95,1.13);X=(17,.8,.84)
L=[("n1",N,"This lost dog is asleep on your feet right now."),
("n2",N,"The poster was taped to your front door."),
("n3",N,"Same torn ear. Same white paw."),
("n4",N,"Only the red collar is missing."),
("n5",N,"Biscuit lost it in the storm last week, the night you both came home from the woods."),
("n6",N,"Then you read the small print."),
("n7",N,"If something that looks like him is already inside, do not let it sleep near you."),
("g1",G,"Biscuit?"),
("n8",N,"He is not asleep. He never was."),
("n9",N,"Then, something scratches at the front door."),
("n10",N,"Muddy. Shivering. Red collar."),
("n11",N,"But he does not growl at the other dog."),
("n12",N,"He growls at you."),
("n13",N,"That is when you notice. The poster is folded in half."),
("n14",N,"Lost. My dog."),
("n15",N,"And me."),
("n16",N,"It is your handwriting. But you never wrote it."),
("n17",N,"And behind Biscuit, in the rain, stands the girl who did."),
("g2",G,"Mom? That is not me."),
("d1",X,"They found us.")]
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
