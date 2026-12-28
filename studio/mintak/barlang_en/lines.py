N=(15,.98,1);O=(17,1.0,1);TW=(7,1.0,1);TH=(26,1.0,1);FO=(20,1.0,1);R=(12,.86,1);X=(17,.7,.72)
def cnt(p,ks,q=1.):
    v=dict(on=O,tw=TW,th=TH,fo=FO,fi=N);w=dict(on='One.',tw='Two.',th='Three.',fo='Four.',fi='Five.');return [(k+p,(v[k][0],q,1),w[k]) for k in ks]
A=('on','tw','th','fo','fi')
L=[("a1",N,"There were five of us in the cave."),("a2",N,"Every ten min its, we counted."),*cnt('1',A),("x1",(14,.65,.8),"Six."),
("b1",N,"Nobody moved."),("on6",O,"Very funny. Again."),*cnt('2',A,1.1),("x2",(14,.72,.85),"Six."),
("c1",N,"The man we came to save had been down there for three days."),("c2",N,"He started to cry."),
("re1",R,"Don't stop counting. When it's quiet, it comes closer."),("re2",R,"The first night, it could only say one."),
("d1",N,"So we climbed, and we counted."),("d2",N,"For two hours, it counted with us."),("d3",N,"Every time, a little closer."),
*cnt('3',('fo','fi'),1.),("x3",(14,.8,.92),"Six."),
("e1",N,"Then, daylight. And a rope."),*cnt('4',A,1.15),("e2",N,"Silence. No six."),("e3",N,"We thought we had lost it."),
("f1",N,"One by one, they pulled us up."),("f2",N,"On the grass, our leader counted one last time."),*cnt('5',('on','tw','th','fo'),1.),("x5",(14,.82,1),"Six."),
("g1",N,"Six people on the grass. Everybody cheered."),("h1",(15,.88,1),"I'm number five."),("h2",(15,.9,1),"I was shouting the whole time."),("sh",(15,.9,1.02),"Five!")]
