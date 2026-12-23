"""T-ID and T-ROT: reports/turbmom_ops/b1d/v2_tid.md. Which pressure constants does shear without rotation leave open?
Shared code. The two runs on real data are in reports/turbmom_ops/b1d/screens/tid_run.py and need a judge report.
Made-up data: turbmom_v2_tid_madeup.py, turbmom_v2_tid_rotation.py.
b: 11 stream, 22 gradient, 12. S = 1, time in S t, x = eps/(S k). R = 2 Omega/S, R = -1 is zero absolute vorticity.
Pressure term: -(g1 eps + g1s P) b + g2 eps (bb)' + k [(0.8 - g3s |b|) S + g4 (bS + Sb)' + g5 (bW^T + Wb^T)]."""
import csv
import os
import re

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import block_diag, solve_triangular
from scipy.optimize import brentq, least_squares
from scipy.stats import chi2

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "data")
NAMES = ("g1", "g1s", "g3s", "g4", "g5")
SSG, LRR = np.array([3.4, 1.8, 1.3, 1.25, .40]), np.array([3.6, 0, 0, 2 * (9 * .52 + 6) / 11, 2 * (10 - 7 * .52) / 11])
LO, HI = np.zeros(5), np.array([10, 6, 4, 4, 8 / 3])
GAP = abs(SSG - LRR)                                  # the rule's yardstick for g1s, g3s, g4, g5
STARTS = (SSG, LRR, np.array([2.0, 1.0, .5, 1.6, .8]), np.array([1.0, 3.0, 2.0, .8, .3]))
SP, SR, NOISE = np.array([.026, .025, .010]), .010, .010   # paper, run, station
DT, HALF, WANDER, TAU = .2, 3.0, .5, 4.0        # WANDER: share of the paper variance that drifts within a run, over TAU shear times
DCHI, ADEQUATE = 3.84, 1.3
SLOW, PENALTY, COUNT = 10., 7.81, .15             # gate, changes 1 and 3


def rate(b, x, g, R):
    """db/dt; b [3, ...], constants g [6, ...] with g2 last."""
    b11, b22, b12 = b
    g1, g1s, g3s, g4, g5, g2 = g
    b33 = -b11 - b22
    p = -2 * b12
    size = np.sqrt(b11**2 + b22**2 + b33**2 + 2 * b12**2)
    a, w = -(g1 * x + g1s * p), (1 + R) / 2
    t3 = size**2 / 3
    P = -4 * (1 + R) * b12, 4 * R * b12, -2 * (1 + R) * (b22 + 1 / 3) + 2 * R * (b11 + 1 / 3)
    f = (a * b11 + g4 * b12 / 3 + 2 * g5 * w * b12 + g2 * x * (b11**2 + b12**2 - t3),
         a * b22 + g4 * b12 / 3 - 2 * g5 * w * b12 + g2 * x * (b22**2 + b12**2 - t3),
         a * b12 + (.8 - g3s * size) / 2 + g4 * (b11 + b22) / 2 + g5 * w * (b22 - b11) + g2 * x * b12 * (b11 + b22))
    return np.array([(P[0] + f[0] - 2 / 3 * x) / 2 - (b11 + 1 / 3) * (p - x),
                     (P[1] + f[1] - 2 / 3 * x) / 2 - (b22 + 1 / 3) * (p - x), (P[2] + f[2]) / 2 - b12 * (p - x)])


def equilibrium(g, pe):
    """Steady plain shear at given P/eps: closed form (what_a_rule_needs.md, section 3), then Newton (needed for g2)."""
    g1, g1s, g3s, g4, g5, g2 = g
    l = np.maximum((g1 + g1s * pe + 2 * (pe - 1)) / pe, .05)
    m, e = 1 - g5 / 2, g4 / 2 - 1
    D, E = 2 * m / l, -2 / 3 * e / l
    q = 4 / 15 - 2 / l * (m * m - e * e / 3)
    u = np.maximum(q / 2 / l, 1e-4)
    for _ in range(30):
        u = np.maximum((q + g3s * np.sqrt(D * D / 2 + 1.5 * E * E + 2 * u) / 2) / (2 * l), 1e-4)
    b = np.array([(E + D) / 2, (E - D) / 2, -np.sqrt(u)])
    f = lambda c: rate(c, -2 * c[2] / pe, g, 0.)
    for _ in range(4):
        r = f(b)
        J = np.stack([(f(b + 1e-6 * np.eye(3)[i].reshape(3, *[1] * (b.ndim - 1))) - r) / 1e-6 for i in range(3)], 1)
        J, r2 = np.moveaxis(J, (0, 1), (-2, -1)), np.moveaxis(r, 0, -1)[..., None]
        ok = abs(np.linalg.det(J)) > 1e-8
        s = np.where(ok[..., None, None], np.linalg.solve(np.where(ok[..., None, None], J, np.eye(3)), r2), 0)[..., 0]
        b = b - np.clip(np.moveaxis(s, -1, 0), -.03, .03)
    return b


class Problem:
    """sources: dicts name, group (sharing the paper effect), t, b [n, 3], Re [n], R, noise; x [n] for histories, or pe for a steady state."""

    def __init__(self, sources, dt=DT, extra=False, wander=WANDER, trend=1):
        self.src, self.dt, self.extra = sources, dt, extra
        self.hist = [s for s in sources if "x" in s]
        self.st = [s for s in sources if "pe" in s]
        T = max([s["t"][-1] for s in self.hist])
        self.n = int(round(T / dt)) + 1
        half = np.arange(2 * self.n + 1) * dt / 2
        self.X = np.array([np.exp(PchipInterpolator(s["t"], np.log(s["x"]))(np.clip(half, s["t"][0], s["t"][-1]))) for s in self.hist]).T
        self.R = np.array([s["R"] for s in self.hist])
        self.b0 = np.array([s["b"][0] for s in self.hist]).T
        self.pe = np.array([s["pe"] for s in self.st])
        y, C, z, own, grp, blocks = [], [], [], [], [], []
        for s in self.hist + self.st:
            k = "x" in s
            t, b, Re = (s["t"][1:], s["b"][1:], s["Re"][1:]) if k else (np.array([99.]), s["b"][None], np.array([s["Re"]]))
            h = 1 - np.exp(-(t - (s["t"][0] if k else 0)) / HALF)
            y.append(b.T.ravel())
            for c in range(3):
                own += [(s["name"], s["group"], c)] * len(t)
                z += [[(32 / r)**trend * a * (c == j) for j in range(3)] for r, a in zip(Re, h)]
                grp += list(h)
                blocks.append(np.diag(np.full(len(t), s["noise"]**2)) + np.outer(h, h) * (SR**2 + wander * SP[c]**2 * np.exp(-abs(t[:, None] - t) / TAU)))
        h = np.array(grp)
        g = np.array([hash_(o[1:]) for o in own])
        sp = np.array([SP[o[2]] for o in own])
        C = block_diag(*blocks) + (g[:, None] == g[None]) * np.outer(h * sp, h * sp) * (1 - wander)
        self.L = np.linalg.cholesky(C)
        self.y, self.own = np.concatenate(y), own
        self.Z, self.args = np.array(z), dict(dt=dt, extra=extra, wander=wander, trend=trend)
        self.Q, self.U = np.linalg.qr(solve_triangular(self.L, self.Z, lower=True))
        self.dof = len(self.y) - 3 - 5 - extra

    def model(self, P):
        """P [m, 5 or 6] -> predictions [m, N]"""
        P = np.atleast_2d(P)
        if P.shape[1] == 5:
            P = np.hstack([P, np.zeros((len(P), 1))])
        g = P.T[:, :, None]
        b = np.repeat(self.b0[:, None], len(P), 1)
        out, h = [b], self.dt
        for i in range(self.n - 1):
            x0, x1, x2 = self.X[2 * i], self.X[2 * i + 1], self.X[2 * i + 2]
            k1 = rate(b, x0, g, self.R)
            k2 = rate(b + h / 2 * k1, x1, g, self.R)
            k3 = rate(b + h / 2 * k2, x1, g, self.R)
            k4 = rate(b + h * k3, x2, g, self.R)
            b = np.clip(b + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), -.7, .7)
            out.append(b)
        out = np.array(out)                            # time, component, set, run
        parts = []
        for j, s in enumerate(self.hist):
            q = s["t"][1:] / h
            i = np.minimum(q.astype(int), self.n - 2)
            f = (q - i)[:, None, None]
            v = out[i, :, :, j] * (1 - f) + out[i + 1, :, :, j] * f
            parts.append(np.concatenate([v[:, c] for c in range(3)]))
        if self.st:
            e = equilibrium(g, self.pe)
            parts += [e[:, :, j] for j in range(len(self.st))]
        return np.concatenate(parts).T

    def white(self, P):
        r = solve_triangular(self.L, (self.model(P) - self.y).T, lower=True)
        return (r - self.Q @ (self.Q.T @ r)).T

    def trend(self, p):
        """Fitted Reynolds-number trend of b11, b22, b12, per unit of (32/Re_lambda)^power."""
        r = solve_triangular(self.L, self.y - self.model(p)[0], lower=True)
        return solve_triangular(self.U, self.Q.T @ r)

    def misfit(self, p):
        return float((self.white(p)[0]**2).sum())

    def slow(self):
        """The runs whose S k/eps never exceeds 10, with the steady states (gate, change 1)."""
        return Problem([s for s in self.src if "x" not in s or 1 / s["x"].min() <= SLOW], **self.args)

    def fit(self, start, fixed=None):
        """Least squares inside the bounds; fixed = (index, value)."""
        lo, hi = (np.append(LO, -10), np.append(HI, 10)) if self.extra else (LO, HI)
        free = [i for i in range(len(lo)) if fixed is None or i != fixed[0]]
        full = np.clip(np.array(start, float), lo + 1e-6, hi - 1e-6)
        if fixed:
            full[fixed[0]] = fixed[1]

        def both(v):
            q = np.repeat(full[None], len(free) + 1, 0)
            q[:, free] = v
            d = np.where(v + 1e-5 < hi[free], 1e-5, -1e-5)
            for j, i in enumerate(free):
                q[j + 1, i] += d[j]
            r = self.white(q)
            return r[0], ((r[1:] - r[0]) / d[:, None]).T
        keep = {}

        def fun(v):
            keep["v"], keep["r"] = v.copy(), both(v)
            return keep["r"][0]
        jac = lambda v: keep["r"][1] if np.array_equal(v, keep["v"]) else both(v)[1]
        s = least_squares(fun, full[free], jac, bounds=(lo[free], hi[free]), x_scale=1., ftol=1e-7, xtol=1e-7, max_nfev=80)
        full[free] = s.x
        return 2 * s.cost, full

    def best(self, starts=STARTS):
        f = [self.fit(np.append(s, 0) if self.extra else s) for s in starts]
        self.costs = sorted(c for c, _ in f)
        return min(f, key=lambda q: q[0])

    def intervals(self, best=None):
        """95% profile interval of each constant, cut at the bounds; widened by sqrt(chi2/dof) where that exceeds 1."""
        c0, p0 = best or self.best()
        lim = c0 + DCHI * max(1., c0 / self.dof)
        out, self.kept, self.path = [], [p0], []        # path[i]: the refitted sets met along the interval of constant i
        r = self.white(np.vstack([p0, p0 + 1e-5 * np.eye(len(p0))[:5]]))
        cov = np.linalg.pinv(((r[1:] - r[0]) / 1e-5) @ ((r[1:] - r[0]) / 1e-5).T)
        for i in range(5):
            ends, first = [], len(self.kept)
            for sgn, edge in ((-1, LO[i]), (1, HI[i])):
                if abs(edge - p0[i]) < 1e-4:
                    ends.append(edge)
                    continue
                want, a, fa, qa, far = np.sqrt(lim - c0), p0[i], 0., p0, None
                v = p0[i] + sgn * max(np.sqrt(cov[i, i]) * want, 1e-3)
                for _ in range(12):                    # secant on sqrt(misfit - smallest), kept between the last inside and outside points
                    v = min(v, edge) if sgn > 0 else max(v, edge)
                    c, q = self.fit(qa, (i, v))
                    fv = np.sqrt(max(c - c0, 0))
                    if fv <= want:
                        a, fa, qa = v, fv, q
                        self.kept.append(q)
                        if v == edge or want - fv < .03 * want:
                            break
                        v = a + sgn * max((want - fa) / max(fa, .1) * abs(a - p0[i]), 1e-3) if far is None else a + (far[0] - a) * (want - fa) / (far[1] - fa)
                    else:
                        far = (v, fv)
                        v = a + (v - a) * min(max((want - fa) / (fv - fa) * .98, .1), .95)
                    if far is not None and abs(far[0] - a) < .01 * GAP[i]:
                        break
                ends.append(a)
            out.append(ends)
            self.path.append([p0] + self.kept[first:])
        return c0, p0, np.array(out)


def hash_(o):
    return sum(ord(c) * 131**i for i, c in enumerate(str(o))) % (2**61 - 1)


def outcome(pb):
    """The rule of the page with the gate's changes 1 to 3, for one form of the trend. Returns a dict."""
    c0, p0, iv = pb.intervals()
    s = pb.slow()
    chi, pen = c0 / pb.dof, s.misfit(p0) - s.best()[0]
    f = min(1., np.sqrt(chi))
    move = f * along(pb)[:, [0, 4]]                    # lower end, b12(-1/2)/b12(0), both at P/eps 1.56
    named = [i for i in (1, 2, 3, 4) if f * (iv[i, 1] - iv[i, 0]) >= GAP[i]]
    counts = [i for i in named if move[i].max() >= COUNT]
    if chi > ADEQUATE or pen > PENALTY:
        word = "MISFIT"
    else:
        word = "FIXED" if not named else "OPEN, COUNTED" if counts else "OPEN, NOT COUNTED"
    return dict(word=word, chi=chi, penalty=pen, factor=f, p=p0, iv=iv, cost=c0, move=move, named=[NAMES[i] for i in named],
                counts=[NAMES[i] for i in counts], trend=pb.trend(p0))


def stage_one(src, **k):
    """Both forms of the Reynolds-number trend (gate, change 4)."""
    a, b = (outcome(Problem(src, trend=n, **k)) for n in (1, 2))
    return (a["word"] if a["word"] == b["word"] else "UNDECIDED"), a, b


def derived(p, pe=1.56):
    """window ends at P/eps = pe, share of the pipe's source, l at P/eps 1 and 1.66 (l(1) answers to g1 against g1s)."""
    g1, g1s, g3s, g4, g5 = p[:5]
    l = lambda x: (g1 + g1s * x + 2 * (x - 1)) / x
    e, L = g4 / 2 - 1, max(l(pe), .05)
    u = max(e * e / 3 + L / 2 * 4 / 15, 0)
    for _ in range(60):
        s = np.sqrt(2 * u / L**2 + 1.5 * (2 / 3 * e / L)**2)
        u = max(e * e / 3 + L / 2 * (4 / 15 + g3s * s / 2), 0)
    M = np.sqrt(u)
    return np.array([-1 + (1 - M) / (2 - g5 / 2), -1 + (1 + M) / (2 - g5 / 2), g5 / 4 + .31 * g4 / 4, l(1.), l(1.66)])


def shear_stress(p, R, pe):
    """|b12| of the equilibrium at rotation R and P/eps = pe; 0 where there is none (what_a_rule_needs.md, section 3)."""
    g1, g1s, g3s, g4, g5 = p[:5]
    l = max((g1 + g1s * pe + 2 * (pe - 1)) / pe, .05)
    m, e = (2 - g5 / 2) * (1 + R) - 1, g4 / 2 - 1
    D, E, u = 2 * m / l, -2 / 3 * e / l, .02
    for _ in range(200):
        u = max((4 / 15 + g3s * np.sqrt(D * D / 2 + 1.5 * E * E + 2 * u) / 2 - 2 / l * (m * m - e * e / 3)) / (2 * l), 0)
    return np.sqrt(u)


MEASURES = ("lower end, P/eps 1.56", "upper end, P/eps 1.56", "lower end, P/eps 1", "upper end, P/eps 1", "b12(-1/2)/b12(0), P/eps 1.56", "b12(-1/2)/b12(0), P/eps 1")


def rotation(p):
    """How a set answers to rotation in homogeneous turbulence, by algebra. No rotating data. At one P/eps nothing answers to g1
    against g1s; the two values of P/eps together do."""
    a, b = derived(p, 1.56), derived(p, 1.)
    q = [shear_stress(p, -.5, x) / max(shear_stress(p, 0., x), 1e-6) for x in (1.56, 1.)]
    return np.array([a[0], a[1], b[0], b[1], *q])


def along(pb):
    """[constant, measure]: largest minus smallest value along each 95% interval, the other constants refitted."""
    return np.array([np.ptp([rotation(q) for q in path], 0) for path in pb.path])


# ---------------------------------------------------------------- real data: only through the gate
NUM = re.compile(r"[-+]?(\d+\.?\d*|\.\d+)([eEdD][-+]?\d+)?$")


def table(path, n):
    rows = [ln.split() for ln in open(os.path.join(DATA, path), errors="replace")]
    return np.array([[float(v.replace("D", "E")) for v in t] for t in rows if len(t) == n and all(NUM.match(v) for v in t)])


def from_stress(u, v, w, uv):
    q = u + v + w
    return np.array([u / q - 1 / 3, v / q - 1 / 3, -abs(uv) / q if np.all(uv <= 0) else uv / q]).T


def shear_sources():
    """Every held source of uniform shear without rotation, and the channel's log layer."""
    out = []
    hist = lambda name, group, t, b, x, Re, R=0., noise=NOISE: out.append(dict(name=name, group=group, t=t, b=b, x=x, Re=Re, R=R, noise=noise))
    lam = lambda k, nu, eps: np.sqrt(20 / 3 * k * k / (nu * eps))
    for r in "uwx":
        p = f"homogeneous_shear_rogers_moin1987/hom23{r}U.dat"
        txt = open(os.path.join(DATA, p)).read()
        S, nu = (float(re.search(rf"{w} *= *([\d.]+)", txt).group(1)) for w in ("SHEAR", "VISCOS"))
        d = table(p, 6)
        d = d[d[:, 0] <= 16]
        k = d[:, 1:4].sum(1) / 2
        hist(f"Rogers & Moin {r}", "RM", d[:, 0], from_stress(*d[:, 1:5].T), d[:, 5] / k / S, lam(k, nu, d[:, 5]))
    d = table("agard_ar345_homogeneous/HOM24/velocity.dat", 8)
    hist("HOM24", "Sarkar", d[:, 0], d[:, 3:6], 1 / d[:, 6], d[:, 7])
    txt = open(os.path.join(DATA, "agard_ar345_homogeneous/HOM25/moonlee.dat")).read().split("FIELD ID\n")[1:]

    def f(s, key):
        out = []
        for v in re.split(rf"\n ?{key} *:?\n", s)[1].split():
            if not NUM.match(v):
                break
            out.append(float(v))
        return np.array(out[:6])
    St = np.array([f(s, "TOTAL SHEAR")[0] for s in txt if "TOTAL SHEAR" in s])
    B = np.array([f(s, "bij") for s in txt if "TOTAL SHEAR" in s])
    Rs = np.array([f(s, "Rij") for s in txt if "TOTAL SHEAR" in s])
    Dd = np.array([f(s, "Dij") for s in txt if "TOTAL SHEAR" in s])
    nu = np.array([f(s, "FLUID")[0] for s in txt if "TOTAL SHEAR" in s])
    S = 10.                                           # dU1/dx2 in the file's "Ui,j"
    k, eps = Rs[:, [0, 3, 5]].sum(1) / 2, Dd[:, [0, 3, 5]].sum(1) / 2
    hist("HOM25", "Lee", St, B[:, [0, 3, 1]], eps / k / S, lam(k, nu, eps))
    out += brethouwer((0.,))
    d = table("agard_ar345_homogeneous/HOM20/hom20a.dat", 11)
    k = d[:, 3:6].sum(1) / 2                          # dU3/dx2: stream 3 (w), gradient 2 (v), span 1 (u)
    b = np.array([d[:, 5] / 2 / k - 1 / 3, d[:, 4] / 2 / k - 1 / 3, d[:, 6] / 2 / k]).T
    hist("HOM20", "Leuchter", d[:, 1], b, d[:, 7] / k / 34., lam(k, 1.5e-5, d[:, 7]), noise=.03)
    from turbmom_v2_route_a_screen import sources
    old = sources()
    for name, group, Re in (("Tavoularis & Corrsin", "TC", 200.), ("Tavoularis & Karnik A", "TK", 200.), ("Tavoularis & Karnik G", "TK", 200.)):
        s = old[name]
        out.append(dict(name=name, group=group, b=s[:3], pe=s[3], Re=Re, noise=NOISE))
    q = "wall_budget_dns/channel_lee_moser/LM_Channel_5200_"
    rd = lambda n: np.loadtxt(os.path.join(DATA, q + n), comments="%")
    v, m, e = rd("vel_fluc_prof.dat"), rd("mean_prof.dat"), rd("RSTE_k_prof.dat")
    w = (v[:, 1] >= 200) & (v[:, 0] <= .15)
    k = v[w, 8]
    b = np.array([v[w, 2] / 2 / k - 1 / 3, v[w, 3] / 2 / k - 1 / 3, v[w, 5] / 2 / k])
    ly = np.log(v[w, 1])
    mean = lambda a: np.trapezoid(a, ly) / (ly[-1] - ly[0])
    out.append(dict(name="log layer", group="LM", b=np.array([mean(a) for a in b]), pe=mean(e[w, 2] / abs(e[w, 7])),
                    Re=mean(np.sqrt(20 / 3 * k * k / abs(e[w, 7]))), noise=NOISE))
    return out


def brethouwer(rates, which="mid"):
    d = os.path.join(DATA, "rotating_homogeneous_shear_brethouwer2005")
    rd = lambda n: list(csv.DictReader(l for l in open(os.path.join(d, n)) if l[0] != "#"))
    sh = {(r["quantity"], float(r["R"]), r["series"], float(r["St"])): float(r["value"]) for r in rd("shear.csv")}
    en = {(float(r["R"]), r["series"], float(r["St"])): (float(r["Sk_over_eps_low"]), float(r["Sk_over_eps_high"])) for r in rd("energy.csv")}
    out = []
    for R in rates:
        for a in "AB":
            t = np.array(sorted(k[3] for k in sh if k[:3] == ("b11", R, a)))
            g = lambda q: np.array([sh[q, R, a, s] for s in t])
            sk = [(18., 18.)] + [en[R, a, s] for s in t[1:]]
            sk = np.array([dict(low=lo, high=hi, mid=np.sqrt(lo * hi))[which] for lo, hi in sk])
            b = np.array([g("b11"), -g("b11") - g("b22"), g("b13")]).T      # the paper's 2 is the span, 3 the gradient
            K = g("K")
            out.append(dict(name=f"Brethouwer {R:+.1f} {a}", group="B" if R == 0 else f"B{R:+.1f}", t=t, b=b, x=1 / sk,
                            Re=32 * np.sqrt(np.maximum(K * sk / 18, .05)), R=R, noise=NOISE))
    return out


ROT = (-.5, -1., -1.5, .5)


def beside(p):
    """HOM12, HOM14, HOM27: rms error of the stresses over q2, started from the first station. Tests, never fitted, no verdict."""
    from turbmom_v2_route_a_screen import duct_error, ducts
    g = dict(zip(NAMES, p[:5]))
    out = {n: duct_error(c, g, 20)[0] for n, c in ducts().items()}
    err = []
    for c in "ABCDEF":
        d = table(f"curved_shear_holloway_tavoularis1992/HOM27{c}.DAT", 10)
        d = d[np.argsort(d[:, 2])]
        s = d[:, 0].mean()                             # (U/Rc)/(dU/dn): turning axes act like R = 2 s/(1 - s), effective shear dU/dn (1 - s)
        t = (d[:, 2] - d[0, 2]) * (1 - s)
        b = np.array([d[:, 4] - 1 / 3, d[:, 5] - 1 / 3, -abs(d[:, 7])]).T
        x = np.maximum(-2 * b[:, 2] - np.polyfit(t, np.log(d[:, 9]), 1)[0], .02)
        m = Problem([dict(name=c, group=c, t=t, b=b, x=x, Re=np.full(len(t), 200.), R=2 * s / (1 - s), noise=NOISE)], dt=.02)
        err.append(m.model(p)[0] - m.y)
    out["HOM27"] = np.sqrt(np.mean(np.concatenate(err)**2))
    return out


def show(name, pb, o=None):
    o = o or outcome(pb)
    p0, iv = o["p"], o["iv"]
    print(f"{name}: {o['word']}  open: {' '.join(o['named']) or '-'}  of these count: {' '.join(o['counts']) or '-'}")
    print(f"   chi2/dof {o['chi']:.2f} ({len(pb.y)} numbers); penalty on the slow runs {o['penalty']:.2f} (limit {PENALTY}); widths narrowed by {o['factor']:.2f}; four starts within {pb.costs[-1]-pb.costs[0]:.2g}")
    print("   fitted trend of b11, b22, b12: " + " ".join(f"{v:+.3f}" for v in o["trend"]) + f" per (32/Re_lambda)^{pb.args['trend']}")
    for i, n in enumerate(NAMES):
        w = o["factor"] * (iv[i, 1] - iv[i, 0])
        print(f"   {n:4s} {p0[i]:6.2f}   95% {iv[i,0]:6.2f} to {iv[i,1]:6.2f}   narrowed width {w:5.2f}   LRR to SSG {GAP[i]:.2f}"
              + (f"   ratio {w/GAP[i]:5.2f}" if i else "   no verdict ") + f"   moves the lower end by {o['move'][i,0]:.2f}, the b12 ratio by {o['move'][i,1]:.2f}")
    d = np.array([derived(q) for q in pb.kept])
    for j, n in enumerate(("window, lower end", "window, upper end", "pipe share", "l at P/eps 1", "l at P/eps 1.66")):
        print(f"      {n:18s} {derived(p0)[j]:+.2f}   over the sets kept {d[:,j].min():+.2f} to {d[:,j].max():+.2f}")
    return o


def stage_two(plain, readings, one, named):
    """T-ROT with the gate's changes 8 and 10 and the final ruling's C and D. plain: stage-one sources; readings: rotating sources for S k/eps mid, low, high;
    one: outcome() of stage one; named: the constants that count in stage one with both forms of the trend.
    Of g1s, g3s, g4, g5 those not named must stay inside their stage-one intervals. g1 is not bound; if it leaves, that is reported."""
    base = Problem(plain)
    bad, first, notes = {}, None, {}
    for k, rot in readings.items():
        both = Problem(plain + rot)
        c, p, b = rotation_rule(base, both, one["cost"])
        b += [f"{n} leaves its stage-one interval" for i, n in enumerate(NAMES) if i and n not in named and not one["iv"][i, 0] - 1e-3 <= p[i] <= one["iv"][i, 1] + 1e-3]
        bad[k] = b
        notes[k] = "" if one["iv"][0, 0] - 1e-3 <= p[0] <= one["iv"][0, 1] + 1e-3 else "g1 leaves its stage-one interval"
        first = first or (both, c, p)
    fits = [not b for b in bad.values()]
    wide = []
    if all(fits):
        iv = first[0].intervals((first[1], first[2]))[2]
        wide = [n for i, n in enumerate(NAMES) if n in named and iv[i, 1] - iv[i, 0] >= GAP[i]]
    word = "NO SINGLE SET FITS" if not any(fits) else "UNDECIDED" if not all(fits) else "FITS BUT DOES NOT FIX " + " ".join(wide) if wide else "ONE SET FITS"
    return word, bad, first, notes


def rotation_rule(plain, both, best_plain):
    """The reading of T-ROT. plain, both: Problems without and with the rotating runs. Returns failures (empty: one set fits)."""
    c, p = both.best()
    bad = []
    if c / both.dof > ADEQUATE:
        bad.append(f"overall chi2/dof {c/both.dof:.2f}")
    cp = plain.misfit(p)
    if cp - best_plain > 11.07 * max(1., best_plain / plain.dof):
        bad.append(f"plain shear worse by {cp-best_plain:.1f}")
    raw = both.y - both.model(p)[0] - both.Z @ both.trend(p)       # gate, change 8: the fitted trend is taken out
    for R in sorted({s["R"] for s in both.hist if s["R"] != 0}):
        m = np.array([o[0].startswith(f"Brethouwer {R:+.1f}") for o in both.own])
        rms = np.sqrt((raw[m]**2).mean())
        if rms > 2 * np.sqrt((SP**2).mean()):
            bad.append(f"R {R:+.1f} rms {rms:.3f}")
    return c, p, bad
