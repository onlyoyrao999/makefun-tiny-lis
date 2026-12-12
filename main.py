from bisect import*
from glob import*
f=glob('/input/*')[0];a=map(int,open(f).read().split()[1:]);w=open(f.replace('in','out'),'w').write
for n in a:
 d=[]
 while n:n-=1;x=next(a);i=bisect(d,x-1);d[i:i+1]=x,
 w(f'{len(d)}\n')