"""Derivation D12, a-priori part: l_s on boundary-layer DNS and on free-shear stress shapes."""
import sys,glob; from pathlib import Path; ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'validation'))
import numpy as np, turbmom_d5_width_length as D5
# new measure: l_s = int tau s dA / int s^2 dA, s = |div tau|
print("analytic: channel h/2, pipe R/3, Couette infinite")
for f_ in sorted(glob.glob(str(ROOT)+'/data/bl_dns/vel_*_dns.prof')):
    a=D5.rows(f_); eta,yp=a[:,0],a[:,1]; Re=yp[1]/eta[1]; tau=a[:,12]+np.abs(a[:,6])
    s=np.abs(np.gradient(tau,eta)); W=np.trapezoid(tau,eta)
    ls=np.trapezoid(tau*s,eta)/np.trapezoid(s*s,eta)
    m=eta>0.1; ls2=np.trapezoid((tau*s)[m],eta[m])/np.trapezoid((s*s)[m],eta[m])
    print(f"BL Re_tau {Re:5.0f}: W {W:.3f}  l_s {ls:.3f} (outer y>0.1d only: {ls2:.3f})  l_s/W {ls/W:.2f}   DNS flat L_k 0.31-0.33")
x=np.linspace(0,8,80001)
for nm,t in (("plane wake/jet half (tau ~ x exp(-x^2/2))",x*np.exp(-x*x/2)),("mixing layer half (tau ~ exp(-x^2/2))",np.exp(-x*x/2))):
    s=np.abs(np.gradient(t,x)); W=np.trapezoid(t,x)/t.max(); ls=np.trapezoid(t*s,x)/np.trapezoid(s*s,x)
    print(f"{nm}: W {W:.3f} sigma, l_s {ls:.3f} sigma, l_s/W {ls/W:.3f}")
