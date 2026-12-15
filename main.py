import os
from bisect import bisect_left as b
g=os.getenv
os.chdir(g("MAKEFUN_INPUT_DIR","/input"))
f=os.listdir()[0]
a=map(int,open(f).read().split())
next(a)
s=""
for n in a:
 t=[]
 for x in map(next,[a]*n):
  i=b(t,x)
  t[i:i+1]=x,
 s+=f"{len(t)}\n"
open(g("MAKEFUN_OUTPUT_DIR", "/output") + "/" + f[:-2] + "out", "w").write(s)
