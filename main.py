import glob
f,=glob.glob('/input/*')
o=open('/output/'+f[7:-2]+'out','w')
_,*a=open(f).read().split()
while a:
 r,w=map(int,a[:2]);w+=1;g='#'.join(a[2:2+r])+'#'*w;a=a[2+r:];v={g.find('S'):0};q=[*v]
 for x in q:
  for n in x-1,x+1,x-w,x+w:
   if n not in v!=g[n]>'#':v[n]=-~v[x];q+=n,
 print(v.get(g.find('E'),-1),file=o)