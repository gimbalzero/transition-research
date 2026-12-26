"""Known answers for form 1c without its cut (reports/turbmom_ops/push/exact-check/plan_scale.md, N2), on the made-up net of second_code.md, double precision; no flow.
1  tools/exact_check_uncut.py against class Uncut of turbmom_exact_check_second.py: 1e-10
2  energy made at every age over what is moved: 1e-10
3  against the second program's numbers "without step M": 1%"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "validation"), str(ROOT / "tools"), str(ROOT / "src")]
import exact_check_uncut as u  # noqa: E402
import numpy as np  # noqa: E402
import turbmom_exact_check_second as two  # noqa: E402
from turbmom.v2_bench import Channel, Even, herm, mean_profile  # noqa: E402

ok = []


def say(text, value, line):
    ok.append(value <= line)
    print(f"{text}: {'holds' if ok[-1] else 'FAILS'} (line {line:g})", flush=True)


if __name__ == "__main__":
    ch = Channel(Even(1, 1, np.pi, np.pi / 2), 16, 1 / 20, 1)
    um, R = mean_profile(ch, lambda y: 5 * (1 - y**4)), two.given(ch)
    s = u.t.ages_of(0.004, 1.15)
    mine = u.Uncut()
    a, = u.ec.form(ch, mine, um, R, (s, [np.arange(len(s))]))
    b, = u.ec.form(ch, two.Uncut(), um, R, (s, [np.arange(len(s))]))
    say("1  against the class of the second program's script", np.abs(a - b).max() / np.abs(b).max(), 1e-10)
    G, worst = mine.start(ch, um, R), 0.0
    for d in [None, *np.diff(s)]:
        G = G if d is None else mine.step(d)
        F, S = ch.partners(G @ R, G)
        y = (F + S @ R) @ herm(G)
        y = y + herm(y)
        worst = max(worst, abs(ch.total(y)) / ((ch.mult * np.abs(np.einsum("swaa->sw", y).real)).sum() / 2))
    say(f"2  energy made at the worst of {len(s)} ages", worst, 1e-10)
    print(f"   blocks where G R G^H exceeds R: first age {mine.breach[0][0]} of {2 * (ch.nw - 1)}, last age {mine.breach[-1][0]}")
    o = two.run(64, 0.002, 1.07, 3.0, u.Uncut())
    T, B, m = map(np.array, two.SECOND["k-p", "without M"])
    miss = np.abs(o["T"] - T).max() / np.abs(T).max(), np.abs(o["B"] - B).max() / np.abs(B).max(), np.abs(np.array(o["m"]) / m - 1).max()
    print(f"   T {100 * miss[0]:.2f}%, B {100 * miss[1]:.2f}%, moments {100 * miss[2]:.2f}%")
    say("3  against the second program without step M", max(miss), 0.01)
    sys.exit(not all(ok))
