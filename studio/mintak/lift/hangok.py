import wave,glob,numpy as np,json,soundfile as sf
from piper_tts import PiperVoice,SynthesisConfig
from scipy.signal import resample_poly
L=[("n1","imre",1.12,1,"Marci késő este ért haza."),("n2","imre",1.12,1,"A panelházban csend volt. Csak a lift zümmögött."),
("n3","imre",1.12,1,"Megnyomta a négyes gombot."),("n4","imre",1.12,1,"De a lift nem állt meg a negyediken."),("n5","imre",1.15,1,"A ház hatemeletes. A kijelzőn mégis megjelent a hetes."),
("n6","imre",1.15,1,"Az ajtó lassan kinyílt."),("n7","imre",1.15,1,"A folyosó végén egy fiú állt. Pont olyan kabátban, mint az övé."),
("m1","anna",1.2,1.2,"Hahó? Ki vagy?"),("d1","anna",1.5,1.12,"Végre megjöttél."),("d2","anna",1.5,1.12,"Most te maradsz itt."),
("n8","imre",1.0,1,"És a fiú futni kezdett felé!"),("n9","imre",1.1,1,"Az ajtó az utolsó pillanatban becsukódott."),
("n10","imre",1.1,1,"Marci a negyediken hazarohant, és bekopogott."),("a1","berta",1.1,1,"Marci? De hát, te már egy órája itthon vagy!"),
("d3","anna",1.6,1.12,"Szia, Marci."),("n11","imre",1.12,1,"Te beszállnál a liftbe?")]
V={};D={}
for k,v,ls,p,t in L:
    V[v]=V.get(v) or PiperVoice.load(glob.glob(f'voices/{v}/*/*.onnx')[0])
    with wave.open('x.wav','wb') as w:V[v].synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=ls,noise_scale=.6,noise_w_scale=.7))
    a,sr=sf.read('x.wav');i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+1500]
    a=resample_poly(a,200,int(100*p)) if p!=1 else resample_poly(a,2,1)
    sf.write(f'v/{k}.wav',a,44100);D[k]=[round(len(a)/44100,2),t,v]
json.dump(D,open('v/d.json','w'));print({k:x[0] for k,x in D.items()})
