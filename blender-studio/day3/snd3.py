"""python ../day2/snd2.py : voice.wav + original music with cut-outs + home-made effects (cues.json) -> mix.wav"""
import json,re,sys,wave,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=44100; J=json.load(open('words.json')); T=J['total']; N=int(T*SR); W=[x for s in J['shots'] for x in s['words']]; nm=lambda x:re.sub(r"[^a-z0-9']",'',x.lower()); C=json.load(open('cues.json'))
subprocess.run([sys.executable,'../day2/bed4.py',str(T+.5),C['mood'],'bed.wav'],check=True)
def rd(f):
    w=wave.open(f); c=w.getnchannels(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,c)/32768; x=np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]; return np.repeat(x,2,1) if c==1 else x
v=rd('voice.wav')[:,0]; bed=rd('bed.wav'); fx=np.zeros(N,np.float32); rng=np.random.default_rng(5); WL=[nm(x[2]) for x in W]
def when(q):  # "words" = start of them, "words>" = end, number = seconds
    if isinstance(q,(int,float)): return q
    e=q.endswith('>'); q=q.rstrip('>').split(); i=next(i for i in range(len(W)) if WL[i:i+len(q)]==q); return W[i+len(q)-1][1] if e else W[i][0]
tt=lambda d:np.arange(int(SR*d))/SR
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2:sosfilt(butter(o,f,fs=SR,output='sos'),x)
no=lambda d:rng.standard_normal(int(SR*d))
def add(c,t,g):
    i=int(t*SR)
    if i<0: c=c[-i:]; i=0
    if i<N: c=c[:N-i]; fx[i:i+len(c)]+=g*c
def sw(a,b,d): k=tt(d); return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,len(k)))/SR)*np.sin(np.pi*k/d)
def thud(f=60,d=.5): k=tt(d); return np.sin(2*np.pi*np.cumsum(f*1.4*np.exp(-22*k)+f)/SR)*np.exp(-9*k)
def metal(f,d,dec=5): k=tt(d); return sum(a*np.sin(2*np.pi*f*r*k+r)*np.exp(-dec*r**.5*k) for r,a in((1,1),(2.76,.6),(5.4,.4),(8.9,.25),(1.51,.4)))/2
def fade(x,a,b): n=len(x); k=np.arange(n)/SR; return x*np.minimum(1,k/a)*np.minimum(1,(n/SR-k)/b)
def click(d=.03,f=2500): return bp(no(d),f*.6,min(18000,f*1.6))*np.exp(-150*tt(d))*2
HUM=lambda d:(np.sin(2*np.pi*55*tt(d))+.8*np.sin(2*np.pi*55.6*tt(d))+.7*np.sin(2*np.pi*82.5*tt(d)+1)+.45*np.sin(2*np.pi*110.3*tt(d))+.28*np.sin(2*np.pi*165*tt(d))+.16*np.sin(2*np.pi*220.7*tt(d)))/2.6*(.8+.2*np.sin(2*np.pi*.6*tt(d)))
def play(kind,t,g):
    if kind=='kick': add(thud(75,.5),t,1.3*g); add(bp(no(.16),300,2600)*np.exp(-24*tt(.16)),t,1.1*g); [add(bp(no(.05),700,3000)*np.exp(-70*tt(.05)),t+.11+i*.07,.45*g/(i+1)) for i in range(3)]
    if kind=='zip': d=.3; k=tt(d); add(sum(bp(no(d),f,f*1.5)*np.exp(-((k/d-i/5)*4)**2) for i,f in enumerate((900,1400,2100,3000,4200,5600)))*(.6+.4*np.sign(np.sin(2*np.pi*85*k))),t,.5*g)
    if kind=='clack': add(click(.05,1800),t,.7*g); add(click(.05,2600)+.4*metal(900,.05,30),t+.11,.8*g)
    if kind=='crate': add(thud(85,.3),t,.9*g); add(bp(no(.12),200,1500)*np.exp(-35*tt(.12)),t,.8*g)
    if kind=='truck': d=1.7; k=tt(d); f=np.linspace(38,58,len(k)); ph=np.cumsum(f)/SR; add(fade(lp(2*(ph%1)-1+.5*(2*((ph*2.02)%1)-1)+.4*no(d),420),.15,.5),t,.5*g); add(fade(bp(no(.4),3000,9000),.03,.3),t+1.35,.16*g)
    if kind=='trombone':
        for i,(m,d) in enumerate(((58,.26),(57,.26),(56,.26),(55,.95))): k=tt(d); f=440*2**((m-69)/12); f=f*(1+(.022*np.sin(2*np.pi*6*k) if i==3 else 0)-(.05*(k/d)**3 if i==3 else 0)); ph=np.cumsum(f*np.ones(len(k)))/SR; x=sum(np.sin(2*np.pi*j*ph)/j**.9*np.exp(-((j-3)/5)**2) for j in range(1,11)); add(fade(x*(.55+.45*np.sin(np.pi*np.minimum(1,k/.2)))/2.2,.03,.09),t+i*.27,.62*g)
    if kind=='flop': add(bp(no(.3),150,1100)*np.exp(-13*tt(.3)),t,1.2*g); add(thud(95,.25),t,.8*g); add(bp(no(.12),250,1500)*np.exp(-28*tt(.12)),t+.17,.6*g)
    if kind=='reg': add(click(.05,3000),t,.6*g); [add(metal(f,.9,6),t+.07+i*.09,.3*g) for i,f in enumerate((2093,2637))]
    if kind=='tick': add(metal(1568,.22,18),t,.28*g); add(click(.02,4000),t,.3*g)
    if kind=='coins': [add(metal(2400+500*rng.random(),.2,20),t+i*.06+.02*rng.random(),.14*g) for i in range(9)]
    if kind=='pop': add(sw(300,900,.07),t,.35*g)
    if kind=='whoosh': x=bp(no(.34),400,3500); add(x*np.sin(np.pi*tt(.34)/.34)**2,t,.5*g)
    if kind=='slam': add(thud(55,.6),t,1.2*g); add(lp(no(.2),900)*np.exp(-20*tt(.2)),t,.9*g)
    if kind=='boing': k=tt(.45); add(np.sin(2*np.pi*np.cumsum(240+130*np.sin(2*np.pi*13*k)*np.exp(-5*k))/SR)*np.exp(-6*k),t,.4*g)
    if kind=='roll': [add(sw(330+40*i,520+40*i,.13),t+i*.17,.22*g) for i in range(6)]
    if kind=='click': add(click(.04,1300),t,1.1*g); add(thud(130,.1),t,.7*g); add(click(.03,2100),t+.13,.5*g)
    if kind=='crickets':
        for j in range(3): [add(np.sin(2*np.pi*4300*tt(.035))*np.sin(np.pi*tt(.035)/.035),t+j*.42+i*.055,.17*g) for i in range(4)]
    if kind=='dig': d=1.1; k=tt(d); ph=np.cumsum(46+10*np.sin(2*np.pi*1.3*k))/SR; add(fade(lp(2*(ph%1)-1+.5*no(d),380),.1,.3),t,.5*g); add(fade(bp(no(.5),500,3500),.05,.35),t+.35,.4*g)
    if kind=='clang': add(metal(410,.9,5),t,.55*g); add(click(.03,3000),t,.5*g)
    if kind=='doors': d=1.3; add(fade(lp(no(d),260)*3+.25*bp(no(d),700,1600),.15,.12),t,.5*g); add(thud(48,.9),t+d-.08,1.5*g); add(metal(170,.9,6),t+d-.08,.5*g)
    if kind=='flush': d=1.7; k=tt(d); x=bp(no(d),350,2600)*(.75+.25*np.sin(2*np.pi*(5+7*k/d)*k))*np.minimum(1,k/.12)*np.exp(-1.6*k)+.5*lp(no(d),500)*np.exp(-2.4*k); add(click(.03,1500),t-.08,.6*g); add(x,t,.8*g); [add(sw(330-30*i,210-20*i,.09),t+1.1+i*.12,.25*g) for i in range(4)]
    if kind=='squeak': k=tt(.38); add(np.sin(2*np.pi*np.cumsum(1900+900*np.minimum(1,k/.2)+60*np.sin(2*np.pi*31*k))/SR)*np.sin(np.pi*k/.38)**.7,t,.16*g)
    if kind=='creepy': d=3.2; k=tt(d); add(sum(a*np.sin(2*np.pi*f*k+j)*np.exp(-1.1*k) for j,(f,a) in enumerate(((146.8,1),(155.6,.55),(293.7,.35),(73.4,.9),(587,.12))))*np.minimum(1,k/.012)/2.2,t,.62*g); add(fade(bp(no(d),180,320),1.2,1.4),t,.10*g)
    if kind=='shake': d=2.6; add(fade(lp(no(d),110,3)*7+.35*lp(no(d),400),.5,1.1),t,.36*g)
    if kind=='hum': d=max(.5,N/SR-t); add(np.minimum(1,tt(d)/.9)*HUM(d),t,.62*g)
    if kind=='crack':
        add(bp(no(.5),120,5000)*np.exp(-11*tt(.5)),t,1.7*g); add(thud(42,1.4),t,2*g); d=2.8; add(fade(lp(no(d),130,3)*7,.03,1.6),t,.55*g)
        for i in range(26): q=rng.random()**1.4*2.4; add(bp(no(.12),200+600*rng.random(),1800+2500*rng.random())*np.exp(-40*tt(.12)),t+.12+q,(.8-.28*q)*g)
        for i in range(9): add(thud(70+50*rng.random(),.22),t+.5+2*rng.random(),.5*g)
    if kind=='jet': d=2.6; k=tt(d); f=np.concatenate([np.linspace(230,300,len(k)//2),np.linspace(300,150,len(k)-len(k)//2)]); ph=np.cumsum(f)/SR; e=np.exp(-((k-1.1)/.62)**2); add((bp(no(d),180,2400)*1.1+.30*(2*(ph%1)-1)*.6+.2*np.sin(2*np.pi*ph*4))*e,t,.55*g)
    if kind=='engine': d=3.6; k=tt(d); r=9+7*np.minimum(1,k/1.6); ph=np.cumsum(r)/SR; pu=np.exp(-9*(ph%1)); add(fade(lp(no(d),500,2)*pu*4+.5*np.sin(2*np.pi*62*k)*pu,.05,.6),t,.42*g)
    if kind=='beep': k=tt(.5); add(np.sin(2*np.pi*1240*k)*np.exp(-7*k)*np.minimum(1,k/.004),t,.3*g); add(np.sin(2*np.pi*1240*k)*np.exp(-7*k),t+.16,.1*g)
    if kind=='hum2': d=1.8; add(fade(HUM(d),.2,.5),t,.5*g)
    if kind=='down': add(sw(900,60,.6),t,.4*g)
    if kind=='ring': d=1.15; k=tt(d); add(sum(np.sin(2*np.pi*f*k) for f in(1318,1568,2637))/3*(.5+.5*np.sign(np.sin(2*np.pi*22*k)))*np.minimum(1,(d-k)/.35),t,.34*g)
    if kind=='creak': k=tt(.9); add(bp(2*((np.cumsum(70+45*np.sin(2*np.pi*1.3*k))/SR)%1)-1,300,1900)*np.sin(np.pi*k/.9),t,.4*g)
    if kind=='sting':
        n=tt(1.1); [add(np.sin(2*np.pi*f*n+2*np.sin(12*np.pi*n))*np.exp(-3*n)*np.minimum(1,n/.01),t,.13*g) for f in(622,659,932)]; add(sw(90,38,.5),t,.6*g)
for q,kind,off,*g in C['fx']: play(kind,when(q)+off,g[0] if g else 1)
rms=lambda x:np.sqrt((x**2).mean())+1e-9; act=v[np.abs(v)>.02]; bed*=rms(act)*10**(-9.5/20)/rms(bed)
h=441; e=np.sqrt(np.add.reduceat(v**2,np.arange(0,N,h))/h); g=0; G=[]
for q in e: y=min(1,q/.03); g+=(y-g)*(.35 if y>g else .035); G.append(g)
gv=np.interp(np.arange(N),np.arange(len(G))*h,G); bed*=(1-.36*gv)[:,None]
K=[(0,C['music'][0][2])]  # [words, offset, level, seconds to get there]
lv=np.zeros(N,np.float32); cur=0.; pts=[]
for q,o,l,f in C['music']: t=when(q)+o; pts+=[(t,cur),(t+f,l)]; cur=l
for a,b in zip(pts,pts[1:]): assert b[0]>=a[0]-1e-6,(a,b)
bed*=np.interp(np.arange(N)/SR,[p[0] for p in pts],[p[1] for p in pts])[:,None]
fx=fx*(1-.45*gv)*.62*rms(act)/.13; fx=np.tanh(fx*1.15)/1.15; m=v*1.0+fx; mix=m[:,None]+bed; mix[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; pk=np.abs(mix).max(); mix=np.tanh(mix/pk*1.25)/np.tanh(1.25)*.95
w=wave.open('mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32000).astype(np.int16).tobytes()); w.close()
db=lambda x:round(float(20*np.log10(rms(x))),1); sp=gv>.6; print('while someone talks: voice',db(v[sp]),'music',db(bed[sp]),'fx',db(fx[sp]),'| fx',len(C['fx']),'| total',T)
