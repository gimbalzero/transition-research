"""SSG/LRR-omega: node-by-node residual of every accepted solve, for all the solver variants. Off the rows.

Run:  python validation/turbmom_b1d_ssglrr_node_residual.py [wall|layers]   (no argument: both, as in the .log)
The stand-in cases and grids of turbmom_b1d_ssglrr_positivity.py. At each converged solve, per node and equation:
|R| / (|J| |q|), the residual over the size of the terms that move it (componentwise backward error; J by finite
differences, unclipped unknowns, no pseudo-time term). Nodes where |J| |q| is below 1e-12 of the equation's largest are
left out of that figure and counted: there the equation is zero to round-off. No solver file is changed.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_b1d_ssglrr_positivity as P  # noqa: E402

tally = dict(solves=0, worst=0.0, out=0, nodes=0)


def node_residual(prob, q):
    wall = hasattr(prob, "scales")
    sc = prob.scales() if wall else prob.scale(q)
    r = prob.residual(q)
    J = abs(prob.jacobian(q, r, sc))
    size = (J @ np.abs(q).ravel()).reshape(q.shape)
    top = size.max(axis=0)
    used = (size > 1e-12 * top) & (top > 0)
    with np.errstate(all="ignore"):
        rel = np.where(used, np.abs(r) / size, 0.0)
    return float(rel.max()), int(np.sum(~used & (top > 0))), r.size


def wrap(cls, name, normal, s, kind):
    if kind != "solve":
        return
    original = getattr(cls, name)

    def wrapped(self, *a, **kw):
        q, info = original(self, *a, **kw)
        if info["converged"]:
            worst, out, nodes = node_residual(self, q)
            tally["solves"] += 1
            tally["worst"] = max(tally["worst"], worst)
            tally["out"] += out
            tally["nodes"] += nodes
        return q, info

    setattr(cls, name, wrapped)


overall = []


def report(label, problem):
    # counts of solves depend on the path, and so on the processor class: to stderr
    print("%-58s %s largest node residual %.1e" % (label, problem, tally["worst"]), flush=True)
    print("%-58s accepted solves %3d  left out %d of %d" % (label, tally["solves"], tally["out"], tally["nodes"]),
          file=sys.stderr, flush=True)
    overall.append(tally["worst"])


def new_tally():
    tally.update(solves=0, worst=0.0, out=0, nodes=0)
    return dict(P.new_tally_empty())


if __name__ == "__main__":
    np.seterr(all="ignore")
    if len(sys.argv) == 1:
        for part in ("wall", "layers"):
            print("== " + part, flush=True)
            out = subprocess.run([sys.executable, __file__, part], check=True, stdout=subprocess.PIPE, text=True).stdout
            print("\n".join(x for x in out.splitlines() if not x.startswith("non-positive node")), flush=True)
        sys.exit(0)
    P.new_tally_empty, P.new_tally = P.new_tally, new_tally
    P.wrap, P.report = wrap, report
    P.wrap_function = lambda *a: None
    {"wall": P.wall, "layers": P.layers}[sys.argv[1]]()
    print("largest over all accepted solves of this part: %.1e" % max(overall))
