"""Box E against box A: the one program that prints E's marks and the words of the comparison (amendment_E.md, conditions E2 to E5).

    python tools/chdns_boxes.py A E --marks A_marks.log --run RUN_DIR_OF_E        (first time: reads the odd waves from E's snapshots, keeps them in E_share.npz)
    python tools/chdns_boxes.py A E --marks A_marks.log                           (again, from E_share.npz)

A and E are the stems chdns_stats.py wrote (--t0 10); A_marks.log is what chdns_marks.py printed for the A that counts.  Nothing of E is
read unless A passed what it must.  E's bulk speed is printed only if the row guard says clear."""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
from scipy.stats import t as student

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from chdns_marks import Run, names, show  # noqa: E402

LEVEL, LINE = 0.65, 2.0
IN, OUT, OPEN = "not seen to matter", "it matters", "undecided"


def may_read(marks, span):
    """(reason not to read E or None, labels of A that E carries), from the last line of A's marks"""
    m = re.search(r"In one line: ([^.\n]*)", marks)
    w = dict(re.findall(r"(M\d(?: \w+)?|finer) (PASS|FAIL|undecided|not settled)", m[1])) if m else {}
    gone = [k for k in ("M1", "M2", "M3", "M4", "M6 A", "M6 B") if k not in w]
    if gone:
        return f"A's marks are missing: {', '.join(gone)}", []
    bad = [k for k in ("M1", "M2", "M4") if w[k] == "FAIL"]
    if bad:
        return f"A failed {', '.join(bad)}: E is dropped unread", []
    if "PASS" != w["M6 A"] or "PASS" != w["M6 B"]:
        if span < 190:
            return "M6 calls for A's extension: the comparison is made once, after it", []
    out = [f"{k} {w[k]}" for k in w if w[k] != "PASS"]
    return None, out + ([] if w["M3"] == "PASS" or w.get("finer") == "PASS" else ["A not converged"])


def shares(run):
    """[time, share of the odd waves in the energy of the swirls]; those waves don't exist in A"""
    from turbmom.chdns import from_file
    s, rows = None, []
    for f in sorted(Path(run).glob("snap_*.npz")):
        s = from_file(f) if s is None else s.load(f)
        e = s.weight * s.energy_by_wave()[0]
        e[0, 0] = 0
        odd = (np.arange(s.nx) % 2 == 1)[None, :] | (np.abs(s.l) % 2 == 1)[:, None]
        rows.append((s.t, e[odd].sum() / e.sum()))
    return np.array(rows).T


def halves(t, x):
    """first half of t 10 to 50 minus the second, and its 95% interval from four blocks of 5 in each, not doubled (E2)"""
    m = np.array([x[(t >= a) & (t < a + 5)].mean() for a in np.arange(10, 50, 5)])
    h = [student.ppf(0.975, 3) * b.std(ddof=1) / 2 for b in (m[:4], m[4:])]
    return m[:4].mean() - m[4:].mean(), float(np.hypot(*h))


def forgotten(t, share, tb, bulk):
    """(lines, True if E has forgotten A as far as E2 can tell)"""
    level = [share[(t >= a) & (t < a + 10)].mean() for a in (10, 20, 30, 40)]
    ok = min(level) >= LEVEL
    lines = [f"odd waves' share, t 10 to 50 in blocks of 10: {', '.join(f'{x:.3f}' for x in level)} (at least {LEVEL}): {'reached' if ok else 'BELOW'}"]
    for name, tt, x in (("share", t, share), ("bulk speed", tb, bulk)):
        d, h = halves(tt, x)
        drifts = not abs(d) <= h
        ok = ok and not drifts
        c = 100 / x[tt >= 10].mean()
        lines.append(f"{name}: first half minus second {c * d:+.2f}% +- {c * h:.2f}%: {'DRIFTS' if drifts else 'none seen (no proof that E is settled)'}")
    return lines, ok


def m1_m2(R):
    avg = {k: v.mean(0) for k, v in R.f.items() if np.ndim(v) and len(v) == len(R.t)}
    w, nu = R.f["weight"], R.nu
    miss = np.abs(nu * avg["dU"] - avg["uv"] - (1 - R.y)).max()
    mean, loss = w @ (nu * (R.f["dU"] ** 2).mean(0)), w @ sum(0.5 * avg[f"{c}_loss"] for c in ("uu", "vv", "ww"))
    r = {"work against losses": abs((mean + loss) / R.f["Ub"].mean() - 1)}
    for c in ("uu", "vv", "ww", "uv"):
        T = [avg[f"{c}_{x}"] for x in ("prod", "turb", "pdiff", "pstrain", "visc")] + [-avg[f"{c}_loss"]]
        r[c] = np.sqrt(w @ sum(T) ** 2) / max(np.sqrt(w @ x**2) for x in T)
    return miss, r


def word(d, h):
    """d and h in %; h the joint 95% half-width"""
    return IN if abs(d) + h <= LINE else OUT if abs(d) - h > LINE else OPEN


def whole(words):
    return OUT if OUT in words else IN if all(w == IN for w in words) else OPEN


def report(A, E, t, share, marks):
    """(text, the word for the whole)"""
    no, labels = may_read(marks, A.span)
    if no:
        return f"NOT READ: {no}", "not read"
    if E.t[0] > 10.3 or E.t[-1] < 49.7 or t[-1] < 49.7:
        return "NOT READ: E wasn't run to its end", "not read"
    say = [f"Box E (t {E.t[0]:.2f} to {E.t[-1]:.2f}) against box A (t {A.t[0]:.2f} to {A.t[-1]:.2f}).  A carries: {', '.join(labels) or 'no label'}.  "
           f"Row guard on E's bulk number: {'clear' if E.clear else 'NOT CLEAR'}"]
    lines, free = forgotten(t, share, E.t, E.f["Ub"])
    say += lines
    miss, r = m1_m2(E)
    m1, m2 = miss <= 0.01, max(r.values()) <= 0.01
    say += [f"M1 of E, total stress, largest miss {100 * miss:.2f}% (1%): {'PASS' if m1 else 'FAIL'}",
            f"M2 of E, {', '.join(f'{k} {100 * x:.2f}%' for k, x in r.items())} (1%): {'PASS' if m2 else 'FAIL'}"]
    if not m2:
        return "\n".join(say + ["\nE FAILED M2: nothing of E is used until the cause is found, repaired and judged"]), "not used"
    say.append("\nE minus A in % of A, joint 95% half-width.  rms: about the average over plane and time (it counts) | about the momentary plane average\n"
               "quantity@y+         E      +- %")
    words, wide = {}, []
    for n in names():
        row = []
        for over in (True, False):
            (a, ha), (e, he) = A.value(n, over_time=over), E.value(n, over_time=over)
            row.append((100 * (e / a - 1), 100 * np.hypot(ha, he) / abs(a), e, 100 * he / abs(e)))
        w = [word(*x[:2]) for x in row]
        words[n] = w[0] if w[0] == w[1] else OPEN
        wide.append(row[0][3])
        both = A.clear and E.clear
        say.append(f"{n:12s} {show(n, row[0][2], '{:8.4f}', E.clear)} {row[0][3]:6.2f}" + "  | ".join(f"  {show(n, x[0], '{:+7.2f}', both)} +- {x[1]:4.2f}" for x in (row if n.startswith("rms") else row[:1]))
                   + f"   {words[n]}{'' if w[0] == w[1] else f'  ({w[0]} | {w[1]})'}")
    say.append(f"M6 of E, 95% half-widths, 2%: {'PASS' if max(wide) <= 2 else 'not settled'}; largest {max(wide):.2f}% ({names()[int(np.argmax(wide))]})")
    total = whole(list(words.values()))
    why = [x for x, bad in (("E isn't shown to have forgotten its start or to be steady", not free), ("E fails M1", not m1)) if bad]
    if why:
        total = OPEN
    at = [n for n, w in words.items() if w == OUT]
    say.append(f"\nFor the whole: {total}" + (f" ({'; '.join(why)})" if why else ""))
    if total == OUT:
        say.append(f"These averages differ by more than 2% between the two boxes; A carries that beside every use: {', '.join(at)}")
    elif total == IN:
        say.append("Between 4pi x 2pi and 8pi x 4pi, no compared average at Re_tau 150 moved by more than 2%, intervals included")
    else:
        say.append("Forty time units can't tell")
    return "\n".join(say), total


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("a")
    p.add_argument("e")
    p.add_argument("--marks", required=True)
    p.add_argument("--run")
    q = p.parse_args()
    marks, A = Path(q.marks).read_text(), Run(q.a)
    no, _ = may_read(marks, A.span)
    if no:
        sys.exit(f"NOT READ: {no}")
    keep = Path(q.e + "_share.npz")
    if q.run:
        t, share = shares(q.run)
        np.savez(keep, t=t, share=share)
    f = np.load(keep)
    print(report(A, Run(q.e), f["t"], f["share"], marks)[0])


if __name__ == "__main__":
    main()
