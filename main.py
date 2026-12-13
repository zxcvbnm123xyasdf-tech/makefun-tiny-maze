import sys,glob,os
from collections import deque
s=sys.stdin.read()
if not s.strip():
 f=glob.glob('/input/*.in');s=open(f[0]).read() if f else ''
t=s.split();i=1;out=[]
if t:
 for _ in range(int(t[0])):
  R,C=int(t[i]),int(t[i+1]);i+=2;g=t[i:i+R];i+=R
  S=[(r,c) for r in range(R) for c in range(C) if g[r][c]=='S'][0]
  q=deque([(S[0],S[1],0)]);seen={S};ans=-1
  while q:
   r,c,d=q.popleft()
   if g[r][c]=='E':ans=d;break
   for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
    x,y=r+dr,c+dc
    if 0<=x<R and 0<=y<C and g[x][y]!='#' and (x,y) not in seen:seen.add((x,y));q.append((x,y,d+1))
  out.append(str(ans))
o='\n'.join(out)
f=glob.glob('/input/*.in')
if f and os.path.isdir('/output'):open('/output/'+os.path.basename(f[0])[:-3]+'.out','w').write(o+'\n')
print(o)
