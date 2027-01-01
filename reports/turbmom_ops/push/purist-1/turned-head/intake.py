"""Intake (shear + streak) per energy and per strength of the turned shear: p = (-<u'v'> S + streak work)/(E G).  Uses only what was read before 18:06 UTC."""
import numpy as np
A='../around-a-streak/budget/output/';H='../buckling-sheets/held/sealed/'
jk=lambda f,X:(f(X.mean(0)),((len(X)-1)/len(X)*sum((f(np.delete(X,i,0).mean(0))-f(X.mean(0)))**2 for i in range(len(X))))**.5)
steep=lambda s:np.sqrt(1+s*s); mean=lambda s:np.sqrt(1+s*s/2)
th=lambda s:np.mean([np.array(l.split()[2:],float).reshape(5,7) for l in open(A+"theory%s.txt"%s) if l[0]=='B'],0)
ex=lambda s:np.fromfile(A+"e%s.budget"%s).reshape(-1,5,7)
def p(q): t=q.sum(0);return (-t[4]+t[6])/t[0]
def big(q): t=q[:2].sum(0);return np.array([(-t[4]+t[6])/t[0],t[5]/t[0]])
z=np.fromfile(H+"s0_net20.sealed").reshape(-1,8);v,e=jk(lambda m:-m[5]/m[4],z)
print("exact s 0    all sizes: p = %.4f +- %.4f"%(v,e))
for s in(".25",".75"):
    S=float(s);v,e=jk(p,ex(s));t=p(th(s));b,c=jk(lambda q:big(q)[0],ex(s));l=big(ex(s).mean(0))[1];bt=big(th(s))
    print("s %s  all sizes: exact per E %.4f | p steepest %.4f +- %.4f, mean square %.4f | pairs p steepest %.4f, mean square %.4f"%(s,v,v/steep(S),e/steep(S),v/mean(S),t/steep(S),t/mean(S)))
    print("        k^2<=5: exact p steepest %.4f +- %.4f, loss/E %.4f | pairs %.4f, loss/E %.4f"%(b/steep(S),c/steep(S),l,bt[0]/steep(S),bt[1]))
    q=ex(s).mean(0).sum(0);t=th(s).sum(0);print("        streak's work over shear's, divided by s^2/2 (1 = same viscosity on both): exact %.2f, pairs %.2f"%(q[6]/-q[4]/(S*S/2),t[6]/-t[4]/(S*S/2)))
# what fixed p says for E of pairs at s = 0
T=th(".25");bt=big(T);C=(bt[0]-bt[1])/T[:2,0].sum()**.5
P=bt[0]/steep(.25);print("pairs s=0 from fixed p, loss, C of s=.25: E_big %.3f, E %.3f"%(((P-bt[1])/C)**2,((P-bt[1])/C)**2*T[:,0].sum()/T[:2,0].sum()))
X=ex(".25").mean(0);bt=big(X);C=(bt[0]-bt[1])/X[:2,0].sum()**.5;P=bt[0]/steep(.25);print("exact the same: E %.3f (measured .767 +- .015)"%(((P-bt[1])/C)**2*X[:,0].sum()/X[:2,0].sum()))
