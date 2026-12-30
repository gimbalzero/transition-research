import numpy as np,re
rd=lambda f:np.array([[float(x) for x in re.match(r"(\S+) u2 (\S+) band (\S+)",l).groups()] for l in open(f)])
sig={"form":[0,.1234,.17643,.1816],"pairs":[0,.1230,.17516,.1850]};V2=.04
for f,z,c,k2 in (("w_form_1","form_s0","form",.0677),("w_form_2","form_l0","form",.0169),("w_pairs_1","pairs_s0","pairs",.0677)):
    a,b=rd(z+".log"),rd(f+".log");t=b[:,0];E=1.5*((b[:,1]-b[:,2])-(a[:,1]-a[:,2]))/V2;G=1.5*(b[:,2]-a[:,2])/V2;I=lambda y:np.r_[0,np.cumsum(np.diff(t)*(y[1:]+y[:-1])/2)]
    D=1.5-E-.06*k2*I(E);w=2*k2*I(np.array(sig[c])*E);print(f,"V = .2, over V²: taken",D.round(5),"| own shear answer",w.round(5),"| ratio",(D[1:]/w[1:]).round(3),"| surplus above .5",G.round(5))
for c in("form","pairs"): a,b=rd(f"w_{c}_0b.log"),rd(f"w_{c}_1b.log");print(c,"V = .2: surplus 1.5 to 7 over V²",(1.5*(b[:,2]-a[:,2])/V2).round(5))
