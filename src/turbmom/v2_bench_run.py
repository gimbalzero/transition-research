"""Form 1c on a plane channel with the test bench: the search loop, the starts and the program that gives the word.  Lines and wording: reports/turbmom_ops/push/bench/plan.md, section 3 (conditions of the gate ruling).
Bulk velocity, friction, mean profile, profile of <uv>, Re_b and loss in wall units are never printed or returned; saved states stay out of the repository."""
import os
import pickle
import time
from pathlib import Path

import numpy as np

from . import v2_bench as B

SIZES = {"A": (7, 7, 1.0, 28), "B1": (11, 11, 1.0, 36), "B2": (11, 11, 1.5, 28), "test": (2, 2, 1.0, 12)}
AGES = {"plan": (0.01, 1.15, 1.5), "fine": (0.005, 1.07, 3.0)}
TOP, FEW = 0.05, 8                                                       # largest pseudo step; states kept for the mixing


def start_stirring(ch):
    """exp(-e/e5) in the motions of the viscous operator, e its eigenvalues, e5 the fifth smallest of the block and wave"""
    e, V = np.linalg.eigh(ch.visc)
    e5 = np.sort(e, -1)[..., 4:5]
    q = (V * np.exp(-e / np.where(e5 > 0, e5, 1))[..., None, :]) @ B.herm(V)
    q[:, 0] = 0
    return q


def start(ch, energy):
    Um = B.mean_profile(ch, lambda y: 16 * (1 - y ** 8))
    R = B.answer(ch, Um, start_stirring(ch), 5.0)
    return Um, R * energy / ch.total(R)


def carry(old, new, Um, R):
    """a state from one net to another through values on the points: waves by linear interpolation in kx and kz (weights >= 0, so averages stay possible), heights by projection"""
    from scipy.interpolate import BarycentricInterpolator
    x = np.r_[-1, old.y, 1]
    P = BarycentricInterpolator(x, np.eye(len(x)))(new.y)[:, 1:-1]                         # polynomials that vanish at the walls
    U1 = (new.phi.T * new.w) @ (P @ (old.phi @ Um))
    nh, no = new.nh, old.nh
    out = np.zeros((2, new.nw, new.n, new.n), complex)
    par = lambda s: np.stack([(1 - 2 * s) * r * np.ones(no) for r in B.RY])                # parity of (u, v, w) in block s

    def onto(s, w, wo):
        """matrix from the coefficients of old wave wo to those of new wave w: the same v-type and vorticity-type content at the new wave numbers"""
        f = old.f[s, wo].reshape(3, no, old.n)
        whole = np.concatenate([f, (par(s)[..., None] * f)[:, ::-1]], 1)
        g = np.einsum("yz,czb->cyb", P[:nh], whole)
        kx, kz, k = old.kx[wo], old.kz[wo], np.sqrt(old.k2[wo])
        a, b = (kx * g[0] + kz * g[2]) / k, (-kz * g[0] + kx * g[2]) / k                    # along and across the wave
        kx, kz, k = new.kx[w], new.kz[w], np.sqrt(new.k2[w])
        g = np.stack([(kx * a - kz * b) / k, g[1], (kz * a + kx * b) / k])
        return 2 * np.einsum("cya,cyb->ab", new.fw[s, w].conj(), g)
    for w in range(1, new.nw):
        ax, az = new.kx[w] / old.net.kx[1], new.kz[w] / old.net.kz[1]
        ix, iz = min(int(ax + 1e-9), old.net.nx - 1), min(int(az + 1e-9), old.net.nz - 1)
        area = new.net.kx[1] * new.net.kz[1] / (old.net.kx[1] * old.net.kz[1])
        for jx, tx in ((ix, 1 - (ax - ix)), (ix + 1, ax - ix)):
            for jz, tz in ((iz, 1 - (az - iz)), (iz + 1, az - iz)):
                if tx * tz > 1e-9 and jx < old.net.nx and jz < old.net.nz and jx + jz > 0:
                    for s in (0, 1):
                        O = onto(s, w, jz * old.net.nx + jx)
                        out[s, w] += area * tx * tz * O @ R[s, jz * old.net.nx + jx] @ B.herm(O)
    return U1, (out + B.herm(out)) / 2


class Run:
    """one search.  All that decides the next round is in self.st, saved after every round: a stopped run goes on bit-identically"""
    def __init__(self, ch, memory, s, st, Q=0, path=None, second=None, tell=print):
        self.ch, self.find, self.st, self.path, self.second, self.tell = ch, B.Search(ch, memory, s, Q), st, path, second, tell
        self.Q, self.copied = Q, time.time()
        leg = np.polynomial.legendre                                     # integral of phi_n from y = -1, on a fine grid
        self.up = np.stack([leg.legval(np.linspace(-1, 1, 801), leg.legint(leg.legfit(ch.y, f, len(ch.y) - 1), lbnd=-1)) for f in ch.phi.T], 1)

    @staticmethod
    def fresh(Um, R, dt=0.01, top=TOP):
        return dict(U=Um, R=R, dt=dt, top=top, n=0, mode="step", hist=[], best=np.inf, first=None, falls=0, energy=np.inf, word=None)

    def save(self):
        if self.path:
            p = Path(self.path)
            with open(p.with_suffix(".new"), "wb") as f:
                pickle.dump(self.st, f)
            os.replace(p.with_suffix(".new"), p)
            if self.second and time.time() - self.copied > 1500:
                with open(Path(self.second).with_suffix(".new"), "wb") as f:
                    pickle.dump(self.st, f)
                os.replace(Path(self.second).with_suffix(".new"), self.second)
                self.copied = time.time()

    def measure(self, ev, L, Um, R):
        """residuals of this state with the memory that belongs to it"""
        ch = self.ch
        look = self.find.look(ev, L, Um, R)
        X = L @ R
        dR = X + B.herm(X) + B.exchange(ev, R) + self.Q
        supply = max(look["make"] + ch.total(np.broadcast_to(self.Q, R.shape)), 1e-300)
        uv, du = ch.stress(R), (ch.dphi @ Um)[:ch.nh]
        e, t = np.linalg.eigvalsh(R), ch.mult * np.einsum("swaa->w", R).real
        own = np.where(e[..., -1] > 0, e[..., 0] / np.where(e[..., -1] > 0, e[..., -1], 1), 0)
        big = t > 1e-4 * t.sum()
        point = lambda U: float(np.abs(ch.nu * (ch.dphi @ U)[:ch.nh] - uv + ch.y[:ch.nh]).max()) if self.find.force == 1 else 0.0
        drive = self.find.drive(R)
        return dict(own_momentum=float(np.abs(self.up @ (drive - ch.nu * ch.mu * Um)).max()), floor=point(drive / (ch.nu * ch.mu)), rate=float((ch.mult * np.abs(np.linalg.eigvalsh(dR)).sum(-1)).sum() / 2 / supply), budget=abs(look["balance"]), momentum=float(np.abs(ch.nu * du - uv + ch.y[:ch.nh]).max()) if self.find.force == 1 else 0.0,
                    share=look["uv"], energy=look["energy"], lowest=min(look["lowest"], 0.0), own=float(min(own[:, big].min(), 0)) if big.any() else 0.0, bulk_=look["bulk"],
                    maps=look.get("maps", 0), uncertified=look.get("uncertified", 0), cuts=look.get("cuts", []))

    def close(self, m, tenth=1.0, frozen=False):
        """the lines of plan.md, section 3; tenth = 0.1: the tenfold step as changed on 26 December, frozen=True: as it was"""
        point = m["momentum"] < 0.005 * (tenth if frozen else 1) and (frozen or tenth == 1 or m["own_momentum"] < 0.005 * tenth)
        return m["rate"] < 0.01 * tenth and m["budget"] < 0.005 * tenth and point

    def round(self):
        st, ch = self.st, self.ch
        Um, R, dt = st["U"], st["R"], st["dt"]
        ev = B.evaluate(ch, self.find.memory, Um, R, self.find.s)
        L = ch.linear(Um)
        m = self.measure(ev, L, Um, R)
        R1, m["solver"] = B.solve_waves(L, ev, R, dt, self.Q, threads=ch.threads)
        U1 = self.find.renew_mean(Um, R1, dt)
        m["change"] = max(self.find.far(R1, R), float(np.abs(ch.phi @ (U1 - Um)).max() / np.abs(ch.phi @ Um).max()))
        st["n"] += 1
        st["falls"] = st["falls"] + 1 if m["energy"] < st["energy"] else 0
        st["energy"] = m["energy"]
        self.word(m)
        st["last"] = {k: v for k, v in m.items() if k != "bulk_"}
        self.tell("%s %3d %s  step %.4f  change %.1e  rate %.1e budget %.1e%% momentum %.1e (floor %.1e, own %.1e)  energy %.4f  share of <uv> %.3f  lowest %.1e own %.1e  maps %d uncertified %d most cuts %d  solver %.0e%s" % (
            time.strftime("%H:%M:%S", time.gmtime()), st["n"], st["mode"], dt, m["change"], m["rate"], 100 * m["budget"], m["momentum"], m["floor"], m["own_momentum"], m["energy"], m["share"], m["lowest"], m["own"], m["maps"], m["uncertified"],
            max(m["cuts"], default=0), m["solver"], "  FIRST LINE MET" if st["first"] and st["first"]["n"] == st["n"] else ""))
        if st["word"]:
            self.save()
            return
        if st["mode"] == "mix" and m["rate"] > 5 * st["best"]:                             # the mixing went astray: back to plain steps from the best state
            st.update(mode="step", hist=[], U=st["kept"][0], R=st["kept"][1], best=np.inf, wait=20)
            self.save()
            return
        if m["rate"] < st["best"]:
            st.update(best=m["rate"], kept=(Um, R))
        st["wait"] = max(st.get("wait", 0) - 1, 0)
        if st["mode"] == "step" and st["wait"] == 0 and (m["rate"] < 0.05 or (dt >= st["top"] and m["change"] < 0.02)):
            st.update(mode="mix", hist=[], dt=st["top"], best=m["rate"], kept=(Um, R))
        if st["mode"] == "mix":
            U1, R1 = self.mix(Um, R, U1, R1)
        else:
            st["dt"] = min(dt * float(np.clip(0.1 / max(m["change"], 1e-12), 0.5, 1.3)), st["top"])
        st["U"], st["R"] = U1, R1
        self.save()

    def mix(self, Um, R, U1, R1):
        """Anderson mixing of the last rounds; each wave counted in units of its own energy, the mean flow in its own"""
        ch, h = self.ch, self.st["hist"]
        h.append((Um, R, U1, R1))
        del h[:-FEW]
        tr = np.abs(np.einsum("swaa->sw", R)) + 1e-12 * ch.total(R)
        size = np.sqrt(ch.mult / ch.mult.sum() / tr)[..., None, None]
        size = np.where(np.arange(ch.nw)[None, :, None, None] > 0, np.sqrt(np.broadcast_to(size, tr.shape + (1, 1)) ** 2 / tr[..., None, None]), 0)
        us = 1 / np.linalg.norm(Um)
        f = [((b - a) * us, (d - c) * size) for a, c, b, d in h]
        M = np.array([[x[0] @ y[0] + np.vdot(x[1], y[1]).real for y in f] for x in f])
        M = M + 1e-10 * np.trace(M) * np.eye(len(M))
        c = np.linalg.solve(M, np.ones(len(M)))
        c /= c.sum()
        if np.abs(c).sum() > 1e3:
            del h[:-1]
            c = np.ones(1)
        return sum(a * q[2] for a, q in zip(c, h)), sum(a * q[3] for a, q in zip(c, h))

    def word(self, m):
        """section 3 of the plan, first line that fits; st["new"]: with the tenfold step as changed on 26 December, st["old"]: as frozen before.  st["word"] is set when both are known"""
        st = self.st
        counts = m["uncertified"] == 0 and m["solver"] < 1e-6
        negative = m["lowest"] < -1e-4 or m["own"] < -1e-2
        now = {k: m[k] for k in ("bulk_", "energy", "share")}
        for k in ("new", "old"):
            st.setdefault(k, None)
        both = None
        if m["share"] < 0.01 and st["falls"] >= 20:
            both = "died" if counts else "didn't count"
        elif self.close(m) and st["first"] is None:
            st["first"] = dict(now, n=st["n"])
        if both is None and st["first"]:
            moved = max(abs(now[k] / st["first"][k] - 1) for k in now)
            for k, frozen in (("new", False), ("old", True)):
                if st[k] is None and self.close(m, 0.1, frozen):
                    st[k] = "didn't count" if not counts else "didn't settle" if moved > 0.005 else "settled but negative" if negative else "settled"
                    if k == "new" or st["new"] is None:
                        st["moved"], st["end"], st["floor"] = moved, dict(now), m["floor"]
        if both is None and (st["n"] >= 400 or m["energy"] > 1e4 or not np.isfinite(m["energy"])):
            both = "didn't settle"
        if both is None and st["new"] and m["floor"] > 5e-4:             # the frozen line is out of this state's reach
            both = "didn't settle"
        if both:
            st["new"], st["old"] = st["new"] or both, st["old"] or both
        if st["new"] and st["old"]:
            st["word"] = st["new"]
            st.setdefault("end", dict(now))


def fades(ch, R, s):
    """form 1c's fading at the middle of every age step, from the present averages (choice 7), as Form1c does it"""
    A, J, out = B.empty(ch), np.zeros_like(R), []
    for d in np.diff(s):
        h = ch.fade(J + d / 2 * A @ R @ B.herm(A))
        e = B.spread(lambda K: B.expm(d / 2 * K), ch.threads, -(h + ch.visc) / 2)
        mid = e @ A
        J, A = J + d * mid @ R @ B.herm(mid), e @ mid
        out.append(h)
    return out


def real_time(ch, Um, R, G, factor, dt, border, pool):
    """W: form 1c from a settled state in real time.  G: its memory at the ages 0, dt, 2 dt, ...; the past is kept as it was, R now is multiplied by factor"""
    from .v2_bench_cap import Cap
    J = len(G) - 1
    return B.March(ch, Um, R * factor, dt, J, fading=lambda R, J: fades(ch, R, dt * np.arange(J + 1)), cap=lambda R: Cap(R, border, pool), G=G[1:], old=[R] * J)


class Arrival(Run):
    """arrival.md: the same state carried on with renew_together (only G held); at most 30 evaluations"""
    @staticmethod
    def after(end):
        st = Run.fresh(end["U"], end["R"], dt=0.5, top=0.5)
        st.update(mode="mix", seen=[], base=end["end"], base_word=end["word"])
        return st

    def round(self):
        from .pair_sum_bench import renew_together
        st, ch = self.st, self.ch
        Um, R = st["U"], st["R"]
        ev = B.evaluate(ch, self.find.memory, Um, R, self.find.s)
        m = self.measure(ev, ch.linear(Um), Um, R)
        st["n"] += 1
        seen = st["seen"]
        seen.append([m[k] for k in ("bulk_", "energy", "share")])
        move = np.abs(np.diff(np.log(np.array(seen[-4:])), axis=0)) if len(seen) > 1 else np.full((1, 3), np.inf)
        q = np.minimum(np.nan_to_num(move[-1] / np.maximum(move[-2], 1e-300), nan=0.0, posinf=1.0), 1 - 1e-9) if len(move) > 1 else 1 - 1e-9
        come = np.where(move[-1] < 2e-5, 0, move[-1] * q / (1 - q))
        done = len(move) == 3 and move.max() < 5e-4 and come.max() < 1e-3 and self.close(m, 0.1)
        self.tell("%s %3d arrival  changes %s%%  still to come %s%%  rate %.1e budget %.1e%% momentum %.1e  energy %.4f  share of <uv> %.3f  lowest %.1e own %.1e  uncertified %d most cuts %d" % (
            time.strftime("%H:%M:%S", time.gmtime()), st["n"], np.round(100 * move[-1], 3), np.round(100 * come, 3), m["rate"], 100 * m["budget"], m["momentum"], m["energy"], m["share"], m["lowest"], m["own"], m["uncertified"], max(m["cuts"], default=0)))
        off = np.array(seen[-1]) / [st["base"][k] for k in ("bulk_", "energy", "share")] - 1
        st["off"], st["negative"] = off, m["lowest"] < -1e-4 or m["own"] < -1e-2
        st["last"], st["end"] = {k: v for k, v in m.items() if k != "bulk_"}, dict(zip(("bulk_", "energy", "share"), seen[-1]))
        if done and m["uncertified"] == 0:
            st["word"] = "converged" if not st["base_word"].startswith("settled") else "arrived" if np.abs(off).max() < 5e-3 else "not arrived"
        elif st["n"] >= 30 or m["energy"] > 1e4 or not np.isfinite(m["energy"]):
            st["word"] = "no answer on arrival"
        if st["word"] is None:
            R1, st["inner"] = renew_together(ch, ev, Um, R, self.Q, dt=st["dt"], tol=0.1, most=20, threads=ch.threads)
            U1 = self.find.renew_mean(Um, R1, st["dt"])
            st["U"], st["R"] = self.mix(Um, R, U1, R1)
        self.save()


class Possible(Run):
    """possible_steps.md: plain steps, no mixing, no motion may lose more than four fifths of its energy in a round, so R is never negative.  One setting: STEP, KEEP, border 1e-6, MOST"""
    STEP, KEEP, BORDER, MOST = 0.05, 0.2, 1e-6, 800

    @classmethod
    def fresh(cls, Um, R):
        return dict(Run.fresh(Um, R, dt=cls.STEP, top=cls.STEP), track=[], floor_of_all=0.0)

    def hold(self, R, R1):
        """R1, but no motion measured against R below KEEP; returns it, the number of motions held and the energy this adds"""
        e, V = np.linalg.eigh(R)
        q = np.sqrt(np.maximum(e, self.BORDER * np.maximum(e[..., -1:], 1e-300)))
        lam, W = np.linalg.eigh((B.herm(V) @ R1 @ V) / q[..., None] / q[..., None, :])
        A = V @ (q[..., None] * W)
        low = lam < self.KEEP
        low[:, 0] = False
        out = (A * np.maximum(lam, self.KEEP)[..., None, :]) @ B.herm(A)
        out[:, 0] = 0
        added = (self.ch.mult * (np.where(low, self.KEEP - lam, 0) * (np.abs(A) ** 2).sum(-2)).sum(-1)).sum() / 2
        return (out + B.herm(out)) / 2, int(low.sum()), float(added)

    def round(self):
        """one evaluation, one step.  The words are given by the caller, from st["track"] and the residuals"""
        st, ch = self.st, self.ch
        Um, R = st["U"], st["R"]
        ev = B.evaluate(ch, self.find.memory, Um, R, self.find.s)
        L = ch.linear(Um)
        m = self.measure(ev, L, Um, R)
        R1, m["solver"] = B.solve_waves(L, ev, R, self.STEP, self.Q, threads=ch.threads)
        R1, m["held"], m["held_energy"] = self.hold(R, R1)
        U1 = self.find.renew_mean(Um, R1, self.STEP)
        st["n"] += 1
        st["floor_of_all"] = min(st["floor_of_all"], m["lowest"])
        st["track"].append([m[k] for k in ("bulk_", "energy", "share")])
        st["last"] = {k: v for k, v in m.items() if k != "bulk_"}
        self.tell("%s %3d possible  rate %.1e budget %.1e%% momentum %.1e (floor %.1e, own %.1e)  energy %.4f  share of <uv> %.3f  lowest %.1e own %.1e  held %d  maps %d uncertified %d  solver %.0e" % (
            time.strftime("%H:%M:%S", time.gmtime()), st["n"], m["rate"], 100 * m["budget"], m["momentum"], m["floor"], m["own_momentum"], m["energy"], m["share"], m["lowest"], m["own"], m["held"], m["maps"], m["uncertified"], m["solver"]))
        st["U"], st["R"] = U1, R1
        self.save()
        return m


def cap_tight(job):
    """for real time: r, S, border -> M, certified?, cut motions, by cap_newton.py.  The demand is certified to 1e-7 of the border (never below 1e-13 of the largest motion),
    so that it holds to 1e-6 also on motions right at the border"""
    from .cap_newton import cap
    r, S, border = job
    M, ok, _, _ = cap(r, S, max(1e-7 * border, 1e-13))
    return M, ok, int((np.linalg.eigvalsh(M) < 1 - 1e-4).sum())


class RealTime:
    """real_time.md: form 1c's own motion from a start without a past (T = 0), no search: exact linear motion, exchange by the trapezoid, the cap on every age after every step.
    No search.  Not solved exactly: motions below the border (a share of the largest of their block and wave) have no memory; births older than the window are dropped; h is taken at the start of a step.
    watch: after every step the largest eigenvalue of S = G R(birth) G^H against R(t), over all ages, on the motions above the border.  All that decides the next step is in state(), saved after every step"""
    def __init__(self, ch, Um, R, dt, window, border=1e-6, pool=None, Q=0, st=None, off=False, watch=False):
        from .v2_bench_cap import Cap
        self.border, self.watch, self.over = border, watch, 0.0
        self.J = int(round(window / dt))
        self.m = B.March(ch, Um, R, dt, self.J, fading=lambda R, J: fades(ch, R, dt * np.arange(J + 1)), cap=self.capped(Cap, border, pool), Q=Q, off=off)
        self.ch, self.bad, self.track, self.due = ch, 0, [], None
        if st:
            m = self.m
            m.U, m.R, m.G, m.old, m.t, self.track, self.bad = (st[k] for k in ("U", "R", "G", "old", "t", "track", "bad"))
        else:
            self.look()

    def capped(self, Cap, border, pool):
        def make(R):
            c, inside = Cap(R, border, pool), Cap.__call__

            def go(G, birth):
                was = c.bad
                G = inside(c, G, birth)
                self.bad += c.bad - was
                return G
            go.start = c.start
            return go
        return make

    def state(self):
        m = self.m
        return dict(U=m.U, R=m.R, G=m.G, old=m.old, t=m.t, track=self.track, bad=self.bad)

    def look(self):
        """t, bulk velocity, energy of the swirls, largest <uv>, lowest average over all, lowest over its own wave (waves with over 1e-4 of the energy), total energy, supply - loss"""
        ch, m = self.ch, self.m
        e, t = np.linalg.eigvalsh(m.R), ch.mult * np.einsum("swaa->w", m.R).real
        own = np.where(e[..., -1] > 0, e[..., 0] / np.where(e[..., -1] > 0, e[..., -1], 1), 0)[:, t > 1e-4 * t.sum()]
        mean = ch.phi.T @ ch.w
        net = mean @ m.U + ch.total(np.broadcast_to(m.Q, m.R.shape)) - ch.nu * (ch.mu * m.U ** 2).sum() - 2 * ch.total(ch.visc @ m.R)
        self.track.append([m.t, mean @ m.U / 2, ch.total(m.R), np.abs(ch.stress(m.R)).max(), min(e.min() / e.max(), 0), min(own.min(), 0), (m.U ** 2).sum() / 2 + ch.total(m.R), net, mean @ m.U])
        return self.track[-1]

    def step(self):
        self.m.step()
        if self.watch:
            self.over = max(self.over, self.demand())
        return self.look()

    def demand(self):
        """largest eigenvalue of S against R(t), over all ages: 1 is the edge of the demand"""
        m, most = self.m, 0.0
        for s in range(2):
            for w in range(1, self.ch.nw):
                e, v = np.linalg.eigh(m.R[s, w])
                k = e > self.border * e[-1]
                P = (v[:, k] / np.sqrt(e[k])).conj().T
                for G, r in zip(m.G, m.old):
                    X = P @ G[s, w]
                    most = max(most, np.linalg.eigvalsh(X @ r[s, w] @ X.conj().T)[-1])
        return float(most)

    def leak(self, a, b):
        """miss of the energy budget between two entries of the track, over the work of the driving"""
        q = np.array(self.track[a:b + 1], float)
        trap = lambda y: ((y[1:] + y[:-1]) / 2 * np.diff(q[:, 0])).sum()
        return float((q[-1, 6] - q[0, 6] - trap(q[:, 7])) / trap(q[:, 8]))
