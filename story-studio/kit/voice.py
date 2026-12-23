"""python voice.py raw.mp3 tempo max_pause : trim long gaps, small tempo change (pitch kept), align every script word -> voice.wav + words.json"""
import sys,re,json,wave,subprocess,difflib,numpy as np,imageio_ffmpeg
from faster_whisper import WhisperModel
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=44100; raw,tempo,mx=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
x=np.frombuffer(subprocess.run([FF,'-v','error','-i',raw,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
h=441; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); q=e<max(.004,.02*np.percentile(e,95)); out=[]; i=0; cutn=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]: j+=1
    s=x[i*h:j*h]; lim=int(mx*SR*tempo)
    if q[i] and len(s)>lim: s=np.concatenate([s[:lim//2],s[-(lim-lim//2):]]); cutn+=1
    if q[i] and i==0: s=s[-int(.08*SR):]
    out.append(s); i=j
y=np.concatenate(out)
subprocess.run([FF,'-v','error','-y','-f','s16le','-ac','1','-ar',str(SR),'-i','pipe:0','-af',f'atempo={tempo},highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=10:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=11','-ar',str(SR),'voice.wav'],input=(y*32767).astype(np.int16).tobytes(),check=True)
w=wave.open('voice.wav'); T=w.getnframes()/SR
seg,_=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=6).transcribe('voice.wav',word_timestamps=True,beam_size=1,initial_prompt='Milo, Dex, Ava, Grandpa.'); H=[a for s in seg for a in s.words]
n=lambda s:re.sub(r"[^a-z0-9']",'',s.lower()); S=open('script.txt',encoding='utf-8').read().split(); a=[n(s) for s in S]; b=[n(k.word) for k in H]; t=[None]*len(S)
for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
    for k in range(m.size): t[m.a+k]=[H[m.b+k].start,H[m.b+k].end]
miss=[S[i] for i in range(len(S)) if t[i] is None]; i=0
while i<len(S):
    if t[i] is None:
        j=i
        while j<len(S) and t[j] is None: j+=1
        p=t[i-1][1] if i else 0; r=t[j][0] if j<len(S) else T; d=max(.06,(r-p)/(j-i))
        for k in range(i,j): t[k]=[p+d*(k-i),p+d*(k-i+1)]
        i=j
    else: i+=1
json.dump({'total':round(T+.8,3),'shots':[{'name':'all','words':[[round(u[0],3),round(u[1],3),s] for u,s in zip(t,S)]}]},open('words.json','w'))
print(f'{T:.1f}s, {len(S)/T:.2f} words/s, trimmed {cutn} long gaps, {len(miss)} words filled in: {miss}')
