"""Second, independent code of the rough-wall option, written from reports/turbmom_ops/b1d/rough_equations.md only.

Every flow here has an explicit total stress, so the velocity is a quadrature of S(y). This code uses composite
Gauss-Legendre panels graded geometrically towards each wall and towards the zero-shear point, with bracketed
(Brent) roots for the wall stresses and the wall shift. Two accuracy levels are run for the 16 agreement cases.
The fine level is then checked by integrating the velocity profiles as ODEs (DOP853), which also checks the
integration-by-parts formulas used for the means. Only numpy and scipy are used. No benchmark row, no measured data.

Order of a k_s pair (section 4 of the page): (wall at y = 0, wall at y = 2h) in plane flows, the first moving at -U_w
in Couette flow, and (inner, outer) in the annulus.

After the 16 cases, cases 1-15 are solved again with the fully rough law: xi = 1 whenever b > 0, Delta U = 0
otherwise (no transition function).

Then cases 1-15 in revision 2 (section 5 of the page), fully rough law: the length is the smooth-wall one, not
shifted, and U is the wall's speed up to d = delta. S is integrated over d > delta only, so delta is a panel end.
"""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

KAPPA, A_D, P, Q = 0.401, 25.2, 0.639, 0.352
B_S, KP2 = 8.5, 90.0
XTOL, RTOL = 1e-300, 1e-15


def shear(nu, length, tau):
    """Positive root of (nu + l^2 S) S = tau, in the form without cancellation."""
    return 2.0 * tau / (nu + np.sqrt(nu * nu + 4.0 * length * length * tau))


class Code:
    """One accuracy level: Gauss order, grading ratio, deepest panel and subdivisions of each graded panel."""

    full = False          # True: xi = 1 whenever b > 0
    rev2 = False          # True: section 5, l not shifted and S = 0 for d < delta

    def __init__(self, order, ratio, depth, split):
        self.x, self.w = np.polynomial.legendre.leggauss(order)
        self.ratio, self.depth, self.split = ratio, depth, split
        self.b0 = self.log_intercept()
        self.kp1 = np.exp(KAPPA * (B_S - self.b0))

    def nodes(self, lo, hi, extra=()):
        """Nodes and weights on [lo, hi], panels graded towards both ends, with breaks at `extra`."""
        n = int(np.ceil(np.log(1.0 / self.depth) / np.log(self.ratio)))
        f = self.ratio ** -np.arange(1.0, n + 1)
        f = f[f <= 0.5]
        br = np.concatenate(([0.0, 0.5, 1.0], f, 1.0 - f))
        br = lo + (hi - lo) * br
        br = np.unique(np.concatenate((br, [e for e in extra if lo < e < hi], [lo, hi])))
        sub = np.linspace(0.0, 1.0, self.split + 1)[:-1]
        br = np.append((br[:-1, None] + np.diff(br)[:, None] * sub).ravel(), br[-1])
        mid, half = 0.5 * (br[1:] + br[:-1]), 0.5 * np.diff(br)
        return (mid[:, None] + half[:, None] * self.x).ravel(), (half[:, None] * self.w).ravel()

    # ---- the smooth constant-stress layer ----
    @staticmethod
    def du0(y):
        lp = KAPPA * y * -np.expm1(-y / A_D)
        return 2.0 / (1.0 + np.sqrt(1.0 + 4.0 * lp * lp))

    def u0(self, y):
        if y == 0.0:
            return 0.0
        z, w = self.nodes(0.0, y, extra=[y * 2.0 ** -k for k in range(1, 30)] + [1.0, 5.0, 12.0, 25.0, 50.0, 100.0])
        return float(w @ self.du0(z))

    def log_intercept(self):
        # U0(Y) - ln(Y)/kappa plus the asymptotic tail of U' - 1/(kappa y), with D = 1 to machine precision at Y
        big = 1.0e6
        z, w = self.nodes(0.0, np.log(big), extra=np.arange(0.25, np.log(big), 0.25))
        y = np.exp(z)
        u = self.u0(1.0) + float(w @ (self.du0(y) * y))
        tail = -1.0 / (2.0 * KAPPA ** 2 * big) + 1.0 / (16.0 * KAPPA ** 3 * big ** 2)
        return u - np.log(big) / KAPPA + tail

    def delta_u(self, kp):
        if kp <= self.kp1:
            return 0.0
        b = np.log(kp) / KAPPA + self.b0 - B_S
        if self.full:
            return max(b, 0.0)
        xi = 1.0 if kp >= KP2 else np.sin(0.5 * np.pi * np.log(kp / self.kp1) / np.log(KP2 / self.kp1))
        return xi * b

    def shift(self, ks, tau_w, nu):
        """(delta, delta+, k+) of one wall."""
        if ks == 0.0:
            return 0.0, 0.0, 0.0
        ut = np.sqrt(tau_w)
        kp = ks * ut / nu
        du = self.delta_u(kp)
        if du <= 0.0:
            return 0.0, 0.0, kp
        hi = 1.0
        while self.u0(hi) < du:
            hi *= 2.0
        dp = brentq(lambda y: self.u0(y) - du, 0.0, hi, xtol=XTOL, rtol=RTOL)
        return dp * nu / ut, dp, kp


class Wall:
    """One wall's region: 0 <= d <= span, total stress tau(d) >= 0 (magnitude), radius ratio r/r_w(d)."""

    def __init__(self, code, nu, ks, tau_w, span, tau, rr=None):
        self.nu, self.tau_w, self.span, self.tau = nu, tau_w, span, tau
        self.rr = rr
        self.delta, self.dp, self.kp = code.shift(ks, tau_w, nu)
        self.code = code
        self.start = min(self.delta, span) if code.rev2 else 0.0          # S = 0 below
        self.offset = 0.0 if code.rev2 else self.delta                   # shift of d inside l

    def s(self, d):
        tau = self.tau(d)
        that = np.abs(tau) / self.tau_w
        dd = d + self.offset
        damp = -np.expm1(-dd * np.sqrt(self.tau_w) / self.nu * np.sqrt(that) / A_D)
        length = damp * KAPPA * dd * np.minimum(that ** P, 1.0)
        if self.rr is not None:
            length = length * self.rr(d) ** Q
        return shear(self.nu, length, tau)

    def quad(self, extra=()):
        if self.start >= self.span:          # reached only inside a root search
            return np.zeros(1), np.zeros(1)
        d, w = self.code.nodes(self.start, self.span, extra)
        return d, w * self.s(d)          # nodes and S dd

    def profile(self, extra=()):
        """DOP853 in t = ln(d + d0): returns a dense function d -> (U, int U dd, int U d dd), zero up to `start`."""
        d0 = 0.1 * self.nu / np.sqrt(self.tau_w)

        def rhs(t, v):
            e = np.exp(t)
            d = min(max(e - d0, self.start), self.span)
            return [float(self.s(d)) * e, v[0] * e, v[0] * d * e]

        stops = [self.start] + sorted(x for x in extra if self.start < x < self.span) + [self.span]
        v, sols = np.zeros(3), []
        for a, b in zip(stops[:-1], stops[1:]):
            sol = solve_ivp(rhs, (np.log(a + d0), np.log(b + d0)), v, method="DOP853", rtol=1e-12, atol=1e-14,
                            dense_output=True)
            assert sol.success
            v = sol.y[:, -1]
            sols.append((b, sol.sol))

        def at(d):
            if d <= self.start:
                return np.zeros(3)
            for b, f in sols:
                if d <= b:
                    return f(np.log(d + d0))
            return sols[-1][1](np.log(sols[-1][0] + d0))

        return at


def root_up(f, x0):
    """Bracket the root of an increasing function of x > 0 by doubling or halving from x0, then Brent."""
    lo = hi = x0
    if f(x0) < 0.0:
        while f(hi) < 0.0:
            lo, hi = hi, 2.0 * hi
    else:
        while f(lo) > 0.0:
            lo, hi = 0.5 * lo, lo
    return brentq(f, lo, hi, xtol=XTOL, rtol=RTOL)


# Each flow returns (outputs, wall diagnostics, check), where check() recomputes the outputs from ODE profiles.
BAND = (0.2, 0.3)


def channel(c, re_tau, ks):
    wall = Wall(c, 1.0 / re_tau, ks, 1.0, 1.0, lambda d: 1.0 - d)
    d, sd = wall.quad(extra=BAND)
    a, b = BAND
    lo, mid = d < a, (d > a) & (d < b)
    out = [("U_b+", sd @ (1.0 - d)), ("U_c+", sd.sum()),
           ("U_band+", sd[lo].sum() + sd[mid] @ (b - d[mid]) / (b - a))]

    def check():
        f = wall.profile(extra=BAND)
        return [f(1.0)[1], f(1.0)[0], (f(b)[1] - f(a)[1]) / (b - a)]

    return out, [wall], check


def pipe(c, re_b, ks):
    nu = 2.0 / re_b          # U_b = 1, R = 1

    def build(tw):
        return Wall(c, nu, ks, tw, 1.0, lambda d: tw * (1.0 - d), rr=lambda d: 1.0 - d)

    def bulk(tw):
        d, sd = build(tw).quad()
        return sd @ (1.0 - d) ** 2

    tw = root_up(lambda t: bulk(t) - 1.0, 0.003)
    wall = build(tw)

    def check():
        v = wall.profile()(1.0)
        ub = 2.0 * (v[1] - v[2])
        return [8.0 * tw / ub ** 2]

    return [("lambda", 8.0 * tw)], [wall], check


def two_walls(c, re_star, ks1, ks2):
    nu = 1.0 / re_star          # h = G = 1; tau = tau1 - y

    def build(t1):
        t2 = 2.0 - t1
        return (Wall(c, nu, ks1, t1, t1, lambda d: t1 - d),
                Wall(c, nu, ks2, t2, t2, lambda d: t2 - d))

    def closure(t1):          # U(2h), increasing in tau1
        return build(t1)[0].quad()[1].sum() - build(t1)[1].quad()[1].sum()

    t1 = brentq(closure, 1e-6, 2.0 - 1e-6, xtol=XTOL, rtol=RTOL)
    w1, w2 = build(t1)
    (d1, s1), (d2, s2) = w1.quad(), w2.quad()
    ub = 0.5 * (s1 @ (2.0 - d1) - s2 @ d2)          # (1/2) int S_signed (2 - y) dy

    def check():
        v1, v2 = w1.profile()(w1.span), w2.profile()(w2.span)
        assert abs(v1[0] - v2[0]) < 1e-8 * v1[0]
        return [None, 0.5 * (v1[1] + v2[1])]          # the ratio is the root itself: the assert checks it

    return [("tau1/|tau2|", t1 / (2.0 - t1)), ("U_b/sqrt(Gh)", ub)], [w1, w2], check


def couette(c, re_c, ks1, ks2):
    nu = 1.0 / re_c          # h = U_w = 1

    def build(tau):
        flat = lambda d: tau + 0.0 * d
        return Wall(c, nu, ks1, tau, 1.0, flat), Wall(c, nu, ks2, tau, 1.0, flat)

    def jump(tau):
        return sum(w.quad()[1].sum() for w in build(tau)) - 2.0

    tau = root_up(jump, 0.003)
    walls = build(tau)

    def check():
        du = sum(w.profile()(1.0)[0] for w in walls)          # velocity difference between the walls
        return [2.0 * tau / (0.5 * du) ** 2]

    return [("C_f", 2.0 * tau)], list(walls), check


def annulus(c, alpha, r_b, ks_i, ks_o):
    ri, ro, gap = alpha, 1.0, 1.0 - alpha
    nu = gap / r_b          # U_b = 1

    def build(g, r0):          # tau = g (r0^2 - r^2) / (2 r)
        ti = g * (r0 - ri) * (r0 + ri) / (2.0 * ri)
        to = g * (ro - r0) * (ro + r0) / (2.0 * ro)
        li, lo = r0 - ri, ro - r0

        def tau_i(d):
            r = ri + d
            return g * (li - d) * (r0 + r) / (2.0 * r)

        def tau_o(d):
            r = ro - d
            return g * (lo - d) * (r0 + r) / (2.0 * r)

        return (Wall(c, nu, ks_i * gap, ti, li, tau_i, rr=lambda d: (ri + d) / ri),
                Wall(c, nu, ks_o * gap, to, lo, tau_o, rr=lambda d: (ro - d) / ro))

    def zero_shear(g):
        def closure(r0):          # U(r_o), increasing in r0
            w1, w2 = build(g, r0)
            return w1.quad()[1].sum() - w2.quad()[1].sum()

        eps = 1e-6 * gap
        return brentq(closure, ri + eps, ro - eps, xtol=XTOL, rtol=RTOL)

    def bulk(g):
        w1, w2 = build(g, zero_shear(g))
        (d1, s1), (d2, s2) = w1.quad(), w2.quad()
        # U_b = -int r^2 S_signed dr / (ro^2 - ri^2)
        return (s2 @ (ro - d2) ** 2 - s1 @ (ri + d1) ** 2) / (ro * ro - ri * ri)

    g = root_up(lambda x: bulk(x) - 1.0, 0.01 / gap)
    r0 = zero_shear(g)
    w1, w2 = build(g, r0)

    def check():
        v1, v2 = w1.profile()(w1.span), w2.profile()(w2.span)
        assert abs(v1[0] - v2[0]) < 1e-8 * v1[0]
        flux = (ri * v1[1] + v1[2]) + (ro * v2[1] - v2[2])
        ub = 2.0 * flux / (ro * ro - ri * ri)
        return [2.0 * w1.tau_w / ub ** 2, 2.0 * w2.tau_w / ub ** 2]

    return [("C_f,i", 2.0 * w1.tau_w), ("C_f,o", 2.0 * w2.tau_w), ("r_0/r_o", r0)], [w1, w2], check


CASES = [
    (1, channel, (500.0, 0.03)), (2, channel, (2500.0, 0.01)), (3, channel, (300.0, 0.4)),
    (4, pipe, (5.0e4, 0.01)), (5, pipe, (3.0e5, 0.05)), (6, pipe, (2.0e6, 0.02)),
    (7, two_walls, (1000.0, 0.05, 0.0)), (8, two_walls, (5000.0, 0.04, 0.0)), (9, two_walls, (600.0, 0.02, 0.1)),
    (10, couette, (12000.0, 0.05, 0.05)), (11, couette, (20000.0, 0.1, 0.0)), (12, couette, (5000.0, 0.03, 0.0)),
    (13, annulus, (0.5, 4.0e4, 0.03, 0.0)), (14, annulus, (0.2, 1.0e5, 0.05, 0.05)),
    (15, annulus, (0.8, 2.5e4, 0.0, 0.04)), (16, channel, (500.0, 0.0)),
]


def main():
    coarse = Code(order=8, ratio=4.0, depth=1e-9, split=1)
    fine = Code(order=16, ratio=2.0, depth=1e-12, split=2)
    print("B0      coarse %.12f  fine %.12f" % (coarse.b0, fine.b0))
    u0q = quad(Code.du0, 0.0, 1.0, epsabs=0, epsrel=1e-13)[0]
    u0q += quad(lambda z: Code.du0(np.exp(z)) * np.exp(z), 0.0, np.log(1.0e6), epsabs=0, epsrel=1e-13, limit=500)[0]
    b0q = u0q - np.log(1.0e6) / KAPPA - 1.0 / (2.0 * KAPPA ** 2 * 1.0e6) + 1.0 / (16.0 * KAPPA ** 3 * 1.0e12)
    print("B0      scipy.integrate.quad %.12f" % b0q)
    print("k1+     coarse %.12f  fine %.12f" % (coarse.kp1, fine.kp1))
    report(coarse, fine, CASES)
    print()
    print("Fully rough law (xi = 1 whenever b > 0), cases 1-15")
    coarse.full = fine.full = True
    report(coarse, fine, CASES[:15])
    print()
    print("Revision 2 (U = 0 up to delta), cases 1-15")
    coarse.rev2 = fine.rev2 = True
    report(coarse, fine, CASES[:15])


def report(coarse, fine, cases):
    worst_grid = worst_ode = 0.0
    for num, flow, args in cases:
        out_c, _, _ = flow(coarse, *args)
        out_f, walls, check = flow(fine, *args)
        print("case %2d  %s %s" % (num, flow.__name__, ", ".join("%g" % a for a in args)))
        for i, w in enumerate(walls):
            print("    wall %d: tau_w %.10g  k+ %.10g  delta+ %.10g" % (i + 1, w.tau_w, w.kp, w.dp))
        ode = check()
        for i, ((name, c_val), (_, f_val)) in enumerate(zip(out_c, out_f)):
            grid = abs(c_val / f_val - 1.0)
            worst_grid = max(worst_grid, grid)
            text = "    %-13s coarse %.12g  fine %.12g  grid %.1e" % (name, c_val, f_val, grid)
            if i < len(ode) and ode[i] is not None:
                diff = abs(ode[i] / f_val - 1.0)
                worst_ode = max(worst_ode, diff)
                text += "  ode %.1e" % diff
            print(text)
    # limit of the convergence requirement: 0.005% = 5e-5
    print("largest coarse-fine relative difference %.1e (limit 5e-5): %s"
          % (worst_grid, "PASS" if worst_grid < 5e-5 else "FAIL"))
    print("largest fine-ODE relative difference    %.1e (limit 5e-5): %s"
          % (worst_ode, "PASS" if worst_ode < 5e-5 else "FAIL"))


if __name__ == "__main__":
    main()
