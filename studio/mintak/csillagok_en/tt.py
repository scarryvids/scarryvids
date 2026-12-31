import sys,uj
from film import *
o=[]
for a in sys.argv[2:]:
    i,u=a.split(':');i=int(i);s,e=SC[i][1:];o.append(cv2.resize(frame(i,min(s+float(u),e-.04)),(324,576),interpolation=cv2.INTER_AREA))
while len(o)%5:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)])[:,:,::-1])
