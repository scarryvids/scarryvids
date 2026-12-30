"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,1.0,1);K=("anna",0,.97,1.12);M=("szorny",7,.82,.90)
L=[("n1",N,"Ebben a városban este nyolc után tilos nevetni."),
("n2",N,"Mert valaki visszanevet."),
("n3a",N,"Elsőre a domb mögül."),("n3b",N,"Másodszorra az utcádból."),("n3c",N,"Harmadszorra a szobádból."),
("n4a",N,"Panna ma este orral fújt buborékot."),("n4b",N,"Soma elnevette magát."),
("n5",N,"Egy. A domb mögül visszanevettek."),
("n6a",N,"Soma befogta a száját."),("n6b",N,"Olyan képet vágott, hogy Panna kacagott föl."),
("n7",N,"Kettő. Odakint nyikordult a kapu."),
("n8",N,"Panna már vette a levegőt a harmadikhoz."),
("k1",K,"Panna! Elveszett a nyuszid."),
("n9",N,"Panna szája legörbült. Csend."),
("n10",N,"Soma megkönnyebbült."),
("n11",N,"Az ágy alól ekkor kuncogni kezdett valaki."),
("m1",M,"Ez jó volt."),("m2",M,"Még egyet!")]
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
