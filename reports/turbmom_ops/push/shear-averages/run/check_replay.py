# joined.py/joined.c of this folder with the design's own settings (dead = 1) against design/seen.log.txt: shear 3 and 1.5, W 4 and 3, 48 ages, to t = 2, nu .1 (made-up case)
import numpy as np; from joined import *
def case(a,W):
    b=Box(W); R0=np.array([(np.eye(3)-np.outer(k,k)/(k@k))*(k@k<=3.01) for k in b.kn])*3/52; O={}
    for n,o in dict(lin=dict(f=1e-12,sc=0),c=dict(cap=1),nocap=dict(),onec=dict(cap=1,sc=0,fade=2),h=dict(cap=1,sc=0),kan=dict(cap=1,sc=0,round_=1)).items():
        f=o.pop('f',1.); b.run(R0*f,shear(a),.1,2.,48,**o); O[n]=(b.R3()/f,b.G0.copy(),b.low.min())
    mu=b.mult[:,None,None]; nz=lambda x:np.sqrt((mu*x*x).sum()); c,l=O['c'][0],O['lin'][0]
    print('shear',a,'W',W,*('| %s t1 %.3f t2 %.3f low %.4f'%(n,nz((O[n][0]-c)[:,24])/nz((c-l)[:,24]),nz((O[n][0]-c)[:,48])/nz((c-l)[:,48]),O[n][2]) for n in ('nocap','onec','h','kan')))
    j=[i for i,k in enumerate(b.kn) if tuple(k)==(1.,1.,1.)][0]; s=lambda x:np.linalg.svd(x,compute_uv=False)[0]
    print('   answer at (1,1,1), t .5 1 1.5 2: size',*('%.2f'%s(O['c'][1][j,i]) for i in (12,24,36,48)),'| 1c off by',*('%.2f'%s(O['onec'][1][j,i]-O['c'][1][j,i]) for i in (12,24,36,48)))
case(3.,4); case(1.5,4); case(3.,3)
