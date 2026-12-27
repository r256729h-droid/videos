import cairocffi as C,numpy as np,cv2,math
W,H=2112,1188
rng=np.random.default_rng(7)
def surf(alpha=False):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);c.translate(96,54)
    if not alpha: c.set_source_rgb(0,0,0);c.paint()
    return s,c
def arr(s): return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].copy()
def h(x,a=1): return (int(x[0:2],16)/255,int(x[2:4],16)/255,int(x[4:6],16)/255,a)
def lin(c,x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,k in st: g.add_color_stop_rgba(o,*h(k))
    c.set_source(g)
def glow(c,x,y,r,k,a=1,sy=1):
    c.save();c.translate(x,y);c.scale(1,sy);g=C.RadialGradient(0,0,0,0,0,r)
    for o,m in((0,1),(.15,.72),(.35,.36),(.65,.1),(1,0)): g.add_color_stop_rgba(o,*h(k,a*m))
    c.set_source(g);c.arc(0,0,r,0,7);c.fill();c.restore()
def rect(c,x,y,w,hh,k,a=1): c.set_source_rgba(*h(k,a));c.rectangle(x,y,w,hh);c.fill()
def poly(c,p,k=None,a=1):
    if k:c.set_source_rgba(*h(k,a))
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.fill()
def text(c,s,x,y,z,k,a=1,f="Lora",it=False,center=True):
    c.select_font_face(f,C.FONT_SLANT_ITALIC if it else C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(z)
    e=c.text_extents(s);c.set_source_rgba(*h(k,a));c.move_to(x-(e[2]/2+e[0] if center else 0),y);c.show_text(s);c.new_path()
def paint(a,amt=.09):
    n=np.zeros((H,W),np.float32)
    for s,m in((6,.5),(40,.5)):
        q=rng.standard_normal((H//s+2,W//s+2)).astype(np.float32);n+=m*cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
    return np.clip(a*(1+amt*n)[...,None],0,255).astype(np.uint8)
def pine(c,x,y,hh,k,r):
    c.set_source_rgba(*h(k));w=hh*.2;n=9
    c.move_to(x,y-hh)
    for i in range(1,n+1):
        yy=y-hh+hh*i/n;c.line_to(x+w*i/n*(1+r.uniform(-.15,.2)),yy);c.line_to(x+w*i/n*.5,yy-hh*.02)
    c.line_to(x-w*.5,y)
    for i in range(n,0,-1):
        yy=y-hh+hh*i/n;c.line_to(x-w*i/n*(1+r.uniform(-.15,.2)),yy);c.line_to(x-w*(i-1)/n*.55,yy-hh*.05)
    c.close_path();c.fill()
def phone(c,x,y,z):
    c.save();c.translate(x,y);c.scale(z,z);c.set_source_rgba(*h("08080a"))
    c.move_to(-95,0);c.curve_to(-90,-60,-50,-95,-45,-100);c.line_to(45,-100);c.curve_to(50,-95,90,-60,95,0);c.close_path();c.fill()
    c.move_to(-120,-92);c.curve_to(-125,-150,-70,-140,-60,-126);c.curve_to(-20,-138,20,-138,60,-126);c.curve_to(70,-140,125,-150,120,-92);c.curve_to(95,-84,70,-92,64,-104);c.line_to(-64,-104);c.curve_to(-70,-92,-95,-84,-120,-92);c.fill()
    c.set_source_rgba(*h("8f8468"));c.arc(0,-46,34,0,7);c.fill()
    for i in range(10):
        a=.6+i*.52;c.set_source_rgba(*h("0c0c0e"));c.arc(24*math.cos(a),-46+24*math.sin(a),5.4,0,7);c.fill()
    c.set_source_rgba(*h("0c0c0e"));c.arc(0,-46,12,0,7);c.fill()
    c.set_line_width(4);c.set_source_rgba(*h("6d7684",.5));c.move_to(-88,-128);c.curve_to(-40,-142,40,-142,88,-128);c.stroke();c.restore()
def layers(fn):
    s,l=fn();b=arr(s);v=1-.5*np.clip((np.hypot(*(np.mgrid[0:H,0:W][::-1]-np.array([W/2,H/2])[:,None,None]))/1150)-.45,0,1)*1.5
    b=paint(b);b=np.clip(b*np.clip(v,.1,1)[...,None],0,255).astype(np.uint8);return b,cv2.GaussianBlur(arr(l),(0,0),3)
