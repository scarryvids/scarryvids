"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,.97,1);K=("anna",0,.94,1.2);B=("fiu",2,.96,1.1)
L=[("n1",N,"Éjjel mindig égjen lámpa az ablakodban."),("n2",N,"Akkor a Magas nem jön be hozzád."),
("n3",N,"Ezt írja a régi tábla is, fent, a háztetők fölött."),
("n4",N,"Bálint minden este lámpát gyújtott. A húga, Zoé rettegett a sötéttől."),
("n5",N,"Egy viharos éjjel az egész utcában elment az áram."),
("n6",N,"Csak Bálint elemes lámpája égett tovább."),("k1",K,"Akkor hozzánk nem jöhet be, ugye?"),
("n7",N,"Odakint lépések. Lassú, nagyon hosszú lépések."),
("n8",N,"A Magas elment az első sötét ház előtt. Elment a második előtt is."),
("n9",N,"Az övék előtt megállt."),("b1",B,"De hát ég a lámpa!"),
("n10",N,"Hosszú ujjak koppantak az üvegen."),
("n11",N,"Bálint magasabbra emelte a lámpát. A Magas közelebb hajolt. És mosolygott."),
("b2",B,"Nem fél a fénytől. A fényre jön, mint a lepke!"),
("k2",K,"Ne kapcsold le! Félek!"),("b3",B,"Fogd a kezem. Én itt vagyok."),
("n12",N,"És Bálint lekapcsolta."),
("n13",N,"Csend. Aztán a lépések lassan továbbmentek."),
("n14",N,"Reggel új sor állt a táblán. És soha ne kapcsold le."),
("n15",N,"Mondd, ki más érne fel odáig?"),
("n16",N,"Most nálad is világít valami. Ott, a kezedben."),("n17",N,"Te lekapcsolnád?")]
NUM={'25':'huszonöt','24':'huszonnégy'}   # how the checker writes numbers -> how the line says them
def nn(x):
    for a,b in NUM.items():x=x.replace(a,b)
    return nz(x)
os.makedirs('v',exist_ok=True);D={}
for k,(lab,sid,sp,p),t in L:
    best=(-1,)
    for j in range(4):
        a,sr=say(t,sid,sp*[1,.97,1.04,.93][j])
        i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-900):i[-1]+3000]
        if p!=1:a=resample_poly(a,200,int(round(200*p)))
        h=asr(a,sr);q=difflib.SequenceMatcher(None,nn(t),nn(h)).ratio()
        if q>best[0]:best=(q,a,h)
        if q>.95:break
    sf.write(f'v/{k}.wav',best[1],44100);D[k]=[round(len(best[1])/44100,2),t,lab];print(k,round(best[0],2),best[2],flush=True)
json.dump(D,open('v/d.json','w'))
