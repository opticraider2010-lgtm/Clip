"""act.py : Chatterbox Turbo on this computer. voice(ref) then say(text, seed, temp)"""
import numpy as np,onnxruntime as o,os,subprocess,imageio_ffmpeg
from tokenizers import Tokenizer
D=os.path.dirname(os.path.abspath(__file__)); SR=24000; so=o.SessionOptions(); so.intra_op_num_threads=int(os.environ.get('TH',6)); so.log_severity_level=3
S=lambda n:o.InferenceSession(f'{D}/onnx/{n}_q4.onnx',so,providers=['CPUExecutionProvider'])
EMB,LM,DEC=S('embed_tokens'),S('language_model'),S('conditional_decoder'); TK=Tokenizer.from_file(D+'/tokenizer.json'); KV=[i for i in LM.get_inputs() if 'past_key' in i.name]
def load(f): return np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
def voice(f):
    e=S('speech_encoder'); r=e.run(None,{'audio_values':load(f)[None,:SR*15]}); del e; return r
def say(v,text,seed=1,temp=.8,top_p=.95,pen=1.2,mx=420):
    R=np.random.default_rng(seed); cond,prompt,spk,feat=v; ids=np.array([TK.encode(text).ids],np.int64); x=np.concatenate((cond,EMB.run(None,{'input_ids':ids})[0]),1); n=x.shape[1]
    past={i.name:np.zeros([1,16,0,64],np.float16 if '16' in i.type else np.float32) for i in KV}; am=np.ones((1,n),np.int64); pos=np.arange(n)[None].astype(np.int64); G=[6561]
    for _ in range(mx):
        lg,*pr=LM.run(None,dict(inputs_embeds=x,attention_mask=am,position_ids=pos,**past)); l=lg[0,-1].astype(np.float64); g=np.unique(G); l[g]=np.where(l[g]<0,l[g]*pen,l[g]/pen); l/=temp
        k=np.argsort(-l)[:1000]; p=np.exp(l[k]-l[k[0]]); p/=p.sum(); c=np.cumsum(p); m=max(1,int((c<top_p).sum())+1); p=p[:m]/p[:m].sum(); t=int(k[R.choice(m,p=p)]); G.append(t)
        if t==6562: break
        x=EMB.run(None,{'input_ids':np.array([[t]],np.int64)})[0]; am=np.ones((1,am.shape[1]+1),np.int64); pos=pos[:,-1:]+1; past={i.name:q for i,q in zip(KV,pr)}
    sp=[t for t in G[1:] if t<6561]; return DEC.run(None,dict(speech_tokens=np.concatenate([prompt,np.array([sp+[4299]*3],np.int64)],1),speaker_embeddings=spk,speaker_features=feat))[0].squeeze()
