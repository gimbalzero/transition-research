"""Form 1 of the rapid pressure study (reports/turbmom_ops/b1d/v2_rapid_law.md, section 4) against linear theory. No split data.
Named beforehand: S t 1, 2, 4, 8 at R = 0, -0.5, -1 (twelve states, the verdict); plane strain and axisymmetric contraction at times 1, 2, 4 (six states, same
criterion, reported beside it). All mean gradients have 2 S_ij S_ij = 1. Criterion per form: in at least three quarters of the states the rms error is below half that of 'five = 0'
(R, D, Q*), and nowhere above that of SSG's linear part."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

from turbmom_v2_rapid_law_state import B, I, M_q, M_rd, dirs, linear_theory, parts, rms, three


def strain_theory(G, times, dt=.01, nm=48, nph=96):
    """linear theory for an irrotational mean gradient, no rotation"""
    k0, w = dirs(nm, nph)
    A, k = I - np.einsum("ni,nj->nij", k0, k0), k0.copy()

    def f(k, A):
        ph = 2 * np.einsum("ni,ij,nja->na", k, G, A) / (k * k).sum(1)[:, None]
        return -k @ G, -np.einsum("ij,nja->nia", G, A) + k[:, :, None] * ph[:, None, :]
    out = {}
    for i in range(int(round(max(times) / dt))):
        a, a_ = f(k, A)
        b, b_ = f(k + dt / 2 * a, A + dt / 2 * a_)
        c, c_ = f(k + dt / 2 * b, A + dt / 2 * b_)
        d, d_ = f(k + dt * c, A + dt * c_)
        k, A = k + dt / 6 * (a + 2 * b + 2 * c + d), A + dt / 6 * (a_ + 2 * b_ + 2 * c_ + d_)
        for t in times:
            if abs((i + 1) * dt - t) < 1e-9:
                n = k / np.linalg.norm(k, axis=1)[:, None]
                out[t] = np.einsum("n,nij,nk,nl->ijkl", w, np.einsum("nia,nja->nij", A, A), n, n, optimize=True)
    return out


def phi(M, Bm):
    X = 2 * np.einsum("mn,nimj->ij", Bm, M)
    return three(X + X.T)


def stress_only(r, Bm, G, om, g1s, g3s, g4, g5):
    """G: mean gradient; om: antisymmetric part as the pressure sees it (mean plus Coriolis)"""
    b, S = r - I / 3, (G + G.T) / 2
    a = b @ S + S @ b
    P = -2 * (b * S).sum()
    return .5 * three((.8 - g3s * np.sqrt((b * b).sum())) * S + g4 * (a - np.trace(a) * I / 3) + g5 * (b @ om.T + om @ b.T) - g1s * P * b)


def states(nm=48):
    out = []
    G = np.zeros((3, 3))
    G[0, 1] = 1.
    for R in (0., -.5, -1.):
        s = dict(linear_theory(R, 8., dt=.02, every=50, nm=nm, nph=2 * nm))
        out += [("shear", f"R {R:+.1f} S t {t:.0f}", s[t], B(R), G, (G - G.T) / 2 * (1 + R)) for t in (1., 2., 4., 8.)]
    for name, g in (("plane strain", np.diag([.5, -.5, 0])), ("contraction", np.diag([1, -.5, -.5]) / 3**.5)):
        s = strain_theory(g, (1., 2., 4.), nm=nm, nph=2 * nm)
        out += [("strain", f"{name} {t:.0f}", s[t], g, g, 0 * g) for t in (1., 2., 4.)]
    return out


def verdict(err, zero, ssg):
    err, zero, ssg = map(np.array, (err, zero, ssg))
    half, worse = int((err < .5 * zero).sum()), int((err > ssg).sum())
    return f"below half of 'five = 0' in {half} of {len(err)} (needs {int(np.ceil(.75*len(err)))}), above SSG in {worse} (needs 0): " + ("PASS" if half >= .75 * len(err) and worse == 0 else "FAIL")


def table(forms, nm=48):
    """forms: name -> function(M normalised, r, d, Q, Bm, G, om) giving three numbers"""
    st, err = states(nm), {k: [] for k in forms}
    print("   state                 exact 11-22, 33, 12      | rms error x 1000: " + "  ".join(f"{k:>9s}" for k in forms))
    for kind, name, M, Bm, G, om in st:
        m, r, d, Q = parts(M)
        e = phi(m, Bm)
        for k, f in forms.items():
            err[k].append(rms(f(m, r, d, Q, Bm, G, om) - e))
        print(f"   {name:18s} " + " ".join("%+.3f" % x for x in e) + "  |            " + "  ".join(f"{1000*err[k][-1]:9.1f}" for k in forms), flush=True)
    for kind in ("shear", "strain"):
        ix = [i for i, s in enumerate(st) if s[0] == kind]
        print(f"   {kind}:")
        for k in forms:
            print(f"      {k:9s} " + verdict(*([err[j][i] for i in ix] for j in (k, "five = 0", "SSG"))))


class Eddies:
    """directions n and velocity directions e at right angles to n, isotropic weights"""

    def __init__(self, nm=40, nph=80, npol=20):
        n, w = dirs(nm, nph)
        a = np.cross(n, [.31, .52, .8])
        a /= np.linalg.norm(a, axis=1)[:, None]
        al = np.pi * np.arange(npol) / npol
        self.e = (np.cos(al)[:, None, None] * a + np.sin(al)[:, None, None] * np.cross(n, a)).reshape(-1, 3)
        self.n, self.w = np.tile(n, (npol, 1)), np.tile(w, npol) / npol
        c = np.cross(self.e, self.n)
        ee, nn = (lambda i, j: self.e[:, i] * self.e[:, j]), (lambda i, j: self.n[:, i] * self.n[:, j])
        q = lambda a, b, d: sum(c[:, i] * self.e[:, j] * self.n[:, k] for i, j, k in ((a, b, d), (a, d, b), (b, a, d), (b, d, a), (d, a, b), (d, b, a))) / 6
        # plane flow: the other components vanish by reflection in the span
        self.f = np.array([ee(0, 0), ee(1, 1), ee(0, 1), nn(0, 0), nn(1, 1), nn(0, 1), q(0, 0, 2), q(1, 1, 2), q(0, 1, 2)]).T

    def fit(self, target, use, tol=1e-9):
        """largest entropy with the given averages: Newton on the convex dual. Returns weights, or None if not reached"""
        f, x = self.f[:, use] - target[use], np.zeros(len(use))
        lw = np.log(self.w)

        def value(x):
            a = f @ x + lw
            top = a.max()
            return top + np.log(np.exp(a - top).sum())
        v = value(x)
        for _ in range(400):
            a = f @ x + lw
            p = np.exp(a - a.max())
            p /= p.sum()
            g = p @ f
            if abs(g).max() < tol:
                return p
            H = (f * p[:, None]).T @ f - np.outer(g, g)
            d = -np.linalg.solve(H + 1e-13 * np.trace(H) * np.eye(len(x)), g)
            h = 1.
            while h > 1e-10 and value(x + h * d) > v + 1e-4 * h * (g @ d) + 1e-14:
                h /= 2
            x = x + h * d
            v = value(x)
        return p if abs(g).max() < 1e-5 else None

    def M(self, p):
        return np.einsum("t,ti,tj,tk,tl->ijkl", p, self.e, self.e, self.n, self.n, optimize=True)


def least_special(E, with_q):
    def form(m, r, d, Q, Bm, G, om):
        # in strain without rotation Q* vanishes and is left at zero by symmetry
        t = np.array([r[0, 0], r[1, 1], r[0, 1], d[0, 0], d[1, 1], d[0, 1], Q[0, 0, 2], Q[1, 1, 2], Q[0, 1, 2]])
        p = E.fit(t, list(range(9 if with_q else 6)))
        return np.full(3, np.nan) if p is None else phi(E.M(p), Bm)
    return form


BASE = {"LRR": lambda m, r, d, Q, Bm, G, om: stress_only(r, Bm, G, om, 0, 0, 1.75, 1.31),
        "SSG": lambda m, r, d, Q, Bm, G, om: stress_only(r, Bm, G, om, 1.8, 1.3, 1.25, .4),
        "five = 0": lambda m, r, d, Q, Bm, G, om: phi(M_rd(r, d) + M_q(Q), Bm)}

if __name__ == "__main__":
    fine, coarse = Eddies(64, 128, 24), Eddies()
    forms = {**BASE, "form 1": least_special(fine, True), "coarse": least_special(coarse, True), "R, D only": least_special(fine, False)}
    print("Form 1: the least special set of eddies with the same R, D and Q*, beside the known forms. 'R, D only' for information. 'coarse': form 1 on fewer eddies")
    for nm in (96, 160):
        print(f"\nLinear theory on {nm} x {2*nm} directions" + ("" if nm == 160 else " (the finer one below decides)"))
        table(forms, nm)
