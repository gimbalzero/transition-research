"""POST HOC to S-PHI (screen-grade; written after its numbers were seen, so it decides nothing). The assumption eps = P is
doubtful where large motions carry energy. (a) Couette Re_tau 1976 with the simulated dissipation (the column its README
calls usable). (b) Everywhere: the eps/P that makes the wall-normal balance equal the plane channel's, and Q at that eps."""
import contextlib, io
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile((H / "screen_phi.py").read_text().replace("__file__", repr(str(H / "screen_phi.py"))), "s", "exec"))


def rows(p):
    return np.array([[float(x) for x in l.split()] for l in open(p) if l.strip() and l.strip()[0] in "-0123456789"])


cb = D / "couette_budget_hoyas2024"; m = rows(D / "couette_dns/Cou2000.16pi.avg.txt"); m = m[m[:, 0] <= 1.0001]
e = sum(-.5 * np.interp(m[:, 0], (z := rows(cb / f"Cou2000.16pi6pi.{c}.txt"))[:, 0], z[:, 2]) for c in ("uu", "vv", "ww"))
y = m[:, 0] * 1976; uv = -np.abs(m[:, 6]); P = -uv * m[:, 7]
base = [ref["2000", "true eps"], ref["2000", "eps=P"]]
for lab, eps, b in (("true eps", e, base[0]), ("eps=P", None, base[1])):
    q, dd, _ = profile(y, m[:, 2], m[:, 3]**2, m[:, 4]**2, m[:, 5]**2, uv, 1.0, dU=m[:, 7], eps=eps)
    qq, dq = at(m[1:-1, 0], q[1:-1], F), at(m[1:-1, 0], dd[1:-1], F)
    print("Couette 1976 %-8s Q ratio %.3f  D diff %+.3f  (reference: channel 2000)  eps/P %.2f"
          % (lab, np.median(qq / b[0]), np.median(dq - b[1]), np.median(at(m[1:-1, 0], (e / P)[1:-1], F))))
print("\nplace                   eps/P needed   Q ratio there   (median over d/delta 0.2-0.6)")
sc = np.linspace(.3, 6, 400)


def need(vv, uu, ww, uv, dU, om, d0, q0):
    pk = -uv * (dU - om); f = []
    for s in sc:
        N, M, _ = terms(vv, uu, ww, uv, dU, om, s * pk, 1.0)
        f.append(((M[0, 0] - N[0, 0]) / (s * pk) - d0, M[0, 1] / N[0, 1] / q0))
    f = np.array(f); j = np.where(np.diff(np.sign(f[:, 0])))[0]
    return (np.nan, np.nan) if not len(j) else (sc[j[0]], f[j[0], 1])


def line(name, cols, xs, x):
    r = np.array([need(*[np.interp(z, x, c) for c in cols], d0, q0) for z, d0, q0 in zip(xs, D0, Q0)])
    print("%-22s %8.2f (%d of %d points) %10.3f" % (name, np.nanmedian(r[:, 0]), np.isfinite(r[:, 0]).sum(), len(r), np.nanmedian(r[:, 1])))


for nm, Rc in (("R40", 40.5), ("R20", 20), ("R10", 10), ("R6", 6), ("R3", 3)):
    a = np.loadtxt(D / f"curved_channel_dns/{nm}_Re40000_stats_out.dat", comments="#")
    y, r, nu = a[:, 1], Rc - .5 + a[:, 1], 1 / 40000
    tau = nu * a[:, 9] + a[:, 8]; j = np.where((tau[:-1] > 0) & (tau[1:] <= 0) & (y[:-1] > .1) & (y[:-1] < .9))[0][0]
    y0 = np.interp(0, [-tau[j], -tau[j + 1]], [y[j], y[j + 1]])
    cols = [a[:, 6]**2, a[:, 5]**2, a[:, 7]**2, -a[:, 8], a[:, 10], a[:, 2] / r]
    line(f"curved {Rc:g} convex", cols, F * y0, y); line(f"curved {Rc:g} concave", cols, 1 - F * (1 - y0), y)
z = 0 * m[:, 0]
line("Couette 1976", [m[:, 4]**2, m[:, 3]**2, m[:, 5]**2, uv, m[:, 7], z], F, m[:, 0])
