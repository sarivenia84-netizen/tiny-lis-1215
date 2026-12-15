from bisect import*
import os
d=os.environ.get("MAKEFUN_INPUT_DIR","/input");p=os.listdir(d)[0];a=iter(map(int,open(d+'/'+p).read().split()));r=[]
for _ in range(next(a)):
 n=next(a);t=[]
 for _ in range(n):
  x=next(a);i=bisect_left(t,x);t[i:i+1]=[x]
 r+=str(len(t)),
open(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")+'/'+p[:p.rfind('.')]+'.out','w').write('\n'.join(r))