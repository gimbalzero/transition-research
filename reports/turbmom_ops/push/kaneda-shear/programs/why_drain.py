import numpy as np,re
rd=lambda f:np.array([[float(x) for x in re.match(r"(\S+) u2 (\S+) band (\S+)",l).groups()] for l in open(f)])
sig={"form":[0,.1234,.17643,.1816],"pairs":[0,.1230,.17516,.1850],"bare":[0,.1234,.17643,.1816]}
for n,k2 in (("u",None),("s",.0677),("l",.0169)):
  for c in ("form","pairs","bare"):
    try:a,b=rd(f"{c}_{n}0.log"),rd(f"{c}_{n}1.log")
    except FileNotFoundError: continue
    if n=="u":
        d=np.loadtxt("../exam/start_.05_280_1_broad.txt")-np.loadtxt("../exam/start_.05_280_0.txt");k=np.loadtxt("../exam/start_.05_280_0.txt")[:,0];k2=(d[:,1]*k*k).sum()/d[:,1].sum()
    E=1.5*((b[:,1]-b[:,2])-(a[:,1]-a[:,2]));G=1.5*(b[:,2]-a[:,2]);t=b[:,0]
    vis=np.r_[0,np.cumsum(np.diff(t)*(E[1:]+E[:-1])/2)]*2*.03*k2;D=1.5-E-vis
    s=np.array(sig[c]);want=np.r_[0,np.cumsum(np.diff(t)*(s[1:]*E[1:]+s[:-1]*E[:-1])/2)]*2*k2
    print(n,c,f"k2 {k2:.4f} | t",t,"| taken from carriers",D.round(5),"| own uniform-shear answer",want.round(5),"| ratio",(D[1:]/want[1:]).round(3),"| surplus above .5",G.round(5))
