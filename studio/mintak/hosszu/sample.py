from st import *
def ext(c):
    vg(c,0,0,W,H,[(0,'0a0f24'),(.45,'1c2748'),(.7,'3a3f63'),(1,'20263f')])
    r=random.Random(3)
    for lay,(y,k) in enumerate(((560,'242f50'),(620,'172039'),(668,'0e1427'))):
        x=-40
        while x<W+60:
            h=r.uniform(120,260)*(1+.25*lay);w=h*.32
            for i in range(5):
                yy=y-h+i*h/5.4;ww=w*(.28+.2*i);path(c,[(x,yy-h*.12),(x+ww,yy+h*.22),(x+ww*.35,yy+h*.17),(x-ww*.35,yy+h*.17),(x-ww,yy+h*.22)]);fill(c,k)
                if lay==2 and i:brush(c,[(x-ww*.9,yy+h*.2),(x-ww*.4,yy+h*.08),(x,yy-h*.06)],5,'5b6b93',.5,.1,.1)
            x+=w*r.uniform(.8,1.7)
        c.rectangle(0,y-6,W,400);fill(c,k)
    vg(c,0,655,W,425,[(0,'4a5680'),(.4,'6f7ca6'),(1,'39436a')])
    path(c,[(0,760),(W,716),(W,850),(0,960)]);fill(c,'2a3050');brush(c,[(0,858),(700,822),(1300,794),(1920,778)],5,'8a93b8',.35,1,1)
    for i in range(9):brush(c,[(i*230-80,900-i*9),(i*230+80,892-i*9)],7,'c9cfe4',.18)
    # station
    glow(c,1130,520,900,'ff5a3c',.42,.7);glow(c,1000,760,820,'ffd9a0',.45,.35)
    c.rectangle(1130,470,560,240);fill(c,'39364a',1,4);c.rectangle(1150,500,520,190);fill(c,'ffe1a4')
    for x in range(1150,1670,104):c.rectangle(x,500,104,190);line(c,6,'3a3040')
    for i in range(26):x=1160+r.random()*490;h=r.uniform(24,62);c.rectangle(x,688-h,r.uniform(14,34),h);fill(c,r.choice(['c86a3a','8f4038','b98d4a','5c6f68']),.75)
    path(c,[(1120,470),(1700,470),(1722,440),(1098,440)]);fill(c,'d9e0f2',1,4)
    # clerk's silhouette in the window
    el(c,1452,596,13,16);fill(c,'2a1c20');path(c,[(1422,690),(1426,634),(1440,614),(1464,614),(1480,634),(1484,690)]);fill(c,'2a1c20')
    for x in(640,980):c.rectangle(x-13,420,26,400);fill(c,'8f96b4',1,4);c.rectangle(x+2,420,11,400);fill(c,'5c6386')
    path(c,[(420,330),(1190,330),(1230,360),(1230,424),(420,424)]);fill(c,'b23a2c',1,5);c.rectangle(420,398,810,26);fill(c,'f1ede0',1,3);path(c,[(410,330),(436,304),(1180,304),(1202,330)]);fill(c,'e6ecf8',1,4)
    path(c,[(420,424),(1230,424),(1160,452),(480,452)]);fill(c,'fff3d2');c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(50);c.move_to(690,384);c.set_source_rgb(1,.95,.86);c.show_text('BENZIN');c.fill()
    path(c,[(480,452),(1160,452),(1330,860),(300,860)]);fill(c,'ffe6b0',.13)
    for x in(730,880):
        c.rectangle(x,640,74,170);fill(c,'d8d4d0',1,4.5);c.rectangle(x+44,640,30,170);fill(c,'9a94a2');c.rectangle(x+10,660,52,38);fill(c,'1c2c30',1,3);c.rectangle(x+14,666,32,10);fill(c,'62e0a0');c.rectangle(x,716,74,16);fill(c,'b23a2c');brush(c,[(x+74,680),(x+104,716),(x+96,780),(x+76,786)],6,INK,1,1,1)
    c.rectangle(690,808,300,20);fill(c,'c4cbe0',1,4)
    # price tower
    c.rectangle(222,250,30,560);fill(c,'4b5274',1,4);c.rectangle(130,180,214,230);fill(c,'b23a2c',1,5);c.rectangle(148,250,178,140);fill(c,'14182c',1,3);c.set_font_size(42);c.set_source_rgb(1,.72,.3)
    for i,s in enumerate(('95  649','D   661')):c.move_to(162,302+i*58);c.show_text(s)
    c.fill();c.set_font_size(38);c.set_source_rgb(1,.95,.88);c.move_to(170,232);c.show_text('NYITVA');c.fill();glow(c,238,320,300,'ff7a50',.35)
def car(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);glow(c,-300,-40,560,'fff0c0',.6,.45);path(c,[(-250,-70),(-1000,-40),(-1000,110),(-250,0)]);g=C.LinearGradient(-250,0,-1000,0);g.add_color_stop_rgba(0,1,.95,.78,.30);g.add_color_stop_rgba(1,1,.95,.78,0);c.set_source(g);c.fill()
    P=[(-262,0),(-268,-62,-240,-86,-150,-94),(-96,-150,-60,-168,40,-168),(120,-168,160,-140,196,-98),(250,-92,268,-70,264,0)];path(c,P);fill(c,'2c4a4c',1,5);path(c,[(-266,-40),(266,-40),(264,0),(-262,0)]);fill(c,'1b3036')
    path(c,[(-128,-96),(-84,-142,-60,-152,-14,-152),(-14,-96)]);fill(c,'8fa6b8',1,4);path(c,[(4,-96),(4,-152),(90,-152,130,-134,166,-98)]);fill(c,'6d8398',1,4);path(c,[(-120,-96),(-96,-122),(-60,-152),(-44,-152),(-92,-96)]);fill(c,'e6f0f8',.5)
    path(c,[(-96,-150),(-60,-172,-10,-180,40,-180),(120,-180,150,-160,176,-120),(120,-166,20,-172,-96,-150)]);fill(c,'eef3fc',1,3)
    for q in(-150,150):el(c,q,2,50,50);fill(c,'11131f',1,4);el(c,q,2,26,26);fill(c,'8c93a8',1,3)
    el(c,-258,-56,12,15);fill(c,'fffbe0');c.restore()
def shop(c):
    vg(c,0,0,W,H,[(0,'5a6a70'),(.6,'748078'),(1,'4a5058')]);c.rectangle(0,0,W,120);fill(c,'8c9890')
    for x in(260,960,1660):c.rectangle(x-190,40,380,44);fill(c,'fbfff0');glow(c,x,62,560,'eafff0',.5,.6)
    r=random.Random(7)
    for y in(250,430,610):
        for x0,x1 in((0,560),(1360,1920)):
            x=x0+8
            while x<x1-30:
                w=r.uniform(26,58);h=r.uniform(80,140);k=r.choice(['c65a38','d9a23c','3f7a6a','8a3a48','4a6a9a','d8cfb8','6a4a7a']);c.rectangle(x,y+150-h,w,h);fill(c,k,1,3);c.rectangle(x+w*.62,y+150-h,w*.38,h);fill(c,'1a1626',.3);c.rectangle(x+4,y+150-h*.62,w-8,h*.24);fill(c,'f2ead8',.75);x+=w+4
            c.rectangle(x0,y+150,x1-x0,22);fill(c,'9aa2a2',1,4);c.rectangle(x0,y+172,x1-x0,16);fill(c,'20202e',.4)
    c.rectangle(600,190,720,560);fill(c,'121a34',1,8);vg(c,612,202,696,536,[(0,'0e1630'),(1,'2c3a60')]);glow(c,960,420,420,'ff6a48',.35);c.rectangle(954,190,12,560);fill(c,'9aa2a2',1,3)
def counter(c):
    c.rectangle(0,930,W,40);fill(c,'b98a5c',1,5);c.rectangle(0,970,W,120);fill(c,'7c5440');c.rectangle(1330,760,300,170);fill(c,'2b2f3c',1,5);c.rectangle(1348,776,264,120);fill(c,'0f1b22',1,3);glow(c,1480,836,260,'60d0ff',.35)
    for i,k in enumerate(('d9a23c','c65a38','3f7a6a')):c.rectangle(300+i*66,850,54,80);fill(c,k,1,4);c.rectangle(334+i*66,850,20,80);fill(c,'1a1626',.35)
def night(c):
    vg(c,0,0,W,H,[(0,'070c1c'),(1,'1e2844')]);glow(c,300,420,640,'ff6a40',.5);glow(c,1500,300,420,'ffd090',.35)
def under(c):
    vg(c,0,0,W,H,[(0,'2c2028'),(.5,'1a141e'),(1,'0c0a12')]);c.rectangle(0,0,W,110);fill(c,'5a3c30',1,8);vg(c,0,110,W,200,[(0,'08060c',.8),(1,'08060c',0)])
    for x in(210,1640):c.rectangle(x,110,60,970);fill(c,'3c2a2c',1,6);c.rectangle(x+36,110,24,970);fill(c,'20161c')
    r=random.Random(5)
    for i in range(7):x=290+i*30 if i<4 else 1380+i*34;c.rectangle(x,820,150,240-i*14);fill(c,r.choice(['6a5040','54463e','4a3c3a']),1,5)
