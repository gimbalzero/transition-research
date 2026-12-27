"""From sealed records to X, Y and the word: plan section 3 with W1 to W5.  Formed inside and never printed: h, D, the slopes, -uv, Z, losses."""
import numpy as np
from scipy.stats import t as student
import twin_box as B

RESAMPLES = 2000
LOG_C = np.log(1.25 / 0.8)
MATTER, SMALL, APART, SLOPE_A, SLOPE_B = 0.10, 0.05, 0.05, 0.25, 0.25
MATTER_B, SMALL_B, STEP_A, STEP_B, RENAMED = 0.10, 0.10, 0.05, 0.10, 0.05
INF = (-np.inf, np.inf)


class Draws:
    """one run's reading per draw, [sign draw, draw]; true runs have one row"""
    def __init__(self, x, signs=1):
        self.x = np.asarray(x, float).reshape(signs, -1)
        self.mean = self.x.mean()
        self.rows = self.x.mean(1)
        n = self.x.size if signs == 1 else signs
        v = self.x.ravel() if signs == 1 else self.rows
        self.err = v.std(ddof=1) / n ** 0.5                                # standard error of the mean; from sign-draw means where there are any
        self.rel = self.err / self.mean if self.mean > 0 else np.inf
        self.dof = n - 1

    def again(self, rng, rows=None):
        """means of resampled runs: sign draws first, then whole draws in them"""
        s, m = self.x.shape
        rows = pick(rng, s) if rows is None else rows
        return self.x[rows[:, :, None], rng.integers(0, m, (RESAMPLES, s, m))].mean((1, 2))


pick = lambda rng, s: rng.integers(0, s, (RESAMPLES, s))


def log(x):
    x = np.asarray(x, float)
    return np.log(np.where(x > 0, x, np.nan))


def interval(value, again, err, dof, level):
    """the wider of the resampled one and the t interval (W4)"""
    if not (np.isfinite(value) and np.isfinite(again).all() and np.isfinite(err)):
        return INF
    a = tuple(np.percentile(again, (50 * (1 - level), 50 * (1 + level))))
    h = student.ppf(0.5 + level / 2, dof) * err
    b = (value - h, value + h)
    return a if a[1] - a[0] >= b[1] - b[0] else b


class Slope:
    """d ln / d ln c from the runs with every coupling times 0.8 and 1.25 (W1, W2)"""
    def __init__(self, lo, hi, rng):
        self.value = float((log(hi.mean) - log(lo.mean)) / LOG_C)
        self.err = np.hypot(lo.rel, hi.rel) / LOG_C
        self.again = (log(hi.again(rng)) - log(lo.again(rng))) / LOG_C
        self.dof = min(lo.dof, hi.dof)

    def interval(self, level=0.95):
        return interval(self.value, self.again, self.err, self.dof, level)


class One:
    """no slope: Y is the plain logarithm"""
    value, err, again = 1.0, 0.0, 1.0


def twin(tw, tr, g, rng, level=0.95):
    """ln(twin/true)/slope: value, interval, scatter between sign draws"""
    d = float(log(tw.mean) - log(tr.mean))
    x = d / g.value
    again = (log(tw.again(rng)) - log(tr.again(rng))) / g.again
    err = np.sqrt(tw.rel ** 2 + tr.rel ** 2 + (x * g.err) ** 2) / abs(g.value)
    return x, interval(x, again, err, tw.dof, level), float((log(tw.rows) / g.value).std(ddof=1))


def change(tw, tr, tw2, tr2, g, rng, paired, level=0.99):
    """reading of (tw, tr) less that of (tw2, tr2), one slope for both.  paired: the same sign draws in tw and tw2"""
    x = float(log(tw.mean) - log(tr.mean) - log(tw2.mean) + log(tr2.mean)) / g.value
    if paired:
        rows = pick(rng, len(tw.x))
        a = log(tw.again(rng, rows)) - log(tw2.again(rng, rows))
        e = (tw.rows / tw.mean - tw2.rows / tw2.mean).std(ddof=1) / len(tw.x) ** 0.5
    else:
        a, e = log(tw.again(rng)) - log(tw2.again(rng)), np.hypot(tw.rel, tw2.rel)
    same = tr is tr2
    if not same:
        a = a - log(tr.again(rng)) + log(tr2.again(rng))
    err = np.sqrt(e ** 2 + (0 if same else tr.rel ** 2 + tr2.rel ** 2) + (x * g.err) ** 2) / abs(g.value)
    return x, interval(x, a / g.again, err, tw.dof, level)


inside = lambda i, m: -m < i[0] and i[1] < m
beyond = lambda i, m: 1 if i[0] > m else -1 if i[1] < -m else 0            # side of an interval wholly beyond m, else 0


# --------------------------------------------------------------------------------------------------------------------- words
def word_a(x, counts, step_ok, sound):
    """x[net, re] = (value, interval); counts[net, re]; step_ok[re] (checked at 8 and 16); sound: renamed twin and budget"""
    if not sound:
        return "no mark"
    good = [re for re in (4, 8, 16) if counts["1", re] and counts["2", re] and step_ok.get(re, True)]      # counts on both nets (W3); a failed step check takes the strength out (W5)
    if len(good) < 2:
        return "no mark"
    near = lambda res: all(abs(x["1", re][0] - x["2", re][0]) <= APART for re in res)
    carry = set()
    for pair in ((4, 8), (8, 16)):
        if set(pair) <= set(good):
            sides = {beyond(x[n, re][1], MATTER) for n in "12" for re in pair}
            if len(sides) == 1 and 0 not in sides:
                carry |= set(pair)
    if carry:
        return "they matter" if near(carry) else "no decision"
    if any(counts["1", re] and counts["2", re] and not step_ok.get(re, True) for re in (4, 8, 16)):
        return "no decision"
    if all(inside(x[n, re][1], SMALL) for n in "12" for re in good):
        return "small here" if near(good) else "no decision"
    return "no decision"


def word_b(y, z, sound):
    """y[net] = (value, interval), z[net] = interval; sound: put-back, -uv above 0, step, budget"""
    if not sound:
        return "no mark"
    sides = {beyond(y[n][1], MATTER_B) for n in "12"}
    if len(sides) == 1 and 0 not in sides:
        return "they matter"
    if all(inside(y[n][1], SMALL_B) for n in "12") and enough(z):
        return "small here"
    return "no decision"


def enough(z):
    sides = {beyond(z[n], SLOPE_B) for n in "12"}
    return len(sides) == 1 and 0 not in sides


def joint(a, b):
    if a == "they matter" and b != "small here":
        return "they matter"
    if a == b == "small here":
        return "small here"
    if b == "they matter" and a != "they matter":
        return "no joint word: the momentum moves under plain signs, which break carrying too"
    if a == "they matter":
        return "no joint word: A says they matter, B says small"
    return "no decision"


# ------------------------------------------------------------------------------------------------------------------ the report
def load(out):
    """averages over the window, per draw"""
    d = {}
    for r in B.runs():
        parts = [B.unseal(out / (B.job_name(r, f) + ".sealed"), [r["number"], f]) for f in range(0, r["draws"], B.LANES)]
        x, lost, left, budget, power = np.concatenate([p[0] for p in parts], -1)      # [5, draw], see twin_box.condense
        assert len(x) == r["draws"]
        d[B.key(r)] = dict(x=Draws(x, r["signs"]), left=left.sum() / (left.sum() + lost.sum()) if r["box"] == "B" else 0.0,
                           budget=np.max(budget), power=power, div=max(p[1] for p in parts))
    return d


def report(out, show=print, data=None):
    d = load(out) if data is None else data
    k = lambda box, net, re, kind="true", c=1.0, halved=False: d[box, net, re, kind, c, halved]
    n = 0

    def rng():
        nonlocal n
        n += 1
        return np.random.default_rng([20261226, 0, n])
    yes = lambda q: "yes" if q else "no"
    ok = lambda q: "pass" if q else "FAIL"
    line = lambda name, x, i, s=None: show(f"{name}: {x:+.3f}  [{i[0]:+.3f}, {i[1]:+.3f}]" + ("" if s is None else f"  scatter between sign draws {s:.3f}"))
    budget = {b: np.max([v["budget"] for q, v in d.items() if q[0] == b]) for b in "AB"}       # a value that isn't a number stays one and fails
    show("--- checks in production")
    for b in "AB":
        size = f"{budget[b]:.1e} " if b == "A" else ""
        show(f"box {b}: energy budget, worst draw, over the energy put in: {size}{ok(budget[b] < 0.01)} (limit 1%)")
    p = np.concatenate([v["power"] for v in d.values()])
    show(f"power put in, all draws: 1 within 4 standard errors: {ok(abs(p.mean() - 1) <= 4 * p.std(ddof=1) / len(p) ** 0.5)} (no mark hangs on it)")      # its scatter would tell the energy (W8)
    show(f"divergence at the end, worst piece: {max(v['div'] for v in d.values()):.1e}")

    show("--- box A: X, 95% interval")
    x, counts, slope = {}, {}, {}
    for net in ("1", "2", "side"):
        for re in (4, 8, 16) if net != "side" else (8,):
            tr = k("A", net, re)["x"]
            g = slope[net, re] = Slope(k("A", net, re, c=0.8)["x"], k("A", net, re, c=1.25)["x"], rng())
            counts[net, re] = bool(0.2 <= tr.mean / B.net(net).even_share <= 0.9 and g.value >= SLOPE_A)
            v, i, s = twin(k("A", net, re, "guarded")["x"], tr, g, rng())
            x[net, re] = (v, i)
            line(f"net {net}, Re {re}, guarded", v, i, s)
            show(f"   counts: {yes(counts[net, re])}" + ("   (side net: no mark)" if net == "side" else ""))
    for net in "12":
        v, i, s = twin(k("A", net, 8, "plain")["x"], k("A", net, 8)["x"], slope[net, 8], rng())
        line(f"net {net}, Re 8, plain signs", v, i, s)
        tr = k("A", net, 8)["x"]
        line(f"net {net}, Re 8, plain less guarded, 95%, no mark", *change(k("A", net, 8, "plain")["x"], tr, k("A", net, 8, "guarded")["x"], tr, slope[net, 8], rng(), False, 0.95))
    v, i, s = twin(k("A", "1", 8, "renamed")["x"], k("A", "1", 8)["x"], slope["1", 8], rng(), 0.99)
    renamed = i[0] <= 0 <= i[1] and inside(i, RENAMED)
    line("net 1, Re 8, renamed, 99%", v, i, s)
    show(f"   holds 0 and inside +-0.05: {ok(renamed)}")
    step = {}
    for re in (8, 16):
        v, i = change(k("A", "1", re, "guarded", halved=True)["x"], k("A", "1", re, halved=True)["x"], k("A", "1", re, "guarded")["x"], k("A", "1", re)["x"], slope["1", re], rng(), True)
        step[re] = inside(i, STEP_A)
        line(f"net 1, Re {re}, step halved, change of X, 99%", v, i)
        show(f"   inside +-0.05: {ok(step[re])}")
    a = word_a(x, counts, step, renamed and budget["A"] < 0.01)
    show(f"A: {a}")

    show("--- box B: Y, 95% interval")
    y, z, above, left = {}, {}, {}, {}
    for net in "12":
        tr, tw = k("B", net, 8), k("B", net, 8, "plain")
        v, i, s = twin(tw["x"], tr["x"], One, rng())
        y[net] = (v, i)
        line(f"net {net}, plain signs by birth label", v, i, s)
        z[net] = Slope(k("B", net, 8, c=0.8)["x"], k("B", net, 8, c=1.25)["x"], rng()).interval()
        above[net] = all(interval(q.mean, q.again(rng()), q.err, q.dof, 0.95)[0] > 0 for q in (tr["x"], tw["x"]))
        left[net] = max(tr["left"], tw["left"]) < 0.25
        show(f"   -uv above 0 in both twins (W2): {ok(above[net])};  put-back loss under a quarter in both: {yes(left[net])}")
    show(f"Z large enough on both nets, same side: {yes(enough(z))}")
    v, i = change(k("B", "1", 8, "plain", halved=True)["x"], k("B", "1", 8, halved=True)["x"], k("B", "1", 8, "plain")["x"], k("B", "1", 8)["x"], One, rng(), True)
    line("net 1, step halved, change of Y, 99%", v, i)
    show(f"   inside +-0.10: {ok(inside(i, STEP_B))}")
    b = word_b(y, z, all(above.values()) and all(left.values()) and inside(i, STEP_B) and budget["B"] < 0.01)
    show(f"B: {b}")
    show(f"WORD: {joint(a, b)}")
    return a, b
