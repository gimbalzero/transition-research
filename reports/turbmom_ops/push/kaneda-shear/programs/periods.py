import numpy as np,sys,glob
per={'S0':1.,'S033':3.,'weak':1.,'S1':1.,'S2':.5}
for f in sorted(glob.glob('F_*.log')):
    a=np.array([[float(x) for x in l.split()[:4]] for l in open(f) if l[0].isdigit()])
    p=per[f[2:-4].split('_')[0]]; T=a[-1,0]
    if T<9: continue   # unfinished or short check
    def av(t1,j):
        m=(a[:,0]>=t1-p-1e-6)&(a[:,0]<=t1+1e-6); x=a[m]; return np.trapezoid(x[:,j],x[:,0])/(x[-1,0]-x[0,0])
    s=f"{f[2:-4]:12s} T {T:5.1f}"
    for t1 in ([T] if T<=9 else [T,9.]):
        e,e0,u,u0=av(t1,1),av(t1-p,1),av(t1,2),av(t1-p,2)
        lo=a[(a[:,0]>t1-2*p-1e-6)&(a[:,0]<=t1+1e-6),3].min()
        s+=f" | t{t1:4.0f}: E {e:.4f} ({100*(e/e0-1):+.2f}%) uv {u:.4f} ({100*(u/u0-1) if abs(u0)>1e-6 else 0:+.2f}%) lowest, last two {lo:.1e}"
    print(s)
