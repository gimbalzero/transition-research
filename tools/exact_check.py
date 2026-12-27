"""Form 1c's exchange on true averages, beside the exact one.  Plan, lines and words: reports/turbmom_ops/push/exact-check/plan.md.

    python tools/exact_check.py sample RUN_DIR OUT --Nv 48 --t0 10 --t1 310 --blocks 20      # R, triples, balance per block of time
    python tools/exact_check.py form OUT --Nv 48 --name main [--first 0.0025 --ratio 1.1 --border 1e-6 --leave G]
    python tools/exact_check.py same A B                                                      # condition C3: two sets of tools/chdns_stats.py averages
    python tools/exact_check.py word OUT                                                      # checks E1 to E6, the words, the table by wave and height

Everything saves as it goes and goes on from there.  OUT holds large files and stays out of git.  No bulk velocity, friction or profile is printed."""
import argparse
import fcntl
import hashlib
import json
import os
import sys
import time
from functools import partial
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import exact_check as ec  # noqa: E402
from turbmom.chdns import from_file  # noqa: E402
from turbmom.v2_bench import herm  # noqa: E402

FIFTHS = 5
T4 = 2.776                                                               # Student, 95%, 4 degrees


def put(path, **a):
    tmp = path.with_name("tmp_" + path.name)
    np.savez(tmp, **a)
    os.replace(tmp, path)


def setup(run, Nv, threads=4, pressure=True, scratch=None):
    snaps = sorted(Path(run).glob("snap_*.npz"))
    sim = from_file(snaps[0], frame=0.0)
    return sim, ec.bench_for(sim, Nv, threads, pressure=pressure, scratch=scratch), snaps


def streaks_off(sim):
    """trios that hold a wave with kx = 0 are left out; the plane average is class 0"""
    cls = np.where(sim.k2 == 0, 0, np.where(sim.kx[None, :] == 0, 1, 2)) * np.ones(sim.k2.shape, int)
    w = np.ones((3, 3, 3))
    w[1:, 1:, 1:] = 0
    w[2, 2, 2] = 1
    return cls, w


def sample(p):
    p.out.mkdir(parents=True, exist_ok=True)
    with open(p.out / "setup.lock", "w") as lock:                        # one set-up at a time: it takes more memory than the sampling after it
        fcntl.flock(lock, fcntl.LOCK_EX)
        sim, ch, snaps = setup(p.run, p.Nv, pressure=False)              # the pressure table isn't used here
        sa = ec.Sampler(sim, ch)
    (p.out / "run.txt").write_text(str(p.run))
    edges = np.linspace(p.t0, p.t1, p.blocks + 1)
    when = np.array([float(np.load(f)["t"]) for f in snaps])
    off = streaks_off(sim)
    for b in range(p.share[0], p.blocks, p.share[1]):
        path = p.out / f"block{p.Nv}_{b:02d}.npz"
        if path.exists():
            continue
        sums, mine = {}, [f for f, t in zip(snaps, when) if edges[b] < t <= edges[b + 1]]
        want = round((edges[b + 1] - edges[b]) / p.every)
        if len(mine) != want:
            sys.exit(f"block {b} holds {len(mine)} snapshots, not {want}: stopped (C2)")
        for f in mine:
            sim.load(f)
            c = sa.add(sums)
            sim.set_classes(*off)
            sums["O"] = sums.get("O", 0) + sa.triples(c)
            sim.set_classes()
        n = sums.pop("n")
        put(path, n=n, **{k: (v / n).astype(np.complex64 if np.iscomplexobj(v) else float) for k, v in sums.items()})
        print(f"block {b}: {n} snapshots", flush=True)


def blocks(out, Nv):
    files = sorted(out.glob(f"block{Nv}_*.npz"))
    n = np.array([float(np.load(f)["n"]) for f in files])
    return files, n


def mean_of(files, n, pick, keys):
    tot = {k: 0 for k in keys}
    for f, m, i in zip(files, n, range(len(files))):
        if i in pick:
            with np.load(f) as z:
                for k in keys:
                    tot[k] = tot[k] + m * (z[k].astype(complex) if z[k].ndim > 1 else z[k])
    return {k: v / n[list(pick)].sum() for k, v in tot.items()}


def groups(N):
    """fifths of the time: contiguous, so that memory between blocks matters only at four borders"""
    return [set(g.tolist()) for g in np.array_split(np.arange(N), FIFTHS)]


def ages_of(first, ratio, last=3.0):
    s, d = [0.0, first], first
    while s[-1] < last:
        d *= ratio
        s.append(s[-1] + d)
    return np.array(s)


def form(p):
    from multiprocessing import Pool
    path = p.out / f"form_{p.name}.npz"
    if path.exists():
        return print("done before")
    files, n = blocks(p.out, p.Nv)
    pick = set(range(len(files))) - (groups(len(files))[p.leave] if p.leave is not None else set())
    m = mean_of(files, n, pick, ["R", "U"])
    pool = Pool(4)                                                       # before the large arrays exist
    sim, ch, _ = setup((p.out / "run.txt").read_text(), p.Nv, scratch=os.environ.get("SCRATCH"))   # SCRATCH: the pressure table goes there
    um = ec.Sampler(sim, ch).mean(m["U"])
    s, t = ages_of(p.first, p.ratio), time.time()
    R = (m["R"] + herm(m["R"])) / 2
    tell = lambda cap: print(f"age {len(cap.cuts)}/{len(s) - 1}  {time.time() - t:.0f} s  maps {cap.maps} uncertified {cap.bad} cuts {cap.cuts[-1]}", flush=True)  # noqa: E731
    memory, part = ec.Form1c(p.border, pool, tell), p.out / f"part_{p.name}.npz"
    everything = np.arange(len(s))
    N, short = ec.form(ch, memory, um, R, (s, [everything, everything[:-3]]), part)
    info = memory.cap.info()
    moved = (ch.mult * np.abs(np.einsum("swaa->sw", N).real)).sum() / 2
    put(path, N=N.astype(np.complex64), short=short.astype(np.complex64), made=ch.total(N) / moved, Nv=p.Nv, maps=info["maps"], uncertified=info["uncertified"], leave=-1 if p.leave is None else p.leave)
    part.unlink(missing_ok=True)
    print(f"{p.name}: energy made over moved {ch.total(N) / moved:.1e}, maps {info['maps']}, uncertified {info['uncertified']}, kept motions {info['kept']}, emptiest {info['emptiest']:.1e}")
    print("sha256", hashlib.sha256(path.read_bytes()).hexdigest()[:16])


LABEL = "The simulation behind this (box A's marks, 26 December): not converged, not settled; near-wall values open (M3 fail and M4 undecided at y+ 5)"
QS = ("waves", "waves and heights", "feeds uv")
CLASSES = ((0, 8), (8, 16), (16, 32), (32, 1e9))


def interval(left):
    """leave-one-fifth-out: half width of the 95% interval"""
    left = np.array(left)
    return T4 * np.sqrt((FIFTHS - 1) / FIFTHS * ((left - left.mean(0)) ** 2).sum(0))


def shift(left, base):
    """C1: how far the noise pushes the value itself, by leaving out"""
    return (FIFTHS - 1) * np.abs(np.mean(left, 0) - base)


def word_for(r, dr, d, dd):
    """the word, and which line was crossed"""
    off_r, off_d = r - dr > 1.25 or r + dr < 0.8, d - dd > 0.25
    line = f" (line crossed: {'r and d' if off_r and off_d else 'r' if off_r else 'd'})"
    if r - dr > 2 or r + dr < 0.5:
        return "misses here by more than twice" + line
    if off_r or off_d:
        return "misses here" + line
    if max(dr, dd) > 0.25:
        return "no answer (too noisy)"
    return "not shown wrong here"


def falls(ch, R):
    """E6: energy over the gap and the other direction, largest value over the last wave's, for kx and kz"""
    e = (ch.mult * np.einsum("swaa->w", R).real).reshape(ch.net.nz, ch.net.nx)
    return e.sum(0).max() / e.sum(0)[-1], e.sum(1).max() / e.sum(1)[-1]


def word(p):
    Nv = p.Nv
    cmp = partial(ec.compare, low=p.low)
    files, n = blocks(p.out, Nv)
    nb, G = len(files), groups(len(files))
    _, ch, _ = setup((p.out / "run.txt").read_text(), Nv, pressure=False)
    everything = set(range(nb))
    keys = ["R", "N", "M", "O"]
    full = mean_of(files, n, everything, keys)
    halves = [mean_of(files, n, set(range(nb // 2)), keys), mean_of(files, n, set(range(nb // 2, nb)), keys)]
    left = [mean_of(files, n, everything - g, keys) for g in G]

    def balance(z):
        X = ch.visc @ z["R"]
        return X + herm(X) - z["M"]
    show = lambda c: ", ".join(f"{q}: r {c[q][0]:.3f} d {c[q][1]:.3f}" for q in QS)  # noqa: E731
    out = {}
    if p.low:
        print(f"{LABEL}\nThe three questions count heights from y+ {p.low:g} up; below is open and gives no answer either way.\n")
    c = cmp(ch, balance(full), full["N"])
    e1 = {q: abs(c[q][0] - 1) <= 0.02 and c[q][1] <= 0.05 for q in QS}
    print("E1  balance against triples:", show(c), "|", "hold" if all(e1.values()) else e1)
    c = cmp(ch, halves[0]["N"], halves[1]["N"])
    e2 = {q: c[q][1] <= 0.10 and word_for(c[q][0], 0, c[q][1], 0) == "not shown wrong here" for q in QS}
    print("E2  one half against the other:", show(c), "|", "hold" if all(e2.values()) else e2)
    c, cl = cmp(ch, full["O"], full["N"]), [cmp(ch, z["O"], z["N"]) for z in left]
    e3 = {}
    for q in QS:
        x = np.array([a[q] for a in cl])
        h = interval(x) + shift(x, c[q])
        e3[q] = word_for(c[q][0], h[0], c[q][1], h[1]).startswith("misses")
    print("E3  exact without the trios that hold a streak:", {q: "misses" if v else "NOT SEEN" for q, v in e3.items()})

    def load(name):
        with np.load(p.out / f"form_{name}.npz") as z:
            return {k: z[k] for k in z.files}
    main, coarse = load("main"), load("ages")
    res, base = cmp(ch, main["N"].astype(complex), full["N"]), cmp(ch, coarse["N"].astype(complex), full["N"])
    lo = [cmp(ch, load(f"left{g}")["N"].astype(complex), z["N"]) for g, z in enumerate(left)]
    num, most = ({q: np.zeros(2) for q in (*QS, "whole matrix")} for _ in range(2))
    print("E4  change of (r, d) by the numerics")
    ran = 0
    for name, ref in (("ages", res), ("border5", base), ("border7", base), ("modes", base)):
        if not (p.out / f"form_{name}.npz").exists():
            print(f"    {name}: not run")
            continue
        z = load(name)
        ran += 1
        if int(z["Nv"]) != Nv:                                           # other modes: both sides on the finer basis
            f2, n2 = blocks(p.out, int(z["Nv"]))
            ch2 = setup((p.out / "run.txt").read_text(), int(z["Nv"]), pressure=False)[1]
            c = cmp(ch2, z["N"].astype(complex), mean_of(f2, n2, set(range(len(f2))), ["N"])["N"])
        else:
            c = cmp(ch, z["N"].astype(complex), full["N"])
        for q in num:
            step = np.abs(np.array(c[q]) - ref[q])
            num[q], most[q] = num[q] + step, np.maximum(most[q], step)
        print(f"    {name}: " + ", ".join(f"{q}: {c[q][0] - ref[q][0]:+.3f} {c[q][1] - ref[q][1]:+.3f}" for q in QS))
    last = cmp(ch, main["short"].astype(complex), main["N"].astype(complex))
    side = {f.stem[5:]: load(f.stem[5:]) for f in sorted(p.out.glob("form_*.npz"))}
    poor = {k: int(z["uncertified"]) for k, z in side.items() if z["uncertified"] > 0}
    good = all(int(z["uncertified"]) <= 1e-3 * int(z["maps"]) for z in side.values())
    e5 = good and abs(float(main["made"])) <= 1e-4 and int(main["uncertified"]) == 0 and all(last[q][1] <= 0.01 for q in QS)
    print(f"E5  energy made {float(main['made']):.1e}, uncertified maps {poor or 'none'}, last three ages:", show(last), "|", "holds" if e5 else "FAILS")
    a, b = falls(ch, full["R"])
    print(f"E6  energy falls to the last wave by {a:.0f} (kx) and {b:.0f} (kz):", "holds" if min(a, b) >= 100 else "FAILS, to be said beside every number")
    print()
    for q in (*QS, "whole matrix"):
        (r, d), h, b = res[q], interval([x[q] for x in lo]), shift([x[q] for x in lo], base[q])
        fine = max(most[q]) <= 0.02 and ran == 4
        w = word_for(r, h[0] + b[0] + num[q][0], d, h[1] + b[1] + num[q][1])
        if q in QS and not (e1[q] and e2[q] and e3[q] and e5):
            w = "no answer (a check failed)"
        elif not fine:
            w3 = word_for(r, h[0] + b[0] + 3 * num[q][0], d, h[1] + b[1] + 3 * num[q][1])
            w = f"{w}, NOT CONVERGED, " + ("survives three times the change" if w3 == w else "no word")
        print(f"{q}: r {r:.3f} +- {h[0]:.3f} (noise) +- {b[0]:.3f} (its shift) +- {num[q][0]:.3f} (numerics), d {d:.3f} +- {h[1]:.3f} +- {b[1]:.3f} +- {num[q][1]:.3f}" + (f"  ->  {w}" if q in QS else "  (no line)"))
        out[q] = dict(r=r, d=d, noise=h.tolist(), shift=b.tolist(), numerics=num[q].tolist())
    if p.low:
        print("whole gap, open near the wall, no word:", show(ec.compare(ch, main["N"].astype(complex), full["N"])))
    # share of the momentary plane average, and Q3 against the production of -uv
    L = lambda z: ec.exact(ch, ec.Sampler(*setup((p.out / 'run.txt').read_text(), Nv, pressure=False)[:2]).mean(z["U"]), z["R"])  # noqa: E731
    U = mean_of(files, n, everything, ["R", "U"])
    c = cmp(ch, L(U), full["N"])
    print("the wobble of the plane average, left out of both sides, would change:", show(c))
    table(ch, full, left, main, [load(f"left{g}") for g in range(FIFTHS)], coarse, p.low)
    (p.out / "word.json").write_text(json.dumps(out, indent=1))


def table(ch, full, left, main, lefts, coarse, low=0.0):
    k = np.sqrt(ch.k2)
    sets = [("streaks, kx = 0", (ch.kx == 0) & (ch.kz > 0))] + [(f"k {a:g} to {b:g}" if b < 1e8 else f"k above {a:g}", (ch.kx > 0) & (k >= a) & (k < b)) for a, b in CLASSES]
    cells = lambda N: np.array([ec.banded(ch, ec.tables(ch, N.astype(complex))[0])[m].sum(0) for _, m in sets])  # noqa: E731
    x, f = cells(full["N"]), cells(main["N"])
    size = np.abs(x).sum()
    h = interval([cells(a["N"]) - cells(z["N"]) for a, z in zip(lefts, left)]) + np.abs(cells(coarse["N"]) - f)
    print("\nenergy handed to a class, by height, in per cent of the sum of all sizes: exact / form / interval of the difference; * the difference is known")
    print(" " * 18 + "".join(f"{'y+ ' + b:>26}" for b in ("0-10", "10-30", "30-60", "60-150")))
    for i, (name, _) in enumerate(sets):
        print(f"{name:18}" + "".join(f"{100 * x[i, j] / size:9.1f} /{100 * f[i, j] / size:6.1f} /{100 * h[i, j] / size:5.1f}" + ("*" if abs(f[i, j] - x[i, j]) > h[i, j] and ec.BANDS[j] >= low else " ") for j in range(4)))
    print("of 20 cells one is expected to carry a star by chance" if not low else f"bands below y+ {low:g} are open and carry no star; of the 10 others half a one is expected to carry a star by chance")


def same(p):
    """C3: 'agrees', or which quantity doesn't.  Nothing else is printed"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from chdns_marks import Run, compare
    bad = [n for n, d, h in compare(Run(str(p.a)), Run(str(p.b))) if n != "bulk speed" and not abs(d) <= 2 * h]
    print("agrees" if not bad else "NOT within twice the joint interval, no answer until the cause is found: " + ", ".join(bad))


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = q.add_subparsers(dest="job", required=True)
    a = sub.add_parser("sample")
    a.add_argument("run", type=Path)
    a.add_argument("out", type=Path)
    a.add_argument("--t0", type=float, default=10)
    a.add_argument("--t1", type=float, default=310)
    a.add_argument("--blocks", type=int, default=20)
    a.add_argument("--every", type=float, default=0.25, help="time between snapshots")
    a.add_argument("--share", type=int, nargs=2, default=(0, 1), help="I N: every Nth block from I on, for N processes at once")
    b = sub.add_parser("form")
    b.add_argument("out", type=Path)
    b.add_argument("--name", required=True)
    b.add_argument("--first", type=float, default=0.0025)
    b.add_argument("--ratio", type=float, default=1.1)
    b.add_argument("--border", type=float, default=1e-6)
    b.add_argument("--leave", type=int)
    e = sub.add_parser("same")
    e.add_argument("a", type=Path)
    e.add_argument("b", type=Path)
    c = sub.add_parser("word")
    c.add_argument("out", type=Path)
    c.add_argument("--low", type=float, default=0.0, help="count heights from this y+ up (amendment F: 30)")
    for x in (a, b, c):
        x.add_argument("--Nv", type=int, default=48)
    p = q.parse_args()
    dict(sample=sample, form=form, word=word, same=same)[p.job](p)


if __name__ == "__main__":
    main()
