"""Result 89, DIAGNOSTICS (not pass/fail): DNS-implied length L_k = nu_t/(C sqrt(k)), nu_t = -uv/(dU/dy), against the
rule's outer form L = [(1.43 y)^-2 + cap^-2]^(-1/2) with cap A (l_s) and B (W), per wall region (DNS zero-stress
plane), no damping. KKH CP1-3, CPQS C6000a / C12000b, Couette DNS 986 / 2000. Plus the Corenflos Couette-type
friction against the Couette DNS. Lengths in half-gap units.   python validation/turbmom_r89_diag_lk.py -> .log"""
import numpy as np
import turbmom_r89_common as R
from turbmom import klwidth as K, data as DT

C = K.C
log = R.Log(__file__)
form = lambda y, cap: K.blend(K.LW7 * y, cap, 2.0) if np.isfinite(cap) else K.LW7 * y
FR = (0.1, 0.2, 0.3, 0.5, 0.7, 0.85)


def show(name, y, Lk, cA, cB, H):
    """y: distance from the region's wall, Lk: DNS length, H: region height."""
    d = [float(np.interp(f * H, y, Lk)) for f in FR]
    log(f"  {name:26s} y/H " + " ".join(f"{f:6.2f}" for f in FR))
    log(f"  {'':26s} DNS " + " ".join(f"{v:6.3f}" for v in d))
    for lab, c in (("A", cA), ("B", cB)):
        m = [form(f * H, c) for f in FR]
        log(f"  {'':26s} {lab}   " + " ".join(f"{v:6.3f}" for v in m) + f"   cap {R.fcap(c)}  err % "
            + " ".join(f"{100*(v/w-1):+.0f}" for v, w in zip(m, d)))


log("1. KKH DNS (fixed-wall units; region split at the DNS zero of total stress; A and B identical: cap = H/2)")
for nm, Rf, y0 in (("cp1", 148, 1.556), ("cp2", 152, 1.813), ("cp3", 154, 1.974)):
    a = np.loadtxt(R.ROOT / f"data/couette_poiseuille_kkh/kkh_{nm}.dat")
    y, U, k, uv = a[:, 0], a[:, 1], 0.5 * (a[:, 2]**2 + a[:, 3]**2 + a[:, 4]**2), a[:, 6]
    dU = np.gradient(U, y * Rf)
    with np.errstate(divide="ignore", invalid="ignore"):
        Lk = uv / dU / (C * np.sqrt(k)) / Rf
    m1 = (y > 0.02) & (y < y0 - 0.05)
    show(f"{nm} fixed-wall region", y[m1], Lk[m1], y0 / 2, y0 / 2, y0)
    m2 = (y > y0 + 0.02) & (y < 1.98)
    if m2.sum() > 5:
        show(f"{nm} moving-wall region", (2 - y[m2])[::-1], Lk[m2][::-1], (2 - y0) / 2, (2 - y0) / 2, 2 - y0)

log("\n2. CPQS DNS (FPG wall owns the gap 2h; cap h for both)")
for f in ("C6000a", "C12000b"):
    a = np.loadtxt(R.ROOT / f"data/couette_poiseuille_cpqs/cpqs_{f}.dat")
    y, k, uv, dU = a[:, 0] + 1, 0.5 * (a[:, 2]**2 + a[:, 3]**2 + a[:, 4]**2), a[:, 5], a[:, 6]
    with np.errstate(divide="ignore", invalid="ignore"):
        Lk = uv / dU / (C * np.sqrt(k))
    m = (y > 0.02) & (y < 1.9) & np.isfinite(Lk)
    show(f"{f}", y[m], Lk[m], 1.0, 1.0, 2.0)

log("\n3. Couette DNS (mid-gap split; A: no cap, B: W = h)")
for nm, p in DT.by_name(DT.load_all()).items():
    if p.geometry != "couette" or p.Re_tau < 900:
        continue
    f = [q for q in (R.ROOT / "data/couette_dns").glob("*") if str(p.meta["nominal"]) in q.name][0]
    a = np.array([r for r in DT._numeric_rows(f)])
    k = 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2)
    dU = np.gradient(p.U, p.yp)
    with np.errstate(divide="ignore", invalid="ignore"):
        Lk = np.abs(p.uv) / dU / (C * np.sqrt(k)) / p.Re_tau
    m = (p.eta > 0.02) & np.isfinite(Lk)
    show(nm, p.eta[m], Lk[m], np.inf, 1.0, 1.0)

log("\n4. Corenflos Couette-type friction against the Couette DNS (centre velocity relative to a wall, in wall units)")
for nm, p in DT.by_name(DT.load_all()).items():
    if p.geometry == "couette" and p.Re_tau < 600:
        log(f"  DNS {nm}: Re_tau {p.Re_tau:.0f}, U_centre+ {float(np.interp(1.0, p.eta, p.U)):.2f}")
H, NU = 0.0297, 1.5e-5
Uq, Uw, ut = 4800 * NU / H, 5.0, 0.116
log(f"  experiment couette_type: Re_tau {ut*H/2/NU:.0f}, Uq/u_tau {Uq/ut:.2f}, (Uw - Uq)/u_tau {(Uw-Uq)/ut:.2f} (centre velocity "
    "relative to the fixed / moving wall if U_centre = Uq)")
log.save()
