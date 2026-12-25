"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,.97,1);K=("anna",0,.95,1.17);P=("berta",6,.98,1);X=("fiu",0,1.0,1.42)
L=[("n1",N,"Az eggyel több ajándékot soha ne bontsd ki!"),("n2",N,"Homályváron ezt minden gyerek tudja."),
("n3",N,"Janka karácsony reggel arra ébredt, hogy megremeg a ház."),("p1",P,"Semmi baj! Csak a hó csúszott le a tetőről."),
("n4",N,"Hárman laktak ott. A fa alatt mégis négy doboz állt."),("n5",N,"A negyediken nem volt név."),
("n6",N,"Janka fölemelte, és jól megrázta. Odabent valaki felsikított."),
("n7",N,"A macska fújni kezdett. De nem a dobozra. A plafonra."),
("n8",N,"Aztán kopogtak. Belülről. Háromszor."),("n9",N,"És a címkén lassan megjelent egy név. Janka."),
("k1",K,"Valaki bent maradt! Ki kell engednem!"),("n10",N,"És meghúzta a masnit."),
("n11",N,"A dobozban egy szoba volt. Pici fa, pici macska, pici kislány."),("n12",N,"Ugyanaz a copf. Ugyanaz a pizsama."),
("x1",X,"Csukd vissza! Kérlek, csukd vissza!"),
("n13",N,"Janka ekkor értette meg a címkét. Nem az állt rajta, hogy kié a doboz."),("n14",N,"Hanem az, hogy ki van benne."),
("n15",N,"És a feje fölött megreccsent a plafon."),
("k2",K,"Ne félj! Nem bántalak."),("n16",N,"Janka óvatosan visszatette a kis fedelet. És várt."),
("n17",N,"Az óriás kislány sokáig nézte. Aztán ő is fölnézett."),("n18",N,"És a plafon lassan visszacsukódott."),
("n19",N,"Az eggyel több ajándékot soha ne bontsd ki! Mert laknak benne."),("k3",K,"És te? Te visszacsuknád?")]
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
