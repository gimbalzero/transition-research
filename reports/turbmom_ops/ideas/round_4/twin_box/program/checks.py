"""Checks before production (plan.md, "Checks before production", and more).  Printed: pass, fail, relative residuals.  No reading of the stirred box is formed or printed.
  python checks.py          all, in independent parts on 4 processes"""
import importlib.util, os, sys, tempfile
from importlib.machinery import SourceFileLoader
from pathlib import Path
import numpy as np
import twin_box as B
import words as W
from form.v2_alive import Box
from form.v2_joint import Joint

IDEAS = Path(__file__).resolve().parents[3]
L = B.LANES
none = lambda n: np.zeros((0, len(n.st), 4, L))
cplx = lambda u: np.swapaxes(u.reshape(len(u), 3, 2, L)[:, :, 0] + 1j * u.reshape(len(u), 3, 2, L)[:, :, 1], 1, 2).swapaxes(0, 1)      # [lane, wave, 3]
size = lambda a: np.sqrt((abs(a) ** 2).sum())
miss = lambda a, b: size(a - b) / size(b)


def real(u):
    """[lane, wave, 3] complex to the kernel's order"""
    v = np.moveaxis(np.stack([u.real, u.imag], -1), 0, -1)
    return v.reshape(len(v), 6, L)


def state(n, tilt, rng, scale=0.1):
    k = n.k(tilt)
    u = rng.standard_normal((L, n.H, 3, 2)) @ np.array([1, 1j]) * scale
    return u - ((u * k).sum(-1) / (k * k).sum(1))[..., None] * k


def by_pairs(n, u, tilt, sign):
    """the plan's equation as it stands, every ordered pair p + q = k of all waves, no trio list, mirrors not used.  sign: name of a trio -> [lane]"""
    k, v, H = np.concatenate([n.k(tilt), -n.k(tilt)]), np.concatenate([u, u.conj()], 1), n.H
    lab = n.half + [B.neg(l) for l in n.half]
    at = {l: i for i, l in enumerate(lab)}
    N = np.zeros_like(v)
    for i, p in enumerate(lab):
        for j, q in enumerate(lab):
            s = tuple(a + b for a, b in zip(p, q)); o = at.get(s)
            if o is None or not any(np.cross(p, q)):
                continue
            N[:, o] += -1j * (sign[B.name_of((B.neg(s), p, q))] * (k[o] * v[:, j]).sum(-1))[:, None] * v[:, i]
    return N - ((N * k).sum(-1) / (k * k).sum(1))[..., None] * k


def old_program():
    """the committed exact program of the earlier small box, read only for its equations"""
    path = IDEAS / "v2_small_box_program.py.txt"
    spec = importlib.util.spec_from_loader("old_box", SourceFileLoader("old_box", str(path)))
    m = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    spec.loader.exec_module(m)
    sys.dont_write_bytecode = keep
    return m


def old_net(m, n, tilt, nu):
    """my waves in the earlier program's own class; its net starts upright, so its start is my net at this tilt"""
    m.SHEAR, m.NU, m.UNIT = B.SHEAR, nu, np.full(3, n.unit)
    hi = B.NETS[n.which][1]

    class Mine(m.Net):
        def __init__(self):
            super().__init__(n.unit * hi ** 0.5)
    o = Mine()                                                           # all waves up to the same length: the long ones stay at zero and are left out below
    place = np.array([o.half.index(l) for l in n.half])
    o.k0 = o.k0.copy(); o.k0[:, 1] -= tilt * o.k0[:, 0]
    return o, place


def old_rhs(m, n, u, tilt, nu):
    o, place = old_net(m, n, tilt, nu)
    v = np.zeros((L, o.H, 3), complex); v[:, place] = u
    return m.triads(o, v, 0.0)[:, place], m.linear(o, v, 0.0)[:, place]


class Signed(Box):
    """form 1c's box on my net, tilt from -1/2, every coupling with the trio's sign"""
    def __init__(self, n, nu, flip):
        full = n.half + [B.neg(l) for l in n.half]
        at = {l: i for i, l in enumerate(full)}
        super().__init__(np.array(full) * n.unit, [[at[l] for l in t] for t in n.trios], nu, B.SHEAR)
        self.e = np.where(flip, -1.0, 1.0)

    def at(self, t):
        k = self.k0.copy()
        k[:, 1] += (0.5 - self.S * t) * k[:, 0]
        return k

    def coef(self, k):
        return [self.e[:, None, None, None] * b for b in super().coef(k)]


def form_map(n):
    """put-back map of the form's trio memory on my net"""
    full = n.half + [B.neg(l) for l in n.half]
    at, num = {l: i for i, l in enumerate(full)}, {t: i for i, t in enumerate(n.trios)}
    back = lambda l: (l[0], l[1] + l[0], l[2])
    m = dict(wave=np.array([at.get(back(l), -1) for l in full]), old=[], perm=[], conj=[], ok=[])
    for t in n.trios:
        o = [back(l) for l in t]; name = B.name_of(o); good = name in num; c = tuple(sorted(o)) != name
        m["ok"].append(good); m["conj"].append(c); m["old"].append(num.get(name, 0))
        m["perm"].append([name.index(B.neg(l) if c else l) for l in o] if good else [0, 1, 2])
    return {k: np.array(v) for k, v in m.items()}


def form_1c(n, kind, draw, rng, shear=B.SHEAR, birth=True):
    """form 1c, its own program: averages after 8 steps, in shear a put-back, 4 steps.  Same start for every twin.  birth=False: signs stay with the box label (a control)"""
    from form.v2_alive import step
    b = Signed(n, 1 / 8, B.flips(n.which, kind)[:, draw])
    b.every, b.S = True, shear
    A = rng.standard_normal((n.H, 3, 3)) + 1j * rng.standard_normal((n.H, 3, 3))
    R = A @ np.conj(np.swapaxes(A, 1, 2)) / n.H
    R = np.concatenate([R, R.conj()])
    k = b.at(0.0); P = np.eye(3) - k[:, :, None] * k[:, None, :] / (k * k).sum(1)[:, None, None]
    R = P @ R @ P
    f, dt = Joint(5), 0.5
    f.begin(b, dt)
    used = 0.0
    for i in range(12):                                                    # 8 steps, put-back, 4 steps
        if i == 8 and shear:
            m = form_map(n)
            R = np.where(m["wave"][:, None, None] >= 0, R[m["wave"]], 0)
            f.remap(m)
            f.S = np.where(m["wave"][:, None, None] >= 0, f.S[:, m["wave"]], 0)
            if kind == "plain" and birth:
                b.e = np.where(B.flips(n.which, kind, 1)[:, draw], -1.0, 1.0)
        R, N = step(b, f, R, (i % 8) * dt if shear else 0.0, dt)
        used = max(used, size(N) * dt / size(R))
    return R, used


def linear_by_averages(m, n, re, shear):
    """known answer without trios: averages of the stirred box moved by the closed solution, no draws.  Per unit time after the thrown-away pieces: [loss, -uv, dropped]"""
    nu, dt, steps = 1 / re, B.DT, round(B.CHUNK / B.DT)
    m.NU, m.SHEAR = nu, shear
    tilt = lambda i: shear * i * dt - 0.5 if shear else 0.0
    R, tot = np.zeros((n.H, 3, 3)), np.zeros(3)
    amp2 = dt / (4 * len(n.st))

    class O: pass
    M = []
    for i in range(steps):
        o = O(); o.k0 = n.k(tilt(i)); o.moving = (n.lab[:, 0] != 0) & (shear != 0)
        o.at = lambda t, k=o.k0: k - m.SHEAR * t * np.stack([0 * k[:, 0], k[:, 0], 0 * k[:, 0]], 1)
        half = []
        for t in (dt / 2, dt):
            cols = []
            for a in range(3):                                             # the closed solution holds for motion across k: feed it the projected unit vectors
                P = np.eye(3)[a] - o.k0[:, a:a + 1] * o.k0 / (o.k0 ** 2).sum(1)[:, None]
                with np.errstate(all="ignore"):                               # its branch for moving waves divides by zero where it isn't used
                    cols.append(m.linear_solution(o, P + 0j, t).real)
            half.append(np.stack(cols, -1))
        M.append(half)
    def rates(R, i, s):
        k = n.k(tilt(i + s))
        return np.array([2 * nu * ((k * k).sum(1) * np.einsum("haa->h", R)).sum(), -2 * R[:, 0, 1].sum()])
    def add(R, tl):
        k = n.k(tl)[n.st]
        R[n.st] += 2 * amp2 * (np.eye(3) - k[:, :, None] * k[:, None, :] / (k * k).sum(1)[:, None, None])
    pieces = B.CHUNKS["B" if shear else "A"]
    for p in range(pieces):
        for i in range(steps):
            mid, end = (x @ R @ np.swapaxes(x, 1, 2) for x in M[i])
            if p >= B.THROWN:
                tot[:2] += dt / 6 * (rates(R, i, 0) + 4 * rates(mid, i, 0.5) + rates(end, i, 1))
            R = end
            if shear and i == steps - 1:
                if p >= B.THROWN:
                    tot[2] += np.einsum("haa->", R[n.gone])
                R = np.where((n.old >= 0)[:, None, None], R[n.old], 0)
                add(R, -0.5)
            else:
                add(R, tilt(i + 1))
    return tot / (B.CHUNK * (pieces - B.THROWN))


class Page:
    """lines of one part, and whether all passed"""
    def __init__(self): self.lines, self.good = [], True
    def show(self, x): self.lines.append(x)

    def want(self, what, q):
        self.good &= bool(q); self.show(f"{what}: {'pass' if q else 'FAIL'}")

    def tell(self, what, value, limit):
        q = bool(value < limit); self.good &= q
        self.show(f"{what}: {value:.1e} {'pass' if q else 'FAIL'} (limit {limit:g})")


def signs_page(page, n, which, kinds, plan, changed):
    show, want, tell = page.show, page.want, page.tell
    waves, trios, per, share, stirred = plan
    R, Z, _ = B.rings(n)
    show(f"--- net {which}: {2 * n.H} waves, {n.T} trios, {len(R) / n.T:.1f} rings on each, {2 * len(n.st)} stirred")
    want("counts of the plan", (2 * n.H, n.T, round(len(R) / n.T), 2 * len(n.st)) == (waves, trios, per, stirred) and (share is None or round(n.even_share, 2) == share))
    # signs
    for kind in kinds:
        f = B.flips(which, kind)
        c = f[R].sum(1) % 2 == 1                                       # [ring, sign draw]
        m = Z <= B.GUARD[which] + 1e-9
        if kind == "guarded":
            tell("guarded signs: carrier rings changed, 32 sign draws", c[m].sum(), 1)
            tell(f"guarded signs: share of all rings changed, {c[:, :16].mean():.3f}, off the plan's {changed}", abs(c.mean() - changed), 0.03)
        if kind == "plain":
            tell(f"plain signs: share of rings changed, {c[:, :16].mean():.3f}, off a half", abs(c.mean() - 0.5), 0.02)
        if kind == "renamed":
            tell("renamed signs: rings changed", c.sum(), 1)
        if kind == "renamed":
            coin = np.array([B.coins("renamed net 1", (l,))[:32] for l in n.half])       # one coin for each wave, tied group or trio
        else:
            coin = f[np.unique(B.groups(which)[B.groups(which) >= 0])] if kind == "guarded" else f
        like = lambda q: abs((1 - 2.0 * q).T @ (1 - 2.0 * q) / len(q) - np.eye(32)).max()
        tell(f"{kind} signs: {len(coin)} coins, two sign draws alike, worst of 496 pairs, in standard errors", like(coin) * len(coin) ** 0.5, 5)
        if kind == "guarded":
            g = B.groups(which); big = np.bincount(g[g >= 0]).max()
            show(f"   trio by trio two draws can still be alike, {like(f[g >= 0]):.2f} at most: one tied group holds {big} of the {(g >= 0).sum()} free trios")


def one_net(page, which, shear):
    """counts and signs (with shear 0), then one evaluation of the right-hand side"""
    show, want, tell = page.show, page.want, page.tell
    rng = np.random.default_rng([7777, "12s".index(which[0]), shear > 0]); old = old_program()
    plan = {"1": (230, 1456, 32, .88, 54), "2": (428, 4854, 55, .92, 66), "side": (256, 2516, 82, None, 6)}
    changed = {"1": .454, "2": .442, "side": .281}

    n = B.net(which); tilts = (-0.5, 0.13, 0.5) if shear else (0.0,)
    kinds = ["guarded"] + (["plain"] if which != "side" else []) + (["renamed"] if which == "1" else [])
    if not shear:
        signs_page(page, n, which, kinds, plan[which], changed[which])
    show(f"net {which}, tilts {tilts}, shear {shear:g}, true and random signs")
    en = di = mi = ke = tr = li = sq = 0.0; differ = 9.0
    for tilt in tilts:
        for kind in ["true"] + kinds[:1 if shear == 0 else 2]:
            x = B.Stepper(n, 8, shear)
            f = B.flips(which, kind)[:, :L]
            x.signs(f)
            u = state(n, tilt, rng); x.u[:] = real(u)
            d = cplx(x.once(tilt)[0]); k = n.k(tilt)
            kdot = np.stack([0 * k[:, 0], -shear * k[:, 0], 0 * k[:, 0]], 1)
            di = max(di, size((d * k).sum(-1) + (u * kdot).sum(-1)) / size(d * np.sqrt((k * k).sum(1))[:, None]))
            y = B.Stepper(n, 8, shear, 0.0); y.u[:] = x.u
            lin = cplx(y.once(tilt)[0]); N = d - lin
            old_n, old_l = old_rhs(old, n, u, tilt, 1 / 8)
            if not shear:
                k2 = (k * k).sum(1)
                old_l = -k2[None, :, None] / 8 * u                 # that program's S isn't zero
            li = max(li, miss(lin, old_l))
            if kind == "true":
                # its product runs over every wave up to the largest: waves outside my net are zero, so nothing is added
                tr = max(tr, miss(N, old_n)); true_u, true_N = u, N
            else:
                differ = min(differ, miss(N, old_n))
            if which == "1" or (tilt in (0.0, 0.13) and kind != "true"):
                e = {t: np.where(f[i], -1.0, 1.0) for i, t in enumerate(n.trios)}
                ref = by_pairs(n, u, tilt, e)
                ke = max(ke, miss(N, ref[:, :n.H])); mi = max(mi, miss(ref[:, n.H:], N.conj()))
            # trio by trio, true signs and these signs on the same state
            one, two = B.Stepper(n, 1e300, 0.0), B.Stepper(n, 1e300, 0.0)
            one.u[:] = two.u[:] = x.u; two.signs(f)
            s1, s2 = np.zeros((n.H, L)), np.zeros((n.H, L))
            for s in (one, two):
                s.b.T = 1; s.b.S = 0.0
            lab = n.lab.copy(); lab[:, 1] -= tilt * lab[:, 0]
            one.b.lab = two.b.lab = lab.ctypes.data
            pt, ps, pf = one.b.tri, one.b.side, two.b.flip
            for t in range(n.T):
                for s in (one, two):
                    s.b.tri, s.b.side = pt + 12 * t, ps + 12 * t
                two.b.flip = pf + B.LANES // 8 * t
                a, b = one.once(0.0)[0], two.once(0.0)[0]
                w = n.tri[t]
                en = max(en, (abs((b[w] * x.u[w]).sum((0, 1))) / np.sqrt((b[w] ** 2).sum((0, 1)) * (x.u[w] ** 2).sum((0, 1)))).max())
                s1[w] += (a[w] ** 2).sum(1); s2[w] += (b[w] ** 2).sum(1)
            sq = max(sq, abs(s1 - s2).max() / s1.max())
    tell("  energy, trio by trio, over |u||N|", en, 1e-12)
    tell("  divergence of the right-hand side", di, 1e-12)
    tell("  mirrors: the other half computed without using them", mi, 1e-12)
    tell("  signed sum against the plan's equation, all pairs p + q = k", ke, 1e-12)
    tell("  true signs against the committed program's product", tr, 1e-12)
    tell("  linear motion against the committed program's", li, 1e-12)
    tell("  squared couplings summed on each wave, twin less true", sq, 1e-14)
    want("  the twin's right-hand side itself does differ (over a tenth)", differ > 0.1)


def put_backs(page):
    show, want, tell = page.show, page.want, page.tell
    rng, old = np.random.default_rng([7777, 10]), old_program()
    show("--- a trio that lives over a put-back")
    for which in "12":
        n = B.net(which); num = {t: i for i, t in enumerate(n.trios)}
        i, j = np.array([(num[o], i) for i, t in enumerate(n.trios) if (o := B.name_of([(a, b + a, c) for a, b, c in t])) in num]).T
        bad = sum(int((B.flips(which, "plain", p + 1)[j] != B.flips(which, "plain", p)[i]).sum()) for p in range(B.CHUNKS["B"]))
        tell(f"net {which}: {len(i) / n.T:.2f} of the trios stay, {(n.old >= 0).mean():.2f} of the waves; signs changed over 55 put-backs", bad, 1)
        moved = n.lab[:, 0] != 0
        fresh = (B.flips(which, "plain", 1) != B.flips(which, "plain", 0)).any(1)
        want("   control: signs tied to the box label would jump", (B.flips(which, "plain", 0)[j] != B.flips(which, "plain", 0)[i]).mean() > 0.2 and fresh.any())
        k = n.k(0.5)
        tell("   a kept wave's vector over the put-back", abs(n.k(-0.5) - k[n.old])[n.old >= 0].max(), 1e-12)


def blind_form(page):
    show, want, tell = page.show, page.want, page.tell
    rng, old = np.random.default_rng([7777, 11]), old_program()
    show("--- form 1c itself (its committed program), net 1, same start")
    n = B.net("1"); go = lambda *a: form_1c(n, *a[:2], np.random.default_rng(7778), *a[2:])
    for shear, kind, text in ((0.0, "guarded", "no shear, as box A"), (B.SHEAR, "plain", "shear, over a put-back, as box B")):
        base, used = go("true", 0, shear)
        want(f"{text}: its exchange is at work (over 1% of the averages in a step)", used > 0.01)
        tell(f"   averages, {kind} twin less true, 2 sign draws", max(miss(go(kind, d, shear)[0], base) for d in (0, 1)), 1e-12)
    want("   control: signs tied to the box label would be seen by it after a put-back", miss(go("plain", 0, B.SHEAR, False)[0], base) > 1e-3)


def stepping(page):
    show, want, tell = page.show, page.want, page.tell
    rng, old = np.random.default_rng([7777, 12]), old_program()
    show("--- stepping")
    for which in "12":
        n = B.net(which)
        x = B.Stepper(n, 8, B.SHEAR, 0.0)
        u = state(n, -0.5, rng); x.u[:] = real(u)
        x.advance(-0.5, 100, none(n))
        old.NU, old.SHEAR = 1 / 8, B.SHEAR
        o = type("O", (), {})(); o.k0 = n.k(-0.5); o.moving = n.lab[:, 0] != 0; o.at = lambda t: n.k(-0.5 + B.SHEAR * t)
        ref = np.array([old.linear_solution(o, v, B.CHUNK) for v in u])
        tell(f"net {which}: linear motion against the closed solution, S t = 1", max(miss(a, b) for a, b in zip(cplx(x.u), ref)), 1e-6)
    n = B.net("1"); end = {}
    u = real(state(n, -0.5, rng))
    for h in (1, 2, 4, 8):
        x = B.Stepper(n, 16, B.SHEAR, 1.0, B.DT / h); x.signs(B.flips("1", "plain")[:, :L]); x.u[:] = u
        x.advance(-0.5, 50 * h, none(n)); end[h] = x.u.copy()
    order = np.log2(size(end[1] - end[2]) / size(end[2] - end[4]))
    tell(f"net 1, signed, sheared, up to time 2: order of the step {order:.2f}, off 4", abs(order - 4), 0.3)
    tell("   step 0.04 against 0.005", miss(end[1], end[8]), 1e-4)

    n = B.net("1"); r = np.where(np.array([B.coins("renamed net 1", (l,))[:L] for l in n.half]), -1.0, 1.0)
    g = B.noise(7779, range(L), 0, 50, len(n.st)); u = real(state(n, 0.0, rng))
    x, y = B.Stepper(n, 8, 0.0), B.Stepper(n, 8, 0.0)
    x.u[:] = u; y.u[:] = r[:, None] * u; y.signs(B.flips("1", "renamed")[:, :L])
    x.advance(0.0, 50, g); y.advance(0.0, 50, np.ascontiguousarray(r[n.st][:, None] * g))
    tell("renamed twin, renamed start and noise, up to time 2", miss(r[:, None] * y.u, x.u), 1e-8)

    n = B.net("2"); x = B.Stepper(n, 8, B.SHEAR); x.signs(B.flips("2", "plain")[:, :L])
    x.u[:] = u0 = real(state(n, -0.5, rng)); x.advance(-0.5, 100, B.noise(7779, range(L), 1, 99, len(n.st)))
    whole = (x.u ** 2).sum((0, 1)) - (u0 ** 2).sum((0, 1)) - x.acc[B.KICKED] - B.SHEAR * x.acc[B.MINUS_UV] + x.acc[B.LOST_ALL] - x.acc[B.MISS]
    tell("energy books close: change = kicks + work - loss + what the step misses", abs(whole).max() / x.acc[B.KICKED].max(), 1e-12)
    tell("   what the step misses, over the kicks", abs(x.acc[B.MISS]).max() / x.acc[B.KICKED].max(), 0.01)
    before = (x.u ** 2).sum((0, 1)); left = x.put_back()
    tell("   put-back: energy before less after less left", abs(before - left - (x.u ** 2).sum((0, 1))).max() / before.max(), 1e-12)


def kicks(page):
    show, want, tell = page.show, page.want, page.tell
    rng, old = np.random.default_rng([7777, 13]), old_program()
    show("--- noise")
    n = B.net("1"); tilt = -0.5; C = np.zeros((len(n.st), 3, 3)); E = []
    for i in range(1250):
        x = B.Stepper(n, 8, B.SHEAR); x.kick(tilt, B.noise(7780, range(L), i, 1, len(n.st))[0])
        v = cplx(x.u)[:, n.st]; C += np.einsum("lha,lhb->hab", v, v.conj()).real; E.append((abs(v) ** 2).sum((1, 2)))
        if i == 0:
            want("only stirred waves are kicked", (np.delete(x.u, n.st, 0) == 0).all())
            tell("kick along the wave vector", x.divergence(tilt), 1e-12)
    a, b = B.Stepper(n, 8, B.SHEAR), B.Stepper(n, 8, B.SHEAR); g = B.noise(7780, range(L), 0, 1, len(n.st))[0]
    worst = 0.0
    for s in (-0.5, -0.25, 0.0, 0.25, 0.5):
        for e in (-1e-15, 1e-15):
            a.u[:] = 0; b.u[:] = 0; a.kick(s, g); b.kick(s + e, g); worst = max(worst, miss(a.u, b.u))
    tell("rounding of the tilt doesn't turn the kick (ties between axes)", worst, 1e-12)
    k = n.k(tilt)[n.st]; P = np.eye(3) - k[:, :, None] * k[:, None, :] / (k * k).sum(1)[:, None, None]
    want20 = B.DT / (2 * len(n.st)) * P                                     # trace over a pair's kept wave: DT/(number of kept stirred waves)
    E = np.concatenate(E) / B.DT
    tell(f"power 1 in all: {E.mean():.4f} +- {E.std() / len(E) ** .5:.4f}, off by, in standard errors", abs(E.mean() - 1) / (E.std() / len(E) ** .5), 4)
    tell("covariance of each wave's kick against P_k, equal energy, worst entry in standard errors (54 x 6)", (abs(C / 20000 - want20) / (want20.max() * 20000 ** -.5)).max(), 4.5)
    a = B.noise(7781, (0, 1), 0, 3, 5)
    want("each run, draw and piece its own stream, the same twice", (a == B.noise(7781, (0, 1), 0, 3, 5)).all() and len({v.tobytes() for v in (a[..., 0], a[..., 1], B.noise(7781, (0,), 1, 3, 5)[..., 0], B.noise(7782, (0,), 0, 3, 5)[..., 0])}) == 4)


def known(page, what):
    show, want, tell = page.show, page.want, page.tell
    rng, old = np.random.default_rng([7777, 14]), old_program()
    show("--- known answers, on purpose " + ("without trios (coupling 0), through the production path" if what in "AB" else "without viscosity and stirring"))
    for box in "AB" if what in "AB" else "":
        if box != what:
            continue
        n = B.net("1"); shear = B.SHEAR if box == "B" else 0.0
        r = dict(number=7783 + (box == "B"), box=box, net="1", re=8, kind="true", c=0.0, draws=256, signs=1, halved=False)
        acc = np.concatenate([B.batch(r, f)[0] for f in range(0, 256, L)], -1)
        got = acc[B.THROWN:].sum(0) / (B.CHUNK * (len(acc) - B.THROWN))
        ref = linear_by_averages(old, n, 8, shear)
        for name, i, j in (("viscous loss", B.LOST_ALL, 0), ("-uv", B.MINUS_UV, 1), ("left at put-back", B.DROPPED, 2)):
            if box == "A" and j:
                continue
            se = got[i].std(ddof=1) / 16
            want(f"box {box} without trios: {name}, standard error under 3% of it", se < 0.03 * abs(ref[j]))
            tell(f"   off the averages moved by the closed solution, in standard errors", abs(got[i].mean() - ref[j]) / se, 4)
        if box == "A":
            tell("   loss in waves not stirred is zero", abs(got[B.LOST_FREE]).max(), 1e-300)
            tell("   -uv isn't formed in box A", abs(got[B.MINUS_UV]).max(), 1e-300)
    for which in "12" if what in "12" else "":
        if which != what:
            continue
        n = B.net(which)
        for kind in ("true", "guarded"):
            free, all_ = np.zeros(L), np.zeros(L)
            x = B.Stepper(n, 1e9, 0.0, 1.0); x.signs(B.flips(which, kind)[:, :L])
            x.kick(0.0, B.noise(7785, range(L), 0, 1, len(n.st))[0] * 5)
            e0 = (x.u ** 2).sum((0, 1))
            for i in range(60):
                x.acc[:] = 0; x.advance(0.0, 100, none(n))
                if i >= 20:
                    free += x.acc[B.LOST_FREE]; all_ += x.acc[B.LOST_ALL]
            tell(f"net {which}, no viscosity, no stirring, {kind} signs: energy change up to time 240", abs((x.u ** 2).sum((0, 1)) / e0 - 1).max(), 0.02)
            tell("   loss share of the unstirred waves against that of equal energies, average of 16 draws", abs((free / all_).mean() / n.even_share - 1), 0.03)


def made_up(x_true, y_true, rng, spread=0.01, z=0.6):
    """records nobody ran: readings with a known X and Y"""
    d = {}
    for r in B.runs():
        g = 0.8 if r["re"] == 4 else 0.4 if r["re"] == 8 else 0.1
        base = 0.5 if r["box"] == "A" else 0.2
        s = (g if r["box"] == "A" else z) * np.log(r["c"])
        twin = 0.0 if r["kind"] in ("true", "renamed") else g * x_true[r["net"]] if r["box"] == "A" else y_true[r["net"]]
        m = base * np.exp(s + twin + (0 if r["kind"] == "true" else 1) * spread * g * rng.standard_normal(r["signs"]))
        x = m[:, None] * (1 + 0.02 * rng.standard_normal((r["signs"], r["draws"] // r["signs"])))
        d[B.key(r)] = dict(x=W.Draws(x, r["signs"]), left=0.1, budget=1e-5, power=np.ones(r["draws"]), div=1e-9)
    return d


def readings(page):
    show, want = page.show, page.want
    show("--- readings and words, on made-up numbers only")
    # the interval: how often it holds the truth
    hit = {"0.95": 0, "0.99": 0}; keep, W.RESAMPLES = W.RESAMPLES, 400
    for i in range(300):
        rng = np.random.default_rng([7790, i])
        make = lambda m, s, n, spread: W.Draws(m * (1 + spread * rng.standard_normal((s, 1))) * (1 + 0.05 * rng.standard_normal((s, n))), s)
        lo, hi, tr = make(0.8 ** 0.4, 1, 128, 0), make(1.25 ** 0.4, 1, 128, 0), make(1, 1, 128, 0)
        g = W.Slope(lo, hi, rng); tw = make(np.exp(0.4 * 0.1), 16, 16, 0.02)
        for level in hit:
            a = W.twin(tw, tr, g, rng, float(level))[1]; hit[level] += a[0] <= 0.1 <= a[1]
    W.RESAMPLES = keep
    want(f"95% interval of X holds the truth in {hit['0.95'] / 300:.3f} of 300 sets (0.92 to 0.99), the 99% one in {hit['0.99'] / 300:.3f} (over 0.97)", 0.92 <= hit["0.95"] / 300 <= 0.99 and hit["0.99"] / 300 >= 0.97)
    want("the wider interval is taken; nothing finite, no interval", W.interval(0, np.linspace(-1, 1, 2001), 0.1, 15, .95)[1] > 0.9 and abs(W.interval(0, np.zeros(9), 1.0, 15, .95)[1] - 2.131) < 1e-3 and W.interval(0, np.array([np.nan]), 1, 15, .95) == W.INF)
    q = W.Draws(np.arange(6.0), 2)
    want("sign-draw means and their error", (q.rows == [1, 4]).all() and q.dof == 1 and abs(q.err - 1.5) < 1e-12 and W.Draws(np.arange(5.0)).dof == 4)
    # words
    c = {(n, re): re < 16 for n in "12" for re in (4, 8, 16)}; full = {k: True for k in c}
    X = lambda v, w=0.01, **o: {k: (v, (v - w, v + w)) for k in c} | {tuple(k.split("_")[:1]) + (int(k.split("_")[1]),): val for k, val in {}.items()}
    A = W.word_a; ok = {8: True, 16: True}
    put = lambda x, k, v, w=0.01: x | {k: (v, (v - w, v + w))}
    want("A: matter up, matter down, small", A(X(.15), c, ok, True) == A(X(-.15), c, ok, True) == "they matter" and A(X(.02), c, ok, True) == "small here")
    want("A: between; other side on one net; one strength short", {A(X(.08), c, ok, True), A(put(X(.15), ("2", 4), -.15), c, ok, True), A(put(X(.15), ("2", 8), .10), c, ok, True)} == {"no decision"})
    want("A: nets apart by more than 0.05 where they carry the word, matter and small", A(put(X(.15), ("2", 4), .21), c, ok, True) == "no decision" and A(put(put(X(.0), ("1", 4), .035), ("2", 4), -.035), c, ok, True) == "no decision")
    want("A: apart only at a strength that carries nothing", A(put(X(.15), ("2", 16), .5), c, ok, True) == "they matter")
    want("A: 4 and 16 aren't neighbours; 8 and 16 are", A(put(put(X(.15), ("1", 8), .0), ("2", 8), .0), full, ok, True) == "no decision" and A(put(put(X(.15), ("1", 4), .0), ("2", 4), .0), full, ok, True) == "they matter")
    want("A: no mark: one strength only, counting on one net only, failed step, unsound", {A(X(.15), c | {("1", 4): False}, ok, True), A(X(.15), c | {("2", 4): False}, ok, True), A(X(.15), c, {8: False, 16: True}, True), A(X(.15), c, ok, False)} == {"no mark"})
    Y = lambda v, w=0.02: {n: (v, (v - w, v + w)) for n in "12"}; Z = {"1": (.3, .5), "2": (.26, .4)}
    b = W.word_b
    want("B: matter, small, small without sensitivity, sides of Z differ, unsound", [b(Y(.2), {"1": W.INF, "2": W.INF}, True), b(Y(.05), Z, True), b(Y(.05), Z | {"2": (.2, .4)}, True), b(Y(.05), Z | {"2": (-.5, -.3)}, True), b(Y(.2), Z, False)]
         == ["they matter", "small here", "no decision", "no decision", "no mark"])
    M, S, N, O = "they matter", "small here", "no decision", "no mark"
    want("joint word, all sixteen", all(W.joint(a, b) == M for a, b in ((M, M), (M, N), (M, O))) and W.joint(S, S) == S and all(W.joint(a, b) == N for a, b in ((S, N), (S, O), (N, S), (N, N), (N, O), (O, S), (O, N), (O, O)))
         and all(W.joint(a, M).startswith("no joint word: the momentum") for a in (S, N, O)) and W.joint(M, S).startswith("no joint word: A"))
    # whole report
    say = []; both = lambda v: {"1": v, "2": v, "side": v}
    for x, y, a in ((0.0, 0.0, (S, S)), (0.25, 0.0, (M, S)), (0.25, 0.25, (M, M)), (0.0, -0.25, (S, M))):
        say.append(W.report(None, lambda *_: None, made_up(both(x), both(y), np.random.default_rng(7791))) == a)
    want("whole report on made-up readings: small, matter in A, in both, in B", all(say))
    lines = []; r = W.report(None, lines.append, made_up(both(0.25), both(0.0), np.random.default_rng(7791), z=0.1))
    want("   Z too small: B can't say small", r == (M, N))
    d = made_up(both(0.0), both(0.0), np.random.default_rng(7791)); d["A", "1", 8, "renamed", 1.0, False]["x"] = W.Draws(d["A", "1", 8, "renamed", 1.0, False]["x"].x * 1.05, 16)
    e = made_up(both(0.0), both(0.0), np.random.default_rng(7791)); e["B", "2", 8, "plain", 1.0, False]["left"] = 0.26; e["A", "side", 8, "true", 0.8, False]["budget"] = 0.02
    want("   renamed twin off, put-back over a quarter, budget off: no mark", W.report(None, lines.append, d)[0] == O and W.report(None, lines.append, e) == (O, O))


def records(page):
    show, want = page.show, page.want
    show("--- runs, records, refusals")
    rr = B.runs()
    count = lambda **k: sum(r["draws"] for r in rr if all(r[a] == b for a, b in k.items()))
    want("draws: 640 at each strength and net in A, on net 1 at Re 8 and 16 2048, 256 plain, 640 side, 256 renamed, 2048 halved; B 1536 on each net, 1024 halved",
         all(count(box="A", net=n, re=re, halved=False) - count(box="A", net=n, re=re, kind="plain") - count(box="A", net=n, re=re, kind="renamed") == (2048 if n == "1" and re > 4 else 640) for n in "12" for re in (4, 8, 16))
         and count(kind="plain", box="A", net="1") == count(kind="plain", box="A", net="2") == count(kind="renamed") == 256 and count(box="A", halved=True) == 2048 and count(box="B", halved=True) == 1024
         and count(net="side") == 640 and count(box="B", net="1", halved=False) == count(box="B", net="2") == 1536 and len({B.key(r) for r in rr}) == len(rr) and max(r["number"] for r in rr) < 7777)
    want("each sign draw has its equal part of the draws, all sixteen or thirty-two", all(np.bincount([B.sign_draw(r, d) for d in range(r["draws"])]).tolist() == [r["draws"] // r["signs"]] * r["signs"] for r in rr))
    want("windows: 20 to 120, 20 to 220", B.CHUNK * B.THROWN == 20 and [B.CHUNK * B.CHUNKS[b] for b in "AB"] == [120, 220] and round(B.CHUNK / B.DT) * B.DT == B.CHUNK and B.SHEAR * B.CHUNK == 1)

    def refused(f):
        try: f()
        except SystemExit as e: return str(e).startswith("refused")
        return False
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        want("no go file, one with other hashes, a directory in a checkout: refused", refused(lambda: B.Go(d / "none", d)) and (d / "go").write_text('{"files": {}, "out": "x", "judge": "y"}') and refused(lambda: B.Go(d / "go", d)) and refused(lambda: B.outside(B.HERE)))
        # resume: three pieces in one go; and stopped after the first with a half-written one lying about, taken up by other processes
        job = [(dict(number=7786 + i, box=b, net="1", re=8, kind=k, c=1.0, draws=32, signs=2, halved=False), 0) for i, (b, k) in enumerate((("A", "guarded"), ("B", "plain"), ("B", "true")))]
        a, b = d / "a", d / "b"; a.mkdir(); b.mkdir()
        first = [B.work((*j, str(a))) for j in job]
        B.work((*job[0], str(b))); (b / (B.job_name(*job[1]) + ".part")).write_bytes(b"cut off")
        stamp = (b / (B.job_name(*job[0]) + ".sealed")).stat().st_mtime_ns
        with B.ProcessPoolExecutor(2) as pool:
            second = list(pool.map(B.work, [(*j, str(b)) for j in job]))
        names = [B.job_name(*j) + ".sealed" for j in job]
        want("stopped and taken up again: the same bytes, the finished one untouched", all(not e for *_, e in first + second) and all((a / f).read_bytes() == (b / f).read_bytes() for f in names) and (b / names[0]).stat().st_mtime_ns == stamp)
        want("records closed to others; a changed job refused", all((a / f).stat().st_mode & 0o77 == 0 for f in names) and refused(lambda: B.unseal(a / names[0], [1, 0])))
        # reading whole records: made-up sums on disk
        rng = np.random.default_rng(7792); direct = {}
        for r in rr:
            acc = rng.random((B.CHUNKS[r["box"]], 6, r["draws"])) + 1
            for f in range(0, r["draws"], L):
                B.seal(d / (B.job_name(r, f) + ".sealed"), [r["number"], f], B.condense(r, acc[..., f:f + L]), 0.0)
            direct[B.key(r)] = acc[5:, 0 if r["box"] == "A" else 2].sum(0) / (100 if r["box"] == "A" else 200)
        z = W.load(d)
        want("records read back: right run, right window, right draws under right sign draws", all(abs(z[B.key(r)]["x"].x.ravel() - direct[B.key(r)]).max() < 1e-12 and len(z[B.key(r)]["x"].x) == r["signs"] for r in rr))
        want("no loss in the records of box A; put-back share right in B", all((B.unseal(d / (B.job_name(r, 0) + ".sealed"), [r["number"], 0])[0][1:3] == 0).all() == (r["box"] == "A") for r in rr) and 0.49 < z["B", "1", 8, "true", 1.0, False]["left"] < 0.51)
        f = d / "run01_000.sealed"; whole = f.read_bytes(); q = []
        for bad in (whole + b"x", whole[:-8], whole[:-20] + bytes([whole[-20] ^ 1]) + whole[-19:]):
            f.write_bytes(bad); q.append(refused(lambda: W.load(d)))
        want("a record made longer, cut, or with one bit changed doesn't load", all(q))


PARTS = [(one_net, "2", B.SHEAR), (one_net, "2", 0.0), (one_net, "1", B.SHEAR), (one_net, "1", 0.0), (one_net, "side", 0.0), (put_backs,), (blind_form,), (stepping,), (kicks,),
         (known, "A"), (known, "B"), (known, "1"), (known, "2"), (readings,), (records,)]


def part(i):
    page = Page()
    PARTS[i][0](page, *PARTS[i][1:])
    return page.lines, page.good


def main(procs=4):
    """independent parts side by side, printed in order"""
    good = True
    with B.ProcessPoolExecutor(procs) as pool:
        for lines, q in pool.map(part, range(len(PARTS))):
            print("\n".join(lines), flush=True); good &= q
    print("ALL CHECKS BEFORE PRODUCTION: " + ("pass" if good else "FAIL"), flush=True)
    return good


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
