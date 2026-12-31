import json
D=json.load(open('v/d.json'))
SEQ=[('A',[(.0,'n1')],.30),('B',[(.05,'n2')],1.35),('C',[(.1,'n3a')],.55),('Cb',[(.15,'n3b')],1.25),
('D',[(.25,'g1')],.45),('Db',[(.05,'g2')],1.15),('E',[(.15,'n5a')],.45),('Eb',[(.05,'n5b')],1.15),
('F',[(.25,'n6a')],.25),('Fb',[(.05,'n6b')],2.55),('Fc',[(2.6,None)],0),('G',[(.35,'n7')],2.6),('H',[(.2,'n8')],2.1),
('I',[(1.0,'n9a')],.45),('Ib',[(.05,'n9b')],1.05),('J',[(.4,'v1')],2.5)]
VO={};EN={};SC=[];t=0
for n,ls,post in SEQ:
    s=t
    for g,k in ls:
        t+=g
        if k:VO[k]=t;t+=D[k][0];EN[k]=t
    t=round((t+post)*30)/30;SC.append((n,round(s*30)/30,t))
DUR=t;S0={n:a for n,a,b in SC};S1={n:b for n,a,b in SC}
if __name__=='__main__':print(DUR,[(n,round(b-a,2)) for n,a,b in SC])
