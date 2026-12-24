#!/usr/bin/env python3
"""Second k-epsilon code against the first, free shear. No measured value is read or compared.

Plane jet, round jet, plane wake: ALTERED constants only (turbmom_b1d_ke_free_altered.json); these are frozen cases.
Mixing layer r = 0.3 (not a row): published constants. The first code is run as a black box through its runner
(tools/b1d_ke_rows.py part --free --altered --index 0|1|2); its mixing value is read from its committed status log.
Last part: what the floors of the earlier second code (b1d_ke_second.py, unchanged) act on."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d_ke_second as old  # noqa: E402
from turbmom import b1d_ke_second_shear as new  # noqa: E402

FLOWS = ("plane_jet", "round_jet", "plane_wake")
SOURCES = ("src/turbmom/b1d_ke_second_shear.py", "src/turbmom/b1d_ke_second.py", "src/turbmom/b1d_second.py",
           "src/turbmom/b1d_ke_free.py", "src/turbmom/b1d_free.py", "tools/b1d_ke_rows.py",
           "validation/turbmom_b1d_ke_free_altered.json")


def first_code():
    """{flow: (accepted value of start 1, its finest-grid value)} of the first code on the altered model"""
    with tempfile.TemporaryDirectory() as out:
        jobs = [subprocess.Popen([sys.executable, str(ROOT / "tools" / "b1d_ke_rows.py"), "part", "--free",
                                  "--altered", "--index", str(i), "--out", out], stdout=subprocess.DEVNULL)
                for i in range(3)]
        if any(j.wait() for j in jobs):
            raise SystemExit("the first code failed")
        res = {}
        for i, flow in enumerate(FLOWS):
            with open(Path(out) / "ke_records" / f"free_00{i}.json") as fh:
                row = json.load(fh)["rows"][f"altered.{flow}"]
            if row["altered_model"] != {"CMU": new.altered()["CMU"], "C2": new.altered()["C2"]}:
                raise SystemExit("the first code did not use the altered constants")
            start = row["solves"]["main"]["starts"][0]
            res[flow] = (start["values"][-1], row["finer_grids"]["main"][0]["values"][-1])
    return res


def report(flow, r):
    for mult, t in r["starts"].items():
        if "error" in t:
            print(f"  start x{mult:g}: FAILED {t['error']}")
            continue
        print(f"  start x{mult:g}: S={t['S']:.6f} settled={t['settled']} level={t['level']} elements={t['elements']}"
              f" mesh_change={t['refine_change']:.0e} level_change={t['level_change']:.0e}"
              f" domain_change={t['domain_change']:.0e}")
        print(f"    coarser mesh S={t['S_coarser']:.6f}; smallest k/k_e={t['k_min_over_edge']:.3f}"
              f" eps/eps_e={t['eps_min_over_edge']:.3f}; non-positive points {t['non_positive_points']};"
              f" points acted on by a guard {t['guard_points']}")
    print(f"  both starts settled and equal: {r['settled']}")


def old_floors():
    """the earlier code's accepted state, start x1: how far k and eps go below the free-stream values"""
    seen = []
    plain = old.MixSystem.guard_active

    def look(system, U):
        val, _, _ = system.quad(U)
        k, e = val["k"] / system.p.ke, val["e"] / system.p.ee
        hit = system.p.guarded(val["k"], val["e"])
        acted = (hit[0] > val["k"]) | (hit[1] > val["e"])
        x = system.mesh.x[acted]
        seen.append((int(acted.sum()), acted.size, int(((val["k"] <= 0) | (val["e"] <= 0)).sum()), float(k.min()),
                     float(e.min()), float(x.min()), float(x.max())))
        return plain(system, U)

    old.MixSystem.guard_active = look
    r = old.solve_free(starts=(1.0,))
    old.MixSystem.guard_active = plain
    return r["S"], seen[-1]


def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    a = new.altered()
    print(f"# jets and wake: ALTERED model (C_mu {a['CMU']}, C2 {a['C2']}), not Launder-Sharma; "
          "mixing layer r = 0.3: published constants; no target compared", flush=True)
    for f in SOURCES:
        print(f"# {f} sha256:{hashlib.sha256((ROOT / f).read_bytes()).hexdigest()[:16]}")
    for flow in FLOWS:                                  # the guard itself; nothing is solved here
        try:
            new.check_allowed(flow, dict(new.PUBLISHED))
        except ValueError as exc:
            print(exc)
        else:
            raise SystemExit(f"{flow}: the published constants were not refused")
    first = first_code()
    worst = 0.0
    for flow in FLOWS:
        r = new.solve(flow, a)
        print(f"{flow} (altered)")
        report(flow, r)
        scored, fine = first[flow]
        d, df = r["S"] / scored - 1, r["S"] / fine - 1
        worst = max(worst, abs(d), abs(df))
        print(f"  first code: S={scored:.6f} (accepted grid), {fine:.6f} (finest grid); second/first - 1 = "
              f"{d:+.1e}, {df:+.1e}", flush=True)
    r = new.solve("mixing_r03", dict(new.PUBLISHED))
    print("mixing_r03 (published constants, not a row)")
    report("mixing_r03", r)
    text = (ROOT / "validation" / "turbmom_b1d_ke_free_status.log").read_text()
    s1 = float(re.search(r"status turbulent\s+S ([0-9.]+)", text).group(1))
    d = r["S"] / s1 - 1
    worst = max(worst, abs(d))
    print(f"  first code (committed log): S={s1:.6f}; second/first - 1 = {d:+.1e}")
    ok = bool(np.isfinite(worst) and worst < 1e-3)
    print(f"largest difference {worst:.1e}; within 0.1 %: {ok}", flush=True)
    s, (n, tot, neg, kmin, emin, lo, hi) = old_floors()
    print("earlier second code (b1d_ke_second.py, k and eps as unknowns), mixing layer r = 0.3, start x1")
    print(f"  S={s:.6f}; floors act on {n} of {tot} quadrature points; k or eps <= 0 at {neg} of them")
    print(f"  smallest k/k_e={kmin:.0f}, eps/eps_e={emin:.0f}; points lie in eta {lo:.3f} to {hi:.3f}")


if __name__ == "__main__":
    main()
