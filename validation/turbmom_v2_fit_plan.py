"""Algebra and row counts behind reports/turbmom_ops/b1d/version2_fit_plan.md.  No profile is solved, no constant fitted, no data or target read: only published
constants and the inputs of the frozen rows (through tools/b1d_row_guard.py, which says nothing of the closed flow)."""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import fsolve

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_row_guard as G  # noqa: E402

CMU = 0.09
# pressure term for b = a/2 (T-ID's form): -(g1 eps + g1s P) b + c2 eps (bb)' + k[(0.8 - g3s |b|) S + g4 (bS + Sb)' + g5 (bW^T + W b^T)]
SETS = {"LRR (near wall)": dict(g1=3.60, g1s=0, c2=0, g3s=0, g4=2 * (18 * .52 + 12) / 22, g5=2 * (20 - 14 * .52) / 22),
        "SSG (outer)": dict(g1=3.40, g1s=1.80, c2=4.2, g3s=1.30, g4=1.25, g5=0.40),
        "SSG without its quadratic term": dict(g1=3.40, g1s=1.80, c2=0, g3s=1.30, g4=1.25, g5=0.40)}
WALL, OUTER = dict(alpha=.5556, beta=.075, sigma=.5), dict(alpha=.44, beta=.0828, sigma=.856)


def shear_state(g, ratio):
    """b11, b22, b12 and x = S k/eps of steady plain shear at P/eps = ratio (transport of b absent)"""
    def eq(v):
        b11, b22, b12, x = v
        b33, size = -b11 - b22, np.sqrt(b11**2 + b22**2 + (b11 + b22) ** 2 + 2 * b12**2)
        slow, s = -(g["g1"] + g["g1s"] * ratio), x / 2
        bb = np.array([b11**2 + b12**2, b22**2 + b12**2, b33**2, b12 * (b11 + b22)])
        tr = bb[:3].sum() / 3
        p11 = slow * b11 + g["c2"] * (bb[0] - tr) + g["g4"] * (2 * b12 * s - 4 * b12 * s / 3) + g["g5"] * 2 * b12 * s
        p22 = slow * b22 + g["c2"] * (bb[1] - tr) + g["g4"] * (2 * b12 * s - 4 * b12 * s / 3) - g["g5"] * 2 * b12 * s
        p12 = slow * b12 + g["c2"] * bb[3] + (0.8 - g["g3s"] * size) * s + g["g4"] * s * (b11 + b22) + g["g5"] * s * (b22 - b11)
        grow = ratio - 1                                               # d(k)/dt over eps
        return [-4 * b12 * x + p11 - 2 / 3 - (2 * b11 + 2 / 3) * grow, p22 - 2 / 3 - (2 * b22 + 2 / 3) * grow,
                -(2 * b22 + 2 / 3) * x + p12 - 2 * b12 * grow, -2 * b12 * x - ratio]
    v, info, ok, _ = fsolve(eq, [0.2, -0.13, -0.155, 3 * ratio], full_output=True, xtol=1e-13)
    assert ok == 1 and max(map(abs, eq(v))) < 1e-9
    return v


def kappa(c, scale):
    """constant-stress log layer: beta - alpha C_mu = sigma C_mu^2 kappa^2 / c^3, with c = -uv/k at P = eps"""
    return np.sqrt((scale["beta"] - scale["alpha"] * CMU) * c**3 / (scale["sigma"] * CMU**2))


print("1. What follows from the constants alone (published values)")
for name, g in SETS.items():
    b = shear_state(g, 1.0)
    c = -2 * b[2]
    print(f"  {name:31s} log layer: -uv/k {c:.3f}, vv/k {2 * b[1] + 2 / 3:.3f};  kappa with the near-wall scale constants {kappa(c, WALL):.4f}, with the outer ones {kappa(c, OUTER):.4f}")
print("  The published model couples LRR with the first and SSG with the second scale equation.")
for name, s in (("near wall", WALL), ("outer", OUTER)):
    print(f"  {name:10s} decay exponent n = C_mu/beta = {CMU / s['beta']:.3f};  P/eps of steady growing shear = beta/(alpha C_mu) = {s['beta'] / (s['alpha'] * CMU):.3f}")

print("\n2. C_mu isn't a constant of its own: scale omega by C_mu, and only alpha, beta/C_mu, sigma C_mu, D and the blending's numbers are left")
rng = np.random.default_rng(1)
k, w, P, dif = rng.uniform(1, 2, 4)
f = 1.7
one = WALL["alpha"] * w * P / k - WALL["beta"] * w**2 + WALL["sigma"] * k / w * dif
w2 = w / f                                                             # C_mu -> f C_mu, omega -> omega/f, beta -> f beta, sigma -> sigma/f
two = WALL["alpha"] * w2 * P / k - f * WALL["beta"] * w2**2 + WALL["sigma"] / f * k / w2 * (dif / f)
print(f"  omega equation times f, new minus old: {two * f - one:.1e}")

print("\n3. Changing only the pressure constants moves the log slope.  kappa is proportional to (-uv/k)^1.5:")
for d in (-0.02, -0.01, 0.01, 0.02):
    c0 = -2 * shear_state(SETS["LRR (near wall)"], 1.0)[2]
    print(f"  -uv/k {c0 + d:.3f}: kappa {kappa(c0 + d, WALL):.4f} ({100 * ((1 + d / c0) ** 1.5 - 1):+.1f}%)", end=";")
print("\n  One pressure set for every flow: alpha_wall that gives kappa, and sigma_outer that gives the outer set the same kappa (alpha_outer from P/eps of growing shear)")
print("  -uv/k   kappa   alpha_wall (sigma 0.5)   P/eps  alpha_outer  sigma_outer")
for c in (0.28, 0.30, 0.32):
    for kap in (0.39, 0.41):
        aw = (WALL["beta"] - WALL["sigma"] * CMU**2 * kap**2 / c**3) / CMU
        for ratio in (1.5, 1.8, 2.09):
            ao = OUTER["beta"] / (ratio * CMU)
            print(f"  {c:.2f}    {kap:.2f}    {aw:.4f}                   {ratio:.2f}   {ao:.4f}       {(OUTER['beta'] - ao * CMU) * c**3 / (kap**2 * CMU**2):.3f}")

print("\n4. Rows on calibration flows and their twins for this law (an open channel is half a channel)")
rows = G.read_rows()
fit = [r for r in rows if r[1] in ("channel", "pipe")]
twins = [r for r in rows if r[1] not in ("channel", "pipe", G.CLOSED) and any(p in ("plane", "pipe") for p, _ in r[2])]
print("  cases by flow (frozen inputs):", dict(sorted(Counter(r[1] for r in rows).items())))
print("  on the calibration flows:", dict(Counter(r[1] for r in fit)), " same equations:", dict(Counter(r[1] for r in twins)), [f"{f} row {i}" for i, f, _ in twins if f != "open_channel"])

print("\n5. Off-row points for the comparison with the published model, against all rows (inputs only)")
guard = G.RowGuard("fit plan")
for problem, inputs in (("couette", dict(Re_c=7000.0)), ("rotating_channel", dict(Re_b=15000.0, Ro=0.3)), ("rotating_channel", dict(Re_b=15000.0, Ro=1.0)),
                        ("rotating_pipe", dict(Re_b=60000.0, N=0.5)), ("rotating_pipe", dict(Re_b=60000.0, N=1.0)), ("curved_channel", dict(Re_b=40000.0, R=8.0)),
                        ("annulus", dict(alpha=0.35, R_b=12000.0))):
    guard._compare(problem, inputs, "before")
