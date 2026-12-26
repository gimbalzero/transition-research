"""Sign twins in a small stirred box: the driver (../plan.md with the judge's conditions W1 to W9).  The equations are in kernel.c, the readings and words in words.py.

  python twin_box.py seeds                                 writes seeds.txt: every run, its number, its draws, a fingerprint of every sign draw
  python twin_box.py trial [--procs 4]                      times a few pieces and prints the hours; the numbers are thrown away unread
  python twin_box.py run   --go FILE --out DIR [--procs 4]  checks, time trial, all runs, the words.  The same command goes on after a stop
  python twin_box.py words --go FILE --out DIR              the words again from the finished records; steps nothing

NO PRODUCTION WITHOUT THE GO FILE.  JSON: {"files": {name: sha256 of kernel.c, twin_box.py, words.py, checks.py, seeds.txt}, "out": DIR, "judge": path of the report}.
Whoever launches writes it after the judge's word.  DIR lies outside every checkout.  Records are mode 0600 and never pushed; their hashes are printed.
Printed: checks, X, Y, their intervals, scatter between sign draws, yes or no, time.  Never: energy, stress, h, D, loss, work, Z, slopes."""
import argparse, ctypes, hashlib, json, os, subprocess, sys, tempfile, time
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import product
from pathlib import Path
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

HERE = Path(__file__).resolve().parent
FILES = ("kernel.c", "twin_box.py", "words.py", "checks.py", "seeds.txt")
sha = lambda path: hashlib.sha256(Path(path).read_bytes()).hexdigest()
hashes = lambda: {f: sha(HERE / f) for f in FILES}

NETS = {"1": (4, 16), "2": (6, 24), "side": (1, 16)}                      # l^2 from, to
GUARD = {"1": 0.5, "2": 0.5, "side": 0.25}                                # square of the length ratio up to which a long wave is a carrier
SHEAR, DT = 0.25, 0.04
CHUNK = 4.0                                                             # time units: S t = 1 in B, just a piece in A
CHUNKS = {"A": 30, "B": 55}; THROWN = 5                                    # A: 20 of 120 thrown away; B: 20 of 220
LANES, NOISE, HOURS = 16, 20261226, 3.0
LOST_FREE, LOST_ALL, MINUS_UV, MISS, KICKED, DROPPED = range(6)
neg = lambda l: tuple(-x for x in l)


# ------------------------------------------------------------------------------------------------------------- net, put-back
def name_of(trio):
    """one name for a trio and its mirror"""
    return max(tuple(sorted(trio)), tuple(sorted(map(neg, trio))))


class Net:
    def __init__(self, which):
        lo, hi = NETS[which]
        m = int(hi ** 0.5 + 1e-9)
        self.which, self.unit = which, lo ** -0.5                           # shortest wave number 1
        self.full = [l for l in product(range(-m, m + 1), repeat=3) if lo <= sum(x * x for x in l) <= hi]
        self.half = [l for l in self.full if l > (0, 0, 0)]
        self.H = len(self.half)
        at = {l: (i, 1) for i, l in enumerate(self.half)}
        at.update({neg(l): (i, -1) for i, l in enumerate(self.half)})
        self.at = at
        self.trios = sorted({name_of((p, q, r)) for p in self.full for q in self.full if p < q and (r := tuple(-a - b for a, b in zip(p, q))) in at and any(np.cross(p, q))})
        self.T = len(self.trios)
        self.lab = np.array(self.half, float)
        self.tri = np.array([[at[l][0] for l in t] for t in self.trios], np.int32)
        self.side = np.array([[at[l][1] for l in t] for t in self.trios], np.int32)
        self.st = np.array([i for i, l in enumerate(self.half) if sum(x * x for x in l) <= 1.5625 * lo], np.int32)
        # put-back: the wave now called (a, b, c) was called (a, b + a, c)
        self.old = np.array([at.get((a, b + a, c), (-1, 1))[0] for a, b, c in self.half])
        self.gone = np.setdiff1d(np.arange(self.H), self.old)               # waves that leave
        sq = (self.lab ** 2).sum(1)
        self.even_share = 1 - sq[self.st].sum() / sq.sum()                 # loss share of the unstirred waves at equal energies

    def k(self, s=0.0):
        k = self.lab.copy()
        k[:, 1] -= s * k[:, 0]
        return self.unit * k


@lru_cache(None)
def net(which):
    return Net(which)


# -------------------------------------------------------------------------------------------------------------------- signs
def coins(purpose, name):
    """512 fair coins for one name; coin j - 1 belongs to sign draw j.  purpose: kind and net, so that the nets share no coin"""
    return np.unpackbits(np.frombuffer(hashlib.blake2b(np.array(name, "<i4").tobytes(), key=purpose.encode()).digest(), np.uint8), bitorder="little")


def rings(n):
    """all rings (four trios on six waves), from each of their trios: numbers of the trios, square of shortest over next, and the two trios that don't hold the shortest wave"""
    num = {}
    for i, t in enumerate(n.trios):
        num[t] = i
    get = lambda *t: num.get(name_of(t))
    R, Z, F = [], [], []
    for i, (p, q, r) in enumerate(n.trios):
        for y in n.full:
            a = tuple(u - v for u, v in zip(y, p)); b = tuple(u - v for u, v in zip(a, q))          # corners 0, p, p + q, y
            if a not in n.at or b not in n.at:
                continue
            g = (i, get(p, a, neg(y)), get(q, b, neg(a)), get(neg(r), b, neg(y)))
            if None in g:
                continue
            edge = (p, q, r, y, a, b); sq = [sum(x * x for x in l) for l in edge]
            j = min(range(6), key=sq.__getitem__); o = sorted(sq)
            R.append(g); Z.append(o[0] / o[1])
            F.append([e for e in g if edge[j] not in n.trios[e] and neg(edge[j]) not in n.trios[e]])
    return np.array(R), np.array(Z), F


@lru_cache(None)
def groups(which):
    """guarded signs: number of the first trio of each trio's tied group; -1: the trio keeps its sign"""
    n = net(which); R, Z, F = rings(n)
    up = list(range(n.T + 1))                                             # n.T: the group that stays +

    def find(i):
        while up[i] != i:
            up[i] = up[up[i]]; i = up[i]
        return i
    for g, z, f in zip(R, Z, F):
        if z <= GUARD[which] + 1e-9:
            assert len(f) == 2
            up[find(f[0])] = find(f[1])
            for e in g:
                if e not in f:
                    up[find(int(e))] = find(n.T)
    root = np.array([find(i) for i in range(n.T)]); first = {}
    for i, r in enumerate(root):
        first.setdefault(r, i)
    return np.array([-1 if r == find(n.T) else first[r] for r in root])


@lru_cache(None)
def flips(which, kind, putbacks=0):
    """[trio, sign draw 1 to 32]: True where the trio's sign is -1.  putbacks: how many so far; labels are taken back to birth, (a, b + a n, c)"""
    n = net(which)
    if kind == "true":
        return np.zeros((n.T, 32), bool)
    if kind == "plain":
        return np.array([coins(f"plain net {which}", name_of([(a, b + a * putbacks, c) for a, b, c in t]))[:32] for t in n.trios], bool)
    assert putbacks == 0
    if kind == "guarded":
        g = groups(which)
        return np.array([coins(f"guarded net {which}", n.trios[i])[:32] if i >= 0 else np.zeros(32) for i in g], bool)
    if kind == "renamed":
        w = np.array([coins(f"renamed net {which}", (l,))[:32] for l in n.half], bool)
        return w[n.tri[:, 0]] ^ w[n.tri[:, 1]] ^ w[n.tri[:, 2]]
    raise ValueError(kind)


# ---------------------------------------------------------------------------------------------------------------------- runs
def runs():
    """every run, numbered in this order.  draws are numbered from 0; equal parts of them belong to sign draws 1, 2, ..."""
    out = []

    def add(box, which, re, kind, draws, signs=1, c=1.0, halved=False):
        out.append(dict(number=len(out) + 1, box=box, net=which, re=re, kind=kind, c=c, draws=draws, signs=signs, halved=halved))
    for which in ("1", "2"):
        for re in (4, 8, 16):
            many = which == "1" and re in (8, 16)
            add("A", which, re, "true", 512 if many else 128)
            add("A", which, re, "true", 512 if many else 128, c=0.8)
            add("A", which, re, "true", 512 if many else 128, c=1.25)
            add("A", which, re, "guarded", 512 if many else 256, 16)
        add("A", which, 8, "plain", 256, 16)
    add("A", "side", 8, "true", 128)
    add("A", "side", 8, "true", 128, c=0.8)
    add("A", "side", 8, "true", 128, c=1.25)
    add("A", "side", 8, "guarded", 256, 16)
    add("A", "1", 8, "renamed", 256, 16)
    for re in (8, 16):
        add("A", "1", re, "true", 512, halved=True)
        add("A", "1", re, "guarded", 512, 16, halved=True)
    for which in ("1", "2"):
        add("B", which, 8, "true", 512)
        add("B", which, 8, "plain", 512, 32)
        add("B", which, 8, "true", 256, c=0.8)
        add("B", which, 8, "true", 256, c=1.25)
    add("B", "1", 8, "true", 512, halved=True)
    add("B", "1", 8, "plain", 512, 32, halved=True)
    return out


key = lambda r: (r["box"], r["net"], r["re"], r["kind"], r["c"], r["halved"])
sign_draw = lambda r, draw: draw // (r["draws"] // r["signs"])               # 0 for sign draw 1


def noise(run, draws, chunk, steps, nst):
    """[step, stirred wave, 4, lane]; its own stream for each run, draw and piece of time, so nothing about it has to be saved"""
    return np.ascontiguousarray(np.stack([np.random.default_rng([NOISE, run, d, chunk]).standard_normal((steps, nst, 4)) for d in draws], -1))


# ------------------------------------------------------------------------------------------------------------------ the kernel
class CBox(ctypes.Structure):
    _fields_ = [("H", ctypes.c_int), ("T", ctypes.c_int), ("tri", ctypes.c_void_p), ("side", ctypes.c_void_p), ("lab", ctypes.c_void_p), ("unit", ctypes.c_double), ("nu", ctypes.c_double),
                ("S", ctypes.c_double), ("c", ctypes.c_double), ("flip", ctypes.c_void_p), ("nst", ctypes.c_int), ("st", ctypes.c_void_p), ("amp", ctypes.c_double)]


COMPILE = ["gcc", "-O3", "-march=native", "-Wall", "-Wextra", "-shared", "-fPIC"]


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([*COMPILE, "-o", f"{d}/k.so", str(HERE / "kernel.c")], check=True)
        lib = ctypes.CDLL(f"{d}/k.so")
    P, D, I = ctypes.POINTER(CBox), ctypes.c_double, ctypes.c_int
    V = ctypes.c_void_p
    lib.advance.argtypes, lib.kick.argtypes, lib.once.argtypes = (P, D, D, I, I, V, V, V), (P, D, V, V, V), (P, D, V, V, V)
    lib.advance.restype = lib.kick.restype = lib.once.restype = None
    return lib


def aligned(*shape):
    """zeros on a 64-byte border"""
    n = int(np.prod(shape))
    raw = np.zeros(n + 8)
    i = (-raw.ctypes.data % 64) // 8
    return raw[i:i + n].reshape(shape)


class Stepper:
    """16 draws of one box: state u [wave, 6, lane] (component m: real part 2m, imaginary part 2m + 1), sums acc [5, lane]"""
    def __init__(self, n, re, shear, c=1.0, dt=DT):
        self.n, self.dt, self.u, self.acc = n, dt, aligned(n.H, 6, LANES), aligned(5, LANES)
        self.nu = 1 / re
        self.b = CBox(n.H, n.T, n.tri.ctypes.data, n.side.ctypes.data, n.lab.ctypes.data, n.unit, self.nu, shear, c, None, len(n.st), n.st.ctypes.data, (dt / (4 * len(n.st))) ** 0.5)
        self.signs(np.zeros((n.T, LANES), bool))

    def signs(self, flip):
        """[trio, lane]: True where the sign is -1"""
        self.flip = np.ascontiguousarray(np.packbits(flip, axis=1, bitorder="little"))
        self.b.flip = self.flip.ctypes.data

    def advance(self, tilt, steps, g):
        """`steps` steps; a kick after each of the first len(g)"""
        assert len(g) <= steps and g.flags.c_contiguous
        kernel().advance(ctypes.byref(self.b), tilt, self.dt, steps, len(g), self.u.ctypes.data, g.ctypes.data, self.acc.ctypes.data)

    def kick(self, tilt, g):
        g = np.ascontiguousarray(g)
        kernel().kick(ctypes.byref(self.b), tilt, self.u.ctypes.data, g.ctypes.data, self.acc.ctypes.data)

    def once(self, tilt):
        d, r = aligned(self.n.H, 6, LANES), aligned(3, LANES)
        kernel().once(ctypes.byref(self.b), tilt, self.u.ctypes.data, d.ctypes.data, r.ctypes.data)
        return d, r

    def put_back(self):
        """the net upright again, entering waves at zero; returns the energy that left"""
        out = (self.u[self.n.gone] ** 2).sum((0, 1))
        self.u[:] = np.where((self.n.old >= 0)[:, None, None], self.u[self.n.old], 0)
        return out

    def divergence(self, tilt):
        k = self.n.k(tilt)
        v = self.u.reshape(self.n.H, 3, 2, LANES)
        return float(np.sqrt((np.einsum("hm,hmrl->hrl", k, v) ** 2).sum() / ((k ** 2).sum(1)[:, None, None, None] * v ** 2).sum()))


def batch(r, first, chunks=None):
    """16 draws of run r from number `first`, from zero velocity.  Sums over each piece of 4 time units: [piece, 6, lane]"""
    n, draws = net(r["net"]), range(first, first + LANES)
    dt = DT / 2 if r["halved"] else DT
    steps, shear = round(CHUNK / dt), SHEAR if r["box"] == "B" else 0.0
    x = Stepper(n, r["re"], shear, r["c"], dt)
    mine = [sign_draw(r, d) for d in draws]
    out = np.zeros((CHUNKS[r["box"]] if chunks is None else chunks, 6, LANES))
    for i in range(len(out)):
        if i == 0 or shear:
            x.signs(flips(r["net"], r["kind"], i)[:, mine])
        g = noise(r["number"], draws, i, steps, len(n.st))
        x.acc[:] = 0
        if shear:                                                        # tilt from -1/2 to 1/2; last step, put-back, then its kick on the upright net
            x.advance(-0.5, steps, g[:-1])
            out[i, DROPPED] = x.put_back()
            x.kick(-0.5, g[-1])
        else:
            x.advance(0.0, steps, g)
        out[i, :5] = x.acc
        if not np.isfinite(out[i]).all():
            raise SystemExit("a draw isn't finite any more")
    return out, x.divergence(-0.5 if shear else 0.0)


# --------------------------------------------------------------------------------------------------------- go file, sealed records
class Go:
    def __init__(self, path, out):
        try:
            given = json.loads(Path(path).read_text())
            ok = given["files"] == hashes() and Path(given["out"]).resolve() == Path(out).resolve() and bool(given["judge"])
        except (OSError, ValueError, KeyError, TypeError) as e:
            raise SystemExit(f"refused: no production without the go file ({type(e).__name__})") from None
        if not ok:
            raise SystemExit("refused: the go file names other files or another directory")


def outside(out):
    out = Path(out).resolve()
    if any((d / ".git").exists() for d in (out, *out.parents)):
        raise SystemExit("refused: sealed records don't go into a git checkout")
    return out


@lru_cache(None)
def machine():
    """compiler and processor: the same bits are promised only on the same ones"""
    cpu = [l.split(":", 1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")]
    return subprocess.run(["gcc", "--version"], capture_output=True, text=True).stdout.splitlines()[0] + "; " + (cpu or ["?"])[0] + "; numpy " + np.__version__


def tag():
    return hashlib.sha256(json.dumps([hashes(), machine()], sort_keys=True).encode()).hexdigest()


def condense(r, acc):
    """what a record holds, for each draw: [reading (h in A, -uv in B), viscous loss and put-back loss (B only)] averaged over the window; budget miss over the kicks and power put in, whole run.
    Loss and -uv of the thrown-away start aren't kept, so the total energy can't be put together from a record"""
    w, all_ = acc[THROWN:].sum(0) / (CHUNK * (len(acc) - THROWN)), acc.sum(0)
    a = r["box"] == "A"
    zero = np.zeros(LANES)
    return np.stack([w[LOST_FREE if a else MINUS_UV], zero if a else w[LOST_ALL], zero if a else w[DROPPED], abs(all_[MISS]) / abs(all_[KICKED]), all_[KICKED] / (CHUNK * len(acc))])


def seal(path, job, acc, div):
    """first line: what it is and the hash of the numbers; then the numbers.  Whole or not at all, mode 0600"""
    body = acc.astype("<f8").tobytes()
    part = Path(path).with_suffix(".part")
    with open(os.open(part, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as f:
        f.write(json.dumps(dict(program=tag(), job=job, shape=acc.shape, div=div, body=hashlib.sha256(body).hexdigest())).encode() + b"\n" + body)
        f.flush(); os.fsync(f.fileno())
    part.replace(path)


def unseal(path, job):
    head, body = Path(path).read_bytes().split(b"\n", 1)
    head = json.loads(head)
    if head["program"] != tag() or head["job"] != job:
        raise SystemExit(f"refused: {Path(path).name} belongs to another program, machine or job")
    if head["body"] != hashlib.sha256(body).hexdigest():
        raise SystemExit(f"refused: {Path(path).name} is damaged")
    return np.frombuffer(body, "<f8").reshape(head["shape"]), head["div"]


jobs = lambda: [(r, first) for r in runs() for first in range(0, r["draws"], LANES)]
job_name = lambda r, first: f"run{r['number']:02d}_{first:03d}"


def work(job):
    r, first, out = job
    path = Path(out) / (job_name(r, first) + ".sealed")
    try:
        if not path.exists():
            acc, div = batch(r, first)
            seal(path, [r["number"], first], condense(r, acc), div)
        unseal(path, [r["number"], first])
        return job_name(r, first), sha(path), ""
    except SystemExit as e:
        return job_name(r, first), "", str(e)
    except Exception as e:                                               # never the text: it could carry a value
        return job_name(r, first), "", type(e).__name__


def trial(kind):
    """seconds for two pieces of 16 draws, numbers of their own; the numbers it makes are thrown away unread"""
    box, which = kind
    r = dict(number=9000 + 10 * "AB".index(box) + list(NETS).index(which), box=box, net=which, re=8, kind="true", c=1.0, draws=LANES, signs=1, halved=False)
    batch(r, 0, 1)
    t = time.perf_counter()
    batch(r, 0, 2)
    return kind, (time.perf_counter() - t) / 2


def time_needed(procs):
    """hours on `procs` processes, each kind timed with all processes busy"""
    kinds = [("A", "1"), ("A", "2"), ("A", "side"), ("B", "1"), ("B", "2")]
    with ProcessPoolExecutor(procs) as pool:
        s = {}
        for kind, sec in pool.map(trial, [k for k in kinds for _ in range(procs)]):
            s.setdefault(kind, []).append(sec)
    need = sum(np.mean(s[r["box"], r["net"]]) * CHUNKS[r["box"]] * (2 if r["halved"] else 1) for r, _ in jobs())
    return need / 3600 / procs


def time_trial(procs):
    hours = time_needed(procs)
    print(f"time trial: {hours:.2f} hours on {procs} processes, limit {HOURS:g}: {'pass' if hours < HOURS else 'FAIL'}", flush=True)
    return hours


def seeds_page():
    """everything random, on one page"""
    lines = ["Seeds of the twin box (written by twin_box.py seeds; the program refuses to run if this page isn't the one it would write)",
             f"Noise: numpy default_rng([{NOISE}, run, draw, piece]).standard_normal((steps, stirred waves, 4)); piece: 4 time units, from 0; draws from 0.",
             "Signs: coin j - 1 of blake2b(labels, key = \"kind net name\") belongs to sign draw j.  Draws belong to sign draws in equal parts, in order.",
             "Resampling: numpy default_rng([20261226, 0, number of the reading]), 2000 times.  Time trial: runs 9000 and up.  Checks: 7777 and up.", "",
             "run box net   Re signs    coupling draws sign-draws step"]
    lines += [f"{r['number']:3d}  {r['box']}  {r['net']:4s} {r['re']:3d} {r['kind']:8s} {r['c']:8g} {r['draws']:5d} {r['signs']:10d} {DT / 2 if r['halved'] else DT:g}" for r in runs()]
    lines += ["", "Fingerprints of the signs (sha256 of the packed table, trios in the program's order, 32 sign draws; B: the tables of all 55 periods in a row)"]
    for which, kind in (("1", "guarded"), ("2", "guarded"), ("side", "guarded"), ("1", "plain"), ("2", "plain"), ("1", "renamed")):
        lines.append(f"A  net {which:4s} {kind:8s} {hashlib.sha256(np.packbits(flips(which, kind)).tobytes()).hexdigest()}")
    for which in ("1", "2"):
        lines.append(f"B  net {which:4s} plain    {hashlib.sha256(b''.join(np.packbits(flips(which, 'plain', i)).tobytes() for i in range(CHUNKS['B']))).hexdigest()}")
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["seeds", "trial", "run", "words"])
    p.add_argument("--go"); p.add_argument("--out"); p.add_argument("--procs", type=int, default=4)
    a = p.parse_args()
    if a.what == "seeds":
        (HERE / "seeds.txt").write_text(seeds_page())
        return print("seeds.txt written")
    if a.what == "trial":
        return time_trial(a.procs)
    if not (a.go and a.out):
        raise SystemExit("refused: --go and --out are needed")
    import words
    out = outside(a.out)
    Go(a.go, out)
    if a.what == "words":
        return words.report(out)
    out.mkdir(mode=0o700, parents=True, exist_ok=True)
    for f, h in hashes().items():
        print(f"{h}  {f}")
    print(machine())
    if (HERE / "seeds.txt").read_text() != seeds_page():
        raise SystemExit("stopped: seeds.txt isn't the page this program writes")
    import checks
    if not checks.main():
        raise SystemExit("stopped: a check failed before production")
    for r in runs():                                                     # tables made once, shared by the processes
        for i in range(CHUNKS["B"] if r["box"] == "B" else 1):
            flips(r["net"], r["kind"], i)
    if time_trial(a.procs) >= HOURS:
        raise SystemExit("stopped: too long")
    start, bad, todo = time.time(), 0, jobs()
    with ProcessPoolExecutor(a.procs) as pool:
        for i, (name, h, err) in enumerate(pool.map(work, [(*j, str(out)) for j in todo])):
            print(f"{name}  {err or 'sha256 ' + h}", flush=True)
            bad += bool(err)
            if (i + 1) % 25 == 0:
                print(f"   {i + 1} of {len(todo)} pieces, {(time.time() - start) / 60:.0f} min", file=sys.stderr, flush=True)
    if bad:
        raise SystemExit(f"{bad} pieces without a record.  No words")
    words.report(out)


if __name__ == "__main__":
    main()
