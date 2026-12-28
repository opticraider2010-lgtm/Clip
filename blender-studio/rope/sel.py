import re,sys,numpy as np,difflib; from faster_whisper import WhisperModel
src=open('cbt/pick2.py').read(); exec(src[src.index('def rs'):src.index('out=[]')])
T=["In this world, reds and blues hold one giant rope!","And if anybody lets go... both islands fall.","So I eat holding the rope. I sleep holding the rope!","But today... my nose got itchy."]
nz=lambda s:re.sub('[^a-z ]','',s.lower()).split(); W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3)
for r in sys.argv[1:]:
    Z=np.load(f'rope/tk_{r}.npz')
    for k in Z.files:
        x=trim(Z[k]); h=' '.join(a.text for a in W.transcribe(np.pad(rs(x),4000),beam_size=1)[0]); print(r,k,round(len(x)/24000,2),'spread',round(float(spread(x)),1),round(difflib.SequenceMatcher(None,nz(T[int(k[0])]),nz(h)).ratio(),2),h,flush=True)
