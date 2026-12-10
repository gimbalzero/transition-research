"""Derivation D27 (reports/turbmom_derivations.md): the transport/dissipation length ratio with the TRUE dissipation.
Channel DNS (Hoyas & Jimenez, Re_tau 550, 950, 2003): energy budget files `*.bal.kbal` give dissipation and
production of k in wall units.  Lambda = C_D k^1.5 / eps,  L_nu = nu_t / (C sqrt k),  B = L_nu / Lambda.
Printed against y/h: P/eps, Lambda/h, y/Lambda, B, v^2/k, uv/v^2, and D7's 2L and D23's formula for Lambda."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_d5_width_length as D5

C, CD, A = 0.1374, 0.8371, 1.43
E = (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)

if __name__ == "__main__":
    print("y/h          " + " ".join(f"{e:6.2f}" for e in E))
    for re in ("550", "950", "2000"):
        a = D5.rows(ROOT / "data" / "channel_dns" / f"hoyas_jimenez_Re{re}.prof"); m = a[:, 0] <= 1
        eta, yp, U = a[m, 0], a[m, 1], a[m, 2]; u2, v2, w2 = a[m, 3]**2, a[m, 4]**2, a[m, 5]**2; uv = np.abs(a[m, 10])
        b = D5.rows(ROOT / "data" / "channel_dns" / f"hoyas_jimenez_Re{re}.bal.kbal")
        eps = np.interp(eta, b[:, 0], -b[:, 2]); P = np.interp(eta, b[:, 0], b[:, 3])
        kk = 0.5 * (u2 + v2 + w2); S = np.maximum(np.gradient(U, yp), 1e-12); h = yp[-1]
        with np.errstate(all="ignore"):
            lam = CD * kk**1.5 / eps / h; ln = uv / S / (C * np.sqrt(kk)) / h
            q = dict(Pe=P / eps, Pchk=P / (uv * S), lam=lam, ylam=eta / lam, B=ln / lam, vk=v2 / kk, sv=uv / v2)
        f = lambda x: " ".join(f"{float(np.interp(e, eta[1:], x[1:])):6.3f}" for e in E)
        print(f"channel {re}")
        for lab, key in (("P/eps", "Pe"), ("P file/P prof", "Pchk"), ("Lambda/h", "lam"), ("y/Lambda", "ylam"), ("B = L_nu/Lam", "B"), ("v2/k", "vk"), ("uv/v2", "sv")):
            print(f"   {lab:13s}" + f(q[key]))
        print(f"   {'D7 2L/h':13s}" + " ".join(f"{2 * ((A * e) ** -2 + 4) ** -0.5:6.3f}" for e in E))
        print(f"   {'D23 form/h':13s}" + " ".join(f"{((2 * A * e) ** -2 + 4) ** -0.5:6.3f}" for e in E))

    print("\nCouette DNS (Pirozzoli et al. 2014), production used for dissipation (no budget file; P/eps near 1 in the core)")
    EC = (0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 0.99)
    print("y/h          " + " ".join(f"{e:6.2f}" for e in EC))
    for f_ in ("coue507.dat", "coue986.dat"):
        a = D5.rows(ROOT / "data" / "couette_dns" / f_)
        y, yp, U = a[:, 0], a[:, 1], a[:, 2]; v2 = a[:, 4]**2; kk = 0.5 * (a[:, 3]**2 + v2 + a[:, 5]**2); uv = np.abs(a[:, 6])
        S = np.maximum(np.gradient(U, yp), 1e-12)
        with np.errstate(all="ignore"):
            xi = yp / (CD * kk**1.5 / (uv * S)); B = (uv / kk)**2 / (C * CD)
        g = lambda q: " ".join(f"{float(np.interp(e, y, q)):6.3f}" for e in EC)
        print(f"{f_}")
        with np.errstate(all="ignore"):
            rows = (("y/Lambda", xi), ("B", B), ("form", 0.5 * (2 * A * xi)**(1 / 3)), ("uv/k", uv / kk), ("v2/k", v2 / kk), ("uv/v2", uv / v2))
        for lab, q in rows:
            print(f"   {lab:13s}" + g(q))
