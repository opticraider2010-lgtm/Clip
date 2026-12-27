import pickle,re,numpy as np,sys; from faster_whisper import WhisperModel
src=open('cbt/pick2.py').read(); exec(src[src.index('def rs'):src.index('out=[]')])
W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=4)
for f in sys.argv[1:]:
    for k,(t,a) in pickle.load(open(f,'rb')).items():
        x=trim(a); print(k,round(len(x)/24000,1),round(float(spread(x)),1),'|',t,'|',' '.join(s.text for s in W.transcribe(np.pad(rs(x),4000),beam_size=1)[0]),flush=True)
