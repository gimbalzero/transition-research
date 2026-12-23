"""Proving ground, homogeneous turbulence: exact checks, plain shear and decay, and the rotating-shear hint.

Axes: 1 stream, 2 mean gradient, 3 span.  R = 2 Omega/S; R = -1 is zero absolute vorticity, R > 0 the stabilised side.
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np

from .pg_core import CANT, MET, MISSED, NA, NOT_HERE, SHOWN, Row

DATA = Path(__file__).resolve().parents[2] / "data"
I3 = np.eye(3)
SHEAR = np.zeros((3, 3))
SHEAR[0, 1] = 1.0
ISO = 2 / 3 * I3


class NotTestable(RuntimeError):
    """the law carries something this tool cannot turn or march"""


def frame(R, S=1.0):
    """frame rotation as the tensor Om @ x = Omega x x; spanwise, Omega_3 = -R S / 2 for mean flow U1 = S x2"""
    Om = np.zeros((3, 3))
    Om[0, 1], Om[1, 0] = R * S / 2, -R * S / 2
    return Om


class Model:
    """the candidate's homogeneous part with its constants bound"""

    def __init__(self, cand):
        self.c, self._start, self._rate, self._stress = cand.c, cand.shear_start, cand.shear_rate, cand.shear_stress

    def start(self, R, eps):
        s = self._start(np.array(R, float), float(eps), self.c)
        odd = [k for k, v in s.items() if np.shape(v) not in ((), (3, 3))]
        if odd:
            raise NotTestable(f"carried quantity {', '.join(odd)} is neither a scalar nor a 3x3 tensor")
        return {k: np.array(v, float) if np.ndim(v) else float(v) for k, v in s.items()}

    def rate(self, G, Om, s):
        out = self._rate(G, Om, s, self.c)
        return {k: out[k] for k in s}

    def stress(self, G, Om, s):
        if self._stress is None:
            return np.asarray(s["R"], float)
        return np.asarray(self._stress(G, Om, s, self.c), float)

    @staticmethod
    def add(s, h, ds):
        return {k: s[k] + h * np.asarray(ds[k]) if np.ndim(s[k]) else s[k] + h * ds[k] for k in s}

    def step(self, G, Om, s, h):
        k1 = self.rate(G, Om, s)
        k2 = self.rate(G, Om, self.add(s, h / 2, k1))
        k3 = self.rate(G, Om, self.add(s, h / 2, k2))
        k4 = self.rate(G, Om, self.add(s, h, k3))
        return {k: s[k] + h / 6 * (k1[k] + 2 * k2[k] + 2 * k3[k] + k4[k]) for k in s}

    def balance(self, G, Om, s):
        """stresses, k, dk/dt and the dissipation P - dk/dt, which holds for any homogeneous law"""
        R = self.stress(G, Om, s)
        h = 1e-6 * max(np.trace(R) / 2, 1e-30) / max(self._speed(G, Om, s, R), 1e-30)
        R1 = self.stress(G, Om, self.add(s, h, self.rate(G, Om, s)))
        k, dk = np.trace(R) / 2, (np.trace(R1) - np.trace(R)) / 2 / h
        return R, k, dk, -np.sum(R * G) - dk

    def _speed(self, G, Om, s, R):
        ds = self.rate(G, Om, s)
        rel = [np.abs(np.asarray(ds[k])).max() / (np.abs(np.asarray(s[k])).max() + 1e-30) for k in s]
        return max(rel + [np.abs(G).max(), 1.0 / 1e3]) * max(np.trace(R) / 2, 1e-30)

    def run(self, G, Om, s, t0, times, dt=0.02):
        """states at the given times"""
        out, t = [], t0
        for tn in times:
            n = max(int(np.ceil((tn - t) / dt - 1e-9)), 0)
            for _ in range(n):
                s = self.step(G, Om, s, (tn - t) / n)
                k = np.trace(self.stress(G, Om, s)) / 2
                if not (np.isfinite(k) and 0 < k < 1e200):
                    raise FloatingPointError(f"the energy became {k:.3g} at t = {t:.3g}")
            t = tn
            out.append(s)
        return out


def aniso(R):
    return R / np.trace(R) - I3 / 3


# ---------------------------------------------------------------- exact checks

def _sheared(m):
    """a state with anisotropy in all components that plain shear makes"""
    return m.run(SHEAR, 0 * I3, m.start(ISO, 0.25), 0.0, [3.0])[0]


def _turn(s, Q):
    return {k: Q @ v @ Q.T if np.ndim(v) else v for k, v in s.items()}


def exact(cand):
    m, rows = Model(cand), []

    def guarded(check, proves, fn):
        try:
            verdict, detail = fn()
            rows.append(Row("EXACT", check, verdict if isinstance(verdict, str) else (MET if verdict else MISSED), detail, proves))
        except Exception as e:
            rows.append(Row("EXACT", check, CANT, f"{type(e).__name__}: {e}", proves))

    def dimensions():
        a, b = 3.7, 0.23
        k_f, e_f = (a / b) ** 2, a * a / b**3
        one = m.run(SHEAR, frame(-0.3), m.start(ISO, 0.25), 0.0, [2.0])[0]
        two = m.run(SHEAR / b, frame(-0.3) / b, m.start(ISO * k_f, 0.25 * e_f), 0.0, [2.0 * b], dt=0.02 * b)[0]
        R1, R2 = m.stress(SHEAR, frame(-0.3), one) * k_f, m.stress(SHEAR / b, frame(-0.3) / b, two)
        off = np.abs(R2 - R1).max() / np.abs(R1).max()
        return off < 1e-8, f"largest change under new units of length and time {off:.1e}"

    def covariance():
        rng = np.random.default_rng(3)
        s, G, Om = _sheared(m), SHEAR + 0.3 * np.diag([1.0, -0.4, -0.6]), frame(-0.4)
        worst = 0.0
        for det in (1, -1):
            Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
            Q = Q * np.array([np.linalg.det(Q) * det, 1, 1])
            st, stQ = s, _turn(s, Q)
            R, RQ = m.stress(G, Om, st), m.stress(Q @ G @ Q.T, Q @ Om @ Q.T, stQ)
            ds, dsQ = m.rate(G, Om, st), m.rate(Q @ G @ Q.T, Q @ Om @ Q.T, stQ)
            size = max(np.abs(R).max(), 1e-30)
            worst = max(worst, np.abs(RQ - Q @ R @ Q.T).max() / size)
            for k in s:
                want = Q @ ds[k] @ Q.T if np.ndim(s[k]) else ds[k]
                worst = max(worst, np.abs(dsQ[k] - want).max() / max(np.abs(np.asarray(ds[k])).max(), size))
        return worst < 1e-8, f"largest mismatch under turned and mirrored axes {worst:.1e}"

    def rotating_frame():
        s = _sheared(m)
        worst, at = 0.0, 0.0
        for R in (-1.0, -0.4, 0.8):
            G, Om, h = SHEAR, frame(R), 1e-6
            zero = 0 * I3
            stress_in = lambda e: m.stress(G, zero, m.add(s, e, m.rate(G, zero, s)))
            G_rot = lambda t: G - Om - t * (Om @ G - G @ Om)          # to first order in t
            stress_rot = lambda e: m.stress(G_rot(e), Om, m.add(s, e, m.rate(G - Om, Om, s)))
            R0 = m.stress(G, zero, s)
            d_in = (stress_in(h) - stress_in(-h)) / (2 * h)
            d_rot = (stress_rot(h) - stress_rot(-h)) / (2 * h)
            want = d_in - (Om @ R0 - R0 @ Om)
            size = np.abs(d_in).max() + np.abs(Om @ R0 - R0 @ Om).max() + np.abs(R0).max()
            off = max(np.abs(m.stress(G - Om, Om, s) - R0).max(), np.abs(d_rot - want).max()) / size
            if off > worst:
                worst, at = off, R
        return worst < 1e-6, f"same flow seen from a rotating frame: largest mismatch {worst:.1e}" + (f" (frame rate R = {at})" if worst >= 1e-6 else "")

    def decay_isotropic():
        zero = 0 * I3
        out = m.run(zero, zero, m.start(ISO, 1.0), 0.0, [0.5, 1.0, 2.0, 4.0], dt=0.01)
        R = [ISO] + [m.stress(zero, zero, s) for s in out]
        b = max(np.abs(aniso(r)).max() for r in R[1:])
        k = [np.trace(r) / 2 for r in R]
        ok = b < 1e-8 and all(x >= y - 1e-12 for x, y in zip(k, k[1:]))
        return ok, f"anisotropy {b:.1e}; k goes {k[0]:.3g} -> {k[-1]:.3g} by t = 4 k0/eps0"

    def rotation_no_shear():
        zero, Om = 0 * I3, frame(4.0)
        out = m.run(zero, Om, m.start(ISO, 1.0), 0.0, [0.5, 1.0, 2.0, 4.0], dt=0.01)
        R = [m.stress(zero, Om, s) for s in out]
        b = max(np.abs(aniso(r)).max() for r in R)
        return b < 1e-8, f"isotropic turbulence in a rotating frame: anisotropy {b:.1e}"

    histories = [(f"shear, Sk/eps {sk}, R {R}", SHEAR, frame(R), 2 / 3 * I3, 1.0 / sk, 10.0)
                 for sk in (2, 18, 100) for R in (-1.5, -1.0, -0.5, 0.0, 0.5, 1.0)]
    for name, d in (("plane strain", [1, -1, 0]), ("axisymmetric contraction", [1, -0.5, -0.5]), ("expansion", [-1, 0.5, 0.5])):
        histories.append((name, np.diag(np.array(d, float)), 0 * I3, ISO, 0.1, 3.0))

    def realisable():
        worst_eig, worst_eps, bad = 0.0, 0.0, []
        for name, G, Om, R0, eps, T in histories:
            try:
                times = list(np.linspace(T / 20, T, 20))
                states = m.run(G, Om, m.start(R0, eps), 0.0, times, dt=min(0.02, 0.4 * eps))
                for s in [m.start(R0, eps)] + states:
                    R, k, dk, e = m.balance(G, Om, s)
                    eig = np.linalg.eigvalsh(R).min() / k
                    worst_eig = min(worst_eig, eig)
                    worst_eps = min(worst_eps, e / (abs(np.sum(R * G)) + abs(dk) + 1e-30))
                    if eig < -1e-8 and name not in bad:
                        bad.append(name)
            except Exception as e:
                bad.append(f"{name} ({type(e).__name__})")
        ok = not bad and worst_eps > -1e-5
        return ok, (f"{len(histories)} histories; smallest eigenvalue over k {worst_eig:.3f}, smallest dissipation (share of P) {worst_eps:.1e}"
                    + (f"; fails in {len(bad)}: {', '.join(bad[:3])}" if bad else ""))

    guarded("shear: dimensions", "proves: homogeneous under one rescaling of one history.  Not: that no constant carries a unit", dimensions)
    guarded("shear: turned and mirrored axes", "proves: the same law in every axis system, at one sheared state.  Not: other states", covariance)
    guarded("shear: change of rotating frame", "proves: at one state, rotation enters as the equations of motion require.  Not: that the response to rotation is right", rotating_frame)
    guarded("shear: isotropic decay", "proves: decays and stays isotropic.  Not: the rate", decay_isotropic)
    guarded("shear: zero shear in a rotating frame", "proves: rotation alone makes no anisotropy.  Exact for linear terms; real turbulence changes its length scales", rotation_no_shear)
    guarded("shear: realisability", "proves: non-negative normal stresses and dissipation on these histories only.  Not: everywhere", realisable)
    rows.append(Row("EXACT", "shear: vanishing viscosity", NA, "the homogeneous interface has no viscosity"))
    return rows


# ---------------------------------------------------------------- plain shear and decay (calibration)

def _table(path, n):
    num = re.compile(r"[-+]?(\d+\.?\d*|\.\d+)([eEdD][-+]?\d+)?$")
    rows = [ln.split() for ln in (DATA / path).read_text(errors="replace").splitlines()]
    return np.array([[float(x.replace("D", "E")) for x in t] for t in rows if len(t) == n and all(num.match(x) for x in t)])


def plain_shear_sources():
    """name: b11, b22, b12, P/eps averaged over stations with St >= 8 (simulations to 16); the seven sources and
    the reduction of validation/turbmom_v2_route_a_screen.py"""
    out = {}
    d = _table("homogeneous_shear_tavoularis_corrsin1981/HOM21A.DAT", 5)
    e = _table("homogeneous_shear_agard_hom21_hom22/HOM21F.DAT", 2)
    S, U, h = 46.8, 12.4, 0.305
    St, q = d[:, 0] * h * S / U, d[:, 1:4].sum(1)
    uv = -d[:, 4] * np.sqrt(d[:, 1] * d[:, 2])
    pe = -uv * 1e-4 * U**2 * S / np.interp(d[:, 0], e[:, 0], e[:, 1])
    keep = (St >= 8) & (d[:, 0] >= 7)
    out["Tavoularis & Corrsin"] = np.array([d[:, 1] / q - 1 / 3, d[:, 2] / q - 1 / 3, uv / q, pe])[:, keep].mean(1)
    for c, case in (("A", "A"), ("B", "G")):
        d = _table(f"homogeneous_shear_agard_hom21_hom22/HOM22KT{c}.DAT", 7)
        g = np.polyfit(d[d[:, 0] >= 5, 0], np.log(d[d[:, 0] >= 5, 1]), 1)[0]
        keep = d[:, 0] >= 8
        b = np.array([d[keep, 2] - 1 / 3, d[keep, 3] - 1 / 3, -d[keep, 5]]).mean(1)
        out[f"Tavoularis & Karnik {case}"] = np.append(b, 2 * -b[2] / (2 * -b[2] - g))
    for r in "uwx":
        S, d = rogers_moin(r)
        q, keep = d[:, 1:4].sum(1), (d[:, 0] >= 8) & (d[:, 0] <= 16)
        out[f"Rogers & Moin {r}"] = np.array([d[:, 1] / q - 1 / 3, d[:, 2] / q - 1 / 3, d[:, 4] / q, -d[:, 4] * S / d[:, 5]])[:, keep].mean(1)
    d = _table("agard_ar345_homogeneous/HOM24/velocity.dat", 8)
    keep = (d[:, 0] >= 8) & (d[:, 0] <= 16)
    out["HOM24"] = np.array([d[:, 3], d[:, 4], d[:, 5], -2 * d[:, 5] * d[:, 6]])[:, keep].mean(1)
    return out


def rogers_moin(run):
    """shear rate and the columns St, <u1u1>, <u2u2>, <u3u3>, <u1u2>, eps"""
    path = f"homogeneous_shear_rogers_moin1987/hom23{run}U.dat"
    S = float(re.search(r"SHEAR *= *([\d.]+)", (DATA / path).read_text()).group(1))
    return S, _table(path, 6)


def equilibrium(m):
    """state the law runs to in plain shear: b11, b22, b12, P/eps, and how far it still moves"""
    s, out = m.start(ISO, 0.25), []
    t = 0.0
    for T in (60.0, 100.0):
        s = m.run(SHEAR, 0 * I3, s, t, [T], dt=0.04)[0]
        t = T
        R, k, dk, eps = m.balance(SHEAR, 0 * I3, s)
        b = aniso(R)
        out.append(np.array([b[0, 0], b[1, 1], b[0, 1], -R[0, 1] / eps]))
    return out[1], float(np.abs(out[1] - out[0]).max())


def calibration(cand):
    m, rows, tried = Model(cand), [], 0
    src = np.array(list(plain_shear_sources().values()))
    mean, sd = src.mean(0), src.std(0, ddof=1)
    tried += 1
    try:
        got, moved = equilibrium(m)
        names = ("b11", "b22", "b12", "P/eps")
        for i, n in enumerate(names):
            lo, hi = (src[:, 3].min(), src[:, 3].max()) if i == 3 else (mean[i] - sd[i], mean[i] + sd[i])
            line = f"seven sources {mean[i]:+.3f}, " + (f"range {lo:.2f} to {hi:.2f}" if i == 3 else f"spread {sd[i]:.3f}")
            detail = f"{got[i]:+.3f}; {line}"
            if moved > 0.005:
                rows.append(Row("CALIBRATION", f"plain shear, long-time {n}", CANT, detail + f"; still moving ({moved:.3f})"))
                continue
            ok = lo <= got[i] <= hi
            miss = lo - got[i] if got[i] < lo else got[i] - hi
            rows.append(Row("CALIBRATION", f"plain shear, long-time {n}", MET if ok else MISSED, detail if ok else detail + f"; outside by {miss:.2g}"))
    except Exception as e:
        rows.append(Row("CALIBRATION", "plain shear, long-time state", CANT, f"{type(e).__name__}: {e}"))
    for run in "uwx":
        try:
            S, d = rogers_moin(run)
            d = d[(d[:, 0] >= 4) & (d[:, 0] <= 16)]
            St = d[:, 0]
            R = [np.array([[r[1], r[4], 0], [r[4], r[2], 0], [0, 0, r[3]]]) for r in d]
            k0 = np.trace(R[0]) / 2
            G = SHEAR
            states = m.run(G, 0 * I3, m.start(R[0] / k0, d[0, 5] / (S * k0)), St[0], list(St[1:]))
            got = [m.stress(G, 0 * I3, s) for s in states]
            err = np.array([aniso(a) - aniso(b) for a, b in zip(got, R[1:])])
            rms = [np.sqrt(np.mean(err[:, i, j] ** 2)) for i, j in ((0, 0), (1, 1), (0, 1))]
            kk = np.trace(got[-1]) / np.trace(R[-1] / k0)
            rows.append(Row("CALIBRATION", f"plain shear, Rogers & Moin {run}, St {St[0]:.0f}-{St[-1]:.0f}", SHOWN,
                            f"rms error b11 {rms[0]:.3f}, b22 {rms[1]:.3f}, b12 {rms[2]:.3f}; k at the end {kk:.2f} of the simulation's"))
        except Exception as e:
            rows.append(Row("CALIBRATION", f"plain shear, Rogers & Moin {run}", CANT, f"{type(e).__name__}: {e}"))
    tried += 1
    try:
        zero = 0 * I3
        a, b = m.run(zero, zero, m.start(ISO, 1.0), 0.0, [20.0, 40.0], dt=0.05)
        ka, ea = m.balance(zero, zero, a)[1::2]
        kb, eb = m.balance(zero, zero, b)[1::2]
        n = 1 / (np.log(ea / eb) / np.log(ka / kb) - 1)
        ok = 1.15 <= n <= 1.45
        off = 1.15 - n if n < 1.15 else n - 1.45
        rows.append(Row("CALIBRATION", "decay exponent n", MET if ok else MISSED,
                        f"{n:.3f}; measured 1.15 to 1.45 (data/decay_exponent_review)" + ("" if ok else f"; outside by {off:.3f}")))
    except Exception as e:
        rows.append(Row("CALIBRATION", "decay exponent n", CANT, f"{type(e).__name__}: {e}"))
    return rows, tried


# ---------------------------------------------------------------- the hint: rotating shear without walls

def brethouwer():
    """{(R, series): {St: b13}} from the digitised figures"""
    out = {}
    for ln in (DATA / "rotating_homogeneous_shear_brethouwer2005/shear.csv").read_text().splitlines():
        t = ln.split(",")
        if t[0] == "b13":
            out.setdefault((float(t[1]), t[2]), {})[float(t[3])] = float(t[4])
    return out


def structural(m, R, pe, T=300.0, h=0.05):
    """-b12 the law settles to when dissipation is held at P/pe and k at 1 (state {R, eps} only); 0 if the stress dies"""
    s = {"R": ISO - 0.05 * (SHEAR + SHEAR.T), "eps": 1.0}
    G, Om = SHEAR, frame(R)

    def f(Rm):
        P = -Rm[0, 1]
        st = {"R": Rm, "eps": P / pe}
        d = m.rate(G, Om, st)["R"]
        return d - Rm * np.trace(d) / 2

    Rm = s["R"]
    for i in range(int(T / h)):
        k1 = f(Rm)
        new = Rm + h * f(Rm + h / 2 * k1)
        if -new[0, 1] < 1e-3:
            return 0.0
        if np.abs(new - Rm).max() < 1e-10 * h:
            return -new[0, 1] / 2
        Rm = new
    return -Rm[0, 1] / 2


def window(m, pe):
    """slope beta of the length l ~ b^1.5 at R = 0, and the range of R that keeps a stress"""
    d = 0.01
    beta = -1.5 * (np.log(structural(m, d, pe)) - np.log(structural(m, -d, pe))) / (2 * d)

    def edge(inside, outside):
        for _ in range(9):
            mid = (inside + outside) / 2
            inside, outside = (mid, outside) if structural(m, mid, pe) > 0 else (inside, mid)
        return (inside + outside) / 2

    return float(beta), edge(0.0, -2.5), edge(0.0, 1.5)


def hint(cand):
    m, rows = Model(cand), []
    data = brethouwer()
    for R in (-0.5, -1.0):
        try:
            model, meas = [], []
            for series in "AB":
                St = [t for t in sorted(data.get((R, series), {})) if t >= 4 and t in data.get((0.0, series), {})]
                if not St:
                    continue
                runs = {}
                for r in (0.0, R):
                    states = m.run(SHEAR, frame(r), m.start(ISO, 1 / 18), 0.0, St)     # k = S = 1, Sk/eps = 18 at the start
                    runs[r] = [-aniso(m.stress(SHEAR, frame(r), s))[0, 1] for s in states]
                model += [a / b for a, b in zip(runs[R], runs[0.0])]
                meas += [data[(R, series)][t] / data[(0.0, series)][t] for t in St]
            lo, hi = min(meas), max(meas)
            inside = sum(lo <= x <= hi for x in model)
            word = "inside" if inside == len(model) else ("outside" if inside == 0 else "partly inside")
            rows.append(Row("HINT", f"rotating shear, -b12 at R = {R:g} over R = 0", SHOWN,
                            f"law {min(model):.2f} to {max(model):.2f}; simulation {lo:.2f} to {hi:.2f}: {word}"))
        except Exception as e:
            rows.append(Row("HINT", f"rotating shear, -b12 at R = {R:g} over R = 0", CANT, f"{type(e).__name__}: {e}"))
    try:
        s = m.start(ISO, 1.0)
        if set(s) != {"R", "eps"}:
            raise LookupError("needs the state {R, eps}")
        for pe in (1.0, 1.6):
            beta, lo, hi = window(m, pe)
            rows.append(Row("HINT", f"equilibrium stresses held at P/eps {pe:g}", SHOWN,
                            f"length slope beta {beta:.2f}; a stress for R from {lo:+.2f} to {hi:+.2f}"))
    except LookupError as e:
        rows.append(Row("HINT", "equilibrium stresses held at P/eps", NA, str(e)))
    except Exception as e:
        rows.append(Row("HINT", "equilibrium stresses held at P/eps", CANT, f"{type(e).__name__}: {e}"))
    return rows, 1
