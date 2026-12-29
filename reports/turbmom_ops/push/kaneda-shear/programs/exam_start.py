"""Start files for round.cpp in the carrying exam (push/v3-motion/exam_22.md): flow C's small swirls, 1 a component, plus carriers E ~ sin²(pi (k-a)/(b-a)), V a component, both exact on the grid.
python exam_start.py dk N out [V a b]      prints the mean k² of the carriers on the nodes and what the small swirls hold above the largest size"""
import numpy as np,sys
dk,N,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3];k=np.arange(1,N+1)*dk;E=k**4*np.exp(-2*k*k/9);E*=1.5/(E.sum()*dk);msg="no carriers"
if len(sys.argv)>4:
    V,a,b=map(float,sys.argv[4:7]);h=np.where((k>a)&(k<b),np.sin(np.pi*(k-a)/(b-a))**2,0);h*=1.5*V*V/(h.sum()*dk);E=E+h;msg=f"carriers V {V}, {int((h>0).sum())} nodes, mean k² {(h*k*k).sum()/h.sum():.4f}"
np.savetxt(out,np.c_[k,E],fmt="%.17g");print(f"dk {dk}, {N} sizes to {k[-1]:g}: energy a component {E.sum()*dk*2/3:.10f}; {msg}")
