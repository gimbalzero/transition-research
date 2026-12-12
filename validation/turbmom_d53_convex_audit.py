"""Queue 7, test declared at cade217. Reuse D53's columns, vary only interpolation."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from pathlib import Path
import runpy

import numpy as np
from scipy.interpolate import LinearNDInterpolator
from scipy.optimize import linprog

with redirect_stdout(StringIO()):
    d = runpy.run_path(str(Path(__file__).with_name("turbmom_d53_separated_local.py")))
steps, humps = d["Sx"], d["H"]
flows = np.array([p["flow"] for p in steps])


def audit(groups, width):
    def coords(rows):
        return np.array([[d["grp"](p, width, g) for g in groups] for p in rows])

    raw = coords(steps)
    scale = raw.std(axis=0)
    G, Q = raw / scale, coords(humps) / scale
    A = np.vstack((G.T, np.ones(len(G))))
    B = np.vstack((Q.T, np.ones(len(Q))))
    # Every linear optimum has a basic feasible solution. Include boundary
    # supports via zero weights on a full-rank basis.
    bases = np.array(list(combinations(range(len(G)), len(A))))
    matrices = A.T[bases].transpose(0, 2, 1)
    keep = np.linalg.cond(matrices) < 1e11
    bases = bases[keep]
    weights = np.linalg.solve(matrices[keep], np.broadcast_to(B, (len(bases), *B.shape)))
    valid = weights.min(axis=1) >= -1e-10
    inside = valid.any(axis=0)
    counts = []
    for flow in ("step0", "step6"):
        sub = A[:, flows == flow]
        counts.append(sum(lp(np.zeros(sub.shape[1]), sub, b).success for b in B.T))
    print(" ".join(groups), width, "pooled/0deg/6deg", int(inside.sum()), *counts)
    for key, threshold in d["THR"].items():
        values = np.array([d["meas"](p, width, key) for p in steps])
        assert min(values) > 0
        interp = LinearNDInterpolator(G, values)(Q)
        np.testing.assert_array_equal(inside, np.isfinite(interp))
        vals = np.einsum("ij,ijk->ik", values[bases], weights)
        maxima = np.where(valid, vals, -np.inf).max(axis=0)
        for i, b in enumerate(B.T):
            result = lp(-values, A, b)
            assert result.success == inside[i]
            if result.success:
                np.testing.assert_allclose(-result.fun, maxima[i], rtol=1e-8, atol=1e-11)
                assert maxima[i] >= interp[i] - 1e-10
        if inside.sum() < 3:
            print(" ", key, "unscored")
            continue
        target = np.array([d["meas"](p, width, key) for p in humps])[inside]
        ref = np.median(target / interp[inside])
        low = np.median(target / maxima[inside])
        verdict = "survives" if low > threshold else "sensitive" if ref > threshold else "below"
        print(f"  {key} Delaunay {ref:.5f} minimum {low:.5f} threshold {threshold:.5f} {verdict}")


def lp(cost, A, b):
    result = linprog(cost, A_eq=A, b_eq=b, method="highs",
                     options={"primal_feasibility_tolerance": 1e-9, "dual_feasibility_tolerance": 1e-9})
    assert result.status in (0, 2), result.message
    return result


for extra in ((), ("g4",), ("g3",)):
    for w in d["W"]:
        audit(("g1", "g2") + extra, w)
