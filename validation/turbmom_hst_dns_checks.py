"""Checks 2 to 4 of reports/turbmom_ops/b1d/hst_dns.md: the nonlinear term, decaying isotropic turbulence, and the
closure of every stress budget."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import hst_dns  # noqa: E402

N = hst_dns.NAMES
L = (2 * np.pi,) * 3


def vec(row, name):
    return np.array([row[f"{name}_{n}"] for n in N])


def word(ok):
    return "PASS" if ok else "FAIL"


def nonlinear_checks():
    sim = hst_dns.HST((48, 48, 48), L, S=0.0, nu=0.0, workers=1).random_field(1, 4.0, 0.5)
    F, _ = sim.nonlinear_term(sim.u, sim.ky_at(0.0))
    work = sum(sim.mean(F[i], sim.u[i]) for i in range(3))
    size = sum(float(np.sum(sim.weight * np.abs(F[i] * sim.u[i]))) for i in range(3))
    a = abs(work) / size
    print(f"2a nonlinear work: abs(sum N.u) / sum abs(N.u) = {'below 1e-12' if a <= 1e-12 else f'{a:.1e}'}  "
          f"(limit 1e-12)  {word(a <= 1e-12)}")

    def run(dt, T=0.4):
        s = hst_dns.HST((48, 48, 48), L, S=0.0, nu=0.0, workers=1).random_field(1, 4.0, 0.5)
        e0 = s.stresses()[:3].sum()
        for _ in range(int(round(T / dt))):
            s.step(dt=dt)
        return s.u, abs(s.stresses()[:3].sum() / e0 - 1)

    (u1, e1), (u2, e2), (u3, e3) = run(0.02), run(0.01), run(0.005)
    d12, d23 = np.sqrt(np.sum(np.abs(u1 - u2) ** 2)), np.sqrt(np.sum(np.abs(u2 - u3) ** 2))
    pu, pe = np.log2(d12 / d23), np.log2(e2 / e3)
    print(f"2b order in time, dt 0.02, 0.01, 0.005: field {pu:.2f} (limit 3.0 +- 0.2), energy error {e1:.1e}, {e2:.1e}, "
          f"{e3:.1e}: {pe:.2f} (at least 2.8)  {word(abs(pu - 3) <= 0.2 and pe >= 2.8)}")


def decay_check():
    # second setup.  The first (64^3, k_peak 4, energy 1.5, t to 1) failed: k_max eta 1.06 against the 1.5 the check
    # requires, and abs(b) 0.042 against 0.02, of which 0.024 is the sampling of the initial field (page, "Missed")
    sim = hst_dns.HST((96, 96, 96), L, S=0.0, nu=0.02, workers=4).random_field(2, 8.0, 0.4)
    rows = [sim.sample()]
    T = 0.5
    while sim.t < T - 1e-9:
        sim.step(dt=min(0.01, T - sim.t))
        rows.append(sim.sample())
    t, k, eps = (np.array([r[x] for r in rows]) for x in ("t", "k", "eps"))
    gap = abs(k[0] - k[-1] - np.sum(0.5 * (eps[1:] + eps[:-1]) * np.diff(t))) / (k[0] - k[-1])
    b = max(max(abs(vec(r, "R")[:3] / (2 * r["k"]) - 1 / 3).max(), abs(vec(r, "R")[3:] / (2 * r["k"])).max())
            for r in rows)
    res = max(np.abs(vec(r, "residual")).max() / r["eps"] for r in rows)
    kmax = min(sim.kmax_eta(e) for e in eps)
    ok = gap <= 1e-3 and b <= 0.02 and res <= 1e-10 and kmax >= 1.5
    print(f"3  decaying isotropic turbulence, 96^3, t = 0 to 0.5, k {k[0]:.3f} to {k[-1]:.3f}, k_max eta >= {kmax:.2f}: "
          f"energy balance {gap:.1e} (1e-3), largest abs(b) {b:.4f} (0.02), budget residual / eps "
          f"{'below 1e-10' if res <= 1e-10 else f'{res:.1e}'}  {word(ok)}")


def budget_check(omega):
    """shear (with rotation), viscous, nonlinear, two remeshings."""
    sim = hst_dns.HST((48, 48, 48), (2 * np.pi, np.pi * 1.0, np.pi), S=1.0, Omega=omega, nu=0.02,
                      workers=1).random_field(3, 6.0, 0.6)
    rows = [sim.sample()]
    while sim.t < 4.0 - 1e-9:
        sim.step(dt=min(0.01, 4.0 - sim.t))
        rows.append(sim.sample())
    t = np.array([r["t"] for r in rows])
    R = np.array([vec(r, "R") for r in rows])
    terms = np.array([vec(r, "P") + vec(r, "C") + vec(r, "Pi_rapid") + vec(r, "Pi_slow") - vec(r, "eps") for r in rows])
    res = max(np.abs(vec(r, "residual")).max() / max(np.abs(vec(r, "P")).max(), vec(r, "eps").max()) for r in rows)
    # a step that ends in a remeshing has its jump in `dropped`; the terms themselves are continuous through it
    dt = np.diff(t)[:, None]
    integral = np.sum(0.5 * (terms[1:] + terms[:-1]) * dt, 0)
    scale = np.sum(0.5 * (np.abs([r["P_11"] for r in rows])[1:] + np.abs([r["P_11"] for r in rows])[:-1]) * dt[:, 0])
    gap = np.abs(R[-1] - R[0] - integral + vec(rows[-1], "dropped")) / scale
    drop = np.abs(vec(rows[-1], "dropped"))[:3].sum() / R[-1][:3].sum()
    ok = res <= 1e-10 and gap.max() <= 1e-3
    print(f"4  Omega/S {omega:5.2f}: {sim.remeshes} remeshes; residual of each budget at every sample "
          f"{'below 1e-10' if res <= 1e-10 else f'{res:.1e}'} (1e-10); integrated closure "
          + " ".join(f"{n}:{g:.1e}" for n, g in zip(N, gap))
          + f" (1e-3); energy dropped at remeshing over final energy {drop:.1e}  {word(ok)}")


if __name__ == "__main__":
    print("homogeneous shear solver, checks 2 to 4")
    nonlinear_checks()
    decay_check()
    for w in (0.0, 0.25, -0.25):
        budget_check(w)
