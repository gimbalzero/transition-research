"""The way up (amendment.md beside this file): from laminar flow and its exact linear response to a weak stirring, the swirls' energy is raised step by step, cap on from the first state, stirring solved for.
usage: up.py <A | B1 | first> <folder for states> [border=1e-6] [ages=plan|fine] [factor=1.3]
       up.py words                       the word program on made-up tracks
       tests, net "first" only: hidden=S  a stirring c(E) hidden beside q, so that the curve q(E) is S-shaped and known;  fail=<n>  the n-th state fails once by force;  stop=<n>  leave after n states
States go to the folder, never into the repository. Printed: energies, stirring, residuals, shares, counts; no friction, profile, bulk velocity or Re_b; the guard's text and tracebacks go to a closed file. A stopped run goes on from its last saved state."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import hashlib, pickle, subprocess, sys, time, traceback
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; FILES = ["src/turbmom/" + f for f in ("v2_bench.py", "v2_bench_cap.py", "v2_bench_run.py", "v2_plane.py", "v2_follow.py", "cap_newton.py", "pair_sum_bench.py", "pair_sum.py")] + ["tools/b1d_row_guard.py", str(Path(__file__).resolve().relative_to(ROOT))]
START, TOP, FACTOR, HALVE, LINE, END, MOST, JUMP, SWAY, AFTER = 0.01, 24.0, 1.3, 4, 1e-3, 1e-4, 25, 0.2, 0.3, 3   # first and last energy; step in energy; halvings of a step; residual on the path, at a state without stirring; rounds a state; largest change of a step in shape, of a round in the mean flow; states wanted after the second return


def beyond(t): return t["lowest_all"] < -1e-4 or t["lowest"] < -1e-2                   # plan.md's line for negative averages


def turnings(q, stirred=None):
    """places where q turns: [(i, 'largest' | 'smallest')], three states falling and three rising beside each"""
    out = []
    for i in range(3, len(q) - 3):
        d = np.diff(q[i - 3 : i + 4])
        if (d[:3] > 0).all() and (d[3:] < 0).all(): out.append((i, "largest"))
        if (d[:3] < 0).all() and (d[3:] > 0).all(): out.append((i, "smallest"))
    return out


def returns(q):
    """first states beyond zero: [(i, 'falling' | 'rising')]"""
    return [(i, "falling" if q[i] <= 0 else "rising") for i in range(1, len(q)) if (q[i] <= 0) != (q[i - 1] <= 0)]


def word(track, stopped=None, fives=()):
    """track: solved states, energy rising. fives: for each return to zero, in order, the state solved without stirring, or None"""
    ext = lambda some: " (of the program's extension, not form 1c: negative averages)" if any(beyond(t) for t in some) else ""; q = [t["q"] for t in track]; said = []
    for k, (i, way) in enumerate(returns(q)):
        near, five = track[i - 1 : i + 1], fives[k] if k < len(fives) else None; name = "return %d to zero stirring, q %s" % (k + 1, way)
        if not five or not five["settled"] or not all(abs(five["energy"] / t["energy"] - 1) < 0.35 for t in near): said.append(name + ": no answer there"); continue
        kind = ("a state between laminar flow and any stronger one, not turbulence" if way == "falling" else "a stronger state") + (", largest <uv> below 10%" if five["share"] <= 0.1 else "")
        said.append("%s: %s, at energy %.3g%s" % (name, kind, five["energy"], ext(near + [five])))
    if not said: said.append("no return to zero stirring up to energy %.3g" % track[-1]["energy"] if track else "nothing solved")
    if stopped: said.append({"stopped": "the search stopped", "jump": "the search stopped, at a jump", "refused": "refused by the row guard", "near a row": "stopped by the row guard, near a row"}[stopped])
    return "; ".join(said)


def words():
    e = .01 * 1.3 ** np.arange(31); t = lambda f, low=0., share=.5, n=None: [dict(energy=a, q=f(a), share=share, lowest=low, lowest_all=low * .1, stirred=.5) for a in e][:n]; S = lambda a: a * (5 - 7 * np.exp(-(np.log(a / 1.5) / .6)**2)); up = lambda a: 3 * a; bump = lambda a: a * (5 - 4 * np.exp(-(np.log(a / 1.5) / .6)**2)); five = lambda E, ok=True, share=.5, low=0.: dict(settled=ok, energy=E, share=share, lowest=low, lowest_all=low * .1)
    from scipy.optimize import brentq
    a, b = brentq(S, .5, 1.5), brentq(S, 1.5, 6); X = " (of the program's extension, not form 1c: negative averages)"; one = "return 1 to zero stirring, q falling: "; two = "return 2 to zero stirring, q rising: "; weak = "a state between laminar flow and any stronger one, not turbulence"
    for want, got in ((one + weak + ", at energy %.3g; " % a + two + "a stronger state, at energy %.3g" % b, word(t(S), None, [five(a), five(b)])), (one + weak + ", at energy %.3g" % a + X + "; " + two + "a stronger state, at energy %.3g" % b, word([dict(q, lowest=-.05 if .8 < q["energy"] < 1.5 else 0.) for q in t(S)], None, [five(a), five(b)])), (one + "no answer there; " + two + "a stronger state, at energy %.3g" % b, word(t(S), None, [None, five(b)])), (one + "no answer there; the search stopped", word(t(S, n=19), "stopped", [five(9.)])),
                      ("no return to zero stirring up to energy 26.2", word(t(up))), ("no return to zero stirring up to energy 26.2", word(t(bump))), ("no return to zero stirring up to energy %.3g; stopped by the row guard, near a row" % e[6], word(t(up, n=7), "near a row")), ([(int(np.argmax(np.where(e < 1.2, bump(e), 0))), "largest"), (int(np.argmin(np.where(e > .7, bump(e), 99))), "smallest")], turnings([bump(x) for x in e])), ([], turnings([up(x) for x in e]))):
        print("ok  " if got == want else "MISS", got if isinstance(got, str) else ("turnings", got), "" if got == want else "| wanted " + str(want))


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
    A_, C_, W_ = 6.5, 1.5, 0.5; bump = lambda e: A_ * e * np.exp(-(np.log(max(e, 1e-12) / C_) / W_)**2); hide = lambda e: (bump(e), bump(e) / max(e, 1e-12) * (1 - 2 * np.log(max(e, 1e-12) / C_) / W_**2))
    opt = dict(a.split("=", 1) for a in sys.argv[3:]); net, folder = sys.argv[1], Path(sys.argv[2]); border = float(opt.get("border", 1e-6)); Re = 20. if net == "first" else 150.; assert net == "first" or not set(opt) & {"hidden", "fail", "stop"}, "test options are for the first user only"
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout.strip(); print("commit", git("rev-parse", "--short=8", "HEAD"), "| program files", "as committed" if not git("status", "--porcelain", "--", *FILES) else "CHANGED SINCE THE COMMIT", "| sha256 of all", hashlib.sha256(b"".join((ROOT / f).read_bytes() for f in FILES)).hexdigest()[:16], "|", " ".join(sys.argv[1:2] + sys.argv[3:]), flush=True)
    Kx, Kz, box, Nv = Go.SIZES["test" if net == "first" else net]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re, threads=4); s = B.ages(*Go.AGES[opt.get("ages", "plan")]); w = B.weights(s)
    Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1); path = folder / (NAME + ".state")
    guard = RowGuard("follow " + NAME, log=lambda *a: print(*a, file=closed, flush=True)); norm = lambda A: np.sqrt((ch.mult * (abs(A)**2).sum((0, -1, -2))).sum()); forced = {"left": 0}
    def fail():
        if forced["left"]: forced["left"] = 0; raise np.linalg.LinAlgError("forced")
    def solve(cap, U, R, q, energy, line, last=None):
        """returns the state, its measure and one word: solved, failed, jump, refused or near a row"""
        F = Follow(ch, B.Form1c(cap=cap, border=border, pool=pool), s, w, Q1, fail=fail, hidden=hide if 'hidden' in opt else None, sway=SWAY); out = "failed"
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
        go = Go.Run(ch, B.Form1c(border=border, pool=pool), s, Go.Run.fresh(U, R), Q=hide(ch.total(R))[0] * Q1 if 'hidden' in opt else 0); ev = B.evaluate(ch, go.find.memory, U, R, s); m = go.measure(ev, ch.linear(U), U, R)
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
            U = ch.push(0 * Q1) / (ch.nu * ch.mu); R = B.answer(ch, U, Q1, 0.0); q = START / ch.total(R); st = dict(stage="path", U=U, R=R * q, q=q, track=[], halved=0, stopped=None, forced=False); print("laminar flow and its linear response: lowest average over the largest %.0e" % (np.linalg.eigvalsh(R).min() / np.linalg.eigvalsh(R).max()), flush=True); save(st)
        factor = float(opt.get("factor", FACTOR))
        while st["stage"] == "path":
            t = st["track"]; back = returns([a["q"] for a in t])
            if t and (t[-1]["energy"] >= TOP or len(back) >= 2 and len(t) - back[1][0] > AFTER): st["stage"] = "zero"; save(st); break
            if "stop" in opt and len(t) >= int(opt["stop"]): print("left on purpose"); raise Leave
            if "fail" in opt and len(t) == int(opt["fail"]) and not st["forced"]: forced["left"] = 1; st["forced"] = True
            r = factor ** (0.5 ** st["halved"]) if t else 1.0; e = t[-1]["energy"] * r if t else START; g = r
            if len(t) >= 2: x = np.log([a["energy"] for a in t[-2:]]); g = (t[-1]["q"] + (t[-1]["q"] - t[-2]["q"]) / (x[1] - x[0]) * np.log(r)) / t[-1]["q"] if t[-1]["q"] else r
            U, R, q, m, out = solve(True, st["U"], st["R"] * r, st["q"] * g, e, LINE, last=st["R"] * r if t else None)
            if out == "solved": write(dict(U=U, R=R, q=q, energy=e), one(len(t))); st.update(U=U, R=R, q=q, halved=max(st["halved"] - 1, 0)); t.append(keep(m))
            elif out in ("refused", "near a row"): st.update(stage="zero", stopped=out)
            elif st["halved"] == HALVE: st.update(stage="zero", stopped="jump" if out == "jump" else "stopped")
            else: st["halved"] += 1
            save(st)
        if st["stage"] == "zero":
            st["fives"] = []; q_ = [a["q"] for a in st["track"]]
            for i, way in returns(q_):
                j = i if abs(q_[i]) < abs(q_[i - 1]) else i - 1; a = pickle.load(open(one(j), "rb")); print("without stirring, from state", j, flush=True); U, R, q, m, out = solve(True, a["U"], a["R"], 0.0, None, END)
                if out in ("refused", "near a row"): st["stopped"] = out; st["fives"].append(None); break
                st["fives"].append(dict(keep(m), settled=show(U, R)) if out == "solved" else None)
                if out == "solved": write(dict(U=U, R=R, q=0.0, energy=float(ch.total(R))), folder / f"{NAME}_zero{len(st['fives'])}.one")
            st["stage"] = "end"; save(st)
        print("WORD:", word(st["track"], st["stopped"], st["fives"]), "| q turns at", [(way, round(st["track"][i]["energy"], 3), round(st["track"][i]["q"], 4)) for i, way in turnings([a["q"] for a in st["track"]])], "| states solved", len(st["track"]), "| beyond the line for negative averages", sum(beyond(t) for t in st["track"]), flush=True)
    except Leave: pass
    try: guard.close(dropped="states near a row or refused were dropped")
    except Exception: traceback.print_exc(file=closed); print("the guard's closing complained; its text is in the closed file")
    if path.exists(): print("state", hashlib.sha256(open(path, "rb").read()).hexdigest()[:16], path.stat().st_size, "bytes")


if __name__ == "__main__":
    if sys.argv[1] == "words": words()
    else:
        o = dict(a.split("=", 1) for a in sys.argv[3:]); Path(sys.argv[2]).mkdir(parents=True, exist_ok=True); NAME = f"{sys.argv[1]}_{float(o.get('border', 1e-6)):g}_{o.get('ages', 'plan')}" + f"_up{float(o.get('factor', FACTOR)):g}"
        with open(Path(sys.argv[2]) / (NAME + "_guard.closed"), "a") as f:
            try: main(f)
            except Exception as x: traceback.print_exc(file=f); print("ended by an error of kind", type(x).__name__, "; its text is in the closed file"); sys.exit(1)
