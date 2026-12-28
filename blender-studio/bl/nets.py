import numpy as np
def nets(D,n):
    """surface nets: one vertex per cell crossed by the surface, quads around crossed edges"""
    S=D<0; X,Y,Z=D.shape; c=np.zeros((X-1,Y-1,Z-1),np.int8)
    for i in (0,1):
        for j in (0,1):
            for k in (0,1): c+=S[i:X-1+i,j:Y-1+j,k:Z-1+k]
    I=np.argwhere((c>0)&(c<8)); idx=np.full(c.shape,-1,np.int32); idx[tuple(I.T)]=np.arange(len(I)); s=np.zeros((len(I),3)); w=np.zeros(len(I))
    co=[(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)]
    for a in co:
        for ax in range(3):
            if a[ax]: continue
            b=list(a); b[ax]=1; A=D[tuple((I+a).T)]; B=D[tuple((I+b).T)]; m=(A<0)!=(B<0); t=np.where(m,A/np.where(m,A-B,1),0); q=np.tile(np.array(a,float),(len(I),1)); q[:,ax]+=t; s+=q*m[:,None]; w+=m
    v=(I+s/w[:,None])*n; F=[]
    for ax in range(3):
        u,r=[(1,2),(2,0),(0,1)][ax]; sl=[slice(1,-1)]*3; sl[ax]=slice(0,-1); s2=list(sl); s2[ax]=slice(1,None)
        A=S[tuple(sl)]; B=S[tuple(s2)]; E=np.argwhere(A!=B); inn=A[tuple(E.T)]; o=np.ones(3,int); o[ax]=0; E=E+o
        eu=np.eye(3,dtype=int)[u]; er=np.eye(3,dtype=int)[r]; g=lambda e:idx[tuple(e.T)]; q=np.stack([g(E-eu-er),g(E-er),g(E),g(E-eu)],1); q[~inn]=q[~inn][:,::-1]; F.append(q)
    return v,np.concatenate(F).astype(np.int32)
