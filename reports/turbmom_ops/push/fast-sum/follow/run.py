"""The route by following (plan.md beside this file, conditions of judge/push_follow_gate.md): a stirred channel, mean flow free, settled without the cap, then with it, then the stirring taken down by prescribing the swirls' energy.
usage: run.py <A | B1 | first> <folder for states> [border=1e-6] [ages=plan|fine] [from=<..._first.state of net A>]
       run.py words                         the word program on made-up tracks
       tests, net "first" only: hand=<x>    a constant stirring x hidden beside q, so that q crosses zero;  fail=<n>  the n-th state of the path fails once by force;  stop=<n>  leave after n states of the path
States go to the folder, never into the repository. Printed: energies, stirring, residuals, shares, counts; no friction, profile, bulk velocity or Re_b; the guard's text and tracebacks go to a closed file. A stopped run goes on from its last saved state."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import hashlib, pickle, subprocess, sys, time, traceback
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; FILES = ["src/turbmom/" + f for f in ("v2_bench.py", "v2_bench_cap.py", "v2_bench_run.py", "v2_plane.py", "v2_follow.py", "cap_newton.py", "pair_sum_bench.py", "pair_sum.py")] + ["tools/b1d_row_guard.py", str(Path(__file__).resolve().relative_to(ROOT))]
E0, HALF, TIMES, RATIO, FLOOR, HALVE, LINE, END, MOST, JUMP = 12.0, 5, 2, 0.85, 0.01, 4, 1e-3, 1e-4, 25, 0.2   # first energy; halvings after "no such flow"; doublings after a failed search; step in energy; end of the path; halvings of a step; residual on the path, at an end state; rounds a state; largest change of a step


def beyond(t): return t["lowest_all"] < -1e-4 or t["lowest"] < -1e-2                   # plan.md's line for negative averages


def turning(track):
    """first state i of a turning back, or None (condition 1)"""
    q = [t["q"] for t in track]; n = next((i for i, a in enumerate(q) if a <= 0), len(q))
    for i in range(3, n - 3):
        if q[i] == min(q[: i + 1]) and q[i - 3] > q[i - 2] > q[i - 1] > q[i] < q[i + 1] < q[i + 2] < q[i + 3] and max(q[i + 1 : n]) > 1.02 * q[i] and track[i]["stirred"] >= 0.02: return i
    return None


def word(track, stopped=None, five=None, confirmed=True):
    """track: solved states with the cap, in order. stopped: None, 'stopped', 'jump', 'refused' or 'near a row'. five: step 5's outcome or None. confirmed: the states around a turning back still show it at 1e-4"""
    ext = lambda some: " (of the program's extension, not form 1c: negative averages)" if any(beyond(t) for t in some) else ""; said = []; i = turning(track); q = [t["q"] for t in track]
    if i is not None: said.append("turns back" + ext(track[i - 3 : i + 4]) if confirmed else "a turning back not confirmed at 1e-4")
    if q and q[-1] <= 0:
        near = [t["energy"] for t in track[-2:]]
        if five and five["settled"] and all(abs(five["energy"] / e - 1) < 0.2 for e in near): said.append(("reaches zero with swirls" if five["share"] > 0.1 else "reaches zero with weak swirls") + ext(track[-2:] + [five]))
        else: said.append("no answer at zero")
    if stopped: said.append({"stopped": "the search stopped", "jump": "the search stopped, at a jump", "refused": "refused by the row guard", "near a row": "stopped by the row guard, near a row"}[stopped])
    if said: return ", then ".join(said)
    if q and track[-1]["energy"] <= 1.01 * FLOOR * track[0]["energy"] and q[-1] < 0.1 * q[0]: return "runs into the flow without swirls"
    return "no word"


def words():
    def path(f, e0, r, stirred=None): e = e0 * r ** np.arange(int(np.ceil(np.log(FLOOR) / np.log(r))) + 1); return [dict(energy=a, q=f(a), share=.5, lowest=0., lowest_all=0., stirred=.5 if stirred is None else stirred) for a in e]
    def cut(t): n = next((i for i, a in enumerate(t) if a["q"] <= 0), len(t) - 1); return t[: n + 1]
    print("the judge's tracks, q = E (1 + 0.15 E - d exp(-(ln(E/3)/0.5)^2)); first energies 6, 12, 24, steps 0.85, 0.92")
    for d in (.5, .7, .9, 1.1, 1.3, 1.42, 1.5):
        f = lambda E: E * (1 + .15 * E - d * np.exp(-(np.log(E / 3) / .5)**2)); fine = f(np.geomspace(24, .06, 4000)); dips = (np.diff(np.sign(np.diff(fine))) > 0).any(); got = []
        for e0 in (6., 12., 24.):
            for r in (.85, .92): t = cut(path(f, e0, r)); got.append(word(t, None, dict(settled=True, energy=t[-1]["energy"], share=.5, lowest=0., lowest_all=0.) if t[-1]["q"] <= 0 else None))
        print(f"   d {d}: the curve {'crosses zero' if fine.min() <= 0 else 'has a dip' if dips else 'only falls'}: " + ("one word: " + got[0] if len(set(got)) == 1 else "DEPENDS ON THE STEP: " + "; ".join(got)))
    t = lambda q, share=.5, low=0., st=.5: [dict(energy=a, q=b, share=share, lowest=low, lowest_all=low * .1, stirred=st) for a, b in zip(12 * .85 ** np.arange(30), q)]; e = 12 * .85 ** np.arange(30); bowl = 1 + np.log(e / 4)**2; five = lambda E, ok=True, share=.5, low=0.: dict(settled=ok, energy=E, share=share, lowest=low, lowest_all=low * .1); X = " (of the program's extension, not form 1c: negative averages)"; z = t(e / 12 - .3)[:9]
    for want, a in (("runs into the flow without swirls", (t(e / 12),)), ("turns back", (t(bowl),)), ("turns back" + X, (t(bowl, low=-.02),)), ("no word", (t(bowl, st=.01),)), ("a turning back not confirmed at 1e-4", (t(bowl), None, None, False)), ("reaches zero with swirls", (z, None, five(z[-1]["energy"]))), ("reaches zero with weak swirls", (z, None, five(z[-1]["energy"], share=.05))),
                    ("reaches zero with swirls" + X, (z, None, five(z[-1]["energy"], low=-.02))), ("no answer at zero", (z, None, five(z[-1]["energy"], False))), ("no answer at zero", (z, None, five(2 * z[-1]["energy"]))), ("the search stopped", (t(bowl)[:8], "stopped")), ("the search stopped, at a jump", (t(e / 12)[:8], "jump")), ("turns back, then the search stopped", (t(bowl)[:12], "stopped")), ("no word", (t(np.ones(30)),)), ("stopped by the row guard, near a row", ([], "near a row"))):
        got = word(*a); print("ok  " if got == want else "MISS", repr(got), "" if got == want else "wanted " + repr(want))


class Leave(Exception): pass


def main(closed):
    sys.path[:0] = [str(ROOT / p) for p in ("src", "tools", "validation")]
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    from b1d_row_guard import Incomplete, NearRow, RowGuard
    from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
    from turbmom.pair_sum_bench import cap_one
    from turbmom.v2_follow import Follow
    K.one = cap_one; pool = ProcessPoolExecutor(4, mp_context=get_context("fork")); list(pool.map(abs, range(8))); T0 = time.time()
    opt = dict(a.split("=", 1) for a in sys.argv[3:]); net, folder = sys.argv[1], Path(sys.argv[2]); border = float(opt.get("border", 1e-6)); Re = 20. if net == "first" else 150.; assert net == "first" or not set(opt) & {"hand", "fail", "stop"}, "test options are for the first user only"
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout.strip(); print("commit", git("rev-parse", "--short=8", "HEAD"), "| program files", "as committed" if not git("status", "--porcelain", "--", *FILES) else "CHANGED SINCE THE COMMIT", "| sha256 of all", hashlib.sha256(b"".join((ROOT / f).read_bytes() for f in FILES)).hexdigest()[:16], "|", " ".join(sys.argv[1:2] + sys.argv[3:]), flush=True)
    Kx, Kz, box, Nv = Go.SIZES["test" if net == "first" else net]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re, threads=4); s = B.ages(*Go.AGES[opt.get("ages", "plan")]); w = B.weights(s)
    Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1); Q0 = float(opt.get("hand", 0)) * Q1; path = folder / (NAME + ".state")
    guard = RowGuard("follow " + NAME, log=lambda *a: print(*a, file=closed, flush=True)); norm = lambda A: np.sqrt((ch.mult * (abs(A)**2).sum((0, -1, -2))).sum()); forced = {"left": 0}
    def fail():
        if forced["left"]: forced["left"] = 0; raise np.linalg.LinAlgError("forced")
    def solve(cap, U, R, q, energy, line, last=None):
        """returns the state, its measure and one word: solved, failed, jump, refused or near a row"""
        F = Follow(ch, B.Form1c(cap=cap, border=border, pool=pool), s, w, Q1, Q0=Q0, fail=fail); out = "failed"
        try:
            with guard.solve("plane", Re_tau=Re) as g:
                try:
                    U, R, q, m, ok = F.settle(U, R, q, energy, line, MOST)
                    if ok and m["uncertified"] == 0: g.result(Re_tau=Re, Re_b=float(ch.w @ (ch.phi @ U) / 2 * Re)); out = "solved"
                    else: g.failed("did not settle")
                except Incomplete: g.failed("no such flow, state dropped"); out = "refused"
        except NearRow: out = "near a row"
        if out in ("refused", "near a row"): traceback.print_exc(file=closed); closed.flush(); print({"refused": "ROW GUARD: no such flow; state dropped", "near a row": "ROW GUARD: near a row; state dropped"}[out], flush=True); return None, None, None, None, out
        moved = norm(R - last) / norm(R) if last is not None and out == "solved" else 0.0
        if moved > JUMP: out = "jump"
        g = lambda k, f: format(m[k], f) if k in m else "-"
        print(f"{'cap   ' if cap else 'no cap'} energy {g('energy', '.4f')} stirring {q:+.5f} | {out}{' (' + m['why'] + ')' if m.get('why') else ''} in {m['n'] + 1} evaluations, {F.sums} sums: rate {g('rate', '.1e')}, mean flow {g('mean', '.0e')} | shape moved {100 * moved:.1f}% | stirring's share of the supply {g('stirred', '.3f')}, largest <uv> {g('share', '.3f')}, lowest average {g('lowest_all', '.0e')} (own {g('lowest', '.0e')}), maps {m.get('maps')}, most cuts {m.get('cuts')}, uncertified {m.get('uncertified')} | {time.time() - T0:.0f} s", flush=True)
        return U, R, q, m, out
    def show(U, R):
        """plan.md's own tenfold lines for a state without stirring, by the bench's own measure"""
        go = Go.Run(ch, B.Form1c(border=border, pool=pool), s, Go.Run.fresh(U, R), Q=Q0); ev = B.evaluate(ch, go.find.memory, U, R, s); m = go.measure(ev, ch.linear(U), U, R)
        lines = (("rate", m["rate"], 1e-3), ("work against loss", m["budget"], 5e-4), ("own momentum", m["own_momentum"], 5e-4), ("momentum point by point", m["momentum"], 5e-3)); print("plan.md's tenfold lines: " + ", ".join(f"{a} {b:.1e} ({'holds' if b < c else 'MISSES'} {c:g})" for a, b, c in lines) + f"; floor of the last {m['floor']:.1e}", flush=True)
        return all(b < c for _, b, c in lines)
    def write(st, to):
        with open(to.with_suffix(".new"), "wb") as f: pickle.dump(st, f)
        os.replace(to.with_suffix(".new"), to)
    save = lambda st: write(st, path); one = lambda i: folder / f"{NAME}_{i:03d}.one"; keep = lambda m: {k: m[k] for k in ("energy", "q", "share", "lowest", "lowest_all", "rate", "stirred")}
    def leave(text): print("WORD:", text, flush=True); raise Leave
    try:
        if path.exists(): st = pickle.load(open(path, "rb")); print("resumed at", st["stage"], "with", len(st["track"]), "states", flush=True)
        else:
            if "from" in opt:
                a = pickle.load(open(opt["from"], "rb")); assert a.get("kind") == "first", "a repeat starts from the state kept at the first energy"; Ka, Kb, bx, Na = Go.SIZES["test" if net == "first" else "A"]; old = B.Channel(B.Even(Ka, Kb, np.pi * bx, np.pi / 2 * bx), Na, 1 / Re, threads=4); U, R = Go.carry(old, ch, a["U"], a["R"]) if old.nw != ch.nw or old.n != ch.n else (a["U"], a["R"])
                print("starts from", hashlib.sha256(open(opt["from"], "rb").read()).hexdigest()[:16]); st = dict(stage="cap", U=U, R=R * a["energy"] / ch.total(R), q=a["q"], energy=a["energy"], track=[], refused=0, tries=0)
            else: U, R = Go.start(ch, E0 / 2); st = dict(stage="no cap", U=U, R=R * 2, q=float(ch.total(ch.visc @ R)) * 4, energy=E0, track=[], refused=0, tries=0)
            save(st)
        while st["stage"] == "no cap":
            U, R, q, m, out = solve(False, st["U"], st["R"], st["q"], st["energy"], LINE)
            if out == "near a row": leave("stopped by the row guard, near a row; Ada decides")
            elif out == "refused":
                if st["refused"] == HALF: leave("refused by the row guard; nothing followed")
                st.update(refused=st["refused"] + 1, energy=st["energy"] / 2, R=st["R"] / 2, q=st["q"] / 2)
            elif out == "solved": st.update(U=U, R=R, q=q, stage="cap")
            elif st["refused"] or st["tries"] == TIMES: leave("no stirred state without the cap; nothing followed")
            else: st.update(tries=st["tries"] + 1, energy=2 * st["energy"], R=st["R"] * 2, q=st["q"] * 2)
            save(st)
        if st["stage"] == "cap":
            U, R, q, m, out = solve(True, st["U"], st["R"], st["q"], st["energy"], LINE)
            if out in ("near a row", "refused"): leave("stopped by the row guard; Ada decides")
            if out != "solved": leave("no stirred state with the cap; nothing followed")
            first = folder / (NAME + "_first.state"); write(dict(kind="first", U=U, R=R, q=q, energy=st["energy"]), first); print("first state with the cap kept:", hashlib.sha256(open(first, "rb").read()).hexdigest()[:16], flush=True)
            write(dict(U=U, R=R, q=q, energy=st["energy"]), one(0)); st.update(U=U, R=R, q=q, track=[keep(m)], stage="path", halved=0, stopped=None, forced=False); save(st)
        while st["stage"] == "path":
            t = st["track"]
            if t[-1]["q"] <= 0 or t[-1]["energy"] <= 1.01 * FLOOR * t[0]["energy"]: st["stage"] = "turn"; save(st); break
            if "stop" in opt and len(t) >= int(opt["stop"]): print("left on purpose"); raise Leave
            if "fail" in opt and len(t) == int(opt["fail"]) and not st["forced"]: forced["left"] = 1; st["forced"] = True
            r = RATIO ** (0.5 ** st["halved"]); U, R, q, m, out = solve(True, st["U"], st["R"] * r, st["q"] * r, t[-1]["energy"] * r, LINE, last=st["R"] * r)
            if out == "solved": write(dict(U=U, R=R, q=q, energy=t[-1]["energy"] * r), one(len(t))); st.update(U=U, R=R, q=q, halved=max(st["halved"] - 1, 0)); t.append(keep(m))
            elif out in ("refused", "near a row"): st.update(stage="turn", stopped=out)
            elif st["halved"] == HALVE: st.update(stage="turn", stopped="jump" if out == "jump" else "stopped")
            else: st["halved"] += 1
            save(st)
        if st["stage"] == "turn":
            i = turning(st["track"]); st["confirmed"] = True
            if i is not None and st["stopped"] != "near a row":
                print("a turning back at state", i, "; states", i - 3, "to", i + 3, "again to 1e-4"); t = [dict(a) for a in st["track"]]
                for j in range(i - 3, i + 4):
                    a = pickle.load(open(one(j), "rb")); U, R, q, m, out = solve(True, a["U"], a["R"], a["q"], a["energy"], END)
                    if out != "solved": st["confirmed"] = False; break
                    t[j] = keep(m)
                if st["confirmed"]: st["confirmed"] = turning(t) is not None and abs(turning(t) - i) <= 1; st["track"] = t
            st["stage"] = "zero"; save(st)
        if st["stage"] == "zero":
            st["five"] = None
            if st["track"][-1]["q"] <= 0:
                a = pickle.load(open(one(len(st["track"]) - 2), "rb")); U, R, q, m, out = solve(True, a["U"], a["R"], 0.0, None, END)
                if out in ("refused", "near a row"): st["stopped"] = out
                elif out == "solved": good = show(U, R); st["five"] = dict(keep(m), settled=good); st["final"] = (U, R)
                else: st["five"] = dict(settled=False)
            st["stage"] = "end"; save(st)
        print("WORD:", word(st["track"], st["stopped"], st["five"], st["confirmed"]), "| states solved", len(st["track"]), "| beyond the line for negative averages", sum(beyond(t) for t in st["track"]), flush=True)
    except Leave: pass
    try: guard.close(dropped="states near a row or refused were dropped")
    except Exception: traceback.print_exc(file=closed); print("the guard's closing complained; its text is in the closed file")
    if path.exists(): print("state", hashlib.sha256(open(path, "rb").read()).hexdigest()[:16], path.stat().st_size, "bytes")


if __name__ == "__main__":
    if sys.argv[1] == "words": words()
    else:
        o = dict(a.split("=", 1) for a in sys.argv[3:]); Path(sys.argv[2]).mkdir(parents=True, exist_ok=True); NAME = f"{sys.argv[1]}_{float(o.get('border', 1e-6)):g}_{o.get('ages', 'plan')}" + ("_repeat" if "from" in o else "")
        with open(Path(sys.argv[2]) / (NAME + "_guard.closed"), "a") as f:
            try: main(f)
            except Exception as x: traceback.print_exc(file=f); print("ended by an error of kind", type(x).__name__, "; its text is in the closed file"); sys.exit(1)
