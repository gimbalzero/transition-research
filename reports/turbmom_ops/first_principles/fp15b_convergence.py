"""fp15b: convergence diagnostic for fp15 (case D), run AFTER the LOOP11 verdict because its refinement self-check
missed (2.4% against 2%). Diagnostic only: it does not change the LOOP11 verdict. Screen-grade."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from fp15_curved_transient import run

CFG = [(12, 24, 0.05), (12, 24, 0.025), (17, 34, 0.05), (17, 34, 0.025), (24, 48, 0.025)]
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        out = list(ex.map(run, ["coupling"] * 5, [0.45] * 5, [c[0] for c in CFG], [c[1] for c in CFG], [c[2] for c in CFG], ["D"] * 5))
    ref = out[-1][1]["D"][-1]
    for c, (st, res, n) in zip(CFG, out):
        f = res["D"][-1]
        print(f"directions {c[0]}x{c[1]}, step {c[2]}: straight " + ", ".join(f"{v:.4f}" for v in st) + " | case D final "
              + ", ".join(f"{v:.4f}" for v in f) + f" | largest difference from finest {np.max(np.abs(f / ref - 1)):.1%}")
