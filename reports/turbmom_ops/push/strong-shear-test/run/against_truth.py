"""Second opinion: Gudrun's truth.py (feasibility/) on the same draws, her setting (S=3, k=(1,1,1), nu .03, partners n^2=2). args: her net, my net, draws. Same waves kept: her 32 (N/3) = my 24 (N/2-2)."""
import sys,shutil,importlib.util; from exact import *
src=HERE+"/../feasibility/truth.py.txt"; sp=importlib.util.spec_from_loader("truth",importlib.machinery.SourceFileLoader("truth",src)); tr=importlib.util.module_from_spec(sp); sp.loader.exec_module(tr)
W=waves(2); W=W[(W**2).sum(1)==2]; k=np.array([1,1,1]); e=strength(k,W); h=[i for i in range(len(W)) if tuple(W[i])>(0,0,0)]; Q=[W[i].astype(float) for i in h]; A=shear(3.); rng=np.random.default_rng(11); a=[amps(W,e,rng) for _ in range(4)][:int(sys.argv[3])]
N,n=int(sys.argv[1]),120; B=tr.Box(N,A,.03,k.astype(float),2./n,n); p,f,tl=B.run(Q,np.array([x[h] for x in a]),n//4,g=np.ones(2*n+1)); p,f=p@B.e,f@B.e
s=Setup(k,W,A,.03,2.,n,4,int(sys.argv[2]),held=False)
for i,x in enumerate(a): G,F,ed,_=s.draw(x); print("draw",i,"paths, by age",["%.1e"%abs(G[j]-p[j,i]).max() for j in range(5)],"fixed",["%.1e"%abs(F[j]-f[j,i]).max() for j in range(5)],"size",np.round(np.linalg.norm(G[1:],2,axis=(1,2)),2))
