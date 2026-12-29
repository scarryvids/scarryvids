"""Records the lines. Needs hang.py (copy studio/hang.py here) and an existing folder v/. Voice = (label used by an.py, voice number, tempo, pitch)."""
import os,json
from hang import *
# 9 = narrator, chosen by the owner (keep it). Women 0 2 3 4, men 5 6 7 8; pitch > 1 makes a child.
N=("imre",9,1.0,1);K=("anna",0,.95,1.17);H=("hideg",4,.88,1.08);M=("szorny",7,.9,.84)
L=[("n1",N,"Luca ágya alatt szörny lakik. És ma éjjel fél valamitől."),
("n2",N,"Máskor altatót dúdol Lucának. Mindig hamisan. Ma csak a foga vacogott."),
("k1",K,"Mi a baj?"),("h1",H,"Van valaki a szekrényben. Engedj föl magadhoz!"),
("n3",N,"Luca megsajnálta, és fölemelte a takarót."),
("n4",N,"Valami bebújt mellé. Jéghideg volt a keze."),
("n5",N,"Ekkor kopogtak. A szekrényből. Háromszor."),
("m1",M,"Luca! Kit engedtél föl magadhoz?"),("m2",M,"Én vagyok a te szörnyed! Ő bezárt ide!"),
("h2",H,"Hazudik."),
("n6",N,"A takarón dér kúszott fölfelé. Már Luca nyakánál járt."),
("k2",K,"Az én szörnyem altatót dúdol. Dúdoljatok!"),
("n7",N,"A takaró alól gyönyörű dal szólt. Egyetlen hiba nélkül."),
("n8",N,"A szekrényből pedig egy borzalmasan hamis."),
("k3",K,"Te vagy az!"),
("n9",N,"Luca kinyitotta a szekrényt. Két hatalmas, bozontos kar nyúlt ki érte."),
("n10",N,"De csak megölelték. Aztán berántották a hideget a szekrénybe."),
("n11",N,"Becsapódott az ajtó. Sokáig csend volt."),
("n12",N,"Aztán valaki kijött, és visszabújt az ágy alá."),
("n13",N,"Másnap este Luca megint altatót hallott odalentről."),
("n14",N,"Gyönyörűt. Egyetlen hiba nélkül.")]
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
