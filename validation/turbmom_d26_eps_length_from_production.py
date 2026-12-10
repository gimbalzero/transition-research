"""Derivation D26 (reports/turbmom_derivations.md): which dissipation length do duct DNS follow, D7's 2L or D23's
1/L_eps^2 = 1/(2.86y)^2 + 1/W^2?  No dissipation profiles are in the repository, so use production
P = -uv dU/dy in place of dissipation where the two balance (channel and pipe, 0.1 <= y/h <= 0.5; DNS budgets give
P/eps between about 0.85 and 1.05 there, so the length C_D k^1.5/P is the dissipation length within about 15%).
Printed: C_D k^1.5 / (P h) against both formulas, and the transport length nu_t/(C sqrt(k) h) against L."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_d5_width_length as D5

C, CD, A = 0.1374, 0.8371, 1.43
E = (0.1, 0.15, 0.2, 0.3, 0.4, 0.5)
SRC = [("channel 2000", "channel_dns/hoyas_jimenez_Re2000.prof", 0.5), ("channel 4179", "channel_dns/lozano_jimenez_Re4200.prof", 0.5),
       ("pipe 3027", "pipe_dns/Pipe_profiles_Retau3000.dat", 1 / 3), ("pipe 6008", "pipe_dns/Pipe_profiles_Retau6000.dat", 1 / 3),
       ("open ch 6010", "open_channel_dns/oc_Retau6000_profiles.dat", 0.5)]

if __name__ == "__main__":
    L = lambda e, w: ((A * e) ** -2 + w ** -2) ** -0.5
    Le23 = lambda e, w: ((2 * A * e) ** -2 + w ** -2) ** -0.5
    print("y/h                         " + " ".join(f"{e:6.2f}" for e in E))
    for nm, f_, w in SRC:
        a = D5.rows(ROOT / "data" / f_)
        if nm.startswith("channel"):
            m = a[:, 0] <= 1; eta, yp, U = a[m, 0], a[m, 1], a[m, 2]; kk = 0.5 * (a[m, 3]**2 + a[m, 4]**2 + a[m, 5]**2); uv = np.abs(a[m, 10])
        elif nm.startswith("pipe"):
            eta, yp, U = a[:, 0] / a[-1, 0], a[:, 0], a[:, 1]; kk = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5]); uv = np.abs(a[:, 6])
        else:
            eta, yp, U = a[:, 0] / a[-1, 0], a[:, 0], a[:, 1]; kk = 0.5 * (a[:, 2] + a[:, 3] + a[:, 4]); uv = np.abs(a[:, 5])
        S = np.maximum(np.gradient(U, yp), 1e-12); h = yp[-1]
        with np.errstate(divide="ignore", invalid="ignore"):
            le = CD * kk**1.5 / (uv * S) / h; lk = uv / S / (C * np.sqrt(kk)) / h
        d = [float(np.interp(e, eta[1:], le[1:])) for e in E]; t = [float(np.interp(e, eta[1:], lk[1:])) for e in E]
        print(f"{nm:13s} C_D k^1.5/(P h)  " + " ".join(f"{v:6.3f}" for v in d))
        print(f"{'':13s} D7  2L           " + " ".join(f"{2 * L(e, w):6.3f}" for e in E) + "   ratio DNS/rule " + " ".join(f"{v / (2 * L(e, w)):.2f}" for e, v in zip(E, d)))
        print(f"{'':13s} D23 L_eps        " + " ".join(f"{Le23(e, w):6.3f}" for e in E) + "   ratio DNS/rule " + " ".join(f"{v / Le23(e, w):.2f}" for e, v in zip(E, d)))
        print(f"{'':13s} nu_t/(C sqrt k h)" + " ".join(f"{v:6.3f}" for v in t) + "   ratio to L     " + " ".join(f"{v / L(e, w):.2f}" for e, v in zip(E, t)))

    print("\nBoundary layer DNS (lengths over delta99; T = stress width from the total stress)")
    print("y/delta99                   " + " ".join(f"{e:6.2f}" for e in E))
    for rt in ("2540", "4060"):
        a = D5.rows(ROOT / "data" / "bl_dns" / f"vel_{rt}_dns.prof")
        eta, yp, U = a[:, 0], a[:, 1], a[:, 2]; kk = 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2); uv = np.abs(a[:, 6])
        S = np.maximum(np.gradient(U, yp), 1e-12); d99 = float(np.interp(1.0, eta, yp))
        tot = uv + S; T = float(np.trapezoid(tot, yp) / tot.max()) / d99
        with np.errstate(divide="ignore", invalid="ignore"):
            le = CD * kk**1.5 / (uv * S) / d99; lk = uv / S / (C * np.sqrt(kk)) / d99
        d = [float(np.interp(e, eta[1:], le[1:])) for e in E]; t = [float(np.interp(e, eta[1:], lk[1:])) for e in E]
        print(f"Re_theta {rt}  T/delta99 = {T:.3f}")
        print(f"{'':13s} C_D k^1.5/(P d99)" + " ".join(f"{v:6.3f}" for v in d) + "   over T  " + " ".join(f"{v / T:.2f}" for v in d))
        print(f"{'':13s} nu_t/(C sqrt k d)" + " ".join(f"{v:6.3f}" for v in t) + "   over T  " + " ".join(f"{v / T:.2f}" for v in t))
        print(f"{'':13s} ratio of the two " + " ".join(f"{u / v:6.2f}" for u, v in zip(t, d)))
