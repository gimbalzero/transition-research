"""Every accepted k-omega solve of turbmom_b1d_solver_free_residual, one line each: measure (1) at its worst node, where
that node sits in the layer, and the size of the equation's terms there against their largest value in the layer.
Round wake is left out (no accepted k-omega solve).  Same criterion, no new one.  No S is printed."""
from multiprocessing import Pool

import numpy as np

import turbmom_b1d_solver_free_residual as R
from turbmom import b1d_free as free

FLOWS = ("mixing_r03", "plane_jet", "round_jet", "plane_wake")


def one(job):
    flow, mult = job
    if flow != "mixing_r03":
        setattr(free, *R.CHANGED["kw"])
    lines = []
    orig = free.FreeRun.solve

    def solve(self, layer, U, g, edge, cold=False):
        ok = orig(self, layer, U, g, edge, cold)
        if ok:
            r = layer.residual(U, g, edge)
            worst = None
            for name, (T, gross, size, rows, node) in R.equations(layer, U, g).items():
                big = np.maximum(np.max(np.abs(np.stack(T)), axis=0), size)[rows]
                excess = np.maximum(np.abs(r[rows, layer.names.index(name)]) - 100 * R.EPS * gross[rows], 0.0)
                one_ = np.where(excess > 0, excess / (big + 1e-300), 0.0)
                i = int(np.argmax(one_))
                got = (float(one_[i]), name, int(node[i]), float(big[i] / np.max(big)), int(np.sum(one_ > R.TOL)))
                worst = got if worst is None or got[0] > worst[0] else worst
            value, name, n, share, count = worst
            edge_at = layer.one_percent(U)
            lines.append(f"  {'FAIL' if value > R.TOL else 'pass'} grid {layer.n - 1:<5d} {self.stage:15s} (1) {value:.1e} "
                         f"{name:2s} nodes above {count:<3d} eta {layer.x[n]:+.3f} = {layer.x[n] / edge_at:+.2f} of the "
                         f"1 % edge, k/k_amb {U['k'][n] / edge.k:.0e}, terms there {share:.0e} of the layer's largest")
        return ok

    free.FreeRun.solve = solve
    run = free.FreeRun(flow, "kw", mult, lambda s: 2e-4 * abs(s))
    run.run().refine()
    free.FreeRun.solve = orig
    return f"{flow} start x{mult:<2g}\n" + "\n".join(lines)


if __name__ == "__main__":
    jobs = [(f, mult) for f in FLOWS for mult in (1.0, 10.0)]
    with Pool(2, maxtasksperchild=1) as pool:
        out = pool.map(one, jobs)
    print(f"k-omega, measure (1) of every accepted solve, limit {R.TOL:g}{R.MADE}")
    print("\n".join(out))
