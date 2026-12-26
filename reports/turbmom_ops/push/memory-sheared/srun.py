"""One chain of windows. python srun.py N nu S seed nwin T dt nlag outdir SET [spin]
SET names the nudges: classes of trios, a class as often as it gets independent signs, and d for the random nudge of single swirls; a final 0 adds the run without shear with all nudges (else the base alone is carried on).
   A = L,M,E,d,0    B = E,E,E,M,M,L    C = d
Every window: one field of the steady unsheared box, one set of nudges, runs from it with shear +S and -S (and 0), switched on at the moment of the nudge, same kicks of the stirring.
The run at S = 0 carries the chain on. The plane of the shear goes round xy, yz, zx from window to window. State saved after each window; a resume is bit for bit the same.
Kept of the sheared runs: answers to nudges, and two-time averages freed of the tensor part. Never formed: energy or uv of the sheared flow. Prints progress only."""
import os, sys, time
import numpy as np
from scipy import fft as sfft
from sbox import SBox
from sheory import lib, P_
LIB = lib()
ED = [0.5, 2.5, 5.0, 8.0, 12.7, 16.0, 32.0, 1e9]


class Path:
    """Dashiell's particles (fifth-order splines, grid of N/2 points a side), followed in the coordinates that move with the shear: xi_a = x_a - S t x_b"""
    def __init__(self, b):
        self.b, self.n = b, b.N // 2; g = np.arange(self.n) * (2 * np.pi / self.n); z, y, x = np.meshgrid(g, g, g, indexing="ij")
        self.X = np.stack([x, y, z]).reshape(3, -1); self.dX = np.zeros_like(self.X); self.old = None; h = 2 * np.pi / b.N; one = lambda q: 66 / 120 + 2 * (26 / 120 * np.cos(q * h) + 1 / 120 * np.cos(2 * q * h))
        self.sp = (1 / (one(b.k0[0]) * one(b.k0[1]) * one(b.k0[2]))).astype(b.rt); f = np.fft.fftfreq(self.n, 1 / self.n); self.kk = np.stack(np.meshgrid(f, f, np.arange(self.n // 2 + 1), indexing="ij")[::-1])

    def at(self, a):
        g = self.b.phys((a * self.sp).astype(self.b.ct)); c = (self.X[::-1] * (self.b.N / (2 * np.pi))) % self.b.N
        g, c = np.ascontiguousarray(g, np.float32), np.ascontiguousarray(c); o = np.empty((len(g), c.shape[1])); LIB.spline5(len(g), self.b.N, P_(g), c.shape[1], P_(c), P_(o)); return o

    def advance(self, u, d, h):
        b = self.b; k = b.k0; A = self.at(np.concatenate([u, d, np.stack([1j * k[j] * u[i] for i in range(3) for j in range(3)])])); U, J = A[:3], A[6:].reshape(3, 3, -1); D = A[3:6] + np.einsum("ijp,jp->ip", J, self.dX); self.vel = (U, D)
        W, Y = U.copy(), D.copy(); st = b.S * b.t; W[b.a] -= st * U[b.b_]; Y[b.a] -= st * D[b.b_]; old = self.old; self.old = (W, Y)
        if h:
            f, g = (1.0, 0.0) if old is None else (1.5, -0.5); old = old or (W, Y); self.X = self.X + h * (f * W + g * old[0]); self.dX = self.dX + h * (f * Y + g * old[1])

    def spec(self, v):
        """by label, made perpendicular to the present wave"""
        n, b = self.n, self.b; a = sfft.rfftn(v.reshape(3, n, n, n), axes=(1, 2, 3), norm="forward"); k = self.kk.copy(); k[b.b_] -= b.S * b.t * self.kk[b.a]; k2 = (k * k).sum(0); k2[0, 0, 0] = 1
        return a - k * (k * a).sum(0) / k2


def low(u, n):
    i = np.r_[0:n // 2, -(n // 2):0]; return u[:, i][:, :, i][:, :, :, :n // 2 + 1].astype(np.complex128)


def window(b, cl, u0, tang0, sg, S, plane, kicks, nlag, every, dt):
    """one run of one window; cl = classes of the first nudges, a further nudge is the random one of single swirls; returns the records and the last base field"""
    b.setup(S, *plane); one = len(tang0) > len(cl); pt = Path(b); n = pt.n; u, tang = u0, list(tang0); ul, dl = low(u0, n), low(tang0[-1], n); a, c = plane; k = pt.kk; k2 = (k**2).sum(0); pk = np.sqrt(k2); N = b.N
    ps = np.where((pk > 0.5) & (pk < n // 2 - 0.5) & (pk <= N / 3), np.digitize(pk, ED) - 1, 7).ravel(); pw = np.where(k[0] == 0, 1.0, 2.0); w2 = 2 * k[a] * k[c] / np.maximum(k2, 1)
    sh = lambda q: np.bincount(ps, (pw * q).ravel(), 8)[:7]; re = lambda x, y: (np.conj(x) * y).real; rec = {"F": [], "G": [], "Q": []}
    for i in range(nlag * every + 1):
        if i % every == 0: rec["F"].append([b.reading3(q, sg[j] * u, sg[j] * tang[j]) for j, q in enumerate(cl)])
        if one and i % 2 == 0:
            pt.advance(u, tang[-1], 0 if i == nlag * every else 2 * dt)
            if i % every == 0:
                V, D = (pt.spec(x) for x in pt.vel); g, q = re(dl, D).sum(0), re(ul, V).sum(0); x, y = re(dl[a], D[c]), re(dl[c], D[a])
                rec["G"].append([sh(g), sh(g * w2), sh(x + y), sh(y - x)]); rec["Q"].append([sh(q), sh(q * w2)])     # y - x: the answer G_ac - G_ca
        if i < nlag * every: u, tang = b.step(u, tang, dt, None if kicks is None else kicks[i])
    return {k: np.array(v) for k, v in rec.items()}, u


def main():
    N, nu, S, seed, nwin, T, dt, nlag, out = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
    spin = float(sys.argv[11]) if len(sys.argv) > 11 else 12.0; os.makedirs(out, exist_ok=True); b = SBox(N, nu); every = int(round(T / nlag / dt)); assert abs(every * nlag * dt / T - 1) < 1e-6 and every % 2 == 0
    cl = {"A": "L,M,E,d,0", "B": "E,E,E,M,M,L", "C": "d"}[sys.argv[10]].split(","); zero, one = "0" in cl, "d" in cl; cl = [c for c in cl if c in "LMES"]
    if sys.argv[10] == "B" and not os.path.exists(out + ".allowed"): print("set B is stopped (coordinator, 26 December): the signed trio reading counts carrying as forgetting"); return
    st = "%s/state_%d.npz" % (out, seed); w0 = 0
    if os.path.exists(st): z = np.load(st); u, w0 = z["u"], int(z["w"]); print("resumed at window", w0, flush=True)
    else:
        r = np.random.default_rng([seed, 999999]); u = b.random(r, lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k)); u = u * b.rt(np.sqrt(1.5 / b.energy(u)))
        for _ in range(int(round(spin / dt))): u, _x = b.step(u, [], dt, b.draw(r))
        np.savez(st + ".tmp.npz", u=u, w=0); os.replace(st + ".tmp.npz", st); print("spun up", flush=True)
    iw = np.rint(b.k20).astype(int); cnt = np.maximum(np.bincount(iw.ravel(), (b.w * b.keep).ravel()), 1); K2 = int((N / 3)**2 + 1e-9)
    for w in range(w0, nwin):
        if time.time() > float(os.environ.get("STOP", "inf")): print("stopped by the clock before window", w, flush=True); break
        a = time.time(); r = np.random.default_rng([seed, w]); plane = ((0, 1), (1, 2), (2, 0))[w % 3]; b.setup(0.0, *plane)
        e2 = lambda x: np.bincount(iw.ravel(), (b.w * b.keep * 0.5 * (np.abs(x)**2).sum(0)).ravel()); sp = e2(u); z = b.random(r, lambda k: k**2) * b.rt(N**1.5); d = (z * np.sqrt(sp / cnt)[iw]).astype(b.ct)
        sg = [b.signs(r) for _ in cl]; tang = [b.signed(c, u, sg[j]) for j, c in enumerate(cl)] + ([d] if one else []); kicks = None if os.environ.get("STIR") == "0" else [b.draw(r).astype(np.float32) for _ in range(nlag * every)]
        rec = {}; fin = True
        for nm, s in (("p", S), ("m", -S)) + ((("0", 0.0),) if zero else ()):
            o, end = window(b, cl, u, tang, sg, s, plane, kicks, nlag, every, dt); rec.update({x + nm: y for x, y in o.items()}); fin &= all(bool(np.isfinite(y).all()) for y in o.values())
        if not zero:
            b.setup(0.0, *plane); end = u
            for i in range(nlag * every): end, _x = b.step(end, [], dt, None if kicks is None else kicks[i])
        b.setup(0.0, *plane); eps = b.eps(u); u = end; f = "%s/w_%d_%04d" % (out, seed, w); np.savez(f + ".tmp.npz", spec=sp[:K2 + 1], specd=e2(d)[:K2 + 1], eps=eps, cl=np.array(cl), **rec); os.replace(f + ".tmp.npz", f + ".npz")
        np.savez(st + ".tmp.npz", u=u, w=w + 1); os.replace(st + ".tmp.npz", st); print("window %d done, %.0f s, finite %s" % (w, time.time() - a, fin), flush=True)


if __name__ == "__main__": main()
