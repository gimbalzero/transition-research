exec(open('floor.py').read().split('starts=[')[0])
from scipy.optimize import minimize_scalar
Up=lambda y: 2/np.sqrt(np.pi)*np.exp(-y*y)
def best(N,H,st):
    r=minimize_scalar(lambda b:-solve(1e-4,b,N,Up,0,H,st),bounds=(0.7,1.1),method='bounded',options={'xatol':1e-5})
    return -1/r.fun, r.x
res={}
for N in (200,400,600):
    res[N]=best(N,12,3.0); print(N,res[N],flush=True)
R=res[600][0]+(res[600][0]-res[400][0])/(1.5**2-1)
print("Richardson Re_E",R,"U2T/nu",R*R/4)
for H,st in ((8,2.6),(18,3.4)):
    a,b=best(200,H,st),best(400,H,st); x=b[0]+(b[0]-a[0])/3; print("H",H,x,x*x/4)
