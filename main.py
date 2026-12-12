import os, bisect;d=os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/';g,=os.listdir(d);a=map(int, open(d+g).read().split());p=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+g[:-2]+'out','w')
for _ in range(next(a)):
 t=[]
 for x in(next(a)for _ in range(next(a))):
  k=bisect.bisect_left(t,x);t[k:k+1]=x,
 print(len(t), file=p)