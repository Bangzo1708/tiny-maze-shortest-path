from glob import*
f=glob('/input/*')[0];o=open('/output'+f[6:-3]+'.out','w')
i=open(f);next(i)
for l in i:
 R,C=map(int,l.split());w=-~C;g=''.join(map(next,[i]*R))+'#'*w;d={g.find('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-w,p+w:
   if n not in d and g[n]>'#':d[n]=d[p]+1;q+=n,
 print(d.get(g.find('E'),-1),file=o)