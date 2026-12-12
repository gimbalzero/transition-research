import runpy, io, contextlib, sys, numpy as np, csv
from scipy.interpolate import LinearNDInterpolator
W="/tmp/claude-0/s/755704392552/scratchpad/wt_wc/"
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    g=runpy.run_path(W+"validation/turbmom_d53_separated_local.py")
pts=g["pts"]; H=g["H"]; Sx=g["Sx"]; grp=g["grp"]; meas=g["meas"]
# reset hump age changed in part 5
for p in H: p["age"]=(p["x"]-0.665)/0.003
# (a) bias tolerance per reading (hump uv overestimate factor that voids, step at /0.9)
print("(a) tolerance")
def match(gs_, w, which, P=Sx, Hs=H):
    G=np.array([[grp(p,w,q) for q in gs_] for p in P]); sc=G.std(0); sc[sc==0]=1
    f=LinearNDInterpolator(G/sc, np.array([meas(p,w,which) for p in P]))
    r=[meas(h,w,which)/float(f(*(np.array([grp(h,w,q) for q in gs_])/sc))) for h in Hs]
    return np.array([x for x in r if np.isfinite(x)])
for gs_ in (("g1","g2"),("g1","g2","g4")):
  for w in ("dw","buv","th"):
    for which in ("s1","s2","m"):
        r=match(gs_,w,which); med=np.median(r)
        if which=="m": tol=(med/(1.44/np.sqrt(0.9)))**2-1
        else: tol=med/(1.44/0.9)-1
        print(gs_,w,which,"n",len(r),"med %.3f"%med,"min-side 1/THR check",med< (1/1.92 if which!="m" else 1/1.66),"uv-bias tol %.0f%%"%(100*tol))
# (c) LOO for s2 and m in (g1,g2)
print("(c) LOO all measures")
for gs_ in (("g1","g2"),("g1","g2","g4")):
  for w in ("dw","buv","th"):
    for which in ("s1","s2","m"):
        G=np.array([[grp(p,w,q) for q in gs_] for p in Sx]); sc=G.std(0); sc[sc==0]=1; v=np.array([meas(p,w,which) for p in Sx]); e=[]
        for j in range(len(Sx)):
            mm=np.arange(len(Sx))!=j
            try: q=float(LinearNDInterpolator(G[mm]/sc,v[mm])(*(G[j]/sc)))
            except Exception: continue
            if np.isfinite(q): e.append(abs(q/v[j]-1))
        print(gs_,w,which,"n",len(e),"med %.2f max %.2f"%(np.median(e),np.max(e)) if e else "none")
# (d) step y spacing near stress peak
print("(d) step dy at peak")
R=W+"data/"
for ang in (0,6):
    rows=[r for r in csv.DictReader(l for l in open(R+f"backstep_driver1985_profiles/profiles_alpha{ang}.csv") if not l.startswith("#"))]
    for s in sorted(set(float(r["x_H"]) for r in rows)):
        if not (1<=s<=6): continue
        a=np.array([[float(r[q]) for q in ("y_H","uv")] for r in rows if float(r["x_H"])==s]); a=a[np.argsort(a[:,0])]; a=a[a[:,0]<3]
        k=np.argmax(-a[:,1]); dy=np.diff(a[:,0])
        print(ang,s,"npts",len(a),"dy near pk %.3f"%dy[max(k-1,0)], "%.3f"%dy[min(k,len(dy)-1)])
