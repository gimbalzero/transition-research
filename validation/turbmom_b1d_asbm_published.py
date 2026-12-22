"""ASBM first code against TF-85's own ASBM curves and symbols (figures 5.2-5.4, 5.11, 5.12).  No frozen row is solved.

Readings of the report's scanned figures were taken at 300 dpi (5.2-5.4: pixel positions of the solid lines) or 100 dpi
(5.11, 5.12: symbol centres) with the errors stated per table.  Fig. 5.4 is at Re_tau 385 (its caption; the text says
395).  The last line of each table is the largest |code - reading|.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_asbm as B  # noqa: E402


def channel(Re, n=400, opts=None):
    r = B.solve("channel", n=n, Re_tau=float(Re), opts=opts)
    assert r["converged"]
    P = r["P"]
    e = P.evaluate(r["x"])
    nd, k, y = e["node"], e["k"][P.kset], P.y[P.kset] * Re
    st = {q: np.sqrt(np.clip(2 * k * nd[c], 0, None)) for q, c in (("u'", "r11"), ("v'", "r22"), ("w'", "r33"))}
    st["-uv"] = -2 * k * nd["r12"]
    st.update({c: nd[c] for c in ("r11", "r22", "r33", "r12")})
    st.update(U=e["u"][P.kset], y=y)
    return st, r


def at(st, q, y):
    return float(np.interp(y, st["y"], st[q]))


def table(title, rows, st):
    print(title)
    worst = 0.0
    for q, y, val in rows:
        got = at(st, q, y)
        worst = max(worst, abs(got - val))
        print(f"   {q:4s} y+ {y:6.0f}: report {val:7.3f}  code {got:7.3f}")
    print(f"   largest difference {worst:.3f}")


def main():
    s590, _ = channel(590)
    rows = [(q, y, v) for y, vals in ((100, (1.71, 1.29, 1.075, 0.81)), (200, (1.50, 1.11, 0.935, 0.63)),
                                      (300, (1.30, 0.995, 0.828, 0.475)), (400, (1.09, 0.892, 0.758, 0.31)))
            for q, v in zip(("u'", "w'", "v'", "-uv"), vals)]
    table("fig. 5.3, Re_tau 590, intensities (reading error 0.02)", rows, s590)
    print("   peaks: " + "  ".join(f"{q} {s590[q].max():.3f} (report {v})" for q, v in
                                   (("u'", 2.82), ("v'", 1.13), ("w'", 1.38), ("-uv", 0.86))))
    s385, _ = channel(385)
    rows = [(q, y, v) for y, vals in ((100, (0.504, 0.205, 0.292, -0.142)), (200, (0.496, 0.208, 0.298, -0.140)),
                                      (306, (0.429, 0.244, 0.326, -0.100)))
            for q, v in zip(("r11", "r22", "r33", "r12"), vals)]
    table("fig. 5.4(a), Re_tau 385, normalised stresses (reading error 0.01)", rows, s385)
    s3000, _ = channel(3000)
    print("fig. 5.2, mean velocity, ASBM curve (reading error 0.25)")
    for st, y, v in ((s590, 30, 13.2), (s590, 100, 16.5), (s3000, 1000, 23.2), (s3000, 2990, 25.4)):
        print(f"   y+ {y:5d}: report {v:6.2f}  code {at(st, 'U', y):6.2f}")

    print("figs. 5.11, 5.12, spanwise rotation (Ro = 2 Om h/U_b): u_tau/u_tau0 of the two walls, Re_b = U_b h/nu")
    print("   reading errors 0.015 and 100")
    worst = [0.0, 0.0]
    for Re, Ro, up, down, reb in ((180, 0.11, 1.11, 0.87, 2900), (180, 0.22, 1.185, 0.77, 3250),
                                  (180, 0.43, 1.215, 0.72, 3540), (180, 0.77, 1.19, 0.75, 3950),
                                  (360, 0.22, 1.15, 0.82, 7000)):
        wf, x0 = Ro * (16.0 if Re < 250 else 19.0), None
        for _ in range(30):
            r = B.solve("rotating_channel", n=200, Re_tau=float(Re), Ro_tau=float(wf), x0=x0)
            assert r["converged"]
            x0 = (r["P"], r["x"])
            new = Ro * r["out"]["ub"]
            if abs(new - wf) < 1e-6 * wf:
                break
            wf = new
        o = r["out"]
        a, b, c = o["Retau_unstable"] / Re, o["Retau_stable"] / Re, o["ub"] * Re
        worst = [max(worst[0], abs(a - up), abs(b - down)), max(worst[1], abs(c - reb))]
        print(f"   Re_tau {Re} Ro {Ro:4.2f}: unstable report {up:.3f} code {a:.3f}; stable report {down:.3f} code {b:.3f};"
              f" Re_b report {reb} code {c:.0f}")
    print(f"   largest difference: u_tau {worst[0]:.3f}, Re_b {worst[1]:.0f}")

    print("the readings of the page, one at a time replaced by the literal text (channel 590; u' peak, U+ at y+ 100,")
    print("U+ centre); report: 2.82, 16.5, about 20.6")
    for label, opts in (("page", None), ("alpha_k without the factor 2 (R3)", dict(diff=1.0)),
                        ("F = Ce (3 fd) (R4)", dict(fexp=1.0))):
        st, r = channel(590, n=200, opts=opts)
        print(f"   {label:36s} {st[chr(117) + chr(39)].max():.3f}  {at(st, 'U', 100):6.2f}  {r['out']['u_end']:6.2f}")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
