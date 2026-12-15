from bisect import*
from os import getenv
from pathlib import Path

f=lambda v,d:next(Path(getenv(v,d)).iterdir())
p=f("MAKEFUN_INPUT_DIR","/input");a=iter(map(int,p.read_text().split()));r=[]
for _ in range(next(a)):
 n=next(a);t=[]
 for _ in range(n):
  x=next(a);i=bisect_left(t,x)
  if i==len(t):t+=[x]
  else:t[i]=x
 r+=str(len(t)),
(Path(getenv("MAKEFUN_OUTPUT_DIR","/output"))/p.name).write_text("\n".join(r)+"\n")
