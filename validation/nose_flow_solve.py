"""Solve the HWT-8 blunt-cone mean flows (module A) and save them to .npz.

Usage:  python validation/nose_flow_solve.py 0.5 [key=value ...] [tag=_long]
Keys are CaseSetup fields (s_max, ds_max, NJ, ...). Writes
validation/nose_flow_Rn<Rn><tag>.npz (full grid) and
validation/nose_flow_Rn<Rn><tag>_coarse.npz (half grid, for the grid-refinement check).
"""
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from hyptran.nose_flow import CaseSetup, solve_case  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    Rn = float(sys.argv[1])
    kw = dict(arg.split("=") for arg in sys.argv[2:])
    tag = kw.pop("tag", "")
    setup = CaseSetup(Rn, **{k: (int(v) if k == "NJ" else float(v)) for k, v in kw.items()})
    t0 = time.time()
    res = solve_case(setup)
    for k, v in res["info"]["timing"].items():
        print(f"timing {k}: {v:.0f} s")
    print(f"total {time.time() - t0:.0f} s")
    res["fine"].save(os.path.join(HERE, f"nose_flow_Rn{Rn:g}{tag}.npz"))
    res["coarse"].save(os.path.join(HERE, f"nose_flow_Rn{Rn:g}{tag}_coarse.npz"))
