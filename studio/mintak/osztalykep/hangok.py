"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,.97,1);A=("berta",3,1,1);K=("anna",0,.9,1.17);B=("fiu",2,.82,1.12)
L=[("n1",N,"Dóri hazavitte az új osztályképet."),("n2",N,"Huszonnégyen járnak az osztályba. A képen huszonöten voltak."),("n3",N,"A hátsó sorban, a szélen, egy sápadt fiú állt."),("n4",N,"Mindenki a kamerába nézett. Ő, Dórira."),
("k1",K,"Anya, ki ez a fiú?"),("a1",A,"Milyen fiú, kicsim?"),("n5",N,"Este Dóri újra elővette a képet."),("n6",N,"A fiú már nem a szélen állt, hanem pont mögötte."),("n7",N,"Dóri a fiókba zárta a fotót."),("n8",N,"Éjfélkor kattant a zár, és a fiók magától kinyílt."),
("n9",N,"A képen a fiú keze már Dóri vállán volt."),("n10",N,"És Dóri a saját vállán is érezte."),("n11",N,"Megfordította a képet. A hátulján ott állt az osztály névsora. A legalján egy halvány név: Bence."),
("b1",B,"Engem is elfelejtettek. Aki észrevesz, helyet cserél velem."),("n12",N,"Dóri hátranézett. A szoba üres volt."),("n13",N,"Amikor újra a képre pillantott, a fiú már nem volt rajta."),("b2",B,"Köszönöm, hogy megláttál."),
("n14",N,"Reggel anya két tányért tett az asztalra. Egyet magának, egyet a fiának."),("a2",A,"Bence, kész a reggeli!"),("n15",N,"Bence mosolyogva leült Dóri helyére."),("n16",N,"A falon ott lógott az osztálykép. A hátsó sorban, a szélen, egy kislány állt."),("n17",N,"Mindenki mosolygott. Ő kiabált."),("kx",K,"Anya! Anya!"),
("a3",A,"Bence, ki ez a kislány?"),("b3",B,"Milyen kislány, anya?"),("k2",K,"Te is észrevetted?")]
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
