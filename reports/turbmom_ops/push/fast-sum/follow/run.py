"""The route by following (plan.md beside this file): a stirred channel, mean flow free, settled without the cap, then with it, then the stirring taken down by prescribing the swirls' energy.
usage: run.py <checkout> <A | B1 | first> <folder for states> [border=1e-6] [ages=plan|fine] [from=<state file of net A>]      run.py words      (tests the word program on made-up tracks)
States go to the folder, never into the repository. Printed: energies, stirring, residuals, shares, counts; no friction, profile, bulk velocity or Re_b. A stopped run goes on from its last saved state."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import hashlib, pickle, sys, time
from pathlib import Path
import numpy as np
E0, HALF, TIMES, RATIO, FLOOR, HALVE, LINE, END, MOST = 12.0, 5, 2, 0.85, 0.01, 4, 1e-3, 1e-4, 25   # first energy; how often it is halved when the row guard refuses; how often it may be doubled when the search fails; step in energy; end of the path; halvings; residual on the path, at an end state; rounds a state


def word(track, stopped):
    """track: solved states with the cap, in order: dicts energy, q, share, lowest, lowest_all. stopped: the search failed after its halvings"""
    neg = [t for t in track if t["lowest_all"] < -1e-4 or t["lowest"] < -1e-2]
    tail = ", negative averages at %d of %d states" % (len(neg), len(track)) if neg else ""
    q, e = np.array([t["q"] for t in track]), np.array([t["energy"] for t in track])
    if (q <= 0).any():
        i = int(np.argmax(q <= 0))
        return ("reaches zero with swirls" if track[i]["share"] > 0.1 else "reaches zero with weak swirls") + tail
    i = int(np.argmin(q)) if len(q) else 0
    if len(q) and i >= 3 and len(q) - 1 - i >= 3 and q[-1] > 1.02 * q[i] and (np.diff(q[: i + 1]) < 0).all() and (np.diff(q[i:i + 4]) > 0).all():
        return "turns back" + tail + (", then the search stopped" if stopped else "")
    if stopped or not len(q):
        return "the search stopped" + tail
    if e[-1] <= 1.01 * FLOOR * e[0] and q[-1] < 0.1 * q[0]:
        return "runs into the flow without swirls" + tail
    return "no word" + tail


def words():
    e = 12 * .85 ** np.arange(30); t = lambda q, share=.5, low=0.: [dict(energy=a, q=b, share=share, lowest=low, lowest_all=low * .1) for a, b in zip(e, q)]
    cases = {"runs into the flow without swirls": (t(e / 12), False), "turns back": (t(1 + (np.log(e / 4))**2), False), "reaches zero with swirls": (t(e / 12 - .3)[:9], False), "reaches zero with weak swirls": (t(e / 12 - .3, .05)[:9], False), "the search stopped": (t(1 + (np.log(e / 4))**2)[:8], True),
             "the search stopped, negative averages at 5 of 5 states": (t(e / 12, .5, -.02)[:5], True), "no word": (t(np.full(30, 1.)), False), "turns back, then the search stopped": (t(1 + (np.log(e / 4))**2)[:12], True)}
    for want, (track, stop) in cases.items(): got = word(track, stop); print("ok  " if got == want else "MISS", repr(got), "wanted", repr(want))


def main():
    sys.path[:0] = [os.path.join(sys.argv[1], p) for p in ("src", "tools", "validation")]
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    from b1d_row_guard import Incomplete, NearRow, RowGuard
    from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
    from turbmom.pair_sum_bench import cap_one
    from turbmom.v2_follow import Follow
    K.one = cap_one; pool = ProcessPoolExecutor(4, mp_context=get_context("fork")); list(pool.map(abs, range(8)))
    opt = dict(a.split("=", 1) for a in sys.argv[4:]); net, folder = sys.argv[2], Path(sys.argv[3]); folder.mkdir(parents=True, exist_ok=True); border = float(opt.get("border", 1e-6)); Re = 20. if net == "first" else 150.
    Kx, Kz, box, Nv = Go.SIZES["test" if net == "first" else net]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re, threads=4); s = B.ages(*Go.AGES[opt.get("ages", "plan")]); w = B.weights(s)
    Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1); name = f"{net}_{border:g}_{opt.get('ages', 'plan')}" + ("_from" if "from" in opt else ""); path = folder / (name + ".state"); closed = open(folder / (name + "_guard.closed"), "a"); T0 = time.time()
    guard = RowGuard("follow " + name, log=lambda *a: print(*a, file=closed, flush=True))
    def solve(cap, U, R, q, energy, line):
        F = Follow(ch, B.Form1c(cap=cap, border=border, pool=pool), s, w, Q1)
        with guard.solve("plane", Re_tau=Re) as g:
            U, R, q, m, ok = F.settle(U, R, q, energy, line, MOST)
            try:
                if ok: g.result(Re_tau=Re, Re_b=float(ch.w @ (ch.phi @ U) / 2 * Re))
                else: g.failed("did not settle")
            except Incomplete:                                               # a refusal stands: this state counts for nothing and isn't kept or printed
                g.failed("refused, state dropped"); print("REFUSED by the row guard: state dropped", flush=True); return None, None, None, None, "refused"
        print(f"{'cap   ' if cap else 'no cap'} energy {m['energy']:.4f} stirring {q:+.5f} | {'solved' if ok else 'NOT SOLVED'} in {m['n'] + 1} evaluations, {F.sums} sums: rate {m['rate']:.1e}, mean flow {m['mean']:.0e} | stirring's share of the supply {m['stirred']:.3f}, largest <uv> {m['share']:.3f}, lowest average {m['lowest_all']:.0e} (own {m['lowest']:.0e}), maps {m['maps']}, most cuts {m['cuts']}, uncertified {m['uncertified']} | {time.time() - T0:.0f} s", flush=True)
        return U, R, q, m, ok and m["uncertified"] == 0
    def show(U, R):
        """plan.md's own lines for a state without stirring, by the bench's own measure"""
        go = Go.Run(ch, B.Form1c(border=border, pool=pool), s, Go.Run.fresh(U, R)); ev = B.evaluate(ch, go.find.memory, U, R, s); m = go.measure(ev, ch.linear(U), U, R)
        lines = (("rate", m["rate"], 1e-3), ("work against loss", m["budget"], 5e-4), ("own momentum", m["own_momentum"], 5e-4), ("momentum point by point", m["momentum"], 5e-3)); print("plan.md's tenfold lines: " + ", ".join(f"{a} {b:.1e} ({'holds' if b < c else 'MISSES'} {c:g})" for a, b, c in lines) + f"; floor of the last {m['floor']:.1e}", flush=True)
        return all(b < c for _, b, c in lines)
    def save(st):
        with open(path.with_suffix(".new"), "wb") as f: pickle.dump(st, f)
        os.replace(path.with_suffix(".new"), path)
    if path.exists(): st = pickle.load(open(path, "rb")); print("resumed at", st["stage"], "with", len(st["track"]), "states", flush=True)
    else:
        if "from" in opt:
            a = pickle.load(open(opt["from"], "rb")); Ka, Kb, bx, Na = Go.SIZES["test" if net == "first" else "A"]; old = B.Channel(B.Even(Ka, Kb, np.pi * bx, np.pi / 2 * bx), Na, 1 / Re, threads=4); U, R = Go.carry(old, ch, a["U"], a["R"]) if old.nw != ch.nw or old.n != ch.n else (a["U"], a["R"])
            st = dict(stage="cap", U=U, R=R, q=a["q"], energy=float(ch.total(R)), track=[], ratio=RATIO, tries=0)
        else: U, R = Go.start(ch, E0 / 2); st = dict(stage="no cap", U=U, R=R * 2, q=float(ch.total(ch.visc @ R)) * 4, energy=E0, track=[], ratio=RATIO, tries=0)
        save(st)
    if st["stage"] == "no cap":
        while True:
            U, R, q, m, ok = solve(False, st["U"], st["R"], st["q"], st["energy"], LINE)
            if ok == "refused":                                              # the rule of plan.md: half the energy, from the made-up start
                if st.get("refused", 0) == HALF: print("WORD: refused by the row guard; nothing followed"); guard.close(); return
                st.update(refused=st.get("refused", 0) + 1, energy=st["energy"] / 2, R=st["R"] / 2, q=st["q"] / 2); save(st); continue
            if ok: st.update(U=U, R=R, q=q, stage="cap"); save(st); break
            if st["tries"] == TIMES: print("WORD: no stirred state without the cap; nothing followed"); guard.close(); return
            st.update(tries=st["tries"] + 1, energy=2 * st["energy"], R=st["R"] * 2, q=st["q"] * 2); save(st)
    keep = lambda m: {k: m[k] for k in ("energy", "q", "share", "lowest", "lowest_all", "rate", "stirred")}
    if st["stage"] == "cap":
        U, R, q, m, ok = solve(True, st["U"], st["R"], st["q"], st["energy"], LINE)
        if ok == "refused": print("WORD: refused by the row guard with the cap on; Ada decides"); guard.close(); return
        if not ok: print("WORD: no stirred state with the cap from the one without; nothing followed"); guard.close(); return
        st.update(U=U, R=R, q=q, track=[keep(m)], stage="path", halved=0); save(st)
    while st["stage"] == "path":
        t = st["track"]
        if t[-1]["q"] <= 0 or t[-1]["energy"] <= 1.01 * FLOOR * t[0]["energy"]: st["stage"] = "end"; save(st); break
        r = RATIO ** (0.5 ** st["halved"]); U, R, q, m, ok = solve(True, st["U"], st["R"] * r, st["q"] * r, t[-1]["energy"] * r, LINE)
        if ok == "refused": st.update(stage="end", stopped=True); print("the path ends at a refusal"); save(st); break
        if ok: st.update(before=(st["U"], st["R"], st["q"]), U=U, R=R, q=q, halved=max(st["halved"] - 1, 0)); t.append(keep(m))
        elif st["halved"] == HALVE: st.update(stage="end", stopped=True)
        else: st["halved"] += 1
        save(st)
    print("WORD of the path:", word(st["track"], st.get("stopped", False)), flush=True)
    if st["track"][-1]["q"] <= 0:
        U, R, q, m, ok = solve(True, *st["before"][:2], 0.0, None, END)
        if ok == "refused": print("without stirring: refused by the row guard; Ada decides")
        else:
            good = show(U, R); neg = m["lowest_all"] < -1e-4 or m["lowest"] < -1e-2
            print("without stirring, from the last state before zero:", ("settled" + (" but negative" if neg else "")) if ok and good else "NOT settled", flush=True); st.update(final=(U, R), stage="final"); save(st)
    guard.close(); print("state", hashlib.sha256(open(path, "rb").read()).hexdigest()[:16], path.stat().st_size, "bytes")
if __name__ == "__main__": words() if sys.argv[1] == "words" else main()
