"""Beszédhang (Supertonic 3). say(szöveg, sid, tempó, lang) -> (hang, 44100). Futtatás előtt: studio/setup.sh MAPPA, majd MAPPA-ban dolgozz."""
import numpy as np,soundfile as sf,sherpa_onnx as S,difflib,re,time,glob
from scipy.signal import resample_poly
m=glob.glob('sherpa-onnx-supertonic-3*/')[0]
tts=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(supertonic=S.OfflineTtsSupertonicModelConfig(duration_predictor=m+'duration_predictor.int8.onnx',text_encoder=m+'text_encoder.int8.onnx',vector_estimator=m+'vector_estimator.int8.onnx',vocoder=m+'vocoder.int8.onnx',tts_json=m+'tts.json',unicode_indexer=m+'unicode_indexer.bin',voice_style=m+'voice.bin'),num_threads=2)))
print('voices',tts.num_speakers,tts.sample_rate)
def say(t,sid,speed=1.,steps=14,lang='hu'):
    g=S.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':lang};a=tts.generate(t,g);return np.array(a.samples,np.float32),a.sample_rate
d='w/small-';r=S.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='hu',num_threads=2)
nz=lambda x:re.sub(r'[^a-záéíóöőúüű]','',x.lower())
def asr(a,sr):
    x=r.create_stream();x.accept_waveform(sr,np.pad(a,(int(sr*.2),int(sr*1.5))));r.decode_stream(x);return x.result.text
def f0(a,sr):
    q=[];n=int(sr*.06)
    for i in range(0,len(a)-n,n):
        s=a[i:i+n]
        if s.std()>.03:c=np.correlate(s,s,'full')[n-1:];lo,hi=sr//350,sr//60;q.append(sr/(lo+np.argmax(c[lo:hi])))
    return round(float(np.median(q)))
