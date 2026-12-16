"""D76 check script: a zero-constant APG outer factor for the Principle (paper only).

No solver is run. No held-out data are read. Two parts:

Part 1 (exact, sympy): the algebra of section 3 of D76 in reports/turbmom_derivations.md.
  E0  wherever tau_hat >= 1, the wall argument y tau_hat^p is >= the edge harmonic H(y, Y - y), so the
      Principle's boundary-layer length is kappa D H(y, Y - y): purely geometric under APG.
  E1  each member of the class is exactly 1 when the owned region's peak stress is at its wall
      (Phi_M, Phi_W) or when there is no adverse gradient (b_p infinite).
  E2  separation limit tau_w -> 0 at a fixed outer stress: Phi_M -> 0, so in local equilibrium the
      outer velocity drop diverges; Phi_W stays in [1 - 1/c, 1].
  E3  near-wall limit of the b_p member: H(y, y + tau_w/p') -> y/2 for y >> tau_w/p' (log layer halved).

Part 2 (SEEN screen, not evidence): the members that survive Part 1 against the committed high-Re
wall-target log (validation/turbmom_highre_wall_targets.log), which every APG derivation since D41 has seen.
It reads only that committed log (Rkein & Laval 2023 rows and the ZPG DNS/LES rows), never a data file.
"""
from pathlib import Path
import re

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
KAPPA, P, C = 0.401, 0.639, 1.118

print("D76: zero-constant APG outer factor class (paper only; no solver; no held-out data)")
print()
print("Part 1: exact algebra")

y, Y, t, p, tw, tm, ym, pp, c = sp.symbols("y Y tau_hat p tau_w tau_max y_m pprime c", positive=True)
H = y * (Y - y) / Y

# E0: y tau^p - H = y (tau^p - 1 + y/Y); with tau >= 1 and p > 0, tau^p >= 1, so the difference is >= y^2/Y > 0
diff = sp.simplify(y * t**p - H - y * (t**p - 1 + y / Y))
print(f"E0  y*tau^p - H(y,Y-y) - y*(tau^p - 1 + y/Y) = {diff}")
print(f"E0  at tau_hat = 1 the difference is y^2/Y: {sp.simplify((y * t**p - H).subs(t, 1) - y**2 / Y)}")

# E1: identities
phi_M = (tw / tm) ** p
phi_W = (Y - ym) / Y
print(f"E1  Phi_M(tau_max = tau_w) - 1 = {sp.simplify(phi_M.subs(tm, tw) - 1)}")
print(f"E1  Phi_W(y_m = 0) - 1 = {sp.simplify(phi_W.subs(ym, 0) - 1)}")
print(f"E1  Phi_W(Y = oo, no edge) = {sp.limit(phi_W, Y, sp.oo)}")
H3 = 1 / (1 / y + 1 / (Y - y) + pp / t)
print(f"E1  H3(p' = 0) - H(y,Y-y) = {sp.simplify(H3.subs(pp, 0) - H)}")

# E2: separation limit
print(f"E2  lim tau_w->0 Phi_M = {sp.limit(phi_M, tw, 0)}")
# local equilibrium outer drop: dU = int sqrt(tau)/(kappa Phi H) dy over a fixed band; with Phi = Phi_M it scales as 1/Phi_M
scale = 1 / phi_M
print(f"E2  lim tau_w->0 (outer drop / drop at Phi = 1) = lim (tau_max/tau_w)^p = {sp.limit(scale, tw, 0)}")
# Phi_W bound: y_m <= delta99 = Y/c
lo = sp.simplify(phi_W.subs(ym, Y / c))
print(f"E2  Phi_W at y_m = delta99 = Y/c: {lo}; with c = {C}: {float(lo.subs(c, C)):.4f}")

# E3: b_p near the wall, tau = tau_w + p' y
a = tw / pp
Hn = y * (y + a) / (2 * y + a)
print(f"E3  lim y/a->oo H(y, y + tau_w/p')/y = {sp.limit(Hn / y, y, sp.oo)}")
print(f"E3  residual lim H(y, y + tau_w/p')/y - 1/2 = {sp.limit(Hn / y, y, sp.oo) - sp.Rational(1, 2)}")
print(f"E3  H(y, y + tau_w/p')/y at y = a: {sp.simplify((Hn / y).subs(y, a))}")

# E4: placement. Phi on the whole edge harmonic rescales the log layer (E0 makes H bind at the wall under APG);
# Phi on the edge distance b+ alone leaves l/(kappa y) -> 1 as y -> 0.
f = sp.symbols("Phi", positive=True)
uni = f * H
bpl = y * f * (Y - y) / (y + f * (Y - y))
print(f"E4  lim y->0 Phi*H(y,Y-y)/y = {sp.limit(uni / y, y, 0)}")
print(f"E4  residual lim y->0 Phi*H(y,Y-y)/y - Phi = {sp.simplify(sp.limit(uni / y, y, 0) - f)}")
print(f"E4  lim y->0 H(y, Phi*(Y-y))/y = {sp.limit(bpl / y, y, 0)}")
print(f"E4  residual lim y->0 H(y, Phi*(Y-y))/y - 1 = {sp.limit(bpl / y, y, 0) - 1}")
print(f"E4  d/dy [H(y, Phi*(Y-y))/y] at y = 0: {sp.simplify(sp.diff(bpl / y, y).subs(y, 0))}")
print(f"E4  H(y, Phi*(Y-y)) at Phi = 1 minus H(y, Y-y): {sp.simplify(bpl.subs(f, 1) - H)}")
print(f"E4  b+ = oo (no edge): lim H(y, Phi*b)/y as b->oo = {sp.limit(y * f * Y / (y + f * Y) / y, Y, sp.oo)}")
print(f"E4  residual no-edge lim H(y, Phi*b)/y - 1 = {sp.limit(y * f * Y / (y + f * Y) / y, Y, sp.oo) - 1}")

print()
print("Part 2: SEEN screen on the committed high-Re log (data reading; not evidence for any law)")
log = (ROOT / "validation" / "turbmom_highre_wall_targets.log").read_text().splitlines()
num = r"([-+]?\d+\.?\d*)"
zpg, rk = [], []
for line in log:
    m = re.match(r"(SJM Re_theta \d+|EOS LES Re_theta \d+)\s+" + r"\s+".join([num] * 13), line)
    if m:
        v = [float(m.group(i)) for i in range(2, 15)]
        zpg.append((m.group(1), v[0], v[4], v[6], v[8]))
    m = re.match(r"RL APG Re_theta (\d+) \(x (\d+)\)\s+" + r"\s+".join([num] * 13), line)
    if m:
        v = [float(m.group(i)) for i in range(3, 16)]
        rk.append(dict(x=int(m.group(2)), Ret=v[0], beta=v[1], pk=v[2], eta=v[3], l3=v[4], l5=v[6], l7=v[8]))
ref = [sum(z[k] for z in zpg) / len(zpg) for k in (2, 3, 4)]
spr = [max(z[k] for z in zpg) - min(z[k] for z in zpg) for k in (2, 3, 4)]
print(f"ZPG reference (SJM + EOS, n = {len(zpg)}, Re_tau {min(z[1] for z in zpg):.0f}-{max(z[1] for z in zpg):.0f}): "
      f"l/d99 at eta .3/.5/.7 = {ref[0]:.4f}/{ref[1]:.4f}/{ref[2]:.4f}; range {spr[0]:.4f}/{spr[1]:.4f}/{spr[2]:.4f}")
print("branch: rising if x < 300 (beta history peak 3.22 at x 300 in the same log), falling otherwise")
print("R(eta) = l_APG/l_ZPG,ref; Phi_W = 1 - eta_pk/c (eta_pk: peak of -uv+, Reynolds part); Phi_M = pk^-p")
print("G(eta) = H(y, Phi_W (Y - y))/H(y, Y - y) at y/Y = eta/c: the edge-distance placement (E4)")
print(f"{'x':>4} {'branch':>7} {'beta':>5} {'eta_pk':>6} {'R.3':>6} {'R.5':>6} {'R.7':>6} {'Phi_W':>6} {'Phi_M':>6}"
      f" {'G.3':>6} {'G.5':>6} {'G.7':>6} {'R.3-G':>6} {'R.5-G':>6} {'R.7-G':>6}")


def G(eta, phi):
    z = eta / C
    return (phi * (1 - z) / (z + phi * (1 - z))) / (1 - z)


cnt = {k: dict(rising=[0, 0], falling=[0, 0]) for k in ("base", "uniform", "edge")}
for s in rk:
    br = "rising" if s["x"] < 300 else "falling"
    R = [s["l3"] / ref[0], s["l5"] / ref[1], s["l7"] / ref[2]]
    fw = 1 - s["eta"] / C
    fm = s["pk"] ** (-P)
    g = [G(e, fw) for e in (0.3, 0.5, 0.7)]
    if s["beta"] >= 2.5:
        for k, mod in (("base", [1, 1, 1]), ("uniform", [fw] * 3), ("edge", g)):
            cnt[k][br][0] += 1
            cnt[k][br][1] += int(all(abs(R[i] - mod[i]) <= 0.10 for i in (0, 1, 2)))
    print(f"{s['x']:4d} {br:>7} {s['beta']:5.2f} {s['eta']:6.3f} {R[0]:6.3f} {R[1]:6.3f} {R[2]:6.3f} {fw:6.3f} {fm:6.3f}"
          f" {g[0]:6.3f} {g[1]:6.3f} {g[2]:6.3f} {R[0] - g[0]:+6.3f} {R[1] - g[1]:+6.3f} {R[2] - g[2]:+6.3f}")
for k, lab in (("base", "Phi = 1 (the Principle)"), ("uniform", "Phi_W on H (rejected by E4)"),
               ("edge", "Phi_W on b+ (the D76 member)")):
    for br, (n, m) in cnt[k].items():
        print(f"within 0.10 of R at eta .3, .5 and .7, beta >= 2.5, {br:>7}: {m} of {n}  [{lab}]")
print("Phi_M (p = 0.639): R.5 - Phi_M > 0.10 at "
      f"{sum(1 for s in rk if s['beta'] >= 2.5 and s['l5'] / ref[1] - s['pk'] ** (-P) > 0.10)} of "
      f"{sum(1 for s in rk if s['beta'] >= 2.5)} stations with beta >= 2.5")

print()
print("Part 3 (rev 1, adverse-gradient gate): exact near-wall expansion and the bar's APG edge velocity")
# Near the wall: U = a(x) y + b(x) y^2 + O(y^3), with nu*2b = p' (no slip); V from continuity.
x_, yy, nu_, pp_ = sp.symbols("x y nu pprime", positive=True)
af = sp.Function("a")(x_)
U = af * yy + pp_ / (2 * nu_) * yy**2
V = -sp.integrate(sp.diff(U, x_), (yy, 0, yy))
adv = sp.expand(U * sp.diff(U, x_) + V * sp.diff(U, yy))
lead = sp.series(adv, yy, 0, 3).removeO()
print(f"E5  advection to O(y^2) minus a*a_x*y^2/2 = {sp.simplify(lead - af * sp.diff(af, x_) * yy**2 / 2)}")
k = sp.symbols("k", positive=True)          # k = -a*a_x/2 > 0 when the wall shear falls along x
ystar = sp.sqrt(pp_ / k)
print(f"E5  d tau/dy = p' - k y^2 vanishes at y* = sqrt(p'/k): residual {sp.simplify(pp_ - k * ystar**2)}")
print(f"E5  lim p'->0+ y* = {sp.limit(ystar, pp_, 0, '+')}")
import numpy as np
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    x, ue = d["x"], d["Ue"]
    j = int(np.argmin(np.abs(x[d["idx"]] - 347.0))); x0 = float(x[int(d["idx"][j])])
    m = (x >= x0 - 1e-9) & (x <= 2300 + 1e-9)
    du = np.diff(ue[m])
    print(f"E6  Bobke {case}: x {x0:.1f}-2300, {int(m.sum())} table points, steps with dU_e >= 0: {int((du >= 0).sum())}")
