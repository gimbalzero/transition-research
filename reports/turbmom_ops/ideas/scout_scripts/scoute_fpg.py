# screen-grade: acceleration parameter K over the hump front, and SA vs experiment C_f there
import numpy as np, re
def num(f):
    return np.array([list(map(float,l.split()[:3])) for l in open(f) if re.match(r'\s*-?\d',l)])
D='/home/user/transition-research/data/hump_greenblatt2006/'
cp=num(D+'noflow_cp.exp.dat')[:,:2]; cp=cp[np.argsort(cp[:,0])]
Ue=np.sqrt(np.clip(1-cp[:,1],1e-6,None)); dUe=np.gradient(Ue,cp[:,0]); K=dUe/Ue**2/936000
for x0 in [-0.1,0.0,0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6,0.65]:
    i=np.argmin(abs(cp[:,0]-x0)); print('x/c %.2f Cp %+.3f K %.2e'%(cp[i,0],cp[i,1],K[i]))
print('max K %.2e at x/c %.3f'%(K.max(),cp[np.argmax(K),0]))
cf=num(D+'noflow_cf.exp.dat'); sa=num(D+'sa_cfl3d/nasahump_cfl3d_cf_noplenum_sa.dat')
print(open(D+'noflow_cf.exp.dat').read()[:300])
for x0 in [-0.1,0.05,0.1,0.2,0.3,0.4,0.5,0.6]:
    i=np.argmin(abs(cf[:,0]-x0)); 
    s=np.interp(cf[i,0],sa[:,0],sa[:,1]) if sa[:,0].min()<cf[i,0] else np.nan
    print('x/c %.3f Cf exp %.5f  SA %.5f  ratio %.2f'%(cf[i,0],cf[i,1],s,s/cf[i,1]))
