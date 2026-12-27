"""Known answers of the form program: S t^3 shells, S=0 nu=0, uniform/slow carrying.  python ka_form.py"""
from form import *
from scipy.linalg import expm
def shells(sc,h):
    k0=np.array([0,0,1.]); P=pj(k0); rng=np.random.default_rng(5); A=rng.normal(size=(3,3)); A-=I*np.trace(A)/3; e=(A+A.T)/2; w=(A-A.T)/2; B=np.array([(t@np.eye(3)).ravel() for t in (k0@e@k0*P,P@e@P,P@w@P)]).T; o=[]
    for x in (.5,1.,3.):
        g,wt=np.polynomial.legendre.leggauss(40); v=(g+1)/2; c=-1+2*v**2; wt=wt*2*v; q=[];W=[]
        for ci,wi in zip(c,wt):
            for f in 2*np.pi*(np.arange(8)+.3)/8: s=np.sqrt(1-ci*ci); q.append(x*np.array([s*np.cos(f),s*np.sin(f),ci])); W.append(wi/16)
        q,W=np.array(q),np.array(W); sg=1/strength(k0,q,1.) if 0 else sum(Wi*(k0@pj(a)@k0)*(a@P@a)/((k0+a)@(k0+a)) for a,Wi in zip(q,W)); r=[]
        for J in (16,32):
            y=[]
            for s in (1,-1): f=Loose(k0,q,s*A*.02,0.,1.,J,1e-5*W); y.append((f.run(Gk=0,GmS=0,Gmj=0,sc=sc,h=h)[-1]-f.GL[0,-1,:,0].reshape(3,3))/1e-5)
            r.append((y[0]-y[1])/2/.02)
        G2=P@((4*r[1]-r[0])/3)@P; X=3*(G2/sg-P@A@P/2); cf=np.linalg.lstsq(B,X.ravel(),rcond=None)[0]; o.append(np.round(cf,3))
    return o
if __name__=="__main__":
    print("S t^3, shells p/k=.5, 1, 3 (judge: .418 2.833 1 | 2.0 2.2 1 | 3.088 1.765 1):",shells(1,1)); print("   without the scattered part",shells(0,1),"\n   1c's h, no scattered part",shells(0,2))
    W=waves(6); k=(1,0,1); e=strength(k,W); f=Form(k,W,shear(0.),0.,2.,40,e,W=4,held=False); G=f.run(); k0=np.array(k,float)
    H=sum(2*e*(k0@pj(q)@k0)*np.outer(pj(k0)@q,pj(k0)@q)/((k0+q)@(k0+q)) for q in W if (k0+q)@(k0+q)>0); ex=np.array([pj(k0)@expm(-H*t*t/2) for t in f.t])
    print("strength k=(1,0,1), 40 pairs: e=%.6f, two losses %s"%(e,np.round(np.linalg.eigvalsh(H)[1:],3))); print("S=0, nu=0, partners given: against exp(-h t^2/2): %.1e; scattered part on/off %.1e"%(abs(G-ex).max(),abs(G-f.run(sc=0)).max()))
    f2=Form(k,W,shear(0.),0.,2.,80,e,W=4,held=False); print("   80 ages: %.1e"%abs(f2.run()[::2]-ex).max())
    # own second solution with partners' own answers: dG/dt=-hG, h from C=G R, on the net, independent python
    a=f.run(pS=1,ph=1,full=True)
    # residual of dG/dt = -h G by central differences, h rebuilt from the printed G
    i=20; dG=(a[0,i+1,:,0]-a[0,i-1,:,0]).reshape(3,3)/(2*f.dt); h=0
    for j,q in enumerate(W):
        m=k0+q
        if m@m==0: continue
        C=a[f.sq[j],i,:,:i+1].T.reshape(-1,3,3)@(e*pj(q)); C[i]=e*pj(q); w=np.full(i+1,f.dt); w[[0,-1]]/=2; c=np.einsum('a,rab,b,r',k0,C,k0,w); p=pj(k0)@q; h=h+2*c*np.outer(p,p)/(m@m)
    print("   C=G R: rate against -hG rebuilt: %.1e of %.2f"%(abs(dG+h@a[0,i,:,0].reshape(3,3)).max(),abs(dG).max()))
    # cap: least change against a brute-force check on random 2x2 states
    rng=np.random.default_rng(3); wd=0; bad=0
    for _ in range(300):
        a=rng.normal(size=(2,2));S=a@a.T;a=rng.normal(size=(2,2));R=a@a.T; M=np.zeros(3); F.cap2(dp(np.array([S[0,0],S[0,1],S[1,1]])),dp(np.array([R[0,0],R[0,1],R[1,1]])),dp(M)); M=np.array([[M[0],M[1]],[M[1],M[2]]])
        bad=max(bad,-np.linalg.eigvalsh(R-M@S@M).min()/np.trace(R),np.linalg.eigvalsh(M).max()-1)
        val=lambda M:np.trace(S@M)+np.trace(R@np.linalg.inv(M)); v0=val(M)
        for _ in range(40):
            d=rng.normal(size=(2,2))*rng.choice([.1,.01,.001]); T=M+(d+d.T)/2; w,v=np.linalg.eigh(T); T=v@np.diag(np.clip(w,1e-6,1))@v.T; wd=max(wd,(v0-val(T))/v0)
    print("cap: bound broken by at most %.1e; a random allowed neighbour is better by at most %.1e"%(bad,wd))
