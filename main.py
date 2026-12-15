import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(i)
h,g=open(i+'/'+f,'rb').read().split(b'\n',1)
_,c,t=map(int,h.split())
n=len(g)
a=int(g.hex(),16)
u=int('01'*n,16)
b=a&u
a+=11*b
while t:t-=1;s=sum((b<<8*d)+(b>>8*d) for d in(1,c,c+1,c+2));b=(s&(s|b)*2&~(s>>1|s>>2)&a>>4&u*2)>>1
open(o+'/'+f[:-2]+'out','wb').write((a-11*b).to_bytes(n))