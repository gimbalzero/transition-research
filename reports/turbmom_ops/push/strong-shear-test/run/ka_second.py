"""Known answer 1. Second-order part of the exact answer (one draw, amplitude eps, Richardson) summed over pairs, against each choice of the form at small strength."""
import sys,time; from exact import *; from form import *
EPS=(.3,.2,.1); CO=np.linalg.solve(np.array([[x**(2*p) for x in EPS] for p in range(3)]),[1,0,0])   # towards amplitude zero, fourth and sixth order removed
S=lambda x: np.linalg.norm(x,2,axis=(-2,-1))
def exact2(k,qn,A,nu,T,nrec,nst,N,held,e):
    """sum over pairs and two polarisations: G2 with R_q = e P_q"""
    s=Setup(k,qn,A,nu,T,nst,nrec,N,held,M=16); L,Lf,_,_=s.draw(np.zeros((len(qn),3),complex)); o=0*L; of=0*L; ix={tuple(q):i for i,q in enumerate(qn)}
    for i,q in enumerate(qn):
        j=ix[tuple(-q)]
        if j<i: continue
        for E in cross2(q):
            r=[]
            for eps in EPS: a=np.zeros((len(qn),3),complex); a[i]=a[j]=eps*E; G,Fx,_,_=s.draw(a); r.append(((G-L)/eps**2,(Fx-Lf)/eps**2))
            o=o+e*sum(c*x[0] for c,x in zip(CO,r)); of=of+e*sum(c*x[1] for c,x in zip(CO,r))
    return L.real,o,of
A3=np.array([[.5,2,-.3],[.7,-.9,.4],[.1,.6,.4]])
if __name__=="__main__":
    todo=(("one pair, S=3",(1,1,1),(0,1,-1),shear(3.),.03,1.5),("one pair, S=6",(1,0,2),(1,-1,1),shear(6.),.05,1.),("one pair, any gradient",(1,1,0),(0,1,2),A3,.05,1.),("one pair, no flow, viscous",(1,1,1),(1,0,1),shear(0.),.1,1.5))
    for nm,k,q,A,nu,T in todo[int(sys.argv[1])::4] if len(sys.argv)>1 else todo:
        qn=np.array([q,-np.array(q)])
        for held in ((True,False) if A.any() else (False,)):
            L,o,of=exact2(k,qn,A,nu,T,4,96,12,held,1.); d=1e-5; res=[]
            for J in (48,96):
                f=Form(k,qn,A,nu,T,J,d,W=2,held=held); res.append([(f.run(**c)[::J//4]-f.GL[0,::J//4,:,0].reshape(-1,3,3))/d for c in (dict(Gk=0,GmS=0,Gmj=0),dict(),dict(Gk=0,GmS=0,Gmj=0,pS=1,ph=1),dict(sc=3))])
            r=[(4*b-a)/3 for a,b in zip(*res)]; n=abs(o).max()
            print("%-28s held %d  imag %.0e | linear inside %.1e  printed %.1e  GR %.1e | fixed places %.1e | no extrapolation %.1e"%(nm,held,abs(o.imag).max(),*(abs(x-(of if i==3 else o)).max()/n for i,x in enumerate(r)),abs(res[1][0]-o).max()/n),flush=True)
