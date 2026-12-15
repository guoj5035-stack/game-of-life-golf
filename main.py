import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(d)[0]
a=open(d+'/'+f).read().split()
r,c,t=map(int,a[:3])
u=int('1'*r*(c+1),16)
m=int(('1'*c+'0')*r,16)
b=int(('0'.join(a[3:])+'0').replace('#','1').replace('.','0'),16)
g=lambda k:u&~((y:=s^k*u)|y>>1|y>>2|y>>3)
for _ in range(t):
 h=b*17+(b>>4)
 s=(h<<4*c+4)+h+(h>>4*c+4)
 b=(g(3)|b&g(4))&m
b+=2*(u-m)
open(o+'/'+f.replace('.in','.out'),'w').write(f'{b:0{r*(c+1)}x}'.replace('0','.').replace('1','#').replace('2','\n'))