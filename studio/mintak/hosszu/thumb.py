from film import *
f=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(f);bgp(c,'under')
act(c,WOM,1370,500,1.62,3.,look=(-.1,-.1),wide=1.1,brow=-.9,bl=0);c.save();c.translate(1370,502);c.scale(1.62,1.62);shush(c,WOM);c.restore()
g=C.RadialGradient(1370,500,380,1300,520,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,.03,0,.05,.92);c.set_source(g);c.paint()
def T(s,x,y,z,k):F_(c);c.set_font_size(z);c.new_path();c.move_to(x,y);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(0,0,0);c.set_line_width(30);c.stroke_preserve();col(c,k);c.fill()
T('EGÉSZ ÉJJEL',70,400,150,'ffffff');T('MÖGÖTTEM',70,580,150,'ff3b28');T('VOLT',70,760,150,'ffffff')
c.new_path();rrect(c,76,850,560,92,20);fill(c,'e8402c');txt(c,'3 TÉLI TÖRTÉNET',356,916,56,'ffffff')
f.flush();a=np.frombuffer(f.get_data(),np.uint8).reshape(H,W,4)[:,:,:3];cv2.imwrite('Belyegkep.jpg',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,92])
