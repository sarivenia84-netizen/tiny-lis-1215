from bisect import*
from os import getenv
from pathlib import Path

f=lambda v,d:next(Path(getenv(v,d)).iterdir())
a=list(map(int,f("MAKEFUN_INPUT_DIR","/input").read_text().split()))
p=1;r=[]
for _ in range(a[0]):
 n=a[p];p+=1;t=[]
 for x in a[p:p+n]:
  i=bisect_left(t,x);del t[i:i+1];insort(t,x)
 p+=n;r+=str(len(t)),
f("MAKEFUN_OUTPUT_DIR","/output").write_text("\n".join(r)+"\n")
