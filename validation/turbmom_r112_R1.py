"""Result 112 (copy of the Result 106 script, Result 52 column, turbmom_r112_* files), configuration R1: every listed cap x10, tolerances and grids unchanged (R106.md R1 list; the loop names
and configured caps are turbmom_r112_common.R1_CAPS).  Fixed-count loops are not varied.

Economy rule (R106.md): a loop whose R0 log shows no solve or step at its cap and whose stop test was met everywhere
need not be re-run; its R1 value is taken as its R0 value.  Here a job is re-run when any of its R1-varied loops ended
a solve or step at its cap in R0 (at_cap > 0, which includes every unmet stop test), when it recorded no loop (not
instrumented), or when it raised an error; otherwise its R1 result is its R0 result, marked 'from R0'.

    python validation/turbmom_r112_R1.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_run_common as RN  # noqa: E402


def needs_rerun(o):
    r = o["result"]
    if r is None:
        return False, "no solver"
    if "error" in r:
        return True, "error in R0"
    if not o["records"]:
        return True, "no loop recorded"
    hit = sorted({x["loop"] for x in o["records"] if x["at_cap"] > 0 and x["loop"] in C.R1_MULT})
    if hit:
        return True, "at cap in R0: " + ", ".join(hit)
    return False, "no solve or step at its cap in R0"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    J0 = C.load("R0")
    cfg, mult = C.config("R1")
    why = {}
    rerun = set()
    for key, o in J0["jobs"].items():
        src = o.get("alias_of", key)
        need, w = needs_rerun(J0["jobs"][src])
        why[key] = w
        if need:
            rerun.add(src)
    jobs, alias = RN.plan("R1", cfg, select=lambda c, k, x: RN.jkey(c, k, x) in rerun)
    out, _ = RN.run("R1", jobs, alias, cfg, mult, processes=a.jobs, est=RN.r0_est())
    for key, o in J0["jobs"].items():                    # economy rule: R1 = R0
        if key not in out:
            out[key] = dict(o, from_R0=True)
    lines = ["", "4. Economy rule: jobs re-run in R1 and jobs whose R1 result is their R0 result"]
    for key in sorted(J0["jobs"]):
        lines.append(f"   {key}: " + ("re-run (" + why[key] + ")" if J0["jobs"][key].get("alias_of", key) in rerun
                                         else "R1 = R0 (" + why[key] + ")"))
    RN.write("R1", cfg, mult, out, extra_lines=lines, extra_json=dict(rerun=sorted(rerun)),
             note="every listed cap x10, tolerances and grids unchanged; economy rule")


if __name__ == "__main__":
    main()
