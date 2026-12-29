"""How much of the carrying that a wave feels comes from partners whose product is dropped by the net? From settled draws alone (averages at whole shear periods).
For wave k: c_all = sum_q k.R_q.k over all partners in the net, c_out = the same for k + q outside. A costs c_out as forgetting, B doesn't.
Printed: c_out/c_all weighted by energy; sqrt(c_out) weighted by energy (a rate: how fast the dropped part alone would make a wave forget), beside sqrt of the pressure rate h's strength from kept partners.
python dropped.py K2:draws.bin ..."""
import numpy as np,sys
for a in sys.argv[1:]:
    K2,f=a.split(':');K2=float(K2);D=np.fromfile(f)[2:].reshape(-1,21);k=np.vstack([D[:,:3],-D[:,:3]]);R=np.vstack([D[:,3:12]]*2).reshape(-1,3,3);E=np.trace(R,axis1=1,axis2=2);n=len(D)
    fr=[];ro=[];rh=[];st=[]
    for i in range(n):
        x=k[i];s=np.einsum('a,qab,b->q',x,R,x);m=((k+x)**2).sum(1);out=m>K2+1e-6;z=m<1e-9;s=np.where(z,0,s)
        P=np.eye(3)-np.outer(x,x)/(x@x);pq=((k@P)**2).sum(1);h=np.where(out|z,0,2*s*pq/np.maximum(m,1e-9))
        fr.append(s[out].sum()/s.sum());ro.append(np.sqrt(s[out].sum()));rh.append(np.sqrt(h.sum()))
    w=E[:n]/E[:n].sum();w12=np.abs(R[:n,0,1]);w12=w12/w12.sum()
    print(f"{f:44s} K2 {K2:5.1f} dropped share of carrying: by energy {w@fr:.3f}, by stress {w12@fr:.3f} | rates: dropped carrying {w@ro:.3f}, pressure {w@rh:.3f}, ratio {(w@ro)/(w@rh):.2f}")
