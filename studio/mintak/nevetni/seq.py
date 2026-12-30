import json
D=json.load(open('v/d.json'))
SEQ=[('A',[(.0,'n1')],.12),('B',[(.08,'n2')],1.75),('Ca',[(.05,'n3a')],.35),('Cb',[(.05,'n3b')],.35),('Cc',[(.05,'n3c')],.55),
('D',[(.1,'n4a')],.45),('Db',[(.05,'n4b')],1.35),('E',[(.3,'n5')],2.0),('F',[(.1,'n6a')],.2),('Fb',[(.05,'n6b')],1.35),('G',[(.3,'n7')],2.0),
('H',[(.1,'n8')],.75),('I',[(.1,'k1')],.3),('J',[(.15,'n9')],1.15),('K',[(.1,'n10')],1.1),('L',[(.15,'n11')],1.5),('M',[(.25,'m1'),(.5,'m2')],2.5)]
VO={};EN={};SC=[];t=0
for n,ls,post in SEQ:
    s=t
    for g,k in ls:t+=g;VO[k]=t;t+=D[k][0];EN[k]=t
    t=round((t+post)*30)/30;SC.append((n,round(s*30)/30,t))
DUR=t;S0={n:a for n,a,b in SC};S1={n:b for n,a,b in SC}
if __name__=='__main__':print(DUR,[(n,round(b-a,2)) for n,a,b in SC])
