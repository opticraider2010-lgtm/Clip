"""choose the best take per line: right words first, then the liveliest pitch and brisk pace; join with acted pauses"""
import sys,pickle,re,wave,numpy as np,difflib; sys.path.insert(0,'cbt'); from faster_whisper import WhisperModel
import runpy; P=runpy.run_path('cbt/script2.py')['P']; R=pickle.load(open('cbt/takes2.pkl','rb')); W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=6)
nz=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\[.*?\]',' ',s).lower()).split()
def rs(x): n=int(len(x)*2/3); return np.interp(np.arange(n)*1.5,np.arange(len(x)),x).astype(np.float32)
def trim(x):
    i=np.where(np.abs(x)>.015*max(.3,np.abs(x).max()))[0]; return x[max(0,i[0]-500):i[-1]+2200].copy()
def spread(x):
    r=[]; e=np.array([np.sqrt((x[i:i+960]**2).mean()) for i in range(0,len(x)-960,480)]); th=np.percentile(e,60)*.6
    for k,v in enumerate(e):
        if v<th: continue
        s=x[k*480:k*480+960]; s=s-s.mean(); c=np.correlate(s,s,'full')[959:]; j=60+c[60:320].argmax()
        if c[j]>.6*c[0]: r.append(24000/j)
    return 12*np.log2(np.percentile(r,90)/np.percentile(r,10)) if len(r)>4 else 0
out=[]; n=max(s for _,s in R); bad=[]
for i,(w,t,g) in enumerate(P):
    C=[]
    for s in range(1,n+1):
        x=trim(R[i,s]); h=' '.join(a.text for a in W.transcribe(np.pad(rs(x),4000),beam_size=1,initial_prompt='Bob Breaks, Vyrex, Optic.')[0]); m=difflib.SequenceMatcher(None,nz(t),nz(h)).ratio(); d=len(x)/24000; C.append((round(m,2),round(spread(x),1),round(d,1),s,h.strip(),x))
    best=max(c[0] for c in C); D=[c for c in C if c[0]>=best-.02]; md=min(c[2] for c in D); c=max(D,key=lambda c:min(c[1],16)-6*(c[2]/md-1)); print(i,w,c[:4],'|',c[4]); 
    if c[0]<.8: bad.append(i)
    x=c[5]; f=240; x[:f]*=np.linspace(0,1,f); x[-1200:]*=np.linspace(1,0,1200); db=2 if '[angry]' in t else -2 if 'whisper' in t or 'sigh' in t else 0
    out+=[x/np.sqrt((x[np.abs(x)>.02*np.abs(x).max()]**2).mean())*.12*10**(db/20),np.zeros(int(g*24000))]
z=np.concatenate(out); z=np.tanh(z*1.4)/1.4; z*=.93/np.abs(z).max(); q=wave.open('bob/el1.wav','wb'); q.setparams((1,2,24000,0,'NONE','')); q.writeframes((z*32767).astype(np.int16).tobytes()); q.close(); open('bob/script.txt','w').write(' '.join(re.sub(r'\s*\[.*?\]\s*',' ',p[1]).strip() for p in P)); print(round(len(z)/24000,1),'s  redo:',bad)
