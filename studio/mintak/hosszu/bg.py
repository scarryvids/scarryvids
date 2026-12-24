from sample import *
def F_(c,b=1):c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL)
def txt(c,s,x,y,z,k,an=.5,font=None,a=1):
    F_(c) if not font else c.select_font_face(font);c.set_font_size(z);e=c.text_extents(s);c.move_to(x-e[4]*an,y);col(c,k,a);c.show_text(s);c.new_path()
def rrect(c,x,y,w,h,r):
    c.new_path()
    for a,b,s in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(a,b,r,math.radians(s),math.radians(s+90))
    c.close_path()
def firs(c,y,k,n=20,h=(140,280),seed=3,edge=None,x0=-40,x1=W+60):
    r=random.Random(seed);x=x0
    while x<x1:
        hh=r.uniform(*h);w=hh*.32
        for i in range(5):
            yy=y-hh+i*hh/5.4;ww=w*(.28+.2*i);path(c,[(x,yy-hh*.12),(x+ww,yy+hh*.22),(x+ww*.35,yy+hh*.17),(x-ww*.35,yy+hh*.17),(x-ww,yy+hh*.22)]);fill(c,k)
            if edge and i:brush(c,[(x-ww*.9,yy+hh*.2),(x-ww*.4,yy+hh*.08),(x,yy-hh*.06)],max(3,hh*.02),edge,.6,.1,.1)
        x+=w*r.uniform(.8,1.7)
def dawn(c):ext(c);vg(c,0,0,W,H,[(0,'f0a070',.35),(.5,'ffc890',.42),(1,'c0a0c0',.25)])
def shopdoor(c):
    vg(c,0,0,W,H,[(0,'75847f'),(1,'4a5254')]);c.rectangle(0,900,W,180);fill(c,'5c5650',1,5)
    for x in(200,960,1720):c.rectangle(x-190,30,380,40);fill(c,'fbfff0');glow(c,x,50,520,'eafff0',.4,.5)
    c.rectangle(620,130,680,780);fill(c,'9aa4a4',1,8);c.rectangle(650,160,620,740);fill(c,'0e1630',1,5);vg(c,655,165,610,730,[(0,'0c1430'),(.75,'2a365c'),(1,'7a86ac')]);glow(c,960,420,420,'ff6a48',.35);c.rectangle(950,160,20,740);fill(c,'9aa4a4',1,4)
    for q in(-1,1):c.rectangle(960+q*46-8,480,16,150);fill(c,'d8dcd8',1,4)
    r=random.Random(9)
    for x0,x1 in((0,560),(1360,1920)):
        for y in(300,500,700):
            x=x0+10
            while x<x1-40:
                w=r.uniform(34,66);h=r.uniform(90,140);k=r.choice(['c65a38','d9a23c','3f7a6a','8a3a48','4a6a9a','d8cfb8']);c.rectangle(x,y+150-h,w,h);fill(c,k,1,4);c.rectangle(x+w*.6,y+150-h,w*.4,h);fill(c,'1a1626',.3);x+=w+5
            c.rectangle(x0,y+150,x1-x0,24);fill(c,'9aa2a2',1,4)
def bell(c,t,t0):
    a=.5*sin((t-t0)*22)*math.exp(-(t-t0)*1.6) if t>t0 else 0;c.save();c.translate(960,136);c.rotate(a);path(c,[(-10,0),(10,0),(34,56),(-34,56)]);fill(c,'e0b040',1,5);el(c,0,60,9,9);fill(c,'8a6420',1,3);c.restore()
def wall(c,k1='6a7470',k2='3e4648'):vg(c,0,0,W,H,[(0,k1),(1,k2)])
def clock(c,h,m,t):
    el(c,960,520,330,330);fill(c,'2a2e38',1,8);el(c,960,520,292,292);fill(c,'f0ece0',1,5)
    c.save();el(c,960,520,292,292);c.clip();path(c,[(1010,180),(1300,180),(1300,860),(1110,860),(1180,520)]);fill(c,'b8b4b4');c.restore()
    for i in range(12):a=i*pi/6;w=14 if i%3==0 else 7;brush(c,[(960+250*sin(a),520-250*cos(a)),(960+280*sin(a),520-280*cos(a))],w,INK,1,1,1)
    for a,l,w,k in(((h+m/60)*pi/6,150,20,INK),(m*pi/30,226,13,INK),((math.floor(t*1)%60)*pi/30,240,5,'c03a2c')):brush(c,[(960-30*sin(a),520+30*cos(a)),(960+l*sin(a),520-l*cos(a))],w,k,1,1,.6)
    el(c,960,520,14,14);fill(c,'c03a2c',1,3)
def paper(c):
    vg(c,0,0,W,H,[(0,'2a2026'),(1,'100c14')])
    for i in range(7):c.rectangle(0,i*165,W,158);fill(c,'3c2a26' if i%2 else '35241f',1,4)
    glow(c,960,520,900,'ffd9a0',.22)
    c.save();c.translate(960,530);c.rotate(-.05);c.rectangle(-470,-250,940,500);fill(c,'0a070c',.5);c.translate(-14,-16);path(c,[(-470,-250),(470,-262),(462,246),(-250,250),(-478,232)]);fill(c,'efe6d0',1,5)
    for i in range(6):c.new_path();c.move_to(-430,-150+i*70);c.line_to(430,-158+i*70);line(c,2.5,'9ab0c8',.7)
    path(c,[(180,-258),(470,-262),(462,246),(250,247)]);fill(c,'c8bca8',.35);c.restore()
def handtxt(c,lines,k,p=1,k_='243058'):
    c.save();c.translate(946,514);c.rotate(-.05);c.select_font_face('Comic Relief');N=sum(map(len,lines));n=int(N*cl(p))
    for i,s in enumerate(lines):
        c.set_font_size(k);e=c.text_extents(s);c.move_to(-e[4]/2,-30+i*k*1.35);col(c,k_);c.show_text(s[:max(0,n)]);n-=len(s)
    c.restore()
def office(c):
    wall(c,'2a3440','12161e');r=random.Random(4)
    for y in(260,480):
        for i in range(24):x=40+i*78;h=r.uniform(120,150);c.rectangle(x,y-h+150,58,h);fill(c,r.choice(['3a4a5a','5a3a3a','4a5a48','5a5040']),1,4)
        c.rectangle(0,y+150,W,20);fill(c,'4a4440',1,4)
    glow(c,960,1000,1000,'70b8ff',.4,.8)
def cabin(c):
    vg(c,0,0,W,H,[(0,'0a1026'),(.5,'22305a'),(.72,'4a5688'),(1,'2a3458')]);r=random.Random(8)
    for i in range(110):el(c,r.uniform(0,W),r.uniform(0,480),1.8,1.8);fill(c,'ffffff',r.uniform(.2,.8))
    el(c,1500,190,62,62);fill(c,'f4efd8');glow(c,1500,190,340,'dfe6ff',.4);el(c,1482,176,12,10);fill(c,'d8d2b8')
    path(c,[(0,640),(220,420),(380,520),(620,300),(860,520),(1100,380),(1380,560),(1640,360),(1920,560),(1920,800),(0,800)]);fill(c,'2c3a66');path(c,[(560,356),(620,300),(700,374),(650,392),(620,366),(592,398)]);fill(c,'aab6dc');path(c,[(1590,394),(1640,360),(1720,410),(1660,430),(1634,404)]);fill(c,'aab6dc')
    firs(c,720,'16203c',edge=None,seed=5);firs(c,780,'0e162c',h=(200,340),seed=11,edge='6a7ab0');vg(c,0,770,W,310,[(0,'7a88b8'),(1,'46527e')])
    glow(c,900,760,620,'ffb060',.42,.55)
    for i in range(8):c.rectangle(640,540+i*32,560,32);fill(c,'5c3a28' if i%2 else '69442e',1,4);el(c,640,556+i*32,15,15);fill(c,'8a6040',1,3.5);el(c,1200,556+i*32,15,15);fill(c,'5c3a28',1,3.5)
    path(c,[(660,540),(920,330),(1180,540)]);fill(c,'543424',1,5);path(c,[(570,560),(908,286),(932,286),(1270,560),(1236,560),(920,318),(606,560)]);fill(c,'e4eaf8',1,5);path(c,[(930,290),(1270,560),(1236,560),(920,318)]);fill(c,'aab4d4')
    c.rectangle(1050,300,56,120);fill(c,'4a4650',1,4);c.rectangle(1042,288,72,20);fill(c,'e4eaf8',1,4)
    for x in(690,1040):c.rectangle(x,600,110,96);fill(c,'ffd47e',1,7);brush(c,[(x+55,600),(x+55,696)],7,INK,1,1,1);brush(c,[(x,648),(x+110,648)],7,INK,1,1,1)
    c.rectangle(856,610,110,186);fill(c,'3a2418',1,6);el(c,948,706,6,6);fill(c,'e0b040')
    path(c,[(600,800),(1240,800),(1300,836),(540,836)]);fill(c,'c4cee8',1,4);c.rectangle(1440,650,190,150);fill(c,'4a3024',1,5);path(c,[(1420,660),(1535,590),(1650,660)]);fill(c,'e4eaf8',1,5)
def smoke(c,t):
    for i in range(7):
        q=((t*.16+i/7)%1);el(c,1078+q*90+14*sin(t+i),290-q*240,14+q*52,12+q*40);fill(c,'aab4d0',.30*(1-q))
def logs(c,x,y,w,h,dk=1):
    for i in range(int(h/74)+1):
        c.rectangle(x,y+i*74,w,74);fill(c,'7a4c32' if i%2 else '6e432c',1,5);c.rectangle(x,y+i*74+48,w,26);fill(c,'4a2c20',.55)
def cabinin(c):
    logs(c,0,0,W,900);c.rectangle(0,890,W,190);fill(c,'4a2e20',1,6);glow(c,430,760,1000,'ff9a40',.45)
    c.rectangle(170,300,520,590);fill(c,'6a625e',1,7);r=random.Random(2)
    for y in range(300,890,74):
        x=170-(y//74%2)*50
        while x<690:
            w=r.uniform(80,130)
            if x+w>174:a=max(x,172);b=min(x+w,688);c.rectangle(a,y,b-a,72);fill(c,r.choice(['7a716a','6c645f','857b72']),1,4)
            x+=w
    path(c,[(260,890),(260,620),(260,540,600,540,600,620),(600,890)]);fill(c,'1a0e10',1,7);c.rectangle(140,270,580,40);fill(c,'5a3626',1,6)
    c.rectangle(1180,170,430,360);fill(c,'0e1630',1,14);vg(c,1190,180,410,340,[(0,'0c1430'),(1,'34426e')]);brush(c,[(1395,170),(1395,530)],16,'4a2c20',1,1,1);brush(c,[(1180,350),(1610,350)],16,'4a2c20',1,1,1);c.rectangle(1160,524,470,30);fill(c,'5a3626',1,5)
def fire(c,t,x=430,y=884,s=1):
    glow(c,x,y-90,420*s,'ff8a30',.45+.08*sin(t*9)+.05*sin(t*23))
    for k,h,w in(('e0481c',250,120),('ff8a24',185,84),('ffd45a',110,50)):
        for q in(-1,0,1):
            hh=h*s*(.72+.28*abs(sin(t*(3.1+q)+q*2+h)))*(1 if q==0 else .72);xx=x+q*w*.72*s;sw=16*sin(t*6+q*2+h);path(c,[(xx-w*.55*s,y),(xx-w*.7*s,y-hh*.4,xx-w*.1*s+sw,y-hh*.5,xx+sw,y-hh),(xx+w*.2*s+sw,y-hh*.55,xx+w*.75*s,y-hh*.35,xx+w*.55*s,y)]);fill(c,k)
    for a in(-.12,.14):c.save();c.translate(x,y-8);c.rotate(a);rrect(c,-130*s,-22*s,260*s,38*s,16);fill(c,'5a3424',1,5);c.restore()
def cabindoor(c):
    logs(c,0,0,W,1000);c.rectangle(0,980,W,100);fill(c,'3a2418',1,6);c.rectangle(600,60,720,940);fill(c,'3e261a',1,10);vg(c,640,100,640,890,[(0,'0a1026'),(.7,'2c3862'),(.72,'7a88b8'),(1,'5a689a')]);c.save();c.rectangle(640,100,640,890);c.clip();firs(c,740,'0e162c',h=(200,420),seed=6,edge='5a6a9c',x0=600,x1=1330);c.restore();path(c,[(1280,100),(1560,20),(1560,1060),(1280,990)]);fill(c,'5e3a28',1,8)
    for y in(300,560,820):brush(c,[(1284,y),(1558,y+(y-540)*.09)],5,INK,.7,1,1)
def bedroom(c):
    vg(c,0,0,W,H,[(0,'141a34'),(1,'0a0e1e')])
    for i in range(14):c.rectangle(0,i*74,W,70);fill(c,'222a48' if i%2 else '1e2542',1,4)
    c.rectangle(1240,120,360,380);fill(c,'31406e',1,14);vg(c,1250,130,340,360,[(0,'5a6ca4'),(1,'8c9ccc')]);brush(c,[(1420,120),(1420,500)],14,'161c34',1,1,1);brush(c,[(1240,310),(1600,310)],14,'161c34',1,1,1);path(c,[(1250,500),(1600,500),(1300,1080),(700,1080)]);fill(c,'9ab0f0',.10)
def bed(c,x,y,s,emp=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-330,-150,40,330);fill(c,'2a2036',1,6);c.rectangle(300,-60,34,240);fill(c,'2a2036',1,6);rrect(c,-300,-40,610,150,30);fill(c,'46507e',1,6);rrect(c,-290,-80,190,80,34);fill(c,'8a96c4',1,5)
    path(c,[(-120,-60),(-20,-110 if not emp else -52,190,-100 if not emp else -60,300,-46),(312,110),(-130,110)]);fill(c,'5c4a78',1,6)
    if emp:path(c,[(-100,-44),(20,-58,180,-58,270,-40),(250,20,180,44,60,40),(-40,40,-96,10,-100,-44)]);fill(c,'dfe8ff',.85)
    c.restore()
def tracks(c):
    vg(c,0,0,W,H,[(0,'8a9cc8'),(.4,'d8c8d8'),(1,'e8ecf8')]);firs(c,470,'5a6890',h=(160,300),seed=5);firs(c,540,'2c3a5c',h=(240,420),seed=12,edge='c8d2ec');vg(c,0,530,W,550,[(0,'c4cee6'),(1,'f0f4fc')]);path(c,[(0,700),(700,640,1300,760,1920,680),(1920,1080),(0,1080)]);fill(c,'e6ecf8',.8)
    for i in range(17):
        q=(i/16)**1.9;y=556+q*560;x=1010+60*sin(i*.6)*(1-q*.4)-q*60+(18+q*74)*(1 if i%2 else -1);s=.12+q*1.0;el(c,x,y,30*s,52*s,.05);fill(c,'7a8cb8',1);el(c,x+5*s,y+7*s,22*s,40*s,.05);fill(c,'5a6c9c')
def frost(c):
    for x,y,w,h in((0,0,W,60),(0,1020,W,60),(0,0,70,H),(1850,0,70,H),(925,0,70,H)):c.rectangle(x,y,w,h);fill(c,'5a3a28',1,7)
    r=random.Random(1)
    for i in range(90):
        x=r.choice([r.uniform(60,300),r.uniform(760,930),r.uniform(990,1140),r.uniform(1640,1860)]);y=r.choice([r.uniform(50,190),r.uniform(850,1030)]);glow(c,x,y,r.uniform(40,120),'ffffff',.35)
def attic(c):
    vg(c,0,0,W,H,[(0,'3a261c'),(1,'140c0c')])
    for i in range(9):
        x0=lerp(-500,W+500,i/9);x1=lerp(-500,W+500,(i+1)/9);path(c,[(x0,0),(x1,0),(lerp(960,x1,.35),1080),(lerp(960,x0,.35),1080)]);fill(c,'5a3a2a' if i%2 else '4e3224',1,5)
    path(c,[(600,250),(1320,250),(1210,690),(710,690)]);fill(c,'2a1812',1,12)
def hatch(c,o,t):
    path(c,[(622,268),(1298,268),(1196,672),(724,672)]);fill(c,'050308')
    if o>.3:
        for x in(930,990):el(c,x,500+4*sin(t*3),4.5,4.5);fill(c,'e8f0ff',(o-.3)*1.3)
    d=o*150;path(c,[(622,268-d*.1),(1298,268-d*.1),(1196+d*.1,672-d),(724-d*.1,672-d)]);fill(c,'6e4833',1,7)
    for q in(.33,.66):brush(c,[(lerp(622,1298,q),268),(lerp(724,1196,q),672-d)],5,INK,.8,1,1)
    el(c,960,610-d,20,14);fill(c,'2a1812',1,5)
def block(c):
    vg(c,0,0,W,H,[(0,'0c1128'),(.6,'2a3158'),(1,'3a3a5a')]);r=random.Random(3)
    for x,w,h,k in((-60,420,560,'171d38'),(1500,520,620,'171d38')):
        c.rectangle(x,860-h,w,h);fill(c,k)
        for a in range(int(w/64)):
            for b in range(int(h/70)):
                if r.random()<.3:c.rectangle(x+24+a*64,880-h+b*70,28,34);fill(c,'d9a050',.6)
    c.rectangle(430,60,1000,820);fill(c,'5e6588',1,7);c.rectangle(1190,60,240,820);fill(c,'454b6c')
    for f in range(10):
        y=84+f*78
        for a in range(8):
            x=470+a*118;L=r.random()<.42;c.rectangle(x,y,72,48);fill(c,('ffcf7a' if r.random()<.75 else 'b8d4e8') if L else '20264a',1,4)
            if L:c.rectangle(x+4,y+4,20,40);fill(c,'e09a48',.8)
        c.rectangle(430,y+58,1000,8);fill(c,'3c4264')
    c.rectangle(890,770,130,110);fill(c,'ffd890',1,6);c.rectangle(860,744,190,26);fill(c,'e4eaf8',1,5);vg(c,0,870,W,210,[(0,'8c98c0'),(1,'4c5680')]);glow(c,955,860,420,'ffd890',.45,.5)
    for x in(250,1640):c.rectangle(x,420,14,470);fill(c,'2a2e48',1,4);glow(c,x+60,440,320,'ffe0a0',.6);c.rectangle(x,414,90,16);fill(c,'2a2e48',1,4)
def corr34(c):
    vg(c,0,0,W,H,[(0,'5a6858'),(.55,'6e7c68'),(.56,'4a6a60'),(1,'35504a')]);c.rectangle(0,590,W,10);fill(c,INK);c.rectangle(0,960,W,120);fill(c,'5a5650',1,6)
    for x in range(0,W,160):brush(c,[(x,960),(960+(x-960)*1.35,1080)],4,INK,.5,1,1)
    c.rectangle(690,120,540,850);fill(c,'3a2c28',1,8);glow(c,960,80,700,'e8ffd8',.32,.6);c.rectangle(840,14,240,40);fill(c,'f4ffe8',1,5)
    for x in(170,1600):c.rectangle(x-110,180,330,790);fill(c,'5c4434',1,8);c.rectangle(x-80,220,270,300);fill(c,'4e392c',1,5);c.rectangle(x-80,560,270,360);fill(c,'4e392c',1,5)
def door34(c,o,name='',lit=1):
    if o>0:
        c.rectangle(720,150,480,820);fill(c,'2a1812');vg(c,720,150,480,820,[(0,'c88a48',lit),(1,'8a4c2c',lit)]);glow(c,960,560,460,'ffd080',.55*lit)
    w=480*(1-.80*o);path(c,[(720,150),(720+w,150-60*o),(720+w,970+80*o),(720,970)]);fill(c,'8a4a34',1,8)
    if o<.5:
        rrect(c,760,200,w-80,310,8);fill(c,'7a3e2c',1,5);rrect(c,760,560,w-80,360,8);fill(c,'7a3e2c',1,5);el(c,720+w-34,560,15,15);fill(c,'e0b040',1,4);txt(c,'34',720+w/2,300,86,'f0d8a0');rrect(c,720+w/2-120,350,240,62,6);fill(c,'e8dcc0',1,5)
        if name:txt(c,name,720+w/2,393,31,INK)
        el(c,720+w/2,470,13,13);fill(c,'1a1210',1,4)
    c.rectangle(1262,470,44,70);fill(c,'d8d4c8',1,4);el(c,1284,506,12,12);fill(c,'c03a2c',1,3)
def bag(c,x,y,n=1):
    for i in range(n):xx=x+(i-(n-1)/2)*112;path(c,[(xx-48,y-120),(xx+48,y-120),(xx+54,y),(xx-54,y)]);fill(c,'b98a5c',1,5);path(c,[(xx+14,y-120),(xx+48,y-120),(xx+54,y),(xx+20,y)]);fill(c,'8a6040',.8);el(c,xx-10,y-62,17,17);fill(c,'e8dcc0',1,3);[brush(c,[(xx-10+q*13,y-134),(xx-4+q*13,y-150),(xx-10+q*13,y-168)],3,'ffffff',.4) for q in(-1,1)]
def plate(c):
    vg(c,0,0,W,H,[(0,'8a4a34'),(1,'5c2e22')]);[brush(c,[(0,y),(700,y+20*sin(y)),(1920,y+8)],5,'4a2218',.5,1,1) for y in range(60,1080,120)];rrect(c,410,350,1100,340,22);fill(c,'2a1410',.6);rrect(c,400,336,1100,340,22);fill(c,'e8dcc0',1,9);path(c,[(1160,340),(1480,340),(1494,670),(1060,670)]);fill(c,'b8a888',.45)
    for x in(450,1450):
        for y in(384,628):el(c,x,y,15,15);fill(c,'b08a40',1,4);brush(c,[(x-9,y-7),(x+9,y+7)],4,INK,1,1,1)
def dining(c):
    vg(c,0,0,W,H,[(0,'6a4636'),(.7,'8a5a3e'),(1,'4a2c22')])
    for x in range(0,W,120):c.rectangle(x,0,60,820);fill(c,'7a5240',.45)
    glow(c,960,560,1000,'ffc060',.45);r=random.Random(5)
    for x,y,w,h in((150,130,150,190),(340,90,190,150),(340,270,120,150),(1390,110,130,170),(1560,90,200,150),(1560,270,140,180),(850,60,220,170)):c.rectangle(x,y,w,h);fill(c,'c89a4a',1,6);c.rectangle(x+14,y+14,w-28,h-28);fill(c,'d8c8a8',1,3);el(c,x+w/2,y+h*.43,w*.13,w*.16);fill(c,'b07a58');path(c,[(x+w*.27,y+h-15),(x+w*.34,y+h*.62),(x+w*.66,y+h*.62),(x+w*.73,y+h-15)]);fill(c,'2f5a8a')
def dtable(c,t):
    c.rectangle(-20,850,W+40,60);fill(c,'f0e6d4',1,6);c.rectangle(-20,906,W+40,200);fill(c,'c8b8a0',1,5)
    for x in range(60,W,190):brush(c,[(x,910),(x-10,1000),(x+6,1080)],5,'9a8870',.6)
    for x in(480,960,1440):
        el(c,x,858,120,26);fill(c,'ffffff',1,5);el(c,x,850,92,18);fill(c,'e8a040',1,4)
        for q in(-1,1):p=(t*.5+x*.01+q*.3)%1;brush(c,[(x+q*24,836-p*30),(x+q*24+12*sin(t*2+x),800-p*50),(x+q*24-6,760-p*60)],6,'ffffff',.35*(1-p),.1,.1)
    c.rectangle(1172,700,34,150);fill(c,'f4ecd8',1,5);h=50+6*sin(t*11);glow(c,1189,670,300,'ffd070',.5+.05*sin(t*13));path(c,[(1176,698),(1168,676,1186,666,1189+4*sin(t*7),698-h),(1196,668,1210,678,1202,698)]);fill(c,'ffc040');path(c,[(1182,698),(1180,686,1188,680,1189,676),(1196,684,1196,690,1196,698)]);fill(c,'fff4c0')
def phone(c,app,rows,t,shake=0):
    vg(c,0,0,W,H,[(0,'141a2c'),(1,'06080f')]);glow(c,960,520,900,'6aa0ff',.30);c.save();c.translate(960+shake*5*sin(t*60),540);c.rotate(-.04);path(c,[(150,260),(330,150,420,260,430,420),(520,700),(60,700)]);fill(c,'c88a68',1,6);rrect(c,-250,-500,500,1010,52);fill(c,'0a0c12',1,7);rrect(c,-226,-474,452,958,34);fill(c,'eef0f4');c.rectangle(-226,-420,452,84);fill(c,'e0622c');txt(c,app,0,-364,40,'ffffff')
    y=-300
    for s,z,k in rows:
        if s=='-':c.rectangle(-190,y+8,380,3);fill(c,'b8bcc8');y+=40;continue
        txt(c,s,-196,y+z,z,k,0);y+=z*1.45
    path(c,[(-300,140),(-330,60,-250,40,-214,90),(-190,140,-200,200,-250,230),(-330,300,-420,420,-430,700),(-560,700),(-540,400,-420,240,-300,140)]);fill(c,'e3b48e',1,6);c.restore()
def frames(c,lev,t,draw):
    vg(c,0,0,W,H,[(0,'6a4636'),(1,'3a221a')]);[ (c.rectangle(x,0,60,H),fill(c,'7a5240',.4)) for x in range(0,W,120)]
    for i,(x,y,w,h,k,z) in enumerate(((90,150,500,640,('8ab0d8','4a78a8'),'BALLAGÁS'),(710,90,500,640,('f0c878','4a98b8'),'NYARALÁS'),(1330,170,500,640,('e89a9a','8a4a6a'),'SZÜLETÉSNAP'))):
        c.rectangle(x-6,y+16,w+30,h+20);fill(c,'0a0508',.45);c.rectangle(x,y,w,h);fill(c,'c89a4a',1,8);c.rectangle(x+34,y+34,w-68,h-68);fill(c,'f0e6d0',1,5);c.save();c.rectangle(x+50,y+50,w-100,h-150);c.clip();vg(c,x,y,w,h,[(0,k[0]),(1,k[1])]);draw(i,x+w/2,y+250);c.restore();txt(c,z,x+w/2,y+h-52,34,'5a3a28',font='Comic Relief')
def manager(c):
    wall(c,'c8bca0','8a7c68');r=random.Random(6)
    for y in(120,340,560):
        for i in range(22):x=30+i*86;h=170;c.rectangle(x,y,66,h);fill(c,r.choice(['4a6a8a','8a4a3a','4a7a5a','b08a40']),1,5);c.rectangle(x+14,y+30,38,60);fill(c,'f0ece0',1,3)
        c.rectangle(0,y+170,W,22);fill(c,'7a5a40',1,5)
def fig(c,x,y,h,top,leg,skin='d8b09a',hr='2b1d1c',t=0,walk=0,flip=1,bagk=None,dark=0,hat=None,lh=None):
    """whole person, 7.5 heads tall, feet at y"""
    u=h/7.5;c.save();c.translate(x,y);c.scale(flip,1);ph=t*2*pi;el(c,0,0,u*1.5,u*.18);fill(c,'0a0c18',.4)
    def L(P,w,k):
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
        for ww,q in((w+u*.12,INK),(w,k)):c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];col(c,q);c.set_line_width(ww);c.stroke()
    for q in(1,-1):
        a=sin(ph)*q*walk;f=(a*u*1.5+q*u*.22*(1-walk),-max(0,cos(ph)*q)*u*.5*walk);L([(q*u*.18,-u*3.6),(a*u*.9+q*u*.2,-u*1.85),(f[0],f[1]-u*.15)],u*.52,leg if q<0 else tuple(v*.75 for v in hx(leg)));L([(f[0],f[1]-u*.08),(f[0]+u*.32,f[1]-u*.06)],u*.26,'1a1418')
    if lh:path(c,[(-u*.5,-u*7.1),(u*.5,-u*7.1),(u*.62,-u*5.6),(u*.2,-u*5.3),(-u*.2,-u*5.3),(-u*.62,-u*5.6)]);fill(c,lh,1,u*.05)
    a=sin(ph)*walk;L([(u*.62,-u*5.85),(u*.85+a*u*.4,-u*4.7),(u*.8+a*u*.9,-u*3.7)],u*.38,tuple(v*.7 for v in hx(top)))
    if bagk:rrect(c,-u*1.5,-u*6.2,u*1.5,u*1.9,u*.15);fill(c,bagk,1,u*.07)
    path(c,[(-u*.35,-u*6.25),(u*.35,-u*6.25),(u*.95,-u*5.95),(u*.85,-u*3.3),(-u*.85,-u*3.3),(-u*.95,-u*5.95)]);fill(c,top,1,u*.07);path(c,[(u*.2,-u*6.25),(u*.35,-u*6.25),(u*.95,-u*5.95),(u*.85,-u*3.3),(u*.25,-u*3.3)]);fill(c,INK,.3)
    L([(-u*.68,-u*5.85),(-u*.88-a*u*.4,-u*4.7),(-u*.8-a*u*.9,-u*3.7)],u*.38,top);el(c,0,-u*6.95,u*.42,u*.55);fill(c,skin,1,u*.06);path(c,[(-u*.46,-u*6.8),(-u*.56,-u*7.6,u*.56,-u*7.6,u*.46,-u*6.8),(u*.3,-u*7.2),(-u*.3,-u*7.2)]);fill(c,hat or hr,1,u*.05);c.restore()
