import cairocffi as C,numpy as np,cv2,math,random,json,subprocess,sys,os
from multiprocessing import Pool
W,H,F=1080,1920,30;cv2.setNumThreads(1);pi=math.pi;sin,cos=math.sin,math.cos
D=json.load(open('v/d.json'))
from seq import *
INK=(.05,.045,.09)
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def ss(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def back(t,a,b):x=cl((t-a)/(b-a))-1;return 1+2.7*x**3+1.7*x*x
def lerp(a,b,x):return a+(b-a)*x
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
import soundfile as sf
ENV={}
for k in VO:
    a,_=sf.read(f'v/{k}.wav');n=1470;e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]);ENV[k]=np.convolve(e/e.max(),[.25,.5,.25],'same')
def talk(k,t):
    i=int((t-VO[k])*30);return float(cl(ENV[k][i]*1.35)) if 0<=i<len(ENV[k]) else 0.
def col(c,k,a=1):c.set_source_rgba(*k,a)
def fs(c,k,w=7,o=INK):
    col(c,k)
    if w:c.fill_preserve();col(c,o);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    else:c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for a,b,s in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(a,b,r,math.radians(s),math.radians(s+90))
    c.close_path()
def el(c,x,y,a,b,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(max(a,.01),max(b,.01));c.new_sub_path();c.arc(0,0,1,0,2*pi);c.close_path();c.restore()
def poly(c,P):
    c.move_to(*P[0])
    for p in P[1:]:c.line_to(*p)
    c.close_path()
def limb(c,P,w,k,o=INK,ow=7):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,q in((w+2*ow,o),(w,k)):
        c.move_to(*P[0]);c.curve_to(*P[1],*P[1],*P[2]);col(c,q);c.set_line_width(ww);c.stroke()
def glow(c,x,y,r,k,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*k,a);g.add_color_stop_rgba(.4,*k,a*.35);g.add_color_stop_rgba(1,*k,0);c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def vgrad(c,x,y,w,h,st):
    g=C.LinearGradient(0,y,0,y+h)
    for o,k in st:g.add_color_stop_rgba(o,*k,*(() if len(k)==4 else (1,)))
    c.set_source(g);c.rectangle(x,y,w,h);c.fill()
FONT=None
def txt(c,s,x,y,z,k,font="Liberation Sans",an=.5,ow=0,b=True):
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL);c.set_font_size(z);e=c.text_extents(s);c.move_to(x-e[4]*an,y);c.text_path(s)
    if ow:col(c,INK);c.set_line_width(ow);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    col(c,k);c.fill()
