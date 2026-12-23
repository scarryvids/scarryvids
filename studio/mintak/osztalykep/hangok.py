import wave,glob,numpy as np,json,soundfile as sf
from piper_tts import PiperVoice,SynthesisConfig
from scipy.signal import resample_poly
N=("imre",1.12,1);A=("berta",1.12,1);K=("anna",1.25,1.16);B=("imre",1.75,1.36)
L=[("n1",N,"Dóri hazavitte az új osztályképet."),("n2",N,"Huszonnégyen járnak az osztályba. A képen huszonöten voltak."),("n3",N,"A hátsó sorban, a szélen, egy sápadt fiú állt."),("n4",N,"Mindenki a kamerába nézett. Ő, Dórira."),
("k1",K,"Anya, ki ez a fiú?"),("a1",A,"Milyen fiú, kicsim?"),("n5",N,"Este Dóri újra elővette a képet."),("n6",N,"A fiú már nem a szélen állt, hanem pont mögötte."),("n7",N,"Dóri a fiókba zárta a fotót."),("n8",N,"Éjfélkor kattant a zár, és a fiók magától kinyílt."),
("n9",N,"A képen a fiú keze már Dóri vállán volt."),("n10",N,"És Dóri a saját vállán is érezte."),("n11",N,"Megfordította a képet. A hátulján ott állt az osztály névsora. A legalján egy halvány név: Bence."),
("b1",B,"Engem is elfelejtettek. Aki észrevesz, helyet cserél velem."),("n12",N,"Dóri hátranézett. A szoba üres volt."),("n13",N,"Amikor újra a képre pillantott, a fiú már nem volt rajta."),("b2",B,"Köszönöm, hogy megláttál."),
("n14",N,"Reggel anya két tányért tett az asztalra. Egyet magának, egyet a fiának."),("a2",A,"Bence, kész a reggeli!"),("n15",N,"Bence mosolyogva leült Dóri helyére."),("n16",N,"A falon ott lógott az osztálykép. A hátsó sorban, a szélen, egy kislány állt."),("n17",N,"Mindenki mosolygott. Ő kiabált."),("kx",K,"Anya! Anya!"),
("a3",("berta",1.25,1),"Bence, ki ez a kislány?"),("b3",("imre",1.6,1.36),"Milyen kislány, anya?"),("k2",("anna",1.5,1.16),"Te is észrevetted?")]

import sherpa_onnx as S,difflib,re
V={};D={};d='w/small-'
r=S.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='hu',num_threads=2)
nz=lambda x:re.sub(r'[^a-záéíóöőúüű ]','',x.lower().replace('huszonnégyen','24en').replace('huszonöten','25en')).strip()
for k,(v,ls,p),t in L:
    V[v]=V.get(v) or PiperVoice.load(glob.glob(f'voices/{v}/*/*.onnx')[0]);best=(-1,)
    for j in range(7):
        f=[1,1.06,.95,1.12,1,1.18,1.05][j];pp=1+(p-1)*[1,1,1,.8,.8,.6,.6][j]
        with wave.open('x.wav','wb') as w:V[v].synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=ls*f,noise_scale=[.6,.5,.6,.45,.667,.5,.667][j],noise_w_scale=[.7,.6,.8,.5,.8,.6,.8][j]))
        a,sr=sf.read('x.wav');i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+1500];a=resample_poly(a,200,int(round(100*pp))) if p!=1 else resample_poly(a,2,1)
        q=np.pad(resample_poly(a,160,441),(3000,24000)).astype('float32');x=r.create_stream();x.accept_waveform(16000,q);r.decode_stream(x);h=x.result.text;sc=difflib.SequenceMatcher(None,nz(t),nz(h)).ratio()
        if sc>best[0]:best=(sc,a,h)
        if sc>.97:break
    sf.write(f'v/{k}.wav',best[1],44100);D[k]=[round(len(best[1])/44100,2),t,v];print(k,round(best[0],2),best[2],flush=True)
json.dump(D,open('v/d.json','w'))
