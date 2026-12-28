"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,1.0,1);K=("anna",0,.95,1.17);O=("berta",7,.88,.95);L_=("fiu",3,.95,1.36);M=("mom",2,1.0,1)
L=[("n1",N,"Marci egy kesztyűért ment a talált tárgyakhoz. Egy húgot kapott vissza."),
("n2",N,"Az öreg pultos letette elé a kesztyűt. Aztán egy másikat. Sokkal kisebbet."),
("o1",O,"A húgodat is kéred?"),("k1",K,"Nekem nincs húgom."),("o2",O,"De volt."),
("n3",N,"És a polcok közül kilépett egy kislány."),("l1",L_,"Marci! Olyan sokáig vártam!"),
("n4",N,"Marcinak eszébe jutott minden. A nevetése. A közös szobájuk. Lili."),
("k2",K,"Hazaviszem!"),("o3",O,"Itt írd alá. Mindennek ára van."),("n5",N,"Marci el sem olvasta."),
("n6",N,"Otthon anya sírva ölelte magához a kislányt."),("m1",M,"Lili! Hol voltál?"),
("n7",N,"Aztán fölnézett Marcira."),("m2",M,"És te ki vagy, kisfiú?"),
("n8",N,"A papíron ez állt: egy testvérért egy testvér."),
("o4",O,"Aki senkinek sem hiányzik, az nálam lakik."),("n9",N,"Marci beült a polcok közé."),
("n10",N,"Másnap megszólalt a csengő. Lili állt ott, kezében Marci kesztyűjével."),
("l2",L_,"Egy kesztyűt találtam. A bátyámat keresem!"),
("n11",N,"Az öreg eléje tolta a papírt. Lili végigolvasta. Aztán megkérdezte:"),("l3",L_,"És magát ki keresi?"),
("n12",N,"Az öreg keze megállt. Ezt még soha nem kérdezte tőle senki."),
("l4",L_,"Akkor magát is visszük!"),("n13",N,"És Lili három nevet írt a papírra."),
("n14",N,"Otthon anya kinyitotta az ajtót. Az öregre nézett. És kiesett a kezéből a bögre."),("m3",M,"Apa? Te vagy az?"),
("n15",N,"Azóta üres a pult."),("n16",N,"De ha csengetsz, valaki még mindig kijön.")]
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
