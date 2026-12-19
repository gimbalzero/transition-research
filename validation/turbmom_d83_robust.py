"""D83 decisive computation (frozen in D83 section 5; run only after the judge's DERIVATION pass).
reports/turbmom_derivations.md, D83.

kappa_S: the least log-layer kappa for which a diagonal multiplier lam = (lam1, lam2, lam3), common to every wavenumber
of the grid and admissible under the pressure projection (E83.5), certifies robust stability against every feedback
obeying the three componentwise lossless constraints (E83.1). By E83.4 the certificate is frequency-free and by E83.6
kappa^2 * (weighted P/D) is kappa-free, so kappa_S^2 = min over admissible lam of max over k of Phi_lam(k).

Parts:
  F  admissible multipliers at each k (null space of T(k)) and on the grids K1 and K0
  S  kappa_S on K1 (the frozen criterion) for L_ev0 and L_ev1, three grids; bisection cross-check at explicit kappa
  K0 diagnostic: the streamwise-constant class alone (not the criterion), Phi(lam1, 1, 1) / (lam1^(1/2) Phi(1,1,1))
  verdict against the kill rule (kappa_S outside [0.30, 0.50] for both operators)
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_d83_common as C83  # noqa: E402

K1 = (0.0, 0.1, 0.3, 1.0)          # alpha/beta, beta = 1 (scale-free, D78 E-d)
GRIDS = ((80, 200.0), (120, 400.0), (160, 800.0))
RTOL = 1e-8

print("D83: robust (componentwise-lossless) marginality of the log layer\n")

# ---------------------------------------------------------------------------------------------------------------
print("Part F: admissible diagonal multipliers (pressure, E83.5); N 120 H 400")
Ts = {}
for a, b in [(a, 1.0) for a in K1] + [(1.0, 0.0)]:
    S = C83.setup(a, b, N=120, H=400.0)
    T = C83.feasibility_matrix(S)
    svn, nul = C83.null_multipliers(T, RTOL)
    Ts[(a, b)] = T
    vecs = "; ".join("(" + ", ".join(f"{v / n[np.argmax(np.abs(n))]:+.6f}" for v in n) + ")" for n in nul)
    print(f"  alpha {a:.1f} beta {b:.1f}: singular values / max = " + " ".join(f"{v:.2e}" if v >= 1e-10 else "<1e-10" for v in svn)
          + f"; admissible dimension {len(nul)}: {vecs}")
for lab, keys in (("K1", [(a, 1.0) for a in K1]), ("K0", [(0.0, 1.0)])):
    svn, nul = C83.null_multipliers(np.vstack([Ts[k] for k in keys]), RTOL)
    vecs = "; ".join("(" + ", ".join(f"{v / n[np.argmax(np.abs(n))]:+.6f}" for v in n) + ")" for n in nul)
    print(f"  grid {lab}: admissible dimension {len(nul)}: {vecs}")
svn, nulK1 = C83.null_multipliers(np.vstack([Ts[(a, 1.0)] for a in K1]), RTOL)
e83_5 = len(nulK1) == 1 and np.allclose(np.abs(nulK1[0]) / np.max(np.abs(nulK1[0])), 1.0, atol=1e-6)
print(f"  E83.5 (admissible set on K1 is the ray lam1 = lam2 = lam3): {'HOLDS' if e83_5 else 'FALSIFIED'}\n")
if not e83_5:   # stop rule (D83 section 5, judge fix 4): the fallback is not used without a new judge pass
    print("STOP: Part F FALSIFIED; the run stops and D83 returns to the judge")
    sys.exit(0)

# ---------------------------------------------------------------------------------------------------------------
print("Part S: kappa_S on K1 (frozen criterion)")
kS = {}
for op in ("ev0", "ev1"):
    print(f"operator {op}")
    for N, H in GRIDS:
        Ss = [C83.setup(a, 1.0, N=N, H=H, op=op) for a in K1]
        if e83_5:
            lam = (1.0, 1.0, 1.0)
            phis = [C83.ratio(S, lam) for S in Ss]
            phimax = max(phis)
            how = "admissible set = (1, 1, 1)"
        else:   # frozen fallback (section 5, item M): search the admissible subspace, lam_i > 0
            basis = nulK1

            def obj(c):
                lam = c @ basis
                if np.any(lam <= 0):
                    return 1e6
                return max(C83.ratio(S, lam) for S in Ss)
            c0 = np.linalg.lstsq(basis.T, np.ones(3), rcond=None)[0]
            best = minimize(obj, c0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-7, maxiter=400))
            rng = np.random.default_rng(0)
            for _ in range(8):
                r = minimize(obj, c0 * np.exp(rng.normal(0, 0.5, len(c0))), method="Nelder-Mead",
                             options=dict(xatol=1e-5, fatol=1e-7, maxiter=400))
                best = r if r.fun < best.fun else best
            lam = best.x @ basis
            phis = [C83.ratio(S, lam) for S in Ss]
            phimax = max(phis)
            how = "fallback search, lam = (" + ", ".join(f"{v:.4f}" for v in lam / lam[1]) + ")"
        print(f"  N {N:3d} H {H:5.0f}: Phi_lam at alpha/beta 0, 0.1, 0.3, 1.0 = " + " ".join(f"{v:.6f}" for v in phis)
              + f"; kappa_S = {np.sqrt(phimax):.4f} ({how})")
        if (N, H) == (120, 400.0):
            kS[op] = np.sqrt(phimax)
            lam_used = lam
    # bisection cross-check at explicit kappa (operators rebuilt with U' = 1/(kappa y), nu_T = kappa y)
    lo, hi = 0.1, 1.5
    while hi - lo > 1e-5:
        mid = 0.5 * (lo + hi)
        cert = max(C83.ratio(C83.setup(a, 1.0, kappa=mid, N=120, H=400.0, op=op), lam_used) for a in K1) < 1.0
        lo, hi = (lo, mid) if cert else (mid, hi)
    print(f"  bisection on kappa (certificate: weighted P/D < 1 at every k of K1), N 120 H 400: kappa_S = "
          f"{0.5 * (lo + hi):.4f}\n")

# ---------------------------------------------------------------------------------------------------------------
print("Part K0 (diagnostic, not the criterion): streamwise-constant class alone, lam = (lam1, 1, 1), N 120 H 400")
for op in ("ev0", "ev1"):
    S = C83.setup(0.0, 1.0, N=120, H=400.0, op=op)
    p1 = C83.ratio(S, (1.0, 1.0, 1.0))
    # The identity is exact; its evaluation error is rounding in eigh(P, D_lam), whose first-order bound is
    # eps * cond(D_lam) (1e-6 * cond at lam1 = 1e-6). A fixed threshold (1e-6, before 2026-12-19) flipped between
    # AVX-512 and AVX2 machines (reports/turbmom_ops/nightly_drift.md, P2); the test is now against that bound.
    devs, rel = [], []
    for l1 in (1e-6, 1e-4, 1e-2, 1.0, 10.0):
        devs.append(C83.ratio(S, (l1, 1.0, 1.0)) / (np.sqrt(l1) * p1) - 1)
        rel.append(abs(devs[-1]) / (np.finfo(float).eps * np.linalg.cond(sum(l * D for l, D in zip((l1, 1.0, 1.0), S["Diss"])))))
    print(f"  {op}: Phi(lam1)/(lam1^(1/2) Phi(1)) - 1 at lam1 1e-6, 1e-4, 1e-2, 1, 10: "
          + f"largest |dev| {max(abs(d) for d in devs):.1e}, largest |dev| / (eps cond D_lam) {max(rel):.3f}; "
          + f"within the rounding bound: {max(rel) <= 1.0}"
          + f"; certificate exists for kappa > (lam1^(1/2) Phi(1))^(1/2), e.g. lam1 1e-6: kappa > "
          f"{np.sqrt(1e-3 * p1):.4f}")
print()

# ---------------------------------------------------------------------------------------------------------------
inside = {op: 0.30 <= kS[op] <= 0.50 for op in kS}
print(f"kappa_S (K1, N 120 H 400): L_ev0 {kS['ev0']:.4f}, L_ev1 {kS['ev1']:.4f}")
print("verdict: " + ("KILL (kappa_S outside [0.30, 0.50] for both operators)" if not any(inside.values())
                     else "SURVIVES the screen (kappa_S inside [0.30, 0.50] for "
                     + ", ".join(op for op in inside if inside[op]) + ")"))
