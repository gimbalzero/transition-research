import sys, time, numpy as np
from sheory import Sheory
N, nu, nt, T = 48, 0.0169*2.5, 7, 0.36
th = Sheory(N, nu); k = np.maximum(np.sqrt(np.arange(th.K2+1)), 1); U = 0.13*np.maximum(k,1.5)**(-11/3)*np.exp(-5.2*k*nu**.75); U[0]=0
t = np.linspace(0,T,nt); a=time.time(); H = th.rates0(U,t); print("rates", time.time()-a, H[-1][[1,25,100,200]])
for S in (.25,):
  for way in ("label","size","1cR0","1c"):
    a=time.time(); Gp, Gm = (th.answers(U,s,t,way,H) for s in (S,-S)); 
    x = (th.singles(Gp,U,5,8)-th.singles(Gm,U,5,8))/(2*S); z=th.singles(Gp,U,5,8)
    e = (th.trio("E",Gp,S,t,U)-th.trio("E",Gm,-S,t,U))/(2*S)
    print(way, "%.1fs"%(time.time()-a)); print((x[:,1:]/z[0,0]).round(5).T); print((e/th.trio("E",Gp,S,t,U)[0,0]).round(5).T)
