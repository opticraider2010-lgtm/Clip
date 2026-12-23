import sys,glob,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
n=len(glob.glob('fr/*.jpg'))
def f(i):
    im=Image.open(f'fr/{i:04d}.jpg').convert('L'); im.draft('L',(230,410)); return np.asarray(im.resize((40,71))).astype(float)
L=list(T(8).map(f,range(n))); d=[abs(L[i]-L[i-1]).mean() for i in range(1,n)]
print(n,'big',[(i+1,round(x)) for i,x in enumerate(d) if x>14]); print('frozen',[i+1 for i,x in enumerate(d) if x==0]); print('white',[i for i in range(n) if (L[i]>235).mean()>.3][:9],'dark',[i for i in range(n) if L[i].mean()<14][:9])
