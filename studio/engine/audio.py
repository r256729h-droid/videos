import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
import sys,os
D=os.path.abspath(sys.argv[1]);sys.path.insert(0,D);W=os.environ['WORK']
from story import SCENES as S,LOOK
V=os.environ["VOICE"]+"/"
from piper import PiperVoice,SynthesisConfig
t=PiperVoice.load(V+"fr_FR-siwis-medium.onnx")
def tts(x):
    c=list(t.synthesize(x,SynthesisConfig(length_scale=1.14,noise_scale=.6,noise_w_scale=.7)))
    g=np.zeros(int(c[0].sample_rate*.38));o=[]
    for k in c:o+=[k.audio_float_array,g]
    return np.concatenate(o[:-1]),c[0].sample_rate
R=48000;rng=np.random.default_rng(4)
def ring():
    x=np.arange(int(R*1.7))/R;y=sum(a*np.sin(2*np.pi*f*x) for f,a in((1040,.5),(1310,.4),(2090,.2),(2630,.12)))
    y*=(.55+.45*np.sign(np.sin(2*np.pi*22*x)))*np.minimum(1,x*60)*np.where(x<1.1,1,np.exp(-(x-1.1)*9));return np.concatenate([y*.16,np.zeros(int(R*.7))])
def knock():
    o=np.zeros(int(R*1.8))
    for k in range(3):
        x=np.arange(int(R*.25))/R;y=(np.sin(2*np.pi*95*x)+.5*np.sin(2*np.pi*170*x))*np.exp(-x*28)*.6;i=int(k*.48*R);o[i:i+len(y)]+=y
    return o
def env_(n,k): x=np.arange(int(R*n))/R;return x,np.exp(-x*k)
def bell():
    x,e=env_(3.5,1.3);return .16*e*sum(a*np.sin(2*np.pi*f*x) for f,a in((220,.5),(441,.6),(663,.35),(1190,.2)))
def heart():
    o=np.zeros(int(R*3.4))
    for b in range(4):
        for off,a in((0,.6),(.28,.42)):
            x,e=env_(.25,22);y=a*e*np.sin(2*np.pi*(52+30*np.exp(-x*30))*x);i=int((b*.82+off)*R);o[i:i+len(y)]+=y
    return o
def steps():
    o=np.zeros(int(R*3.2))
    for b in range(5):
        x,e=env_(.18,38);y=e*(.3*np.sin(2*np.pi*78*x)+.07*sosfilt(butter(2,900,"low",fs=R,output="sos"),rng.standard_normal(len(x))))*(.6+b*.12);i=int(b*.6*R);o[i:i+len(y)]+=y
    return o
def creak():
    x=np.arange(int(R*1.8))/R;ph=np.cumsum(38+26*np.sin(2*np.pi*.5*x))/R;y=(np.mod(ph,1)<.08).astype(float);y=sosfilt(butter(2,[380,1700],"band",fs=R,output="sos"),y);return .22*y/np.abs(y).max()*np.sin(np.pi*x/1.8)
SFX=dict(ring=ring,knock=knock,bell=bell,heart=heart,steps=steps,creak=creak)
parts=[];cues=[];scenes=[];pos=0
def add(a):
    global pos;parts.append(a);pos+=len(a)
for si,(n,ls) in enumerate(S):
    st=pos;add(np.zeros(int(R*(5.5 if si==0 else 1.2))))
    for l in ls:
        op=dict(z.split(":") for z in l[3].split())
        if "sfx" in op:
            s=SFX[op["sfx"]]();add(np.concatenate([s,s]) if op["sfx"]=="ring" else s)
        a,sr=tts(l[0]);y=resample_poly(a,320,147) if sr==22050 else resample_poly(a,R,sr)
        if op.get("fx")=="phone":
            y=sosfilt(butter(4,[350,2800],"band",fs=R,output="sos"),y)*1.5
        y=y/np.sqrt((y**2).mean()+1e-9)*.085
        cues.append((pos/R,(pos+len(y))/R,l[0],l[1]));add(y);add(np.zeros(int(R*l[2]*1.15)))
    if si==len(S)-1: add(np.zeros(R*6))
    # snap to frame
    f=int(np.ceil((pos-0)/1600));add(np.zeros(f*1600-pos));scenes.append((n,st/R,pos/R))
v=np.concatenate(parts);N=len(v);x=np.arange(N)/R
d=int(R*.055);w=v.copy()
for k,g in((1,.16),(2.3,.1),(3.9,.06)):
    D=int(d*k);w[D:]+=v[:-D]*g
L=np.zeros(N);Q=np.zeros(N)
for f,a in((55,.5),(55.35,.5),(82.4,.28),(110.6,.16),(65.4,.22)):
    m=.6+.4*np.sin(2*np.pi*x/(17+f%7)+f);L+=a*m*np.sin(2*np.pi*f*x);Q+=a*m*np.sin(2*np.pi*f*x+.9)
def rain(): 
    return sosfilt(butter(2,[500,6500],"band",fs=R,output="sos"),rng.standard_normal(N))
env=np.zeros(N)
for n,a,b in scenes: env[int(a*R):int(b*R)]=LOOK.get(n,{}).get("amb",.16)
from scipy.ndimage import uniform_filter1d
env=uniform_filter1d(env,R*2)
fade=np.minimum(1,np.minimum(x/3,(x[-1]-x)/5))
o=np.stack([w+(L*.028+rain()*env*.022)*fade,w+(Q*.028+rain()*env*.022)*fade],1)
sf.write(W+"/mix.wav",np.clip(o,-1,1).astype("float32"),R)
json.dump(dict(cues=cues,scenes=scenes),open(W+"/t.json","w"),ensure_ascii=False)
print(N/R,[(n,round(b-a,1)) for n,a,b in scenes])
T=N/R
def ts(x): return "%02d:%02d:%02d,%03d"%(x//3600,x%3600//60,x%60,int(x%1*1000))
for k,nm in((2,"fr"),(3,"en")):
    with open(f"{W}/{nm}.srt","w") as o:
        for i,q in enumerate(cues): o.write(f"{i+1}\n{ts(q[0])} --> {ts(min(q[1]+.35,cues[i+1][0]-.02) if i+1<len(cues) else q[1]+.35)}\n{q[k]}\n\n")
assert 300<=T<=600,f"Length {T:.0f}s is outside 5-10 minutes: change the story"
