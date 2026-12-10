import os,bisect as b
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
i=1;w=open('/output/'+f[:-2]+'out','w')
while a[i:]:
 n=a[i];i+=1;d=[]
 for v in a[i:i+n]:j=b.bisect_left(d,v);d[j:j+1]=v,
 i+=n;print(len(d),file=w)