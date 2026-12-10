"""Derivation D6 (reports/turbmom_derivations.md): the wall log layer with the plane-wake constants.
If the dissipation length is twice the transport length (the D2 factor for a one-signed-vorticity layer), log-layer
equilibrium gives k+ = sqrt(2/(C C_D)) and -uv/k = sqrt(C C_D / 2), with no new constant.  Checked against DNS k.
Mean-velocity results of D5 are re-run with this choice to show they do not depend on it."""
import sys, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import data as DT
import turbmom_d4_stage1_wall as M
import turbmom_d5_width_length as D5

if __name__ == "__main__":
    a1_same = np.sqrt(M.C * M.CD); a1_two = np.sqrt(M.C * M.CD / 2)
    print(f"-uv/k in the log layer from wake constants: L_eps = L: {a1_same:.3f};  L_eps = 2L: {a1_two:.3f}")
    M.CK = 1 / a1_two; M.LW = M.KAP / (M.C * np.sqrt(M.CK))
    print(f"with L_eps = 2L: k+ = {M.CK:.3f}, transport length L = {M.LW:.3f} y, dissipation length = {2*M.LW:.3f} y\n")
    print("k+ profile, rule (n 1.5, W h/2 or R/3, grids 400/800) against DNS")
    src = {"channel2000": ("channel", "channel_dns/hoyas_jimenez_Re2000.prof"), "channel4179": ("channel", "channel_dns/lozano_jimenez_Re4200.prof"),
           "pipe3027": ("pipe", "pipe_dns/Pipe_profiles_Retau3000.dat"), "pipe6008": ("pipe", "pipe_dns/Pipe_profiles_Retau6000.dat")}
    for nm, (g, f_) in src.items():
        a = D5.rows(ROOT / "data" / f_)
        if g == "channel":
            m = a[:, 0] <= 1; eta = a[m, 0]; kk = 0.5 * (a[m, 3]**2 + a[m, 4]**2 + a[m, 5]**2); Re = a[m, 1][-1] / eta[-1]
        else:
            eta = a[:, 0] / a[-1, 0]; kk = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5]); Re = a[-1, 0]
        w = 0.5 if g == "channel" else 1 / 3
        ks = []
        for n in (400, 800):
            y, U, o = M.solve(g, Re, n, blend=1.5, width=w, eps_ratio=2.0)
            ks.append([float(np.interp(e * Re, o["y"], o["k"])) for e in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9)])
        d = [float(np.interp(e, eta, kk)) for e in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9)]
        print(f"  {nm:12s} y/h   0.1   0.2   0.3   0.5   0.7   0.9")
        print("     DNS        " + " ".join(f"{v:5.2f}" for v in d))
        print("     rule       " + " ".join(f"{v:5.2f}" for v in ks[1]) + f"   (grid 400 differs by at most {max(abs(p-q) for p, q in zip(*ks)):.3f})")
        print("     error %    " + " ".join(f"{100*(p/q-1):+5.0f}" for p, q in zip(ks[1], d)))
    print("\nBulk-velocity error % with L_eps = 2L, n 1.5 (D5 with L_eps = L gave channel -1.37..-0.53, pipe -2.05..-0.90)")
    prof = DT.by_name(DT.load_all()); W = dict(channel=0.5, open_channel=0.5, pipe=1 / 3)
    for g in W:
        e = []
        for nm, p in prof.items():
            if p.geometry == g and p.Re_tau >= 500:
                gg = "channel" if g == "open_channel" else g
                y, U, _ = M.solve(gg, p.Re_tau, 400, blend=1.5, width=W[g], eps_ratio=2.0)
                e.append(100 * (M.bulk(gg, y, U, p.Re_tau) / float(p.bulk()) - 1))
        print(f"  {g:13s} " + "  ".join(f"{v:+.2f}" for v in e))
