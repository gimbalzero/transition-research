"""settle.cpp against cut.py's kernel, which is checked against the cut equations: very weak start R = e P on |k|^2 <= 3.2, no stirring. (G - G_linear)/e must be the sum over partners.
python cut_program.py settle_binary S nu K2 T"""
import numpy as np,subprocess,sys,os
from cut import run
b=sys.argv[1];S,nu,K2,T=map(float,sys.argv[2:6]);e=1e-5
def G(N,net,st):
    subprocess.run([b,str(S),"0",str(nu),str(K2),repr(T/N),str(N),str(T),str(net),"0","1000","/tmp/cp.bin",repr(st),"/tmp/cpg.bin"],check=True,stdout=subprocess.DEVNULL)
    return {tuple(x[:3].astype(int)):x[3:].reshape(3,3) for x in np.fromfile("/tmp/cpg.bin").reshape(-1,12)}
for N in (19,38,76):
    g={net:(G(N,net,e),G(N,net,0.)) for net in (3,2,1,0)}; ks=list(g[2][0]); al=ks_all=[k for k in KS] if N>19 else None
    if al is None:
        r=range(-4,5); KS=[(a,c,d) for a in r for c in r for d in r if (a,c,d)>(0,0,0) and 0<a*a+c*c+d*d<=3.2]
    out={};pat={}
    for k in ks:
        tot=np.zeros((3,3));two=np.zeros((3,3))
        for q in KS:
            for v in np.linalg.svd(np.eye(3)-np.outer(q,q)/np.dot(q,q))[0][:,:2].T: tot+=run(S,nu,K2,k,q,v,T,N,"trio")[1];two+=run(S,nu,K2,k,q,v,T,N,"path")[1]
        out[k]=tot;pat[k]=two
    M=lambda n,ref:max(abs((g[n][0][k]-g[n][1][k])/e-ref[k]).max() for k in ks)/max(abs(x).max() for x in ref.values())
    print(f"N {N}: waves {len(ks)} | against the kernel on true paths: net 3 {M(3,pat):.1e}  (net 1 {M(1,pat):.1e}, 0 {M(0,pat):.1e}) | against the cut transport's: net 2 {M(2,out):.1e}  (net 1 {M(1,out):.1e}, 0 {M(0,out):.1e})",flush=True)
