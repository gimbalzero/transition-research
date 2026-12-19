"""Count the swirl/bulk-velocity fixed-point sweeps of turbmom_curvature_law.pipe().ub() that end at the 6-sweep cap
unconverged (Re_tau 1137, N 0.25 / 0.5 / 1). Run from a scratch worktree: python reports/turbmom_ops/nightly_drift/curvlaw_cap.py"""
import sys, warnings; warnings.simplefilter("ignore")
from pathlib import Path
V = Path(__file__).resolve().parents[3] / "validation"   # repository root/validation
src = (V / "turbmom_curvature_law.py").read_text().split("opt = minimize")[0]
old = "            if abs(s[\"Ub\"] - u) < 1e-6 * s[\"Ub\"]:\n                break\n            u = s[\"Ub\"]\n"
assert old in src
src = src.replace(old, "            STAT.append(abs(s['Ub'] - u) / s['Ub'])\n" + old)
src = src.replace("        for _ in range(6):", "        STAT.clear()\n        for _ in range(6):")
src = src.replace("        return s\n", "        CALLS.append((len(STAT), STAT[-1]))\n        return s\n", 1)
STAT, CALLS = [], []
exec(compile(src.replace("__file__", repr(str(V / "turbmom_curvature_law.py"))), "c", "exec"))
beta, m = 0.5499178148164507, 5.705400740905445
for row in _numeric_rows(ROOT / "data/rotating_pipe_dns/summary_all_cases.dat"):
    if round(row[1]) == 1137 and row[2] in (0.25, 0.5, 1.0):
        CALLS.clear()
        lam = pipe(row[8], row[2], beta, m)
        capped = [c for c in CALLS if c[1] >= 1e-6]
        print(f"N {row[2]}: lambda {lam:.6e}; ub() calls {len(CALLS)}, ended at the 6-sweep cap unconverged {len(capped)}, "
              f"final rel change of the last call {CALLS[-1][1]:.1e}")
