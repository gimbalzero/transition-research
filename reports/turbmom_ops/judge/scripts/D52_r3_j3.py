import numpy as np, sys
def rows(p):
    return np.array([[float(v) for v in l.split()] for l in open(p) if l.strip() and l.lstrip()[0] not in "%#*" and all(c in "0123456789.+-eE " for c in l.strip())])
for box in ("100PI","020PI"):
    K=rows(f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_RSTE_k_prof.txt")
    F=rows(f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_vel_fluc_prof.txt")
    S=rows(f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_RSTE_k_stdev.txt")
    y=K[:,0]; pe=K[:,2]/K[:,7]; k=F[:,8]; uv=-F[:,5]
    print(box)
    for q in (0.06,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.99):
        i=np.argmin(abs(y-q))
        print(f" y/h {y[i]:.3f} P/eps {pe[i]:.3f} k+ {k[i]:.3f} -uv+ {uv[i]:.3f} tau/k {uv[i]/k[i]:.3f}  tau/k/sqrt(P/eps) {uv[i]/k[i]/np.sqrt(pe[i]):.3f} sdP {S[i,2]:.2e} sdE {S[i,7]:.2e} P {K[i,2]:.3e} E {K[i,7]:.3e}")
