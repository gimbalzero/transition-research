# Diagnostic: structure parameter -uv/k and the TKE-based length nu_t/sqrt(k) across all flow families.
import os; os.chdir(os.path.join(os.path.dirname(__file__), '..'))
import sys,glob; sys.path.insert(0,'src'); import numpy as np
from turbmom.data import _numeric_rows
from scipy.ndimage import gaussian_filter1d
k=0.41
def rows(f): return _numeric_rows(f)
C=[]
# channel: y/h y+ U+ u' v' w' ... uv col10
for f,n in [("data/channel_dns/hoyas_jimenez_Re2000.prof","channel2000"),("data/channel_dns/lozano_jimenez_Re4200.prof","channel4179")]:
    a=rows(f); C.append((n,a[:,0],a[:,1],a[:,2],a[:,10],0.5*(a[:,3]**2+a[:,4]**2+a[:,5]**2),"ch"))
for r in ("2000","6000"):
    a=rows(f"data/pipe_dns/Pipe_profiles_Retau{r}.dat"); yp=a[:,0]; C.append(("pipe"+r,yp/yp[-1],yp,a[:,1],-np.abs(a[:,6]),0.5*(a[:,3]+a[:,4]+a[:,5]),"pi"))
a=rows("data/couette_dns/coue986.dat"); C.append(("couette986",a[:,0],a[:,1],a[:,2],a[:,6],0.5*(a[:,3]**2+a[:,4]**2+a[:,5]**2),"co"))
for r in ("2000","6000"):
    a=rows(f"data/open_channel_dns/oc_Retau{r}_profiles.dat"); yp=a[:,0]; C.append(("open"+r,yp/yp[-1],yp,a[:,1],-np.abs(a[:,5]),0.5*(a[:,2]+a[:,3]+a[:,4]),"oc"))
for f in ("data/bl_dns/vel_2000_dns.prof","data/bl_dns/vel_4060_dns.prof"):
    a=rows(f); C.append(("bl"+f[16:20],a[:,0],a[:,1],a[:,2],a[:,6],0.5*(a[:,3]**2+a[:,4]**2+a[:,5]**2),"bl"))
E=np.array([0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9])
print("structure parameter -uv/k and l_k = nu_t/sqrt(k) / (kappa y c), c=0.3^(1/2)... columns eta")
print("eta            "+" ".join(f"{e:5.2f}" for e in E))
for n,eta,yp,U,uv,K,_ in C:
    S=np.gradient(U,yp); nut=-uv/S; lk=nut/np.sqrt(K)
    a1=-uv/K
    print(f"{n:12s} a1  "+" ".join(f"{x:5.2f}" for x in np.interp(E,eta,a1)))
    print(f"{n:12s} lk  "+" ".join(f"{x:5.2f}" for x in np.interp(E,eta,lk/(k*yp)/0.55)))
