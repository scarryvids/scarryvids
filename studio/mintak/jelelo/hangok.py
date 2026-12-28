import sys,os,json,re
from hang import *   # copy studio/hang.py next to this file
from script import L
import script as Q
MAP={id(Q.N):(9,1.06,1),id(Q.D):(8,.86,.93),id(Q.Z):(7,1.0,1),id(Q.P):(0,.88,1),id(Q.PT):(0,1.0,1),id(Q.W):(2,.86,1),id(Q.OW):(4,.84,.93),id(Q.OM):(6,.84,.91),id(Q.K):(3,.98,1.12)}
D=json.load(open('v/d.json')) if os.path.exists('v/d.json') else {}
NUM={'40':'negyven','1.':'első','2.':'második','3.':'harmadik','3':'három','9':'kilenc','20':'húsz','10':'tíz','34':'harmincnégy','12':'tizenkét','412':'négyszáztizenkettő','380':'háromszáznyolcvan'}
def nn(x):
    for a,b in NUM.items():x=re.sub(r'(?<!\d)'+re.escape(a)+r'(?!\d)',b,x)
    return nz(x)
for k,v,t in L:
    if k in D and D[k][1]==t:continue
    sid,sp,p=MAP[id(v)];best=(-1,)
    for j in range(5):
        a,sr=say(re.sub('412','négyszáztizenkettő',re.sub('380','háromszáznyolcvan',t)),sid,sp*[1,.97,1.04,.94,1.02][j]);q=difflib.SequenceMatcher(None,nn(t),nn(asr(a,sr))).ratio()
        i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-900):i[-1]+3000]
        if q>best[0]:best=(q,a)
        if q>.95:break
    a=best[1]
    if p!=1:a=resample_poly(a,200,int(round(200*p)))
    sf.write(f'v/{k}.wav',a,44100);D[k]=[round(len(a)/44100,2),t,sid];json.dump(D,open('v/d.json','w'))
    print(k,round(best[0],2),D[k][0],flush=True)
print('SUM',round(sum(x[0] for x in D.values())),len(D))
