from glob import*;n,=glob('/input/*');a=open(n).read().split()[1:];w=open('/output/'+n[7:-2]+'out','w').write
while a:
 R,C=map(int,a[:2]);a=a[2:];g='#'.join(a[:R]);a=a[R:];m=d=0
 for c in g[::-1]:m+=m+(c>'#')
 e=g.find('E');f=1<<g.find('S')
 while f and m>>e&1:f=(f<<1|f>>1|f<<C+1|f>>C+1)&m;m^=f;d+=1
 w(f'{f and d or-1}\n')