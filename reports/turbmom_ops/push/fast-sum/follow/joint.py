"""Tests T1 to T3 of joint.md on the small flow of plan.md (Re_tau 20, S-shaped case). Nothing here knows Re_tau 150.
usage: joint.py path <folder> <two|1e-6>      T1: along.py's own program with Follow(joint=True, fine=..) in place of Follow
       joint.py step <folder of the old path> <two|1e-6>    T2
       joint.py turn <folder of the old path>               T3"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import functools, pickle, runpy, subprocess, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; sys.path[:0] = [str(ROOT / p) for p in ("src", "tools", "validation")]
from turbmom import v2_follow as V
Old, Step = V.Follow, V.Step; kind = lambda t: t if t == "two" else float(t); T0 = time.time()
print("commit", subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True).stdout.strip(), "|", *sys.argv[1:2], *sys.argv[3:], flush=True)
if sys.argv[1] == "path":
    V.Follow = functools.partial(Old, joint=True, fine=kind(sys.argv[3])); sys.argv = ["along.py", "first", sys.argv[2], "hidden=S"]; runpy.run_path(str(Path(__file__).with_name("along.py")), run_name="__main__"); raise SystemExit
from b1d_row_guard import RowGuard
from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
from turbmom.pair_sum_bench import cap_one
K.one = cap_one; Kx, Kz, box, Nv = Go.SIZES["test"]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / 20., threads=1); s = B.ages(*Go.AGES["plan"]); w = B.weights(s); Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1)
A, C, W = 6.5, 1.5, 0.5; bump = lambda e: A * e * np.exp(-(np.log(max(e, 1e-12) / C) / W)**2); hide = lambda e: (bump(e), bump(e) / max(e, 1e-12) * (1 - 2 * np.log(max(e, 1e-12) / C) / W**2))   # along.py's hidden stirring
make = lambda **o: Old(ch, B.Form1c(cap=True, border=1e-6), s, w, Q1, hidden=hide, sway=0.3, **o); norm = lambda X: np.sqrt((ch.mult * (abs(X)**2).sum((0, -1, -2))).sum())
load = lambda i: pickle.load(open(Path(sys.argv[2]) / f"first_1e-06_plan_along0.25_{i:03d}.one", "rb")); supply = lambda U, R, q: abs(-2 * float((ch.w[:ch.nh] * ch.stress(R) * (ch.dphi @ U)[:ch.nh]).sum())) + abs(q + hide(ch.total(R))[0])
def step(a, b, ds):
    N, S = norm(b["R"]), supply(b["U"], b["R"], b["q"]); dR, dq = b["R"] - a["R"], b["q"] - a["q"]; l = np.sqrt(norm(dR)**2 / N**2 + (dq / S)**2); return Step(b["R"], b["q"], dR / l, dq / l, ds, N, S), l, dR, dq
log = open(Path(sys.argv[2]) / "joint_guard.closed", "a"); guard = RowGuard("joint " + sys.argv[1], log=lambda *x: print(*x, file=log, flush=True))
def settle(F, U, R, q, energy=None, along=None, line=1e-3):
    with guard.solve("plane", Re_tau=20.) as g:
        U, R, q, m, ok = F.settle(U, R, q, energy, line, 25, along=along)
        if ok: g.result(Re_tau=20., Re_b=float(ch.w @ (ch.phi @ U) / 2 * 20.))
        else: g.failed("did not settle")
    return U, R, q, m, ok
if sys.argv[1] == "step":
    a, b = load(19), load(20); print(f"from energy {ch.total(b['R']):.4f}, step 0.25")
    for name, o in (("old", {}), ("joint", dict(joint=True, fine=kind(sys.argv[3])))):
        F = make(**o); st, l, dR, dq = step(a, b, .25); x = .25 / l; U, R, q, m, ok = settle(F, b["U"] + x * (b["U"] - a["U"]), b["R"] + x * dR, b["q"] + x * dq, along=st)
        print(f"{name}: {'settled' if ok else 'failed (' + m['why'] + ')'} in {m['n'] + 1} evaluations, {F.sums} sums: energy {m['energy']:.4f}, stirring {q:+.5f}, rate {m['rate']:.1e} | {time.time() - T0:.0f} s", flush=True)
else:
    near = min(range(18, 30), key=lambda i: abs(ch.total(load(i)["R"]) - .658)); b = load(near); F = make(); U, R, q, m, ok = settle(F, b["U"], b["R"], b["q"], energy=.658, line=1e-5); print(f"state at the largest stirring: settled {ok}, energy {m['energy']:.4f}, stirring {q:.5f}"); b0 = load(near - 1); now = dict(U=U, R=R, q=q); st, *_ = step(b0, now, .25)
    X = make(fine="two"); seen = X.look(U, R, q); X.round(U, R, q, along=st, seen=seen, tol=.5); exact, res = X.last, seen[2]; J = None
    for name, o in (("joint, two-sided", dict(joint=True, fine="two")), ("joint, step 1e-6", dict(joint=True, fine=1e-6)), ("joint, step 1e-3", dict(joint=True)), ("old, two-sided", dict(fine="two")), ("old, step 1e-3", {})):
        F = make(**o); n0 = F.sums; U1, R1, q1, got = F.round(U, R, q, along=st, seen=seen, tol=.01, most=60); J = J or F.beta; d, dq = R1 - R, q1 - q; left = norm(exact(d) + dq * Q1 + res) / J; miss = abs(st.gone(F, R1, q1) / .25 - 1)
        print(f"{name}: {got['inner']} inner steps, {F.sums - n0} sums; believed left {got['left']:.1e}, really left {left:.1e} (of the joint system's right side), length missed by {miss:.1e}; change of stirring {dq:+.5f}, size of change {norm(d) / norm(R):.4f} | {time.time() - T0:.0f} s", flush=True)
guard.close(dropped="none kept")
