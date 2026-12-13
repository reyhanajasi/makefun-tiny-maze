import glob
f,=glob.glob('/input/*')
o=open('/output/'+f[7:-2]+'out','w').write
a=open(f).read().split()[1:]
while a:
 r,w=map(int,a[:2]);w+=1;g='#'.join(a[2:2+r])+'#'*w;a=a[2+r:];v={g.index('S'):0};q=[*v]
 for x in q:
  for n in x-1,x+1,x-w,x+w:
   if n not in v!=g[n]>'#':v[n]=-~v[x];q+=n,
 o('%s\n'%v.get(g.index('E'),-1))