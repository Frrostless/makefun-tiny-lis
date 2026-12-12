import os, bisect;p=os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/';j,=os.listdir(p);n=map(int, open(p+j).read().split());x=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+j[:-2]+'out','w')
for _ in range(next(n)):
 t=[]
 for c in(next(n)for _ in range(next(n))):
  y=bisect.bisect_left(t,c);t[y:y+1]=c,
 print(len(t), file=x)