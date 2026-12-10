from bisect import*
import glob
f=glob.glob('/input/*')[0]
o=open(f'/output/{f[7:-3]}.out','w')
n=map(int,open(f).read().split())
for _ in range(next(n)):
 d=[]
 for _ in range(next(n)):
  x=next(n)
  j=bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=o)
