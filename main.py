import glob,bisect as b
f=glob.glob('/input/*')[0]
a=[*map(int,open(f).read().split())][1:]
w=open(f'/output/{f[7:-2]}out','w')
while a:
 d=[];n=a.pop(0)
 for x in a[:n]:j=b.bisect_left(d,x);d[j:j+1]=x,
 a=a[n:];print(len(d),file=w)