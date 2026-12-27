"""Many draws of the exact answer, v and -v, saved every 20 pairs; a finished block is never run again (resume = same numbers, each pair has its own seed).
python run_exact.py NAME kx ky kz n2max S T N steps pairs seed [held=1 fixed=0 procs=4]   -> $OUT/NAME/bNNN.npz : path, fixed (pairs, sign, ages, 3, 3)"""
import sys,os,time; from exact import *; from multiprocessing import Pool
OUT=os.environ.get("OUT",HERE+"/runs"); NREC=20
def init(k,n2,S,T,N,nst,held,e_,fx,seed): global Z; W=waves(n2); Z=(Setup(k,W,shear(S),.02,T,nst,NREC,N,held),W,e_,fx,seed)
def pair(i):
    s,W,e,fx,seed=Z; a=amps(W,e,np.random.default_rng([seed,i]),fx); r=[s.draw(x*a) for x in (1,-1)]
    return np.array([x[0] for x in r]),np.array([x[1] for x in r]),np.array([x[2] for x in r]),np.einsum('qtij,qj->tqi',s.Y[:,::2*s.ev],a)
if __name__=="__main__":
    nm=sys.argv[1]; k=tuple(int(x) for x in sys.argv[2:5]); n2=int(sys.argv[5]); S,T=map(float,sys.argv[6:8]); N,nst,np_,seed=map(int,sys.argv[8:12]); o=dict(x.split('=') for x in sys.argv[12:]); held=int(o.get('held',1)); fx=int(o.get('fixed',0)); pr=int(o.get('procs',4))
    W=waves(n2); e=strength(k,W); d=f"{OUT}/{nm}"; os.makedirs(d,exist_ok=True); print("#",nm,"k",k,"pairs of waves",len(W)//2,"e %.6f"%e,"S",S,"T",T,"net",N,"steps",nst,"pairs",np_,"seed",seed,"held",held,"fixed size",fx,flush=True)
    with Pool(pr,init,(k,n2,S,T,N,nst,held,e,fx,seed)) as p:
        for b in range(0,np_,20):
            f=f"{d}/b{b//20:03d}.npz"
            if os.path.exists(f): continue
            t=time.time(); r=p.map(pair,range(b,min(b+20,np_)),chunksize=1); np.savez(f+".tmp.npz",path=np.array([x[0] for x in r]),fixed=np.array([x[1] for x in r]),edge=np.array([x[2] for x in r]),v2=np.array([(abs(x[3])**2).sum(1) for x in r]),t=np.linspace(0,T,NREC+1)); os.replace(f+".tmp.npz",f)
            print("block",b//20,"done, %.0f s, largest share at the net's edge %.1e"%(time.time()-t,max(x[2].max() for x in r)),flush=True)
