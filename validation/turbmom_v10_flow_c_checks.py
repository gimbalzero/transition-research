"""Checks of the program of flow C (reports/turbmom_ops/push/v10-gas-of-swirls/yardstick/build_C.md) on a small grid. Prints no value of the flow."""
from multiprocessing import Pool
from pathlib import Path
import numpy as np

SRC = Path(__file__).resolve().parents[1] / "reports/turbmom_ops/push/v10-gas-of-swirls/yardstick/flow_C2.py.txt"
P = {"__name__": "flow_C2"}
exec(compile(SRC.read_text(), str(SRC), "exec"), P)
BASE = dict(seed=9000, N=48, q=1.0, dt=0.02, paths=False)          # a draw outside every production set
JOBS = {"base": {}, "again": {}, "eps": dict(eps=5e-6), "half step": dict(dt=0.01), "ride": dict(ride=2.0), "no exchange": dict(on=False)}


def total(r, dt=0.02):
    return r["sigma"].sum(2)[:, [int(round(t / dt)) for t in P["MARKS"]]]


def job(name):
    if name != "balance":
        return name, P["draw"](**{**BASE, **JOBS[name]})
    # strong shear S = .3, both terms together: dk/dt = S F - loss, kept over the whole run
    b = P["Box"](48, 1.0); u = b.start(9000); S, dt, n = 0.3, 0.02, 80; led = 0.0; e0 = None; old = None
    for i in range(n + 1):
        t = i * dt; k, k2, m = b.K(S * t); e = 0.5 * (b.w * (np.abs(u * m) ** 2).sum(0)).sum()
        now = S * -(b.w * m * (np.conj(u[0]) * u[1]).real).sum() - (2 * P["NU"] * k2 * b.w * m * 0.5 * (np.abs(u) ** 2).sum(0)).sum()
        e0 = e if e0 is None else e0; led += 0 if old is None else dt / 2 * (old + now); old = now
        if i < n:
            f = lambda v, a: b.rhs(v, S * (t + a), S, True, 0.0)
            a = f(u, 0); c = f(u + dt / 2 * a, dt / 2); d = f(u + dt / 2 * c, dt / 2); u = u + dt / 6 * (a + 2 * c + 2 * d + f(u + dt * d, dt))
    return name, abs(e - e0 - led) / e0


if __name__ == "__main__":
    with Pool(4) as pool:
        R = dict(pool.imap(job, [*JOBS, "balance"]))
    B = total(R["base"]); word = lambda x, line: "%s (line %.0e)" % ("passed" if x < line else "FAILED", line); rel = lambda A: np.abs(A / B - 1).max()
    print("same draw twice, bit-identical:", "passed" if all(np.array_equal(R["base"][k], R["again"][k]) for k in R["base"]) else "FAILED")
    print("first order, shear halved:", word(rel(total(R["eps"])), 1e-3))
    print("step halved:", word(rel(total(R["half step"], 0.01)), 1e-3))
    print("ride along the span:", word(rel(total(R["ride"])), 1e-3))
    print("no exchange against the formula by hand, all four times:", word(np.abs(total(R["no exchange"])[0] / P["linear"](9000, 48, 1.0) - 1).max(), 1e-3))
    print("energy balance with exchange and shear .3 together:", word(R["balance"], 3e-3))
