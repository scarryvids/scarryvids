from hang import *
P={'soma':("Hahahaha! <laugh>",0,1.05,1.14),'panna':("Hihihihi! Hahaha!",0,1.08,1.36),'hill':("Ha! Ha! Ha! Ha!",7,.72,.72),'gate':("Hehehehe!",7,.8,.86),'bed':("Hihihihihi!",7,.85,1.0),'inh':("<breath>",0,.8,1.3),'sigh':("<sigh>",0,.95,1.12)}
for k,(t,sid,sp,p) in P.items():
    for j in range(2):
        a,sr=say(t,sid,sp);i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-400):i[-1]+2000];a=resample_poly(a,200,int(200*p));sf.write(f'nev/{k}{j}.wav',a,44100);print(k,j,round(len(a)/44100,2),round(float(abs(a).max()),2),asr(a,44100))
