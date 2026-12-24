"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,.97,1);A=("berta",4,.88,.96);K=("anna",0,.92,1.17);M=("berta",3,1,1)
L=[("n1",N,"Szenteste eggyel több tányért teszünk az asztalra."),("n2",N,"De az üres székre ránézni tilos."),
("n3",N,"Vili bekapott egy falatot. A túloldalon is megcsörrent egy villa."),("n4",N,"Vili ivott egy kortyot. A másik pohárban is fogyott a szörp."),
("n5",N,"Aztán kettőt koppantott az asztalra."),("n6",N,"A szék felől is kettő koppant."),
("k1",K,"Nagyi, ki ül ott?"),("a1",A,"Ne nézz oda, kicsim! Valaki, aki nagyon egyedül van."),
("n7",N,"Vili körülnézett. A többiek egy falatot sem ettek."),("n8",N,"Megsajnálta a vendéget. Fogott egy szelet bejglit, és mégis odafordult."),
("k2",K,"Tessék! Boldog karácsonyt!"),("n9",N,"A szék üres volt."),("n10",N,"De a tükörben ült rajta valaki."),("n11",N,"Vili volt az. Egyedül."),
("n12",N,"Megfordult. Sötét volt, és hideg. Három üres szék, három poros tányér."),
("n13",N,"A falon fekete szalag. Nagyi, nagyapa és Ilka néni. A ház három éve üresen állt."),
("a2",A,"Most menj haza, kicsim. Anyád már keres."),("m1",M,"Vili! Vili!"),
("n14",N,"Vili nagyi tányérjára tette a bejglit."),("n15",N,"A kapuból még visszanézett. Az ablakban égett a gyertya."),
("n16",N,"Szenteste eggyel több tányért teszünk az asztalra."),("n17",N,"Annak az egynek, aki még él."),("a3",A,"És te? Te kinek terítenél?")]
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
