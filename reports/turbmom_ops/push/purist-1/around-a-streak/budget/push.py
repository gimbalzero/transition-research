"""The exact push per slope, by seed.  push.py files s..."""
import numpy as np,sys
def one(f,s): z=np.fromfile(f).reshape(-1,8);return 2*z[:,2]/s,z[:,4]
for s,fs in((.25,("buckling-sheets/held/sealed/s.25_net20.sealed","around-a-streak/budget/output/r.25_71.sealed","around-a-streak/budget/output/e.25.sealed","around-a-streak/budget/output/r.25_73.sealed")),(.5,("buckling-sheets/held/sealed/s.5_net20.sealed","around-a-streak/budget/output/r.5_73.sealed")),(.75,("buckling-sheets/held/sealed/s.75_net20.sealed","around-a-streak/budget/output/e.75.sealed"))):
    P=[];Q=[]
    for f in fs:
        try:x,e=one(f,s)
        except FileNotFoundError:continue
        print("s %.2f %-50s n %4d push %.4f +- %.4f  E %.4f +- %.4f"%(s,f.split('/')[-1],len(x),x.mean(),x.std(ddof=1)/len(x)**.5,e.mean(),e.std(ddof=1)/len(e)**.5))
        if "r.25_71" in f: continue
        P.append(x);Q.append(e)
    x,e=np.concatenate(P),np.concatenate(Q);print("s %.2f ALL n %d push %.4f +- %.4f  E %.4f +- %.4f"%(s,len(x),x.mean(),x.std(ddof=1)/len(x)**.5,e.mean(),e.std(ddof=1)/len(e)**.5))
