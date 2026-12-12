import bisect as b,glob
f,=glob.glob('/input/*');a=map(int,open(f).read().split()[1:]);w=open(f.replace('in','out'),'w').write
for n in a:
 d=[]
 while n:n-=1;x=next(a);i=b.bisect_left(d,x);d[i:i+1]=x,
 w(f'{len(d)}\n')