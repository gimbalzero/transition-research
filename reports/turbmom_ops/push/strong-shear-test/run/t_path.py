"""Path readings compared on one draw: by fields and by labels, nets and label grids, steps. args kx ky kz n2 S T e(0: own) seed"""
import sys,time; from exact import *
k=tuple(map(int,sys.argv[1:4])); n2=int(sys.argv[4]); Sx,T=map(float,sys.argv[5:7]); W=waves(n2); e=strength(k,W); a=amps(W,e,np.random.default_rng(int(sys.argv[7]))); a0=np.array([.1,.2,.3]); ref=None
import ast
for N,M,nst in ast.literal_eval(sys.argv[8]):
    s=Setup(k,W,shear(Sx),.02,T,nst,4,N,True,M=M,fld=False); t=time.time(); G,F_,ed,_=s.draw(a,a0=a0); t=time.time()-t
    if ref is None: ref=G
    print("net %d labels %d steps %d: %.1f s, labels off by"%(N,M,nst,t),["%.1e"%x for x in abs(G-ref).max((1,2))]," fields off by" if s.fld else "",["%.1e"%x for x in abs(s.byfield-ref).max((1,2))] if s.fld else "",flush=True)
print("size",np.round(np.linalg.norm(ref,2,axis=(1,2)),2))
