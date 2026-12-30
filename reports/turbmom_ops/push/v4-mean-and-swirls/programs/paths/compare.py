"""Version 9's kprime (paths.py.txt at d7784134) beside crowd_paths.py. Run in a folder holding version 9's *.py.txt programs, with programs/paths on PYTHONPATH; n = 4, radius 4. Legs: mine x, y-x, -y; theirs x, y, y-x."""
import sys,numpy as np
C={'__name__':'q'};exec(open('paths.py.txt').read(),C)
from crowd_paths import vparts
from first_order import P,source,transfer,legs
n,cut=4,4.
for T in (1,2,3,4):
  for u in (1,2):
    x,y=(np.array(v)*n for v in C['TR'][T]);W=C['ball'](n,cut);U,nu=C['ENG'][u],C['LOSS']['k2'];res=[]
    for nt in (240,480):
        o=C['Trio'](x/n,y/n,U,nu,nt);Po=o.Pi(*o.bare());Kp=C['kprime'](o,W/n,U,nu)/n**3;res.append((Po,Kp))
    k=[np.array(x/n),np.array(y/n-x/n),-np.array(y/n)];E=[float(U(np.sqrt(a@a))) for a in k];T0=source(k,E)/sum(a@a for a in k);g=W[(W!=0).any(1)]/n
    pc=[vparts(k[a],sum(b@b for b in k)-k[a]@k[a],g,U(np.sqrt((g*g).sum(1)))/n**3) for a in range(3)];p=transfer(k,T0);X=[transfer(k,sum(legs(T0,[pc[a][j] for a in range(3)]))) for j in range(3)];X=sum(X)
    Po,Kp=res[1];print('trio',T,'U%d'%u,'waves',len(g),'mine X/|P|',(X/np.linalg.norm(p)).round(5),'version 9',(Kp/np.linalg.norm(Po)).round(5),'at 240 steps',(res[0][1]/np.linalg.norm(res[0][0])).round(5),'| P dir mine',(p/np.linalg.norm(p)).round(4),'v9',(Po/np.linalg.norm(Po)).round(4),flush=True)
