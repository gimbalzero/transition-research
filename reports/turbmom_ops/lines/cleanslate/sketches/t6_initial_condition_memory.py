"""cleanslate T6 (rows A6, A34; A15 for non-momentum stresses), frozen in amendment 3. Screen-grade.

Does the initial condition enter the self-similar state only through the growth rate? Integrals I_c of each normal
stress component c over the common digitised range (linear interpolation on 400 points), from
data/plane_wake_moser1998/fig5_normal_stresses.csv (unforced 'unf' vs weakly forced 'wf', stresses / U0^2, growth
rates beta 0.12 and 0.21 from that directory's README table) and data/mixing_layer_rogers_moser1994/
fig14_normal_stresses.csv (TBL vs FTBL, stresses / dU^2, both r ~ 0.014 per its README).
Wake: Q_c = (I_wf/0.21)/(I_unf/0.12). Mixing layer: Q_c = I_FTBL/I_TBL. Pass: all Q in [0.85, 1.15];
fail: any Q outside [0.67, 1.5]; each flow graded separately. Resolution (digitised data): every other digitised
point, > 5% change of any Q -> inconclusive.
"""
import csv
import os
import numpy as np
import cs_data as cd


def read(path):
    d = {}
    with open(path) as fh:
        for row in csv.reader(l for l in fh if not l.startswith("#")):
            if row[0] == "component":
                continue
            d.setdefault((row[0], row[1]), []).append((float(row[2]), float(row[3])))
    return {k: np.array(sorted(v)) for k, v in d.items()}


def integral(a, lo, hi):
    x = np.linspace(lo, hi, 400)
    y = np.interp(x, a[:, 0], a[:, 1])
    return float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)))


def Q(data, c, A, B, scale, every=1):
    a, b = data[(c, A)][::every], data[(c, B)][::every]
    lo, hi = max(a[0, 0], b[0, 0]), min(a[-1, 0], b[-1, 0])
    Ia, Ib = integral(a, lo, hi), integral(b, lo, hi)
    return (Ib / Ia) * scale, Ia, Ib, lo, hi, a[:, 1].max(), b[:, 1].max()


def grade(qs, qts):
    if any(abs(qt - q) / q > 0.05 for q, qt in zip(qs, qts)):
        return "INCONCLUSIVE (digitisation resolution)"
    if all(0.85 <= q <= 1.15 for q in qs):
        return "PASS"
    if any(q < 0.67 or q > 1.5 for q in qs):
        return "FAIL"
    return "PARTIAL"


def main():
    print(cd.header())
    print("# T6: does the start enter the self-similar state only through the growth rate? (A6, A34)")
    wake = read(os.path.join(cd.D, "plane_wake_moser1998", "fig5_normal_stresses.csv"))
    ml = read(os.path.join(cd.D, "mixing_layer_rogers_moser1994", "fig14_normal_stresses.csv"))
    for title, data, A, B, scale in (("plane wake MRE: wf vs unf, scaled by beta 0.12/0.21", wake, "unf", "wf", 0.12 / 0.21),
                                     ("mixing layer RM: FTBL vs TBL (same r)", ml, "TBL", "FTBL", 1.0)):
        qs, qts = [], []
        print(f"\n{title}")
        for c in ("u2", "v2", "w2"):
            q, Ia, Ib, lo, hi, pa, pb = Q(data, c, A, B, scale)
            qt = Q(data, c, A, B, scale, every=2)[0]
            qs.append(q)
            qts.append(qt)
            print(f"  {c}: range {lo:.2f}..{hi:.2f}  I_{A}={Ia:.5f} I_{B}={Ib:.5f} unscaled ratio {Ib/Ia:.3f}  "
                  f"Q={q:.3f} (thinned {qt:.3f}); peaks {pa:.4f} / {pb:.4f}")
        print(f"VERDICT T6 {title.split(':')[0]} (screen-grade): {grade(qs, qts)}")


if __name__ == "__main__":
    main()
