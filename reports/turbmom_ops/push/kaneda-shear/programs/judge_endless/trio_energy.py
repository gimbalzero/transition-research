# energy sum over the three legs of one trio, moving waves, finite S (uses the functions of mine.py)
import numpy as np,sys
src=open('full_tensors.py').read(); src=src.split("o=subprocess")[0]+"def fU"+src.split("def fU")[1].split("def proj")[0]
sys.argv=['x','0.07','x','3']; exec(src)
rng=np.random.default_rng(2)
a,b=rng.normal(size=3)*2,rng.normal(size=3)*2
def leg(X,Y,Z,S):   # leg X with partners Y,Z (k_X + k_Y + k_Z = 0): p=-Y, q=-Z
    H=0
    for r in range(nt+1):
        wr=trap(0,nt)[r]
        Pk=Pv(X.P[nt],X.k[nt])
        t1=-np.einsum('iab,cde,ac,bd,je->ij',Pk,Pv(Y.P[r],-Y.k[r]),Y.G[nt,r],Z.C[nt,r],X.C[nt,r],optimize=True)
        t2=-np.einsum('iab,cde,ac,bd,je->ij',Pk,Pv(Z.P[r],-Z.k[r]),Z.G[nt,r],Y.C[nt,r],X.C[nt,r],optimize=True)
        t3=np.einsum('iab,ecd,je,ac,bd->ij',Pk,Pv(X.P[r],X.k[r]),X.G[nt,r],Y.C[nt,r],Z.C[nt,r],optimize=True)
        H=H+wr*(t1+t2+t3)
    return np.trace(H+H.T)
def tot(S):
    K,P_,Q=W(a,S),W(b,S),W(-a-b,S); v=[leg(K,P_,Q,S),leg(P_,K,Q,S),leg(Q,K,P_,S)]; return sum(v),sum(map(abs,v))
for S in (0,.1,1.):
    s,m=tot(S); print("S",S,"sum",s,"turned over",m,"ratio",s/m)
