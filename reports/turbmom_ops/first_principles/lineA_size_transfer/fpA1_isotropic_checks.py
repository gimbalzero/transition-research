"""fpA1: isotropic self-checks of the triad pair-exchange kernel, as frozen in LOOPA1_FREEZE.md (453e004).
No shear-flow number is used. Sandbox line A, screen-grade. Exits non-zero if a frozen self-check FAILS."""
import sys
import numpy as np
from la_kernel import ThetaLRA, ThetaEDQNM, a_coef, catalyst_nodes, kernel_density, flux_integrals

ok = True


def report(name, good, text):
    global ok
    ok &= bool(good)
    print(f"{name}: {text}: {'PASS' if good else 'FAIL'}", flush=True)


# S1: tensor contractions of the LRA energy equation against 2 k p (x y + z^3)
rng = np.random.default_rng(0)
I3 = np.eye(3)


def P2(k):
    return I3 - np.outer(k, k) / (k @ k)


def P3(k):
    P = P2(k)
    return np.einsum("a,ib->iab", k, P) + np.einsum("b,ia->iab", k, P)


worst = 0.0
for _ in range(200):
    p = rng.normal(size=3) * np.exp(rng.normal())
    q = rng.normal(size=3) * np.exp(rng.normal())
    k = p + q
    kk, pp, qq = (np.linalg.norm(v) for v in (k, p, q))
    Lg = np.einsum("iab,ade,bd,ie->", P3(k), P3(p), P2(q), P2(k))
    Lg2 = np.einsum("iab,ade,bd,ie->", P3(k), P3(q), P2(p), P2(k))
    Gg = np.einsum("iab,icd,ac,bd->", P3(k), P3(k), P2(p), P2(q))
    t1 = 2 * kk * pp * a_coef(kk, pp, qq)
    t2 = 2 * kk * qq * a_coef(kk, qq, pp)
    sc = abs(t1) + abs(t2) + kk * (pp + qq)
    worst = max(worst, abs(Lg - t1) / sc, abs(Lg2 - t2) / sc, abs(Gg - t1 - t2) / sc)
report("S1 isotropic reduction of eq. (19)", worst < 1e-10, f"worst relative error {worst:.1e} over 200 triangles")

# S2: integrator on EDQNM
resE = {}
for ns, ng in ((1201, 48), (2401, 96)):
    J = flux_integrals(ThetaEDQNM(1.0), ns, ng)
    resE[ns] = (J["Jp"] - J["Jm"]) / (0.218 * np.sqrt(0.75))
report("S2 EDQNM, lam = 0.218 K_o^1.5", abs(resE[1201] - 1) < 0.03, f"net flux/eps = {resE[1201]:.4f} (refined {resE[2401]:.4f})")
print(f"   implied EDQNM constant from this integrator: lam / K_o^1.5 = {0.218 * resE[2401]:.4f}")

# S3 and S5: LRA
th = ThetaLRA()
th2 = ThetaLRA(ns=9601, nx=4800, ntab=321)
J1 = flux_integrals(th, 1201, 48)
J2 = flux_integrals(th2, 2401, 96)
Ko = {}
for c in (1, 2):
    Ko[c] = (np.sqrt(c) / (J1["Jp"] - J1["Jm"]))**(2 / 3)
    Kof = (np.sqrt(c) / (J2["Jp"] - J2["Jm"]))**(2 / 3)
    print(f"   LRA with response-kernel factor c = {c}: K_o = {Ko[c]:.4f} (all grids doubled {Kof:.4f}), "
          f"integral time of g = {th.Ihat / np.sqrt(c * Ko[c]):.4f}")
    if c == 1:
        conv = abs(Kof / Ko[c] - 1)
hit = [c for c in (1, 2) if abs(Ko[c] / 1.72 - 1) < 0.02]
report("S3 exactly one c returns K_o = 1.72 within 2%", len(hit) == 1, f"c in {hit}")
report("S5 convergence of K_o", conv < 0.005, f"change on doubling every grid {conv:.2e}")
c = hit[0] if len(hit) == 1 else 2
KO = 1.72
sc = np.sqrt(c * KO)

# S4: g against the figure readings of LOOP9
fig = {0.52: 0.817, 1.02: 0.513, 1.52: 0.273, 2.02: 0.132}
gv = {x: float(np.interp(sc * x, th.s, th.g)) for x in fig}
report(f"S4 g (c = {c}, K_o = 1.72) against the figure", all(abs(gv[x] - fig[x]) < 0.02 for x in fig),
       "g = " + ", ".join(f"{gv[x]:.3f} ({fig[x]:.3f})" for x in fig))
print(f"   integral time I = {th.Ihat / sc:.4f} (LOOP9 values: 1.187 for c = 2, 1.679 for c = 1)")

# reported, not scored
print("\nReported, not scored (K_o = 1.72, selected c):")
Fp, Fm = KO**2 * J1["Jp"] / sc, KO**2 * J1["Jm"] / sc
Fpn, Fmn = KO**2 * J1["Jp_neg"] / sc, KO**2 * J1["Jm_neg"] / sc
print(f"gross upward flux F+ = {Fp:.3f} eps, gross downward flux F- = {Fm:.3f} eps, net {Fp - Fm:.3f} eps; "
      f"backward share of the gross exchange {Fm / (Fp + Fm):.3f}")
print(f"part carried by triangles with a < 0: {Fpn:+.3f} of F+, {Fmn:+.3f} of F-")
S, C, w = catalyst_nodes(1201, 48)
d, rho, a = kernel_density(th, S, C)
d = d * KO / sc
lr = np.log(rho)
beta = np.arccos(np.clip((rho * rho + 1 - S * S) / (2 * rho), -1, 1))
print("lower cut chi on the catalyst size s: net loss rate eta0 = int W, gross positive and negative parts, and the "
      "part of the net flux carried by s < chi")
for chi in (0.5, 0.25, 0.125, 0.0625, 0.03125, 0.01):
    m = S >= chi
    e0 = np.sum((w * d)[m])
    fl = KO * np.sum((w * d * lr)[~m])
    print(f"   chi = {chi:7.5f}: eta0 = {e0:7.3f} (+{np.sum((w * d)[m & (d > 0)]):7.3f} {np.sum((w * d)[m & (d < 0)]):+7.3f}), "
          f"eta0 chi^(2/3) = {e0 * chi**(2 / 3):.3f}, flux from s < chi = {fl:.4f} eps")
m = S >= 0.25
wt = (w * d)[m]
print(f"for s >= 0.25: mean jump <ln rho> = {np.sum(wt * lr[m]) / np.sum(wt):+.3f}, rms {np.sqrt(np.sum(wt * lr[m]**2) / np.sum(wt)):.3f}; "
      f"share of the rate with |ln rho| < 0.5: {np.sum(wt[np.abs(lr[m]) < 0.5]) / np.sum(wt):.3f}; "
      f"share landing at larger size (rho < 1): {np.sum(wt[lr[m] < 0]) / np.sum(wt):.3f}; "
      f"share within 45 degrees of the parent direction (or its opposite): {np.sum(wt[np.abs(np.cos(beta[m])) > np.cos(np.pi / 4)]) / np.sum(wt):.3f}")
print("marginal rate per unit ln(rho) (s >= 0.0625), signed:")
edges = np.log(np.array([1 / 16, 1 / 8, 1 / 4, 1 / 2, 1 / 1.4142, 1 / 1.1892, 1.0, 1.1892, 1.4142, 2, 4, 8, 16, 64, 1e4]))
m = S >= 0.0625
for lo, hi in zip(edges[:-1], edges[1:]):
    sel = m & (lr >= lo) & (lr < hi)
    print(f"   rho in [{np.exp(lo):7.3f}, {np.exp(hi):8.3f}): rate {np.sum((w * d)[sel]):+8.4f}  (per unit ln rho {np.sum((w * d)[sel]) / (hi - lo):+8.4f})")
print("largest catalysts: net loss rate from s > 8, 32, 128:", ", ".join(f"{np.sum((w * d)[S > v]):+.4f}" for v in (8, 32, 128)))
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
