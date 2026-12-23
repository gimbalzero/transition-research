"""Does the plane channel's energy budget fix the supply constant C? Data only, no flow solved.
Plan and lines: reports/turbmom_ops/b1d/v2_supply_law.md, section 7, committed before the budgets were read."""
import os

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
HEIGHTS = np.arange(2, 10) / 10
trap = lambda f, x: np.concatenate([[0], np.cumsum(.5 * (f[1:] + f[:-1]) * np.diff(x))])


def hoyas(tag):
    b = np.loadtxt(f"{DATA}/channel_dns/hoyas_jimenez_Re{tag}.bal.kbal", comments="%")
    m = np.loadtxt(f"{DATA}/channel_dns/hoyas_jimenez_Re{tag}.prof", comments="%")
    on = lambda c: np.interp(b[:, 1], m[:, 1], m[:, c])
    k = .5 * (on(3)**2 + on(4)**2 + on(5)**2)
    return b[:, 0], b[:, 1], on(2), k, -on(10), abs(b[:, 2]), b[:, 5] + b[:, 6], b[:, 5]


def lee(tag):
    r = lambda n: np.loadtxt(f"{DATA}/wall_budget_dns/channel_lee_moser/LM_Channel_{tag}_{n}_prof.dat", comments="%")
    b, m, v = r("RSTE_k"), r("mean"), r("vel_fluc")
    assert np.allclose(b[:, 1], m[:, 1], rtol=1e-4) and np.allclose(b[:, 1], v[:, 1], rtol=1e-4)
    return b[:, 0], b[:, 1], m[:, 2], v[:, 8], -v[:, 5], abs(b[:, 7]), b[:, 3] + b[:, 6], b[:, 6]


SETS = [("Hoyas-Jimenez 547 (row)", hoyas, "550"), ("Hoyas-Jimenez 934 (row)", hoyas, "950"), ("Hoyas-Jimenez 2003 (row)", hoyas, "2000"),
        ("Lee-Moser 1000", lee, "1000"), ("Lee-Moser 5186", lee, "5200")]
slopes, spread, closes = [], [], []
print("local C at y/h      " + " ".join(f"{h:6.1f}" for h in HEIGHTS) + "   slope  max/min")
for name, read, tag in SETS:
    yh, y, U, k, uv, eps, T, Tp = read(tag)
    F = trap(T, y)                                   # F = -int_0^y T is the flux; from the centre: int_y^h T
    F = F[-1] - F
    Fp = trap(Tp, y); Fp = Fp[-1] - Fp                  # the part carried by pressure
    out = y > 30
    miss = abs(F[0]) / np.max(abs(F)[out])
    nut = uv[1:-1] / np.gradient(U, y)[1:-1]
    yi, hi = y[1:-1], yh[1:-1]
    near = (hi >= .1) & (hi <= .2)
    s = np.mean((uv / np.maximum(k, 1e-30))[1:-1][near])
    use = (hi >= .2 - 1e-9) & (hi <= .9 + 1e-9) & (yi > 100)
    print(f"{name}: share s = {s:.3f}; flux missed at the wall end / largest flux above y+ 30 = {miss:.3f}; {use.sum()} points")
    closes.append(miss)
    for lab, w in (("1 viscosity x dissipation", np.sqrt(np.maximum(nut * eps[1:-1], 0))), ("2 share of k", s * k[1:-1])):
        G = -nut * np.gradient(w, yi)
        c = float(F[1:-1][use] @ G[use] / (G[use] @ G[use]))
        loc = np.array([np.interp(h, hi, F[1:-1]) / np.interp(h, hi, G) if np.interp(h, yh, y) > 100 else np.nan for h in HEIGHTS])
        v = loc[np.isfinite(loc)]
        slopes.append(c); spread.append(v.max() / v.min() if v.min() > 0 else np.inf)
        print(f"  reading {lab:26s}"[:20].ljust(20) + " ".join(f"{x:6.2f}" for x in loc) + f"  {c:6.2f}  {spread[-1]:6.2f}   ({lab})")
    print("  pressure / turbulent flux" [:20] + " ".join(f"{np.interp(h, yh, Fp) / np.interp(h, yh, F - Fp):6.2f}" for h in HEIGHTS) + "   (negative: pressure carries energy the other way)")
    link = (np.sqrt(np.maximum(nut * eps[1:-1], 0)) / k[1:-1])
    print("  sqrt(nu_t eps)/k  " + " ".join(f"{np.interp(h, hi, link):6.3f}" for h in HEIGHTS) + "   (constant if the two readings agree)")
lo, hi_ = min(slopes), max(slopes)
mid = (lo + hi_) / 2
L = [hi_ <= 1.25 * mid and lo >= .75 * mid, max(spread) <= 2, max(closes) < .10]
print(f"\nline 1: slopes {lo:.2f} to {hi_:.2f}, middle {mid:.2f}, +-{100*(hi_-mid)/mid:.0f}% (limit 25%):", L[0])
print(f"line 2: largest local ratio {max(spread):.2f} (limit 2):", L[1])
print(f"line 3: largest closure miss {max(closes):.3f} (limit 0.10):", L[2])
print("C is", "DETERMINED" if all(L) else "NOT DETERMINED")
