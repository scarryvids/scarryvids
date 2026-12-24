"""Vertical teaser Short cut from the long film (about 45 s). Usage, in a copy of this folder:
   ALLO=1 python3 rovid.py info | t 0 9 .6 t.jpg | full        (needs v/d.json from hangok.py)
Focus x (4th value) is the point of the landscape picture that lands in the middle of the phone screen; about 607 px are visible."""
import os;os.environ['ALLO']='1'
import film as M
from film import *
def X_more(c,t,u,d):
    c.save();c.identity_matrix();c.rectangle(0,0,OW,OH);fill(c,'0a0610');glow(c,540,820,900,'e8402c',.35);k=1+.02*sin(t*6)
    for s,y,z,q in(('A VÉGÉT',700,120,'ffffff'),('A HOSSZÚ',850,120,'ff3b28'),('VIDEÓBAN',1000,120,'ff3b28'),('NÉZD MEG!',1150,120,'ffffff')):txt(c,s,540,y,z*k,q,a=ss(u,.05,.35))
    c.restore()
M.build([(X_ext(car_='in'),[(.15,'a6')],.3,700),(X_drvdoor,[(.3,'a7')],.3),(X_drv('ad1',1),[(.2,'ad1')],.4,1000),(X_clerk(((-.3,0),(-.2,0)),.4,0,.1,shake=1,turn=(-.2,-.2)),[(.2,'a8')],.3),
(X_ext(1.12,.012,'in',cx=900,cy=640),[(.5,'a10')],.3,700),(X_drv('ad2',0,1),[(.3,'ad2')],.8,1000),(X_tilt,[(.2,'a11')],.5),(X_duo(),[(.3,'a16')],.2,960),(X_cctv('01:15',enter=1),[(.4,'a17')],.4,1330),(X_shush,[],1.6),(X_more,[],2.4)])
if __name__=='__main__':M.main()
