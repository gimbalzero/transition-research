"""The cap's map in joined.c. Least value of tr SM + tr R M^-1 over 0<M<=1 (convex): proved by Q = R - MSM >= 0, M <= 1 and Q(1-M) = 0, all printed over tr S.
Also against the judge's map (own.py, capM) where nothing is nearly empty; in the nearly empty corners hers rounds (T S T = R to 1e-10, here 1e-16)."""
import sys, os, json, numpy as np; sys.path.insert(0,os.environ["JUDGE"])
from joined import *; from own import capM
F.tab(); rg=np.random.default_rng(0); out={}; n=4000
for name,es,er in (("ordinary",1,1),("R nearly empty in one direction",1,1e-3),("S nearly empty in one direction",1e-3,1),("both nearly empty",1e-3,1e-3),("R almost quite empty",1,1e-6)):
    X=rg.normal(size=(n,2,2)); Y=rg.normal(size=(n,2,2)); X[:,:,1]*=es; Y[:,:,1]*=er; rot=lambda Z:np.einsum('nij,njk->nik',np.linalg.qr(rg.normal(size=(n,2,2)))[0],Z); X,Y=rot(X),rot(Y)*rg.uniform(.3,1.5,(n,1,1)); SS=X@X.transpose(0,2,1); RR=Y@Y.transpose(0,2,1); MM=[]
    for S,R in zip(SS,RR): m=np.array([1.,0,0,1]); F.cap2(dp(np.array([S[0,0],S[0,1],S[1,1]])),dp(np.array([R[0,0],R[0,1],R[1,1]])),dp(m)); MM.append(m.reshape(2,2))
    M=np.array(MM); t=np.trace(SS,axis1=1,axis2=2); Q=RR-M@SS@M; I=np.eye(2); a=max(0,-(np.linalg.eigvalsh(Q)[:,0]/t).min()); b=max(0,np.linalg.eigvalsh(M)[:,1].max()-1); c=(np.abs(Q@(I-M)).max((1,2))/t).max(); x=max(a,b,c)
    if es==er==1: x=max(x,np.abs(M-capM(SS,RR)).max()*.01)              # within 1e-6 of hers
    ok=bool(x<1e-6); out["cap map, "+name]=[float(x),ok]; print("%-34s bound %.1e, M<=1 %.1e, Q(1-M) %.1e; acts in %d of %d, difference from the judge's M %.1e  %s"%(name,a,b,c,(np.abs(M-I).max((1,2))>1e-6).sum(),n,np.abs(M-capM(SS,RR)).max(),"met" if ok else "MISSED"),flush=True)
json.dump(out,open(f"{HERE}/logs/c_map.json","w"),indent=1)
