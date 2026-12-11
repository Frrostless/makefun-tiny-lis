import bisect,os
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
f,=os.listdir(i)
a=map(int,open(i+"/"+f).read().split())
r=""
for _ in range(next(a)):
 t=[]
 for x in(next(a)for _ in range(next(a))):
  j=bisect.bisect_left(t,x);t[j:j+1]=x,
 r+=f"{len(t)}\n"
open(os.getenv("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-2]+"out","w").write(r)