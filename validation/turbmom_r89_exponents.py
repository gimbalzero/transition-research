"""Result 89, DIAGNOSTIC: blend exponents 1.5 and 3 (rule: 2) on every held-out set; runs the four held-out scripts
with the exponent as argument (they then do not write their own logs) and keeps their result lines.
    python validation/turbmom_r89_exponents.py -> .log"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
import turbmom_r89_common as R

SCRIPTS = ("turbmom_r89_zhang.py", "turbmom_r89_kkh.py", "turbmom_r89_zsf.py", "turbmom_r89_corenflos.py")
log = R.Log(__file__)
here = R.ROOT / "validation"


def run(job):
    sc, e = job
    r = subprocess.run([sys.executable, str(here / sc), str(e)], capture_output=True, text=True, cwd=R.ROOT, check=True)
    return r.stdout


jobs = [(sc, e) for e in (1.5, 3.0) for sc in SCRIPTS]
with ThreadPoolExecutor(4) as ex:
    outs = list(ex.map(run, jobs))
for (sc, e), o in zip(jobs, outs):
    log(f"=== exponent {e} : {sc}")
    for line in o.splitlines():
        if "reference" in line or "per-theta" in line:
            continue
        log(line[:400])
log.save()
