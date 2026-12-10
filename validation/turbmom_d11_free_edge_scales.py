"""Derivation D11 (reports/turbmom_derivations.md): which length, if any, collapses the flat outer value of
L_k = nu_t / (C sqrt(k)) across wall flows.  DNS only.  Candidates:
  W    stress-weighted width  (integral of stress over the region / wall stress [x perimeter])
  l_g  stress-gradient length  wall stress / max |force per unit volume|  (channel h, pipe R/2, Couette infinite)
  d    geometric thickness (h, R, delta99)
Also the intermittency factor (Klebanoff's fit) where the boundary-layer value is first reached."""
import sys, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_d5_width_length as D5
C = 0.1374


def plateau(eta, yp, U, kk, uv, S=None, lo=0.5, hi=0.8):
    Re = yp[-1] / eta[-1] if eta[-1] <= 1.001 else yp[1] / eta[1]
    S = np.gradient(U, yp) if S is None else S
    with np.errstate(divide="ignore", invalid="ignore"):
        Lk = uv / np.maximum(S, 1e-12) / (C * np.sqrt(kk)) / Re
    m = (eta >= lo) & (eta <= hi)
    return float(Lk[m].mean()), float(Lk[m].min()), float(Lk[m].max()), Lk


if __name__ == "__main__":
    D = ROOT / "data"; rows = []
    a = D5.rows(D / "channel_dns/hoyas_jimenez_Re2000.prof"); m = a[:, 0] <= 1; a = a[m]
    rows.append(("channel 2000", plateau(a[:, 0], a[:, 1], a[:, 2], 0.5*(a[:, 3]**2+a[:, 4]**2+a[:, 5]**2), np.abs(a[:, 10]))[:3], 0.5, 1.0))
    b = D5.rows(D / "pipe_dns/Pipe_profiles_Retau3000.dat")
    rows.append(("pipe 3027", plateau(b[:, 0]/b[-1, 0], b[:, 0], b[:, 1], 0.5*(b[:, 3]+b[:, 4]+b[:, 5]), np.abs(b[:, 6]))[:3], 1/3, 0.5))
    b = D5.rows(D / "open_channel_dns/oc_Retau3000_profiles.dat")
    rows.append(("open ch 3009", plateau(b[:, 0]/b[-1, 0], b[:, 0], b[:, 1], 0.5*(b[:, 2]+b[:, 3]+b[:, 4]), np.abs(b[:, 5]), lo=0.5, hi=0.7)[:3], 0.5, 1.0))
    a = D5.rows(D / "bl_dns/vel_4060_dns.prof"); eta, yp = a[:, 0], a[:, 1]; Re = yp[1] / eta[1]
    kk = 0.5*(a[:, 3]**2+a[:, 4]**2+a[:, 5]**2); uv = np.abs(a[:, 6]); S = a[:, 12]; tau = S + uv
    W = float(np.trapezoid(tau, yp) / Re)
    mm = (eta > 0.15) & (eta < 1.2)
    lg = 1.0 / float(np.max(np.abs(np.gradient(tau, eta))[mm]))
    pl = plateau(eta, yp, None, kk, uv, S=S, lo=0.4, hi=0.8)
    rows.append(("BL Re_th 4061", pl[:3], W, lg))
    print("flow            flat L_k/d (mean, min, max)     W/d     l_g/d    L_k/W   L_k/l_g")
    for nm, (me, lo, hi), w, g in rows:
        print(f"{nm:14s}  {me:.3f}  ({lo:.3f}-{hi:.3f})          {w:.3f}   {g:.3f}    {me/w:.2f}    {me/g:.2f}")
    print("Couette 1975    none: L_k/h = 0.18, 0.28, 0.36 at 0.5, 0.7, 0.9 h (D5)   W/d 1-2, l_g infinite")
    Lk = pl[3]
    print("\nboundary layer: L_k/d99 and Klebanoff intermittency 1/(1+5.5 (y/d)^6)")
    for e in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
        print(f"   y/d99 {e:.1f}   L_k {np.interp(e, eta, Lk):.3f}   gamma {1/(1+5.5*e**6):.3f}")
