"""Known answer 1, second half: all partners, 1/16 strength and less, S tau0 = 8 kind of shear, every choice; second-order part against the exact program. args: kx ky kz S T"""
import sys; from ka_second import *; from multiprocessing import Pool
EPS=(.1,.05,.025)   # .3,.2,.1 left 1.3% at S tau0 = 8, the same for every choice (log known_weak_first.log)
CO=np.linalg.solve(np.array([[x**(2*p) for x in EPS] for p in range(3)]),[1,0,0])
def one(a):
    k,W,Sx,T,js,N,nst=a; s=Setup(k,W,shear(Sx),.02,T,nst,4,N,True,M=10); L,Lf,_,_=s.draw(np.zeros((len(W),3),complex)); o=0*L;of=0*L; ix={tuple(q):i for i,q in enumerate(W)}
    for i in js:
        j=ix[tuple(-W[i])]
        for E in cross2(W[i]):
            r=[]
            for eps in EPS: x=np.zeros((len(W),3),complex); x[i]=x[j]=eps*E; G,Fx,_,_=s.draw(x); r.append(((G-L)/eps**2,(Fx-Lf)/eps**2))
            o=o+sum(c*y[0] for c,y in zip(CO,r)); of=of+sum(c*y[1] for c,y in zip(CO,r))
    return o,of
if __name__=="__main__":
    k=tuple(int(x) for x in sys.argv[1:4]); Sx,T=map(float,sys.argv[4:6]); W=waves(6); e=strength((1,0,1),W); hf=[i for i in range(len(W)) if tuple(W[i])>(0,0,0)]
    nst=int(max(48,8*Sx*T))//4*4
    with Pool(4) as p: r=p.map(one,[(k,W,Sx,T,hf[j::8],12,nst) for j in range(8)])
    o=e*sum(x[0] for x in r); of=e*sum(x[1] for x in r); print("k",k,"S",Sx,"T",T,"steps",nst,"largest second-order part, paths %.2f fixed %.2f"%(abs(o).max(),abs(of).max()),flush=True)
    fs=[Form(k,W,shear(Sx),.02,T,J,e,W=3) for J in (40,80)]; todo={**{"mix "+c:v for c,v in CH.items()},"printed, C=GR all":dict(pS=1,ph=1),"carried back":dict(sc=2),"fixed places":dict(sc=3)}
    if len(sys.argv)>6: todo=dict([list(todo.items())[int(i)] for i in sys.argv[6].split(',')]) if ',' in sys.argv[6] else dict(list(todo.items())[slice(*map(int,sys.argv[6].split(':')))])
    for nm,c in todo.items():
        r=[]
        for f in fs:
            x=1e-5; L=f.GL[0,::f.J//4,:,0].reshape(-1,3,3); f.C0*=x;f.M0*=x;f.Rq*=x; r.append((f.run(ev=1,**c)[::f.J//4]-L)/x); f.C0/=x;f.M0/=x;f.Rq/=x
        t=of if c.get('sc')==3 else o; n=abs(t).max(); print("%-20s miss %.4f   with 80 ages alone %.4f, 40 ages %.4f"%(nm,abs((4*r[1]-r[0])/3-t).max()/n,abs(r[1]-t).max()/n,abs(r[0]-t).max()/n),flush=True)
