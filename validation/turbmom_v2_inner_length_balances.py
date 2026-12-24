"""Term by term, what simulations give at y+ 30 to 300: k budget, stress budget, stress ratios, dissipation length, and the published near-wall set's closures
evaluated ON the simulated fields (a priori; nothing is solved).  Hoyas & Jimenez 934, 2004 (all budgets); Lee & Moser 1001, 5186 (k budget only)."""
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

D = Path(__file__).resolve().parents[1] / "data"
AT = np.array([30, 40, 50, 60, 70, 80, 90, 100, 125, 150, 200, 300.0])
MEAN = np.linspace(60, 100, 201)
NEAR, OUT, CMU = 0.75, 0.22 / 0.09, 0.09      # D/C_mu of the two published sets; 0.09 = C_mu


def table(path):
    rows = []
    for line in open(path):
        if line.lstrip()[:1] in ("%", "#"):
            continue
        try:
            rows.append([float(v) for v in line.split()])
        except ValueError:
            pass
    n = max(map(len, rows))
    return np.array([r for r in rows if len(r) == n])


def hoyas(Re):
    f = str(D / f"channel_dns/hoyas_jimenez_Re{Re}")
    p, b, s = table(f + ".prof"), table(f + ".bal.kbal"), table(f + ".bal.uv")
    y = p[:, 1]
    on = lambda c, v: CubicSpline(c[:, 1], v)(y)
    stress = {n: on(s, s[:, j]) for n, j in (("dissipation", 2), ("production", 3), ("pressure strain", 4), ("pressure diffusion", 5), ("turbulent diffusion", 6), ("balance", 8))}
    return dict(y=y, Rt=y[-1] / p[-1, 0], S=p[:, 6], uv=p[:, 10], k=(p[:, 3] ** 2 + p[:, 4] ** 2 + p[:, 5] ** 2) / 2, uu=p[:, 3] ** 2, vv=p[:, 4] ** 2,
                eps=-on(b, b[:, 2]), P=on(b, b[:, 3]), T=on(b, b[:, 5] + b[:, 6]), V=on(b, b[:, 7]), stress=stress)


def moser(Re):
    f = str(D / f"wall_budget_dns/channel_lee_moser/LM_Channel_{Re}_")
    p, v, b = table(f + "mean_prof.dat"), table(f + "vel_fluc_prof.dat"), table(f + "RSTE_k_prof.dat")
    return dict(y=p[:, 1], Rt=p[-1, 1] / p[-1, 0], S=p[:, 3], uv=v[:, 5], k=v[:, 8], uu=v[:, 2], vv=v[:, 3], eps=abs(b[:, 7]), P=b[:, 2], T=b[:, 3] + b[:, 6], V=b[:, 4])


def show(name, y, f, scale=1.0, form="7.3f"):
    s = CubicSpline(y, f)
    print(f"  {name:47s}" + " ".join(f"{scale * x:{form}}" for x in s(AT)) + f"  | {scale * s(MEAN).mean():{form}}")


for name, d in (("Hoyas & Jimenez", hoyas(950)), ("Lee & Moser", moser(1000)), ("Hoyas & Jimenez", hoyas(2000)), ("Lee & Moser", moser(5200))):
    y, S, uv, k, eps = d["y"], d["S"], d["uv"], d["k"], d["eps"]
    keep = (y > 3) & (y < 0.5 * d["Rt"])
    d = {a: (b[keep] if isinstance(b, np.ndarray) else b) for a, b in d.items()}
    y, S, uv, k, eps = d["y"], d["S"], d["uv"], d["k"], d["eps"]
    tau = 1 - y / d["Rt"]
    print(f"\n{name}, Re_tau {d['Rt']:.0f}\n  {'y+':47s}" + " ".join(f"{x:7.0f}" for x in AT) + "  | mean 60-100")
    show("indicator y+ dU+/dy+", y, y * S)
    show("k budget: production / dissipation", y, d["P"] / eps)
    show("  turbulent and pressure transport / dissipation", y, d["T"] / eps)
    show("  viscous diffusion / dissipation", y, d["V"] / eps)
    show("dissipation length (-uv)^1.5/(eps y)", y, (-uv) ** 1.5 / eps / y)
    show("  same, stress taken as total stress", y, tau**1.5 / eps / y)
    show("mixing length sqrt(-uv)/(S y)", y, np.sqrt(-uv) / S / y)
    show("-uv/k", y, -uv / k)
    show("vv/k", y, d["vv"] / k)
    show("k", y, k)
    w = eps / (CMU * k)
    flux = CubicSpline(y, d["vv"] / w * CubicSpline(y, k)(y, 1))
    show("closure on data: gradient transport, near-wall set", y, NEAR * flux(y, 1) / eps)
    show("  same with the outer value 0.22", y, OUT * flux(y, 1) / eps)
    W = CubicSpline(y, w)
    drive, spread, visc = 0.5556 * w * d["P"] / k, CubicSpline(y, 0.5 * k / w * W(y, 1))(y, 1), W(y, 2)
    show("closure on data: omega budget, (sum)/(beta w^2)", y, (drive + spread + visc) / (0.075 * w * w))
    if "stress" in d:
        s = {a: b[keep] for a, b in d["stress"].items()}
        for a in ("pressure strain", "pressure diffusion", "turbulent diffusion", "dissipation", "balance"):
            show(f"uv budget: {a} / |production|", y, s[a] / abs(s["production"]))
        a1, a2, a12 = d["uu"] / k - 2 / 3, d["vv"] / k - 2 / 3, uv / k
        c4, c5 = (18 * 0.52 + 12) / 22, (20 - 14 * 0.52) / 22
        rapid = k * (0.8 / 2 + c4 * (a1 + a2) / 2 + c5 * (a2 - a1) / 2)
        show("closure on data: pressure strain, model/simulation", y, (-1.8 * eps * a12 + rapid * S) / s["pressure strain"])
        show("  rapid part / |production|", y, rapid / d["vv"])
