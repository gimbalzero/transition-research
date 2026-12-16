"""Why can two final-state files of the same cell differ in sha256? Small-grid probe (case A of the resume check:
step level 4, S-A, Anderson 8, cap 60). Final solvers from (plain) an uninterrupted checkpointed run, (r1) killed at
it 35 and resumed, (r2) killed at 20, resumed, killed at 45, resumed. Compares the _dump_solver sha256 and every
attribute key by key (arrays: np.array_equal; sparse: data/indices/indptr/shape; else pickle bytes)."""
import hashlib, os, pickle, subprocess, sys, tempfile
REPO = "/home/user/transition-research"
sys.path[:0] = [os.path.join(REPO, "validation"), os.path.join(REPO, "src")]
import numpy as np, scipy.sparse as sp
import turbmom_sep_common as S
import turbmom_sep_resume_check as RC
from turbmom import rans2d_ckpt as K


def worker(mode, ck, out, die):
    make, stages = RC.setup("A")
    if mode == "kill":
        c = RC.Dying(ck, ("tick", 0, int(die)))
        c.loaded = None
        if os.path.exists(ck):  # a second kill resumes first
            with open(ck, "rb") as f:
                c.loaded = pickle.load(f)
    else:
        c = K.Checkpoint(ck, every=0.0, save=True, resume=(mode == "resume"))
    s, d = K.run_stages(make, stages, c)
    with open(out, "wb") as f:
        f.write(K._dump_solver(s))


def flat(o, pre=""):
    if isinstance(o, dict):
        for k in o:
            yield from flat(o[k], f"{pre}.{k}")
    elif hasattr(o, "__dict__") and not isinstance(o, (np.ndarray, type)) and not sp.issparse(o) \
            and type(o).__module__.startswith("turbmom"):
        yield from flat(vars(o), pre)
    elif isinstance(o, (list, tuple)) and o and all(isinstance(x, np.ndarray) for x in o):
        for i, x in enumerate(o):
            yield f"{pre}[{i}]", x
    else:
        yield pre, o


def same(a, b):
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        a, b = np.asarray(a), np.asarray(b)
        return a.dtype == b.dtype and a.shape == b.shape and np.array_equal(a, b, equal_nan=True), "array"
    if sp.issparse(a) and sp.issparse(b):
        a, b = a.tocsr(), b.tocsr()
        ok = a.shape == b.shape and np.array_equal(a.indptr, b.indptr) and np.array_equal(a.indices, b.indices) \
             and np.array_equal(a.data, b.data)
        return ok, "sparse"
    try:
        if isinstance(a, (int, float, np.floating, np.integer)) and isinstance(b, type(a)):
            return (a == b) or (a != a and b != b), "scalar"
    except Exception:
        pass
    return pickle.dumps(a, 4) == pickle.dumps(b, 4), f"pickle:{type(a).__name__}"


def compare(fa, fb, la, lb):
    ba, bb = open(fa, "rb").read(), open(fb, "rb").read()
    print(f"{la} vs {lb}: sha256 {hashlib.sha256(ba).hexdigest()[:8]} / {hashlib.sha256(bb).hexdigest()[:8]}"
          f" bytes {len(ba)} / {len(bb)}")
    (sa, ha), (sb, hb) = pickle.loads(ba), pickle.loads(bb)
    A, B = dict(flat(vars(sa))), dict(flat(vars(sb)))
    print(f"  keys only in {la}: {sorted(set(A) - set(B))}  only in {lb}: {sorted(set(B) - set(A))}")
    nd = 0
    for k in sorted(set(A) & set(B)):
        ok, kind = same(A[k], B[k])
        if not ok:
            nd += 1
            print(f"  DIFF {k} ({kind})")
    print(f"  {len(set(A) & set(B))} common keys, {nd} differ")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worker":
        worker(*sys.argv[2:6]); sys.exit()
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    env.pop("CKPT", None), env.pop("RESUME", None)
    me = os.path.abspath(__file__)
    run = lambda *a: subprocess.run([sys.executable, "-I", me, "worker", *a], env=env, capture_output=True, text=True)
    with tempfile.TemporaryDirectory() as t:
        P = lambda n: os.path.join(t, n)
        run("plain", P("p.ck"), P("plain.pkl"), "0")
        r = run("kill", P("a.ck"), P("x"), "35"); print("r1 kill rc", r.returncode)
        r = run("resume", P("a.ck"), P("r1.pkl"), "0"); print("r1 resume:", [l for l in r.stderr.splitlines() if "resumed" in l])
        r = run("kill", P("b.ck"), P("x"), "20"); print("r2 kill1 rc", r.returncode)
        r = run("kill", P("b.ck"), P("x"), "45"); print("r2 kill2 rc", r.returncode, [l for l in r.stderr.splitlines() if "resumed" in l])
        r = run("resume", P("b.ck"), P("r2.pkl"), "0"); print("r2 resume:", [l for l in r.stderr.splitlines() if "resumed" in l])
        compare(P("plain.pkl"), P("r1.pkl"), "plain", "r1")
        compare(P("plain.pkl"), P("r2.pkl"), "plain", "r2")
        compare(P("r1.pkl"), P("r2.pkl"), "r1", "r2")
        # re-dump stability: load and dump again
        s = K._load_solver(open(P("plain.pkl"), "rb").read())
        open(P("plain_re.pkl"), "wb").write(K._dump_solver(s))
        compare(P("plain.pkl"), P("plain_re.pkl"), "plain", "plain reloaded+redumped")
