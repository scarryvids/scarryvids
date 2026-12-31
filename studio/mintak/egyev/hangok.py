"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,1.0,1);G=("berta",3,.90,.94);V=("utca",2,.88,.97);V2=("utca",6,.80,.97);V3=("utca",5,.82,.93)
L=[("n1",N,"Ebben a városban szilveszterkor mindenki kap egy dobozt."),
("n2",N,"Egy év van benne."),
("n3a",N,"Zita dobozában kettő volt."),("n3b",N,"Nagyiéban egy se."),
("g1",G,"Semmi baj."),("g2",G,"Nekem már volt elég."),
("n5a",N,"Elcserélni tilos."),("n5b",N,"Mindenki tudja."),
("n6a",N,"Zita éjfél előtt egy perccel"),("n6b",N,"áttette az egyiket."),
("n7",N,"Nagyi reggel táncolt a konyhában."),
("n8",N,"Aztán kopogtak."),
("n9a",N,"Az egész utca ott állt."),("n9b",N,"Üres dobozokkal."),
("v1",V,"Azt hallottuk, te adsz."),("x2",V2,"Azt hallottuk, te adsz."),("x3",V3,"Azt hallottuk, te adsz.")]
NUM={'25':'huszonöt','24':'huszonnégy'}   # how the checker writes numbers -> how the line says them
def nn(x):
    for a,b in NUM.items():x=x.replace(a,b)
    return nz(x)
os.makedirs('v',exist_ok=True);D={}
import sys
if sys.argv[1:]:D=json.load(open('v/d.json'));L=[x for x in L if x[0] in sys.argv[1:]]
for k,(lab,sid,sp,p),t in L:
    best=(-1,)
    for j in range(8 if sys.argv[1:] else 4):
        a,sr=say(t,sid,sp*[1,.97,1.04,.93,.95,1.02,.98,1.06][j])
        i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-900):i[-1]+3000]
        if p!=1:a=resample_poly(a,200,int(round(200*p)))
        h=asr(a,sr);q=difflib.SequenceMatcher(None,nn(t),nn(h)).ratio()
        if q>best[0]:best=(q,a,h)
        if q>(.985 if sys.argv[1:] else .95):break
    sf.write(f'v/{k}.wav',best[1],44100);D[k]=[round(len(best[1])/44100,2),t,lab];print(k,round(best[0],2),best[2],flush=True)
json.dump(D,open('v/d.json','w'))
