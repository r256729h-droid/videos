import sys,json,subprocess,os,cv2,numpy as np,math
D=os.path.abspath(sys.argv[1]);sys.path[:0]=[D];WK=os.environ['WORK']
from lib import *
from scenes import FN
from story import TITLE,TAGLINE,LOOK
cv2.setNumThreads(1);T=json.load(open(WK+"/t.json"));w,hh=1920,1080;FPS=30
from PIL import Image,ImageDraw,ImageFont
F="/usr/share/fonts/truetype/google-fonts/"
def font(z,it=False,wt=500):
    f=ImageFont.truetype(F+("Lora-Italic-Variable.ttf" if it else "Lora-Variable.ttf"),z);f.set_variation_by_axes([wt]);return f
def label(lines,f,fill,hgt,lh):
    im=Image.new("L",(w,hgt));sh=Image.new("L",(w,hgt))
    for i,t in enumerate(lines):
        ImageDraw.Draw(im).text((w/2,20+i*lh),t,255,font=f,anchor="ma");ImageDraw.Draw(sh).text((w/2,22+i*lh),t,255,font=f,anchor="ma",stroke_width=6,stroke_fill=255)
    s=cv2.GaussianBlur(np.array(sh),(0,0),5);return np.repeat(np.array(im)[...,None],3,2),np.repeat(np.maximum(s,0)[...,None],3,2),fill
def put(fr,L,y,a):
    if a<=0:return
    im,s,fill=L;r=fr[y:y+im.shape[0]].astype(np.uint16);sa=(s*(a*.85)).astype(np.uint16);r=r*(255-sa)//255
    m=(im*a).astype(np.uint16);r=(r*(255-m)+m*np.array(fill,np.uint16))//255;fr[y:y+im.shape[0]]=r.astype(np.uint8)
cf=font(46)
def wrap(t):
    o=[];
    for q in t.split():
        if o and cf.getlength(o[-1]+" "+q)<1380:o[-1]+=" "+q
        else:o.append(q)
    if len(o)==2:
        ws=t.split();o=min(([" ".join(ws[:i])," ".join(ws[i:])] for i in range(1,len(ws))),key=lambda p:max(cf.getlength(z) for z in p))
    return o
ef=font(36,True)
def dual(t,e):
    global cf
    a=wrap(t);k=cf;cf=ef;b=wrap(e);cf=k;Hh=240
    im=Image.new("L",(w,Hh));sh=Image.new("L",(w,Hh));en=Image.new("L",(w,Hh))
    y=Hh-14-len(a)*58-len(b)*46
    for ln,ft,st,tgt in [(q,cf,58,im) for q in a]+[(q,ef,46,en) for q in b]:
        ImageDraw.Draw(tgt).text((w/2,y),ln,255,font=ft,anchor="ma");ImageDraw.Draw(sh).text((w/2,y+2),ln,255,font=ft,anchor="ma",stroke_width=6,stroke_fill=255);y+=st
    s=cv2.GaussianBlur(np.array(sh),(0,0),5);r3=lambda q:np.repeat(np.array(q)[...,None],3,2)
    return (r3(im),r3(s),(240,232,214)),(r3(en),np.zeros((Hh,w,3),np.uint8),(236,196,120))
def fog():
    r=np.random.default_rng(2);n=np.zeros((270,960),np.float32)
    for s,m in((90,1),(45,.5),(20,.25)):
        q=r.random((270//s+3,960//s)).astype(np.float32);q=np.concatenate([q,q[:,:2]],1);n+=m*cv2.resize(q,(960+2*s,270+s*2),interpolation=cv2.INTER_CUBIC)[:270,:960]
    n=np.clip((n-.75)/1,0,1);n*=np.linspace(.15,1,270)[:,None]**1.3;return np.concatenate([n,n],1)
FOG=fog()
def scene(i):
    n,a,b=T["scenes"][i];N=round((b-a)*FPS);B,L=layers(FN[n]);K=LOOK.get(n,{});caps=[]
    for s,e,t,q in T["cues"]:
        if a<=s<b: caps.append((s-a,e-a+.35,dual(t,q)))
    title=label([TITLE],font(next(z for z in range(150,40,-4) if font(z,wt=600).getlength(TITLE)<1700),wt=600),(238,224,196),260,0);sub=label([TAGLINE],font(48,True),(214,190,150),110,0)
    end=label(["Fin"],font(130,True),(238,224,196),240,0)
    rn=np.random.default_rng(i);D=[(rn.uniform(0,2000),rn.uniform(0,1100),rn.uniform(.6,1.4)) for _ in range(230)]
    z0,z1=K.get("zoom",(1.0,1.09) if i%2==0 else (1.09,1.0));cx,cy=K.get("focus",(1056,600))
    FCc=np.array(K.get("fog",(120,95,70)),np.float32);fs=K.get("fogs",.3);last=i==len(T["scenes"])-1
    FG=(FOG[...,None]*FCc*.55*fs).clip(0,255).astype(np.uint8)
    fl=1.0
    def frame(f):
        nonlocal fl
        t=f/FPS;p=f/N;p=p*p*(3-2*p);z=z0+(z1-z0)*p
        rr=np.random.default_rng(i*99991+f//2);tg=.95+.05*math.sin(t*2.1)+(-.35 if rr.random()<.018 else 0);fl+=(tg-fl)*.45
        x=min(max(cx-w/z/2,0),W-w/z);y=min(max(cy-hh/z/2,0),H-hh/z)
        M=np.float32([[z,0,-x*z],[0,z,-y*z]])
        im=cv2.warpAffine(cv2.addWeighted(B,1,L,.62*fl,0),M,(w,hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        o=(t*9)%960;g=cv2.warpAffine(FG,np.float32([[4,0,-o*4*.999],[0,4,0]]),(w,hh));im=cv2.add(im,g)
        if K.get("rain"):
            k=np.zeros((hh,w,3),np.uint8);q=K["rain"]
            for X,Y,v in D:
                yy=(Y+t*1900*v)%1250-80;xx=(X-t*150*v)%2050-60
                cv2.line(k,(int(xx*8),int(yy*8)),(int((xx-5*v)*8),int((yy+62*v)*8)),(q,q+6,q+12),1,cv2.LINE_AA,3)
            im=cv2.add(im,k)
        cap=None
        for s,e,l in caps:
            if s-.15<=t<e+.2: cap=(l,min(1,(t-s+.15)/.2,(e+.2-t)/.25))
        if cap:
            im[780:]=cv2.multiply(im[780:],GR,scale=1/255);put(im,cap[0][0],826,cap[1]);put(im,cap[0][1],826,cap[1])
        elif True: im[780:]=cv2.multiply(im[780:],GR,scale=1/255)
        if i==0 and t<5.3:
            al=max(0,min(1,(t-.8)/1.0,(5.2-t)/.8));im=cv2.convertScaleAbs(im,alpha=1-.5*al);put(im,title,270,al);put(im,sub,480,al)
        dk=min(1,t/.8,(b-a-t)/.7)
        if last: 
            q=(b-a)-t;al=max(0,min(1,(6.2-q)/1,(q-.6)/.8));im=cv2.convertScaleAbs(im,alpha=1-.75*max(0,min(1,(6.4-q)/1)));put(im,end,400,al)
        if dk<1: im=cv2.convertScaleAbs(im,alpha=max(0,dk))
        return im
    GRr=np.linspace(255,80,300).astype(np.uint8);global GR;GR=np.repeat(np.repeat(GRr[:,None,None],w,1),3,2).copy()
    return N,frame
if __name__=="__main__":
    mode=sys.argv[2]
    if mode=="stills":
        ims=[]
        for i,(n,a,b) in enumerate(T["scenes"]):
            N,fr=scene(i)
            if i==0: ims.append(fr(90))
            c=max((q for q in T["cues"] if a<=q[0]<b),key=lambda q:len(q[2])+len(q[3]));ims.append(fr(int((c[0]-a+.6)*30)))
        ims.append(fr(N-90));ims=[cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA) for m in ims]
        while len(ims)%2: ims.append(ims[-1]*0)
        for p in range(0,len(ims),6):
            g=ims[p:p+6];cv2.imwrite(f"{WK}/stills{p//6+1}.jpg",np.vstack([np.hstack(g[j:j+2]) for j in range(0,len(g),2)])[:,:,::-1])
    else:
        k=int(mode)
        for i in range(len(T["scenes"])):
            if i%2!=k: continue
            N,fr=scene(i);p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -threads 1 {WK}/tmp{i}.mp4",shell=True,stdin=subprocess.PIPE)
            for f in range(N): p.stdin.write(fr(f).tobytes())
            p.stdin.close();assert p.wait()==0;os.rename(f"{WK}/tmp{i}.mp4",f"{WK}/sc{i:02d}.mp4")
