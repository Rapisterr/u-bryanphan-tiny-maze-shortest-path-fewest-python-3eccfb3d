import glob
f,=glob.glob('/input/*')
a=open(f).read().split()[1:]
h=open('/out'+f[3:-2]+'out','w')
while a:
 r,c=map(int,a[:2]);c+=1
 g='#'.join(a[2:r+2])+'#'*c
 a=a[r+2:]
 f={g.find('S')};e=g.find('E');s=f;d=0
 while f and e not in f:
  d+=1;f={x+d for x in f for d in(1,-1,c,-c)if g[x+d]!='#'}-s;s|=f
 print(d*(e in f)or-1,file=h)
