import glob,bisect as b
f=glob.glob('/input/*')[0]
a=[*map(int,open(f).read().split())]
i=1;w=open(f'/output/{f[7:-2]}out','w')
while a[i:]:
 n=a[i];i+=1;d=[]
 for v in a[i:i+n]:j=b.bisect_left(d,v);d[j:j+1]=v,
 i+=n;print(len(d),file=w)