"""How fast does a trio (k,p,q; k+p+q = 0) lose its average on a cut net to carrying by ONE slow large partner pair (Q,-Q), Q -> 0, D = <U U^T>?
Exact, by counting the steps of the cut equations at second order: each leg twice (out by Q and back) if the wave between is kept; two legs at once (a+Q, b-Q) if both are kept. Neighbouring trios have the same average (Q -> 0).
A (true paths): each leg loses a.D.a for every dropped product. B (the cut equations' own carrying): nothing."""
import numpy as np, itertools
g=np.random.default_rng(1); r=[[],[],[]]; ex=[]
for _ in range(2000):
    k,p=g.normal(size=(2,3)); L=[k,p,-k-p]; M=g.normal(size=(3,3)); D=M@M.T
    for nd in (0,1,2):
        spots=[(a,s) for a in range(3) for s in (1,-1)]; dr=[]
        for i in g.permutation(6):
            if len(dr)<nd and all(spots[i][0]!=x[0] for x in dr): dr.append(spots[i])       # at the edge one side of a leg is lost
        kept=lambda a,s:(a,s) not in dr
        ex=sum(L[a]@D@L[a] for a in range(3) for s in (1,-1) if kept(a,s))+sum(2*L[a]@D@L[b] for a,b in itertools.permutations(range(3),2) if kept(a,1) and kept(b,-1))
        A=sum(L[a]@D@L[a] for a,s in dr); same=nd==2 and dr[0][1]==dr[1][1]
        r[nd].append((ex,A,same))
for nd in (0,1,2):
    x=np.array(r[nd],float); 
    for nm,m in ((("all",np.ones(len(x),bool)),) if nd<2 else (("both lost on the same side",x[:,2]==1),("on opposite sides",x[:,2]==0))):
        y=x[m]; print(f"dropped {nd} {nm}: mean exact loss {y[:,0].mean():.3f}, A {y[:,1].mean():.3f}, B 0 | largest |exact - A| {abs(y[:,0]-y[:,1]).max():.1e}, mean |exact - A| {abs(y[:,0]-y[:,1]).mean():.3f}")
