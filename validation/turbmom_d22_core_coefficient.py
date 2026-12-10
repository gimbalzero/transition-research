"""Derivation D22 (reports/turbmom_derivations.md): how tightly do duct flows fix the core length?
D7 uses 1/L^2 = 1/(1.43 y)^2 + 1/(a W)^2 with a = 1.  Single-layer free flows (mixing layer, boundary layer) need
about 0.7 of their stress width (D20 observation).  Scan a for channel, pipe, open channel and Couette: if ducts
stay inside the 2% gate for a near 0.7, the coefficient 1 was never measured by ducts.  Post hoc, no rule proposed."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import data as DT
import turbmom_d4_stage1_wall as M
import turbmom_r74_kwidth as R
from turbmom import sigma as SG

if __name__ == "__main__":
    M.CK = np.sqrt(2 / (M.C * M.CD)); M.LW = M.KAP / (M.C * np.sqrt(M.CK))
    W = dict(channel=0.5, open_channel=0.5, pipe=1 / 3, couette=1.0)
    A = (0.5, 0.6, 2 ** -0.5, 0.85, 1.0, 1.2, 1.5)
    prof = DT.by_name(DT.load_all())
    print("Error % in bulk velocity (Couette: centreline velocity), grid 400; coefficient a on the width W")
    print(f"  {'case':28s} " + " ".join(f"{a:7.3f}" for a in A))
    worst = {a: 0.0 for a in A}
    for g in W:
        for nm, p in prof.items():
            if p.geometry != g or p.Re_tau < 500:
                continue
            gg = "channel" if g == "open_channel" else g
            row = []
            for a in A:
                y, U, _ = M.solve(gg, p.Re_tau, 400, blend=2.0, width=a * W[g] / M.LW, eps_ratio=2.0)
                e = 100 * ((U[-1] / float(np.interp(1.0, p.eta, p.U)) if g == "couette" else M.bulk(gg, y, U, p.Re_tau) / float(p.bulk())) - 1)
                row.append(e); worst[a] = max(worst[a], abs(e))
            print(f"  {g + ' ' + nm:28s} " + " ".join(f"{v:+7.2f}" for v in row))
    print(f"  {'worst |error|':28s} " + " ".join(f"{worst[a]:7.2f}" for a in A))
    print("\nGrid check, a = 0.707 and 1.0 (grid 400 / grid 800), highest Reynolds number of each geometry")
    for g in W:
        c = [(p.Re_tau, nm, p) for nm, p in prof.items() if p.geometry == g and p.Re_tau >= 500]
        if not c:
            continue
        _, nm, p = max(c, key=lambda t: t[0]); gg = "channel" if g == "open_channel" else g
        out = []
        for a in (2 ** -0.5, 1.0):
            r = []
            for N in (400, 800):
                y, U, _ = M.solve(gg, p.Re_tau, N, blend=2.0, width=a * W[g] / M.LW, eps_ratio=2.0)
                r.append(100 * ((U[-1] / float(np.interp(1.0, p.eta, p.U)) if g == "couette" else M.bulk(gg, y, U, p.Re_tau) / float(p.bulk())) - 1))
            out.append("/".join(f"{v:+.2f}" for v in r))
        print(f"  {g + ' ' + nm:28s} " + "   ".join(out))

    print("\nC. Free shear, Result 74 model: length against the rms spread sigma of the diffusing mean quantity")
    print("   (wake, jet: second moment of the velocity excess or defect; mixing layer: of the velocity gradient).")
    print("   flow | L/sigma | integral P/eps")
    for kind in ("plane_wake", "plane_jet", "round_jet", "round_wake"):
        r = SG.similarity(kind, closure="kl", kl=dict(C=R.C0, CD=R.CD0, sk=1.0), L=R.DOM[kind], n=1001, **R.SIM)
        xi, f, fp = r["xi"], r["f"], r["fp"]; ax = kind.startswith("round"); m = xi if ax else np.ones_like(xi)
        sg = np.sqrt(np.trapezoid(m * xi**2 * f, xi) / np.trapezoid(m * f, xi) / (2 if ax else 1))
        pe = np.trapezoid(m * r["N"] * fp**2, xi) / np.trapezoid(m * R.CD0 * r["K"]**1.5 / r["W"], xi)
        print(f"   {kind} (L = W) | {float(r['W']) / sg:.3f} | {pe:.3f}")
    for fac, lab in ((1.0, "L = T/2 (Result 74)"), (2**0.5, "L = T/sqrt2 (needed, D20)")):
        o = SG.mixing_layer_kl(dict(C=R.C0 * fac, CD=R.CD0 / fac, sk=1.0), r=0.6, n=1201)
        eta, u = o["eta"], o["u"]; w = np.gradient(u, eta); m0 = np.trapezoid(w, eta); c = np.trapezoid(w * eta, eta) / m0
        sg = np.sqrt(np.trapezoid(w * (eta - c)**2, eta) / m0)
        pe = np.trapezoid(o["N"] * w**2, eta) / np.trapezoid(R.CD0 / fac * o["K"]**1.5 / o["W"], eta)
        print(f"   mixing layer, {lab} | {fac * float(o['W']) / sg:.3f} | {pe:.3f}   (T/sigma {2 * float(o['W']) / sg:.3f}, r_m {float(o['rm']):.4f})")
