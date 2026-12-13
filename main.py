import glob
f,=glob.glob('/input/*')
T,*t=open(f).read().split()
w=open('/output/'+f[7:-2]+'out','w')
while t:
 R,C,*t=t;R=int(R);C=int(C)+1;g='#'.join(t[:R]);t=t[R:];m=a=b=d=0
 for c in g[::-1]:m+=m+(c>'#');a+=a+(c>'R');b+=b+(c=='E')
 while a&b==0<a:m-=a;a=(a<<1|a>>1|a<<C|a>>C)&m;d+=1
 print(a and d or-1,file=w)