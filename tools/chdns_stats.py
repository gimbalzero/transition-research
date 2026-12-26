"""Averages of a channel run from its snapshots: profiles, budgets, spectra by height, pair averages.  How to: push/truth-library/howto.md.

    python tools/chdns_stats.py RUN_DIR OUT --t0 10 [--t1 40] [--every 1]

Every snapshot is folded by the two mirrors of the flow (upper wall on lower, right on left).  Written: OUT_profiles.npz and
OUT_budget_uu, _vv, _ww, _uv.npz (each quantity [snapshot, height], so that anybody can make error bars), OUT_spectra.npz, OUT_pairs.npz.  Heights are y from the lower wall, in h.

Budget of <u_i u_j> (fluctuations; every term from its own definition, the pressure from the flow, nothing by difference):
    rate = prod + turb + pdiff + pstrain + visc - loss
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.chdns import Channel, from_file  # noqa: E402

IJ = {"uu": (0, 0), "vv": (1, 1), "ww": (2, 2), "uv": (0, 1)}
FOLD = {"uu": 1, "vv": 1, "ww": 1, "uv": -1}                                     # sign under the mirror y -> -y


class Reader:
    def __init__(self, sim):
        self.s, B, n = sim, sim.basis, sim.nq
        V = leg.legvander(sim.y, n - 1)
        inv = (V * sim.w[:, None]).T * (np.arange(n) + 0.5)[:, None]
        d = np.zeros((n, n))
        for j in range(1, n):
            c = leg.legder(np.eye(n)[j])
            d[:len(c), j] = c
        self.D = V @ d @ inv                                                     # d/dy of a profile given at the Gauss points
        # pressure: the Poisson equation in weak form on all polynomials up to degree N, by the eigenvectors of d2/dy2 (free ends)
        q = leg.legvander(sim.y, B.N) * np.sqrt(np.arange(B.N + 1) + 0.5)
        dq = self.D @ q
        self.mu, e = np.linalg.eigh((dq * sim.w[:, None]).T @ dq)
        self.q, self.dq = q @ e, dq @ e
        ends = np.array([-1.0, 1.0])
        self.qe = leg.legvander(ends, B.N) * np.sqrt(np.arange(B.N + 1) + 0.5) @ e
        self.dde = B.at(ends)[2]
        self.k2 = np.where(sim.k2 == 0, 1, sim.k2)
        self.ikx, self.ikz = 1j * sim.kx[None, None, :], 1j * sim.kz[None, :, None]

    def avg(self, f, g):
        """<f g> over the plane, fluctuations only"""
        r = np.einsum("lm,qlm,qlm->q", np.broadcast_to(self.s.weight, self.s.k2.shape), f, g.conj()).real
        return r - (f[:, 0, 0] * g[:, 0, 0].conj()).real

    def fields(self):
        """u, du/dy, pressure, rate of change of u: amplitudes [3 or 1, point, l, m] in the wall frame, exact at this instant"""
        s = self.s
        uh, oh = s.synth(frame=0.0)
        s.lib.chdns_cross(s.plan, *(x.ctypes.data for x in (uh, oh, s.H)), 1.0, s.dy.ctypes.data, 1.0, 0, None, None)
        u, o = uh.copy(), oh.copy()
        N = [np.zeros_like(s.a), np.zeros_like(s.b)]
        s.project(s.H, N)
        rate = []
        for kind, c in ((0, s.a), (1, s.b)):
            z = c.copy()
            s.advance(kind, z, 1.0, 0.0, 1.0, N[kind])
            rate.append(z - c)
        w = s.w[:, None]
        div = self.ikx * s.H[0] + self.ikz * s.H[2]
        bend = s.nu * np.tensordot(self.dde, s.a, (1, 0))                        # d(head)/dy on the walls
        rhs = (np.tensordot((self.dq * w).T, s.H[1], (1, 0)) - np.tensordot((self.q * w).T, div, (1, 0))
               + np.tensordot(self.qe.T * np.array([-1.0, 1.0]), bend, (1, 0)))
        head = np.tensordot(self.q, rhs / (np.maximum(self.mu, 0)[:, None, None] + self.k2), (1, 0))   # p + |u|^2/2
        P = [s.to_physical(f) for f in u]
        p = head - s.to_spectral(0.5 * (P[0] ** 2 + P[1] ** 2 + P[2] ** 2))
        p[:, 0, 0] = 0
        du = np.stack([self.ikx * u[1] - o[2], -self.ikx * u[0] - self.ikz * u[2], o[0] + self.ikz * u[1]])
        ut = s.synth(a=rate[0], b=rate[1], frame=0.0)[0].copy()
        return u, du, p, ut, P

    def budgets(self, u, du, p, ut, P):
        s, avg, out = self.s, self.avg, {}
        grad_mean = {0: du[0, :, 0, 0].real, 1: 0.0, 2: du[2, :, 0, 0].real}      # W is zero on average, not at one instant
        P = [f - m[:, None, None] for f, m in zip(P, u[:, :, 0, 0].real)]
        for name, (i, j) in IJ.items():
            R = avg(u[i], u[j])
            grad = [(self.ikx * u[i], self.ikx * u[j]), (du[i], du[j]), (self.ikz * u[i], self.ikz * u[j])]
            row = [self.ikx, None, self.ikz]
            strain = sum(avg(p, du[a] if b == 1 else row[b] * u[a]) for a, b in ((i, j), (j, i)))
            out[name] = R
            out[f"{name}_prod"] = -sum(grad_mean[a] * avg(u[b], u[1]) for a, b in ((i, j), (j, i)))
            out[f"{name}_turb"] = -self.D @ np.mean(P[i] * P[j] * P[1], axis=(1, 2))
            out[f"{name}_pdiff"] = -self.D @ sum(avg(p, u[b]) for a, b in ((i, j), (j, i)) if a == 1) if 1 in (i, j) else 0 * R
            out[f"{name}_pstrain"] = strain
            out[f"{name}_visc"] = s.nu * (self.D @ (self.D @ R))
            out[f"{name}_loss"] = 2 * s.nu * sum(avg(f, g) for f, g in grad)
            out[f"{name}_rate"] = avg(u[i], ut[j]) + avg(ut[i], u[j])
        return out


def fold(f, sign):
    """[point, ...] over the whole gap -> lower half, wall first, averaged with the mirrored upper half"""
    h = len(f) // 2
    return 0.5 * (f[:h] + sign * f[::-1][:h])


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("run", type=Path)
    q.add_argument("out")
    q.add_argument("--t0", type=float, default=0.0)
    q.add_argument("--t1", type=float, default=np.inf)
    q.add_argument("--every", type=int, default=1)
    q.add_argument("--pairs", type=int, nargs=2, default=(4, 8), help="pair averages for kx index up to, kz index up to")
    p = q.parse_args()
    files = sorted(p.run.glob("snap_*.npz"))[:: p.every]
    files = [f for f in files if p.t0 <= float(np.load(f)["t"]) <= p.t1]
    s: Channel = from_file(files[0])
    r = Reader(s)
    h = s.nq // 2
    rows, E = [], {k: np.zeros((h, s.Kz + 1, s.nx)) for k in IJ}
    yc = -np.cos(np.pi * (np.arange(33)) / 32)[1:-1]                             # heights of the pair averages, walls left out
    tab = s.basis.at(yc)
    mx, mz = p.pairs
    pairs = np.zeros((mz + 1, mx + 1, 3 * len(yc), 3 * len(yc)), complex)
    kx, kz = s.kx[: mx + 1][None, None], s.kz[: mz + 1][None, :, None]
    k2 = np.where(kx**2 + kz**2 == 0, 1, kx**2 + kz**2)
    mirror = np.concatenate([sg * np.ones(len(yc)) for sg in (1, -1, 1)])
    flip = np.concatenate([np.arange(len(yc))[::-1] + i * len(yc) for i in range(3)])
    side = np.concatenate([sg * np.ones(len(yc)) for sg in (1, 1, -1)])
    for f in files:
        s.load(f)
        u, du, pr, ut, P = r.fields()
        b = r.budgets(u, du, pr, ut, P)
        _, U, dU, W = s.mean()
        row = {k: fold(v, FOLD[k[:2]]) for k, v in b.items()}
        row.update(U=fold(U, 1), dU=fold(dU, -1), W=fold(W, 1), UU=fold(U**2, 1), WW=fold(W**2, 1), pp=fold(r.avg(pr, pr), 1), t=s.t,
                   wall=0.5 * s.nu * (s.basis.at(np.array([-1.0, 1.0]))[4] @ s.U) @ np.array([1.0, -1.0]),
                   Ub=0.5 * s.basis.int_chi @ s.U)
        rows.append(row)
        for k, (i, j) in IJ.items():
            e = fold((u[i] * u[j].conj()).real * s.weight, FOLD[k])
            e[:, 1:s.Kz + 1] += e[:, :s.Kz:-1]
            e[:, 0, 0] = 0                                                        # the mean flow is not a fluctuation
            E[k] += e[:, : s.Kz + 1] / len(files)
        for sg in (1, -1):                                                       # kz and its mirror
            pick = np.ix_(range(s.nv), sg * np.arange(mz + 1), range(mx + 1)), np.ix_(range(s.ne), sg * np.arange(mz + 1), range(mx + 1))
            v, dv, eta = (np.tensordot(t, c, (1, 0)) for t, c in ((tab[0], s.a[pick[0]]), (tab[1], s.a[pick[0]]), (tab[3], s.b[pick[1]])))
            q3 = np.concatenate([1j * (kx * dv - sg * kz * eta) / k2, v, 1j * (sg * kz * dv + kx * eta) / k2])
            if sg < 0:
                q3 = q3 * side[:, None, None]
            for g in (q3, mirror[:, None, None] * q3[flip]):
                pairs += np.einsum("ilm,jlm->lmij", g, g.conj()) / (4 * len(files))
    y = 1 + s.y[:h]
    info = dict(Re_tau=1 / s.nu, y=y, weight=s.w[:h])
    pack = lambda keys: {k: np.array([x[k] for x in rows]).astype(np.float64 if np.ndim(rows[0][k]) == 0 else np.float32) for k in keys}  # noqa: E731
    np.savez_compressed(p.out + "_profiles.npz", **info, **pack([k for k in rows[0] if not (k[:2] in IJ and "_" in k)]))
    for c in IJ:                                                                 # one file per stress: each stays under 5 MB
        np.savez_compressed(p.out + f"_budget_{c}.npz", **info, **pack([k for k in rows[0] if k.startswith(c + "_")]))
    at = np.unique(np.searchsorted(y, np.r_[np.array([0.5, 1, 2, 3, 5, 7, 10, 12, 15, 20, 25, 30, 40, 50, 60, 75, 90, 105, 120, 135]) * s.nu, y[-1]]))
    at = np.clip(at, 0, h - 1)
    np.savez_compressed(p.out + "_spectra.npz", Re_tau=1 / s.nu, y=y[at], kx=s.kx, kz=s.kz[: s.Kz + 1], **{k: E[k][at].astype(np.float32) for k in E})
    np.savez_compressed(p.out + "_pairs.npz", Re_tau=1 / s.nu, y=1 + yc, kx=s.kx[: mx + 1], kz=s.kz[: mz + 1], R=pairs.astype(np.complex64))
    print(f"{len(files)} snapshots, t {rows[0]['t']:.3f} to {rows[-1]['t']:.3f}: {p.out}_profiles, _budget_*, _spectra, _pairs")


if __name__ == "__main__":
    main()
