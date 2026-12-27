"""python day2/mixv.py city2|war2 : cut every line from its recording, level them, real pauses between, -> voice.wav + words.json (times found inside each line)"""
import sys,re,json,wave,glob,subprocess,difflib,numpy as np,imageio_ffmpeg
from faster_whisper import WhisperModel
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=44100; K=sys.argv[1]; J=lambda k:json.load(open((f'day3/asr/{k[2:]}.json' if k[1]=='3' else f'day4/asr/{k[1:]}.json')))['f']
rd=lambda a,inp=None:np.frombuffer(subprocess.run([FF,'-v','error',*a,'-f','s16le','-ac','1','-ar',str(SR),'-'],input=inp,capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
import os
Z={}
for f in('day4/best_B.npz','day4/best_O.npz'):
    if os.path.exists(f): Z.update(np.load(f)); c={}
def src(n):
    if n in c: return c[n]
    if n in Z: a=Z[n]; a=a/np.abs(a).max()*.8; x=rd(['-f','s16le','-ac','1','-ar','24000','-i','pipe:0'],(a*32767).astype(np.int16).tobytes())
    else: x=rd(['-i',J(n)])
    c[n]=x; return x
H=220
def clean(x,mx):
    e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); q=e<max(.004,.025*np.percentile(e,95)); on=np.where(~q)[0]; a=max(0,on[0]-6); b=min(len(q),on[-1]+22); out=[]; i=a
    while i<b:
        j=i
        while j<b and q[j]==q[i]: j+=1
        s=x[i*H:j*H]; L=int(mx*SR)
        if q[i] and len(s)>L: s=np.concatenate([s[:L//2],s[-(L-L//2):]])
        out.append(s); i=j
    y=np.concatenate(out).copy(); f=300; y[:f]*=np.linspace(0,1,f); y[-2000:]*=np.linspace(1,0,2000)
    act=y[np.abs(y)>.02]; y*=.13/np.sqrt((act**2).mean()); return y
exec(open(f'day4/{K}_lines.py',encoding='utf-8').read())   # LEAD, TAIL, MX, L=[(source,from,to,gap after,text,gain)]
def snap(x,t): # move a cut to the quietest spot near the word start
    if not t: return t
    i=int(max(0,t-.45)*SR); w=int(.04*SR); z=x[i:int((t+.12)*SR)]; e=[np.abs(z[k:k+w]).mean() for k in range(0,len(z)-w,w//4)]; m=min(e); k=max(j for j,v in enumerate(e) if v<=m*1.5+1e-5); return (i+k*(w//4)+w//2)/SR
parts=[np.zeros(int(LEAD*SR))]; seg=[]; p=len(parts[0])
for s,a,b,g,txt,gain in L:
    x=src(s); a,b=(snap(x,a),snap(x,b)) if s[0]=='E' else (a,b); y=clean(x[int(a*SR):int(b*SR) if b else None],MX)*gain; seg.append((p/SR,(p+len(y))/SR,txt)); z=np.zeros(int(g*SR)); parts+=[y,z]; p+=len(y)+len(z)
y=np.concatenate(parts+[np.zeros(SR//5)]); T=len(y)/SR
subprocess.run([FF,'-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','pipe:0','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=10:release=150:makeup=2,alimiter=limit=0.9:level=false','-ar',str(SR),f'{K}/voice.wav'],input=y.astype(np.float32).tobytes(),check=True)
open(f'{K}/script.txt','w',encoding='utf-8').write(' '.join(s[2] for s in seg))
WM=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=6); sg,_=WM.transcribe(f'{K}/voice.wav',word_timestamps=True,beam_size=1,condition_on_previous_text=False,vad_filter=False); hy=[w for s in sg for w in s.words]
n=lambda s:re.sub(r"[^a-z0-9']",'',s.lower()); W=[]; miss=[]
for a,b,txt in seg:
    S=txt.split(); h=[w for w in hy if a-.15<=(w.start+w.end)/2<=b+.15]; t=[None]*len(S)
    if len(h)==0 or sum(not re.search('hundred|thousand|dollar|eight|fifty|seventy|ninety|thirty|^a$|one',x.lower()) and n(x) not in [n(w.word) for w in h] for x in S)>=1: # line on its own
        q=np.pad(y[int(a*SR):int(b*SR)],(SR//4,SR//2)); q=np.interp(np.arange(0,len(q),SR/16000),np.arange(len(q)),q).astype(np.float32); ss,_=WM.transcribe(q,word_timestamps=True,beam_size=5,initial_prompt=txt); h2=[w for z in ss for w in z.words]
        class O: pass
        hh=[]
        for w in h2: k=O(); k.start,k.end,k.word=w.start-.25+a,w.end-.25+a,w.word; hh.append(k)
        if hh: h=hh
    for m in difflib.SequenceMatcher(None,[n(s) for s in S],[n(w.word) for w in h],autojunk=False).get_matching_blocks():
        for k in range(m.size): t[m.a+k]=[max(a,h[m.b+k].start),min(b,h[m.b+k].end)]
    miss+=[s for s,u in zip(S,t) if u is None]; i=0
    while i<len(S):
        if t[i] is None:
            j=i
            while j<len(S) and t[j] is None: j+=1
            p=t[i-1][1] if i else a; r=t[j][0] if j<len(S) else b; d=max(.05,(r-p)/(j-i))
            for k in range(i,j): t[k]=[p+d*(k-i),p+d*(k-i+1)]
            i=j
        else: i+=1
    t[0][0]=a; t[-1][1]=max(t[-1][0]+.05,min(b,t[-1][1])); W+=[[round(u[0],3),round(u[1],3),s] for u,s in zip(t,S)]
end=seg[-1][1]; json.dump({'total':round(end+TAIL,3),'shots':[{'name':'all','words':W}]},open(f'{K}/words.json','w'))
print(K,'total',round(end+TAIL,1),'missed',miss); print(' '.join(w.word.strip() for w in hy)); print([(round(a,1),round(b,1),x[:22]) for a,b,x in seg])
