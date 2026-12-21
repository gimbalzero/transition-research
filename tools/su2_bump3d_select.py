"""Convergence-only scheme selection for the TMR 3-D bump (plan amendment 1). Runs the L9 SA case for one candidate and
prints ONLY the number of orders rms[Rho] fell below its peak (forces are not printed and are not read).

    python tools/su2_bump3d_select.py CANDIDATE [--iters 3000] [--cfl 20] [--rundir DIR]
CANDIDATE: jst | roe_unlimited | venkat:K   (Green-Gauss gradients for all; lin 8; serial)
Pass = at least 6 orders in the given iterations. The candidate order and the rule are in
reports/turbmom_ops/plans/3d_baselines_plan.md section 9.
"""
import argparse
import csv
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_bump3d_run as B  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def scheme_config(cfg, cand):
    cfg = cfg.replace("WEIGHTED_LEAST_SQUARES", "GREEN_GAUSS")
    if cand == "jst":
        cfg = cfg.replace("CONV_NUM_METHOD_FLOW= ROE", "CONV_NUM_METHOD_FLOW= JST").replace("MUSCL_FLOW= YES", "MUSCL_FLOW= NO")
        cfg += "JST_SENSOR_COEFF= ( 0.5, 0.02 )\n"
    elif cand == "roe_unlimited":
        pass
    elif cand.startswith("venkat:"):
        cfg = cfg.replace("SLOPE_LIMITER_FLOW= NONE", "SLOPE_LIMITER_FLOW= VENKATAKRISHNAN")
        cfg += f"VENKAT_LIMITER_COEFF= {float(cand.split(':')[1])}\n"
    else:
        raise SystemExit("unknown candidate")
    return cfg


def evaluate(rd):
    """Selection criterion (plan section 9.2): final rms[Rho] <= -6.0 absolute AND C_D, C_L each change by less than 1e-6
    relative over the last 1000 iterations. Prints only residual and the drift, never a force value."""
    rows = list(csv.reader(open(os.path.join(rd, "history.csv"))))
    h = [x.strip().strip('"') for x in rows[0]]
    col = lambda n: [float(x[h.index(n)]) for x in rows[1:]]
    rho, cd, cl = col("rms[Rho]"), col("CD"), col("CL")
    drift = max(abs(q[-1] - q[-1001]) / abs(q[-1]) for q in (cd, cl))
    ok = rho[-1] <= -6.0 and drift < 1e-6
    return rho[-1], drift, ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate")
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--cfl", type=float, default=20.0)
    ap.add_argument("--rundir", default=None)
    ap.add_argument("--evaluate-only", action="store_true", help="apply the section 9.2 criterion to an existing run directory")
    a = ap.parse_args()
    if a.evaluate_only:
        rd = os.path.abspath(a.rundir or os.path.join(ROOT, "runs/su2_bump3d/select", a.candidate.replace(":", "_")))
        r, d, ok = evaluate(rd)
        print(f"{a.candidate}: final rms[Rho] {r:.2f}, max relative drift of C_D, C_L over the last 1000 iterations {d:.2e}, "
              f"{'PASS' if ok else 'FAIL'}")
        return
    mesh = os.path.join(ROOT, "runs/su2_bump3d/meshes/bump3d_9.su2")
    rd = os.path.abspath(a.rundir or os.path.join(ROOT, "runs/su2_bump3d/select", a.candidate.replace(":", "_")))
    os.makedirs(rd, exist_ok=True)
    open(os.path.join(rd, "run.cfg"), "w").write(scheme_config(B.config("sa", mesh, a.iters, a.cfl, None), a.candidate))
    with open(os.path.join(rd, "su2.log"), "w") as lg:
        r = subprocess.run(["/opt/su2/patched-haswell/bin/SU2_CFD", "run.cfg"], cwd=rd, stdout=lg, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS="1"))
    try:
        rows = list(csv.reader(open(os.path.join(rd, "history.csv"))))
        h = [x.strip().strip('"') for x in rows[0]]
        rho = [float(x[h.index("rms[Rho]")]) for x in rows[1:]]
        drop = max(rho) - rho[-1]
        print(f"{a.candidate}: exit {r.returncode}, {len(rho)} iterations, rms[Rho] peak-to-final drop {drop:.2f} orders, "
              f"{'PASS' if drop >= 6.0 and r.returncode == 0 else 'FAIL'}")
    except Exception as e:
        print(f"{a.candidate}: exit {r.returncode}, no usable history ({e.__class__.__name__}): FAIL")


if __name__ == "__main__":
    main()
