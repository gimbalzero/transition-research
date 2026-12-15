"""D57 sketch screen (SCREEN-GRADE), committed before the run: P2, S(a)/(a^2 S(1)) for a uniform factor a on the
Principle's free-shear length (kappa -> a kappa), plane and round jets, n 1001 and 2001; pass if all within 0.005."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

k0 = SG.CONST["kappa"]
worst = 0.0
for kind in ("plane_jet", "round_jet"):
    for n in (1001, 2001):
        S1 = SG.similarity(kind, closure="principle", n=n, iters=1500, init=None)["S"]
        for a in (0.76, 0.87):
            r = SG.similarity(kind, closure="principle", n=n, iters=1500, init=None, const={"kappa": a * k0})
            dev = r["S"] / (a * a * S1) - 1
            worst = max(worst, abs(dev))
            print(f"[screen] {kind} n {n} a {a}: S {r['S']:.5f} (conv {r['converged']}), S(1) {S1:.5f}, "
                  f"S/(a^2 S(1)) - 1 = {dev:+.2e}")
print(f"[screen] P2 {'HOLDS' if worst <= 0.005 else 'FAILS'}: worst |deviation| {worst:.2e}")
