"""One chain of windows. python run.py N nu seed nwin T dt nlag outdir [spin]
Every window: at its start, four signed class nudges and one random nudge (independent for each wave) are given to the base flow; particles start on a grid.
Read at nlag+1 equal lags. Window w uses its own random numbers (seed, w), and the state is saved after each, so a resume is bit for bit the same.
Prints progress only, no values."""
import os, sys, time
import numpy as np
from scipy import fft as sfft
from scipy.ndimage import map_coordinates
from box import Box, CLASSES

ED = [0.5, 2.5, 5.0, 8.0, 12.7, 16.0, 32.0, 1e9]


class Path:
    """particles from a grid of N/2 points a side; labelled fields are read back by Fourier sums on that grid. Fifth-order splines, exact spline transform"""
    def __init__(self, b, order=5):
        self.b, self.o, self.n = b, order, b.N // 2
        g = np.arange(self.n) * (2 * np.pi / self.n); z, y, x = np.meshgrid(g, g, g, indexing="ij")
        self.X0 = np.stack([x, y, z]).reshape(3, -1); self.X = self.X0.copy(); self.dX = np.zeros_like(self.X); self.old = None
        c = {3: (2 / 3, 1 / 6), 5: (66 / 120, 26 / 120, 1 / 120)}[order]
        h = 2 * np.pi / b.N; one = lambda q: c[0] + 2 * sum(a * np.cos((j + 1) * q * h) for j, a in enumerate(c[1:]))
        self.sp = (1 / (one(b.k[0]) * one(b.k[1]) * one(b.k[2]))).astype(b.rt)
        f = np.fft.fftfreq(self.n, 1 / self.n); self.kk = np.stack(np.meshgrid(f, f, np.arange(self.n // 2 + 1), indexing="ij")[::-1])

    def at(self, a):
        """values at the particles of spectral fields a (m, ...)"""
        g = self.b.phys((a * self.sp).astype(self.b.ct)); s = self.b.N / (2 * np.pi); c = (self.X[::-1] * s) % self.b.N
        return np.stack([map_coordinates(q, c, order=self.o, prefilter=False, mode="grid-wrap") for q in g])

    def advance(self, u, d, h):
        k = self.b.k; U = self.at(u); D = self.at(d); J = self.at(np.stack([1j * k[j] * u[i] for i in range(3) for j in range(3)])).reshape(3, 3, -1)
        now = (U, D + np.einsum("ijp,jp->ip", J, self.dX)); old = self.old or now; first = self.old is None
        self.old = now; self.vel = now + (D,)
        a, c = (1.0, 0.0) if first else (1.5, -0.5)
        if h:
            self.X = self.X + h * (a * now[0] + c * old[0]); self.dX = self.dX + h * (a * now[1] + c * old[1])

    def spec(self, v):
        n = self.n; a = sfft.rfftn(v.reshape(3, n, n, n), axes=(1, 2, 3), norm="forward"); k = self.kk; k2 = (k * k).sum(0); k2[0, 0, 0] = 1
        return a - k * (k * a).sum(0) / k2


def low(b, u, n):
    """spectral field u on the smaller wave table of the particle grid (waves below n/2 only)"""
    i = np.r_[0:n // 2, -(n // 2):0]; a = u[:, i][:, :, i][:, :, :, :n // 2 + 1].astype(np.complex128)
    return a


def main():
    N, nu, seed, nwin, T, dt, nlag, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
    spin = float(sys.argv[9]) if len(sys.argv) > 9 else 12.0
    os.makedirs(out, exist_ok=True); b = Box(N, nu); every = int(round(T / nlag / dt)); assert abs(every * nlag * dt / T - 1) < 1e-6 and every % 2 == 0
    st = "%s/state_%d.npz" % (out, seed); w0 = 0
    if os.path.exists(st):
        z = np.load(st); u, w0 = z["u"], int(z["w"]); print("resumed at window", w0, flush=True)
    else:
        r = np.random.default_rng([seed, 999999]); u = b.random(r, lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k)); u = u * b.rt(np.sqrt(1.5 / b.energy(u)))
        for _ in range(int(spin / dt)):
            u, _x = b.step(u, [], dt, r)
        np.savez(st + ".tmp.npz", u=u, w=0); os.replace(st + ".tmp.npz", st); print("spun up", flush=True)
    kk = np.sqrt(b.k2); sh = np.digitize(kk, ED) - 1; sh = np.where(b.keep, sh, -1); iw = np.rint(b.k2).astype(int)
    shell = lambda q: np.bincount(np.where(sh < 0, 7, sh).ravel(), (b.w * np.where(sh < 0, 0, q)).ravel(), 8)[:7]
    dot = lambda x, y: (np.conj(x) * y).real.sum(0)
    for w in range(w0, nwin):
        a = time.time(); r = np.random.default_rng([seed, w]); pt = Path(b)
        E = shell(0.5 * dot(u, u)); amp = np.sqrt(np.maximum(np.bincount(iw.ravel(), (b.w * b.keep * 0.5 * dot(u, u)).ravel()) / np.maximum(np.bincount(iw.ravel(), (b.w * b.keep).ravel()), 1), 0))
        z = b.random(r, lambda k: k**2) * b.rt(N**1.5); d = (z * amp[iw]).astype(b.ct)
        sg = [b.signs(r) for _ in CLASSES]; tang = [b.signed(c, u, sg[j]) for j, c in enumerate(CLASSES)] + [d]; u0, d0 = u, d; n = pt.n
        pk = np.sqrt((pt.kk**2).sum(0)); ps = np.where((pk > 0.5) & (pk < n // 2 - 0.5) & (pk <= N / 3), np.digitize(pk, ED) - 1, 7); pw = np.where(pt.kk[0] == 0, 1.0, 2.0)
        psh = lambda q: np.bincount(ps.ravel(), (pw * q).ravel(), 8)[:7]; ul, dl = low(b, u0, n), low(b, d0, n)
        rec = {k: [] for k in ("F", "dF", "dE", "GE", "QE", "GL", "GLfix", "QL", "E", "eps", "spec", "cross")}
        for i in range(nlag * every + 1):
            if i % every == 0:
                pt_now = i // every
                rec["F"].append([b.reading(c, u) for c in CLASSES]); rec["dF"].append([b.reading(c, sg[j] * u, sg[j] * tang[j]) for j, c in enumerate(CLASSES)])
                rec["dE"].append([shell(dot(u, t)) for t in tang[:4]]); rec["GE"].append(shell(dot(d0, tang[4]))); rec["QE"].append(shell(dot(u0, u)))
                rec["E"].append(shell(0.5 * dot(u, u))); rec["eps"].append(b.eps(u)); rec["spec"].append(np.bincount(iw.ravel(), (b.w * b.keep * 0.5 * dot(u, u)).ravel(), int((N / 3)**2) + 1)[:int((N / 3)**2) + 1])
            if i % 2 == 0:
                last = i == nlag * every; pt.advance(u, tang[4], 0 if last else 2 * dt)
                if i % every == 0:
                    V, D, Df = (pt.spec(x) for x in pt.vel); rec["QL"].append(psh(dot(ul, V))); rec["GL"].append(psh(dot(dl, D))); rec["GLfix"].append(psh(dot(dl, Df)))
            if i < nlag * every:
                u, tang = b.step(u, tang, dt, None if os.environ.get("STIR") == "0" else r)
        np.savez("%s/w_%d_%04d.tmp.npz" % (out, seed, w), d2=shell(dot(d0, d0)), **{k: np.array(v) for k, v in rec.items()}); os.replace("%s/w_%d_%04d.tmp.npz" % (out, seed, w), "%s/w_%d_%04d.npz" % (out, seed, w))
        np.savez(st + ".tmp.npz", u=u, w=w + 1); os.replace(st + ".tmp.npz", st)
        print("window %d done, %.0f s, finite %s" % (w, time.time() - a, bool(np.isfinite(b.energy(u)))), flush=True)


if __name__ == "__main__":
    main()
