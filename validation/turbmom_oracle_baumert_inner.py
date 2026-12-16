"""DIAGNOSTIC (oracle assumption test), SCREEN-GRADE: never evidence, never on the scoreboard.

    python validation/turbmom_oracle_baumert_inner.py     # -> turbmom_oracle_baumert_inner.log

Note, construction and decision rule, committed before this script ran: reports/turbmom_ops/sketches/baumert_inner_oracle.md.
Assumption A1: with the inner layer (y+ <= 100) right, the pi-only closure's outer solution gives the drag of
pressure-driven wall rows.  Inner function = plane Couette DNS, Re_tau 500 (Lee & Moser 2018, 100 pi box): measured,
so this is an oracle, not a rule.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import komega, rans1d  # noqa: E402
from turbmom.data import load_all, bulk_velocity  # noqa: E402

PI = np.pi
YM = 100.0
GRIDS = ((600, 0.05), (1200, 0.025))
TEXTBOOK = {"channel186": 7.2, "channel550": -0.6, "channel934": 0.9, "channel2000": 1.2, "channel4179": 0.2,
            "pipe496": 8.4, "pipe1132": 8.3, "pipe1972": 8.3, "pipe3027": 7.6, "pipe6008": 7.3, "pipe12055": 6.6,
            "open_channel181": 9.4, "open_channel541": 2.1, "open_channel994": 2.1, "open_channel1996": 1.9,
            "open_channel3009": 1.0, "open_channel6010": 1.9}   # committed validation/turbmom_ladder.log, step 2
PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
       "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
       "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
       "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]


def couette_oracle():
    f = ROOT / "data/couette_dns_lee_moser2018/LM_Couette_R0500_100PI_mean_prof.txt"
    a = np.loadtxt([ln for ln in f.read_text().splitlines() if ln.strip() and not ln.startswith("%")])
    return a[:, 1], a[:, 2]


def profiles():
    P = {q.name: q for q in load_all()}
    P["channel186"] = [q for q in load_all(channel_re_from_grid=True) if q.geometry == "channel" and q.Re_tau < 200][0]
    return P


def composite(sol, yo, Uo):
    y, U = sol["yp"], sol["U"]
    uo = np.interp(y, yo, Uo)
    out = np.where(y <= YM, uo, U - np.interp(YM, y, U) + np.interp(YM, yo, Uo))
    r = dict(sol, U=out)
    g = "channel" if sol.get("geometry") == "open_channel" else sol.get("geometry")
    r["Ub"] = bulk_velocity(g, y, out, sol["Re_tau"])
    r["Uc"] = out[-1]
    return r


def run_rows(P, yo, Uo):
    res = {}
    for name in PAR:
        p = P[name]
        ev = []
        for n, y1 in GRIDS:
            s = komega.solve(p.geometry, p.Re_tau, model="2006", yp=rans1d.grid(p.Re_tau, n=n, yp_first=y1))
            s["geometry"], s["Re_tau"] = p.geometry, p.Re_tau
            ev.append(100.0 * rans1d.compare(p, composite(s, yo, Uo))["Cf_err"])
        conv = abs(ev[0] - ev[1]) <= 0.02 * max(abs(ev[1]), 1.0)   # 2% of the value, floor 1% point (drag errors near 0)
        res[name] = (ev[0], ev[1], conv)
    return res


def main():
    Lg = []

    def P_(s=""):
        print(s, flush=True); Lg.append(s)

    komega.W06.clear()
    komega.W06.update(a=0.5, b=1.0 / PI**2, bs=1.0 / PI**2, s=1.0, ss=1.0, sd=0.0)
    P = profiles()
    yc, Uc = couette_oracle()
    ych, Uch = P["channel4179"].yp, P["channel4179"].U
    P_("DIAGNOSTIC (oracle), SCREEN-GRADE: never evidence, never on the scoreboard, the README or a result.")
    P_("Note and frozen decision rule: reports/turbmom_ops/sketches/baumert_inner_oracle.md")
    P_(f"closure constants (komega.W06, this process only): {komega.W06}")
    P_(f"oracle inner function: plane Couette DNS Re_tau 500 (Lee & Moser 2018, 100 pi box), U+(100) = {np.interp(YM, yc, Uc):.3f}")
    P_("second oracle (reading only): DISCLOSED DEVIATION from the note, which named channel Re_tau 5200; that file is not "
       f"committed, so channel Re_tau 4179 (Lozano-Duran & Jimenez, the row's own DNS) is used: U+(100) = {np.interp(YM, ych, Uch):.3f}")
    P_("convergence: the two grids agree within 2% of the value (floor: 2% of 1 percentage point).")
    P_("")
    R1 = run_rows(P, yc, Uc)
    R2 = run_rows(P, ych, Uch)
    P_("| Row | composite, Couette oracle: n 600 / n 1200 | in band | composite, channel oracle (reading) | textbook (ladder log) |")
    P_("|---|---|---|---|---|")
    for name in PAR:
        a, b, c = R1[name]
        a2, b2, _ = R2[name]
        inb = c and -3.0 <= b <= 3.0
        P_(f"| {name} | {a:+.2f}% / {b:+.2f}%{'' if c else ' (grids differ)'} | {'✓' if inb else '✗'} | {b2:+.2f}% | "
           f"{('%+.1f%%' % TEXTBOOK[name]) if name in TEXTBOOK else '–'} |")
    pd = [n for n in PAR if not n.startswith("couette")]
    passed = sum(R1[n][2] and -3.0 <= R1[n][1] <= 3.0 for n in pd)
    med = float(np.median([abs(R1[n][1]) if R1[n][2] else np.inf for n in pd]))
    passed2 = sum(R2[n][2] and -3.0 <= R2[n][1] <= 3.0 for n in pd)
    med2 = float(np.median([abs(R2[n][1]) for n in pd]))
    cou = [n for n in PAR if n.startswith("couette")]
    P_("")
    P_(f"17 pressure-driven rows, Couette oracle: {passed}/17 in band, median |drag error| {med:.2f}%  "
       "(textbook on the same rows: 9/17, 2.1%)")
    P_(f"reading, channel oracle: {passed2}/17 in band, median |drag error| {med2:.2f}%")
    P_(f"reading, plane Couette rows (not independent of the Couette oracle): "
       f"{sum(R1[n][2] and -3 <= R1[n][1] <= 3 for n in cou)}/6 in band")
    ok = passed > 9 and med <= 2.1
    P_("DECISION: " + ("WORTH BUILDING the near-wall solver for this closure (A1 holds on this test)." if ok else
                       "NOT WORTH IT: A1 is broken; the closure is also wrong away from the wall."))
    P_("DIAGNOSTIC, SCREEN-GRADE: none of these numbers is evidence.")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
