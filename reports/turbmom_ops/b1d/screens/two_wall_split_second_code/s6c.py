from s4 import *
p,Rg=0.5,900; ri,ro,_=curv('annulus',p,0,-1.0); Cs=ri*ro/2
xs=Cs*np.linspace(0.5,1.5,81); R=[solve('annulus',p,x,-1.0,Rg,'B') for x in xs]
D=np.array([r['val'] for r in R])
for i in range(0,81,4): print(f"C/C* {xs[i]/Cs:.3f} t_i {R[i]['t1']:.3f} t_o {R[i]['t2']:.3f} DU {D[i]:.3f} splits {[round(v,3) for v in R[i]['split']]}")
for lv in (20,25,27.5,30,35,40):
    print("DU",lv,"crossings",int((np.diff(np.sign(D-lv))!=0).sum()))
print("downward at C/C*:",[round(float(xs[i]/Cs),3) for i in np.where(np.diff(D)<0)[0]])
G_.close()
