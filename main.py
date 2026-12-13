import os,re
f,=os.listdir('/input')
h=open('/output/'+f[:-2]+'out','w')
for g in re.findall('\n(\D+)',open('/input/'+f).read()):
 w=g.find('\n')+1;g+='\n'*w;s=g.find('S');e=g.find('E');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y] not in '#\n' and y not in d:d[y]=d[x]+1;q.append(y)
 print(d.get(e,-1),file=h)