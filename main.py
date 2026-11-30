from os import listdir,makedirs,getenv
import json as J
I=getenv('MAKEFUN_INPUT_DIR','/input');O=getenv('MAKEFUN_OUTPUT_DIR','/output')
makedirs(O,0o777,1)
M=lambda a:sorted(a)[len(a)//2]
for f in listdir(I):
 if f[-3:]=='.in':
  d=J.load(open(I+'/'+f));t=d['timestamps'];v=d['values']
  h=.3*M(v)
  A=[x for x in v if x>h];T=[y for x,y in zip(v,t)if x>h]
  m=len(A);L='no_change';o=None
  if m<15 or T[-1]-T[0]<14:L='insufficient_data'
  else:
   b=M(A[:m//4]);S=[M(A[j:j+5])for j in range(m-4)];e=S[-1]
   if not any(min(S[j:j+6])>b*1.15 for j in range(len(S)-5)):L='insufficient_data'if min(A[-2:])>b*1.3 else'no_change'
   else:
    G=(b+e)/2;w=b+max(.06*(e-b),.15*b)
    u=next((j for j in range(len(S)-5)if min(S[j:j+6])>G),0)
    while u>0 and S[u-1]>w:u-=1
    if m-u<7 or T[-1]-T[u]<14:L='insufficient_data'
    elif u<4 or T[u]-T[0]<7:L='no_change'
    elif max(S[u:])/e>1.3:L='spike_recovery';o=T[u]
    elif e/S[-11]>1.12:L='sustained_rise';o=T[u]
    else:L='step_stable';o=T[u]
  J.dump({'label':L,'onset_time':o},open(O+'/'+f[:-2]+'out','w'))
