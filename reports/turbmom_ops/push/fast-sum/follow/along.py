"""The way up along the branch (amendment2.md beside this file): from laminar flow and its exact linear response to a weak stirring, step by step in the length of the branch itself; energy, stirring and state are all solved for. Cap on from the first state.
usage: along.py <A | B1 | first> <folder for states> [border=1e-6] [ages=plan|fine] [step=0.25]
       along.py words                    the word program on made-up tracks
       tests, net "first" only: hidden=S or a number A (S is 6.5)  a stirring c(E) = A E exp(-(ln(E/1.5)/0.5)^2) hidden beside q, so that q(E) is known;  shear=<c>  the judge's flow: swirls feel c times the mean flow, so the energy itself turns back;  fail=<n>, stop=<n>  as in up.py;  end=<n> leave the path after n states;  kill=<n> die at once after n solves;  hours=<h> the running time allowed
       late=1    on a finished run only, after the ruled repeats, deciding no ruled word: each return's memory at its last age, and the return solved again at 2 and 4 times that age
Conditions A to E of judge/push_follow_up_check.md are in it. Every solve is saved when it ends, and one that was under way is begun again.
States go to the folder, never into the repository. Printed: energies, stirring, residuals, shares, counts; no friction, profile, bulk velocity or Re_b; the guard's text and tracebacks go to a closed file. A stopped run goes on from its last saved state. Any stop by the row guard ends the run at once, for good."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import hashlib, pickle, subprocess, sys, time, traceback
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; FILES = ["src/turbmom/" + f for f in ("v2_bench.py", "v2_bench_cap.py", "v2_bench_run.py", "v2_plane.py", "v2_follow.py", "cap_newton.py", "pair_sum_bench.py", "pair_sum.py")] + ["tools/b1d_row_guard.py", str(Path(__file__).resolve().relative_to(ROOT))]
START, SECOND, TOP, STEP, LARGER, HALVE, LINE, END, MOST, SWAY, STEEP, BEND, AFTER, STATES = 0.01, 1.25, 24.0, 0.25, 1.5, 6, 1e-3, 1e-4, 25, 0.3, 3.0, 0.02, 3, 150   # first energy; second over first; last energy; longest step; growth of the step after a solved one; halvings; residual on the path, at a return; rounds a state; mean flow in a round; jump: change of shape per length over that of the last step, and at least; states after the second return; most states


HOURS, UNTIL = 12.0, datetime(2026, 12, 27, 7, 30, tzinfo=timezone.utc).timestamp()   # condition E: running time, and the clock
OVER = ("guard", "clock")
SAME, NEAR = 0.01, 0.05                  # condition B: energy and largest <uv> of a return met before; condition C: |q| over the supply


def beyond(t): return t["lowest_all"] < -1e-4 or t["lowest"] < -1e-2                   # plan.md's line for negative averages


RIDER = "in a box that leaves out the wave by which laminar flow is unstable at this speed"


def turnings(v):
    """places where a quantity turns along the path: [(i, 'largest' | 'smallest')]"""
    return [(i, "largest" if v[i] > v[i - 1] else "smallest") for i in range(1, len(v) - 1) if (v[i] - v[i - 1]) * (v[i + 1] - v[i]) < 0]


def crossed(a, b): return (a["q"] <= 0) != (b["q"] <= 0)


def nears(a, b, c): return (c["q"] > 0 and b["q"] > 0 and a["q"] > 0 and b["q"] < min(a["q"], c["q"])) or (c["q"] <= 0 and b["q"] <= 0 and a["q"] <= 0 and b["q"] > max(a["q"], c["q"]))   # a smallest q above zero, a largest one below


def doubled(f, returns): return any(r and all(abs(f[k] / r[k] - 1) < SAME for k in ("energy", "share")) for r in returns)   # condition B


def word(track, returns, stopped=None, closest=1.0):
    """returns: in order, dicts of the states solved at q = 0: settled, energy, share, lowest, lowest_all, near (is any state of the way to it, closer looks and neighbours included, beyond the line for negative averages?), between (largest |q| over the supply since the return before)"""
    said = []
    for k, f in enumerate(returns):
        name = "return %d" % (k + 1)
        if not f or not f["settled"]: said.append(name + ": no answer there"); continue
        t = ("the first state without stirring met on the way up" if k == 0 else name) + "; not called turbulence; not known to last; energy %.3g, largest <uv> %.2g (error of the ages not known)" % (f["energy"], f["share"])
        if beyond(f): t += "; not a solution of form 1c (negative averages)"
        elif f["near"]: t += "; reached through states that aren't form 1c's"
        if k and f.get("between", 1) < NEAR: t += "; between it and the return before, stirring came within %.1f%% of zero, which the ages or the net could decide" % (100 * f["between"])
        said.append(t)
    if stopped == "guard": said.append("stopped by the guard")
    elif stopped == "clock": said.append("not finished")
    elif stopped == "doubled": said.append("the path doubled back")
    elif stopped: said.append("the search stopped" + (", at a jump" if stopped == "jump" else ""))
    elif not said: said.append("one net saw no return to zero stirring on this branch up to energy %.3g; not repeated" % TOP + ("; it came within %.1f%% of zero, which the ages or the net could decide" % (100 * closest) if closest < NEAR else "") if track and track[-1]["energy"] >= TOP else "no word: the path didn't reach its end")
    return " | ".join(said) + " -- " + RIDER


def note(st, m):
    """what the path keeps of every state on it, closer looks included: negative averages so far, largest |q| over the supply since the last return"""
    st["neg"] = bool(st.get("neg") or beyond(m)); st["since"] = max(st.get("since", 0.0), abs(m["stirred"]))


def words():
    ok = dict(settled=True, energy=2.0, share=.5, lowest=0., lowest_all=0., near=False); neg = dict(ok, lowest=-.05); first = "the first state without stirring met on the way up; not called turbulence; not known to last; energy 2, largest <uv> 0.5 (error of the ages not known)"; two = "return 2; not called turbulence; not known to last; energy 2, largest <uv> 0.5 (error of the ages not known)"; t = [dict(energy=25.)]; low = [dict(energy=3.)]; q = lambda *a: [dict(q=x) for x in a]
    for want, got in ((first, word(t, [ok])), (first + " | " + two, word(t, [ok, ok])), (first + "; not a solution of form 1c (negative averages)", word(t, [neg])), (first + "; reached through states that aren't form 1c's", word(t, [dict(ok, near=True)])), ("return 1: no answer there", word(t, [None])), ("one net saw no return to zero stirring on this branch up to energy 24; not repeated", word(t, [])), ("one net saw no return to zero stirring on this branch up to energy 24; not repeated; it came within 3.0% of zero, which the ages or the net could decide", word(t, [], None, .03)), (first + " | " + two + "; between it and the return before, stirring came within 2.0% of zero, which the ages or the net could decide", word(t, [ok, dict(ok, between=.02)])), (first + " | " + two, word(t, [ok, dict(ok, between=.2)])), (first + " | the path doubled back", word(low, [ok], "doubled")), (first + " | not finished", word(low, [ok], "clock")), ("not finished", word(low, [], "clock")), ("the search stopped", word(low, [], "stopped")), ("the search stopped, at a jump", word(low, [], "jump")), (first + " | stopped by the guard", word(low, [ok], "guard")), ("no word: the path didn't reach its end", word(low, []))):
        got, r = got.split(" -- "); print("ok  " if got == want and r == RIDER else "MISS", got, "" if got == want else "| wanted " + want)
    for want, f in ((True, dict(energy=2.018, share=.4955)), (False, dict(energy=2.03, share=.5)), (False, dict(energy=2., share=.51))): print("ok  " if doubled(f, [None, ok]) == want else "MISS", "the same state again:", f, want)
    for want, way in ((False, ()), (True, (0,)), (True, (1,)), (True, (2,))):                    # condition A: the flag as the path keeps it, a negative state at the start, in a closer look, at the neighbour
        st = dict(neg=False); [note(st, dict(neg if i in way else ok, stirred=.3)) for i in range(3)]; print("ok  " if ("reached through" in word(t, [dict(ok, near=st["neg"])])) == want else "MISS", "negative averages at states", way, "of three on the way:", want)
    for want, a in ((True, (3, 1, 2)), (False, (3, 2, 1)), (False, (3, -1, 2)), (True, (-3, -1, -2)), (False, (1, 2, 1))): print("ok  " if nears(*q(*a)) == want else "MISS", "looked at again more closely:", a, want)


class Leave(Exception): pass


class OutOfTime(SystemExit): pass                                                          # settle lets this kind through


def main(closed):
    sys.path[:0] = [str(ROOT / p) for p in ("src", "tools", "validation")]
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    from b1d_row_guard import Incomplete, NearRow, RowGuard
    from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
    from turbmom.pair_sum_bench import cap_one
    from turbmom.v2_follow import Follow, Step
    K.one = cap_one; pool = ProcessPoolExecutor(4, mp_context=get_context("fork")); list(pool.map(abs, range(8))); T0 = time.time()
    bump = lambda e: A_ * e * np.exp(-(np.log(max(e, 1e-12) / C_) / W_)**2); hide = lambda e: (bump(e), bump(e) / max(e, 1e-12) * (1 - 2 * np.log(max(e, 1e-12) / C_) / W_**2))
    opt = dict(a.split("=", 1) for a in sys.argv[3:]); A_, C_, W_ = 6.5 if opt.get('hidden') in (None, 'S') else float(opt['hidden']), 1.5, 0.5; net, folder = sys.argv[1], Path(sys.argv[2]); border = float(opt.get("border", 1e-6)); Re = 20. if net == "first" else 150.; assert net == "first" or not set(opt) & {"hidden", "shear", "fail", "stop", "end", "kill", "hours"}, "test options are for the first user only"
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout.strip(); print("commit", git("rev-parse", "--short=8", "HEAD"), "| program files", "as committed" if not git("status", "--porcelain", "--", *FILES) else "CHANGED SINCE THE COMMIT", "| sha256 of all", hashlib.sha256(b"".join((ROOT / f).read_bytes() for f in FILES)).hexdigest()[:16], "|", " ".join(sys.argv[1:2] + sys.argv[3:]), flush=True)
    Kx, Kz, box, Nv = Go.SIZES["test" if net == "first" else net]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re, threads=4); s = B.ages(*Go.AGES[opt.get("ages", "plan")]); w = B.weights(s)
    if 'shear' in opt: plain, shear = ch.linear, float(opt['shear']); ch.linear = lambda V: plain(shear * V)
    Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1); path = folder / (NAME + ".state")
    guard = RowGuard("follow " + NAME, log=lambda *a: print(*a, file=closed, flush=True)); norm = lambda A: np.sqrt((ch.mult * (abs(A)**2).sum((0, -1, -2))).sum()); forced = {"left": 0}
    clock, pend = dict(file=folder / (NAME + ".clock"), ran=0.0, at=time.time(), solves=0), dict(file=folder / (NAME + ".pending"), tag=None, done=[], i=0); clock["ran"] = float(clock["file"].read_text()) if clock["file"].exists() else 0.0
    def fail():
        now = time.time(); clock["ran"] += now - clock["at"]; clock["at"] = now; clock["file"].write_text(repr(clock["ran"]))
        if now > UNTIL or "late" not in opt and clock["ran"] > 3600 * float(opt.get("hours", HOURS)): raise OutOfTime
        if forced["left"]: forced["left"] = 0; raise np.linalg.LinAlgError("forced")
    supply = lambda U, R, q: abs(-2 * float((ch.w[:ch.nh] * ch.stress(R) * (ch.dphi @ U)[:ch.nh]).sum())) + abs(q + (hide(ch.total(R))[0] if 'hidden' in opt else 0))
    def shape(R, R0): g = float((ch.mult[None, :, None, None] * (np.conj(R0) * R)).sum().real) / norm(R0)**2; return norm(R - g * R0) / norm(R)
    def solve(U, R, q, line, energy=None, along=None, last=None, steep=None, what="state", ages=None):
        """returns the state, its measure and one word: solved, failed, jump, guard or clock"""
        if pend["i"] < len(pend["done"]): pend["i"] += 1; got = pend["done"][pend["i"] - 1]; print(f"{what} taken up from its saved solve: {got[4]}", flush=True); return got
        got = solve_now(U, R, q, line, energy, along, last, steep, what, ages); pend["done"].append(got); pend["i"] += 1; write((pend["tag"], pend["done"]), pend["file"]); clock["solves"] += 1
        if clock["solves"] == int(opt.get("kill", 0)): print("killed on purpose", flush=True); os._exit(9)
        return got
    def solve_now(U, R, q, line, energy, along, last, steep, what, ages):
        F = Follow(ch, B.Form1c(cap=True, border=border, pool=pool), s if ages is None else ages, w if ages is None else B.weights(ages), Q1, fail=fail, hidden=hide if 'hidden' in opt else None, sway=SWAY); out = "failed"
        try:
            with guard.solve("plane", Re_tau=Re) as g:
                try: U, R, q, m, ok = F.settle(U, R, q, energy, line, MOST, along=along)
                except OutOfTime: g.failed("out of time"); print("out of time; the solve under way is dropped", flush=True); return None, None, None, None, "clock"
                if ok and m["uncertified"] == 0: g.result(Re_tau=Re, Re_b=float(ch.w @ (ch.phi @ U) / 2 * Re)); out = "solved"
                else: g.failed("did not settle")
        except (NearRow, Incomplete): traceback.print_exc(file=closed); closed.flush(); print("stopped by the guard; state dropped", flush=True); return None, None, None, None, "guard"
        bend = shape(R, last) if last is not None and out == "solved" else 0.0; per = bend / along.ds if along else None
        if along and steep is not None and bend > BEND and per > STEEP * steep: out = "jump"
        g = lambda k, f: format(m[k], f) if k in m else "-"
        print(f"{what} energy {g('energy', '.4f')} stirring {q:+.5f} | {out}{' (' + m['why'] + ')' if m.get('why') else ''} in {m['n'] + 1} evaluations, {F.sums} sums{', step %.4f' % along.ds if along else ''}: rate {g('rate', '.1e')}, mean flow {g('mean', '.0e')} | shape changed {100 * bend:.1f}% | stirring's share of the supply {g('stirred', '.3f')}, largest <uv> {g('share', '.3f')}, lowest average {g('lowest_all', '.0e')} (own {g('lowest', '.0e')}), maps {m.get('maps')}, most cuts {m.get('cuts')}, uncertified {m.get('uncertified')} | {time.time() - T0:.0f} s", flush=True)
        return U, R, q, dict(m, per=per, bend=bend), out
    def forward(a, b, ds, steep, what="state"):
        """one step of length ds from state b, in the direction from a to b"""
        N, S = norm(b["R"]), supply(b["U"], b["R"], b["q"]); dR, dq = b["R"] - a["R"], b["q"] - a["q"]; l = np.sqrt(norm(dR)**2 / N**2 + (dq / S)**2); st = Step(b["R"], b["q"], dR / l, dq / l, ds, N, S)
        return solve(b["U"] + ds / l * (b["U"] - a["U"]), b["R"] + ds / l * dR, b["q"] + ds / l * dq, LINE, along=st, last=b["R"], steep=steep, what=what)
    def length(a, b): N, S = norm(b["R"]), supply(b["U"], b["R"], b["q"]); return float(np.sqrt(norm(b["R"] - a["R"])**2 / N**2 + ((b["q"] - a["q"]) / S)**2))
    def back(a, b, st):
        """the state at q = 0 between two states of opposite q; solved at once. Returns why the run must end, or None"""
        x = a["q"] / (a["q"] - b["q"]); mix = lambda k: a[k] + x * (b[k] - a[k]); U, R, q, m, out = solve(mix("U"), mix("R"), 0.0, END, what="without stirring:")
        if out in OVER: return out
        f = None
        if out == "solved":
            e, (lo, hi) = float(ch.total(R)), sorted((a["m"]["energy"], b["m"]["energy"])); near = shape(R, (a if x < .5 else b)["R"]); inside = lo * .999 <= e <= hi * 1.001 or near < 0.2 and not lo * .999 <= e <= hi * 1.001 and st["eturn"]
            f = dict(keep(m), settled=bool(show(U, R) and inside), near=bool(st["neg"] or beyond(a["m"]) or beyond(b["m"])), between=st["since"])
            if doubled(f, st["returns"]): print("   the same state as an earlier return", flush=True); return "doubled"
            write(dict(U=U, R=R, q=0.0, energy=e), folder / f"{NAME}_return{len(st['returns']) + 1}.one"); print(f"   energy {'between' if inside else 'NOT between'} its neighbours'", flush=True)
        st["returns"].append(f); st["since"] = 0.0; st["neg"] = bool(st["neg"] or f and beyond(f))
    def show(U, R):
        """plan.md's own tenfold lines for a state without stirring, by the bench's own measure"""
        go = Go.Run(ch, B.Form1c(border=border, pool=pool), s, Go.Run.fresh(U, R), Q=hide(ch.total(R))[0] * Q1 if 'hidden' in opt else 0); ev = B.evaluate(ch, go.find.memory, U, R, s); m = go.measure(ev, ch.linear(U), U, R)
        lines = (("rate", m["rate"], 1e-3), ("work against loss", m["budget"], 5e-4), ("own momentum", m["own_momentum"], 5e-4), ("momentum point by point", m["momentum"], 5e-3)); print("plan.md's tenfold lines: " + ", ".join(f"{a} {b:.1e} ({'holds' if b < c else 'MISSES'} {c:g})" for a, b, c in lines) + f"; floor of the last {m['floor']:.1e}", flush=True)
        return all(b < c for _, b, c in lines)
    def late(U, R, s):
        """the memory at its end: survivors over what is there (largest eigenvalue of R^-1/2 G R G^H R^-1/2 at the last age, motions above the border), and the share of the exchange from the last quarter of ages"""
        F = Follow(ch, B.Form1c(cap=True, border=border, pool=pool), s, B.weights(s), Q1); ev, _, _, _ = F.look(U, R, 0.0); h = B.herm; e, V = np.linalg.eigh(R[:, 1:]); top = np.maximum(e[..., -1:], 1e-300); q = np.where(e > border * top, 1 / np.sqrt(np.maximum(e, border * top)), 0)
        def left(G): S = h(V) @ G[:, 1:] @ R[:, 1:] @ h(G[:, 1:]) @ V; return np.linalg.eigvalsh(q[..., None] * S * q[..., None, :])[..., -1].max(0)
        Y = lambda m: sum(ev["w"][j] * (ev["F"][j] + ev["S"][j] @ R) @ h(ev["G"][j]) for j in np.flatnonzero(m)); rate = lambda A: float((ch.mult * np.abs(np.linalg.eigvalsh(A + h(A))).sum((0, -1))).sum()); share = rate(Y(s > .75 * s[-1])) / rate(Y(s >= 0)); k0 = ch.kx[1:] == 0; end = left(ev["G"][-1]); j = int(np.argmin(abs(s - .75 * s[-1]))); before = left(ev["G"][j])
        for name, m in (("kx = 0", k0), ("other waves", ~k0)): i = np.argsort(-end * m)[:3]; print(f"   ages to {s[-1]:.2f}, {name}: survivors over R at the last age, largest {(end * m).max():.1e}, {int((end * m > .01).sum())} of {int(m.sum())} waves above 0.01; largest at (kx, kz) " + ", ".join(f"({ch.kx[a + 1]:.1f}, {ch.kz[a + 1]:.1f}) {end[a]:.1e} (at three quarters of it {before[a]:.1e})" for a in i if m[a]))
        print(f"   share of the exchange from the last quarter of ages {share:.1e}", flush=True); return dict(kx0=float((end * k0).max()), other=float((end * ~k0).max()), share=share)
    def write(st, to):
        with open(to.with_suffix(".new"), "wb") as f: pickle.dump(st, f)
        os.replace(to.with_suffix(".new"), to)
    tagged = lambda st: (st["stage"], len(st["track"]), st["halved"], len(st["returns"]))
    def save(st): write(st, path); pend.update(tag=tagged(st), done=[], i=0); pend["file"].unlink(missing_ok=True)
    one = lambda i: folder / f"{NAME}_{i:03d}.one"; keep = lambda m: {k: m[k] for k in ("energy", "q", "share", "lowest", "lowest_all", "rate", "stirred")}
    def leave(text): print("WORD:", text, flush=True); raise Leave
    try:
        if path.exists(): st = pickle.load(open(path, "rb")); print("resumed at", st["stage"], "with", len(st["track"]), "states", flush=True); got = pickle.load(open(pend["file"], "rb")) if pend["file"].exists() else (None, []); pend.update(tag=tagged(st), done=got[1] if got[0] == tagged(st) else [])
        else:
            U = ch.push(0 * Q1) / (ch.nu * ch.mu); R = B.answer(ch, U, Q1, 0.0); q = START / ch.total(R); st = dict(stage="path", U=U, R=R * q, q=q, track=[], returns=[], ds=float(opt.get("step", STEP)), halved=0, stopped=None, forced=False, steep=None, eturn=False, neg=False, since=0.0, closest=1.0); print("laminar flow and its linear response: lowest average over the largest %.0e" % (np.linalg.eigvalsh(R).min() / np.linalg.eigvalsh(R).max()), flush=True); save(st)
        longest = float(opt.get("step", STEP)); load = lambda i: pickle.load(open(one(i), "rb"))
        while st["stage"] == "path":
            t = st["track"]; n = len(t)
            if n and (t[-1]["energy"] >= TOP or n >= int(opt.get("end", STATES)) or len(st["returns"]) >= 2 and n - st["second"] > AFTER): st["stage"] = "end"; save(st); break
            if "stop" in opt and n >= int(opt["stop"]): print("left on purpose"); raise Leave
            if "fail" in opt and n == int(opt["fail"]) and not st["forced"]: forced["left"] = 1; st["forced"] = True
            if n < 2:
                g = SECOND if n else 1.0; U, R, q, m, out = solve(st["U"], st["R"] * g, st["q"] * g, LINE, energy=START * g)
                if out != "solved": st.update(stage="end", stopped=out if out in OVER else "stopped"); save(st); break
            else:
                U, R, q, m, out = forward(load(n - 2), load(n - 1), st["ds"], st["steep"])
                if out in OVER: st.update(stage="end", stopped=out); save(st); break
                if out != "solved":
                    if st["halved"] == HALVE - 1: st.update(stage="end", stopped="jump" if out == "jump" else "stopped")
                    else: st.update(halved=st["halved"] + 1, ds=st["ds"] / 2)
                    save(st); continue
                st.update(steep=m["per"], ds=min(st["ds"] * LARGER, longest), halved=0)
            new = dict(U=U, R=R, q=q, m=keep(m)); write(new, one(n)); st.update(U=U, R=R, q=q); t.append(keep(m)); n += 1; e = [a["energy"] for a in t[-3:]]; st["eturn"] = n >= 3 and (e[1] - e[0]) * (e[2] - e[1]) < 0
            if n >= 2 and crossed(t[-2], t[-1]):
                why = back(load(n - 2), new, st)
                if why: st.update(stage="end", stopped=why); save(st); break
                if len(st["returns"]) == 2: st["second"] = n - 1
            elif n >= 3 and nears(*t[-3:]):
                a, b = load(n - 3), load(n - 2); far, ds, gone, prior = length(a, b) + length(b, new), length(a, b) / 4, 0.0, None; st["closest"] = min(st["closest"], abs(b["m"]["stirred"])); print("q comes near zero and turns: the stretch again in quarter steps", flush=True); dq = b["q"] - a["q"]; low = dict(U=a["U"] - 1e-3 * (b["U"] - a["U"]), R=a["R"] - 1e-3 * (b["R"] - a["R"]), q=a["q"] - 1e-3 * dq); here = a
                for _ in range(16):
                    U, R, q, m, out = forward(low, here, ds, None, what="   closer")
                    if out in OVER: break
                    if out != "solved": print("   closer look broke off"); st["unsure"] = True; break
                    next_ = dict(U=U, R=R, q=q, m=keep(m)); sides = crossed(dict(q=here["q"]), dict(q=q)); st["closest"] = min(st["closest"], abs(m["stirred"]))
                    why = back(here, next_, st) if sides else None
                    if why: out = why; break
                    note(st, next_["m"])
                    if sides and len(st["returns"]) == 2: st["second"] = n - 1
                    low, here = here, next_; gone += ds
                    if gone >= far: break
                if out in (*OVER, "doubled"): st.update(stage="end", stopped=out); save(st); break
            note(st, new["m"]); save(st)
        t = st["track"]; print("WORD:", word(t, st["returns"], st["stopped"], st["closest"]) + (" | a closer look broke off: 'no return' can't be said" if st.get("unsure") else ""), "| q turns at", [(way, round(t[i]["energy"], 3), round(t[i]["q"], 4)) for i, way in turnings([a["q"] for a in t])], "| energy turns at", [(way, round(t[i]["energy"], 3), round(t[i]["q"], 4)) for i, way in turnings([a["energy"] for a in t])], "| states solved", len(t), "| beyond the line for negative averages", sum(beyond(a) for a in t), "| last energy %.4f, stirring %+.4f" % (t[-1]["energy"], t[-1]["q"]) if t else "", flush=True)
        if "late" in opt:                                                                  # after the word, and moving no line: is a return a solution of the closure, or only of the closure cut at its last age?
            assert st["stage"] == "end" and st["stopped"] not in OVER, "late=1 is for a finished run"; pend.update(tag="late", done=[], i=0); kept = []; first, ratio, last = Go.AGES[opt.get("ages", "plan")]
            for k, f in enumerate(st["returns"]):
                if not f or not f["settled"]: continue
                U0, R0 = (pickle.load(open(folder / f"{NAME}_return{k + 1}.one", "rb"))[x] for x in "UR"); U, R = U0, R0; print(f"return {k + 1} and its last age:", flush=True); kept.append((k + 1, 1, late(U, R, s)))
                for times in (2, 4):
                    long = B.ages(first, ratio, times * last); U, R, q, m, out = solve(U, R, 0.0, END, what=f"   last age times {times}:", ages=long)
                    if out != "solved": print("   " + {"guard": "stopped by the guard: nothing more is solved", "clock": "not finished"}.get(out, "no state found at this last age: the return stands for the shorter one only"), flush=True); break
                    print(f"   energy changes by {100 * (ch.total(R) / ch.total(R0) - 1):+.2f}%, largest <uv> by {100 * (np.abs(ch.stress(R)).max() / np.abs(ch.stress(R0)).max() - 1):+.2f}%, shape by {100 * shape(R, R0):.2f}%", flush=True); kept.append((k + 1, times, late(U, R, long))); write(dict(U=U, R=R), folder / f"{NAME}_return{k + 1}_ages{times}.one")
                if out in OVER: break
            write(kept, folder / (NAME + "_late.one")); pend["file"].unlink(missing_ok=True)
    except Leave: pass
    try: guard.close(dropped="states near a row or refused were dropped")
    except Exception: traceback.print_exc(file=closed); print("the guard's closing text is in the closed file (expected after a stop)")
    if path.exists(): print("state", hashlib.sha256(open(path, "rb").read()).hexdigest()[:16], path.stat().st_size, "bytes")


if __name__ == "__main__":
    if sys.argv[1] == "words": words()
    else:
        o = dict(a.split("=", 1) for a in sys.argv[3:]); Path(sys.argv[2]).mkdir(parents=True, exist_ok=True); NAME = f"{sys.argv[1]}_{float(o.get('border', 1e-6)):g}_{o.get('ages', 'plan')}" + f"_along{float(o.get('step', STEP)):g}"
        with open(Path(sys.argv[2]) / (NAME + "_guard.closed"), "a") as f:
            try: main(f)
            except Exception as x: traceback.print_exc(file=f); print("ended by an error of kind", type(x).__name__, "; its text is in the closed file"); sys.exit(1)
