"""Many draws of the exact answer, v and -v, saved every 20 pairs; a finished block is never run again (resume = same numbers, each pair has its own seed).
python run_exact.py NAME kx ky kz n2max S T N steps pairs seed [held=1 fixed=0 procs=4 M=16 full=0 e=(own strength of the wave)]   -> $OUT/NAME/bNNN.npz : path, fixed (pairs, sign, ages, 3, 3)"""
import sys,os,time; from exact import *; from multiprocessing import Pool
OUT=os.environ.get("OUT",HERE+"/draws"); NREC=int(os.environ.get('NREC',16))                                                    # 'a finished block' keeps numbers in single precision
FINER={}; HELD=[True]; FULL=[0]; LIM=[5.]   # full=1 (C2): v by its own full equations, every draw held at its own start energy; the force doesn't feel the nudge
def init(k,n2,S,T,N,nst,held,e_,fx,seed,M): global Z; W=waves(n2); HELD[0]=held; LIM[0]=np.maximum(5.,5*np.linalg.norm(Y([k],shear(S),.02,np.linspace(0,T,NREC+1))[0]@pj(k),2,axis=(1,2))) if os.environ.get('LIN') else 5.; Z=(Setup(k,W,shear(S),.02,T,nst,NREC,N,held,M=M),W,e_,fx,seed)
def pair(i):
    s,W,e,fx,seed=Z; rng=np.random.default_rng([seed,i]); a=amps(W,e,rng,fx); sh=rng.random((2,3))*2*np.pi; r=[]; again=0
    for j,x in enumerate((1,-1)):
        kw=lambda z: dict(mode=1,evw=np.full(z.nst+1,(abs(a)**2).sum()),K=(s.N-1)//3) if FULL[0] else {}
        o=s.draw(x*a,a0=sh[j],**kw(s)); f=1; bad=lambda y: not np.isfinite(y[0]).all() or (np.linalg.norm(y[0].real,2,axis=(1,2))>LIM[0]).any()     # rerun at half the step until two agree. Limit by age: 5 (first setting); LIN=1: the larger of 5 and 5 times linear motion's stretch (second setting, F)
        while f<16 and (bad(o) if f==1 else True):
            f*=2; again+=1
            if f not in FINER: FINER[f]=Setup(s.n0,W,s.A,s.nu,s.T,s.nst*f,NREC,s.N,HELD[0],M=s.M)
            n=FINER[f].draw(x*a,a0=sh[j],**kw(FINER[f])); ok=np.isfinite(n[0]).all() and np.isfinite(o[0]).all() and abs(n[0]-o[0]).max()<.01; o=n
            if ok: break
        else: again+=100*(f>1)          # never two steps that agree within .01: counted by verdict2.py as a missed check
        r.append(o)
    return np.array([x[0] for x in r]),np.array([x[1] for x in r]),np.array([x[2] for x in r]),np.einsum('qtij,qj->tqi',s.Y[:,::2*s.ev],a),again
if __name__=="__main__":
    nm=sys.argv[1]; k=tuple(int(x) for x in sys.argv[2:5]); n2=int(sys.argv[5]); S,T=map(float,sys.argv[6:8]); N,nst,np_,seed=map(int,sys.argv[8:12]); o=dict(x.split('=') for x in sys.argv[12:]); held=int(o.get('held',1)); fx=int(o.get('fixed',0)); pr=int(o.get('procs',4)); M=int(o.get('M',16)); FULL[0]=int(o.get('full',0))
    W=waves(n2); e=float(o['e']) if 'e' in o else strength(k,W); d=f"{OUT}/{nm}"; os.makedirs(d,exist_ok=True); META=np.array([*k,S,e,T,N,nst,seed,n2,held,fx,M,FULL[0],NREC,1 if os.environ.get('LIN') else 0],float); print("#",nm,"k",k,"pairs of waves",len(W)//2,"e %.6f"%e,"S",S,"T",T,"net",N,"steps",nst,"pairs",np_,"seed",seed,"held",held,"fixed size",fx,"labels",M,"full equations for v",FULL[0],flush=True)
    with Pool(pr,init,(k,n2,S,T,N,nst,held,e,fx,seed,M)) as p:
        for b in range(0,np_,20):
            f=f"{d}/b{b//20:03d}.npz"
            if os.path.exists(f):
                old=np.load(f)
                if 'meta' in old and not np.allclose(old['meta'],META,rtol=1e-12): sys.exit("STOP: %s holds other settings"%f)
                continue
            t=time.time(); r=p.map(pair,range(b,min(b+20,np_)),chunksize=1); np.savez(f+".tmp.npz",path=np.array([x[0] for x in r]).astype(np.complex64),fixed=np.array([x[1] for x in r]).astype(np.complex64),edge=np.array([x[2] for x in r]).astype(np.float32),v2=np.array([(abs(x[3])**2).sum(1) for x in r]),again=np.array([x[4] for x in r]),meta=META,t=np.linspace(0,T,NREC+1)); os.replace(f+".tmp.npz",f)
            print("block",b//20,"done, %.0f s, largest share at the net's edge %.1e; reruns at finer steps %d"%(time.time()-t,max(x[2].max() for x in r),sum(x[4] for x in r)),flush=True)
