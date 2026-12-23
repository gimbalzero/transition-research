"""W3, limits: -uv/u_p^2 at fixed Y = y u_p/nu on tau = u_tau^2 + P y as eps = u_tau/u_p -> 0, numerics against the limit derived on paper.
Card 5: the wall stress down to which a root exists, and the bound below it.  No channel or pipe is solved."""
import numpy as np

from common import laws, script


def closed(m):
    r = np.sqrt(1 + 4 * m)
    return (r - 1) / (r + 1)


def paper(card, Y):
    if card in (1, 2):
        return Y
    if card == 3:
        D = 1 - np.exp(-np.sqrt(Y**3 / 635.04))
        return Y * closed(0.160801 * Y**3 * D**2)
    if card == 8:
        b = max(Y, 25.067 ** (2 / 3))
        D = 1 - np.exp(-Y * np.sqrt(b) / 25.067)
        return Y * closed((0.401 * Y * D) ** 2 * Y)
    return 0.0


def column(eps, Y, top):
    yp = eps * np.unique(np.r_[0, np.geomspace(1e-5, top, 20000), Y])
    return yp, 1 + yp / eps**3


for card in (1, 2, 3, 6, 7, 8):
    for Y in (10.0, 100.0):
        out = []
        for eps in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
            y, tau = column(eps, Y, 1000.0)
            geom = "plate" if card == 1 else "forced"
            with np.errstate(all="ignore"):
                if card == 1:      # unbounded flat layer: v^2 = 1 + 2 p M in closed form (no intermittency)
                    p, A = eps**-3, 31.4
                    lo, hi = 0.0, A
                    for _ in range(200):
                        mid = (lo + hi) / 2
                        lo, hi = (mid, hi) if mid * np.sqrt(1 + p * mid) < A else (lo, mid)
                    M = max(eps * Y, lo)
                    th = 0.41 * eps * Y * -np.expm1(-eps * Y / A) * np.sqrt(1 + 2 * p * M)
                    R1m = (1 + 1 / (1.5 * th)) ** -1.5
                    S = laws.balance(1 + Y / eps**2, R1m / (1 - R1m) ** 2)
                else:
                    S = np.interp(eps * Y, y, laws.law(card, geom)(y, tau, 1e12))
            out.append(eps**2 * (1 + Y / eps**2 - float(S)))
        print(f"LIM card {card} Y {Y:.0f}: paper {paper(card, Y):.5g}; eps 1e-1..1e-5:", " ".join(f"{v:.5g}" for v in out))

# card 5
m5 = script(5)
for name, f in (("mine", lambda p: laws.card5_factor(lambda z: 1 + p * z, 29.106)),
                ("script", lambda p: m5.factor_of(np.linspace(0, 45, 9001), 1 + p * np.linspace(0, 45, 9001), 29.106))):
    ps = np.r_[0, np.geomspace(1e-5, 100, 400)]
    lam = np.array([f(p) for p in ps])
    i = int(np.argmax(~np.isfinite(lam)))
    lo, hi = ps[i - 1], ps[i]
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.isfinite(f(mid)) else (lo, mid)
    print(f"C5 {name}: root for every p+ scanned below {lo:.6g} (wall stress u_tau/u_p down to {lo ** (-1 / 3):.4g}); "
          f"lambda there {f(lo):.4f}; none at any scanned p+ above: {not np.isfinite(lam[i:]).any()}")
# the paper bound used in the report: S(q=2.5) > 1/4 >= g and tau - S(q=0.05) > 1/4 on the whole band
z = np.linspace(10, 40, 3001)
lw = 0.4 * z * (1 - np.exp(-z / 29.106))
for p in (10.0, 100.0, 1e4):
    t = 1 + p * z
    print(f"C5 check p+ {p:g}: min S(2.5) {laws.balance(t, (2.5 * lw) ** 2).min():.3f}, min tau-S(0.05) {(t - laws.balance(t, (0.05 * lw) ** 2)).min():.3f}")

# card 4: the column has to be chosen; its height in units of nu/u_p
for top in (200.0, 800.0):
    for Y in (10.0, 100.0):
        out = []
        for eps in (0.3, 0.1, 0.03, 0.01):
            y = eps * np.unique(np.r_[0, np.geomspace(1e-4, top, 6000), Y])
            tau = 1 + y / eps**3
            try:
                S = np.interp(eps * Y, y, laws.law(4, "plate")(y, tau, y[-1] / 1.6))
                out.append(f"{eps**2 * (1 + Y / eps**2 - S):.5g}")
            except Exception as e:
                out.append(type(e).__name__)
        print(f"C4 column {top:.0f} Y {Y:.0f}: eps 0.3 0.1 0.03 0.01:", " ".join(out))
