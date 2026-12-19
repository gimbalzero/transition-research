"""Bit-identity of the default models under a new SU2 patch: run the same cases with two SU2_CFD builds and compare.

    python tools/su2_patch_identity.py --ref /opt/su2/patched-haswell --new /opt/su2b/patched-haswell \
        [--grid 137] [--iters 1000] [--jobs 4] [--rundir runs/su2_identity] \
        [--out reports/turbmom_ops/solver_audit/su2_kw06/identity.csv]

Written for patch 0002 (Wilcox 2006 k-omega, KIND_TURB_MODEL= KW2006): the reference build has the patches before it
(0001), the new build has 0001 + 0002. Each build's build_info.txt (written by tools/su2_build_source.sh) is copied into
the output so the patch hashes of both are on record.

Cases: the NASA TMR 2-D ZPG flat plate exactly as tools/su2_tmr_run.config() writes it, serial (one process), from
uniform free stream, --iters iterations:
    sa          KIND_TURB_MODEL= SA, SA_OPTIONS= WITHFT2   (TMR SA)
    sa-noft2    KIND_TURB_MODEL= SA, SA_OPTIONS= NONE      (SU2 default S-A)
    sst         KIND_TURB_MODEL= SST, SST_OPTIONS= V1994m, VORTICITY   (TMR SST-Vm)
    sst-default KIND_TURB_MODEL= SST with no SST_OPTIONS   (SU2 default SST)
For each case it writes one row: sha256 of restart.dat (binary: every solution and primitive double), history.csv and
surface_flow.csv from each build, whether each pair is identical, and for the restart the largest absolute difference of
any double (0 when identical). SU2 prints no time stamp into these three files.
"""
import argparse
import csv
import hashlib
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import su2_tmr_run as T  # noqa: E402

CASES = ["sa", "sa-noft2", "sst", "sst-default"]
FILES = ["restart.dat", "history.csv", "surface_flow.csv"]


def cfg_text(case, mesh, iters):
    if case == "sst-default":
        s = T.config("sst", mesh, iters, 1000.0, None)
        lines = [l for l in s.splitlines() if not l.startswith("SST_OPTIONS")]
        return "\n".join(lines).replace("model sst", "model sst-default") + "\n"
    return T.config(case, mesh, iters, 2000.0 if case.startswith("sa") else 1000.0, None)


def run(build, case, mesh, iters, rundir):
    d = os.path.join(rundir, f"{os.path.basename(os.path.dirname(build.rstrip('/')))}_{os.path.basename(build.rstrip('/'))}_{case}")
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    open(os.path.join(d, "run.cfg"), "w").write(cfg_text(case, mesh, iters))
    with open(os.path.join(d, "su2.log"), "w") as lg:
        r = subprocess.run([os.path.join(build, "bin", "SU2_CFD"), "run.cfg"], cwd=d, stdout=lg,
                           stderr=subprocess.STDOUT, env=dict(os.environ, OMP_NUM_THREADS="1"))
    if r.returncode != 0:
        sys.exit(f"SU2 failed in {d}")
    return d


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def max_restart_diff(a, b):
    import numpy as np
    _, na, da = T.read_restart(a)
    _, nb, db = T.read_restart(b)
    if na != nb or da.shape != db.shape:
        return float("inf")
    return float(np.max(np.abs(da - db)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--grid", type=int, default=137, choices=sorted(T.GRIDS))
    ap.add_argument("--iters", type=int, default=1000)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--meshdir", default="runs/su2_tmr/meshes")
    ap.add_argument("--rundir", default="runs/su2_identity")
    ap.add_argument("--out", default="reports/turbmom_ops/solver_audit/su2_kw06/identity.csv")
    a = ap.parse_args()
    mesh = os.path.abspath(os.path.join(a.meshdir, T.GRIDS[a.grid] + ".su2"))
    rundir = os.path.abspath(a.rundir)
    os.makedirs(rundir, exist_ok=True)
    jobs = [(b, c) for c in CASES for b in (a.ref, a.new)]
    with ThreadPoolExecutor(a.jobs) as ex:
        dirs = list(ex.map(lambda j: run(j[0], j[1], mesh, a.iters, rundir), jobs))
    res = dict(zip(jobs, dirs))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "grid", "iters", "file", "sha256_ref", "sha256_new", "identical", "max_abs_diff"])
        for c in CASES:
            for fn in FILES:
                pr, pn = os.path.join(res[(a.ref, c)], fn), os.path.join(res[(a.new, c)], fn)
                hr, hn = sha(pr), sha(pn)
                md = "" if fn != "restart.dat" else repr(max_restart_diff(pr, pn))
                w.writerow([c, a.grid, a.iters, fn, hr, hn, hr == hn, md])
                print(f"{c:12s} {fn:17s} {'IDENTICAL' if hr == hn else 'DIFFERENT'} {md}", flush=True)
    base = os.path.splitext(a.out)[0]
    for tag, b in (("ref", a.ref), ("new", a.new)):
        shutil.copyfile(os.path.join(b, "build_info.txt"), f"{base}_build_info_{tag}.txt")
    print("DONE")


if __name__ == "__main__":
    main()
