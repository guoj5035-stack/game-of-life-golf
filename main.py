import os
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
f=os.listdir(i)[0]
d=open(i+"/"+f).read().split()
R,C,T=map(int,d[:3])
S=4*C+4;b=M=0
for k,ch in enumerate("".join(d[3:])):
 x=16**(k+k//C);M+=x;b+=x*(ch<".")

for _ in range(T):
 n=sum((b<<s)+(b>>s)for s in(4,S,S+4,S-4))
 b=M&n>>1&(n|b)&~n>>2
open(o+"/"+f[:-2]+"out","w").write("\n".join("".join(".#"[b>>r*S+4*c&1]for c in range(C))for r in range(R)))
