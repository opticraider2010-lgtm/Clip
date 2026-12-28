import numpy as np,sys; sys.path.insert(0,'bl'); from nets import nets
def grid(lo,hi,n): ax=[np.arange(a,b,n,dtype=np.float32) for a,b in zip(lo,hi)]; return np.meshgrid(*ax,indexing='ij')
def out(n,D,lo,st): v,f=nets(D,st); v=v+np.array(lo); np.savez(f'bl/{n}.npz',v=v.astype(np.float32),f=f); print(n,len(v))
def island(seed):
    R=np.random.default_rng(seed); lo=(-15,-12,-25); st=.3; X,Y,Z=grid(lo,(15,12,1.5),st); P=R.uniform(0,6.28,12); a=np.arctan2(Y/10,X/13)
    rim=1+.05*np.sin(3*a+P[0])+.04*np.sin(5*a+P[1])+.025*np.sin(9*a+P[2]); t=np.clip(-Z/22,0,1); s=rim*np.where(t<.06,1-.6*t,(.964-.3*(t-.06)-.62*(t-.06)**1.6))
    r=np.sqrt((X/13)**2+(Y/10)**2); d=(r-s)*8; d+=.55*np.sin(X*.8+P[3]+.5*Z)*np.sin(Y*.9+P[4])*np.clip(t*9,0,1)+.35*np.abs(np.sin(a*11+P[5]+.35*np.sin(Z*.7)))*np.clip(t*12,0,1)*2-.35+.28*np.sin(Z*2.1+P[6]+np.sin(X*.7))*np.clip(t*9,0,1)
    d=np.maximum(d,Z+.05*np.sin(X*.7)*np.sin(Y*.8)); d=np.maximum(d,-(Z+22.5+1.5*np.sin(X*1.3)*np.sin(Y*1.4))); D=np.pad(d[1:-1,1:-1,1:-1],1,constant_values=1); out(f'isl{seed}',D,lo,st)
def cloud(seed):
    R=np.random.default_rng(seed+40); lo=(-2.7,-1.4,-.7); st=.045; X,Y,Z=grid(lo,(2.7,1.4,1.7),st); d=np.full(X.shape,9.,np.float32); k=.13
    for i in range(16):
        x=R.uniform(-1.75,1.75); h=1-abs(x)/2.1; c=(x,R.uniform(-.45,.45),R.uniform(0,.75)*h); r=R.uniform(.38,.62)*(.55+.5*h); q=np.sqrt((X-c[0])**2+(Y-c[1])**2+(Z-c[2])**2)-r; h_=np.clip(.5+.5*(q-d)/k,0,1); d=q*(1-h_)+d*h_-k*h_*(1-h_)
    d+=.022*np.sin(X*9+seed)*np.sin(Y*9)*np.sin(Z*9)+.01*np.sin(X*21)*np.sin(Y*19+1)*np.sin(Z*20); d=np.maximum(d,-(Z+.28)); D=np.pad(d[1:-1,1:-1,1:-1],1,constant_values=1); out(f'cl{seed}',D,lo,st)
{'i':lambda:[island(1),island(2)],'c':lambda:[cloud(i) for i in range(3)]}[sys.argv[1]]()
