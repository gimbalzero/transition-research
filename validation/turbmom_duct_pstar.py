"""Result 45: the stress-gradient input p* of Result 42's compressibility rule in the supersonic duct.
Rule (Result 42, frozen): A_eff = A / (1 + B_M M_tau p*), B_M = 233.1 (fixed on CH15A), p* < 0 only.
Two candidates for p*, declared and committed before either was run on a duct (see the report):
  C1 "mean"   : half-section mean gradient of the wall-normal stress, d tau/d n+ = -1/Re*_tau
  C2 "solved" : local gradient of the solved turbulent wall-normal stress, iterated
against "laminar" (Result 42: laminar stress field) and the rule switched off.
Pass criterion (fixed in advance): D15A, D3 within +-5% in C_f; D15B >= -9.9%; incompressible ducts unchanged.
    python validation/turbmom_duct_pstar.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.compressible_duct import solve as duct_solve
from turbmom import duct
from turbmom.data import _numeric_rows

BM = 233.1
out = []
def say(s=""):
    out.append(s); print(s, flush=True)

say(__doc__.strip().splitlines()[0]); say()
say("1. SUPERSONIC SQUARE DUCTS (blind), C_f error at the DNS mass-flux Re_b and M_b")
say(f"{'case':5s} {'Re*':>4s} {'n':>4s} | {'off':>6s} {'laminar':>8s} {'C1 mean':>8s} {'C2 solved':>9s} | "
    f"{'Re*_tau model (off/lam/C1/C2)':>30s} | min(1+B_M M_tau p*) lam/C1/C2 | final change C2")
DD = ROOT / "data" / "supduct_dns"
DCASES = [("D15A", 1.5, 228, 64), ("D15B", 1.5, 507, 128), ("D3", 3.0, 483, 128)]
prof = {}
res = {}
for name, M, Ret, N in DCASES:
    a = _numeric_rows(DD / f"{name}.dat")
    y = a[:N, 0]; z = a[::N, 1]
    rho = a[:, 2].reshape(N, N); u = a[:, 3].reshape(N, N)
    ye = np.concatenate([[0], y + 1, [1]]); ze = np.concatenate([[0], z + 1, [1]])
    def ext(f, wallval):
        g = np.pad(f, 1, mode="edge"); g[0, :] = wallval; g[:, 0] = wallval
        return g
    R_ = ext(rho, 1.0); U_ = ext(u, 0.0)
    avg = lambda f: np.trapezoid(np.trapezoid(f, ye, axis=1), ze)
    m = avg(R_ * U_); rb = avg(R_); ub = m / rb
    Re_b = 2 * Ret * m; cfd = 2 / (rb * ub**2)
    for n in (100, 140):
        r = {"off": duct_solve(Re_b, M, 0.95 * Ret, n=n)}
        for ps in ("laminar", "mean", "solved"):
            r[ps] = duct_solve(Re_b, M, 0.95 * Ret, n=n, const={"BM": BM}, pstar=ps)
        e = {kk: 100 * (v["Cf"] / cfd - 1) for kk, v in r.items()}
        res[(name, n)] = e
        say(f"{name:5s} {Ret:4d} {n:4d} | {e['off']:+5.1f}% {e['laminar']:+7.1f}% {e['mean']:+7.1f}% {e['solved']:+8.1f}% | "
            + " ".join(f"{r[kk]['Re_tau']:6.1f}" for kk in ("off", "laminar", "mean", "solved"))
            + f"  | {r['laminar']['min_den']:.2f} / {r['mean']['min_den']:.2f} / {r['solved']['min_den']:.2f}"
            + f" | {r['solved']['change']:.1e} ({r['solved']['iters']} it)")
        if n == 100:
            prof[name] = r
say("   Reference (Result 42): off +9.3 / -6.9 / +10.6%, laminar -0.6 / -10.9 / -5.6% (D15A / D15B / D3).")
say()
say("2. p* x Re*_tau along the mid-wall normal (z = h) and along the first row off the wall, n = 100")
say("   channel/pipe definition: p* Re_tau = -1/(dy*/dy+)  (-1 at the wall)")
for name in prof:
    r = prof[name]; eta = r["off"]["eta"]
    say(f"   {name}   eta: " + " ".join(f"{eta[i]:6.3f}" for i in (2, 10, 20, 30, 40, 55, 70, 85)))
    for ps in ("laminar", "mean", "solved"):
        P = r[ps]["pstar"] * r[ps]["Re_tau"]
        say(f"   {'':5s} {ps:8s}" + " ".join(f"{P[i, -1]:+6.2f}" for i in (2, 10, 20, 30, 40, 55, 70, 85)))
    say(f"   {name}   z/h along the wall (row 2): " + " ".join(f"{eta[j]:6.3f}" for j in (5, 10, 20, 40, 60, 80, 99)))
    for ps in ("laminar", "mean", "solved"):
        P = r[ps]["pstar"] * r[ps]["Re_tau"]
        say(f"   {'':5s} {ps:8s}" + " ".join(f"{P[2, j]:+6.2f}" for j in (5, 10, 20, 40, 60, 80, 99)))
say()

def verdict(ps):
    ok = all(abs(res[("D15A", n)][ps]) <= 5 and abs(res[("D3", n)][ps]) <= 5 and res[("D15B", n)][ps] >= -9.9 for n in (100, 140))
    return "PASS" if ok else "FAIL"
say("3. PRE-DECLARED CRITERION (D15A, D3 within +-5%; D15B >= -9.9%; both grids)")
for ps, lab in (("laminar", "Result 42 laminar"), ("mean", "C1 mean"), ("solved", "C2 solved")):
    say(f"   {lab:18s}: {verdict(ps)}")
say()

say("4. INCOMPRESSIBLE DUCTS (rule inactive at M_tau = 0; duct.py unchanged): re-run of Results 19 and 31")
say("   square duct (Pirozzoli et al.), n = 110: C_f error (Result 19 log: +5.0 / -2.9 / -9.2 / -9.1%)")
for Re, Reb in ((150, 4410), (227, 7000), (519, 17800), (1055, 40000)):
    rr = duct.solve(Re, n=110); ubd = Reb / (2 * Re)
    say(f"   Re*_tau {Re:5d}: {100*((ubd/rr['Ub'])**2-1):+5.1f}%")
say("   rectangular ducts (Vinuesa et al.), ny = 110: C_f error (Result 31 log: AR 1 -2.0%, AR 3 -2.9%)")
for AR, Reb, Rt in ((1.0, 5693, 342), (3.0, 5817, 336)):
    R = brentq(lambda R: R * duct.solve_rect(R, AR, ny=110)["Ub"] - Reb, 0.85 * Rt, 1.15 * Rt, xtol=0.05)
    say(f"   AR {AR:.0f}: Re_tau {R:.1f} (DNS {Rt}), C_f error {100*((R/Rt)**2-1):+.1f}%")
Path(__file__).with_suffix(".log").write_text("\n".join(out) + "\n")
