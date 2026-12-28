"""sculpt the giant with smooth distance fields -> npz meshes. python geo.py"""
import numpy as np
import sys; sys.path.insert(0,'bl'); from nets import nets
V=lambda *a:np.array(a,float)
def ell(p,c,r): q=(p-V(*c))/V(*r); k=np.linalg.norm(q,axis=-1); return (k-1)*min(r)
def cap(p,a,b,ra,rb=None):
    rb=ra if rb is None else rb; a,b=V(*a),V(*b); d=b-a; h=np.clip(((p-a)@d)/(d@d),0,1); return np.linalg.norm(p-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def su(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ss(a,b,k): return -su(-a,b,k)
def mesh(f,lo,hi,n,name):
    ax=[np.arange(l,h,n) for l,h in zip(lo,hi)]; P=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32); D=f(P)
    v,F=nets(D,n); v=v+V(*lo); np.savez('bl/'+name,v=v.astype(np.float32),f=F); print(name,len(v))
def head(m):
    def f(p):
        x,y,z=p[...,0],p[...,1],p[...,2]; q=p.copy(); q[...,0]=np.abs(x)
        d=ell(p,(0,.18,.55),(.76,.88,.78)); d=su(d,ell(p,(0,-.12,-.25),(.56,.62,.8)),.35); d=su(d,ell(p,(0,-.52,-.98),(.25,.24,.22)),.22)
        d=su(d,ell(q,(.47,-.5,-.02),(.23,.22,.2)),.2); d=su(d,cap(q,(.08,-.74,.46),(.52,-.6,.42),.12,.1),.12)
        d=su(d,cap(p,(0,.3,-.6),(0,.65,-2.1),.36,.42),.3)
        d=ss(d,ell(q,(.31,-.86,.2),(.24,.2,.19)),.12)
        n=su(cap(p,(0,-.74,.36),(0,-1.16,-.1),.09,.17),ell(q,(.15,-1.0,-.14),(.12,.13,.1)),.08); d=su(d,n,.1)
        d=ss(d,ell(q,(.09,-1.05,-.26),(.05,.07,.05)),.03)
        e=ell(q,(.31,-.62,.2),(.235,.235,.235)); d=su(d,e,.05)
        op={'c':.1,'o':.1,'w':.165,'s':.03}[m]; d=ss(d,ell(q,(.31,-.86,.19),(.19,.24,op)),.02)
        d=ss(d,cap(q,(.17,-.84,.02),(.44,-.72,.03),.018),.05); d=ss(d,cap(q,(.2,-.9,-.2),(.4,-.66,-.62),.022),.08)
        w=q[...,0]; zz=z-.45*w*w-(-.56); h={'c':.012,'o':.15,'w':.012,'s':.03}[m]
        q2=np.stack([x,y,zz],-1); d=su(d,cap(q2,(-.33,-.66,.055+h*.7),(.33,-.66,.055+h*.7),.06),.07); d=su(d,cap(q2,(-.28,-.68,-.06-h),(.28,-.68,-.06-h),.07),.07)
        d=ss(d,ell(q2,(0,-.72,0),(.36,.3,h+.006)),.02)
        r=ell(q,(.86,.12,.05),(.12,.3,.42)); r=su(r,ell(q,(.97,.16,.22),(.06,.24,.26)),.08); r=ss(r,ell(q,(1.02,.04,.1),(.09,.17,.26)),.05); d=su(d,r,.06)
        fm=np.clip((z-.5)*4,0,1)*np.clip((1.05-z)*4,0,1)*np.clip(-y*3-.6,0,1); d=d+.013*fm*np.sin(z*52+2.2*np.cos(x*4)+x*2)
        d=d+.007*np.sin(x*19+z*9)*np.sin(z*23+y*7)*np.sin(y*17)
        nk=np.clip((-z-1.05)*4,0,1); return d+.004*nk*np.sin(z*38+x*3)
    mesh(f,(-1.15,-1.45,-2.1),(1.15,1.2,1.45),.019,'head_'+m)
def hand(name,curl,spread,thumb):
    F=[]; nails=[]
    for i,(y,L) in enumerate(((-.42,1.0),(-.14,1.13),(.15,1.05),(.42,.84))):
        a=V(1.0,y,0); th=0; s=(i-1.5)*spread; pts=[a]
        for j,l in enumerate((.62,.42,.32)):
            th+=curl[j]; a=a+L*l*V(np.cos(th)*np.cos(s),np.cos(th)*np.sin(s),-np.sin(th)); pts.append(a)
        F.append(pts); nails.append((pts[-1],pts[-1]-pts[-2],th))
    T=[V(.3,-.5,-.05),V(.72,-.86,-.1-thumb*.2),V(1.02,-.9+thumb*.35,-.2-thumb*.5),V(1.25,-.82+thumb*.6,-.3-thumb*.75)]; nails.append((T[-1],T[-1]-T[-2],thumb))
    def f(p):
        d=ell(p,(.55,0,0),(.62,.56,.2)); d=su(d,cap(p,(-.6,0,0),(.2,0,0),.24,.27),.2)
        for k,q in enumerate(F+[T]):
            g=np.full(p.shape[:-1],9.)
            for j in range(3): g=su(g,cap(p,q[j],q[j+1],.115-.012*j,.1-.012*j),.03)
            for j in range(3): g=su(g,ell(p,q[j],(.145-.012*j,)*3),.05)
            d=su(d,g,.07)
            if k<4: d=su(d,cap(p,(.1,q[0][1]*.45,.13),q[0]+V(0,0,.08),.03,.045),.06)
        return d+.0012*np.sin(p[...,0]*40)*np.sin(p[...,1]*21+p[...,2]*15)
    P=np.array([q for r in F+[T] for q in r]); lo=np.minimum(P.min(0)-.25,V(-.75,-.7,-.4)); hi=np.maximum(P.max(0)+.25,V(1,.7,.4)); mesh(f,lo,hi,.019,name)
    np.savez('bl/'+name+'_n',p=np.array([n[0] for n in nails]),d=np.array([n[1] for n in nails]),t=np.array([n[2] for n in nails]))
def coat(p):
    x,y,z=p[...,0],p[...,1],p[...,2]
    d=cap(p,(0,.6,8.5),(0,1.4,14.5),2.5,2.7); d=su(d,cap(p,(0,1.4,14.5),(0,-.6,19.2),2.7,2.3),1.2); d=su(d,cap(p,(-3.1,-.5,18.6),(3.1,-.5,18.6),1.25),1)
    an=np.arctan2(x,-(y-.6)); r=np.hypot(x,(y-.6)); sk=np.maximum(np.abs(r-(2.45+(8.5-z)*.17+.22*np.sin(an*9+z*.3)*np.clip((9-z)/3,0,1)))-.14,np.abs(z-6)-3); sk=ss(sk,np.maximum(np.abs(x)-.5-(8.5-z)*.12,y),.2)
    d=su(d,sk,.5); fold=np.sin(z*2.1+x*1.1+np.sin(x*1.7+y))*np.sin(y*1.3+z*.8+x*.6); d=d+.13*fold
    c=cap(p,(-1.5,-1.9,19.9),(1.5,-1.9,19.9),.35); return su(d,cap(np.stack([np.abs(x),y,z],-1),(1.3,-2.1,19.8),(.35,-2.9,16.2),.33,.2),.25)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as T
    J=[lambda m=m:head(m) for m in 'cow']+[lambda:hand('h_open',(.05,.25,.25),.13,.1),lambda:hand('h_sill',(.35,.95,.5),.06,.2),lambda:hand('h_grip',(.75,.85,.6),.03,.9),lambda:mesh(coat,(-5,-4.5,2.5),(5,5,22),.13,'coat')]
    with T(3) as e: list(e.map(lambda f:f(),J))
