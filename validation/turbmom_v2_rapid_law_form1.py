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


def states():
    out = []
    G = np.zeros((3, 3))
    G[0, 1] = 1.
    for R in (0., -.5, -1.):
        s = dict(linear_theory(R, 8.))
        out += [("shear", f"R {R:+.1f} S t {t:.0f}", s[t], B(R), G, (G - G.T) / 2 * (1 + R)) for t in (1., 2., 4., 8.)]
    for name, g in (("plane strain", np.diag([.5, -.5, 0])), ("contraction", np.diag([1, -.5, -.5]) / 3**.5)):
        s = strain_theory(g, (1., 2., 4.))
        out += [("strain", f"{name} {t:.0f}", s[t], g, g, 0 * g) for t in (1., 2., 4.)]
    return out


def verdict(err, zero, ssg):
    err, zero, ssg = map(np.array, (err, zero, ssg))
    half, worse = int((err < .5 * zero).sum()), int((err > ssg).sum())
    return f"below half of 'five = 0' in {half} of {len(err)} (needs {int(np.ceil(.75*len(err)))}), above SSG in {worse} (needs 0): " + ("PASS" if half >= .75 * len(err) and worse == 0 else "FAIL")


def table(forms):
    """forms: name -> function(M normalised, r, d, Q, Bm, G, om) giving three numbers"""
    st, err = states(), {k: [] for k in forms}
    print("   state                 exact 11-22, 33, 12      | rms error: " + "  ".join(f"{k:>9s}" for k in forms))
    for kind, name, M, Bm, G, om in st:
        m, r, d, Q = parts(M)
        e = phi(m, Bm)
        for k, f in forms.items():
            err[k].append(rms(f(m, r, d, Q, Bm, G, om) - e))
        print(f"   {name:18s} " + " ".join("%+.3f" % x for x in e) + "  |            " + "  ".join(f"{err[k][-1]:9.3f}" for k in forms), flush=True)
    for kind in ("shear", "strain"):
        ix = [i for i, s in enumerate(st) if s[0] == kind]
        print(f"   {kind}:")
        for k in forms:
            print(f"      {k:9s} " + verdict(*([err[j][i] for i in ix] for j in (k, "five = 0", "SSG"))))


BASE = {"LRR": lambda m, r, d, Q, Bm, G, om: stress_only(r, Bm, G, om, 0, 0, 1.75, 1.31),
        "SSG": lambda m, r, d, Q, Bm, G, om: stress_only(r, Bm, G, om, 1.8, 1.3, 1.25, .4),
        "five = 0": lambda m, r, d, Q, Bm, G, om: phi(M_rd(r, d) + M_q(Q), Bm)}

if __name__ == "__main__":
    print("1. The known forms by the same criterion")
    table(BASE)
