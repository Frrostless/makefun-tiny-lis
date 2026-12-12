import os, bisect;f=os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/';o,=os.listdir(f);p=map(int, open(f+o).read().split());t=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+o[:-2]+'out','w')
for _ in range(next(p)):
 j=[]
 for n in(next(p)for _ in range(next(p))):
  u=bisect.bisect_left(j,n);j[u:u+1]=n,
 print(len(j), file=t)