"""the crowd: one word, many voices, exactly together. Run after hangok.py"""
import json
from hang import *
from script import C
D=json.load(open('v/d.json'));r=np.random.default_rng(4)
PIT={9:1.06}
for k,t in C:
    O=[]
    for sid in range(tts.num_speakers):
        b=(-1,)
        for sp in(1.,.92,1.08):
            a,sr=say(t,sid,sp);q=difflib.SequenceMatcher(None,nz(t),nz(asr(a,sr))).ratio()
            i=np.where(abs(a)>.02)[0]
            if len(i)<2000:continue
            a=a[max(0,i[0]-300):i[-1]+1500]
            if q>b[0]:b=(q,a)
            if q>.95:break
        if b[0]>.7:O.append((b[0],b[1]/np.sqrt((b[1]**2).mean())))
    O.sort(key=lambda z:-z[0]);O=[a for _,a in O];n=int(np.median([len(a) for a in O]));S=np.zeros((2,n+9000),np.float32)
    for w_,a in enumerate(O):
        a=resample_poly(a,100,int(round(100*np.clip(len(a)/n,.8,1.25))))   # same length for everybody
        for m in range(3):
            p=int(r.integers(95,106));x=resample_poly(a,100,p);o=int(r.integers(0,900));g=r.uniform(.2,.8);x=x*(2.6 if m==0 and w_<2 else .8);x=x[:S.shape[1]-o];S[0,o:o+len(x)]+=x*g;S[1,o:o+len(x)]+=x*(1-g)
    S/=abs(S).max()/.9;sf.write(f'v/{k}.wav',S.mean(0),44100);sf.write(f'v/{k}_st.wav',S.T,44100);w=asr(S.mean(0),44100);D[k]=[round(n/44100+.05,2),t,99];print(k,len(O),D[k][0],w,flush=True)
for a,b in(('kg','ka'),('kh','kb'),('ki','kc')):
    D[a]=D[b];[sf.write(f'v/{a}{s}.wav',*sf.read(f'v/{b}{s}.wav')) for s in('','_st')]
json.dump(D,open('v/d.json','w'))
