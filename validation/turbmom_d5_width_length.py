"""Derivation D5 (reports/turbmom_derivations.md).  Two parts.
A. A-priori, DNS only: stress-to-energy ratio a1 = -uv/k, and the transport length implied by the wall-normal
   fluctuation, L_v = nu_t / v', across channel, pipe, open channel and Couette.
B. Forward: the D4 rule (plane-wake constants, no p, no q) with the outer length set by ONE geometric width with no
   constant, W = (integral of stress over the cross-section) / (wall stress x wall perimeter):
   channel h/2, open channel h/2, pipe R/3.   L = 1.70 [ y^-n + W^-n ]^(-1/n);  n is a free shape parameter (shown
   for 1, 1.5, 2, 3) and is NOT derived."""
import sys, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import data as DT
import turbmom_d4_stage1_wall as M


def rows(p):
    out = []
    for l in open(p, errors="replace"):
        try:
            r = [float(x) for x in l.split()]
        except ValueError:
            continue
        if len(r) >= 6:
            out.append(r)
    n = max(map(len, out))
    return np.array([r for r in out if len(r) == n])


def apriori(name, eta, yp, U, vv, kk, uv):
    m = eta <= 1.0001
    eta, yp, U, vv, kk, uv = [q[m] for q in (eta, yp, U, vv, kk, uv)]
    Re = yp[-1] / eta[-1]
    with np.errstate(divide="ignore", invalid="ignore"):
        nut = np.abs(uv) / np.maximum(np.gradient(U, yp), 1e-12)
        Lv = nut / np.sqrt(vv) / Re; a1 = np.abs(uv) / kk
    f = lambda e, q: float(np.interp(e, eta[1:], q[1:]))
    print(f"{name:13s} {Re:6.0f} | {f(.1, a1):.3f} {f(.3, a1):.3f} {f(.5, a1):.3f} {f(.7, a1):.3f} | "
          f"{f(.1, Lv)/.1:.3f} {f(.2, Lv)/.2:.3f} | {f(.5, Lv):.4f} {f(.7, Lv):.4f} {f(.9, Lv):.4f}")


if __name__ == "__main__":
    D = ROOT / "data"
    print("A. DNS only.  case, Re_tau | a1 at y/h .1 .3 .5 .7 | L_v/y at .1 .2 | L_v/h at .5 .7 .9")
    for f_ in sorted(glob.glob(str(D / "channel_dns/*.prof"))):
        a = rows(f_); apriori("channel", a[:, 0], a[:, 1], a[:, 2], a[:, 4]**2, 0.5*(a[:, 3]**2+a[:, 4]**2+a[:, 5]**2), a[:, 10])
    for f_ in sorted(glob.glob(str(D / "pipe_dns/Pipe_profiles*.dat"))):
        b = rows(f_); apriori("pipe", b[:, 0]/b[-1, 0], b[:, 0], b[:, 1], b[:, 4], 0.5*(b[:, 3]+b[:, 4]+b[:, 5]), b[:, 6])
    for f_ in sorted(glob.glob(str(D / "open_channel_dns/*profiles.dat"))):
        b = rows(f_); apriori("open channel", b[:, 0]/b[-1, 0], b[:, 0], b[:, 1], b[:, 3], 0.5*(b[:, 2]+b[:, 3]+b[:, 4]), b[:, 5])
    for f_ in sorted(glob.glob(str(D / "couette_dns/Cou*.txt"))):
        b = rows(f_); apriori("couette", b[:, 0], b[:, 1], b[:, 2], b[:, 4]**2, 0.5*(b[:, 3]**2+b[:, 4]**2+b[:, 5]**2), b[:, 6])

    print("\nB. Forward, error % in bulk velocity (grid 400; grid 800 printed for n = 1.5).  W: channel, open channel h/2; pipe R/3")
    W = dict(channel=0.5, open_channel=0.5, pipe=1.0 / 3.0)
    prof = DT.by_name(DT.load_all())
    cases = [(nm, p) for nm, p in prof.items() if p.geometry in W and p.Re_tau >= 500]
    for n in (1.0, 1.5, 2.0, 3.0):
        print(f"n = {n}")
        for g in W:
            e = []
            for nm, p in cases:
                if p.geometry != g:
                    continue
                gg = "channel" if g == "open_channel" else g
                y, U, _ = M.solve(gg, p.Re_tau, 400, blend=n, width=W[g])
                e.append(100 * (M.bulk(gg, y, U, p.Re_tau) / float(p.bulk()) - 1))
                if n == 1.5:
                    y, U, _ = M.solve(gg, p.Re_tau, 800, blend=n, width=W[g])
                    e[-1] = (e[-1], 100 * (M.bulk(gg, y, U, p.Re_tau) / float(p.bulk()) - 1))
            fmt = lambda v: f"{v[0]:+.2f}/{v[1]:+.2f}" if isinstance(v, tuple) else f"{v:+.2f}"
            print(f"  {g:13s} " + "  ".join(fmt(v) for v in e))
    print("\nFor comparison, same rule with the pipe given the channel's width (W = R/2), n = 1.5:")
    e = []
    for nm, p in cases:
        if p.geometry == "pipe":
            y, U, _ = M.solve("pipe", p.Re_tau, 400, blend=1.5, width=0.5)
            e.append(100 * (M.bulk("pipe", y, U, p.Re_tau) / float(p.bulk()) - 1))
    print("  pipe          " + "  ".join(f"{v:+.2f}" for v in e))
