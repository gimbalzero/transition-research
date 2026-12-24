"""Runs the fifth form in a plane channel to a steady state (plan: reports/turbmom_ops/ideas/v2_first_channel_plan.md), with saves that resume bit-identically.

    python tools/v2_plane_run.py OUT --re-tau 150 --size coarse --start strong-1        # start again with the same line to resume
    python tools/v2_plane_run.py OUT --resume-test                                       # tiny case, no channel of interest: 4 steps = 2 + 2 steps

Refuses a real run unless OUT/allowed.txt exists (written by the coordinator after the judge's ruling)."""
import argparse
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "src"), HERE]
from turbmom.v2_plane import Plane, herm  # noqa: E402

SIZES = {"tiny": (6, 6, 7, 6), "coarse": (24, 24, 28, 16), "wide": (48, 48, 28, 16), "fine": (32, 32, 40, 24)}        # Nx, Nz, wall-normal modes, values of s
STARTS = {"weak-1": (0.1, 1), "strong-1": (10.0, 1), "strong-2": (10.0, 2), "developed": (4.0, 3)}  # fluctuation energy / u_tau^2, seed


def begin(p, start, re):
    """laminar flow (or, for "developed", a made-up blunt profile) plus smooth random solenoidal motion, mirror symmetric"""
    e, seed = STARTS[start]
    r = np.random.default_rng(seed)
    f = np.r_[np.exp(-0.3 * np.arange(p.M - p.Nd)), np.exp(-0.3 * np.arange(p.Nd))]
    R, at = np.zeros((p.nw, p.M, p.M), complex), {(a, b): m for m, (a, b) in enumerate(zip(p.ix, p.iz))}
    for m in range(p.nw):
        if p.iz[m] == 0 and p.ix[m] < 0:
            continue
        x = (r.normal(size=(p.M, 4)) + 1j * r.normal(size=(p.M, 4))) * f[:, None] / (1 + p.k2[m] / 16)
        R[m] = (x @ herm(x)) * (p.keepF != 0)
        if p.iz[m] == 0:
            R[at[-p.ix[m], 0]] = R[m].conj()
    shape = 1 - p.y ** 2 if start != "developed" else (1 - p.y ** 8) * 16 / (re / 2)
    return R * e / p.energy(R), (p.phi.T * p.w) @ (re / 2 * shape)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("out")
    a.add_argument("--re-tau", type=float, default=150.0)
    a.add_argument("--size", choices=SIZES, default="coarse")
    a.add_argument("--start", choices=STARTS, default="strong-1")
    a.add_argument("--dt", type=float, default=0.02)
    a.add_argument("--t-end", type=float, default=30.0)
    a.add_argument("--box", type=float, default=1.0, help="box length and width in units of 2 pi x pi")
    a.add_argument("--continue-from", default="", help="state.npz of a finished run of the same size, box and Re_tau, continued with this --dt")
    a.add_argument("--save-min", type=float, default=20.0)
    a.add_argument("--stop-after", type=int, default=0, help="steps in this start; 0: no limit")
    a.add_argument("--resume-test", action="store_true")
    o = a.parse_args()
    os.makedirs(o.out, exist_ok=True)
    if o.resume_test:
        o.size, o.re_tau, o.t_end, o.dt, o.start = "tiny", 20.0, 0.04, 0.01, "strong-1"
        x = [go(o, os.path.join(o.out, "one.npz"), 0, True), go(o, os.path.join(o.out, "two.npz"), 2, True), go(o, os.path.join(o.out, "two.npz"), 0, True)]
        print("resume bit-identical:", all(np.array_equal(u, v) for u, v in zip(x[0], x[2])))
        return
    if not os.path.exists(os.path.join(o.out, "allowed.txt")):
        sys.exit("not allowed: no allowed.txt in the output directory")
    from b1d_row_guard import RowGuard
    guard = RowGuard("v2 plane run")
    with guard.solve("plane", Re_tau=o.re_tau) as s:
        R, U, _, _, ub, why = go(o, os.path.join(o.out, "state.npz"), o.stop_after, False)
        s.result(Re_tau=o.re_tau, Re_b=ub * o.re_tau) if why == "steady" else s.failed(why)
    guard.close()


def go(o, path, limit, quiet):
    Nx, Nz, Nv, ns = SIZES[o.size]
    p = Plane(Nx, Nz, 2 * np.pi * o.box, np.pi * o.box, Nv, 1 / o.re_tau, ns=ns, mirror=True, single=o.size != "tiny")
    tag = f"{o.re_tau} {o.size} {o.start} {o.dt} {o.box}"
    if os.path.exists(path):
        z = np.load(path)
        assert str(z["tag"]) == tag, "saved run is another case"
        R, U, p.h, n, hist = z["R"], z["U"], z["h"], int(z["n"]), z["hist"].tolist()
    else:
        (R, U), n, hist = begin(p, o.start, o.re_tau), 0, []
        if o.continue_from:
            z = np.load(o.continue_from)
            assert str(z["tag"]).split()[:2] + str(z["tag"]).split()[4:] == tag.split()[:2] + tag.split()[4:], "not the same case"
            R, U, p.h = z["R"], z["U"], z["h"]
        p.settle(R)

    def save():
        np.savez(path + ".tmp.npz", R=R, U=U, h=p.h, n=n, hist=np.array(hist), tag=tag)
        os.replace(path + ".tmp.npz", path)

    first, last, why = n, time.time(), "time over"
    while n * o.dt < o.t_end - 1e-9:
        def total(R, U):
            return float(p.energy(R) + U @ U / 2)

        def gain(R, U):
            """driving minus dissipation"""
            return float(p.w @ (p.phi @ U) - p.nu * (p.mu * U ** 2).sum() - p.energy(p.stokes @ R + R @ p.stokes))

        e0, g0 = total(R, U), gain(R, U)
        R, U = p.step(R, U, o.dt, second=True)
        n += 1
        ub, e = float(p.w @ (p.phi @ U)) / 2, float(p.energy(R))
        low = np.linalg.eigvalsh(R).min() / np.abs(R).max()
        # stress share: 1 if the turbulent stress carries all of the total stress -y, 0 in laminar flow
        share = float(p.w @ (p.uv(R) * p.y)) * 1.5
        miss = (total(R, U) - e0) - o.dt * (g0 + gain(R, U)) / 2
        hist.append([n * o.dt, ub, e, share, p.lag, miss, low, o.dt * 2 * ub])
        if not quiet:
            print("t %.3f  bulk %.4f  energy %.5g  stress share %.4f  h off %.1e  budget miss %.1e  lowest %.1e" % tuple(hist[-1][:7]), flush=True)
        H = np.array(hist)
        back = H[H[:, 0] >= n * o.dt - 3 - 1e-9]
        if not np.isfinite(e) or e > 1e4:
            why = "grew without limit"
            break
        if low < -1e-8:
            why = "negative energy"
            break
        five = H[H[:, 0] >= n * o.dt - 5 - 1e-9]
        if n * o.dt > 6 and np.abs(five[:, 3]).max() < 0.01 and (np.diff(five[:, 2]) < 0).all():
            why = "turbulence died"
            break
        if n * o.dt > 6 and np.ptp(back[:, 1]) < 2e-3 * ub and np.ptp(back[:, 2]) < 5e-3 * e:
            why = "steady"
            break
        if o.continue_from and n * o.dt >= 3 - 1e-9:
            why = "continued"
            break
        if limit and n - first >= limit:
            why = "stopped on request"
            break
        if time.time() - last > 60 * o.save_min:
            save()
            last = time.time()
    save()
    if not quiet:
        print("END:", why)
        H = np.array(hist)
        for name, part in (("last 3 units", H[H[:, 0] > n * o.dt - 3 - 1e-9]), ("whole run", H)):
            lag, miss = part[:, 4].max(), abs(part[:, 5].sum()) / part[:, 7].sum()
            print("%s: largest distance of h from its equation %.2e; |sum of budget misses| / work of the driving %.2e; largest miss in one step %.2e of that step's work"
                  % (name, lag, miss, np.abs(part[:, 5] / part[:, 7]).max()))
            if name == "last 3 units":
                print("COUNTS:", "yes" if lag < 0.01 and miss < 0.01 else "no")
    return R, U, p.h, np.array(hist), hist[-1][1], why


if __name__ == "__main__":
    main()
