"""Derivation D7 (reports/turbmom_derivations.md): the duct core uses the SAME length as the free-shear rule.
Free shear (Result 74): nu_t = C sqrt(k) W, W = one-sided integral of stress / peak stress, C 0.1374.
Wall flows: the same W (channel, open channel h/2; pipe R/3 with area weighting), coefficient 1, combined with the
log-layer length 1.43 y (D6) by adding inverse squares:  1/L^2 = 1/(1.43 y)^2 + 1/W^2.   L_eps = 2 L (D6).
A. DNS only: L_k = nu_t / (C sqrt(k)) against that formula.   B. forward bulk velocity, grids 400 and 800."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import data as DT
import turbmom_d4_stage1_wall as M
import turbmom_d5_width_length as D5

if __name__ == "__main__":
    M.CK = np.sqrt(2 / (M.C * M.CD)); M.LW = M.KAP / (M.C * np.sqrt(M.CK))
    form = lambda e, w, n=2.0: ((M.LW * e) ** -n + w ** -n) ** (-1 / n)
    print(f"A. DNS only.  L_k/h = nu_t/(C sqrt(k) h), C = {M.C}; formula with 1.43 y and W, inverse squares added")
    src = [("channel 2000", "channel_dns/hoyas_jimenez_Re2000.prof", 0.5), ("channel 4179", "channel_dns/lozano_jimenez_Re4200.prof", 0.5),
           ("pipe 3027", "pipe_dns/Pipe_profiles_Retau3000.dat", 1 / 3), ("pipe 6008", "pipe_dns/Pipe_profiles_Retau6000.dat", 1 / 3),
           ("open ch 3009", "open_channel_dns/oc_Retau3000_profiles.dat", 0.5), ("open ch 6010", "open_channel_dns/oc_Retau6000_profiles.dat", 0.5)]
    E = (0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9)
    print("   y/h             " + " ".join(f"{e:6.2f}" for e in E))
    for nm, f_, w in src:
        a = D5.rows(ROOT / "data" / f_)
        if nm.startswith("channel"):
            m = a[:, 0] <= 1; eta, yp, U = a[m, 0], a[m, 1], a[m, 2]; kk = 0.5 * (a[m, 3]**2 + a[m, 4]**2 + a[m, 5]**2); uv = np.abs(a[m, 10])
        elif nm.startswith("pipe"):
            eta, yp, U = a[:, 0] / a[-1, 0], a[:, 0], a[:, 1]; kk = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5]); uv = np.abs(a[:, 6])
        else:
            eta, yp, U = a[:, 0] / a[-1, 0], a[:, 0], a[:, 1]; kk = 0.5 * (a[:, 2] + a[:, 3] + a[:, 4]); uv = np.abs(a[:, 5])
        with np.errstate(divide="ignore", invalid="ignore"):
            Lk = uv / np.maximum(np.gradient(U, yp), 1e-12) / (M.C * np.sqrt(kk)) / yp[-1]
        d = [float(np.interp(e, eta[1:], Lk[1:])) for e in E]
        print(f"   {nm:13s} DNS " + " ".join(f"{v:6.3f}" for v in d))
        print(f"   {'':13s} rule" + " ".join(f"{form(e, w):6.3f}" for e in E) + "   error % " + " ".join(f"{100*(form(e, w)/v-1):+.0f}" for e, v in zip(E, d)))

    print("\nB. Forward, error % in bulk velocity (grid 400 / grid 800)")
    W = dict(channel=0.5, open_channel=0.5, pipe=1 / 3)
    prof = DT.by_name(DT.load_all())
    for n in (2.0, 1.5, 3.0):
        print(f"exponent {n}" + ("  (the rule)" if n == 2.0 else "  (sensitivity only)"))
        for g in W:
            e = []
            for nm, p in prof.items():
                if p.geometry != g or p.Re_tau < 500:
                    continue
                gg = "channel" if g == "open_channel" else g
                r = []
                for N in ((400, 800) if n == 2.0 else (400,)):
                    y, U, _ = M.solve(gg, p.Re_tau, N, blend=n, width=W[g] / M.LW, eps_ratio=2.0)
                    r.append(100 * (M.bulk(gg, y, U, p.Re_tau) / float(p.bulk()) - 1))
                e.append("/".join(f"{v:+.2f}" for v in r))
            print(f"  {g:13s} " + "  ".join(e))
    print("\nCouette (centreline velocity), exponent 2, W = h and W = 2h")
    for nm, p in prof.items():
        if p.geometry == "couette" and p.Re_tau > 500:
            r = []
            for w in (1.0, 2.0):
                y, U, _ = M.solve("couette", p.Re_tau, 400, eps_ratio=2.0, blend=2.0, width=w / M.LW)
                r.append(100 * (U[-1] / float(np.interp(1.0, p.eta, p.U)) - 1))
            print(f"  {nm:12s} " + "  ".join(f"{v:+.2f}" for v in r))
