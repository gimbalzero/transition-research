"""Budget by size, theory against exact (question.md). read.py DIR"""
import numpy as np,sys,os
d=sys.argv[1];names="E uu vv ww uv loss streak".split();top=(2,5,10,15,20)
def th(s):
    return np.mean([np.array(l.split()[2:],float).reshape(5,7) for l in open("%s/theory%s.txt"%(d,s)) if l[0]=='B'],0)
def ex(s): return np.fromfile("%s/e%s.budget"%(d,s)).reshape(-1,5,7)
jk=lambda f,X:(f(X.mean(0)),((len(X)-1)/len(X)*sum((f(np.delete(X,i,0).mean(0))-f(X.mean(0)))**2 for i in range(len(X))))**.5)
def aC(q,m): b=q[:m].sum(0);p=-b[4]+b[6]-b[5];return np.array([b[0],p/b[0],p/b[0]**1.5,(-b[4]+b[6])/b[0],b[5]/b[0]])
for s in(".25",".75"):
    if not os.path.exists("%s/e%s.budget"%(d,s)): continue
    T,X=th(s),ex(s);old=np.fromfile("%s/e%s.sealed"%(d,s)).reshape(-1,8,8).mean(1);f=float(s)
    print("== s",s,"batches",len(X));print("new draws: E %.4f +- %.4f  push %.4f +- %.4f"%(old[:,4].mean(),old[:,4].std(ddof=1)/len(old)**.5,2*old[:,2].mean()/f,2/f*old[:,2].std(ddof=1)/len(old)**.5))
    for nm,i in zip(names,range(7)):
        print("  %-6s"%nm," | ".join("<=%d: %.4f / %.4f(%.4f) %.2f"%(top[b],T[b,i],X[:,b,i].mean(),X[:,b,i].std(ddof=1)/len(X)**.5,T[b,i]/X[:,b,i].mean()) for b in range(5)),"| all: %.4f / %.4f(%.4f) %.3f"%(T[:,i].sum(),X[:,:,i].sum(1).mean(),X[:,:,i].sum(1).std(ddof=1)/len(X)**.5,T[:,i].sum()/X[:,:,i].sum(1).mean()))
    for m in(1,2,3):
        t=aC(T,m);g=lambda q:np.append(np.log(t/aC(q,m)),0);v,e=jk(g,X);w=2*v[1];c=-2*v[2];x,_=jk(lambda q:aC(q,m),X)
        print("  border %2d: E_big ratio %.3f +- %.3f | a %.4f/%.4f ratio %.3f +- %.3f | C %.4f/%.4f ratio %.3f +- %.3f | share of the log from C %.2f"%(top[m-1],np.exp(v[0]),e[0],t[1],x[1],np.exp(v[1]),e[1],t[2],x[2],np.exp(v[2]),e[2],c/v[0]))
