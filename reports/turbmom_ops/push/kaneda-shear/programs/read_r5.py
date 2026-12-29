"""R5: a run (form or pairs) beside the draws, whole shear periods. python read_r5.py t1 t2 K2 run.bin draws.bin [...]
Printed: energy and stress over the draws', change between the two halves of the stretch, wave-by-wave distance and the draws' own noise in it, share of the energy in unstirred waves, longest streak, lowest eigenvalue over E."""
import numpy as np,sys
def frames(f):
    a=np.fromfile(f);i=0;o=[]
    while i<len(a):
        n=int(a[i+1]);b=a[i+2:i+2+12*n].reshape(n,12);o.append((a[i],{tuple(int(z) for z in np.rint(x[:3])):x[3:].reshape(3,3) for x in b}));i+=2+12*n
    return o
def mean(F):
    m={}
    for R in F:
        for k,x in R.items(): m[k]=m.get(k,0)+x/len(F)
    return m
E=lambda R:sum(np.trace(x) for x in R.values());U=lambda R:2*sum(x[0,1] for x in R.values())
def low(R,k):
    k=np.array(k,float);v=np.linalg.eigh(np.eye(3)-np.outer(k,k)/(k@k))[1][:,1:];return np.linalg.eigvalsh(v.T@(R+R.T)/2@v)[0]
if __name__=="__main__":
    t1,t2=map(float,sys.argv[1:3])
    for f,d in zip(sys.argv[4::3],sys.argv[5::3]) if len(sys.argv)>6 else [(sys.argv[4],sys.argv[5])]:
        F=[(t,R) for t,R in frames(f) if t1-1e-6<=t<=t2+1e-6];h=(t1+t2)/2;a=mean([R for t,R in F if t<=h+1e-6]);b=mean([R for t,R in F if t>=h-1e-6]);M=mean([R for _,R in F])
        x=np.fromfile(d)[2:].reshape(-1,21);D={tuple(int(z) for z in np.rint(r[:3])):r[3:12].reshape(3,3) for r in x};N={tuple(int(z) for z in np.rint(r[:3])):r[12:].reshape(3,3) for r in x}
        n=np.sqrt(sum((v**2).sum() for v in D.values()));un=lambda R:sum(np.trace(v) for k,v in R.items() if np.dot(k,k)>3.2)/E(R);lo=min((low(R[k],k)/E(R),k,t) for t,R in F for k in R)
        print(f"{f.split('/')[-1]:22s} energy {E(M):.4f} = {E(M)/E(D):.3f}  stress {U(M):.4f} = {U(M)/U(D):.3f} | halves {E(b)/E(a)-1:+.2%} {U(b)/U(a)-1:+.2%} | waves off {np.sqrt(sum(((M[k]-D[k])**2).sum() for k in D))/n:.3f} (noise {np.sqrt(sum((v**2).sum() for v in N.values()))/n:.3f}) | unstirred {un(M):.3f} (draws {un(D):.3f}) | streak u1² {M[0,0,1][0,0]/D[0,0,1][0,0]:.3f} u2² {M[0,0,1][1,1]/D[0,0,1][1,1]:.3f} | lowest/E {lo[0]:.1e} at {lo[1]}")
