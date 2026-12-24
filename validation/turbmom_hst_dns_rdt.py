"""Check 1 of reports/turbmom_ops/b1d/hst_dns.md: the solver against exact rapid distortion, without and with rotation.

The solver runs its linear, inviscid path from isotropy (two orthogonal polarisations per wavevector, so that the sum of
the two runs is the average over random phases), with its remeshing.  It is compared with the independent theory on the
same wavevectors and with the continuum theory (turbmom_hst_dns_rdt_theory.py)."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
from turbmom import hst_dns  # noqa: E402
import turbmom_hst_dns_rdt_theory as T  # noqa: E402

TIMES = (0.5, 1.0, 2.0)
OMEGAS = (0.0, 0.25, 0.5, -0.25)
DT = 0.005


def fields(sim, k, weight):
    """the two polarisations of the lattice as solver arrays (half space m >= 0, amplitudes sqrt(weight) e_p)."""
    u = [np.zeros_like(sim.u), np.zeros_like(sim.u)]
    ny, nz = sim.shape[0], sim.shape[1]
    for q, w in zip(k.T.astype(int), weight):
        m, n, l = int(q[0]), int(q[1]), int(q[2])
        if m < 0:
            continue
        # real polarisations, the same for k and -k (needed in the m = 0 plane)
        s = np.array([m, n, l], float)
        if next(x for x in s if x != 0) < 0:
            s = -s
        a = np.eye(3)[np.argmin(np.abs(s))]
        e1 = np.cross(s, a)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(s, e1) / np.linalg.norm(s)
        for p, e in enumerate((e1, e2)):
            u[p][:, n % ny, l % nz, m] = np.sqrt(w) * e
    return u


def run(omega, k, weight):
    sims = [hst_dns.HST((27, 96, 27), (2 * np.pi,) * 3, S=1.0, Omega=omega, nu=0.0, nonlinear=False, workers=1)
            for _ in range(2)]
    for sim, u in zip(sims, fields(sims[0], k, weight)):
        sim.u = u
    k0 = sum(s.stresses()[:3].sum() for s in sims) / 2
    out, drop = [], 0.0
    for goal in TIMES:
        for sim in sims:
            while sim.t < goal - 1e-9:
                sim.step(dt=min(DT, goal - sim.t))
        rows = [sim.sample() for sim in sims]
        R = np.array([sum(r[f"R_{n}"] for r in rows) for n in hst_dns.NAMES])
        Pi = np.array([sum(r[f"Pi_rapid_{n}"] for r in rows) for n in hst_dns.NAMES])
        kk = R[:3].sum() / 2
        tensor = lambda v: np.array([[v[0], v[3], v[4]], [v[3], v[1], v[5]], [v[4], v[5], v[2]]])  # noqa: E731
        out.append((tensor(R) / 2 / kk - np.eye(3) / 3, tensor(Pi) / kk))
        drop = max(drop, max(float(np.abs(s.dropped).max()) for s in sims) / k0)
    return out, drop, sims[0].remeshes


def main():
    k, weight = T.lattice()
    sphere = T.sphere()
    print("check 1: the solver's linear path against exact rapid distortion; limits: lattice 1e-6, continuum b 1e-3, "
          "pressure 5e-3, dropped 1e-12")
    good = True
    for omega in OMEGAS:
        got, drop, remeshes = run(omega, k, weight)
        same = T.theory(k, weight, TIMES, omega, h=0.002)
        cont = T.theory(sphere[0], sphere[1], TIMES, omega)
        a = max(max(abs(g[0] - x[0]).max(), abs(g[1] - x[1]).max()) for g, x in zip(got, same))
        b = max(abs(g[0] - x[0]).max() for g, x in zip(got, cont))
        p = max(abs(g[1] - x[1]).max() for g, x in zip(got, cont))
        ok = a <= 1e-6 and b <= 1e-3 and p <= 5e-3 and drop <= 1e-12
        good &= ok
        print(f"Omega/S {omega:5.2f} ({remeshes} remeshes): against the lattice theory {a:.1e}; against the continuum b "
              f"{b:.1e}, rapid pressure / k {p:.1e}; dropped / k0 {drop:.1e}  {'PASS' if ok else 'FAIL'}")
    print("all passed" if good else "SOME FAILED")


if __name__ == "__main__":
    main()
