"""Removal runs that blow up, or make or lose energy: the judge's B1 to B5 (blowup.md).
python blowup.py all OUTDIR        the ten removals: energy check, then the test of every case in the plan's order, then the long runs; goes on where it stopped
python blowup.py energy OUTDIR A|B marked|controls     the same energy check for other finished runs (told, changes no word)
python blowup.py --selftest        rules on made-up tables, and the true flow for 2 units
Prints how long a run lived and the energy not accounted for, never a flow number.  A unit is 33 samples 0.03 apart, as in the plan's runs on grid A."""
import json, os, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import run_switch as r
from switch_channel import Channel, cheb
SET = dict(frozen=(0.003, 73), half=(0.0015, 73), quarter=(0.00075, 73), heights=(0.003, 97), both=(0.0015, 97)); ORDER = ("heights", "half", "both", "quarter")
START = r.HERE / "second_start_A.npz"; LIFE, UNIT, LINE = 24, 33, 0.01; KEYS = ("phi", "v", "g", "U", "W"); say = lambda *a: print(time.strftime("%H:%M", time.gmtime()), *a, flush=True)


def channel(grid, name, dt, N):
    w, dead, o = {**r.marked(), **r.controls(), **r.removals()}[name]; g = r.GRID[grid]; L = o.get("long", 1)
    c = Channel(r.RE, r.LX * L, r.LZ, g["Kx"] * L, g["Kz"], N, dt, shift=9.0, real="float", edges=o.get("edges", (140.0, 70.0, 35.0))); c.weights(w, dead); return c


def start(c, z):
    """the state in file z, as the same polynomials on c's heights."""
    s = [z[k] for k in KEYS]; n = len(s[3]) - 1
    if c.N == n + 1: c.set(s); return
    t0, t = np.arccos(np.clip(cheb(n + 1)[0], -1, 1)), np.arccos(np.clip(c.y, -1, 1)); C = lambda t: np.cos(np.outer(t, np.arange(n + 1))); M = C(t) @ np.linalg.inv(C(t0))
    v, e = [(q @ M.T)[:, 0] + 1j * (q @ M.T)[:, 1] for q in (s[1], s[2])]; c.from_v_g(v, e, M @ s[3], M @ s[4])


def ledger(c, u):
    """energy of everything; work of the force and viscous loss per unit time (wall frame)."""
    u = u.copy(); m0 = int(np.flatnonzero(c.group < 0)[0]); u[0, m0] += c.p["shift"]; h = c.herm[:, None]; du = u @ c.D.T; q = lambda a: float((h * abs(a) ** 2 @ c.wq[:, None]).sum())
    return 0.5 * q(u), float((u[0, m0].real * c.wq).sum()), c.nu * (q(du) + q(np.sqrt(c.k2)[None, :, None] * u))


def figures(L):
    """B1: energy gained (+) or lost (-) without account, as a share of the force's work: worst running total from unit 1 on, worst stretch of one unit."""
    a = np.array(L); n = len(a) - 1
    if n < UNIT: return None
    d = 0.015 * (a[1:, 1:] + a[:-1, 1:]); W = np.r_[0, np.cumsum(d[:, 0])]; Q = a[:, 0] - a[0, 0] - W + np.r_[0, np.cumsum(d[:, 1])]
    tot = (Q / np.maximum(W, 1e-9))[UNIT:]; one = (Q[UNIT:] - Q[:-UNIT]) / np.maximum(W[UNIT:] - W[:-UNIT], 1e-9); f = lambda x: float(x[np.argmax(abs(x))]); return f(tot), f(one)


text = lambda f: "no figure" if f is None else f"energy not accounted for: total {100 * f[0]:+.2f}%, worst unit {100 * f[1]:+.2f}%"
within = lambda f: f is not None and abs(f[0]) < LINE and abs(f[1]) < LINE


def go(c, units, L, B, save=None):
    """units more, sampled every 0.03: energy ledger into L, the plan's averages into B.  Ends at the first number that isn't finite, over the ceiling, or when the swirls died."""
    k = round(0.03 / c.p["dt"]); m = c.group >= 0; h = c.herm[:, None]
    if not L: L.append(ledger(c, c.vel()))
    over = False                                                      # over the ceiling: blew up, but followed to its end so that the units can be compared
    with np.errstate(all="ignore"):
        while len(B) < units:
            a = np.zeros((10, c.N))
            for _ in range(UNIT):
                c.steps(k); u = c.vel(); e = ledger(c, u)
                if not np.isfinite(e).all(): B.append(a); return "blew up"
                L.append(e); over |= e[0] > 3700; uv = h * (u[0].conj() * u[1]).real; q = [(h * abs(x) ** 2)[m].sum(0) for x in u]
                a += np.stack([u[0, ~m][0].real + 9.0, *q, uv[m].sum(0), *[uv[c.group == j].sum(0) for j in range(5)]]) / UNIT
            B.append(a)
            if (a[1:4].sum(0) * c.wq).sum() / 4 < 0.02 and not over: return "died"
            if save: save()
            if time.time() > r.STOP: return "not run"
    return "blew up" if over else "lived"


def job(a):
    """kind, grid, name, setting, OUTDIR -> its result, kept in OUTDIR/blowup so that a restart goes on."""
    kind, grid, name, how, out = a; d = Path(out) / "blowup"; f = d / f"{kind}_{grid}_{name}_{how}.json"
    if f.exists(): return json.loads(f.read_text())
    if time.time() > r.STOP: return dict(name=name, how=how, state="not run", unit=0, fig=None)
    L, B = [], []
    if kind == "energy":
        z = np.load(Path(out) / grid / f"{name}.npz"); g = r.GRID[grid]; c = channel(grid, name, g["dt"], g["N"]); start(c, z); state = go(c, 10, L, B)
    elif kind == "test": c = channel(grid, name, *SET[how]); start(c, np.load(START)); state = go(c, LIFE, L, B)
    else:
        c = channel(grid, name, *SET[how]); p = d / f"long_{name}.npz"
        if p.exists(): z = np.load(p); start(c, z); L, B = [tuple(x) for x in z["L"]], list(z["B"])
        else: start(c, np.load(START))
        def save(): t = p.with_suffix(".tmp.npz"); np.savez(t, L=np.array(L), B=np.array(B), **dict(zip(KEYS, c.get()))); os.replace(t, p)
        state = go(c, 95, L, B, save)
    q = dict(name=name, how=how, state=state, unit=len(B), fig=figures(L))
    if state != "not run":
        if kind == "long" and state in ("lived", "died") and within(q["fig"]): A = np.array(B)[15:]; n = len(A) // 5; np.savez_compressed(r.HERE / "blocks" / f"A_{name}_long.npz", B=A[:5 * n].reshape(n, 5, *A.shape[1:]).mean(1), state="done" if state == "lived" else state, y=c.y)
        t = f.with_suffix(".tmp"); t.write_text(json.dumps(q)); os.replace(t, f)
    return q


holds = lambda q: q["state"] == "lived" and within(q["fig"])


def verdict(T, planned):
    """B2.  T: setting -> result; planned: the unit in which the planned run blew up, or None if it lived but broke the line.  -> sentence, setting of the long run or None."""
    if any(q["state"] == "not run" for q in T.values()): return "not run to the end", None
    if planned is not None and (T["frozen"]["state"] != "blew up" or T["frozen"]["unit"] != planned): return "not repeated by the same settings; no answer", None
    H = {k: holds(q) for k, q in T.items()}
    if (H["half"] and not H["quarter"]) or ((H["half"] or H["heights"]) and not H["both"]): return "no clear pattern; no answer", None
    if not any(H[k] for k in ORDER): return "no setting held; no answer", None
    step = H["half"] or H["quarter"]; s = "with either a smaller step or more heights" if step and H["heights"] else "with a smaller step" if step else "with more heights" if H["heights"] else "only with both a smaller step and more heights"
    return f"lived {LIFE} units {s}", next(k for k in ORDER if H[k])


def run_all(out):
    (out / "blowup").mkdir(exist_ok=True); S = {}
    for n in r.removals():
        f = out / "A" / f"{n}.npz"; z = np.load(f) if f.exists() else None; S[n] = (str(z["state"]), int(z["done"])) if z is not None else ("not run", 0)
    assert "running" not in [s for s, _ in S.values()], "a removal is still running"
    with Pool(4) as P:
        say("== energy of the removals that lived: 10 units on from the last field, plan's settings (B4) =="); E = {q["name"]: q for q in P.imap(job, [("energy", "A", n, "plan", str(out)) for n in S if S[n][0] == "done"])}; case = {}
        for n, (s, u) in S.items():
            if s == "blew up": case[n] = u; say(f"{n}: planned run blew up in unit {u}: case")
            elif s != "done": say(f"{n}: {s}: told, no case")
            elif E[n]["state"] == "not run": say(f"{n}: energy check not run: not read")
            else:
                ok = holds(E[n]); say(f"{n}: {E[n]['state']} {E[n]['unit']} units, {text(E[n]['fig'])}: {'may be read' if ok else 'case, no answer'}")
                if not ok: case[n] = None
        long = []
        for n, u in case.items():
            say(f"== test of {n} (B1, B2) =="); T = {}
            for q in P.imap(job, [("test", "A", n, h, str(out)) for h in SET], chunksize=1): T[q["how"]] = q; dt, N = SET[q["how"]]; say(f"{n} {q['how']} (step {dt}, heights {N}): {q['state']}, unit {q['unit']}, {text(q['fig'])}: {'holds' if holds(q) else 'does not hold'}")
            s, h = verdict(T, u); say(f"{n}: {s}" + (f"; long run with: {h}" if h else "")); long += [("long", "A", n, h, str(out))] if h else []
        if long: say("== long runs, 95 units (B3) ==")
        for q in P.imap(job, long): say(f"{q['name']} {q['how']}: {q['state']}, unit {q['unit']}, {text(q['fig'])}: " + ("may be shown" if holds(q) else "died: told" if q["state"] == "died" and within(q["fig"]) else "not run" if q["state"] == "not run" else "no answer, curve not shown"))
    say("ended")


def energy(out, grid, which):
    (out / "blowup").mkdir(exist_ok=True); N = [n for n in dict(marked=r.marked, controls=r.controls)[which]() if (out / grid / f"{n}.npz").exists() and str(np.load(out / grid / f"{n}.npz")["state"]) == "done"]
    with Pool(4) as P:
        for q in P.imap(job, [("energy", grid, n, "plan", str(out)) for n in N]): say(f"{grid} {q['name']}: {q['state']} {q['unit']} units, {text(q['fig'])}: {'within 1%' if holds(q) else 'NOT within 1%'}")


def selftest():
    global LIFE
    ok = True; f = lambda s, u=LIFE, e=0.001: dict(state=s, unit=u, fig=(e, e)); L, X = f("lived"), f("blew up", 12); bad = f("lived", e=-0.02)
    for t, u, want in [("X----", 12, None), ("XLL-L", 12, "half"), ("X-L--", 12, "quarter"), ("X--LL", 12, "heights"), ("XLLLL", 12, "heights"), ("X---L", 12, "both"), ("XL--L", 12, None), ("X--L-", 12, None), ("XLL--", 12, None), ("LLLLL", 12, None), ("XLLLL", 11, None), ("BLLLL", None, "heights"), ("BB---", None, None)]:
        s, h = verdict({k: {"X": X, "-": X, "L": L, "B": bad}[q] for k, q in zip(SET, t)}, u); ok &= h == want; print(f"{t} planned {u}: {s}; long {h}", "ok" if h == want else "FAIL")
    e = np.zeros((101, 3)); e[:, 1:] = 1; e[60:, 0] = 0.012; t, o = figures([tuple(x) for x in e]); g = abs(o - .012 / .99) < 1e-9 and abs(t - .012 / 1.8) < 1e-9 and figures([(0, 1, 1)] * 20) is None; ok &= g; print("a burst shows in one unit, not in the total; no figure before one unit:", "ok" if g else "FAIL")
    import tempfile; d = Path(tempfile.mkdtemp()); (d / "blowup").mkdir(); (d / "A").mkdir(); LIFE = 2
    with Pool(4) as P:
        for q in P.imap(job, [("test", "A", "base", h, str(d)) for h in SET]): g = holds(q); ok &= g; print(f"true flow, 2 units, {q['how']}: {q['state']}, {text(q['fig'])}", "ok" if g else "FAIL", flush=True)
    print("ALL PASS" if ok else "FAILED"); return ok


if __name__ == "__main__":
    r.lib("float"); a = sys.argv
    if a[1] == "--selftest": sys.exit(not selftest())
    run_all(Path(a[2])) if a[1] == "all" else energy(Path(a[2]), a[3], a[4])
