"""v8.py: approved free voice (Kokoro am_adam, one fixed raise). Tone follows the words: each mood bends the pitch gently across the line
(a few percent, so it is always the same person), and sets pace, loudness and the pause after. Lines never overlap: each is padded, faded, then followed by real silence."""
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
K=None; UP=1.46
# mood: (pace, gain dB, pause after, pitch bend start, middle, end)
M={'plain':(1.04,0,.2,1.0,1.02,.99),'hook':(1.0,.5,.28,1.02,1.05,1.0),'excited':(1.1,1,.2,1.03,1.08,1.04),'shout':(1.05,2,.28,1.06,1.1,1.05),'ask':(1.04,.5,.26,.99,1.01,1.09),
 'sneaky':(.97,-1,.28,.98,.96,.95),'sad':(.92,-1.5,.38,.98,.96,.92),'scared':(1.08,0,.24,1.03,1.06,1.05),'dry':(.98,0,.3,1.0,.97,.94),'warm':(.97,-.5,.32,1.0,1.03,.98),'deep':(.94,1,.3,.94,.93,.9)}
def bend(y,a,b,c):
    n=len(y); N=1
    while N<n+4000: N*=2
    Y=np.fft.rfft(y,N); Z=np.zeros(N*2+1,complex); Z[:len(Y)]=Y; up4=np.fft.irfft(Z,N*4)*4     # 4x oversample so the bend stays clean
    t=np.linspace(0,1,n); r=np.interp(t,[0,.5,1],[a,b,c]); w=np.hanning(int(n*.3)|1); r=np.convolve(np.pad(r,len(w)//2,'edge'),w/w.sum(),'valid')[:n]
    pos=np.concatenate([[0],np.cumsum(np.interp(np.arange(int(n*1.15))/ (n*1.0),t,r))]); pos=pos[pos<n-1]; return np.interp(pos*4,np.arange(N*4),up4)
def say(text,mood,base=1.1):
    global K; K=K or Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
    pace,g,_,a,b,c=M[mood]; x,sr=K.create(text,voice='am_adam',speed=max(.6,base*pace/UP),lang='en-us')
    e=np.convolve(np.abs(x),np.ones(240)/240,'same'); i=np.where(e>.004)[0]; x=x[max(0,i[0]-600):i[-1]+1200]; pad=3000; x=np.concatenate([np.zeros(pad),x,np.zeros(pad)])
    L=len(x); m=int(round(L/UP)); X=np.fft.rfft(x); q=np.fft.rfftfreq(L,1/sr)*UP; X=X*np.clip((q-60)/40,0,1); Y=np.zeros(m//2+1,complex); k=min(len(X),len(Y)); Y[:k]=X[:k]; y=np.fft.irfft(Y,m)*m/L
    y=bend(y,a,b,c); p=int(pad/UP*.85); y=y[p:-p]; n=int(.02*sr); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); return y/np.sqrt((y**2).mean())*.09*10**(g/20),sr
def tell(parts,base=1.1,log=None):
    out=[]; T=0
    for t,m in parts:
        y,sr=say(t,m,base); 
        if log is not None: log.append((T/sr,(T+len(y))/sr,t))
        s=np.zeros(int(M[m][2]*sr)); out+=[y,s]; T+=len(y)+len(s)
    z=np.concatenate(out); z=np.tanh(z*1.6)/1.6; return z*.95/np.abs(z).max(),sr
if __name__=='__main__':
    P=[("In this world, every time you tell a lie, your head gets bigger!",'hook'),("So nobody lies. Ever!",'excited'),("Except my grandpa.",'sneaky'),("Who has to sleep in the garage!",'excited'),("On Monday, Mom asked, who ate the birthday cake?",'ask'),("I said, not me!",'scared'),("And my head knocked over the lamp!",'excited'),("I said it was the dog!",'scared'),("My head hit the ceiling!",'shout'),("Grandpa said, I've been in that garage for sixty years.",'sad'),("So I took a big breath. I said, I ate the cake! And I'm really sorry.",'warm'),("And my head went pop!",'shout')]
    log=[]; z,sr=tell(P,log=log); sf.write('../clip/voice8-story.wav',z,sr); w=sum(len(t.split()) for t,_ in P); print(round(len(z)/sr,1),'s',round(w/(len(z)/sr),2),'words/s'); print('smallest gap between lines',round(min(b[0]-a[1] for a,b in zip(log,log[1:])),2),'s')
