import json,re,numpy as np
v=json.load(open("v.json"));rd=lambda f:np.array([[float(x) for x in re.match(r"(\S+) u2 (\S+) band (\S+)",l).groups()] for l in open(f)])*[1,1.5,1.5]
ex=lambda c,V:np.array([[float(x) for x in re.match(r"(\S+) u2 (\S+) band (\S+)",l).groups()] for l in open(f"../exam/R0_{c}_V{V}.log") if l[:6] in("0.0000","0.4000","0.8000","1.2000")])*[1,1.5,1.5]
i=[0,20,40,60]
for V in(1,3):
  print("V",V,"changes since t=0 of (with - without carriers), all three components, per V²; t = .4 .8 1.2")
  d=lambda b:(np.array(v[f"E_{b}_V{V}"])-np.array(v[f"E_{b}_V0"]))[i]
  for b in("0.17_0.33","0.33_1.50","1.50_10.00"): x=d(b);print("  draws",b,((x-x[0])/V**2)[1:].round(5), "start",(x[0]/V**2).round(4))
  for c in("form","pairs"):
    m=(rd(f"B_{c}_a{V}.log")[:,2]+rd(f"B_{c}_b{V}.log")[:,2]-rd(f"B_{c}_a0.log")[:,2]-rd(f"B_{c}_b0.log")[:,2])/2
    h=ex(c,V)[:,2]-ex(c,0)[:,2];tot=ex(c,V)[:,1]-ex(c,0)[:,1];lo=tot-h-m
    for n,x in(("below .33 (all of it)",lo),("0.33_1.50",m),("1.50_10.00",h)): print("  ",c,n,((x-x[0])/V**2)[1:].round(5),"start",(x[0]/V**2).round(4))
