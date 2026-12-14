import os
from bisect import*
s=os.listdir('/input')[-1]
g=map(int,open('/input/'+s).read().split())
f=open('/output/'+s[:-3]+'.out','w')
for q in range(next(g)):
 a=[]
 for _ in range(next(g)):j=bisect_left(a,x:=next(g));a[j:j+1]=x,
 print(len(a),file=f)
