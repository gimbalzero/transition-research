"""Form against draws at whole shear periods. python read.py Tstart form.bin draws.bin [form.bin draws.bin ...]"""
import numpy as np, sys
def form(f,T0):
    a=np.fromfile(f); i=0; o=[]
    while i<len(a):
        t,n=a[i],int(a[i+1]); b=a[i+2:i+2+12*n].reshape(n,12); i+=2+12*n
        if t>=T0-1e-9: o.append((t,b))
    return o
def key(k): return tuple(int(x) for x in np.rint(k))
def low(R,k):
    P=np.eye(3)-np.outer(k,k)/(k@k); w,v=np.linalg.eigh(P); E=v[:,1:]; return np.linalg.eigvalsh(E.T@(R+R.T)/2@E)[0]
def main():
    T0=float(sys.argv[1])
    for f,d in zip(sys.argv[2::2],sys.argv[3::2]):
        S=form(f,T0); a=np.fromfile(d); n=int(a[1]); D=a[2:].reshape(n,21)
        dr={key(x[:3]):x[3:12].reshape(3,3) for x in D}; er={key(x[:3]):x[12:].reshape(3,3) for x in D}
        fo={}
        for t,b in S:
            for x in b: fo[key(x[:3])]=fo.get(key(x[:3]),0)+x[3:].reshape(3,3)/len(S)
        E=sum(np.trace(R) for R in fo.values()); Ed=sum(np.trace(R) for R in dr.values()); u=2*sum(R[0,1] for R in fo.values()); ud=2*sum(R[0,1] for R in dr.values())
        dist=np.sqrt(sum(((fo[k]-dr[k])**2).sum() for k in dr)/sum((dr[k]**2).sum() for k in dr)); noise=np.sqrt(sum((er[k]**2).sum() for k in dr)/sum((dr[k]**2).sum() for k in dr))
        Es=[sum(np.trace(x[3:].reshape(3,3)) for x in b) for _,b in S]
        lo=[min((low(x[3:].reshape(3,3),x[:3])/(2*e),tuple(np.rint(x[:3]))) for x in b) for (_,b),e in zip(S,Es)]
        ld=min((low(dr[k],np.array(k,float))/(2*Ed),k) for k in dr)
        worst=max(dr,key=lambda k:abs(fo[k]-dr[k]).max())
        print(f"{f.split('/')[-1]:16s} t {S[0][0]:.1f}-{S[-1][0]:.1f}: energy {E:.4f} / {Ed:.4f} = {E/Ed:.3f} | u1u2 {u:.4f} / {ud:.4f} = {u/ud if abs(ud)>.01 else float('nan'):.3f} | averages off by {dist:.3f} (noise {noise:.3f}) worst wave {worst} | last/previous energy {Es[-1]/Es[-2]:.4f} | lowest/2E form {min(lo)[0]:.2e} at {min(lo)[1]}, draws {ld[0]:.2e}")
main()
