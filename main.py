from bisect import*;from itertools import*;from os import getenv,listdir
e=getenv;I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output');f=listdir(I)[0]
d=map(int,open(I+'/'+f).read().split());r=[]
for _ in[0]*next(d):
 t=[]
 for x in islice(d,next(d)):
  i=bisect_left(t,x);t[i:i+1]=[x]
 r+=len(t),
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,r)))