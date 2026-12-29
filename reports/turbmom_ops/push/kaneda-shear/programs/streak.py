"""What the exchange does to waves with n1 = 0, read from settled averages alone (k is constant there, so 0 = L R + R L^T + f P + X exactly).
python streak.py read.py T0 S f nu form.bin draws.bin ...   Also: total ratios with and without the longest streak."""
import numpy as np,sys
exec(open(sys.argv[1]).read().replace("\nmain()\n","\n")); T0=float(sys.argv[2]); a=sys.argv[3:]
while a:
    S,f,nu=map(float,a[:3]); F,Dn=a[3:5]; a=a[5:]; o=form(F,T0); fo={}
    for t,b in o:
        for x in b: fo[key(x[:3])]=fo.get(key(x[:3]),0)+x[3:].reshape(3,3)/len(o)
    D=np.fromfile(Dn)[2:].reshape(-1,21); dr={key(x[:3]):x[3:12].reshape(3,3) for x in D}; er={key(x[:3]):x[12:].reshape(3,3) for x in D}
    print(f"\n{F}  S {S:.3f}")
    tot=lambda R,sk:(sum(np.trace(v) for k,v in R.items() if k not in sk),2*sum(v[0,1] for k,v in R.items() if k not in sk))
    for nm,sk in (("all waves",[]),("without (0,0,1)",[(0,0,1)]),("without n1=0",[k for k in dr if k[0]==0])):
        x,y=tot(fo,sk),tot(dr,sk); print(f"  {nm:16s} energy {x[0]/y[0]:.3f}  stress {x[1]/y[1]:.3f}")
    for k in ((0,0,1),(0,0,2),(0,1,0),(0,1,1)):
        out=[]
        for R in (fo[k],dr[k]):
            q=np.array(k,float);q2=q@q;A=np.zeros((3,3));A[0,1]=S;L=-A+2*np.outer(q,q@A)/q2-nu*q2*np.eye(3);on=q2<=3.2
            X=-(L@R+R@L.T)-(f*(np.eye(3)-np.outer(q,q)/q2) if on else 0); out.append((R,X))
        s=f"  wave {k}: "
        for nm,(R,X) in zip(("form ","draws"),out):
            s+=f"\n     {nm} R11 {R[0,0]:.4f} R22 {R[1,1]:.4f} R12 {R[0,1]:+.4f} | exchange X11 {X[0,0]:+.4f} X22 {X[1,1]:+.4f} X12 {X[0,1]:+.4f} | rates -X11/R11 {-X[0,0]/R[0,0]:.3f} -X22/R22 {-X[1,1]/R[1,1] if R[1,1]>1e-6 else 0:.3f} -X12/R12 {-X[0,1]/R[0,1] if abs(R[0,1])>1e-4 else 0:.3f}"
        e=er[k]; print(s+f"\n     draws' error R11 {e[0,0]:.4f} R22 {e[1,1]:.4f} R12 {e[0,1]:.4f}")
