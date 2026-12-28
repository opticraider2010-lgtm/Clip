"""bed3.py seconds mood : original music, stereo bed.wav. Plucked strings, piano, bass, drums, 8-bar verse + 8-bar chorus, builds towards the end."""
import numpy as np,wave,sys
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=44100; T=float(sys.argv[1]); mood=sys.argv[2]; n=int(SR*T); out=np.zeros((n+SR*8,2)); send=np.zeros_like(out); rng=np.random.default_rng(11); hz=lambda m:440*2**((m-69)/12); cache={}
def put(t,s,g,pan=0,wet=.25,hum=.006):
    i=int(max(0,t+rng.normal(0,hum))*SR); g*=1+rng.normal(0,.07); s=s[:max(0,len(out)-i)]; L,R=np.cos((pan+1)*np.pi/4)*1.41,np.sin((pan+1)*np.pi/4)*1.41
    st=np.stack([s*L,s*R],1)*g; out[i:i+len(s)]+=st; send[i:i+len(s)]+=st*wet
def memo(f):
    def g(*a):
        if (f.__name__,a) not in cache: cache[(f.__name__,a)]=f(*a)
        return cache[(f.__name__,a)]
    return g
def lp(x,f,o=2): return sosfilt(butter(o,f,fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def env(k,d,a=.004,r=.05): return np.minimum(1,k/a)*np.clip((d-k)/r,0,1)
@memo
def pluck(m,d,bright,damp):
    f=hz(m); N=int(SR*d); p=SR/f-.5; P=int(p); fr=p-P; ex=np.zeros(N); b=rng.uniform(-1,1,P); b=lp(b,bright); ex[:P]=b-b.mean(); a=np.zeros(P+3); a[0]=1; a[P]-=damp*.5*(1-fr); a[P+1]-=damp*.5; a[P+2]-=damp*.5*fr
    y=lfilter([1],a,ex); k=np.arange(N)/SR; y*=env(k,d); return y/np.abs(y).max()
@memo
def piano(m,d):
    k=np.arange(int(SR*d))/SR; f=hz(m); y=sum(a*np.sin(2*np.pi*f*j*np.sqrt(1+.0004*j*j)*k+j)*np.exp(-(1.3+.55*j)*k) for j,a in((1,1),(2,.55),(3,.3),(4,.16),(5,.1),(6,.05))); y+=.12*lp(rng.standard_normal(len(k)),2500)*np.exp(-60*k); return y*env(k,d)/1.8
@memo
def marimba(m,d): k=np.arange(int(SR*d))/SR; f=hz(m); return (np.sin(2*np.pi*f*k)*np.exp(-7*k)+.35*np.sin(2*np.pi*4*f*k)*np.exp(-18*k)+.1*np.sin(2*np.pi*9.2*f*k)*np.exp(-40*k))*env(k,d,.002)
@memo
def strings(m,d):
    k=np.arange(int(SR*d))/SR; y=0
    for c in(-.09,-.04,0,.05,.1): ph=(hz(m+c)*k+.0016*hz(m)/5*np.sin(2*np.pi*5.1*k+c*30)+rng.random())%1; y=y+2*ph-1
    return lp(y/5,min(5200,hz(m)*6))*np.minimum(1,k/.35)*np.clip((d-k)/.4,0,1)
@memo
def choir(m,d):
    k=np.arange(int(SR*d))/SR; y=0
    for c in(-.07,0,.08): y=y+sum(np.sin(2*np.pi*hz(m+c)*j*k+rng.random()*6)*np.exp(-((hz(m)*j-700)/500)**2)+.25*np.sin(2*np.pi*hz(m+c)*j*k)/j**2 for j in range(1,7))
    return y/3*np.minimum(1,k/.5)*np.clip((d-k)/.6,0,1)
@memo
def bass(m,d): k=np.arange(int(SR*d))/SR; f=hz(m); return np.tanh(1.6*(np.sin(2*np.pi*f*k)+.35*np.sin(4*np.pi*f*k)*np.exp(-6*k)+.15*np.sin(6*np.pi*f*k)*np.exp(-9*k)))*np.exp(-1.6*k)*env(k,d,.006)
@memo
def saw(m,d,cut): k=np.arange(int(SR*d))/SR; y=sum(2*((hz(m+c)*k+c*7)%1)-1 for c in(-.06,.06)); return lp(y/2,cut)*np.exp(-4*k)*env(k,d,.004)
@memo
def lead(m,d): k=np.arange(int(SR*d))/SR; f=hz(m); ph=2*np.pi*(f*k+.004*f/5.5*np.sin(2*np.pi*5.5*k)*np.minimum(1,k/.3)); return (np.sin(ph)+.3*np.sin(2*ph)+.12*np.sin(3*ph))*env(k,d,.03,.12)
kk=np.arange(int(SR*.32))/SR; KICK=np.sin(2*np.pi*np.cumsum(130*np.exp(-28*kk)+48)/SR)*np.exp(-10*kk)+.15*np.exp(-300*kk)
ks=np.arange(int(SR*.25))/SR; SNARE=.6*hp(rng.standard_normal(len(ks)),1500)*np.exp(-20*ks)+.5*np.sin(2*np.pi*190*ks)*np.exp(-26*ks); CLAP=sum(np.pad(hp(lp(rng.standard_normal(int(SR*.16)),6000),900)*np.exp(-30*np.arange(int(SR*.16))/SR),(int(d*SR),1323-int(d*SR)))for d in(0,.011,.023))
kh=np.arange(int(SR*.07))/SR; HAT=hp(rng.standard_normal(len(kh)),7000)*np.exp(-65*kh); SHK=hp(rng.standard_normal(len(kh)),5000)*np.sin(np.pi*kh/.07)**2*.6
kt=np.arange(int(SR*.9))/SR; TOM=np.sin(2*np.pi*np.cumsum(40*np.exp(-9*kt)+62)/SR)*np.exp(-5*kt)+.2*lp(rng.standard_normal(len(kt)),900)*np.exp(-22*kt)
kc=np.arange(int(SR*1.8))/SR; CYM=hp(rng.standard_normal(len(kc)),4500)*np.exp(-2.6*kc)*.5
# (tempo, swing, verse chords, chorus chords, verse tune, chorus tune) ; tunes are 8 eighths a bar
S={'march':(112,0,[(38,(62,65,69)),(38,(62,65,69)),(43,(62,67,70)),(45,(61,64,69)),(38,(62,65,69)),(46,(62,65,70)),(45,(61,64,67)),(38,(62,65,69))],[(41,(65,69,72)),(48,(64,67,72)),(38,(65,69,74)),(45,(64,69,73)),(43,(67,70,74)),(38,(65,69,74)),(45,(64,67,73)),(38,(62,65,69))],
 '62 . 62 . 65 . 69 .|68 69 68 69 65 . 62 .|67 . 67 . 70 . 74 .|73 . 69 . 64 . . .|62 . 62 . 65 . 69 .|70 . 69 . 65 . 67 .|69 68 67 . 64 . 61 .|62 . . . 50 . 62 .','77 . . 76 77 . 81 .|79 . 76 . 72 . . .|77 . . 76 77 . 74 .|76 . 73 . 69 . . .|79 . . 78 79 . 82 .|81 . 77 . 74 . . .|76 77 76 73 . 69 . 73|74 . . . 62 . 74 .'),
 'funny':(116,.14,[(48,(64,67,72)),(45,(64,69,72)),(50,(62,65,69)),(43,(62,67,71))]*2,[(41,(65,69,72)),(43,(67,71,74)),(40,(64,67,71)),(45,(64,69,72)),(41,(65,69,72)),(43,(67,71,74)),(48,(64,67,72)),(48,(64,67,72))],
 '76 . 79 76 . 72 . 74|72 . . 76 72 . 69 .|74 . 77 74 . 69 . 72|71 . 74 . 79 . . .|76 . 79 76 . 84 . 83|81 . . 76 72 . 76 .|77 . 76 74 . 72 . 69|71 72 74 . 67 . . .','81 . 81 79 77 . 76 .|79 . 79 77 74 . . .|76 . 79 . 83 . 79 .|81 . . 76 . . 72 .|77 . 77 76 74 . 72 .|74 . 76 77 79 . 83 .|84 . . 79 . 76 . 79|84 . . . . . . .'),
 'hero':(92,0,[(45,(60,64,69)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,67))]*2,[(41,(60,65,69)),(43,(62,67,71)),(45,(60,64,69)),(48,(64,67,72)),(41,(60,65,69)),(43,(62,67,71)),(48,(64,67,72)),(48,(64,67,72))],
 '69 . . 72 71 . 67 .|69 . . . . . 64 .|67 . . 72 71 . 72 .|74 . . . . . . .|76 . . 74 72 . 71 .|72 . . . 69 . . .|67 . 69 . 72 . 76 .|74 . . . 71 . . .','77 . . 76 . 72 . .|79 . . 77 . 74 . .|76 . . 81 . . 79 .|79 . 76 . 72 . . .|77 . . 81 . 84 . .|83 . . 79 . 74 . .|84 . . . 79 . 76 .|84 . . . . . . .'),
 'myth':(76,0,[(50,(62,65,69)),(46,(62,65,70)),(53,(60,65,69)),(48,(60,64,67))]*2,[(46,(62,65,70)),(48,(64,67,72)),(50,(65,69,74)),(53,(65,69,72)),(46,(62,65,70)),(48,(64,67,72)),(50,(62,66,69)),(50,(62,66,69))],
 '74 . . 77 . 76 74 .|70 . . . 74 . . .|72 . . 77 . 76 77 .|76 . . . 72 . . .|74 . . 81 . 79 77 .|77 . . . 74 . . .|72 . 77 . 81 . 79 .|76 . . . . . . .','82 . . 81 . 77 . .|79 . . 84 . . 79 .|81 . . 77 . 74 . .|77 . 79 . 81 . . .|82 . . 86 . 82 . .|84 . . 79 . 76 . .|78 . . . 81 . . .|86 . . . . . . .'),
 'horror':(70,0,[(38,(57,62,65)),(38,(56,62,65)),(34,(58,62,65)),(33,(57,61,64))]*2,[(43,(58,62,67)),(38,(57,62,65)),(34,(58,62,65)),(33,(55,61,64)),(43,(58,62,67)),(39,(58,63,67)),(38,(57,62,65)),(38,(57,62,65))],
 '86 . 81 . 77 . . .|85 . 80 . 77 . . .|86 . 82 . 77 . . .|85 . . . . . . .|86 . 81 . 77 . 76 .|74 . . . . . . .|82 . . 81 . . 77 .|76 . . . . . . .','91 . 86 . 82 . . .|89 . 86 . 81 . . .|86 . 82 . 77 . 74 .|85 . . . 79 . . .|91 . 86 . 82 . 79 .|87 . . . 82 . . .|86 . 81 . 77 . 74 .|86 . . . . . . .'),
 'tech':(104,0,[(45,(60,64,67)),(41,(57,60,64)),(48,(59,64,67)),(43,(59,62,69))]*2,[(41,(60,64,69)),(43,(62,67,71)),(45,(64,67,72)),(40,(59,64,67)),(41,(60,64,69)),(43,(62,67,71)),(48,(64,67,71)),(48,(64,67,71))],
 '. . 76 . . 74 . 72|. . 69 . . 72 . .|. . 76 . . 79 . 76|74 . . . . . . .|. . 76 . . 74 . 72|. . 81 . . 79 . .|. . 79 . 76 . 72 .|74 . . . 71 . . .','81 . . 79 . 76 . .|79 . . 83 . . 79 .|84 . . 83 . 79 . .|76 . 79 . 83 . . .|81 . . 84 . 88 . .|86 . . 83 . 79 . .|84 . . . 83 . 79 .|84 . . . . . . .')}
bpm,swing,VC,CC,VT,CT=S[mood]; b=60/bpm; bars=int(np.ceil(T/(4*b))); P=lambda s:[[None if x=='.' else int(x) for x in q.split()] for q in s.split('|')]; VT,CT=P(VT),P(CT)
for q in VT+CT: assert len(q)==8
for bar in range(bars):
    t=bar*4*b; sec=(bar//8)%2; pr=bar/bars; last=bar>=bars-2; ch=(CC if sec else VC)[bar%8]; tu=(CT if sec else VT)[bar%8]; r,c=ch; big=sec and not last; e8=lambda j:t+(j+(swing*2 if j%2 else 0))*b/2; intro=bar<2; fill=bar%8==7 and not last
    def tune(f,g,pan,wet,mul=1.0):
        if intro: return
        for j,m in enumerate(tu):
            if m: L=next((x for x in range(1,9-j) if j+x>7 or tu[j+x]),1); put(e8(j),f(m,round(max(.35,L*b/2*mul),2)),g,pan,wet)
    if mood=='funny':
        for q in range(4): put(t+q*b,bass(r-12 if q%2==0 else r-5,round(b*.8,2)),.17,0,.05); put(e8(q*2+1),pluck(c[0],.3,5000,.985),.10,-.4); put(e8(q*2+1),pluck(c[1],.3,5000,.985),.10,.1); put(e8(q*2+1),pluck(c[2],.3,5000,.985),.10,.4)
        tune(lambda m,d:marimba(m,.6),.36,.2,.35)
        if big: tune(lambda m,d:pluck(m-12,.5,7000,.992),.2,-.3,.3); [put(t,strings(m,round(4*b+.4,2)),.035,(i-1)*.5,.5) for i,m in enumerate(c)]
        if not intro and not last:
            put(t,KICK,.32,0,.02); put(t+2*b,KICK,.28,0,.02); put(t+3.5*b,KICK,.16,0,.02) if big else 0
            for q in(1,3): put(t+q*b,CLAP if big else SNARE*.6,.14,.05,.2)
            for j in range(8): put(e8(j),SHK if j%2 else HAT*.6,.10 if j%2 else .05,.35,.1)
    if mood=='march': # stomping tuba and snare, sneaky plucks, low brass tune: evil but silly
        for q in range(4): put(t+q*b,bass(r-12 if r>43 and q%2==0 else (r if q%2==0 else r-5),round(b*.6,2)),.26,0,.06); put(e8(q*2+1),pluck(c[q%3],.22,4200,.98),.13,-.35+.25*q)
        tune(lambda m,d:saw(m-12,round(min(d,.42),2),1500),.24,-.1,.3); tune(lambda m,d:marimba(m,.5),.2,.3,.35)
        if big: tune(lambda m,d:strings(m,round(d+.15,2)),.10,.1,.5); [put(t,strings(m,round(4*b+.3,2)),.03,(i-1)*.6,.5) for i,m in enumerate(c)]
        if not last:
            put(t,KICK,.34,0,.03); put(t+2*b,KICK,.3,0,.03)
            for q in (range(4) if not intro else (3,)):
                put(t+q*b,SNARE,.12 if q%2 else .07,.1,.25)
                if q in(1,3): [put(t+(q+.5)*b+j*b/6,SNARE,.05+.012*j,.1,.2) for j in range(3)]
            if big: [put(t+q*b,TOM,.14,-.2,.3) for q in(1,3)]
        if bar%8==0 and bar: put(t,CYM,.09,.2,.4)
        if fill: [put(t+2*b+j*b/4,SNARE,.05+.014*j,-.2+.05*j,.3) for j in range(8)]
    if mood=='hero':
        for i,m in enumerate(c): put(t,strings(m,round(4*b+.5,2)),.07+.04*sec,(i-1)*.6,.5)
        put(t,strings(r-12 if r>43 else r,round(4*b+.5,2)),.10,0,.3)
        for j in range(8): put(e8(j),pluck((c+(c[0]+12,))[(0,1,2,3,2,1,2,1)[j]],1.2,3800+1500*sec,.996),.10,-.25+.07*j,.35)
        if not intro: tune(lambda m,d:piano(m,round(d+.8,2)),.17,.1,.4)
        if big: tune(lambda m,d:strings(m,round(d+.25,2)),.09,-.1,.5)
        if bar>=4 and not last: put(t,TOM,.42,0,.35); put(t+2.5*b,TOM,.3,.1,.35); put(t+2*b,SNARE,.12,0,.4) if sec else 0; [put(e8(j),HAT,.04,.3,.1) for j in range(8)] if sec else 0
        if bar%8==0 and bar: put(t,CYM,.10,.2,.4)
        if fill: [put(t+3*b+j*b/4,TOM,.16+.05*j,-.3+.2*j,.3) for j in range(4)]
    if mood=='myth':
        for i,m in enumerate(c): put(t,choir(m,round(4*b+.8,2)),.07+.03*sec,(i-1)*.7,.6)
        put(t,strings(r-12 if r>47 else r,round(4*b+.6,2)),.11,0,.4); A_=[r,c[0],c[1],c[2],c[0]+12,c[2],c[1],c[0]]
        for j in range(8): put(e8(j),pluck(A_[j]+(12 if sec and j%2 else 0),2.2,4200,.998),.12,-.5+.14*j,.5)
        tune(lambda m,d:lead(m,round(d+.12,2)),.085,.15,.6)
        if big: tune(lambda m,d:strings(m-12,round(d+.3,2)),.09,-.2,.6)
        if bar>=4 and not last: put(t,TOM,.34+.1*sec,-.1,.5); put(t+1.5*b,TOM,.16,.2,.5); put(t+3*b,TOM,.2,0,.5)
        if bar%8==0 and bar: put(t,CYM,.08,-.2,.5)
    if mood=='horror': # music box over low strings, slow heartbeat, a rising cluster before each new part
        put(t,strings(r,round(4*b+.6,2)),.15,0,.4); put(t,bass(r-0,round(3.6*b,2)),.12,0,.1)
        for i,m in enumerate(c): put(t,(strings if sec else choir)(m,round(4*b+.8,2)),.05,(i-1)*.7,.6)
        if not intro:
            for j,m in enumerate(tu):
                if m: put(e8(j),marimba(m,.9),.15,.2,.8); put(e8(j),piano(m-12,1.8),.08,-.2,.7)
        if not last: put(t,TOM,.26,0,.4); put(t+.32,TOM,.17,0,.4); put(t+2*b,TOM,.22,0,.4); put(t+2*b+.32,TOM,.14,0,.4)
        if fill: [put(t+j*b,strings(74+j,round((4-j)*b,2)),.035,.4*(-1)**j,.7) for j in range(4)]
    if mood=='tech':
        for i,m in enumerate(c): put(t,strings(m,round(4*b+.4,2)),.045+.02*sec,(i-1)*.8,.5)
        for j in range(8): put(e8(j),bass(r-12 if r>43 else r,round(b*.45,2)),.11 if j%2 else .15,0,.03)
        for j in range(16): put(t+j*b/4,saw((c+(c[0]+12,))[(j*3)%4]+(12 if sec and j%8>5 else 0),.22,1500+2200*pr+900*np.sin(bar)),.055,.6*np.sin(j*1.3),.4,.002)
        tune(lambda m,d:piano(m,round(d+.7,2)),.2,-.1,.5)
        if big: tune(lambda m,d:lead(m-12,round(d+.05,2)),.05,.2,.5)
        if bar>=2 and not last:
            for q in((0,1,2,3) if sec else (0,2)): put(t+q*b,KICK,.34,0,.02,.001)
            for q in(1,3): put(t+q*b,CLAP,.10+.04*sec,0,.3,.002)
            for j in range(8): put(e8(j),HAT,.055 if j%2 else .03,.3,.1,.002)
        if bar%8==0 and bar: put(t,CYM,.08,.3,.4)
k=np.arange(int(SR*1.9))/SR; ir=np.stack([lp(rng.standard_normal(len(k)),5200)*np.exp(-3.2*k)*np.minimum(1,k/.012) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
w=out[:n]+np.stack([fftconvolve(send[:n,i],ir[:,i])[:n] for i in(0,1)],1)*.9
w=np.stack([hp(w[:,i],38) for i in(0,1)],1); w/=np.percentile(np.abs(w),99.7); w=np.tanh(w*.85); w*=np.minimum(1,(n-np.arange(n))/SR/1.6)[:,None]; w/=np.abs(w).max()*1.1
f=wave.open(sys.argv[3] if len(sys.argv)>3 else 'bed.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((w*32767).astype(np.int16).tobytes()); f.close(); print(mood,'rms',round(float(20*np.log10(np.sqrt((w**2).mean()))),1),'bars',bars)
