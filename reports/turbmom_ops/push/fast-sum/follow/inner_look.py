"""The inner linear system of Follow.round at ONE kept state, taken apart (inner_look.md beside this file). No state is solved. One process.
usage: inner_look.py <copy of the state's .one file> <closed file for the guard> <case> [...]   cases: see CASES; "linear" tests additivity"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pickle, subprocess, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
from b1d_row_guard import RowGuard
from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
from turbmom.pair_sum_bench import cap_one
from turbmom.v2_follow import Follow, sym
from turbmom.v2_bench import solve_waves
K.one = cap_one; h = B.herm; STEPS = 45; T0 = time.time()
Kx, Kz, box, Nv = Go.SIZES["A"]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / 150., threads=1); Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1)
a = pickle.load(open(sys.argv[1], "rb")); U, R, q = a["U"], a["R"], a["q"]
#          cap, two-sided, left out of the system, ages, right side
CASES = {"as_run": (1, 0, "", "plan", "Q1"), "two_sided": (1, 1, "", "plan", "Q1"), "no_cap": (0, 0, "", "plan", "Q1"), "no_mean": (1, 0, "mean", "plan", "Q1"), "no_gain": (1, 0, "gain", "plan", "Q1"), "no_loss": (1, 0, "loss", "plan", "Q1"),
         "as_run_rest": (1, 0, "", "plan", "rest"), "two_sided_rest": (1, 1, "", "plan", "rest"), "no_cap_two_sided": (0, 1, "", "plan", "Q1"), "no_mean_two_sided": (1, 1, "mean", "plan", "Q1"), "no_gain_no_mean": (1, 0, "gain mean", "plan", "Q1")}
AGES = {"plan": (0.01, 1.15, 1.5), "half": (0.005, 1.0724, 1.5), "twice": (0.01, 1.15, 3.0)}


class System:
    def __init__(self, cap, ages):
        s = B.ages(*AGES[ages]); self.F = F = Follow(ch, B.Form1c(cap=bool(cap), border=1e-6), s, B.weights(s), Q1); self.ev, self.L, self.res, _ = F.look(U, R, q); self.base = ch.push(0 * R); self.e0 = np.sqrt(ch.total(R @ R)); self.dot = F.dot
    def __call__(self, d, two=False, out=""):
        """Follow.round's own `linear`, with switches"""
        ev, F = self.ev, self.F; e = 1e-3 * self.e0 / max(np.sqrt(ch.total(d @ d)), 1e-300); y = self.L @ d
        if "mean" not in out: y = y + (ch.linear((ch.push(d) - self.base) / (ch.nu * ch.mu)) - F.L0) @ R
        F1, S1 = F.partners(R + e * d, ev["G"], U)
        if two: F2, _ = F.partners(R - e * d, ev["G"], U)
        for j, (w, G) in enumerate(zip(F.w, ev["G"])):
            dF = (F1[j] - F2[j]) / (2 * e) if two else (F1[j] - ev["F"][j]) / e
            y = y + w * ((0 if "gain" in out else dF) + S1[j] @ d * (0 if two else 1) + (ev["S"][j] @ d if two else 0) + (0 if "loss" in out else (S1[j] - ev["S"][j]) @ R / e)) @ h(G)
        y = sym(y); y[:, 0] = 0; return y
    def guide(self, b): return solve_waves(self.L, dict(self.ev, F=0 * self.ev["F"]), np.zeros_like(R), 1e12, b, tol=1e-3, threads=1)[0]


def waves(d, n=4):
    """where a direction sits: waves by share of its size squared, and of its size relative to R's own in that wave"""
    t = ch.mult * (abs(d)**2).sum((0, -1, -2)); t = t / t.sum(); i = np.argsort(-t)[:n]; return ", ".join(f"({ch.kx[j]:.0f}, {ch.kz[j]:.0f}) {t[j]:.2f}" for j in i)


def krylov(A, S, b, name):
    beta = np.sqrt(S.dot(b, b)); V, Z, H = [-b / beta], [], np.zeros((STEPS + 1, STEPS)); left = []
    for m in range(STEPS):
        Z.append(S.guide(-V[-1])); v = A(Z[-1])
        for i, x in enumerate(V): H[i, m] = S.dot(x, v); v = v - H[i, m] * x
        H[m + 1, m] = np.sqrt(S.dot(v, v)); V.append(v / (H[m + 1, m] + 1e-300)); g = np.zeros(m + 2); g[0] = beta
        y = np.linalg.lstsq(H[:m + 2, :m + 1], g, rcond=None)[0]; left.append(np.linalg.norm(H[:m + 2, :m + 1] @ y - g) / beta)
        if m % 5 == 4 or left[-1] < 1e-3: print(f"   {name} step {m + 1}: left {left[-1]:.1e} | {time.time() - T0:.0f} s", flush=True)
        if left[-1] < 1e-3: break
    m = len(Z); d = sum(c * z for c, z in zip(y, Z)); d = (d + h(d)) / 2; true = A(d) + b; sv = np.linalg.svd(H[:m + 1, :m]); eig = np.linalg.eigvals(H[:m, :m])
    first = lambda t: next((i + 1 for i, x in enumerate(left) if x < t), None)
    print(f"{name}: steps to 0.1 {first(.1)}, to 0.01 {first(.01)}, at step 30 {left[min(29, m - 1)]:.1e}, end {left[-1]:.1e}; what the answer really leaves {np.sqrt(S.dot(true, true)) / beta:.1e}")
    print(f"   guided system: smallest stretches {np.array2string(sv[1][::-1][:6], precision=4)}, middle {np.median(sv[1]):.3f}, largest {sv[1][0]:.2f}; values nearest zero {np.array2string(np.array(sorted(eig, key=abs))[:5], precision=3)}")
    soft = sum(c * z for c, z in zip(sv[2][-1], Z)); print(f"   softest direction sits in {waves(soft)}; R itself in {waves(R)}", flush=True); return soft


o = sys.stdout; closed = open(sys.argv[2], "a"); print("commit", subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True).stdout.strip(), "| energy", round(float(ch.total(R)), 4), "| cases", " ".join(sys.argv[3:]), flush=True)
guard = RowGuard("inner look", log=lambda *x: print(*x, file=closed, flush=True))
with guard.solve("plane", Re_tau=150.) as g: g.result(Re_tau=150., Re_b=float(ch.w @ (ch.phi @ U) / 2 * 150.))   # the kept state itself; nothing else is made here
made = {}; get = lambda cap, ages: made.setdefault((cap, ages), None) or made.__setitem__((cap, ages), System(cap, ages)) or made[cap, ages]
for name in sys.argv[3:]:
    if name == "linear":
        S = get(1, "plan"); rng = np.random.default_rng(5); size = lambda x: np.sqrt(S.dot(x, x)); x = S.guide(-Q1); r = rng.normal(size=R.shape) * np.sqrt(ch.mult[None, :, None, None]); y = S.guide(-sym(S(x)) - Q1)
        for two in (False, True):
            A = lambda d: S(d, two); p, r2, t = A(x), A(y), A(x + y); m = A(-x); print(f"additive, {'two-sided' if two else 'one-sided as run'}: off by {size(t - p - r2) / size(t):.1e} of the sum's size; sign turned: off by {size(m + p) / size(p):.1e} | first direction in {waves(x)}; second in {waves(y)}", flush=True)
        continue
    cap, two, out, ages, side = CASES[name]; S = get(cap, ages); soft = krylov(lambda d: S(d, two, out), S, Q1 if side == "Q1" else S.res, name)
    if name in ("as_run", "two_sided"):
        soft = (soft + h(soft)) / 2; n = np.sqrt(S.dot(soft, soft))
        for t in ("plan", "half", "twice"): X = S if t == "plan" else System(cap, t); y = X(soft, True); z = X.guide(-y); print(f"   softest direction with ages '{t}': linear(d) over d {np.sqrt(S.dot(y, y)) / n:.2e}; guide's answer to it over d {np.sqrt(S.dot(z, z)) / n:.2e}", flush=True)
    pickle.dump(soft, open(Path(sys.argv[2]).with_suffix(f".{name}.soft"), "wb"))
guard.close(dropped="nothing was solved")
