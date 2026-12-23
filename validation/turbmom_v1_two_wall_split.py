"""Version 1's length with one split for both signs of the weak wall's stress: continuous and single-valued through tau_2 = 0?  Off the rows, no flow data.
Candidates:  A  s = H |tau_1| / (|tau_1| + |tau_2|), measured from wall 1 (Clara's question)
             B  the point where tau = (tau_1 |tau_2| + tau_2 |tau_1|) / (|tau_1| + |tau_2|): the same point as A when the stress is linear (section 1), and
                the zero of stress for opposite signs whatever the stress distribution
Control:     V1 the zero of stress for opposite signs, mid-gap for equal signs.
Plane gap at fixed pressure gradient: H = 1, G H = 1, so tau_1 = tau_2 + 1 and the one number is Re_G = H sqrt(G H)/nu."""
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import b1d_row_guard as G  # noqa: E402
from turbmom.b1d_v1 import length, shear  # noqa: E402

XG, WG = np.polynomial.legendre.leggauss(12)
seen = {"points": 0, "dropped": 0}
guard = G.RowGuard("two-wall split", log=lambda line: None)


def nodes(a, b, m=70):
    """points and weights on [a, b], refined geometrically toward both ends"""
    if b - a <= 0:
        return np.zeros(0), np.zeros(0)
    g = np.r_[0, np.geomspace(1e-11, 0.5, m)]
    e = a + (b - a) * np.r_[g, (1 - g[::-1])[1:]]
    h, c = np.diff(e) / 2, (e[1:] + e[:-1]) / 2
    return (c[:, None] + h[:, None] * XG).ravel(), (h[:, None] * WG).ravel()


def level(t1, t2):
    return (t1 * abs(t2) + t2 * abs(t1)) / (abs(t1) + abs(t2))


def split(rule, tau, a, b, t1, t2):
    """the split as a coordinate between the walls a and b"""
    if rule == "A":
        return a + (b - a) * abs(t1) / (abs(t1) + abs(t2))
    if rule == "V1" and t1 * t2 > 0:
        return (a + b) / 2
    want = 0.0 if rule == "V1" else level(t1, t2)
    fa, fb = t1 - want, t2 - want
    if fa == 0 or fb == 0:
        return b if fb == 0 else a
    return brentq(lambda x: tau(x) - want, a, b, xtol=1e-15)


def flow(rule, tau, a, b, t1, t2, nu, ratio=False, weight=lambda x: np.ones_like(x)):
    """(velocity or rotation-rate difference between the walls, integral of the velocity over the gap, split)"""
    s, total, q = split(rule, tau, a, b, t1, t2), 0.0, 0.0
    U0 = 0.0
    for lo, hi, wall, tw in ((a, s, a, abs(t1)), (s, b, b, abs(t2))):
        x, w = nodes(lo, hi)
        if not len(x):
            continue
        d, t = np.abs(x - wall), tau(x)
        if tw == 0:
            S = t / nu
        else:
            l_ = length(d, d * np.sqrt(tw) / nu, np.abs(t) / tw, x / wall if ratio else 1.0)
            S = shear(t, nu, l_**2)
        S = S * weight(x)
        total += float(S @ w)
        q += float(S @ (w * (b - x)))                    # integral of U = int S (b - x) dx, wall a at rest
    return total, q, s


def plane(rule, t2, Re, check=True):
    """nu = 1/Re; passes the row guard with its outcome before anything is returned"""
    dU, q, s = flow(rule, lambda y: t2 + 1 - y, 0.0, 1.0, t2 + 1, t2, 1 / Re)
    if check:
        seen["points"] += 1
        try:
            if dU > 0:
                guard._compare("couette_poiseuille", dict(Re_d=dU * Re, G=1 / dU**2, Re_q=q * Re), "after")
            if t2 == 0:
                guard._compare("cp_stress_free_wall", dict(Re=float(np.hypot(dU * Re / 4, (q - dU / 2) * Re / 2))), "after")
        except G.NearRow:
            seen["dropped"] += 1
            return None
    return dU, q, s


print("1. PAPER, checked by algebra")
t1, t2, H, y = sp.symbols("tau1 tau2 H y", positive=True)
lin = lambda a, b, x: a + (b - a) * x / H
s_same = H * t1 / (t1 + t2)
print("  equal signs, linear stress: tau at A's split less 2 t1 t2/(t1 + t2):", sp.simplify(lin(t1, t2, s_same) - 2 * t1 * t2 / (t1 + t2)))
print("  opposite signs, linear stress: tau at A's split:", sp.simplify(lin(t1, -t2, s_same)))
print("  pure axial Couette annulus (tau r constant): B's split less the mid-gap radius:", end=" ")
ri, ro, r = sp.symbols("r_i r_o r", positive=True)
ti, to = 1 / ri, 1 / ro
print(sp.simplify(sp.solve(sp.Eq(1 / r, 2 * ti * to / (ti + to)), r)[0] - (ri + ro) / 2), "; A's split less it:", sp.factor(sp.simplify(ri + (ro - ri) * ti / (ti + to) - (ri + ro) / 2)))

print("\n2. PLANE GAP: velocity difference/sqrt(G H) on the two sides of tau_2 = 0, and A's slope there (difference over the step, below | above)")
print("   Re_G      V1: just below  just above     A: just below  just above     A's slope, step 1e-3        1e-5              1e-7")
RES = (320.0, 1500.0, 1.0e4, 1.0e5, 1.0e6)
for Re in RES:
    v = [plane(rule, t, Re) for rule in ("V1", "A") for t in (-1e-7, 1e-7)]
    m = {e: [plane("A", t, Re) for t in (-e, 0.0, e)] for e in (1e-3, 1e-5, 1e-7)}
    if any(q is None for q in v + [q for w in m.values() for q in w]):
        print(f"{Re:9.0f}   near a row: not used")
        continue
    slopes = "   ".join(f"{(w[1][0] - w[0][0]) / e:7.1f} | {(w[2][0] - w[1][0]) / e:7.1f}" for e, w in m.items())
    print(f"{Re:9.0f}   {v[0][0]:12.4f} {v[1][0]:11.4f}   {v[2][0]:12.4f} {v[3][0]:11.4f}     {slopes}")

print("\n3. PLANE GAP: is the velocity difference single-valued in tau_2 at fixed pressure gradient?  tau_2/(G H) from -0.5 (no difference) to 1000")
scan = np.r_[-0.5 + np.geomspace(1e-4, 0.4, 40), -np.geomspace(0.09, 1e-8, 60), 0.0, np.geomspace(1e-8, 1000, 160)]
for Re in RES:
    out = {}
    for rule in ("V1", "A"):
        v = [plane(rule, float(t), Re) for t in scan]
        keep = [(t, q[0]) for t, q in zip(scan, v) if q is not None]
        d = np.diff([q for _, q in keep])
        at = [keep[i + 1][0] for i in np.where(d < 0)[0]]
        out[rule] = "rises throughout" if not at else f"FALLS at {len(at)} steps, tau_2/(G H) {min(at):.2g} to {max(at):.2g}"
    print(f"  Re_G {Re:8.0f}:  V1 {out['V1']};  A {out['A']}")

print("\n4. PLANE GAP, flow rate and wall speed given: sign of the Jacobian d(dU, Q)/d(tau_1, tau_2) for A on a grid of tau_2/tau_1 and Re_1 = H sqrt(tau_1)/nu")
bad = total = 0
low = np.inf
for Re1 in (200.0, 1000.0, 1.0e4, 1.0e5):
    for ratio in np.r_[-0.97, -0.6, -0.3, -0.1, -0.03, -0.01, -0.001, 0.001, 0.01, 0.03, 0.1, 0.3, 0.6, 0.9]:
        def f(a, b):
            dU, q, _ = flow("A", lambda x: a + (b - a) * x, 0.0, 1.0, a, b, 1 / Re1)
            return np.array([dU, q])
        base = f(1.0, ratio)
        try:
            seen["points"] += 1
            if base[0] > 0:
                guard._compare("couette_poiseuille", dict(Re_d=base[0] * Re1, G=(1 - ratio) / base[0] ** 2, Re_q=base[1] * Re1), "after")
        except G.NearRow:
            seen["dropped"] += 1
            continue
        h = 1e-4 * min(1, abs(ratio) * 5)
        J = np.stack([(f(1 + h, ratio) - f(1 - h, ratio)) / (2 * h), (f(1.0, ratio + h) - f(1.0, ratio - h)) / (2 * h)], axis=1)
        det = np.linalg.det(J)
        total += 1
        bad += det >= 0
        low = min(low, abs(det) / (np.linalg.norm(J[:, 0]) * np.linalg.norm(J[:, 1])))
print(f"  {total} points: determinant negative at {total - bad}, not negative at {bad}; smallest |sine| between the two columns {low:.3f}")

print("\n5. THE PRICE: jump of the length at the split for equal signs, l(from wall 1)/l(from wall 2) without damping, and the change of velocity difference A against V1")
print("   tau_1/tau_2   V1     A      share of the gap owned by wall 2 (A)     dU(A)/dU(V1) - 1 at Re_G 1500, 1e4, 1e5")
for q in (1.0, 2.0, 5.0, 20.0, 100.0, 1000.0):
    v1 = ((1 + 1 / q) / 2) ** 0.639
    a = q * (2 / (1 + q)) ** 0.639
    line = []
    if q > 1:
        for Re in (1500.0, 1.0e4, 1.0e5):
            p = [plane(rule, 1 / (q - 1), Re) for rule in ("A", "V1")]
            line.append("near a row" if None in p else f"{100 * (p[0][0] / p[1][0] - 1):+.2f}%")
    else:
        line = ["0 (same split)"]
    print(f"   {q:9.0f}   {v1:5.2f}  {a:6.2f}   {100 / (1 + q):8.1f}%                              {'  '.join(line)}")

print("\n6. STRESS THAT ISN'T LINEAR: split as a share of the gap from the inner wall, opposite wall stresses, no velocity difference implied")
print("   annulus tau = -G r/2 + C/r; the zero of stress against A.  tau_i/|tau_o| = 1.2 taken for each radius ratio, for the geometry only")
for al in (0.05, 0.1, 0.35, 0.8):
    a, b = al / (1 - al), 1 / (1 - al)
    M = np.array([[-a / 2, 1 / a], [-b / 2, 1 / b]])
    g, c = np.linalg.solve(M, [1.2, -1.0])
    zero = np.sqrt(2 * c / g)
    print(f"   radius ratio {al:.2f}: zero at {zero - a:.3f}, A at {1.2 / 2.2:.3f}: stress there {-g * (a + 1.2 / 2.2) / 2 + c / (a + 1.2 / 2.2):+.3f} (inner wall +1.2)")
print("   curved channel tau = a + b/r^2, tau_i/|tau_o| = 0.8")
for R in (3.0, 8.0):
    a, b = R - 0.5, R + 0.5
    k0, k1 = np.linalg.solve([[1, 1 / a**2], [1, 1 / b**2]], [0.8, -1.0])
    print(f"   r_c/H {R:g}: zero at {np.sqrt(-k1 / k0) - a:.3f}, A at {0.8 / 1.8:.3f}")

print("\n7. ANNULUS AND CURVED CHANNEL through tau_o = 0 at FIXED pressure gradient, walls moving relative to each other (no such row);  Re = H sqrt(tau_i)/nu at tau_o = 0")
print("   velocity difference between the walls (curved: difference of rotation rate), in units of sqrt(tau_i) at tau_o = 0")
print("   case                     V1: below     above      A: below     above      B: below     above     rises with tau_o from -0.3 to 50:  V1  A  B")
for name, param in (("annulus", 0.1), ("annulus", 0.5), ("curved", 3.0), ("curved", 8.0)):
    a, b = (param / (1 - param), 1 / (1 - param)) if name == "annulus" else (param - 0.5, param + 0.5)
    # tau = -c0 r/2 + c1/r (annulus), c0 + c1/r^2 (curved); c0 is the pressure gradient, fixed so that tau_i = 1 where tau_o = 0
    M = np.array([[-a / 2, 1 / a], [-b / 2, 1 / b]] if name == "annulus" else [[1, 1 / a**2], [1, 1 / b**2]])
    c0 = np.linalg.solve(M, [1.0, 0.0])[0]
    for Re in (1000.0, 2.0e4):
        def run(rule, to):
            c1 = (to - M[1, 0] * c0) / M[1, 1]
            t_in = M[0, 0] * c0 + M[0, 1] * c1
            tau = (lambda x: -c0 * x / 2 + c1 / x) if name == "annulus" else (lambda x: c0 + c1 / x**2)
            seen["points"] += 1
            return flow(rule, tau, a, b, t_in, to, 1 / Re, ratio=name == "annulus", weight=(lambda x: 1 / x) if name == "curved" else (lambda x: np.ones_like(x)))[0]

        v = [run(rule, t) for rule in ("V1", "A", "B") for t in (-1e-8, 1e-8)]
        grid = np.r_[np.linspace(-0.3, -0.002, 40), np.geomspace(0.002, 50, 90)]
        rise = ["yes" if np.all(np.diff([run(rule, t) for t in grid]) > 0) else "NO" for rule in ("V1", "A", "B")]
        print(f"   {name} {param:<4g} Re {Re:7.0f}   " + "  ".join(f"{q:9.4f}" for q in v) + "      " + "  ".join(rise))

print("\n   PRESSURE-DRIVEN annulus, both walls at rest, off the rows: friction C_f = 2 tau/U_b^2 with A against version 1 (opposite signs, so B = V1)")
for al, Re in ((0.15, 400.0), (0.35, 400.0), (0.35, 3000.0)):
    a, b = al / (1 - al), 1 / (1 - al)
    res = {}
    for rule in ("V1", "A"):
        def at(zero):
            c = zero**2 / 2                                   # G = 1: tau = -r/2 + c/r
            tau = lambda x: -x / 2 + c / x
            return tau, float(tau(a)), float(tau(b))
        root = brentq(lambda z: flow(rule, *(lambda q: (q[0], a, b, q[1], q[2]))(at(z)), 1 / Re, ratio=True)[0], a + 0.02, b - 0.05, xtol=1e-12)
        tau, ti_, to_ = at(root)
        # U_b = 2/(b^2 - a^2) int U r dr = int S (b^2 - r^2)/(b^2 - a^2) dr
        ub = flow(rule, tau, a, b, ti_, to_, 1 / Re, ratio=True, weight=lambda x: (b**2 - x**2) / (b**2 - a**2))[0]
        res[rule] = (ub * Re, 2 * ti_ / ub**2, -2 * to_ / ub**2)
        guard._compare("annulus", dict(alpha=al, R_b=ub * Re), "after")
        seen["points"] += 1
    print(f"   radius ratio {al}, H sqrt(GH)/nu {Re:.0f}: R_b {res['V1'][0]:.0f} and {res['A'][0]:.0f};  inner {100 * (res['A'][1] / res['V1'][1] - 1):+.1f}%, outer {100 * (res['A'][2] / res['V1'][2] - 1):+.1f}% at the same pressure gradient")

print("\n8. WHERE B BREAKS: annulus with a pressure gradient against the wall motion, both walls' stresses equal: the stress has its smallest size inside, B's level is met only at the walls")
for to in (0.999, 1.001):
    a, b = 0.5 / 0.5, 1 / 0.5
    c0, c1 = np.linalg.solve([[-a / 2, 1 / a], [-b / 2, 1 / b]], [1.0, to])
    tau = lambda x: -c0 * x / 2 + c1 / x
    print(f"   tau_o/tau_i {to}: B's split at {split('B', tau, a, b, 1.0, to) - a:.3f} of the gap, A's at {split('A', tau, a, b, 1.0, to) - a:.3f}")
print(f"\nPoints: {seen['points']}; within 2% of a row and dropped unseen: {seen['dropped']}")
