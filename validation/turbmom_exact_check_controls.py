"""Controls K1 to K4 of the exact check on made-up fields (reports/turbmom_ops/push/exact-check/plan.md, section 3).  No turbulent flow, nothing solved.
    python validation/turbmom_exact_check_controls.py [K1 K2 ...]"""
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import exact_check as ec  # noqa: E402
from turbmom.chdns import Channel as Sim  # noqa: E402
from turbmom.v2_bench import answer, empty, expm, herm, mean_profile, smooth  # noqa: E402

DRAWS = int(os.environ.get("K2_DRAWS", 600000))
PROFILE = lambda y: 5 * (1 - y**4)  # noqa: E731


def pair(K=3, N=16, Nv=None, Re=20.0, **kw):
    sim = Sim(Re, np.pi, np.pi / 2, K, K, N)
    ch = ec.bench_for(sim, Nv or N, single=False, **kw)
    sim.set_mean(PROFILE)
    return sim, ch, ec.Sampler(sim, ch)


def rough(sim, seed):
    """random fields in every wave, falling with the degree"""
    r = np.random.default_rng(seed)
    for c in (sim.a, sim.b):
        z = r.standard_normal((*c.shape, 2)) @ np.array([1, 1j])
        c[:] = z / (1 + np.arange(len(c)))[:, None, None] ** 2 / (1 + sim.k2)
        c[:, 0, 0] = 0
        K = sim.Kz
        c[:, -K:, 0] = np.conj(c[:, 1:K + 1, 0][:, ::-1])


def report(name, value, line):
    ok = value <= line
    print(f"{name}: {'within' if ok else 'OUTSIDE'} the line {line:g}", flush=True)
    return ok


def K1():
    """two bases, one field: energy by wave; linear operator, mean carrying and shear, against the simulation's own step"""
    sim, ch, sa = pair(Nv=18)
    rough(sim, 1)
    c, n, m = sa.forces()
    e = 0.5 * (np.abs(c) ** 2).sum((1, 3)).mean(0)
    w = np.broadcast_to(sim.weight, sim.k2.shape)
    want = 2 * (w * sim.energy_by_wave()[0]).sum()                       # volume average -> integral over the gap
    ok = report("K1  energy of a random field in both bases", abs((ch.mult * e).sum() / want - 1), 1e-10)
    um = sa.mean(sim.basis.chi @ sim.U)
    A = ch.linear(um) + ch.visc
    lin = np.einsum("swab,tswb->tswa", A, c)
    lin[1] = np.einsum("swab,swb->swa", A, c[1])
    return ok & report("K1  mean on swirls, bench's operator against the simulation's", np.abs(lin - m).max() / np.abs(m).max(), 1e-9)


def K2(draws=DRAWS):
    """known answer for the partner sum, signs, factors, folding: from independent Gaussian fields with averages R the triple products grow at the rate F(0) + S(0) R + h.c.
    d<n c^H>/dt = <n'(c; n) c^H> + <n n^H>, sampled with the simulation's own products (its heights must carry the bench's degree: 14 against 10)"""
    sim, ch, sa = pair(K=2, N=14, Nv=10)
    R = answer(ch, sa.mean(PROFILE(sim.y)), smooth(ch), 5.0)
    F, S = ch.partners(R.copy(), empty(ch))
    want = F + S @ R
    want = want + herm(want)
    low = np.linalg.cholesky(R[:, 1:] + 1e-14 * np.eye(ch.n) * np.abs(R).max())
    f = [np.concatenate([ch.f[s], (ec.RY * (1 - 2 * s))[None, :, None, None] * ch.f[s][:, :, ::-1]], 2) for s in (0, 1)]
    from multiprocessing import Pool
    global _job
    P = np.polynomial.legendre
    ny = len(ch.y)

    def _job(seed):
        """fields by their values: everything through u and curl u at the simulation's heights"""
        r, tot = np.random.default_rng(seed), []
        sm, _, ss = pair(K=2, N=14, Nv=10)
        to = P.legvander(sm.y, ny - 1) @ ((P.legvander(ch.y, ny - 1) * ch.w[:, None]).T * (np.arange(ny) + 0.5)[:, None])
        D = np.stack([P.legval(sm.y, P.legder(np.eye(ny)[j])) if j else 0 * sm.y for j in range(ny)], 1) @ ((P.legvander(ch.y, ny - 1) * ch.w[:, None]).T * (np.arange(ny) + 0.5)[:, None])
        ff, dff = [np.einsum("qy,wcyn->wcqn", to, x) for x in f], [np.einsum("qy,wcyn->wcqn", D, x) for x in f]
        Kz, nz, nx = sm.Kz, sm.Kz + 1, sm.nx

        def lay(c):
            """[sample, block, wave, n] -> u, curl u on all waves, a real field"""
            u, du = np.zeros((3, sm.nq, sm.nz, nx), complex), np.zeros((3, sm.nq, sm.nz, nx), complex)
            for x, g in ((u, ff), (du, dff)):
                for t, sg in ((0, 1), (1, -1)):
                    z = sum(np.einsum("wcqn,wn->wcq", g[s], c[t, s]) for s in (0, 1)).reshape(nz, nx, 3, sm.nq)
                    z[:, :, 2] *= sg
                    for l in range(0 if t == 0 else 1, nz):  # noqa: E741
                        x[:, :, sg * l] = np.moveaxis(z[l], 0, -1)
                for l in range(1, nz):  # noqa: E741
                    x[:, :, -l, 0] = np.conj(x[:, :, l, 0])
            ikx, ikz = 1j * sm.kx[None, None], 1j * sm.kz[None, :, None]
            return u, np.stack([du[2] - ikz * u[1], ikz * u[0] - ikx * u[2], ikx * u[1] - du[0]])

        def cross(a, b):
            H = np.empty_like(a)
            sm.cross(np.ascontiguousarray(a), np.ascontiguousarray(b), H)
            return H
        for _ in range(draws // 40):
            z = r.standard_normal((2, 2, ch.nw - 1, ch.n, 2)) @ np.array([1, 1j]) / np.sqrt(2)
            c = np.zeros((2, 2, ch.nw, ch.n), complex)
            c[:, :, 1:] = np.einsum("swab,tswb->tswa", low, z)
            u, o = lay(c)
            c = ss.coefficients(u)
            n = ss.coefficients(cross(u, o))
            un, on = lay(n)
            dn = ss.coefficients(cross(u + un, o + on) - cross(u - un, o - on)) / 2
            tot.append(np.einsum("tswi,tswj->swij", dn, c.conj()) / 2 + np.einsum("tswi,tswj->swij", n, n.conj()) / 2)
        x = np.mean(tot, 0)
        return x + herm(x)
    with Pool(4) as p:
        got = np.array(p.map(_fork, range(40)))
    a, b = got[::2].mean(0) - want, got[1::2].mean(0) - want
    mult = ch.mult[None, :, None, None]
    size = (mult * np.abs(want) ** 2).sum()
    miss2, noise2 = float((mult * (a * b.conj()).real).sum() / size), float((mult * np.abs(a - b) ** 2).sum() / 4 / size)
    slope = float((mult * (got.mean(0) * want.conj()).real).sum() / size)
    print(f"K2  slope {slope:.4f}, noise of the mean {noise2**0.5:.4f}, squared miss with the noise taken out {miss2:+.1e}")
    return report("K2  slope away from 1", abs(slope - 1), 0.02) & report("K2  miss with the noise taken out", max(miss2, 0) ** 0.5, 0.03)


def _fork(i):
    return _job(1000 + i)


def K3():
    """exact linear motion over an age: the bench's exponential against the simulation's own steps with weak swirls.
    First tried with degree 16 and all degrees filled: 2.0e-4, outside the line; that field wasn't resolved (degree 28, lowest six filled: 1.2e-5, halved with the step)"""
    sim, ch, sa = pair(N=28, Nv=30)
    rough(sim, 3)
    sim.a[6:] = sim.b[6:] = 0
    sim.a *= 1e-7
    sim.b *= 1e-7
    U = sim.basis.chi @ sim.U
    sim.G = 0.0
    keep = sim.U.copy()
    c0 = sa.coefficients(sim.synth(frame=0.0)[0])
    for _ in range(400):
        sim.step(dt=2.5e-4)
        sim.U[:] = keep                                                  # the mean is held
    c1 = sa.coefficients(sim.synth(frame=0.0)[0])
    E = expm(0.1 * ch.linear(sa.mean(U)))
    return report("K3  linear motion over 0.1", np.abs(np.einsum("swab,tswb->tswa", E, c0) - c1).max() / np.abs(c1).max(), 1e-4)


def K4():
    """form 1c age by age (exact_check) against the bench's own evaluation, cap at work"""
    from turbmom.v2_bench import Form1c, evaluate, exchange
    sim, ch, sa = pair(K=3, N=16, Nv=16, Re=150.0)
    um = sa.mean(3 * PROFILE(sim.y))                                      # strong shear, so that the cap has work
    R = answer(ch, um, smooth(ch), 1.0)
    R = R * 5 / ch.total(R)
    s = np.r_[0, np.cumsum(0.02 * 1.4 ** np.arange(9))]
    want, memory = exchange(evaluate(ch, Form1c(), um, R, s), R), ec.Form1c()
    got, = ec.form(ch, memory, um, R, (s, [np.arange(len(s))]))
    info = memory.cap.info()
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        class Stop(ec.Form1c):
            def step(self, x):
                if len(self.cap.cuts) == 6:
                    raise KeyboardInterrupt
                return super().step(x)
        nets, part = (s, [np.arange(len(s))]), d + "/part.npz"
        try:
            ec.form(ch, Stop(), um, R, nets, part, 4)
        except KeyboardInterrupt:
            pass
        again, = ec.form(ch, ec.Form1c(), um, R, nets, part, 4)
    same = np.array_equal(again, got)
    print(f"K4  stopped at age 6 and gone on from the last save: {'the same bits' if same else 'DIFFERENT'}")
    ok = report("K4  age by age against the bench", np.abs(got - want).max() / np.abs(want).max(), 1e-10)
    ok &= report("K4  energy made over energy moved", abs(ch.total(got)) / (ch.mult * np.abs(np.einsum("swaa->sw", got).real)).sum() * 2, 1e-10)
    print(f"K4  the cap was at work: {info['maps']} maps, {info['uncertified']} without certificate")
    return ok and same and info["maps"] >= 50 and info["uncertified"] == 0


if __name__ == "__main__":
    names = sys.argv[1:] or ["K1", "K2", "K3", "K4"]
    good = [globals()[k]() for k in names]
    sys.exit(not all(good))
