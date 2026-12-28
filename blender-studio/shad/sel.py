import re,sys,numpy as np,difflib; from faster_whisper import WhisperModel
src=open('cbt/pick2.py').read(); exec(src[src.index('def rs'):src.index('out=[]')])
T=['In this world, whatever your shadow touches at sunset... you own.','Houses! Ice cream trucks! People!','I am the shortest kid in town. I own a mailbox... and half a duck.','And this is Victor. He owns everything else.']
nz=lambda s:re.sub('[^a-z ]','',s.lower()).split(); W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3)
for r in sys.argv[1:]:
    Z=np.load(f'shad/tk_{r}.npz')
    for k in Z.files:
        x=trim(Z[k]); h=' '.join(a.text for a in W.transcribe(np.pad(rs(x),4000),beam_size=1)[0]); print(r,k,round(len(x)/24000,2),'spread',round(float(spread(x)),1),round(difflib.SequenceMatcher(None,nz(T[int(k[0])]),nz(h)).ratio(),2),h,flush=True)
