"""Agreement of the fast linear solver (src/turbmom/rans2d_fast.py) with the default direct solver of rans2d.py on
the TMR backward-facing step with SA, levels 4 and 3. Infrastructure; no new physics.

Default path: SuperLU (COLAMD) factorisation of every linear system in every outer iteration.
Fast path: rans2d_fast.install(eta=1e-3), i.e. nested-dissection LU factors reused as the preconditioner of GMRES,
each linear solve stopped when its residual has dropped 1000-fold from its value at the current state.
Same set-up, closure, iteration recipe and stopping rule (validation/turbmom_rans2d_backstep.py, run() reused).

The momentum pseudo-time CFL (50 in the published recipe) only sets the path to the steady state; CFL 200 cuts
the outer iterations about 2-3.5 fold. Level 4 is solved with both solvers at both CFL values. Level 3 is solved
with the fast solver at both CFL values and compared with the default path's level-3 values printed by
validation/turbmom_rans2d_fast_l3ref.py (13 min; its log holds the numbers below). About 6 min in total. Wall
times and solver statistics go to stderr (timing table: reports/turbmom_ops/rans2d.md).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import turbmom_rans2d_backstep as B  # noqa: E402

FAST = dict(eta=1e-3)
# default path, TMR level 3, published recipe (momentum CFL 50): validation/turbmom_rans2d_fast_l3ref.log
L3_DEFAULT = dict(it=1199, xr=6.19290, cfm4=0.0033359, cfmin=-0.0018337, ucore=1.056116)
KEYS = (("xr", "x_r/H", "{:.5f}"), ("cfm4", "C_f(-4)", "{:.7f}"), ("cfmin", "min C_f", "{:.7f}"),
        ("ucore", "U_c(-4)", "{:.6f}"))
# (level, linear solver, momentum pseudo-time CFL); the first row of each level is the reference
CASES = [("4", "default", 50.0), ("4", "default", 200.0), ("4", "fast", 50.0), ("4", "fast", 200.0),
         ("3", "fast", 50.0), ("3", "fast", 200.0)]


def main():
    print("TMR backward step, SA: default direct solver (published recipe, CFL 50) vs rans2d_fast (eta 1e-3) and")
    print("the momentum pseudo-time CFL 200; values, and relative differences from the level's default CFL-50 run")
    print(f"{'level':>5} {'solver':>8} {'CFL':>4} {'iters':>5}" + "".join(f" {n:>10}" for _, n, _ in KEYS)
          + "".join(f" {'d ' + n:>10}" for _, n, _ in KEYS))
    ref = {"3": L3_DEFAULT}
    worst, shown = 0.0, set()
    for lv, kind, cfl in CASES:
        r = B.run(lv, fast=FAST if kind == "fast" else None, cfl=cfl)
        print(f"  [level {lv} {kind} CFL {cfl:g}: {r['it']} iterations, {r['wall']:.1f} s; {r['stats']}]",
              file=sys.stderr, flush=True)
        if lv not in ref:
            ref[lv] = r
        elif lv not in shown:
            print(f"{lv:>5} {'default':>8} {50:4d} {ref[lv]['it']:5d}"
                  + "".join(" " + f.format(ref[lv][k]).rjust(10) for k, _, f in KEYS) + "  (from the reference log)")
        shown.add(lv)
        d = [r[k] / ref[lv][k] - 1 for k, _, _ in KEYS]
        worst = max([worst] + [abs(x) for x in d])
        print(f"{lv:>5} {kind:>8} {cfl:4.0f} {r['it']:5d}" + "".join(" " + f.format(r[k]).rjust(10) for k, _, f in KEYS)
              + "".join(f" {x:+10.1e}" for x in d))
    print(f"largest relative difference {worst:.1e}: "
          f"{'all runs agree to 4 significant digits' if worst < 5e-5 else 'runs DIFFER at the 4th digit'}")


if __name__ == "__main__":
    main()
