import glob,sys,numpy as np,os
P='/tmp/claude-0/s/114099247258/scratchpad/mirela/reports/turbmom_ops/push/memory-measured'; sys.path.insert(0,P)
import trio
from theory import Theory,direct,OUT
W='/tmp/claude-0/s/114099247258/scratchpad/mirela_work'
N=96; t=np.arange(21)*.012; f=sorted(glob.glob(W+'/g/g_*.npz')); d=np.array([np.load(x)['dF'] for x in f]).astype(float); F=np.geomspace(.25,4,17)
if not os.path.exists(W+'/gtab.npz'):
    z=np.load(P+'/set4.npz'); th=Theory(N,0.); K=int(th.k[-1]); r=np.arange(-K,K+1); q=(r[:,None,None]**2+r[None,:,None]**2+r[None,None]**2).ravel(); cnt=np.bincount(q[q<=th.K2],minlength=th.K2+1)
    U=z['spec'].astype(float).mean(0)/np.maximum(cnt,1); U[0]=0; fine=np.linspace(0,4*t[-1],961); Y=th.memory(U,fine,True)[1]
    tab=[]
    for fk in F:
        a=th.tables(U,np.exp(-np.array([np.interp(t/fk,fine,y) for y in Y]))); tab.append([direct(c,*a)[OUT[c]] for c in 'LMES'])
    np.savez(W+'/gtab.npz',tab=np.array(tab),spec=U*cnt)
g=np.load(W+'/gtab.npz'); tab=g['tab']; n=len(d); print(n,'draws; spectrum realised/target',np.mean([np.load(x)['spec'].sum() for x in f])/g['spec'].sum())
def pf(m,i): return np.array([np.exp(np.interp(np.log(max(m[j,i]/m[0,i],1e-9)),np.log(tab[:,i,j]/tab[:,i,0]),np.log(F))) for j in range(1,21)])
J=[(d.sum(0)-x)/(n-1) for x in d]
for i,c in enumerate('LMES'):
    a=pf(d.mean(0),i); se=np.sqrt((n-1)/n*((np.array([pf(j,i) for j in J])-a)**2).sum(0)); k=[1,2,3,5,7,9,12,15,19]
    print(c,'start/theory %.3f'%(d[:,0,i].mean()/tab[8,i,0]),'\n  lag   ',' '.join('%6.3f'%t[j+1] for j in k),'\n  fluid ',' '.join('%6.3f'%(d[:,j+1,i].mean()/d[:,0,i].mean()) for j in k),'\n  theory',' '.join('%6.3f'%(tab[8,i,j+1]/tab[8,i,0]) for j in k),'\n  f     ',' '.join('%6.3f'%a[j] for j in k),'\n  se    ',' '.join('%6.3f'%se[j] for j in k))
