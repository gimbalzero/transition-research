"""Result 114, step 2: checkpoint + resume of rans2d and rans2d_curv runs is bit-identical to an uninterrupted run.

For each case a worker process runs the stages uninterrupted (no checkpoint option at all, the default code path),
a second worker runs them through turbmom.rans2d_ckpt with a checkpoint written at every outer iteration and is
killed with os._exit(9) at a set point, and a third worker resumes from that checkpoint file in a new process and
finishes. The final full state (u, v, p, turbulence scalars), the relaxed nu_t, the face fluxes (rans2d_curv), the
body force, the outer-iteration history and the driver variables must be equal bit for bit (np.array_equal; a
pickle byte comparison of the driver dict). Cases (small grids, short iteration caps, so that no solve converges and
every stage runs):
  A  rans2d (default linear solver), S-A, TMR step level 4, Anderson 8: killed inside the solve;
  B  rans2d, k-omega 2006 recipe, step level 4, started from A's end state: killed inside the solve;
  C  rans2d_curv, S-A, hill 48x32, LU reuse 10, body-force loop of 3 rounds: killed inside round 2;
  C2 the same, killed right after the checkpoint at the end of round 1 (resume from a stage boundary);
  D  rans2d_curv, k-omega recipe, hill 48x32 from C's end state, 2 rounds: killed inside round 2;
  E  rans2d_curv, S-A, NASA hump 205x55, two-phase driver (cold phase 1, phase 2): killed inside phase 2;
  F  rans2d_curv, k-omega recipe, hump 205x55 from E's end state: killed inside the solve.
Checkpoint files go to a temporary directory. Runs in a few minutes on one core.
"""
import os
import pickle
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import turbmom_sep_common as S  # noqa: E402
from turbmom import rans2d_ckpt as K  # noqa: E402

HILL_SMALL = (48, 32, 4e-3)
# case: (solver factory args, stages factory, start case or None, kill point (kind, stage, it))
CASES = {
    "A": ("step", "sa", None, ("tick", 0, 35)),
    "B": ("step", "kw", "A", ("tick", 0, 20)),
    "C": ("hill", "sa", None, ("tick", 2, 12)),
    "C2": ("hill", "sa", None, ("boundary", 2, None)),
    "D": ("hill", "kw", "C", ("tick", 2, 8)),
    "E": ("hump", "sa", None, ("tick", 1, 15)),
    "F": ("hump", "kw", "E", ("tick", 1, 10)),
}


def setup(case):
    kind, model, dep, _ = CASES[case]
    start = None
    if dep is not None:
        def start():
            return run_plain(dep)
    if kind == "step":
        return (lambda: S.step_solver("4", model)), S.step_stages(model, start, verbose=False,
                                                                     cap=60 if model == "sa" else 40)
    if kind == "hill":
        return (lambda: S.hill_solver(HILL_SMALL, model)), S.hill_stages(model, start, verbose=False, cap=25,
                                                                          rounds=3 if model == "sa" else 2)
    return (lambda: S.hump_solver("205x55", model)), S.hump_stages(model, start, verbose=False, caps=(30, 30),
                                                                    kw_cap=25)


def run_plain(case):
    """The stages without any checkpoint option: Solver.solve is called exactly as without this module."""
    make, stages = setup(case)
    s, d = make(), {}
    for pre, args, post in stages:
        pre(s, d)
        kw = args(d)
        n = s.solve(**kw) if kw is not None else 0
        post(s, d, n)
    s._drv = d
    return s


class Dying(K.Checkpoint):
    def __init__(self, path, die):
        super().__init__(path, every=0.0, save=True, resume=False)
        self.die = die

    def tick(self, s, it, Xh, Fh):
        super().tick(s, it, Xh, Fh)
        if self.die[0] == "tick" and (self.stage, it) == self.die[1:]:
            sys.stdout.flush()                          # os._exit drops what is still buffered
            sys.stderr.flush()
            os._exit(9)

    def boundary(self, s):
        super().boundary(s)
        if self.die[0] == "boundary" and self.stage == self.die[1]:
            sys.stdout.flush()                          # os._exit drops what is still buffered
            sys.stderr.flush()
            os._exit(9)


def dump(s, d, out):
    arr = dict(state=s.get_state(), nut=np.asarray(s.nut), hist=np.asarray(s.history, float),
               fx=np.float64(getattr(s, "fx", 0.0)))
    if hasattr(s, "F"):
        arr["F"] = np.asarray(s.F)
    if hasattr(s, "muvp"):
        arr["slots"] = np.asarray(s.muvp.slots)
    np.savez(out, **arr)
    with open(out + ".drv", "wb") as f:
        pickle.dump(sorted(d.items()), f, protocol=4)
    stats = getattr(s, "lin_stats", None)
    if stats:
        print(f"lin_stats {stats}", file=sys.stderr)


def worker(case, mode, ckpath, out):
    if mode == "plain":
        s = run_plain(case)
        dump(s, s._drv, out)
        return
    make, stages = setup(case)
    ck = Dying(ckpath, CASES[case][3]) if mode == "kill" else K.Checkpoint(ckpath, every=0.0, save=True, resume=True)
    s, d = K.run_stages(make, stages, ck)
    dump(s, d, out)


def main():
    print("Result 114 resume check: interrupted (os._exit at the kill point) + resumed in a new process vs uninterrupted")
    print("case  solver       model  driver                    kill point            resumed at                   equal")
    allok = True
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    env.pop("CKPT", None), env.pop("RESUME", None)
    with tempfile.TemporaryDirectory() as tmp:
        for case, (kind, model, dep, die) in CASES.items():
            ck = os.path.join(tmp, f"{case}.ckpt.pkl")
            outs = {m: os.path.join(tmp, f"{case}_{m}.npz") for m in ("plain", "resume")}
            r0 = subprocess.run([sys.executable, __file__, "worker", case, "plain", ck, outs["plain"]], env=env,
                                capture_output=True, text=True)
            r1 = subprocess.run([sys.executable, __file__, "worker", case, "kill", ck, os.path.join(tmp, "x.npz")],
                                env=env, capture_output=True, text=True)
            r2 = subprocess.run([sys.executable, __file__, "worker", case, "resume", ck, outs["resume"]], env=env,
                                capture_output=True, text=True)
            for r in (r0, r2):
                if r.returncode != 0:
                    sys.stderr.write(r.stderr)
            killed = r1.returncode == 9
            line = [l for l in r2.stderr.splitlines() if l.startswith("resumed from")]
            where = line[0].split(" at ", 1)[1] if line else "NOT RESUMED"
            ok = killed and bool(line) and r0.returncode == 0 and r2.returncode == 0
            if ok:
                a, b = np.load(outs["plain"]), np.load(outs["resume"])
                ok = set(a.files) == set(b.files) and all(np.array_equal(a[k], b[k]) for k in a.files)
                ok &= open(outs["plain"] + ".drv", "rb").read() == open(outs["resume"] + ".drv", "rb").read()
                n_it = len(a["hist"])
            else:
                n_it = 0
            allok &= ok
            for l in r2.stderr.splitlines():
                if l.startswith("lin_stats"):
                    print(f"      [{case}] resumed run {l}", file=sys.stderr)
            solver = "rans2d" if kind == "step" else "rans2d_curv"
            drv = {"step": "one solve", "hill": "body-force rounds", "hump": "two phases" if model == "sa" else
                   "one solve"}[kind]
            kp = f"{die[0]} stage {die[1]}" + (f" it {die[2]}" if die[2] is not None else "")
            print(f"{case:<5} {solver:<12} {model:<6} {drv:<25} {kp:<21} {where:<28} "
                  f"{'yes' if ok else 'NO'} ({n_it} outer iterations in total; killed: {'yes' if killed else 'no'})")
    print(f"all cases bit-identical: {'yes' if allok else 'NO'}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worker":
        worker(*sys.argv[2:6])
    else:
        main()
