from bisect import*
from os import environ, listdir
E=environ.get
d=E("MAKEFUN_INPUT_DIR","/input");p=listdir(d)[0];a=iter(map(int,open(d+'/'+p).read().split()));r=[]
for _ in range(next(a)):
 n=next(a);t=[]
 for _ in range(n):
  x=next(a);i=bisect_left(t,x);t[i:i+1]=[x]
 r+=str(len(t)),
open(E("MAKEFUN_OUTPUT_DIR","/output")+"/"+p[:-3]+'.out','w').write('\n'.join(r))