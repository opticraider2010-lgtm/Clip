"""python ../kit/finish.py out.mp4 [seconds] : voice.wav (if there) + original music bed + effects + captions with red key words."""
import json,re,sys,os,wave,subprocess,numpy as np,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=44100; J=json.load(open('words.json')); T=float(sys.argv[2]) if len(sys.argv)>2 else J['total']; N=int(T*SR)
W=[x for s in J['shots'] for x in s['words']]; nm=lambda x:re.sub(r"[^a-z0-9']",'',x.lower()); C=json.load(open('cues.json')); HOT=set(C['hot'])
def rd(f):
    w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return np.pad(x,(0,max(0,N-len(x))))[:N]
H=os.path.dirname(os.path.abspath(__file__)); subprocess.run([sys.executable,os.path.join(H,'bed3.py'),str(T+.5),C['mood']] if C.get('mood') else [sys.executable,os.path.join(H,'..','kok','bed.py'),str(T+.5)],check=True)
def rd2(f):
    w=wave.open(f); c=w.getnchannels(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,c)/32768; x=np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]; return np.repeat(x,2,1) if c==1 else x
bed=rd2('bed.wav'); has=os.path.exists('voice.wav'); v=rd('voice.wav') if has else np.zeros(N,np.float32); fx=np.zeros(N,np.float32); rng=np.random.default_rng(3)
def add(c,at,g):
    i=int(at*SR)
    if 0<=i<N: fx[i:i+len(c)]+=g*c[:N-i]
def sw(a,b,d): t=np.arange(int(SR*d))/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR)*np.sin(np.pi*t/d)
def ns(d,k): return np.convolve(rng.standard_normal(int(SR*d)),np.ones(k)/k,'same')*np.sqrt(k)*.4*np.linspace(1,0,int(SR*d))**2
def sting(t):
    n=np.arange(int(SR*1.1))/SR
    for f in (622,659,932): add(np.sin(2*np.pi*f*n+2*np.sin(12*np.pi*n))*np.exp(-3*n)*np.minimum(1,n/.01),t,.16)
    add(sw(90,38,.5),t,.6)
def when(q,c=[0]):
    q=q.split(); i=next(i for i in range(c[0],len(W)) if [nm(x[2]) for x in W[i:i+len(q)]]==q); c[0]=i; return W[i][0]
for q,kind,off in C['fx']:
    t=when(q)+off
    if kind=='knock': [add(sw(170,70,.11),t+i*.3,.9) or add(ns(.05,14),t+i*.3,.6) for i in range(3)]
    if kind=='sting': sting(t)
    if kind=='whoosh': add(ns(.3,12)[::-1],t,.35)
    if kind=='pop': add(sw(300,900,.07),t,.35)
rms=lambda x:np.sqrt((x**2).mean())+1e-9; act=v[np.abs(v)>.02] if has else np.array([.12]); bed*=rms(act)*10**(-8/20)/rms(bed)
if has: # music dips a little under every word and comes back in the gaps
    h=441; e=np.sqrt(np.add.reduceat(v**2,np.arange(0,N,h))/h); g=0; G=[]
    for q in e: y=min(1,q/.03); g+=(y-g)*(.35 if y>g else .035); G.append(g)
    bed*=(1-.34*np.interp(np.arange(N),np.arange(len(G))*h,G))[:,None].astype(np.float32)
if C.get('dark'): t=np.arange(N)/SR; bed+=(.03*np.sin(2*np.pi*49*t)*(.7+.3*np.sin(2*np.pi*.15*t)))[:,None]
for f,mix in (('nomusic.wav',(v+fx*.3)[:,None]*np.ones((1,2))),('mix.wav',(v+fx*.3)[:,None]+bed)):
    mix=mix*.95/np.abs(mix).max(); w=wave.open(f,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32000).astype(np.int16).tobytes()); w.close()
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: W,Arial Rounded MT Bold,96,&H00FFFFFF,&H0,&H00141014,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,0,0,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
i=0
while i<len(W) and W[i][0]<T:
    g=[W[i]]
    while len(g)<3 and i+len(g)<len(W) and g[-1][2][-1] not in '.,!?' and len(' '.join(x[2] for x in g))+len(W[i+len(g)][2])<15: g.append(W[i+len(g)])
    i+=len(g); e=W[i][0] if i<len(W) and W[i][0]-g[-1][1]<.4 else g[-1][1]+.25
    txt=' '.join((r'{\c&H3030FF&}'+x[2].strip('.,')+r'{\c&HFFFFFF&}') if nm(x[2]) in HOT else x[2].strip('.,') for x in g)
    A.append(f"Dialogue: 0,{ts(g[0][0])},{ts(min(T,e))},W,,0,0,0,,{{\\pos(540,1330)\\fscx78\\fscy78\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)}}{txt}")
open('cap.ass','w',encoding='utf-8').write('\n'.join(A))
subprocess.run([FF,'-v','error','-y','-framerate','30','-i','fr/%04d.jpg','-i','mix.wav','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,ass=cap.ass','-af','loudnorm=I=-14.5:TP=-1.5','-ar','44100','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(T),'-movflags','+faststart',sys.argv[1]],check=True)
nm2=sys.argv[1].replace('.mp4','-no-music.mp4'); subprocess.run([FF,'-v','error','-y','-i',sys.argv[1],'-i','nomusic.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14.5:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',nm2],check=True)
print('voice' if has else 'NO VOICE YET',sys.argv[1],round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
