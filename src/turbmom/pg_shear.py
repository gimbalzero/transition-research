"""Proving ground, homogeneous turbulence: exact checks, plain shear and decay, and the rotating-shear hint.

Axes: 1 stream, 2 mean gradient, 3 span.  R = 2 Omega/S; R = -1 is zero absolute vorticity, R > 0 the stabilised side.
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np

from .pg_core import AS_EXPECTED, CANT, DIFFERS, MET, MISSED, NA, SHOWN, WARNING, Row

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
        self.needs_dg = cand.needs_dg
        self.fine = 1.0                       # factor on every time step; FINER to see whether a failure is the law's own

    def start(self, R, eps):
        s = self._start(np.array(R, float), float(eps), self.c)
        odd = [k for k, v in s.items() if np.shape(v) not in ((), (3, 3))]
        if odd:
            raise NotTestable(f"carried quantity {', '.join(odd)} is neither a scalar nor a 3x3 tensor")
        return {k: np.array(v, float) if np.ndim(v) else float(v) for k, v in s.items()}

    def rate(self, G, Om, s, dG=None):
        more = (0 * I3 if dG is None else dG,) if self.needs_dg else ()
        out = self._rate(G, Om, s, dict(self.c), *more)
        return {k: out[k] for k in s}

    def stress(self, G, Om, s, dG=None):
        if self._stress is None:
            return np.asarray(s["R"], float)
        more = (0 * I3 if dG is None else dG,) if self.needs_dg else ()
        return np.asarray(self._stress(G, Om, s, dict(self.c), *more), float)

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
            n = max(int(np.ceil((tn - t) / (dt * self.fine) - 1e-9)), 0)
            for _ in range(n):
                s = self.step(G, Om, s, (tn - t) / n)
                k = np.trace(self.stress(G, Om, s)) / 2
                if not (np.isfinite(k) and 0 < k < 1e200):
                    error = FloatingPointError(f"the energy became {k:.3g} at about t = {t + (_ + 1) * (tn - t) / n:.3g}")
                    error.when = t + (_ + 1) * (tn - t) / n
                    raise error
            t = tn
            out.append(s)
        return out


def aniso(R):
    return R / np.trace(R) - I3 / 3


# ---------------------------------------------------------------- exact checks

def _sheared(m):
    """a state with anisotropy in all components that plain shear makes"""
    return m.run(SHEAR, 0 * I3, m.start(ISO, 0.25), 0.0, [3.0])[0]


FINER = 0.25
STIFF = "the time step can't follow this law"


def _same_blow_up(a, b):
    """two FloatingPointErrors of the law's own making come at the same time whatever the step; an unstable scheme's don't"""
    ta, tb = getattr(a, "when", None), getattr(b, "when", None)
    if ta is None or tb is None:
        return ta is None and tb is None
    return abs(ta - tb) <= 0.05 * max(ta, tb) + 0.02


def _turn(s, Q):
    return {k: Q @ v @ Q.T if np.ndim(v) else v for k, v in s.items()}


def _size(*arrays):
    return max(max(float(np.abs(np.asarray(a)).max()) for a in arrays), 1e-30)


def _worst(a, b):
    """the larger of two mismatches; not-a-number stays (python's max would drop it)"""
    return float(np.maximum(a, b))


def _said(worst, tol, text):
    if not np.isfinite(worst):
        return False, "the law returned a value that is not a number"
    return worst < tol, f"{text} {worst:.1e}"


def exact(cand):
    m, rows = Model(cand), []

    def once(fn, fine):
        m.fine = fine
        try:
            return fn(), None
        except Exception as e:
            return None, e
        finally:
            m.fine = 1.0

    def guarded(check, proves, fn):
        """MISSED only for a failure that a finer time step repeats; any error that is no number's doing is 'cannot tell'"""
        def add(verdict, detail):
            rows.append(Row("EXACT", check, verdict, detail, proves))

        failed = lambda out, err: isinstance(err, FloatingPointError) or (err is None and out[0] is not True and out[0] in (False, MISSED))
        out, err = once(fn, 1.0)
        if failed(out, err) and fn is not realisable:
            out2, err2 = once(fn, FINER)
            if not failed(out2, err2) or (err is None) != (err2 is None) or (err is not None and not _same_blow_up(err, err2)):
                return add(CANT, f"{STIFF}: what failed at the usual step does not fail the same way at a quarter of it")
            out, err = out2, err2
        if isinstance(err, FloatingPointError):
            add(MISSED, f"on the way to this check {err}")
        elif err is not None:
            add(CANT, f"{type(err).__name__}: {err}")
        else:
            verdict, detail = out
            add(verdict if isinstance(verdict, str) else (MET if verdict else MISSED), detail)

    def states():
        first = _sheared(m)
        second = m.run(np.diag([0.5, -0.2, -0.3]) + SHEAR, frame(-0.3), m.start(ISO, 0.5), 0.0, [1.5])[0]
        return [first, second]

    def dimensions():
        a, b = 3.7, 0.23
        k_f, e_f = (a / b) ** 2, a * a / b**3
        one = m.run(SHEAR, frame(-0.3), m.start(ISO, 0.25), 0.0, [2.0])[0]
        two = m.run(SHEAR / b, frame(-0.3) / b, m.start(ISO * k_f, 0.25 * e_f), 0.0, [2.0 * b], dt=0.02 * b)[0]
        dG = 0.4 * np.diag([1.0, -1.0, 0.0])
        R1 = m.stress(SHEAR, frame(-0.3), one, dG) * k_f
        R2 = m.stress(SHEAR / b, frame(-0.3) / b, two, dG / b**2)
        return _said(np.abs(R2 - R1).max() / _size(R1), 1e-8, "largest change under new units of length and time")

    def covariance():
        rng = np.random.default_rng(3)
        G, Om = SHEAR + 0.3 * np.diag([1.0, -0.4, -0.6]), frame(-0.4)
        dG = np.array([[0.2, 0.1, 0.0], [-0.3, -0.2, 0.0], [0.0, 0.0, 0.0]])
        worst = 0.0
        for s in states():
            for det in (1, -1):
                Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
                Q = Q * np.array([np.linalg.det(Q) * det, 1, 1])
                turn = lambda T: Q @ T @ Q.T
                stQ = _turn(s, Q)
                R, RQ = m.stress(G, Om, s, dG), m.stress(turn(G), turn(Om), stQ, turn(dG))
                ds, dsQ = m.rate(G, Om, s, dG), m.rate(turn(G), turn(Om), stQ, turn(dG))
                worst = _worst(worst, np.abs(RQ - turn(R)).max() / _size(R))
                for k in s:
                    want = turn(ds[k]) if np.ndim(s[k]) else ds[k]
                    worst = _worst(worst, np.abs(dsQ[k] - want).max() / _size(ds[k], np.asarray(s[k])))
        return _said(worst, 1e-8, "largest mismatch under turned and mirrored axes")

    def rotating_frame():
        """every rate, not only the stresses: a scalar's rate is the same for both observers, a tensor's differs by the turning"""
        worst, at, what = 0.0, 0.0, ""
        zero = 0 * I3
        for s in states():
            for R in (-1.0, -0.4, 0.8):
                G, Om = SHEAR, frame(R)
                dG_rot = -(Om @ G - G @ Om)                       # G constant for the fixed observer
                inside, turned = m.rate(G, zero, s), m.rate(G - Om, Om, s, dG_rot)
                found = []
                for k in s:
                    want = inside[k] - (Om @ s[k] - s[k] @ Om) if np.ndim(s[k]) else inside[k]
                    found.append((np.abs(turned[k] - want).max() / _size(inside[k], want, np.asarray(s[k])), f"rate of {k}"))
                R0, R1 = m.stress(G, zero, s), m.stress(G - Om, Om, s, dG_rot)
                found.append((np.abs(R1 - R0).max() / _size(R0), "stresses"))
                h = 1e-6
                d_in = (m.stress(G, zero, m.add(s, h, inside)) - m.stress(G, zero, m.add(s, -h, inside))) / (2 * h)
                G_at = lambda t: G - Om + t * dG_rot
                d_rot = (m.stress(G_at(h), Om, m.add(s, h, turned), dG_rot) - m.stress(G_at(-h), Om, m.add(s, -h, turned), dG_rot)) / (2 * h)
                want = d_in - (Om @ R0 - R0 @ Om)
                found.append((np.abs(d_rot - want).max() / _size(d_in, Om @ R0 - R0 @ Om, R0), "rate of the stresses"))
                for off, name in found:
                    if not np.isnan(worst) and not off <= worst:
                        worst, at, what = float(off), R, name
        ok, text = _said(worst, 1e-6, "same flow seen from a rotating frame: largest mismatch")
        return ok, text + ("" if ok else f" ({what}, frame rate R = {at})")

    def symmetric():
        worst = 0.0
        for s in states():
            for R in (-1.0, 0.8):
                T = m.stress(SHEAR, frame(R), s)
                worst = _worst(worst, np.abs(T - T.T).max() / _size(T))
        return _said(worst, 1e-10, "largest asymmetry of <u_i u_j>")

    def decay_isotropic():
        zero = 0 * I3
        out = m.run(zero, zero, m.start(ISO, 1.0), 0.0, [0.5, 1.0, 2.0, 4.0], dt=0.01)
        R = [ISO] + [m.stress(zero, zero, s) for s in out]
        b = max(np.abs(aniso(r)).max() for r in R[1:])
        k = [np.trace(r) / 2 for r in R]
        ok = bool(np.isfinite(b) and b < 1e-8 and all(x >= y - 1e-12 for x, y in zip(k, k[1:])))
        return ok, f"anisotropy {b:.1e}; k goes {k[0]:.3g} -> {k[-1]:.3g} by t = 4 k0/eps0"

    def rotation_no_shear():
        zero, Om = 0 * I3, frame(4.0)
        out = m.run(zero, Om, m.start(ISO, 1.0), 0.0, [0.5, 1.0, 2.0, 4.0], dt=0.01)
        b = 0.0
        for s in out:
            b = _worst(b, np.abs(aniso(m.stress(zero, Om, s))).max())
        if not np.isfinite(b):
            return False, "the law returned a value that is not a number"
        return AS_EXPECTED if b < 1e-8 else DIFFERS, f"isotropic turbulence in a rotating frame: anisotropy {b:.1e}"

    histories = [(f"shear, Sk/eps {sk}, R {R}", SHEAR, frame(R), 2 / 3 * I3, 1.0 / sk, 10.0)
                 for sk in (2, 18, 100) for R in (-1.5, -1.0, -0.5, 0.0, 0.5, 1.0)]
    for name, d in (("plane strain", [1, -1, 0]), ("axisymmetric contraction", [1, -0.5, -0.5]), ("expansion", [-1, 0.5, 0.5])):
        histories.append((name, np.diag(np.array(d, float)), 0 * I3, ISO, 0.1, 3.0))

    def history(G, Om, R0, eps, T, fine):
        """smallest eigenvalue over k and smallest dissipation share along one history; a blow-up is returned, other errors rise"""
        low_eig, low_eps = 0.0, 0.0
        m.fine = fine
        try:
            got = m.run(G, Om, m.start(R0, eps), 0.0, list(np.linspace(T / 20, T, 20)), dt=min(0.02, 0.4 * eps))
            for s in [m.start(R0, eps)] + got:
                R, k, dk, e = m.balance(G, Om, s)
                if not np.all(np.isfinite(R)) or not k > 0:
                    raise FloatingPointError(f"the stresses stopped being numbers with positive energy (k = {k:.3g})")
                eig = np.linalg.eigvalsh((R + R.T) / 2).min() / k
                share = e / (abs(np.sum(R * G)) + abs(dk) + 1e-30)
                if not np.isfinite(share):
                    raise FloatingPointError("the dissipation is not a number")
                low_eig, low_eps = min(low_eig, eig), min(low_eps, share)
            return low_eig, low_eps, None
        except FloatingPointError as e:
            return low_eig, low_eps, e
        finally:
            m.fine = 1.0

    def realisable():
        worst_eig, worst_eps, bad, stiff = 0.0, 0.0, [], []
        fails = lambda h: h[2] is not None or h[0] < -1e-8 or h[1] < -1e-5
        for name, G, Om, R0, eps, T in histories:
            one = history(G, Om, R0, eps, T, 1.0)
            if fails(one):
                two = history(G, Om, R0, eps, T, FINER)
                if one[2] is not None or two[2] is not None:
                    same = one[2] is not None and two[2] is not None and _same_blow_up(one[2], two[2])
                else:
                    same = fails(two) and all(abs(a - b) <= 0.1 * abs(a) + 1e-3 for a, b in zip(one[:2], two[:2]))
                if not same:
                    stiff.append(name)
                    continue
                bad.append(name + (" (blows up)" if two[2] is not None else ""))
                one = two
            worst_eig, worst_eps = min(worst_eig, one[0]), min(worst_eps, one[1])
        detail = (f"{len(histories)} histories; smallest eigenvalue over k {worst_eig:.3f}, smallest dissipation (share of P) {worst_eps:.1e}"
                  + (f"; fails in {len(bad)}: {', '.join(bad[:3])}" if bad else ""))
        if bad:
            return MISSED, detail
        if stiff:
            return CANT, f"{STIFF} in {len(stiff)} histories: {', '.join(stiff[:3])}"
        return MET, detail

    guarded("shear: dimensions", "proves: homogeneous under one rescaling of one history.  Not: that no constant carries a unit", dimensions)
    guarded("shear: turned and mirrored axes", "proves: the same law in every axis system, at two sheared states.  Not: other states", covariance)
    guarded("shear: change of rotating frame", "proves: at two states, every rate transforms as the equations of motion require.  Not: that the response to rotation is right", rotating_frame)
    guarded("shear: symmetric stresses", "proves: <u_i u_j> = <u_j u_i> at these states", symmetric)
    guarded("shear: isotropic decay", "proves: decays and stays isotropic (symmetry).  Not: the rate", decay_isotropic)
    guarded("shear: zero shear in a rotating frame", "an expectation, not a theorem: exact for linear terms only; real turbulence may grow anisotropic", rotation_no_shear)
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


def source_groups():
    """b11, b22, b12, P/eps of four sources: the runs of a source are averaged (Tavoularis & Corrsin; Tavoularis & Karnik;
    Rogers & Moin; Sarkar).  Two of them share an author."""
    runs = plain_shear_sources()
    groups = dict(TC=["Tavoularis & Corrsin"], TK=["Tavoularis & Karnik A", "Tavoularis & Karnik G"],
                  RM=["Rogers & Moin u", "Rogers & Moin w", "Rogers & Moin x"], Sarkar=["HOM24"])
    return {name: np.mean([runs[r] for r in members], axis=0) for name, members in groups.items()}


# S k/eps at St = 0 of the two simulated sources (hom23*U.dat: 2.36; HOM24/velocity.dat: 2.60)
STARTS = (2.36, 2.60)


def like_st(m):
    """the law from isotropy at the simulations' starting S k/eps, averaged over St 8 to 16 as the sources are"""
    out = []
    for sk in STARTS:
        states = m.run(SHEAR, 0 * I3, m.start(ISO, 1.0 / sk), 0.0, list(np.arange(8.0, 16.5, 1.0)))
        values = []
        for s in states:
            R, k, dk, eps = m.balance(SHEAR, 0 * I3, s)
            b = aniso(R)
            values.append([b[0, 0], b[1, 1], b[0, 1], -R[0, 1] / eps])
        out.append(np.mean(values, axis=0))
    return np.mean(out, axis=0)


def calibration(cand):
    m, rows, tried = Model(cand), [], 0
    src = np.array(list(source_groups().values()))
    centre = src.mean(0)
    half = np.abs(src - centre).max(0)                  # every source meets the line it is part of
    tried += 1
    try:
        got = like_st(m)
        for i, n in enumerate(("b11", "b22", "b12", "P/eps")):
            off = abs(got[i] - centre[i])
            ok = bool(off <= half[i])
            detail = f"{got[i]:+.3f}; four sources {centre[i]:+.3f}, line {half[i]:.3f} (the farthest source)"
            rows.append(Row("CALIBRATION", f"plain shear, St 8-16, {n}", MET if ok else MISSED,
                            detail if ok else detail + f"; beyond by {off - half[i]:.2g}"))
    except Exception as e:
        rows.append(Row("CALIBRATION", "plain shear, St 8-16", CANT, f"{type(e).__name__}: {e}"))
    for run in "uwx":
        tried += 1
        try:
            S, d = rogers_moin(run)
            d = d[(d[:, 0] >= 4) & (d[:, 0] <= 16)]
            St = d[:, 0]
            R = [np.array([[r[1], r[4], 0], [r[4], r[2], 0], [0, 0, r[3]]]) for r in d]
            k0 = np.trace(R[0]) / 2
            states = m.run(SHEAR, 0 * I3, m.start(R[0] / k0, d[0, 5] / (S * k0)), St[0], list(St[1:]))
            got = [m.stress(SHEAR, 0 * I3, s) for s in states]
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


def sense(model, measured):
    """the words of the warning: does the law's shear stress change with rotation the way the simulation's does?"""
    model = np.asarray(model, float)
    if not np.all(np.isfinite(model)):
        return "no value"
    if np.all(np.abs(model - 1) < 0.02):
        return "not at all"
    return "right sense" if (model.mean() - 1) * (np.mean(measured) - 1) > 0 else "wrong sense"


def hint(cand):
    """a warning and nothing more (judge, v2_ten_ideas finding 2): no target number is printed"""
    m, rows = Model(cand), []
    data = brethouwer()
    for R in (-0.5, -1.0):
        check = f"rotating shear, response at R = {R:g}"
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
            word = sense(model, meas)
            rows.append(Row("WARNING", check, SHOWN if word == "right sense" else WARNING, f"responds: {word}"))
        except Exception as e:
            rows.append(Row("WARNING", check, CANT, f"{type(e).__name__}: {e}"))
    return rows, 1
