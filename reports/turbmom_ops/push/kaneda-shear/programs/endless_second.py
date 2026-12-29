"""Known answer 4: our own terms. A very weak start with one size of partner; (g,b1,b2,b3)(T,0) less linear motion, over the partners' density, against cut.py's kernel on true paths with every wave kept
(checked by a judge against the bare equations), averaged over directions with the program's own nodes.   python endless_second.py endless_binary"""
import numpy as np,subprocess,sys
from cut import run
b=sys.argv[1];nu,dk,N,T,iq,eps=.1,.5,8,1.2,3,1e-5;A=np.zeros((3,3));A[0,1]=1;e=(A+A.T)/2;w=(A-A.T)/2;I=np.eye(3)
def prog(nt,mode,ik):
    f="/tmp/es.txt";subprocess.run([b,str(nu),str(dk),str(N),repr(T/nt),str(T),f,str(mode),repr(eps),str(iq)],check=True,stdout=subprocess.DEVNULL);d=np.loadtxt(f);r=d[(abs(d[:,0]-T)<1e-6)&(abs(d[:,1]-ik*dk)<1e-6)][0];return r[5:9]
rng=np.random.default_rng(3);u=rng.normal(size=3);u/=np.linalg.norm(u);x=np.cross(u,[1,0,0]);x/=np.linalg.norm(x);y=np.cross(u,x);P=I-np.outer(u,u)
def ref(ik,Nt):
    k=ik*dk*u;q=iq*dk;out={}
    for S in(.02,-.02):
        M=np.zeros((3,3))
        for im in range(abs(ik-iq),min(N,ik+iq)+1):
            if im==0: continue
            m=im*dk;c=(m*m-(ik*dk)**2-q*q)/(2*ik*dk*q);s=np.sqrt(max(0,1-c*c));wt=2*np.pi/(ik*dk)*q*m*dk*dk*(.5 if im in(abs(ik-iq),ik+iq) else 1)
            for f in np.arange(6)*np.pi/3+.1:
                qv=q*(c*u+s*(np.cos(f)*x+np.sin(f)*y));Pq=I-np.outer(qv,qv)/q**2
                for v in np.linalg.svd(Pq)[0][:,:2].T: M+=wt/6*run(S,nu,1e9,k,qv,v,T,Nt,"path",signs=(1,))[1]             # one of q, -q: the mirror image has its own node
        out[S]=M
    F0=(out[.02]+out[-.02])/2;F1=(out[.02]-out[-.02])/.04;Bs=np.array([(P@e@P).ravel(),((u@e@u)*P).ravel(),(P@w@P).ravel()]).T;c,_,_,_=np.linalg.lstsq(Bs,(P@F1@P).ravel(),rcond=None);return np.concatenate([[np.trace(P@F0)/2],c]),abs(Bs@c-(P@F1@P).ravel()).max()
for ik in(2,4):
    for Nt in(12,24):
        r,z=ref(ik,Nt);p=(prog(Nt,0,ik)-prog(Nt,1,ik))/eps;p2=(prog(Nt,2,ik)-prog(Nt,1,ik))/eps
        print(f"wave {ik*dk}, {Nt} steps: kernel {np.round(r,4)} program {np.round(p,4)} miss/size {abs(p-r).max()/abs(r).max():.1e} | without scattered part {abs(p2-r).max()/abs(r).max():.1e}",flush=True)
