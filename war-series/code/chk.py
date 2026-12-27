"""chk.py N : brightness jumps + frames unlike both neighbours"""
import sys; from PIL import Image; import numpy as np
from concurrent.futures import ThreadPoolExecutor as P
n=int(sys.argv[1]); L=list(P(4).map(lambda i:np.asarray(Image.open(f'fr/{i:04d}.jpg').reduce(12).convert('L')).astype(np.float32),range(n)))
M=[a.mean() for a in L]; print('jumps',[(i,round(M[i-1]),round(M[i])) for i in range(1,n) if abs(M[i]-M[i-1])>5])
D=[np.abs(L[i]-L[i-1]).mean() for i in range(1,n)]; b=[i for i in range(1,n-1) if min(D[i-1],D[i])>1.6*np.abs(L[i+1]-L[i-1]).mean()+1]; print('odd',len(b),b)
